from __builtins__ import *
# 完整轮时间：5:59.539（2026-12-10，官方完整 21 轮，request 613，Steam #12；原版 C# 游戏随机 21 轮均值 5:59.116）。
# 生成自：leaderboard/research/lb_pumpkins/pumpkin_multi_gen.py
# 生成配置：leaderboard/research/lb_pumpkins/lb_pumpkins.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。

def lb_pumpkins():
    set_world_size(32)
    clear()
    dispatch(0, len(JOBS))

JOBS = ((0, 0, 6, 0, 1), (7, 0, 7, 2, 3), (15, 0, 8, 4, 5), (24, 0, 8, 4, 5), (0, 7, 7, 2, 3), (8, 8, 8, 4, 5), (16, 16, 8, 4, 5), (17, 9, 6, 0, 1), (9, 17, 6, 0, 1), (25, 18, 7, 2, 3), (24, 9, 8, 4, 5), (0, 15, 8, 4, 5), (0, 24, 8, 4, 5), (9, 24, 8, 4, 5), (18, 25, 7, 2, 3), (26, 26, 6, 0, 1))
FIRST = ((3, 3, 3, 3, 3, 3), (4, 4, 4, 3, 3, 3, 3), (4, 4, 4, 4, 4, 4, 4, 4))
WATER_RESERVE = 32
FORCE_LIMIT = 2
P0 = ((2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (1, 5), (0, 5), (0, 4), (1, 4), (1, 3), (0, 3), (0, 2), (1, 2), (1, 1), (0, 1), (0, 0), (1, 0))
S0 = ((North, 1), (North, 2), (North, 3), (North, 4), (North, 5), (West, 6), (West, 7), (South, 8), (East, 9), (South, 10), (West, 11), (South, 12), (East, 13), (South, 14), (West, 15), (South, 16), (East, 17), (East, 0), )
R0 = (16, 17, 0, -1, -1, -1, 15, 14, 1, -1, -1, -1, 12, 13, 2, -1, -1, -1, 11, 10, 3, -1, -1, -1, 8, 9, 4, -1, -1, -1, 7, 6, 5, -1, -1, -1)
H0 = (((0, 0, None), (0, 0, North), (1, 1, North), (2, 2, North), (3, 3, North), (4, 4, North), (5, 5, West), (6, 6, West), (7, 9, West), (4, 4, West), (3, 3, West), (8, 10, West), (9, 13, West), (2, 2, West), (1, 1, West), (10, 14, West), (11, 17, West), (0, 0, West), ), ((0, 1, South), (0, 1, None), (0, 1, North), (1, 2, North), (2, 3, North), (3, 4, North), (4, 5, West), (7, 6, West), (8, 9, West), (3, 4, West), (2, 3, West), (9, 10, West), (10, 13, West), (1, 2, West), (0, 1, West), (11, 14, West), (12, 17, West), (13, 0, West), ), ((13, 1, South), (0, 2, South), (0, 2, None), (0, 2, North), (1, 3, North), (2, 4, North), (3, 5, West), (8, 6, West), (9, 9, West), (2, 4, West), (1, 3, West), (10, 10, West), (11, 13, West), (0, 2, West), (13, 1, West), (12, 14, West), (14, 17, West), (15, 0, West), ), ((15, 1, South), (13, 2, South), (0, 3, South), (0, 3, None), (0, 3, North), (1, 4, North), (2, 5, West), (9, 6, West), (10, 9, West), (1, 4, West), (0, 3, West), (11, 10, West), (12, 13, West), (13, 2, West), (15, 1, West), (14, 14, West), (16, 17, West), (17, 0, West), ), ((17, 1, South), (15, 2, South), (13, 3, South), (0, 4, South), (0, 4, None), (0, 4, North), (1, 5, West), (10, 6, West), (11, 9, West), (0, 4, West), (13, 3, West), (12, 10, West), (14, 13, West), (15, 2, West), (17, 1, West), (16, 14, West), (18, 17, West), (19, 0, West), ), ((19, 1, South), (17, 2, South), (15, 3, South), (13, 4, South), (0, 5, South), (0, 5, None), (0, 5, West), (11, 6, West), (12, 9, West), (13, 4, West), (15, 3, West), (14, 10, West), (16, 13, West), (17, 2, West), (19, 1, West), (18, 14, West), (20, 17, West), (21, 0, West), ), ((22, 1, South), (23, 2, South), (24, 3, South), (25, 4, South), (26, 5, South), (0, 6, East), (0, 6, None), (0, 6, West), (13, 9, West), (0, 6, South), (13, 9, South), (15, 10, West), (17, 13, West), (15, 10, South), (17, 13, South), (19, 14, West), (21, 17, West), (19, 14, South), ), ((27, 1, South), (28, 2, South), (29, 3, South), (30, 4, South), (31, 5, South), (26, 6, East), (0, 7, East), (0, 7, None), (0, 7, South), (26, 6, South), (25, 9, South), (13, 8, South), (15, 11, South), (24, 10, South), (23, 13, South), (17, 12, South), (19, 15, South), (22, 14, South), ), ((28, 1, South), (29, 2, South), (30, 3, South), (31, 4, South), (26, 9, East), (32, 6, East), (1, 7, East), (0, 8, North), (0, 8, None), (0, 8, East), (26, 9, South), (0, 8, South), (13, 11, South), (25, 10, South), (24, 13, South), (15, 12, South), (17, 15, South), (23, 14, South), ), ((23, 1, South), (24, 2, South), (25, 3, South), (26, 4, South), (0, 9, East), (1, 6, East), (0, 9, North), (1, 6, West), (0, 9, West), (0, 9, None), (0, 9, South), (13, 10, West), (15, 13, West), (13, 10, South), (15, 13, South), (17, 14, West), (19, 17, West), (17, 14, South), ), ((24, 1, South), (25, 2, South), (26, 3, South), (0, 10, East), (1, 9, East), (2, 6, East), (1, 9, North), (2, 6, West), (1, 9, West), (0, 10, North), (0, 10, None), (0, 10, West), (13, 13, West), (0, 10, South), (13, 13, South), (15, 14, West), (17, 17, West), (15, 14, South), ), ((29, 1, South), (30, 2, South), (31, 3, South), (26, 10, East), (32, 9, East), (33, 6, East), (2, 7, East), (1, 8, North), (0, 11, North), (1, 8, East), (0, 11, East), (0, 11, None), (0, 11, South), (26, 10, South), (25, 13, South), (13, 12, South), (15, 15, South), (24, 14, South), ), ((30, 1, South), (31, 2, South), (26, 13, East), (32, 10, East), (33, 9, East), (34, 6, East), (3, 7, East), (2, 8, North), (1, 11, North), (2, 8, East), (1, 11, East), (0, 12, North), (0, 12, None), (0, 12, East), (26, 13, South), (0, 12, South), (13, 15, South), (25, 14, South), ), ((25, 1, South), (26, 2, South), (0, 13, East), (1, 10, East), (2, 9, East), (3, 6, East), (2, 9, North), (3, 6, West), (2, 9, West), (1, 10, North), (0, 13, North), (1, 10, West), (0, 13, West), (0, 13, None), (0, 13, South), (13, 14, West), (15, 17, West), (13, 14, South), ), ((26, 1, South), (0, 14, East), (1, 13, East), (2, 10, East), (3, 9, East), (4, 6, East), (3, 9, North), (4, 6, West), (3, 9, West), (2, 10, North), (1, 13, North), (2, 10, West), (1, 13, West), (0, 14, North), (0, 14, None), (0, 14, West), (13, 17, West), (0, 14, South), ), ((31, 1, South), (26, 14, East), (32, 13, East), (33, 10, East), (34, 9, East), (35, 6, East), (4, 7, East), (3, 8, North), (2, 11, North), (3, 8, East), (2, 11, East), (1, 12, North), (0, 15, North), (1, 12, East), (0, 15, East), (0, 15, None), (0, 15, South), (26, 14, South), ), ((26, 17, East), (32, 14, East), (33, 13, East), (34, 10, East), (35, 9, East), (36, 6, East), (5, 7, East), (4, 8, North), (3, 11, North), (4, 8, East), (3, 11, East), (2, 12, North), (1, 15, North), (2, 12, East), (1, 15, East), (0, 16, North), (0, 16, None), (0, 16, East), ), ((0, 17, East), (1, 14, East), (2, 13, East), (3, 10, East), (4, 9, East), (5, 6, East), (4, 9, North), (5, 6, West), (4, 9, West), (3, 10, North), (2, 13, North), (3, 10, West), (2, 13, West), (1, 14, North), (0, 17, North), (1, 14, West), (0, 17, West), (0, 17, None), ), )
V0 = (((1, North), (17, West), ), ((2, North), (0, South), (14, West), ), ((3, North), (1, South), (13, West), ), ((4, North), (2, South), (10, West), ), ((5, North), (3, South), (9, West), ), ((4, South), (6, West), ), ((5, East), (9, South), (7, West), ), ((6, East), (8, South), ), ((7, North), (9, East), (11, South), ), ((6, North), (4, East), (10, South), (8, West), ), ((9, North), (3, East), (13, South), (11, West), ), ((8, North), (10, East), (12, South), ), ((11, North), (13, East), (15, South), ), ((10, North), (2, East), (14, South), (12, West), ), ((13, North), (1, East), (17, South), (15, West), ), ((12, North), (14, East), (16, South), ), ((15, North), (17, East), ), ((14, North), (0, East), (16, West), ), )
D0 = ((0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1), (1, 0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2), (2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3), (3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4), (4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5), (5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (6, 5, 4, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5), (7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6), (6, 5, 4, 3, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 4, 5), (5, 4, 3, 2, 1, 2, 1, 2, 1, 0, 1, 2, 3, 2, 3, 4, 5, 4), (4, 3, 2, 1, 2, 3, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3), (5, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 3, 4), (4, 3, 2, 3, 4, 5, 4, 3, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3), (3, 2, 1, 2, 3, 4, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2), (2, 1, 2, 3, 4, 5, 4, 5, 4, 3, 2, 3, 2, 1, 0, 1, 2, 1), (3, 2, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2), (2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 0, 1), (1, 2, 3, 4, 5, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 0), )
def sow_0_0():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 4

def sow_0_1():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 5

def sow_0_2():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    return 6

def sow_0_3():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 7

def sow_0_4():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 8

def sow_0_5():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 9

def sow_0_6():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 10

def sow_0_7():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 11

def sow_0_8():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 12

def sow_0_9():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 13

def sow_0_10():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 14

def sow_0_11():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 15

def sow_0_12():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 16

def sow_0_13():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 17

def sow_0_14():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 0

def sow_0_15():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    return 1

def sow_0_16():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 2

def sow_0_17():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 3

W0 = (sow_0_0, sow_0_1, sow_0_2, sow_0_3, sow_0_4, sow_0_5, sow_0_6, sow_0_7, sow_0_8, sow_0_9, sow_0_10, sow_0_11, sow_0_12, sow_0_13, sow_0_14, sow_0_15, sow_0_16, sow_0_17, )
P1 = ((3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (4, 5), (5, 5), (5, 4), (4, 4), (4, 3), (5, 3), (5, 2), (4, 2), (4, 1), (5, 1), (5, 0), (4, 0))
S1 = ((North, 1), (North, 2), (North, 3), (North, 4), (North, 5), (East, 6), (East, 7), (South, 8), (West, 9), (South, 10), (East, 11), (South, 12), (West, 13), (South, 14), (East, 15), (South, 16), (West, 17), (West, 0), )
R1 = (-1, -1, -1, 0, 17, 16, -1, -1, -1, 1, 14, 15, -1, -1, -1, 2, 13, 12, -1, -1, -1, 3, 10, 11, -1, -1, -1, 4, 9, 8, -1, -1, -1, 5, 6, 7)
H1 = (((0, 0, None), (0, 0, North), (1, 1, North), (2, 2, North), (3, 3, North), (4, 4, North), (5, 5, East), (36, 6, East), (35, 9, East), (4, 4, East), (3, 3, East), (34, 10, East), (33, 13, East), (2, 2, East), (1, 1, East), (32, 14, East), (26, 17, East), (0, 0, East), ), ((0, 1, South), (0, 1, None), (0, 1, North), (1, 2, North), (2, 3, North), (3, 4, North), (4, 5, East), (35, 6, East), (34, 9, East), (3, 4, East), (2, 3, East), (33, 10, East), (32, 13, East), (1, 2, East), (0, 1, East), (26, 14, East), (31, 15, South), (26, 14, South), ), ((13, 1, South), (0, 2, South), (0, 2, None), (0, 2, North), (1, 3, North), (2, 4, North), (3, 5, East), (34, 6, East), (33, 9, East), (2, 4, East), (1, 3, East), (32, 10, East), (26, 13, East), (0, 2, East), (26, 13, South), (31, 12, South), (30, 15, South), (25, 14, South), ), ((15, 1, South), (13, 2, South), (0, 3, South), (0, 3, None), (0, 3, North), (1, 4, North), (2, 5, East), (33, 6, East), (32, 9, East), (1, 4, East), (0, 3, East), (26, 10, East), (31, 11, South), (26, 10, South), (25, 13, South), (30, 12, South), (29, 15, South), (24, 14, South), ), ((17, 1, South), (15, 2, South), (13, 3, South), (0, 4, South), (0, 4, None), (0, 4, North), (1, 5, East), (32, 6, East), (26, 9, East), (0, 4, East), (26, 9, South), (31, 8, South), (30, 11, South), (25, 10, South), (24, 13, South), (29, 12, South), (28, 15, South), (23, 14, South), ), ((19, 1, South), (17, 2, South), (15, 3, South), (13, 4, South), (0, 5, South), (0, 5, None), (0, 5, East), (26, 6, East), (31, 7, South), (26, 6, South), (25, 9, South), (30, 8, South), (29, 11, South), (24, 10, South), (23, 13, South), (28, 12, South), (27, 15, South), (22, 14, South), ), ((21, 17, West), (19, 14, West), (17, 13, West), (15, 10, West), (13, 9, West), (0, 6, West), (0, 6, None), (0, 6, East), (26, 7, South), (0, 6, South), (13, 9, South), (25, 8, South), (24, 11, South), (15, 10, South), (17, 13, South), (23, 12, South), (22, 15, South), (19, 14, South), ), ((20, 17, West), (18, 14, West), (16, 13, West), (14, 10, West), (12, 9, West), (11, 6, West), (0, 7, West), (0, 7, None), (0, 7, South), (13, 8, West), (15, 11, West), (13, 8, South), (15, 11, South), (17, 12, West), (19, 15, West), (17, 12, South), (19, 15, South), (21, 16, West), ), ((18, 17, West), (16, 14, West), (14, 13, West), (12, 10, West), (11, 9, West), (10, 6, West), (1, 7, West), (0, 8, North), (0, 8, None), (0, 8, West), (13, 11, West), (0, 8, South), (13, 11, South), (15, 12, West), (17, 15, West), (15, 12, South), (17, 15, South), (19, 16, West), ), ((19, 17, West), (17, 14, West), (15, 13, West), (13, 10, West), (0, 9, West), (1, 6, West), (0, 9, North), (1, 6, East), (0, 9, East), (0, 9, None), (0, 9, South), (26, 8, South), (25, 11, South), (13, 10, South), (15, 13, South), (24, 12, South), (23, 15, South), (17, 14, South), ), ((17, 17, West), (15, 14, West), (13, 13, West), (0, 10, West), (1, 9, West), (2, 6, West), (1, 9, North), (2, 6, East), (1, 9, East), (0, 10, North), (0, 10, None), (0, 10, East), (26, 11, South), (0, 10, South), (13, 13, South), (25, 12, South), (24, 15, South), (15, 14, South), ), ((16, 17, West), (14, 14, West), (12, 13, West), (11, 10, West), (10, 9, West), (9, 6, West), (2, 7, West), (1, 8, North), (0, 11, North), (1, 8, West), (0, 11, West), (0, 11, None), (0, 11, South), (13, 12, West), (15, 15, West), (13, 12, South), (15, 15, South), (17, 16, West), ), ((14, 17, West), (12, 14, West), (11, 13, West), (10, 10, West), (9, 9, West), (8, 6, West), (3, 7, West), (2, 8, North), (1, 11, North), (2, 8, West), (1, 11, West), (0, 12, North), (0, 12, None), (0, 12, West), (13, 15, West), (0, 12, South), (13, 15, South), (15, 16, West), ), ((15, 17, West), (13, 14, West), (0, 13, West), (1, 10, West), (2, 9, West), (3, 6, West), (2, 9, North), (3, 6, East), (2, 9, East), (1, 10, North), (0, 13, North), (1, 10, East), (0, 13, East), (0, 13, None), (0, 13, South), (26, 12, South), (25, 15, South), (13, 14, South), ), ((13, 17, West), (0, 14, West), (1, 13, West), (2, 10, West), (3, 9, West), (4, 6, West), (3, 9, North), (4, 6, East), (3, 9, East), (2, 10, North), (1, 13, North), (2, 10, East), (1, 13, East), (0, 14, North), (0, 14, None), (0, 14, East), (26, 15, South), (0, 14, South), ), ((12, 17, West), (11, 14, West), (10, 13, West), (9, 10, West), (8, 9, West), (7, 6, West), (4, 7, West), (3, 8, North), (2, 11, North), (3, 8, West), (2, 11, West), (1, 12, North), (0, 15, North), (1, 12, West), (0, 15, West), (0, 15, None), (0, 15, South), (13, 16, West), ), ((11, 17, West), (10, 14, West), (9, 13, West), (8, 10, West), (7, 9, West), (6, 6, West), (5, 7, West), (4, 8, North), (3, 11, North), (4, 8, West), (3, 11, West), (2, 12, North), (1, 15, North), (2, 12, West), (1, 15, West), (0, 16, North), (0, 16, None), (0, 16, West), ), ((0, 17, West), (1, 14, West), (2, 13, West), (3, 10, West), (4, 9, West), (5, 6, West), (4, 9, North), (5, 6, East), (4, 9, East), (3, 10, North), (2, 13, North), (3, 10, East), (2, 13, East), (1, 14, North), (0, 17, North), (1, 14, East), (0, 17, East), (0, 17, None), ), )
V1 = (((1, North), (17, East), ), ((2, North), (14, East), (0, South), ), ((3, North), (13, East), (1, South), ), ((4, North), (10, East), (2, South), ), ((5, North), (9, East), (3, South), ), ((6, East), (4, South), ), ((7, East), (9, South), (5, West), ), ((8, South), (6, West), ), ((7, North), (11, South), (9, West), ), ((6, North), (8, East), (10, South), (4, West), ), ((9, North), (11, East), (13, South), (3, West), ), ((8, North), (12, South), (10, West), ), ((11, North), (15, South), (13, West), ), ((10, North), (12, East), (14, South), (2, West), ), ((13, North), (15, East), (17, South), (1, West), ), ((12, North), (16, South), (14, West), ), ((15, North), (17, West), ), ((14, North), (16, East), (0, West), ), )
D1 = ((0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1), (1, 0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2), (2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3), (3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4), (4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5), (5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (6, 5, 4, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5), (7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6), (6, 5, 4, 3, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 4, 5), (5, 4, 3, 2, 1, 2, 1, 2, 1, 0, 1, 2, 3, 2, 3, 4, 5, 4), (4, 3, 2, 1, 2, 3, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3), (5, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 3, 4), (4, 3, 2, 3, 4, 5, 4, 3, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3), (3, 2, 1, 2, 3, 4, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2), (2, 1, 2, 3, 4, 5, 4, 5, 4, 3, 2, 3, 2, 1, 0, 1, 2, 1), (3, 2, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2), (2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 0, 1), (1, 2, 3, 4, 5, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 0), )
def sow_1_0():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 4

def sow_1_1():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 5

def sow_1_2():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    return 6

def sow_1_3():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 7

def sow_1_4():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 8

def sow_1_5():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 9

def sow_1_6():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 10

def sow_1_7():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 11

def sow_1_8():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 12

def sow_1_9():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 13

def sow_1_10():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 14

def sow_1_11():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 15

def sow_1_12():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 16

def sow_1_13():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 17

def sow_1_14():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 0

def sow_1_15():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    return 1

def sow_1_16():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 2

def sow_1_17():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 3

W1 = (sow_1_0, sow_1_1, sow_1_2, sow_1_3, sow_1_4, sow_1_5, sow_1_6, sow_1_7, sow_1_8, sow_1_9, sow_1_10, sow_1_11, sow_1_12, sow_1_13, sow_1_14, sow_1_15, sow_1_16, sow_1_17, )
P2 = ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (2, 2), (2, 1), (1, 1), (1, 2), (1, 3), (2, 3), (2, 4), (2, 5), (2, 6), (1, 6), (0, 6), (0, 5), (1, 5), (1, 4), (0, 4), (0, 3), (0, 2), (0, 1))
S2 = ((East, None, 1), (East, None, 2), (East, None, 3), (North, None, 4), (North, None, 5), (West, None, 6), (South, None, 7), (West, None, 8), (North, None, 9), (North, None, 10), (East, None, 11), (North, None, 12), (North, None, 13), (North, None, 14), (West, None, 15), (West, None, 16), (South, None, 17), (East, None, 18), (South, None, 19), (West, None, 20), (South, None, 21), (South, None, 22), (South, None, 23), (South, None, 0), )
R2 = (0, 1, 2, 3, -1, -1, -1, 23, 8, 7, 4, -1, -1, -1, 22, 9, 6, 5, -1, -1, -1, 21, 10, 11, -1, -1, -1, -1, 20, 19, 12, -1, -1, -1, -1, 17, 18, 13, -1, -1, -1, -1, 16, 15, 14, -1, -1, -1, -1)
H2 = (((0, 0, None), (0, 0, East), (26, 1, East), (31, 2, East), (37, 7, East), (38, 6, East), (33, 9, East), (32, 8, East), (1, 23, East), (2, 22, East), (3, 21, East), (34, 10, East), (35, 19, East), (36, 18, East), (39, 15, East), (40, 16, East), (5, 17, North), (4, 20, North), (5, 17, East), (4, 20, East), (3, 21, North), (2, 22, North), (1, 23, North), (0, 0, North), ), ((0, 1, West), (0, 1, None), (0, 1, East), (26, 2, East), (32, 7, East), (33, 6, East), (2, 9, East), (1, 8, East), (0, 1, North), (1, 8, North), (2, 9, North), (3, 10, East), (4, 19, East), (5, 18, East), (40, 15, East), (5, 18, North), (40, 15, West), (5, 18, West), (4, 19, North), (3, 10, North), (4, 19, West), (3, 10, West), (2, 9, West), (1, 8, West), ), ((11, 1, West), (0, 2, West), (0, 2, None), (0, 2, East), (1, 7, East), (2, 6, East), (1, 7, North), (0, 2, North), (1, 7, West), (2, 6, West), (3, 11, West), (2, 6, North), (3, 11, North), (4, 12, North), (5, 13, North), (40, 14, West), (41, 15, West), (6, 18, West), (5, 13, West), (4, 12, West), (7, 19, West), (8, 10, West), (9, 9, West), (10, 8, West), ), ((42, 1, West), (11, 2, West), (0, 3, West), (0, 3, None), (0, 3, North), (1, 4, North), (2, 5, West), (1, 4, West), (10, 7, West), (9, 6, West), (43, 11, West), (9, 6, North), (43, 11, North), (44, 12, North), (45, 13, North), (46, 14, West), (47, 15, West), (48, 18, West), (45, 13, West), (44, 12, West), (49, 19, West), (50, 10, West), (51, 9, West), (52, 8, West), ), ((53, 1, West), (12, 2, West), (13, 3, West), (0, 4, South), (0, 4, None), (0, 4, North), (1, 5, West), (0, 4, West), (11, 7, West), (10, 6, West), (54, 11, West), (10, 6, North), (54, 11, North), (55, 12, North), (56, 13, North), (57, 14, West), (58, 15, West), (59, 18, West), (56, 13, West), (55, 12, West), (60, 19, West), (61, 10, West), (52, 9, West), (42, 8, West), ), ((62, 1, West), (14, 2, West), (15, 3, West), (13, 4, South), (0, 5, South), (0, 5, None), (0, 5, West), (13, 4, West), (12, 7, West), (11, 6, West), (63, 11, West), (11, 6, North), (63, 11, North), (64, 12, North), (65, 13, North), (66, 14, West), (67, 15, West), (68, 18, West), (65, 13, West), (64, 12, West), (69, 19, West), (70, 10, West), (42, 9, West), (53, 8, West), ), ((14, 1, West), (15, 2, West), (13, 7, South), (25, 4, South), (26, 5, South), (0, 6, East), (0, 6, None), (0, 6, South), (13, 7, West), (0, 6, West), (1, 11, West), (0, 6, North), (1, 11, North), (2, 12, North), (3, 13, North), (4, 14, West), (7, 15, West), (8, 18, West), (3, 13, West), (2, 12, West), (9, 19, West), (10, 10, West), (11, 9, West), (12, 8, West), ), ((12, 1, West), (13, 2, West), (0, 7, South), (26, 4, South), (0, 7, East), (1, 6, East), (0, 7, North), (0, 7, None), (0, 7, West), (1, 6, West), (2, 11, West), (1, 6, North), (2, 11, North), (3, 12, North), (4, 13, North), (5, 14, West), (6, 15, West), (7, 18, West), (4, 13, West), (3, 12, West), (8, 19, West), (9, 10, West), (10, 9, West), (11, 8, West), ), ((13, 1, West), (0, 8, South), (26, 7, South), (31, 4, South), (26, 7, East), (32, 6, East), (1, 9, East), (0, 8, East), (0, 8, None), (0, 8, North), (1, 9, North), (2, 10, East), (3, 19, East), (4, 18, East), (5, 15, East), (4, 18, North), (5, 15, West), (4, 18, West), (3, 19, North), (2, 10, North), (3, 19, West), (2, 10, West), (1, 9, West), (0, 8, West), ), ((15, 1, West), (13, 8, South), (25, 7, South), (30, 4, South), (31, 5, South), (26, 6, East), (0, 9, East), (26, 6, South), (0, 9, South), (0, 9, None), (0, 9, North), (1, 10, East), (2, 19, East), (3, 18, East), (4, 15, East), (3, 18, North), (4, 15, West), (3, 18, West), (2, 19, North), (1, 10, North), (2, 19, West), (1, 10, West), (0, 9, West), (13, 8, West), ), ((17, 1, West), (15, 8, South), (24, 7, South), (71, 4, South), (72, 5, South), (25, 6, East), (26, 11, South), (25, 6, South), (13, 9, South), (0, 10, South), (0, 10, None), (0, 10, East), (1, 19, East), (2, 18, East), (3, 15, East), (2, 18, North), (3, 15, West), (2, 18, West), (1, 19, North), (0, 10, North), (1, 19, West), (0, 10, West), (13, 9, West), (15, 8, West), ), ((16, 1, West), (17, 2, West), (15, 7, South), (73, 4, South), (74, 5, South), (13, 6, East), (0, 11, South), (13, 6, South), (15, 7, West), (13, 6, West), (0, 11, West), (0, 11, None), (0, 11, North), (1, 12, North), (2, 13, North), (3, 14, West), (8, 15, West), (9, 18, West), (2, 13, West), (1, 12, West), (10, 19, West), (11, 10, West), (12, 9, West), (14, 8, West), ), ((18, 1, West), (19, 2, West), (17, 7, South), (75, 4, South), (76, 5, South), (15, 6, East), (13, 11, South), (15, 6, South), (17, 7, West), (15, 6, West), (13, 11, West), (0, 12, South), (0, 12, None), (0, 12, North), (1, 13, North), (2, 14, West), (9, 15, West), (10, 18, West), (1, 13, West), (0, 12, West), (11, 19, West), (12, 10, West), (14, 9, West), (16, 8, West), ), ((20, 1, West), (21, 2, West), (19, 7, South), (77, 4, South), (78, 5, South), (17, 6, East), (15, 11, South), (17, 6, South), (19, 7, West), (17, 6, West), (15, 11, West), (13, 12, South), (0, 13, South), (0, 13, None), (0, 13, North), (1, 14, West), (10, 15, West), (11, 18, West), (0, 13, West), (13, 12, West), (12, 19, West), (14, 10, West), (16, 9, West), (18, 8, West), ), ((79, 1, West), (80, 2, West), (21, 7, South), (81, 4, South), (82, 5, South), (19, 6, East), (17, 11, South), (19, 6, South), (21, 7, West), (19, 6, West), (17, 11, West), (15, 12, South), (13, 13, South), (0, 14, South), (0, 14, None), (0, 14, West), (11, 15, West), (12, 18, West), (13, 13, West), (15, 12, West), (14, 19, West), (16, 10, West), (18, 9, West), (20, 8, West), ), ((80, 1, West), (21, 8, South), (83, 7, South), (84, 4, South), (85, 5, South), (22, 6, East), (23, 11, South), (22, 6, South), (19, 9, South), (17, 10, South), (15, 19, South), (24, 12, South), (25, 13, South), (26, 14, South), (0, 15, East), (0, 15, None), (0, 15, West), (13, 18, West), (0, 15, South), (13, 18, South), (15, 19, West), (17, 10, West), (19, 9, West), (21, 8, West), ), ((21, 23, South), (83, 8, South), (86, 7, South), (87, 4, South), (88, 5, South), (27, 6, East), (28, 11, South), (27, 6, South), (22, 9, South), (23, 10, South), (24, 19, South), (29, 12, South), (30, 13, South), (31, 14, South), (26, 15, East), (0, 16, East), (0, 16, None), (0, 16, South), (26, 15, South), (25, 18, South), (13, 17, South), (15, 20, South), (17, 21, South), (19, 22, South), ), ((19, 23, South), (22, 8, South), (27, 7, South), (89, 4, South), (90, 5, South), (28, 6, East), (29, 11, South), (28, 6, South), (23, 9, South), (24, 10, South), (25, 19, South), (30, 12, South), (31, 13, South), (26, 18, East), (32, 15, East), (1, 16, East), (0, 17, North), (0, 17, None), (0, 17, East), (26, 18, South), (0, 17, South), (13, 20, South), (15, 21, South), (17, 22, South), ), ((21, 1, West), (19, 8, South), (22, 7, South), (91, 4, South), (92, 5, South), (23, 6, East), (24, 11, South), (23, 6, South), (17, 9, South), (15, 10, South), (13, 19, South), (25, 12, South), (26, 13, South), (0, 18, East), (1, 15, East), (0, 18, North), (1, 15, West), (0, 18, West), (0, 18, None), (0, 18, South), (13, 19, West), (15, 10, West), (17, 9, West), (19, 8, West), ), ((19, 1, West), (17, 8, South), (23, 7, South), (93, 4, South), (94, 5, South), (24, 6, East), (25, 11, South), (24, 6, South), (15, 9, South), (13, 10, South), (0, 19, South), (26, 12, South), (0, 19, East), (1, 18, East), (2, 15, East), (1, 18, North), (2, 15, West), (1, 18, West), (0, 19, North), (0, 19, None), (0, 19, West), (13, 10, West), (15, 9, West), (17, 8, West), ), ((17, 23, South), (23, 8, South), (28, 7, South), (95, 4, South), (96, 5, South), (29, 6, East), (30, 11, South), (29, 6, South), (24, 9, South), (25, 10, South), (26, 19, South), (31, 12, South), (26, 19, East), (32, 18, East), (33, 15, East), (2, 16, East), (1, 17, North), (0, 20, North), (1, 17, East), (0, 20, East), (0, 20, None), (0, 20, South), (13, 21, South), (15, 22, South), ), ((15, 23, South), (24, 8, South), (29, 7, South), (97, 4, South), (98, 5, South), (30, 6, East), (31, 11, South), (30, 6, South), (25, 9, South), (26, 10, South), (0, 21, East), (26, 10, East), (32, 19, East), (33, 18, East), (34, 15, East), (3, 16, East), (2, 17, North), (1, 20, North), (2, 17, East), (1, 20, East), (0, 21, North), (0, 21, None), (0, 21, South), (13, 22, South), ), ((13, 23, South), (25, 8, South), (30, 7, South), (99, 4, South), (100, 5, South), (31, 6, East), (26, 9, East), (31, 6, South), (26, 9, South), (0, 22, East), (1, 21, East), (32, 10, East), (33, 19, East), (34, 18, East), (35, 15, East), (4, 16, East), (3, 17, North), (2, 20, North), (3, 17, East), (2, 20, East), (1, 21, North), (0, 22, North), (0, 22, None), (0, 22, South), ), ((0, 23, South), (26, 8, South), (31, 7, South), (100, 4, South), (31, 7, East), (37, 6, East), (32, 9, East), (26, 8, East), (0, 23, East), (1, 22, East), (2, 21, East), (33, 10, East), (34, 19, East), (35, 18, East), (36, 15, East), (5, 16, East), (4, 17, North), (3, 20, North), (4, 17, East), (3, 20, East), (2, 21, North), (1, 22, North), (0, 23, North), (0, 23, None), ), )
V2 = (((23, North), (1, East), ), ((8, North), (2, East), (0, West), ), ((7, North), (3, East), (1, West), ), ((4, North), (2, West), ), ((5, North), (3, South), (7, West), ), ((4, South), (6, West), ), ((11, North), (5, East), (7, South), (9, West), ), ((6, North), (4, East), (2, South), (8, West), ), ((9, North), (7, East), (1, South), (23, West), ), ((10, North), (6, East), (8, South), (22, West), ), ((19, North), (11, East), (9, South), (21, West), ), ((12, North), (6, South), (10, West), ), ((13, North), (11, South), (19, West), ), ((14, North), (12, South), (18, West), ), ((13, South), (15, West), ), ((14, East), (18, South), (16, West), ), ((15, East), (17, South), ), ((16, North), (18, East), (20, South), ), ((15, North), (13, East), (19, South), (17, West), ), ((18, North), (12, East), (10, South), (20, West), ), ((17, North), (19, East), (21, South), ), ((20, North), (10, East), (22, South), ), ((21, North), (9, East), (23, South), ), ((22, North), (8, East), (0, South), ), )
D2 = ((0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3, 2, 1), (1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2), (2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3), (3, 2, 1, 0, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 8, 9, 8, 7, 6, 7, 6, 5, 4), (4, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3), (5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 3, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 4), (4, 3, 2, 3, 2, 1, 0, 1, 2, 1, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3), (3, 2, 1, 2, 1, 2, 1, 0, 1, 2, 3, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2), (2, 1, 2, 3, 2, 3, 2, 1, 0, 1, 2, 3, 4, 5, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1), (3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 4, 5, 4, 5, 4, 3, 2, 3, 2, 1, 2), (4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 4, 3, 2, 1, 2, 1, 2, 3), (5, 4, 3, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 2, 3, 4), (6, 5, 4, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5), (7, 6, 5, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 6), (8, 7, 6, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 3, 4, 5, 6, 7), (7, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 5, 6), (6, 7, 8, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 3, 4, 5), (5, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4), (6, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 2, 1, 2, 1, 0, 1, 2, 3, 4, 5), (5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 2, 3, 2, 3, 2, 1, 0, 1, 2, 3, 4), (4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3), (3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 3, 2, 1, 0, 1, 2), (2, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 0, 1), (1, 2, 3, 4, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 1, 0), )
def sow_2_0():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    return 4

def sow_2_1():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 5

def sow_2_2():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    return 6

def sow_2_3():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 7

def sow_2_4():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 8

def sow_2_5():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    return 9

def sow_2_6():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 10

def sow_2_7():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    return 11

def sow_2_8():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    return 12

def sow_2_9():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 13

def sow_2_10():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 14

def sow_2_11():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    return 15

def sow_2_12():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 16

def sow_2_13():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 17

def sow_2_14():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 18

def sow_2_15():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 19

def sow_2_16():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 20

def sow_2_17():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 21

def sow_2_18():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    return 22

def sow_2_19():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    return 23

def sow_2_20():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    return 0

def sow_2_21():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 1

def sow_2_22():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 2

def sow_2_23():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 3

W2 = (sow_2_0, sow_2_1, sow_2_2, sow_2_3, sow_2_4, sow_2_5, sow_2_6, sow_2_7, sow_2_8, sow_2_9, sow_2_10, sow_2_11, sow_2_12, sow_2_13, sow_2_14, sow_2_15, sow_2_16, sow_2_17, sow_2_18, sow_2_19, sow_2_20, sow_2_21, sow_2_22, sow_2_23, )
P3 = ((3, 3), (3, 4), (3, 5), (3, 6), (4, 6), (5, 6), (6, 6), (6, 5), (5, 5), (4, 5), (4, 4), (5, 4), (6, 4), (6, 3), (6, 2), (6, 1), (6, 0), (5, 0), (4, 0), (4, 1), (5, 1), (5, 2), (5, 3), (4, 3), (4, 2))
S3 = ((North, None, 1), (North, None, 2), (North, None, 3), (East, None, 4), (East, None, 5), (East, None, 6), (South, None, 7), (West, None, 8), (West, None, 9), (South, None, 10), (East, None, 11), (East, None, 12), (South, None, 13), (South, None, 14), (South, None, 15), (South, None, 16), (West, None, 17), (West, None, 18), (North, None, 19), (East, None, 20), (North, None, 21), (North, None, 22), (West, None, 23), (South, None, 24), (North, West, 0), )
R3 = (-1, -1, -1, -1, 18, 17, 16, -1, -1, -1, -1, 19, 20, 15, -1, -1, -1, -1, 24, 21, 14, -1, -1, -1, 0, 23, 22, 13, -1, -1, -1, 1, 10, 11, 12, -1, -1, -1, 2, 9, 8, 7, -1, -1, -1, 3, 4, 5, 6)
H3 = (((0, 0, None), (0, 0, North), (1, 1, North), (2, 2, North), (3, 3, East), (34, 4, East), (101, 5, East), (38, 8, East), (33, 9, East), (2, 2, East), (1, 1, East), (32, 10, East), (37, 11, East), (31, 22, East), (100, 13, South), (99, 14, South), (102, 15, South), (29, 20, South), (24, 19, South), (25, 24, South), (30, 21, South), (31, 22, South), (26, 23, East), (0, 0, East), (26, 23, South), ), ((0, 1, South), (0, 1, None), (0, 1, North), (1, 2, North), (2, 3, East), (33, 4, East), (38, 5, East), (37, 8, East), (32, 9, East), (1, 2, East), (0, 1, East), (26, 10, East), (31, 11, East), (100, 12, South), (99, 13, South), (102, 14, South), (103, 15, South), (28, 20, South), (23, 19, South), (24, 24, South), (29, 21, South), (30, 22, South), (31, 11, South), (26, 10, South), (25, 23, South), ), ((13, 1, South), (0, 2, South), (0, 2, None), (0, 2, North), (1, 3, East), (32, 4, East), (37, 5, East), (31, 8, East), (26, 9, East), (0, 2, East), (26, 9, South), (31, 8, South), (100, 7, South), (99, 12, South), (102, 13, South), (103, 14, South), (104, 15, South), (27, 20, South), (22, 19, South), (23, 24, South), (28, 21, South), (29, 22, South), (30, 11, South), (25, 10, South), (24, 23, South), ), ((15, 1, South), (13, 2, South), (0, 3, South), (0, 3, None), (0, 3, East), (26, 4, East), (31, 5, East), (100, 6, South), (31, 5, South), (26, 4, South), (25, 9, South), (30, 8, South), (99, 7, South), (102, 12, South), (103, 13, South), (104, 14, South), (105, 15, South), (86, 20, South), (83, 19, South), (22, 24, South), (27, 21, South), (28, 22, South), (29, 11, South), (24, 10, South), (23, 23, South), ), ((17, 23, West), (15, 10, West), (13, 9, West), (0, 4, West), (0, 4, None), (0, 4, East), (26, 5, East), (31, 6, South), (26, 5, South), (0, 4, South), (13, 9, South), (25, 8, South), (30, 7, South), (29, 12, South), (28, 13, South), (27, 14, South), (86, 15, South), (83, 20, South), (21, 19, South), (19, 24, South), (22, 21, South), (23, 22, South), (24, 11, South), (15, 10, South), (17, 23, South), ), ((16, 23, West), (14, 10, West), (12, 9, West), (11, 4, West), (0, 5, West), (0, 5, None), (0, 5, East), (26, 6, South), (0, 5, South), (13, 8, West), (15, 11, West), (13, 8, South), (25, 7, South), (24, 12, South), (23, 13, South), (22, 14, South), (83, 15, South), (21, 20, South), (80, 17, West), (21, 20, West), (19, 21, South), (17, 22, South), (15, 11, South), (17, 22, West), (19, 21, West), ), ((106, 23, West), (62, 10, West), (53, 9, West), (42, 4, West), (11, 5, West), (0, 6, West), (0, 6, None), (0, 6, South), (13, 7, West), (12, 8, West), (14, 11, West), (15, 12, West), (13, 7, South), (15, 12, South), (17, 13, South), (19, 14, South), (21, 15, South), (80, 16, West), (79, 17, West), (20, 20, West), (21, 15, West), (19, 14, West), (17, 13, West), (16, 22, West), (18, 21, West), ), ((62, 23, West), (53, 10, West), (42, 9, West), (52, 4, West), (10, 5, West), (1, 6, West), (0, 7, North), (0, 7, None), (0, 7, West), (11, 8, West), (12, 11, West), (13, 12, West), (0, 7, South), (13, 12, South), (15, 13, South), (17, 14, South), (19, 15, South), (21, 16, West), (20, 17, West), (18, 20, West), (19, 15, West), (17, 14, West), (15, 13, West), (14, 22, West), (16, 21, West), ), ((14, 23, West), (12, 10, West), (11, 9, West), (10, 4, West), (1, 5, West), (0, 8, North), (1, 5, East), (0, 8, East), (0, 8, None), (0, 8, West), (13, 11, West), (0, 8, South), (26, 7, South), (25, 12, South), (24, 13, South), (23, 14, South), (22, 15, South), (19, 20, South), (21, 17, West), (19, 20, West), (17, 21, South), (15, 22, South), (13, 11, South), (15, 22, West), (17, 21, West), ), ((15, 23, West), (13, 10, West), (0, 9, West), (1, 4, West), (0, 9, North), (1, 4, East), (32, 5, East), (26, 8, East), (0, 9, East), (0, 9, None), (0, 9, South), (26, 8, South), (31, 7, South), (30, 12, South), (29, 13, South), (28, 14, South), (27, 15, South), (22, 20, South), (19, 19, South), (17, 24, South), (23, 21, South), (24, 22, South), (25, 11, South), (13, 10, South), (15, 23, South), ), ((13, 23, West), (0, 10, West), (1, 9, West), (2, 4, West), (1, 9, North), (2, 4, East), (33, 5, East), (32, 8, East), (1, 9, East), (0, 10, North), (0, 10, None), (0, 10, East), (26, 11, East), (31, 12, South), (30, 13, South), (29, 14, South), (28, 15, South), (23, 20, South), (17, 19, South), (15, 24, South), (24, 21, South), (25, 22, South), (26, 11, South), (0, 10, South), (13, 23, South), ), ((12, 23, West), (11, 10, West), (10, 9, West), (9, 4, West), (2, 5, West), (1, 8, North), (2, 5, East), (1, 8, East), (0, 11, North), (1, 8, West), (0, 11, West), (0, 11, None), (0, 11, East), (26, 12, South), (25, 13, South), (24, 14, South), (23, 15, South), (17, 20, South), (19, 17, West), (17, 20, West), (15, 21, South), (13, 22, South), (0, 11, South), (13, 22, West), (15, 21, West), ), ((53, 23, West), (42, 10, West), (52, 9, West), (51, 4, West), (9, 5, West), (2, 6, West), (1, 7, North), (0, 12, North), (1, 7, West), (10, 8, West), (11, 11, West), (0, 12, West), (0, 12, None), (0, 12, South), (13, 13, South), (15, 14, South), (17, 15, South), (19, 16, West), (18, 17, West), (16, 20, West), (17, 15, West), (15, 14, West), (13, 13, West), (12, 22, West), (14, 21, West), ), ((42, 23, West), (52, 10, West), (51, 9, West), (107, 4, West), (8, 5, West), (3, 6, West), (2, 7, North), (1, 12, North), (2, 7, West), (9, 8, West), (10, 11, West), (1, 12, West), (0, 13, North), (0, 13, None), (0, 13, South), (13, 14, South), (15, 15, South), (17, 16, West), (16, 17, West), (14, 20, West), (15, 15, West), (13, 14, West), (0, 13, West), (11, 22, West), (12, 21, West), ), ((52, 23, West), (51, 10, West), (107, 9, West), (108, 4, West), (7, 5, West), (4, 6, West), (3, 7, North), (2, 12, North), (3, 7, West), (8, 8, West), (9, 11, West), (2, 12, West), (1, 13, North), (0, 14, North), (0, 14, None), (0, 14, South), (13, 15, South), (15, 16, West), (14, 17, West), (12, 20, West), (13, 15, West), (0, 14, West), (1, 13, West), (10, 22, West), (11, 21, West), ), ((51, 23, West), (107, 10, West), (108, 9, West), (109, 4, West), (6, 5, West), (5, 6, West), (4, 7, North), (3, 12, North), (4, 7, West), (7, 8, West), (8, 11, West), (3, 12, West), (2, 13, North), (1, 14, North), (0, 15, North), (0, 15, None), (0, 15, South), (13, 16, West), (12, 17, West), (11, 20, West), (0, 15, West), (1, 14, West), (2, 13, West), (9, 22, West), (10, 21, West), ), ((107, 23, West), (108, 10, West), (109, 9, West), (110, 4, West), (41, 5, West), (40, 6, West), (5, 7, North), (4, 12, North), (5, 7, West), (6, 8, West), (7, 11, West), (4, 12, West), (3, 13, North), (2, 14, North), (1, 15, North), (0, 16, North), (0, 16, None), (0, 16, West), (11, 17, West), (10, 20, West), (1, 15, West), (2, 14, West), (3, 13, West), (8, 22, West), (9, 21, West), ), ((8, 23, West), (7, 10, West), (6, 9, West), (41, 4, West), (40, 5, West), (5, 8, North), (40, 5, East), (5, 8, East), (4, 11, North), (5, 8, West), (4, 11, West), (3, 22, North), (4, 11, East), (3, 22, East), (2, 21, East), (1, 20, East), (0, 17, East), (0, 17, None), (0, 17, West), (1, 20, West), (0, 17, North), (1, 20, North), (2, 21, North), (3, 22, West), (2, 21, West), ), ((3, 23, West), (4, 10, West), (5, 9, West), (40, 4, West), (5, 9, North), (40, 4, East), (39, 5, East), (36, 8, East), (5, 9, East), (4, 10, North), (3, 23, North), (4, 10, East), (35, 11, East), (34, 22, East), (33, 21, East), (32, 20, East), (26, 17, East), (0, 18, East), (0, 18, None), (0, 18, North), (1, 19, East), (2, 24, East), (3, 23, East), (2, 24, North), (1, 19, North), ), ((2, 23, West), (3, 10, West), (4, 9, West), (5, 4, West), (4, 9, North), (5, 4, East), (36, 5, East), (35, 8, East), (4, 9, East), (3, 10, North), (2, 23, North), (3, 10, East), (34, 11, East), (33, 22, East), (32, 21, East), (26, 20, East), (31, 15, South), (26, 20, South), (0, 19, South), (0, 19, None), (0, 19, East), (1, 24, East), (2, 23, East), (1, 24, North), (0, 19, North), ), ((9, 23, West), (8, 10, West), (7, 9, West), (6, 4, West), (5, 5, West), (4, 8, North), (5, 5, East), (4, 8, East), (3, 11, North), (4, 8, West), (3, 11, West), (2, 22, North), (3, 11, East), (2, 22, East), (1, 21, East), (0, 20, East), (26, 15, South), (0, 20, South), (13, 17, West), (0, 20, West), (0, 20, None), (0, 20, North), (1, 21, North), (2, 22, West), (1, 21, West), ), ((10, 23, West), (9, 10, West), (8, 9, West), (7, 4, West), (4, 5, West), (3, 8, North), (4, 5, East), (3, 8, East), (2, 11, North), (3, 8, West), (2, 11, West), (1, 22, North), (2, 11, East), (1, 22, East), (0, 21, East), (26, 14, South), (25, 15, South), (13, 20, South), (15, 17, West), (13, 20, West), (0, 21, South), (0, 21, None), (0, 21, North), (1, 22, West), (0, 21, West), ), ((11, 23, West), (10, 10, West), (9, 9, West), (8, 4, West), (3, 5, West), (2, 8, North), (3, 5, East), (2, 8, East), (1, 11, North), (2, 8, West), (1, 11, West), (0, 22, North), (1, 11, East), (0, 22, East), (26, 13, South), (25, 14, South), (24, 15, South), (15, 20, South), (17, 17, West), (15, 20, West), (13, 21, South), (0, 22, South), (0, 22, None), (0, 22, West), (13, 21, West), ), ((0, 23, West), (1, 10, West), (2, 9, West), (3, 4, West), (2, 9, North), (3, 4, East), (34, 5, East), (33, 8, East), (2, 9, East), (1, 10, North), (0, 23, North), (1, 10, East), (32, 11, East), (26, 22, East), (31, 13, South), (30, 14, South), (29, 15, South), (24, 20, South), (15, 19, South), (13, 24, South), (25, 21, South), (26, 22, South), (0, 23, East), (0, 23, None), (0, 23, South), ), ((1, 23, West), (2, 10, West), (3, 9, West), (4, 4, West), (3, 9, North), (4, 4, East), (35, 5, East), (34, 8, East), (3, 9, East), (2, 10, North), (1, 23, North), (2, 10, East), (33, 11, East), (32, 22, East), (26, 21, East), (31, 14, South), (30, 15, South), (25, 20, South), (13, 19, South), (0, 24, South), (26, 21, South), (0, 24, East), (1, 23, East), (0, 24, North), (0, 24, None), ), )
V3 = (((1, North), (23, East), ), ((2, North), (10, East), (0, South), ), ((3, North), (9, East), (1, South), ), ((4, East), (2, South), ), ((5, East), (9, South), (3, West), ), ((6, East), (8, South), (4, West), ), ((7, South), (5, West), ), ((6, North), (12, South), (8, West), ), ((5, North), (7, East), (11, South), (9, West), ), ((4, North), (8, East), (10, South), (2, West), ), ((9, North), (11, East), (23, South), (1, West), ), ((8, North), (12, East), (22, South), (10, West), ), ((7, North), (13, South), (11, West), ), ((12, North), (14, South), (22, West), ), ((13, North), (15, South), (21, West), ), ((14, North), (16, South), (20, West), ), ((15, North), (17, West), ), ((20, North), (16, East), (18, West), ), ((19, North), (17, East), ), ((24, North), (20, East), (18, South), ), ((21, North), (15, East), (17, South), (19, West), ), ((22, North), (14, East), (20, South), (24, West), ), ((11, North), (13, East), (21, South), (23, West), ), ((10, North), (22, East), (24, South), (0, West), ), ((23, North), (21, East), (19, South), ), )
D3 = ((0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2), (1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3), (2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4), (3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 7, 8, 9, 8, 7, 6, 7, 6, 5, 4, 5), (4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4), (5, 4, 3, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3, 4, 5, 6, 7, 6, 7, 6, 5, 4, 3, 4, 5), (6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 5, 6), (5, 4, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5), (4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2, 3, 4, 5, 6, 5, 6, 5, 4, 3, 2, 3, 4), (3, 2, 1, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3), (2, 1, 2, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2), (3, 2, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 3, 4, 5, 4, 5, 4, 3, 2, 1, 2, 3), (4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4), (3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3), (4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 2), (5, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 3), (6, 7, 8, 9, 8, 7, 6, 5, 6, 7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 3, 4, 5, 4), (5, 6, 7, 8, 7, 6, 7, 6, 5, 6, 5, 4, 5, 4, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3), (4, 5, 6, 7, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2), (3, 4, 5, 6, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 0, 1, 2, 3, 2, 1), (4, 5, 6, 7, 6, 5, 6, 5, 4, 5, 4, 3, 4, 3, 2, 1, 2, 1, 2, 1, 0, 1, 2, 3, 2), (3, 4, 5, 6, 5, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 3, 2, 3, 2, 1, 0, 1, 2, 1), (2, 3, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 1, 2, 3, 4, 3, 4, 3, 2, 1, 0, 1, 2), (1, 2, 3, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 2, 3, 2, 1, 0, 1), (2, 3, 4, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 2, 1, 0), )
def sow_3_0():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    return 4

def sow_3_1():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 5

def sow_3_2():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 6

def sow_3_3():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 7

def sow_3_4():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 8

def sow_3_5():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 9

def sow_3_6():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 10

def sow_3_7():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 11

def sow_3_8():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 12

def sow_3_9():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 13

def sow_3_10():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    return 14

def sow_3_11():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    return 15

def sow_3_12():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    return 16

def sow_3_13():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 17

def sow_3_14():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 18

def sow_3_15():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    return 19

def sow_3_16():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    return 20

def sow_3_17():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    return 21

def sow_3_18():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 22

def sow_3_19():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    return 23

def sow_3_20():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 24

def sow_3_21():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(North)
    move(West)
    return 0

def sow_3_22():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(North)
    move(West)
    plant(PUMPKIN)
    move(North)
    return 1

def sow_3_23():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(North)
    move(West)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 2

def sow_3_24():
    plant(PUMPKIN)
    move(North)
    move(West)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 3

W3 = (sow_3_0, sow_3_1, sow_3_2, sow_3_3, sow_3_4, sow_3_5, sow_3_6, sow_3_7, sow_3_8, sow_3_9, sow_3_10, sow_3_11, sow_3_12, sow_3_13, sow_3_14, sow_3_15, sow_3_16, sow_3_17, sow_3_18, sow_3_19, sow_3_20, sow_3_21, sow_3_22, sow_3_23, sow_3_24, )
P4 = ((3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (2, 7), (1, 7), (0, 7), (0, 6), (1, 6), (2, 6), (2, 5), (1, 5), (0, 5), (0, 4), (1, 4), (2, 4), (2, 3), (1, 3), (0, 3), (0, 2), (1, 2), (2, 2), (2, 1), (1, 1), (0, 1), (0, 0), (1, 0), (2, 0))
S4 = ((North, 1), (North, 2), (North, 3), (North, 4), (North, 5), (North, 6), (North, 7), (West, 8), (West, 9), (West, 10), (South, 11), (East, 12), (East, 13), (South, 14), (West, 15), (West, 16), (South, 17), (East, 18), (East, 19), (South, 20), (West, 21), (West, 22), (South, 23), (East, 24), (East, 25), (South, 26), (West, 27), (West, 28), (South, 29), (East, 30), (East, 31), (East, 0), )
R4 = (29, 30, 31, 0, -1, -1, -1, -1, 28, 27, 26, 1, -1, -1, -1, -1, 23, 24, 25, 2, -1, -1, -1, -1, 22, 21, 20, 3, -1, -1, -1, -1, 17, 18, 19, 4, -1, -1, -1, -1, 16, 15, 14, 5, -1, -1, -1, -1, 11, 12, 13, 6, -1, -1, -1, -1, 10, 9, 8, 7, -1, -1, -1, -1)
H4 = (((0, 0, None), (0, 0, North), (1, 1, North), (2, 2, North), (3, 3, North), (4, 4, North), (5, 5, North), (40, 6, North), (111, 7, West), (112, 8, West), (113, 9, West), (110, 12, West), (41, 13, West), (40, 6, West), (5, 5, West), (6, 14, West), (109, 15, West), (108, 18, West), (7, 19, West), (4, 4, West), (3, 3, West), (8, 20, West), (107, 21, West), (51, 24, West), (9, 25, West), (2, 2, West), (1, 1, West), (10, 26, West), (52, 27, West), (42, 30, West), (11, 31, West), (0, 0, West), ), ((0, 1, South), (0, 1, None), (0, 1, North), (1, 2, North), (2, 3, North), (3, 4, North), (4, 5, North), (5, 6, North), (40, 7, West), (41, 8, West), (110, 9, West), (109, 12, West), (6, 13, West), (5, 6, West), (4, 5, West), (7, 14, West), (108, 15, West), (107, 18, West), (8, 19, West), (3, 4, West), (2, 3, West), (9, 20, West), (51, 21, West), (52, 24, West), (10, 25, West), (1, 2, West), (0, 1, West), (11, 26, West), (42, 27, West), (53, 30, West), (12, 31, West), (13, 0, West), ), ((13, 1, South), (0, 2, South), (0, 2, None), (0, 2, North), (1, 3, North), (2, 4, North), (3, 5, North), (4, 6, North), (5, 7, West), (6, 8, West), (109, 9, West), (108, 12, West), (7, 13, West), (4, 6, West), (3, 5, West), (8, 14, West), (107, 15, West), (51, 18, West), (9, 19, West), (2, 4, West), (1, 3, West), (10, 20, West), (52, 21, West), (42, 24, West), (11, 25, West), (0, 2, West), (13, 1, West), (12, 26, West), (53, 27, West), (62, 30, West), (14, 31, West), (15, 0, West), ), ((15, 1, South), (13, 2, South), (0, 3, South), (0, 3, None), (0, 3, North), (1, 4, North), (2, 5, North), (3, 6, North), (4, 7, West), (7, 8, West), (108, 9, West), (107, 12, West), (8, 13, West), (3, 6, West), (2, 5, West), (9, 14, West), (51, 15, West), (52, 18, West), (10, 19, West), (1, 4, West), (0, 3, West), (11, 20, West), (42, 21, West), (53, 24, West), (12, 25, West), (13, 2, West), (15, 1, West), (14, 26, West), (62, 27, West), (106, 30, West), (16, 31, West), (17, 0, West), ), ((17, 1, South), (15, 2, South), (13, 3, South), (0, 4, South), (0, 4, None), (0, 4, North), (1, 5, North), (2, 6, North), (3, 7, West), (8, 8, West), (107, 9, West), (51, 12, West), (9, 13, West), (2, 6, West), (1, 5, West), (10, 14, West), (52, 15, West), (42, 18, West), (11, 19, West), (0, 4, West), (13, 3, West), (12, 20, West), (53, 21, West), (62, 24, West), (14, 25, West), (15, 2, West), (17, 1, West), (16, 26, West), (106, 27, West), (114, 30, West), (18, 31, West), (19, 0, West), ), ((19, 1, South), (17, 2, South), (15, 3, South), (13, 4, South), (0, 5, South), (0, 5, None), (0, 5, North), (1, 6, North), (2, 7, West), (9, 8, West), (51, 9, West), (52, 12, West), (10, 13, West), (1, 6, West), (0, 5, West), (11, 14, West), (42, 15, West), (53, 18, West), (12, 19, West), (13, 4, West), (15, 3, West), (14, 20, West), (62, 21, West), (106, 24, West), (16, 25, West), (17, 2, West), (19, 1, West), (18, 26, West), (114, 27, West), (115, 30, West), (20, 31, West), (21, 0, West), ), ((21, 1, South), (19, 2, South), (17, 3, South), (15, 4, South), (13, 5, South), (0, 6, South), (0, 6, None), (0, 6, North), (1, 7, West), (10, 8, West), (52, 9, West), (42, 12, West), (11, 13, West), (0, 6, West), (13, 5, West), (12, 14, West), (53, 15, West), (62, 18, West), (14, 19, West), (15, 4, West), (17, 3, West), (16, 20, West), (106, 21, West), (114, 24, West), (18, 25, West), (19, 2, West), (21, 1, West), (20, 26, West), (115, 27, West), (116, 30, West), (79, 31, West), (80, 0, West), ), ((80, 1, South), (21, 2, South), (19, 3, South), (17, 4, South), (15, 5, South), (13, 6, South), (0, 7, South), (0, 7, None), (0, 7, West), (11, 8, West), (42, 9, West), (53, 12, West), (12, 13, West), (13, 6, West), (15, 5, West), (14, 14, West), (62, 15, West), (106, 18, West), (16, 19, West), (17, 4, West), (19, 3, West), (18, 20, West), (114, 21, West), (115, 24, West), (20, 25, West), (21, 2, West), (80, 1, West), (79, 26, West), (116, 27, West), (117, 30, West), (118, 31, West), (119, 0, West), ), ((120, 1, South), (83, 2, South), (22, 3, South), (23, 4, South), (24, 5, South), (25, 6, South), (26, 7, South), (0, 8, East), (0, 8, None), (0, 8, West), (11, 9, West), (12, 12, West), (13, 13, West), (0, 8, South), (13, 13, South), (15, 14, West), (14, 15, West), (16, 18, West), (17, 19, West), (15, 14, South), (17, 19, South), (19, 20, West), (18, 21, West), (20, 24, West), (21, 25, West), (19, 20, South), (21, 25, South), (80, 26, West), (79, 27, West), (118, 30, West), (119, 31, West), (80, 26, South), ), ((121, 1, South), (86, 2, South), (27, 3, South), (28, 4, South), (29, 5, South), (30, 6, South), (31, 7, South), (26, 8, East), (0, 9, East), (0, 9, None), (0, 9, West), (13, 12, West), (0, 9, South), (26, 8, South), (25, 13, South), (13, 12, South), (15, 15, West), (17, 18, West), (15, 15, South), (24, 14, South), (23, 19, South), (17, 18, South), (19, 21, West), (21, 24, West), (19, 21, South), (22, 20, South), (83, 25, South), (21, 24, South), (80, 27, West), (119, 30, West), (80, 27, South), (120, 26, South), ), ((122, 1, South), (105, 2, South), (104, 3, South), (103, 4, South), (102, 5, South), (99, 6, South), (100, 7, South), (31, 8, East), (26, 9, East), (0, 10, East), (0, 10, None), (0, 10, South), (26, 9, South), (31, 8, South), (30, 13, South), (25, 12, South), (13, 11, South), (15, 16, South), (24, 15, South), (29, 14, South), (28, 19, South), (23, 18, South), (17, 17, South), (19, 22, South), (22, 21, South), (27, 20, South), (86, 25, South), (83, 24, South), (21, 23, South), (80, 28, South), (120, 27, South), (121, 26, South), ), ((105, 1, South), (104, 2, South), (103, 3, South), (102, 4, South), (99, 5, South), (100, 6, South), (31, 13, East), (37, 8, East), (32, 9, East), (1, 10, East), (0, 11, North), (0, 11, None), (0, 11, East), (26, 12, East), (31, 13, South), (26, 12, South), (0, 11, South), (13, 16, South), (25, 15, South), (30, 14, South), (29, 19, South), (24, 18, South), (15, 17, South), (17, 22, South), (23, 21, South), (28, 20, South), (27, 25, South), (22, 24, South), (19, 23, South), (21, 28, South), (83, 27, South), (86, 26, South), ), ((86, 1, South), (27, 2, South), (28, 3, South), (29, 4, South), (30, 5, South), (31, 6, South), (26, 13, East), (32, 8, East), (1, 9, East), (0, 12, North), (1, 9, West), (0, 12, West), (0, 12, None), (0, 12, East), (26, 13, South), (0, 12, South), (13, 15, West), (15, 18, West), (13, 15, South), (25, 14, South), (24, 19, South), (15, 18, South), (17, 21, West), (19, 24, West), (17, 21, South), (23, 20, South), (22, 25, South), (19, 24, South), (21, 27, West), (80, 30, West), (21, 27, South), (83, 26, South), ), ((83, 1, South), (22, 2, South), (23, 3, South), (24, 4, South), (25, 5, South), (26, 6, South), (0, 13, East), (1, 8, East), (0, 13, North), (1, 8, West), (10, 9, West), (11, 12, West), (0, 13, West), (0, 13, None), (0, 13, South), (13, 14, West), (12, 15, West), (14, 18, West), (15, 19, West), (13, 14, South), (15, 19, South), (17, 20, West), (16, 21, West), (18, 24, West), (19, 25, West), (17, 20, South), (19, 25, South), (21, 26, West), (20, 27, West), (79, 30, West), (80, 31, West), (21, 26, South), ), ((22, 1, South), (23, 2, South), (24, 3, South), (25, 4, South), (26, 5, South), (0, 14, East), (1, 13, East), (2, 8, East), (1, 13, North), (2, 8, West), (9, 9, West), (10, 12, West), (1, 13, West), (0, 14, North), (0, 14, None), (0, 14, West), (11, 15, West), (12, 18, West), (13, 19, West), (0, 14, South), (13, 19, South), (15, 20, West), (14, 21, West), (16, 24, West), (17, 25, West), (15, 20, South), (17, 25, South), (19, 26, West), (18, 27, West), (20, 30, West), (21, 31, West), (19, 26, South), ), ((27, 1, South), (28, 2, South), (29, 3, South), (30, 4, South), (31, 5, South), (26, 14, East), (32, 13, East), (33, 8, East), (2, 9, East), (1, 12, North), (2, 9, West), (1, 12, West), (0, 15, North), (1, 12, East), (0, 15, East), (0, 15, None), (0, 15, West), (13, 18, West), (0, 15, South), (26, 14, South), (25, 19, South), (13, 18, South), (15, 21, West), (17, 24, West), (15, 21, South), (24, 20, South), (23, 25, South), (17, 24, South), (19, 27, West), (21, 30, West), (19, 27, South), (22, 26, South), ), ((104, 1, South), (103, 2, South), (102, 3, South), (99, 4, South), (100, 5, South), (31, 14, East), (37, 13, East), (38, 8, East), (33, 9, East), (2, 10, East), (1, 11, North), (0, 16, North), (1, 11, East), (32, 12, East), (26, 15, East), (0, 16, East), (0, 16, None), (0, 16, South), (26, 15, South), (31, 14, South), (30, 19, South), (25, 18, South), (13, 17, South), (15, 22, South), (24, 21, South), (29, 20, South), (28, 25, South), (23, 24, South), (17, 23, South), (19, 28, South), (22, 27, South), (27, 26, South), ), ((103, 1, South), (102, 2, South), (99, 3, South), (100, 4, South), (31, 19, East), (37, 14, East), (38, 13, East), (101, 8, East), (34, 9, East), (3, 10, East), (2, 11, North), (1, 16, North), (2, 11, East), (33, 12, East), (32, 15, East), (1, 16, East), (0, 17, North), (0, 17, None), (0, 17, East), (26, 18, East), (31, 19, South), (26, 18, South), (0, 17, South), (13, 22, South), (25, 21, South), (30, 20, South), (29, 25, South), (24, 24, South), (15, 23, South), (17, 28, South), (23, 27, South), (28, 26, South), ), ((28, 1, South), (29, 2, South), (30, 3, South), (31, 4, South), (26, 19, East), (32, 14, East), (33, 13, East), (34, 8, East), (3, 9, East), (2, 12, North), (3, 9, West), (2, 12, West), (1, 15, North), (2, 12, East), (1, 15, East), (0, 18, North), (1, 15, West), (0, 18, West), (0, 18, None), (0, 18, East), (26, 19, South), (0, 18, South), (13, 21, West), (15, 24, West), (13, 21, South), (25, 20, South), (24, 25, South), (15, 24, South), (17, 27, West), (19, 30, West), (17, 27, South), (23, 26, South), ), ((23, 1, South), (24, 2, South), (25, 3, South), (26, 4, South), (0, 19, East), (1, 14, East), (2, 13, East), (3, 8, East), (2, 13, North), (3, 8, West), (8, 9, West), (9, 12, West), (2, 13, West), (1, 14, North), (0, 19, North), (1, 14, West), (10, 15, West), (11, 18, West), (0, 19, West), (0, 19, None), (0, 19, South), (13, 20, West), (12, 21, West), (14, 24, West), (15, 25, West), (13, 20, South), (15, 25, South), (17, 26, West), (16, 27, West), (18, 30, West), (19, 31, West), (17, 26, South), ), ((24, 1, South), (25, 2, South), (26, 3, South), (0, 20, East), (1, 19, East), (2, 14, East), (3, 13, East), (4, 8, East), (3, 13, North), (4, 8, West), (7, 9, West), (8, 12, West), (3, 13, West), (2, 14, North), (1, 19, North), (2, 14, West), (9, 15, West), (10, 18, West), (1, 19, West), (0, 20, North), (0, 20, None), (0, 20, West), (11, 21, West), (12, 24, West), (13, 25, West), (0, 20, South), (13, 25, South), (15, 26, West), (14, 27, West), (16, 30, West), (17, 31, West), (15, 26, South), ), ((29, 1, South), (30, 2, South), (31, 3, South), (26, 20, East), (32, 19, East), (33, 14, East), (34, 13, East), (35, 8, East), (4, 9, East), (3, 12, North), (4, 9, West), (3, 12, West), (2, 15, North), (3, 12, East), (2, 15, East), (1, 18, North), (2, 15, West), (1, 18, West), (0, 21, North), (1, 18, East), (0, 21, East), (0, 21, None), (0, 21, West), (13, 24, West), (0, 21, South), (26, 20, South), (25, 25, South), (13, 24, South), (15, 27, West), (17, 30, West), (15, 27, South), (24, 26, South), ), ((102, 1, South), (99, 2, South), (100, 3, South), (31, 20, East), (37, 19, East), (38, 14, East), (101, 13, East), (123, 8, East), (35, 9, East), (4, 10, East), (3, 11, North), (2, 16, North), (3, 11, East), (34, 12, East), (33, 15, East), (2, 16, East), (1, 17, North), (0, 22, North), (1, 17, East), (32, 18, East), (26, 21, East), (0, 22, East), (0, 22, None), (0, 22, South), (26, 21, South), (31, 20, South), (30, 25, South), (25, 24, South), (13, 23, South), (15, 28, South), (24, 27, South), (29, 26, South), ), ((99, 1, South), (100, 2, South), (31, 25, East), (37, 20, East), (38, 19, East), (101, 14, East), (123, 13, East), (124, 8, East), (36, 9, East), (5, 10, East), (4, 11, North), (3, 16, North), (4, 11, East), (35, 12, East), (34, 15, East), (3, 16, East), (2, 17, North), (1, 22, North), (2, 17, East), (33, 18, East), (32, 21, East), (1, 22, East), (0, 23, North), (0, 23, None), (0, 23, East), (26, 24, East), (31, 25, South), (26, 24, South), (0, 23, South), (13, 28, South), (25, 27, South), (30, 26, South), ), ((30, 1, South), (31, 2, South), (26, 25, East), (32, 20, East), (33, 19, East), (34, 14, East), (35, 13, East), (36, 8, East), (5, 9, East), (4, 12, North), (5, 9, West), (4, 12, West), (3, 15, North), (4, 12, East), (3, 15, East), (2, 18, North), (3, 15, West), (2, 18, West), (1, 21, North), (2, 18, East), (1, 21, East), (0, 24, North), (1, 21, West), (0, 24, West), (0, 24, None), (0, 24, East), (26, 25, South), (0, 24, South), (13, 27, West), (15, 30, West), (13, 27, South), (25, 26, South), ), ((25, 1, South), (26, 2, South), (0, 25, East), (1, 20, East), (2, 19, East), (3, 14, East), (4, 13, East), (5, 8, East), (4, 13, North), (5, 8, West), (6, 9, West), (7, 12, West), (4, 13, West), (3, 14, North), (2, 19, North), (3, 14, West), (8, 15, West), (9, 18, West), (2, 19, West), (1, 20, North), (0, 25, North), (1, 20, West), (10, 21, West), (11, 24, West), (0, 25, West), (0, 25, None), (0, 25, South), (13, 26, West), (12, 27, West), (14, 30, West), (15, 31, West), (13, 26, South), ), ((26, 1, South), (0, 26, East), (1, 25, East), (2, 20, East), (3, 19, East), (4, 14, East), (5, 13, East), (40, 8, East), (5, 13, North), (40, 8, West), (41, 9, West), (6, 12, West), (5, 13, West), (4, 14, North), (3, 19, North), (4, 14, West), (7, 15, West), (8, 18, West), (3, 19, West), (2, 20, North), (1, 25, North), (2, 20, West), (9, 21, West), (10, 24, West), (1, 25, West), (0, 26, North), (0, 26, None), (0, 26, West), (11, 27, West), (12, 30, West), (13, 31, West), (0, 26, South), ), ((31, 1, South), (26, 26, East), (32, 25, East), (33, 20, East), (34, 19, East), (35, 14, East), (36, 13, East), (39, 8, East), (40, 9, East), (5, 12, North), (40, 9, West), (5, 12, West), (4, 15, North), (5, 12, East), (4, 15, East), (3, 18, North), (4, 15, West), (3, 18, West), (2, 21, North), (3, 18, East), (2, 21, East), (1, 24, North), (2, 21, West), (1, 24, West), (0, 27, North), (1, 24, East), (0, 27, East), (0, 27, None), (0, 27, West), (13, 30, West), (0, 27, South), (26, 26, South), ), ((100, 1, South), (31, 26, East), (37, 25, East), (38, 20, East), (101, 19, East), (123, 14, East), (124, 13, East), (125, 8, East), (39, 9, East), (40, 10, East), (5, 11, North), (4, 16, North), (5, 11, East), (36, 12, East), (35, 15, East), (4, 16, East), (3, 17, North), (2, 22, North), (3, 17, East), (34, 18, East), (33, 21, East), (2, 22, East), (1, 23, North), (0, 28, North), (1, 23, East), (32, 24, East), (26, 27, East), (0, 28, East), (0, 28, None), (0, 28, South), (26, 27, South), (31, 26, South), ), ((31, 31, East), (37, 26, East), (38, 25, East), (101, 20, East), (123, 19, East), (124, 14, East), (125, 13, East), (126, 8, East), (127, 9, East), (111, 10, East), (40, 11, North), (5, 16, North), (40, 11, East), (39, 12, East), (36, 15, East), (5, 16, East), (4, 17, North), (3, 22, North), (4, 17, East), (35, 18, East), (34, 21, East), (3, 22, East), (2, 23, North), (1, 28, North), (2, 23, East), (33, 24, East), (32, 27, East), (1, 28, East), (0, 29, North), (0, 29, None), (0, 29, East), (26, 30, East), ), ((26, 31, East), (32, 26, East), (33, 25, East), (34, 20, East), (35, 19, East), (36, 14, East), (39, 13, East), (127, 8, East), (111, 9, East), (40, 12, North), (111, 9, West), (40, 12, West), (5, 15, North), (40, 12, East), (5, 15, East), (4, 18, North), (5, 15, West), (4, 18, West), (3, 21, North), (4, 18, East), (3, 21, East), (2, 24, North), (3, 21, West), (2, 24, West), (1, 27, North), (2, 24, East), (1, 27, East), (0, 30, North), (1, 27, West), (0, 30, West), (0, 30, None), (0, 30, East), ), ((0, 31, East), (1, 26, East), (2, 25, East), (3, 20, East), (4, 19, East), (5, 14, East), (40, 13, East), (111, 8, East), (40, 13, North), (111, 8, West), (112, 9, West), (41, 12, West), (40, 13, West), (5, 14, North), (4, 19, North), (5, 14, West), (6, 15, West), (7, 18, West), (4, 19, West), (3, 20, North), (2, 25, North), (3, 20, West), (8, 21, West), (9, 24, West), (2, 25, West), (1, 26, North), (0, 31, North), (1, 26, West), (10, 27, West), (11, 30, West), (0, 31, West), (0, 31, None), ), )
V4 = (((1, North), (31, West), ), ((2, North), (0, South), (26, West), ), ((3, North), (1, South), (25, West), ), ((4, North), (2, South), (20, West), ), ((5, North), (3, South), (19, West), ), ((6, North), (4, South), (14, West), ), ((7, North), (5, South), (13, West), ), ((6, South), (8, West), ), ((7, East), (13, South), (9, West), ), ((8, East), (12, South), (10, West), ), ((9, East), (11, South), ), ((10, North), (12, East), (16, South), ), ((9, North), (13, East), (15, South), (11, West), ), ((8, North), (6, East), (14, South), (12, West), ), ((13, North), (5, East), (19, South), (15, West), ), ((12, North), (14, East), (18, South), (16, West), ), ((11, North), (15, East), (17, South), ), ((16, North), (18, East), (22, South), ), ((15, North), (19, East), (21, South), (17, West), ), ((14, North), (4, East), (20, South), (18, West), ), ((19, North), (3, East), (25, South), (21, West), ), ((18, North), (20, East), (24, South), (22, West), ), ((17, North), (21, East), (23, South), ), ((22, North), (24, East), (28, South), ), ((21, North), (25, East), (27, South), (23, West), ), ((20, North), (2, East), (26, South), (24, West), ), ((25, North), (1, East), (31, South), (27, West), ), ((24, North), (26, East), (30, South), (28, West), ), ((23, North), (27, East), (29, South), ), ((28, North), (30, East), ), ((27, North), (31, East), (29, West), ), ((26, North), (0, East), (30, West), ), )
D4 = ((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1), (1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 8, 7, 6, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2), (2, 1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3), (3, 2, 1, 0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4), (4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6, 7, 6, 5), (5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7, 8, 7, 6), (6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6, 7, 6, 5, 6, 7, 8, 9, 8, 7), (7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7, 8, 7, 6, 7, 8, 9, 10, 9, 8), (8, 7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6, 7, 6, 5, 6, 7, 8, 9, 8, 7), (9, 8, 7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4, 5, 4, 5, 6, 5, 6, 7, 6, 7, 8, 7, 8), (10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7, 8, 7, 6, 7, 8, 9), (9, 8, 7, 6, 5, 4, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6, 7, 6, 5, 6, 7, 8), (8, 7, 6, 5, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4, 5, 4, 5, 6, 5, 6, 7, 6, 7), (7, 6, 5, 4, 3, 2, 1, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7, 8, 7, 6), (6, 5, 4, 3, 2, 1, 2, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6, 7, 6, 5), (7, 6, 5, 4, 3, 2, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4, 5, 4, 5, 6, 5, 6), (8, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7), (7, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6), (6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4, 5, 4, 5), (5, 4, 3, 2, 1, 2, 3, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4), (4, 3, 2, 1, 2, 3, 4, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 4, 3), (5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4), (6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5), (5, 4, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4), (4, 3, 2, 3, 4, 5, 6, 7, 6, 5, 6, 5, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3), (3, 2, 1, 2, 3, 4, 5, 6, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2), (2, 1, 2, 3, 4, 5, 6, 7, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1), (3, 2, 3, 4, 5, 6, 7, 8, 7, 6, 7, 6, 5, 6, 5, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2), (4, 3, 4, 5, 6, 7, 8, 9, 8, 7, 6, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3), (3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2), (2, 3, 4, 5, 6, 7, 8, 9, 8, 7, 8, 7, 6, 7, 6, 5, 6, 5, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1), (1, 2, 3, 4, 5, 6, 7, 8, 7, 8, 9, 8, 7, 6, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0), )
def sow_4_0():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 4

def sow_4_1():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 5

def sow_4_2():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 6

def sow_4_3():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 7

def sow_4_4():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    return 8

def sow_4_5():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 9

def sow_4_6():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 10

def sow_4_7():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 11

def sow_4_8():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 12

def sow_4_9():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 13

def sow_4_10():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 14

def sow_4_11():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 15

def sow_4_12():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 16

def sow_4_13():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 17

def sow_4_14():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 18

def sow_4_15():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 19

def sow_4_16():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 20

def sow_4_17():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 21

def sow_4_18():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 22

def sow_4_19():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 23

def sow_4_20():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 24

def sow_4_21():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 25

def sow_4_22():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 26

def sow_4_23():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 27

def sow_4_24():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 28

def sow_4_25():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 29

def sow_4_26():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 30

def sow_4_27():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 31

def sow_4_28():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 0

def sow_4_29():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    return 1

def sow_4_30():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 2

def sow_4_31():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 3

W4 = (sow_4_0, sow_4_1, sow_4_2, sow_4_3, sow_4_4, sow_4_5, sow_4_6, sow_4_7, sow_4_8, sow_4_9, sow_4_10, sow_4_11, sow_4_12, sow_4_13, sow_4_14, sow_4_15, sow_4_16, sow_4_17, sow_4_18, sow_4_19, sow_4_20, sow_4_21, sow_4_22, sow_4_23, sow_4_24, sow_4_25, sow_4_26, sow_4_27, sow_4_28, sow_4_29, sow_4_30, sow_4_31, )
P5 = ((4, 0), (4, 1), (4, 2), (4, 3), (4, 4), (4, 5), (4, 6), (4, 7), (5, 7), (6, 7), (7, 7), (7, 6), (6, 6), (5, 6), (5, 5), (6, 5), (7, 5), (7, 4), (6, 4), (5, 4), (5, 3), (6, 3), (7, 3), (7, 2), (6, 2), (5, 2), (5, 1), (6, 1), (7, 1), (7, 0), (6, 0), (5, 0))
S5 = ((North, 1), (North, 2), (North, 3), (North, 4), (North, 5), (North, 6), (North, 7), (East, 8), (East, 9), (East, 10), (South, 11), (West, 12), (West, 13), (South, 14), (East, 15), (East, 16), (South, 17), (West, 18), (West, 19), (South, 20), (East, 21), (East, 22), (South, 23), (West, 24), (West, 25), (South, 26), (East, 27), (East, 28), (South, 29), (West, 30), (West, 31), (West, 0), )
R5 = (-1, -1, -1, -1, 0, 31, 30, 29, -1, -1, -1, -1, 1, 26, 27, 28, -1, -1, -1, -1, 2, 25, 24, 23, -1, -1, -1, -1, 3, 20, 21, 22, -1, -1, -1, -1, 4, 19, 18, 17, -1, -1, -1, -1, 5, 14, 15, 16, -1, -1, -1, -1, 6, 13, 12, 11, -1, -1, -1, -1, 7, 8, 9, 10)
H5 = (((0, 0, None), (0, 0, North), (1, 1, North), (2, 2, North), (3, 3, North), (4, 4, North), (5, 5, North), (40, 6, North), (111, 7, East), (127, 8, East), (126, 9, East), (125, 12, East), (39, 13, East), (40, 6, East), (5, 5, East), (36, 14, East), (124, 15, East), (123, 18, East), (35, 19, East), (4, 4, East), (3, 3, East), (34, 20, East), (101, 21, East), (38, 24, East), (33, 25, East), (2, 2, East), (1, 1, East), (32, 26, East), (37, 27, East), (31, 30, East), (26, 31, East), (0, 0, East), ), ((0, 1, South), (0, 1, None), (0, 1, North), (1, 2, North), (2, 3, North), (3, 4, North), (4, 5, North), (5, 6, North), (40, 7, East), (39, 8, East), (125, 9, East), (124, 12, East), (36, 13, East), (5, 6, East), (4, 5, East), (35, 14, East), (123, 15, East), (101, 18, East), (34, 19, East), (3, 4, East), (2, 3, East), (33, 20, East), (38, 21, East), (37, 24, East), (32, 25, East), (1, 2, East), (0, 1, East), (26, 26, East), (31, 27, East), (100, 28, South), (31, 27, South), (26, 26, South), ), ((13, 1, South), (0, 2, South), (0, 2, None), (0, 2, North), (1, 3, North), (2, 4, North), (3, 5, North), (4, 6, North), (5, 7, East), (36, 8, East), (124, 9, East), (123, 12, East), (35, 13, East), (4, 6, East), (3, 5, East), (34, 14, East), (101, 15, East), (38, 18, East), (33, 19, East), (2, 4, East), (1, 3, East), (32, 20, East), (37, 21, East), (31, 24, East), (26, 25, East), (0, 2, East), (26, 25, South), (31, 24, South), (100, 23, South), (99, 28, South), (30, 27, South), (25, 26, South), ), ((15, 1, South), (13, 2, South), (0, 3, South), (0, 3, None), (0, 3, North), (1, 4, North), (2, 5, North), (3, 6, North), (4, 7, East), (35, 8, East), (123, 9, East), (101, 12, East), (34, 13, East), (3, 6, East), (2, 5, East), (33, 14, East), (38, 15, East), (37, 18, East), (32, 19, East), (1, 4, East), (0, 3, East), (26, 20, East), (31, 21, East), (100, 22, South), (31, 21, South), (26, 20, South), (25, 25, South), (30, 24, South), (99, 23, South), (102, 28, South), (29, 27, South), (24, 26, South), ), ((17, 1, South), (15, 2, South), (13, 3, South), (0, 4, South), (0, 4, None), (0, 4, North), (1, 5, North), (2, 6, North), (3, 7, East), (34, 8, East), (101, 9, East), (38, 12, East), (33, 13, East), (2, 6, East), (1, 5, East), (32, 14, East), (37, 15, East), (31, 18, East), (26, 19, East), (0, 4, East), (26, 19, South), (31, 18, South), (100, 17, South), (99, 22, South), (30, 21, South), (25, 20, South), (24, 25, South), (29, 24, South), (102, 23, South), (103, 28, South), (28, 27, South), (23, 26, South), ), ((19, 1, South), (17, 2, South), (15, 3, South), (13, 4, South), (0, 5, South), (0, 5, None), (0, 5, North), (1, 6, North), (2, 7, East), (33, 8, East), (38, 9, East), (37, 12, East), (32, 13, East), (1, 6, East), (0, 5, East), (26, 14, East), (31, 15, East), (100, 16, South), (31, 15, South), (26, 14, South), (25, 19, South), (30, 18, South), (99, 17, South), (102, 22, South), (29, 21, South), (24, 20, South), (23, 25, South), (28, 24, South), (103, 23, South), (104, 28, South), (27, 27, South), (22, 26, South), ), ((21, 1, South), (19, 2, South), (17, 3, South), (15, 4, South), (13, 5, South), (0, 6, South), (0, 6, None), (0, 6, North), (1, 7, East), (32, 8, East), (37, 9, East), (31, 12, East), (26, 13, East), (0, 6, East), (26, 13, South), (31, 12, South), (100, 11, South), (99, 16, South), (30, 15, South), (25, 14, South), (24, 19, South), (29, 18, South), (102, 17, South), (103, 22, South), (28, 21, South), (23, 20, South), (22, 25, South), (27, 24, South), (104, 23, South), (105, 28, South), (86, 27, South), (83, 26, South), ), ((80, 1, South), (21, 2, South), (19, 3, South), (17, 4, South), (15, 5, South), (13, 6, South), (0, 7, South), (0, 7, None), (0, 7, East), (26, 8, East), (31, 9, East), (100, 10, South), (31, 9, South), (26, 8, South), (25, 13, South), (30, 12, South), (99, 11, South), (102, 16, South), (29, 15, South), (24, 14, South), (23, 19, South), (28, 18, South), (103, 17, South), (104, 22, South), (27, 21, South), (22, 20, South), (83, 25, South), (86, 24, South), (105, 23, South), (122, 28, South), (121, 27, South), (120, 26, South), ), ((119, 31, West), (80, 26, West), (21, 25, West), (19, 20, West), (17, 19, West), (15, 14, West), (13, 13, West), (0, 8, West), (0, 8, None), (0, 8, East), (26, 9, East), (31, 10, South), (26, 9, South), (0, 8, South), (13, 13, South), (25, 12, South), (30, 11, South), (29, 16, South), (24, 15, South), (15, 14, South), (17, 19, South), (23, 18, South), (28, 17, South), (27, 22, South), (22, 21, South), (19, 20, South), (21, 25, South), (83, 24, South), (86, 23, South), (121, 28, South), (120, 27, South), (80, 26, South), ), ((118, 31, West), (79, 26, West), (20, 25, West), (18, 20, West), (16, 19, West), (14, 14, West), (12, 13, West), (11, 8, West), (0, 9, West), (0, 9, None), (0, 9, East), (26, 10, South), (0, 9, South), (13, 12, West), (15, 15, West), (13, 12, South), (25, 11, South), (24, 16, South), (15, 15, South), (17, 18, West), (19, 21, West), (17, 18, South), (23, 17, South), (22, 22, South), (19, 21, South), (21, 24, West), (80, 27, West), (21, 24, South), (83, 23, South), (120, 28, South), (80, 27, South), (119, 30, West), ), ((117, 31, West), (116, 26, West), (115, 25, West), (114, 20, West), (106, 19, West), (62, 14, West), (53, 13, West), (42, 8, West), (11, 9, West), (0, 10, West), (0, 10, None), (0, 10, South), (13, 11, West), (12, 12, West), (14, 15, West), (15, 16, West), (13, 11, South), (15, 16, South), (17, 17, West), (16, 18, West), (18, 21, West), (19, 22, West), (17, 17, South), (19, 22, South), (21, 23, West), (20, 24, West), (79, 27, West), (80, 28, West), (21, 23, South), (80, 28, South), (119, 29, West), (118, 30, West), ), ((116, 31, West), (115, 26, West), (114, 25, West), (106, 20, West), (62, 19, West), (53, 14, West), (42, 13, West), (52, 8, West), (10, 9, West), (1, 10, West), (0, 11, North), (0, 11, None), (0, 11, West), (11, 12, West), (12, 15, West), (13, 16, West), (0, 11, South), (13, 16, South), (15, 17, West), (14, 18, West), (16, 21, West), (17, 22, West), (15, 17, South), (17, 22, South), (19, 23, West), (18, 24, West), (20, 27, West), (21, 28, West), (19, 23, South), (21, 28, South), (80, 29, West), (79, 30, West), ), ((79, 31, West), (20, 26, West), (18, 25, West), (16, 20, West), (14, 19, West), (12, 14, West), (11, 13, West), (10, 8, West), (1, 9, West), (0, 12, North), (1, 9, East), (0, 12, East), (0, 12, None), (0, 12, West), (13, 15, West), (0, 12, South), (26, 11, South), (25, 16, South), (13, 15, South), (15, 18, West), (17, 21, West), (15, 18, South), (24, 17, South), (23, 22, South), (17, 21, South), (19, 24, West), (21, 27, West), (19, 24, South), (22, 23, South), (83, 28, South), (21, 27, South), (80, 30, West), ), ((80, 31, West), (21, 26, West), (19, 25, West), (17, 20, West), (15, 19, West), (13, 14, West), (0, 13, West), (1, 8, West), (0, 13, North), (1, 8, East), (32, 9, East), (26, 12, East), (0, 13, East), (0, 13, None), (0, 13, South), (26, 12, South), (31, 11, South), (30, 16, South), (25, 15, South), (13, 14, South), (15, 19, South), (24, 18, South), (29, 17, South), (28, 22, South), (23, 21, South), (17, 20, South), (19, 25, South), (22, 24, South), (27, 23, South), (86, 28, South), (83, 27, South), (21, 26, South), ), ((21, 31, West), (19, 26, West), (17, 25, West), (15, 20, West), (13, 19, West), (0, 14, West), (1, 13, West), (2, 8, West), (1, 13, North), (2, 8, East), (33, 9, East), (32, 12, East), (1, 13, East), (0, 14, North), (0, 14, None), (0, 14, East), (26, 15, East), (31, 16, South), (26, 15, South), (0, 14, South), (13, 19, South), (25, 18, South), (30, 17, South), (29, 22, South), (24, 21, South), (15, 20, South), (17, 25, South), (23, 24, South), (28, 23, South), (27, 28, South), (22, 27, South), (19, 26, South), ), ((20, 31, West), (18, 26, West), (16, 25, West), (14, 20, West), (12, 19, West), (11, 14, West), (10, 13, West), (9, 8, West), (2, 9, West), (1, 12, North), (2, 9, East), (1, 12, East), (0, 15, North), (1, 12, West), (0, 15, West), (0, 15, None), (0, 15, East), (26, 16, South), (0, 15, South), (13, 18, West), (15, 21, West), (13, 18, South), (25, 17, South), (24, 22, South), (15, 21, South), (17, 24, West), (19, 27, West), (17, 24, South), (23, 23, South), (22, 28, South), (19, 27, South), (21, 30, West), ), ((115, 31, West), (114, 26, West), (106, 25, West), (62, 20, West), (53, 19, West), (42, 14, West), (52, 13, West), (51, 8, West), (9, 9, West), (2, 10, West), (1, 11, North), (0, 16, North), (1, 11, West), (10, 12, West), (11, 15, West), (0, 16, West), (0, 16, None), (0, 16, South), (13, 17, West), (12, 18, West), (14, 21, West), (15, 22, West), (13, 17, South), (15, 22, South), (17, 23, West), (16, 24, West), (18, 27, West), (19, 28, West), (17, 23, South), (19, 28, South), (21, 29, West), (20, 30, West), ), ((114, 31, West), (106, 26, West), (62, 25, West), (53, 20, West), (42, 19, West), (52, 14, West), (51, 13, West), (107, 8, West), (8, 9, West), (3, 10, West), (2, 11, North), (1, 16, North), (2, 11, West), (9, 12, West), (10, 15, West), (1, 16, West), (0, 17, North), (0, 17, None), (0, 17, West), (11, 18, West), (12, 21, West), (13, 22, West), (0, 17, South), (13, 22, South), (15, 23, West), (14, 24, West), (16, 27, West), (17, 28, West), (15, 23, South), (17, 28, South), (19, 29, West), (18, 30, West), ), ((18, 31, West), (16, 26, West), (14, 25, West), (12, 20, West), (11, 19, West), (10, 14, West), (9, 13, West), (8, 8, West), (3, 9, West), (2, 12, North), (3, 9, East), (2, 12, East), (1, 15, North), (2, 12, West), (1, 15, West), (0, 18, North), (1, 15, East), (0, 18, East), (0, 18, None), (0, 18, West), (13, 21, West), (0, 18, South), (26, 17, South), (25, 22, South), (13, 21, South), (15, 24, West), (17, 27, West), (15, 24, South), (24, 23, South), (23, 28, South), (17, 27, South), (19, 30, West), ), ((19, 31, West), (17, 26, West), (15, 25, West), (13, 20, West), (0, 19, West), (1, 14, West), (2, 13, West), (3, 8, West), (2, 13, North), (3, 8, East), (34, 9, East), (33, 12, East), (2, 13, East), (1, 14, North), (0, 19, North), (1, 14, East), (32, 15, East), (26, 18, East), (0, 19, East), (0, 19, None), (0, 19, South), (26, 18, South), (31, 17, South), (30, 22, South), (25, 21, South), (13, 20, South), (15, 25, South), (24, 24, South), (29, 23, South), (28, 28, South), (23, 27, South), (17, 26, South), ), ((17, 31, West), (15, 26, West), (13, 25, West), (0, 20, West), (1, 19, West), (2, 14, West), (3, 13, West), (4, 8, West), (3, 13, North), (4, 8, East), (35, 9, East), (34, 12, East), (3, 13, East), (2, 14, North), (1, 19, North), (2, 14, East), (33, 15, East), (32, 18, East), (1, 19, East), (0, 20, North), (0, 20, None), (0, 20, East), (26, 21, East), (31, 22, South), (26, 21, South), (0, 20, South), (13, 25, South), (25, 24, South), (30, 23, South), (29, 28, South), (24, 27, South), (15, 26, South), ), ((16, 31, West), (14, 26, West), (12, 25, West), (11, 20, West), (10, 19, West), (9, 14, West), (8, 13, West), (7, 8, West), (4, 9, West), (3, 12, North), (4, 9, East), (3, 12, East), (2, 15, North), (3, 12, West), (2, 15, West), (1, 18, North), (2, 15, East), (1, 18, East), (0, 21, North), (1, 18, West), (0, 21, West), (0, 21, None), (0, 21, East), (26, 22, South), (0, 21, South), (13, 24, West), (15, 27, West), (13, 24, South), (25, 23, South), (24, 28, South), (15, 27, South), (17, 30, West), ), ((106, 31, West), (62, 26, West), (53, 25, West), (42, 20, West), (52, 19, West), (51, 14, West), (107, 13, West), (108, 8, West), (7, 9, West), (4, 10, West), (3, 11, North), (2, 16, North), (3, 11, West), (8, 12, West), (9, 15, West), (2, 16, West), (1, 17, North), (0, 22, North), (1, 17, West), (10, 18, West), (11, 21, West), (0, 22, West), (0, 22, None), (0, 22, South), (13, 23, West), (12, 24, West), (14, 27, West), (15, 28, West), (13, 23, South), (15, 28, South), (17, 29, West), (16, 30, West), ), ((62, 31, West), (53, 26, West), (42, 25, West), (52, 20, West), (51, 19, West), (107, 14, West), (108, 13, West), (109, 8, West), (6, 9, West), (5, 10, West), (4, 11, North), (3, 16, North), (4, 11, West), (7, 12, West), (8, 15, West), (3, 16, West), (2, 17, North), (1, 22, North), (2, 17, West), (9, 18, West), (10, 21, West), (1, 22, West), (0, 23, North), (0, 23, None), (0, 23, West), (11, 24, West), (12, 27, West), (13, 28, West), (0, 23, South), (13, 28, South), (15, 29, West), (14, 30, West), ), ((14, 31, West), (12, 26, West), (11, 25, West), (10, 20, West), (9, 19, West), (8, 14, West), (7, 13, West), (6, 8, West), (5, 9, West), (4, 12, North), (5, 9, East), (4, 12, East), (3, 15, North), (4, 12, West), (3, 15, West), (2, 18, North), (3, 15, East), (2, 18, East), (1, 21, North), (2, 18, West), (1, 21, West), (0, 24, North), (1, 21, East), (0, 24, East), (0, 24, None), (0, 24, West), (13, 27, West), (0, 24, South), (26, 23, South), (25, 28, South), (13, 27, South), (15, 30, West), ), ((15, 31, West), (13, 26, West), (0, 25, West), (1, 20, West), (2, 19, West), (3, 14, West), (4, 13, West), (5, 8, West), (4, 13, North), (5, 8, East), (36, 9, East), (35, 12, East), (4, 13, East), (3, 14, North), (2, 19, North), (3, 14, East), (34, 15, East), (33, 18, East), (2, 19, East), (1, 20, North), (0, 25, North), (1, 20, East), (32, 21, East), (26, 24, East), (0, 25, East), (0, 25, None), (0, 25, South), (26, 24, South), (31, 23, South), (30, 28, South), (25, 27, South), (13, 26, South), ), ((13, 31, West), (0, 26, West), (1, 25, West), (2, 20, West), (3, 19, West), (4, 14, West), (5, 13, West), (40, 8, West), (5, 13, North), (40, 8, East), (39, 9, East), (36, 12, East), (5, 13, East), (4, 14, North), (3, 19, North), (4, 14, East), (35, 15, East), (34, 18, East), (3, 19, East), (2, 20, North), (1, 25, North), (2, 20, East), (33, 21, East), (32, 24, East), (1, 25, East), (0, 26, North), (0, 26, None), (0, 26, East), (26, 27, East), (31, 28, South), (26, 27, South), (0, 26, South), ), ((12, 31, West), (11, 26, West), (10, 25, West), (9, 20, West), (8, 19, West), (7, 14, West), (6, 13, West), (41, 8, West), (40, 9, West), (5, 12, North), (40, 9, East), (5, 12, East), (4, 15, North), (5, 12, West), (4, 15, West), (3, 18, North), (4, 15, East), (3, 18, East), (2, 21, North), (3, 18, West), (2, 21, West), (1, 24, North), (2, 21, East), (1, 24, East), (0, 27, North), (1, 24, West), (0, 27, West), (0, 27, None), (0, 27, East), (26, 28, South), (0, 27, South), (13, 30, West), ), ((53, 31, West), (42, 26, West), (52, 25, West), (51, 20, West), (107, 19, West), (108, 14, West), (109, 13, West), (110, 8, West), (41, 9, West), (40, 10, West), (5, 11, North), (4, 16, North), (5, 11, West), (6, 12, West), (7, 15, West), (4, 16, West), (3, 17, North), (2, 22, North), (3, 17, West), (8, 18, West), (9, 21, West), (2, 22, West), (1, 23, North), (0, 28, North), (1, 23, West), (10, 24, West), (11, 27, West), (0, 28, West), (0, 28, None), (0, 28, South), (13, 29, West), (12, 30, West), ), ((42, 31, West), (52, 26, West), (51, 25, West), (107, 20, West), (108, 19, West), (109, 14, West), (110, 13, West), (113, 8, West), (112, 9, West), (111, 10, West), (40, 11, North), (5, 16, North), (40, 11, West), (41, 12, West), (6, 15, West), (5, 16, West), (4, 17, North), (3, 22, North), (4, 17, West), (7, 18, West), (8, 21, West), (3, 22, West), (2, 23, North), (1, 28, North), (2, 23, West), (9, 24, West), (10, 27, West), (1, 28, West), (0, 29, North), (0, 29, None), (0, 29, West), (11, 30, West), ), ((11, 31, West), (10, 26, West), (9, 25, West), (8, 20, West), (7, 19, West), (6, 14, West), (41, 13, West), (112, 8, West), (111, 9, West), (40, 12, North), (111, 9, East), (40, 12, East), (5, 15, North), (40, 12, West), (5, 15, West), (4, 18, North), (5, 15, East), (4, 18, East), (3, 21, North), (4, 18, West), (3, 21, West), (2, 24, North), (3, 21, East), (2, 24, East), (1, 27, North), (2, 24, West), (1, 27, West), (0, 30, North), (1, 27, East), (0, 30, East), (0, 30, None), (0, 30, West), ), ((0, 31, West), (1, 26, West), (2, 25, West), (3, 20, West), (4, 19, West), (5, 14, West), (40, 13, West), (111, 8, West), (40, 13, North), (111, 8, East), (127, 9, East), (39, 12, East), (40, 13, East), (5, 14, North), (4, 19, North), (5, 14, East), (36, 15, East), (35, 18, East), (4, 19, East), (3, 20, North), (2, 25, North), (3, 20, East), (34, 21, East), (33, 24, East), (2, 25, East), (1, 26, North), (0, 31, North), (1, 26, East), (32, 27, East), (26, 30, East), (0, 31, East), (0, 31, None), ), )
V5 = (((1, North), (31, East), ), ((2, North), (26, East), (0, South), ), ((3, North), (25, East), (1, South), ), ((4, North), (20, East), (2, South), ), ((5, North), (19, East), (3, South), ), ((6, North), (14, East), (4, South), ), ((7, North), (13, East), (5, South), ), ((8, East), (6, South), ), ((9, East), (13, South), (7, West), ), ((10, East), (12, South), (8, West), ), ((11, South), (9, West), ), ((10, North), (16, South), (12, West), ), ((9, North), (11, East), (15, South), (13, West), ), ((8, North), (12, East), (14, South), (6, West), ), ((13, North), (15, East), (19, South), (5, West), ), ((12, North), (16, East), (18, South), (14, West), ), ((11, North), (17, South), (15, West), ), ((16, North), (22, South), (18, West), ), ((15, North), (17, East), (21, South), (19, West), ), ((14, North), (18, East), (20, South), (4, West), ), ((19, North), (21, East), (25, South), (3, West), ), ((18, North), (22, East), (24, South), (20, West), ), ((17, North), (23, South), (21, West), ), ((22, North), (28, South), (24, West), ), ((21, North), (23, East), (27, South), (25, West), ), ((20, North), (24, East), (26, South), (2, West), ), ((25, North), (27, East), (31, South), (1, West), ), ((24, North), (28, East), (30, South), (26, West), ), ((23, North), (29, South), (27, West), ), ((28, North), (30, West), ), ((27, North), (29, East), (31, West), ), ((26, North), (30, East), (0, West), ), )
D5 = ((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1), (1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 8, 7, 6, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2), (2, 1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3), (3, 2, 1, 0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4), (4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6, 7, 6, 5), (5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7, 8, 7, 6), (6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6, 7, 6, 5, 6, 7, 8, 9, 8, 7), (7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7, 8, 7, 6, 7, 8, 9, 10, 9, 8), (8, 7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6, 7, 6, 5, 6, 7, 8, 9, 8, 7), (9, 8, 7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4, 5, 4, 5, 6, 5, 6, 7, 6, 7, 8, 7, 8), (10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7, 8, 7, 6, 7, 8, 9), (9, 8, 7, 6, 5, 4, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6, 7, 6, 5, 6, 7, 8), (8, 7, 6, 5, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4, 5, 4, 5, 6, 5, 6, 7, 6, 7), (7, 6, 5, 4, 3, 2, 1, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7, 8, 7, 6), (6, 5, 4, 3, 2, 1, 2, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6, 7, 6, 5), (7, 6, 5, 4, 3, 2, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4, 5, 4, 5, 6, 5, 6), (8, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7), (7, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6), (6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4, 5, 4, 5), (5, 4, 3, 2, 1, 2, 3, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5, 6, 5, 4), (4, 3, 2, 1, 2, 3, 4, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 5, 4, 3), (5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4), (6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 3, 4, 5), (5, 4, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 4), (4, 3, 2, 3, 4, 5, 6, 7, 6, 5, 6, 5, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2, 3, 2, 3), (3, 2, 1, 2, 3, 4, 5, 6, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2), (2, 1, 2, 3, 4, 5, 6, 7, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2, 1), (3, 2, 3, 4, 5, 6, 7, 8, 7, 6, 7, 6, 5, 6, 5, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1, 2, 1, 2), (4, 3, 4, 5, 6, 7, 8, 9, 8, 7, 6, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 3), (3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 7, 8, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 3, 4, 3, 2, 1, 0, 1, 2), (2, 3, 4, 5, 6, 7, 8, 9, 8, 7, 8, 7, 6, 7, 6, 5, 6, 5, 4, 5, 4, 3, 4, 3, 2, 3, 2, 1, 2, 1, 0, 1), (1, 2, 3, 4, 5, 6, 7, 8, 7, 8, 9, 8, 7, 6, 5, 6, 7, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 1, 0), )
def sow_5_0():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 4

def sow_5_1():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 5

def sow_5_2():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 6

def sow_5_3():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 7

def sow_5_4():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    return 8

def sow_5_5():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 9

def sow_5_6():
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 10

def sow_5_7():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 11

def sow_5_8():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 12

def sow_5_9():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 13

def sow_5_10():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 14

def sow_5_11():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 15

def sow_5_12():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 16

def sow_5_13():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 17

def sow_5_14():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 18

def sow_5_15():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 19

def sow_5_16():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 20

def sow_5_17():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 21

def sow_5_18():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 22

def sow_5_19():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 23

def sow_5_20():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 24

def sow_5_21():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 25

def sow_5_22():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    return 26

def sow_5_23():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    return 27

def sow_5_24():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    return 28

def sow_5_25():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    return 29

def sow_5_26():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    return 30

def sow_5_27():
    plant(PUMPKIN)
    move(East)
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 31

def sow_5_28():
    plant(PUMPKIN)
    move(South)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    return 0

def sow_5_29():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    return 1

def sow_5_30():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 2

def sow_5_31():
    plant(PUMPKIN)
    move(West)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    plant(PUMPKIN)
    move(North)
    return 3

W5 = (sow_5_0, sow_5_1, sow_5_2, sow_5_3, sow_5_4, sow_5_5, sow_5_6, sow_5_7, sow_5_8, sow_5_9, sow_5_10, sow_5_11, sow_5_12, sow_5_13, sow_5_14, sow_5_15, sow_5_16, sow_5_17, sow_5_18, sow_5_19, sow_5_20, sow_5_21, sow_5_22, sow_5_23, sow_5_24, sow_5_25, sow_5_26, sow_5_27, sow_5_28, sow_5_29, sow_5_30, sow_5_31, )
def jump_0():
    return
def jump_1():
    move(North)
def jump_2():
    move(North)
    move(North)
def jump_3():
    move(North)
    move(North)
    move(North)
def jump_4():
    move(North)
    move(North)
    move(North)
    move(North)
def jump_5():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
def jump_6():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_7():
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_8():
    move(North)
    move(North)
    move(North)
    move(West)
def jump_9():
    move(North)
    move(North)
    move(West)
def jump_10():
    move(North)
    move(West)
def jump_11():
    move(West)
def jump_12():
    move(South)
    move(West)
def jump_13():
    move(South)
def jump_14():
    move(South)
    move(South)
    move(West)
def jump_15():
    move(South)
    move(South)
def jump_16():
    move(South)
    move(South)
    move(South)
    move(West)
def jump_17():
    move(South)
    move(South)
    move(South)
def jump_18():
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
def jump_19():
    move(South)
    move(South)
    move(South)
    move(South)
def jump_20():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
def jump_21():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_22():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_23():
    move(East)
    move(South)
    move(South)
    move(South)
def jump_24():
    move(East)
    move(South)
    move(South)
def jump_25():
    move(East)
    move(South)
def jump_26():
    move(East)
def jump_27():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_28():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
def jump_29():
    move(East)
    move(East)
    move(South)
    move(South)
def jump_30():
    move(East)
    move(East)
    move(South)
def jump_31():
    move(East)
    move(East)
def jump_32():
    move(North)
    move(East)
def jump_33():
    move(North)
    move(North)
    move(East)
def jump_34():
    move(North)
    move(North)
    move(North)
    move(East)
def jump_35():
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
def jump_36():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
def jump_37():
    move(North)
    move(East)
    move(East)
def jump_38():
    move(North)
    move(North)
    move(East)
    move(East)
def jump_39():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
def jump_40():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
def jump_41():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_42():
    move(West)
    move(West)
def jump_43():
    move(North)
    move(North)
    move(West)
    move(North)
def jump_44():
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
def jump_45():
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
def jump_46():
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
def jump_47():
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_48():
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_49():
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
    move(West)
def jump_50():
    move(North)
    move(North)
    move(West)
    move(North)
    move(West)
def jump_51():
    move(North)
    move(North)
    move(West)
    move(West)
def jump_52():
    move(North)
    move(West)
    move(West)
def jump_53():
    move(South)
    move(West)
    move(West)
def jump_54():
    move(North)
    move(West)
    move(North)
def jump_55():
    move(North)
    move(West)
    move(North)
    move(North)
def jump_56():
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
def jump_57():
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
def jump_58():
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_59():
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_60():
    move(North)
    move(West)
    move(North)
    move(North)
    move(West)
def jump_61():
    move(North)
    move(West)
    move(North)
    move(West)
def jump_62():
    move(South)
    move(South)
    move(West)
    move(West)
def jump_63():
    move(West)
    move(North)
def jump_64():
    move(West)
    move(North)
    move(North)
def jump_65():
    move(West)
    move(North)
    move(North)
    move(North)
def jump_66():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
def jump_67():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_68():
    move(West)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_69():
    move(West)
    move(North)
    move(North)
    move(West)
def jump_70():
    move(West)
    move(North)
    move(West)
def jump_71():
    move(East)
    move(South)
    move(East)
    move(South)
def jump_72():
    move(East)
    move(South)
    move(East)
def jump_73():
    move(South)
    move(East)
    move(South)
def jump_74():
    move(South)
    move(East)
def jump_75():
    move(South)
    move(South)
    move(East)
    move(South)
def jump_76():
    move(South)
    move(South)
    move(East)
def jump_77():
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_78():
    move(South)
    move(South)
    move(South)
    move(East)
def jump_79():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
def jump_80():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_81():
    move(South)
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_82():
    move(South)
    move(South)
    move(South)
    move(South)
    move(East)
def jump_83():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_84():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_85():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(East)
def jump_86():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_87():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_88():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(East)
def jump_89():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_90():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(East)
def jump_91():
    move(East)
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_92():
    move(East)
    move(South)
    move(South)
    move(South)
    move(East)
def jump_93():
    move(East)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_94():
    move(East)
    move(South)
    move(South)
    move(East)
def jump_95():
    move(East)
    move(East)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_96():
    move(East)
    move(East)
    move(South)
    move(South)
    move(East)
def jump_97():
    move(East)
    move(East)
    move(South)
    move(East)
    move(South)
def jump_98():
    move(East)
    move(East)
    move(South)
    move(East)
def jump_99():
    move(East)
    move(East)
    move(East)
    move(South)
def jump_100():
    move(East)
    move(East)
    move(East)
def jump_101():
    move(North)
    move(North)
    move(North)
    move(East)
    move(East)
def jump_102():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
def jump_103():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
def jump_104():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_105():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_106():
    move(South)
    move(South)
    move(South)
    move(West)
    move(West)
def jump_107():
    move(North)
    move(North)
    move(North)
    move(West)
    move(West)
def jump_108():
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
    move(West)
def jump_109():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
    move(West)
def jump_110():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
    move(West)
def jump_111():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
def jump_112():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_113():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
    move(West)
def jump_114():
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
    move(West)
def jump_115():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
    move(West)
def jump_116():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
    move(West)
def jump_117():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
    move(West)
def jump_118():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
def jump_119():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_120():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_121():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_122():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_123():
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
    move(East)
def jump_124():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
    move(East)
def jump_125():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
    move(East)
def jump_126():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
    move(East)
def jump_127():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
JUMPS = (jump_0, jump_1, jump_2, jump_3, jump_4, jump_5, jump_6, jump_7, jump_8, jump_9, jump_10, jump_11, jump_12, jump_13, jump_14, jump_15, jump_16, jump_17, jump_18, jump_19, jump_20, jump_21, jump_22, jump_23, jump_24, jump_25, jump_26, jump_27, jump_28, jump_29, jump_30, jump_31, jump_32, jump_33, jump_34, jump_35, jump_36, jump_37, jump_38, jump_39, jump_40, jump_41, jump_42, jump_43, jump_44, jump_45, jump_46, jump_47, jump_48, jump_49, jump_50, jump_51, jump_52, jump_53, jump_54, jump_55, jump_56, jump_57, jump_58, jump_59, jump_60, jump_61, jump_62, jump_63, jump_64, jump_65, jump_66, jump_67, jump_68, jump_69, jump_70, jump_71, jump_72, jump_73, jump_74, jump_75, jump_76, jump_77, jump_78, jump_79, jump_80, jump_81, jump_82, jump_83, jump_84, jump_85, jump_86, jump_87, jump_88, jump_89, jump_90, jump_91, jump_92, jump_93, jump_94, jump_95, jump_96, jump_97, jump_98, jump_99, jump_100, jump_101, jump_102, jump_103, jump_104, jump_105, jump_106, jump_107, jump_108, jump_109, jump_110, jump_111, jump_112, jump_113, jump_114, jump_115, jump_116, jump_117, jump_118, jump_119, jump_120, jump_121, jump_122, jump_123, jump_124, jump_125, jump_126, jump_127, )
ROUTES = ((P0, S0, R0, H0, V0, W0, D0), (P1, S1, R1, H1, V1, W1, D1), (P2, S2, R2, H2, V2, W2, D2), (P3, S3, R3, H3, V3, W3, D3), (P4, S4, R4, H4, V4, W4, D4), (P5, S5, R5, H5, V5, W5, D5), )

PUMPKIN = Entities.Pumpkin
DEAD = Entities.Dead_Pumpkin
TARGET = 200000000


def dispatch(lo, hi):
    if hi - lo == 1:
        work(JOBS[lo])
        return
    mid = (lo + hi) // 2
    child = spawn_drone(dispatch, mid, hi)
    dispatch(lo, mid)
    wait_for(child)


def cross_help(other_rank, points, pos, size, look, back, dx):
    x, y = points[pos]
    x += dx
    if x >= 0 and x < size and other_rank[x + size * y] >= 0:
        if get_entity_type(look) == DEAD:
            move(look)
            plant(PUMPKIN)
            move(back)


def get_w():
    t = get_time()
    if t >= 68:
        return 0.72
    if t >= 30:
        return 0.50
    return 0.25


def work(job):
    x, y, s, own_id, aux_id = job
    own = ROUTES[own_id]
    aux = ROUTES[aux_id]
    points = own[0]
    x0, y0 = points[0]
    walk_to(x + x0, y + y0)
    pos = 0
    cold = True
    w = get_w()
    entry = FIRST[own_id // 2][y0]
    child = spawn_drone(assist, entry - x0, aux, aux[2][entry + s * y0], True, w, s, own[2], False)
    while True:
        pos = half(own, pos, cold, w, s, child)
        if pos >= 0 and not has_finished(child):
            cross_help(aux[2], points, pos, s, East, West, 1)
        right = wait_for(child)
        if pos < 0 or not right or num_items(Items.Pumpkin) >= TARGET:
            return
        cx, cy = points[pos]
        w = get_w()
        entry = FIRST[own_id // 2][cy]
        child = spawn_drone(assist, entry - cx, aux, aux[2][entry + s * cy], False, w, s, own[2], True)
        harvest()
        cold = False


def assist(distance, route, pos, cold, w, s, other_rank, wait_harv):
    while distance:
        move(East)
        distance -= 1
    if wait_harv:
        while get_entity_type() == PUMPKIN:
            pass
    pos = half(route, pos, cold, w, s, None)
    if pos >= 0:
        cross_help(other_rank, route[0], pos, s, West, East, -1)
        return True
    return False


def walk_to(x, y):
    dx = (x - get_pos_x()) % 32
    dy = (y - get_pos_y()) % 32
    if dx > 16:
        for i in range(32 - dx):
            move(West)
    else:
        for i in range(dx):
            move(East)
    if dy > 16:
        for i in range(32 - dy):
            move(South)
    else:
        for i in range(dy):
            move(North)


def wet(w):
    water = get_water()
    if water < w and num_items(Items.Water) >= WATER_RESERVE:
        use_item(Items.Water)


def wet_tail():
    water = get_water()
    if water < 0.92:
        stock = num_items(Items.Water)
        if water < 0.48 and stock >= 64:
            use_item(Items.Water, 2)
        elif stock >= WATER_RESERVE:
            use_item(Items.Water)


def half(route, pos, cold, w, s, child):
    points, steps, rank, paths, nearby, warm, dist = route
    n = len(points)
    wave_t0 = get_time()
    due = {}
    pending = []
    if s != 7:
        if cold:
            for i in range(n):
                till()
                plant(PUMPKIN)
                step, pos = steps[pos]
                move(step)
        else:
            for i in range(n // 4):
                pos = warm[pos]()
            if n == 18:
                plant(PUMPKIN)
                step, pos = steps[pos]
                move(step)
                plant(PUMPKIN)
                step, pos = steps[pos]
                move(step)
        for i in range(n):
            if not can_harvest():
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                if get_water() < w and num_items(Items.Water) >= WATER_RESERVE:
                    use_item(Items.Water)
                due[pos] = True
                pending.append(pos)
            step, pos = steps[pos]
            move(step)
    else:
        if cold:
            for i in range(n):
                till()
                plant(PUMPKIN)
                step, extra, pos = steps[pos]
                move(step)
                if extra:
                    move(extra)
        else:
            for i in range(n // 4):
                pos = warm[pos]()
            for i in range(n % 4):
                plant(PUMPKIN)
                step, extra, pos = steps[pos]
                move(step)
                if extra:
                    move(extra)
        for i in range(n):
            if not can_harvest():
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                if get_water() < w and num_items(Items.Water) >= WATER_RESERVE:
                    use_item(Items.Water)
                due[pos] = True
                pending.append(pos)
            step, extra, pos = steps[pos]
            move(step)
            if extra:
                move(extra)
    return finish(pos, pending, due, paths, dist, w, s, child, wave_t0)


def finish(pos, pending, due, paths, dist, w, s, child, wave_t0):
    active = len(due)
    checks = 0
    while active:
        if get_time() >= 320 and checks == 0 and num_items(Items.Pumpkin) >= TARGET:
            return -1
        checks = (checks + 1) % 12
        if active == 1:
            target = pending[0]
            approach, near, look = paths[pos][target]
            if approach:
                JUMPS[approach]()
            pos = near
            if look:
                key = measure()
                if key != None and key == measure(look):
                    return pos
                move(look)
                pos = target
            return settle_last(pos, w, s, child, wave_t0)
        todo = {}
        for c in pending:
            todo[c] = True
        rest = []
        while todo:
            if len(todo) == 1:
                for target in todo:
                    break
            else:
                row = dist[pos]
                best = 100
                for c in todo:
                    sc = row[c]
                    if sc < best:
                        best = sc
                        target = c
            todo.pop(target)
            approach, near, look = paths[pos][target]
            if approach:
                JUMPS[approach]()
            pos = near
            if look:
                key = measure()
                if key != None and key == measure(look):
                    due.pop(target)
                    active -= 1
                    continue
                move(look)
                pos = target
            if active == 1:
                return settle_last(target, w, s, child, wave_t0)
            if can_harvest():
                due.pop(target)
                active -= 1
                continue
            if get_entity_type() == DEAD:
                plant(PUMPKIN)
                if active <= 2:
                    wet_tail()
                else:
                    wet(w)
            rest.append(target)
        pending = rest
    return pos


def settle_last(pos, w, s, child, wave_t0):
    doses = 0
    next_dose = get_time()
    stopped = 0
    late = 4.4
    if s == 6:
        late = 2.6
    elif s == 7:
        late = 3.5
    while not can_harvest():
        if doses == 0 and stopped == 0:
            wet_tail()
        if get_entity_type() == DEAD:
            plant(PUMPKIN)
            wet_tail()
            next_dose = get_time()
        now = get_time()
        if doses < FORCE_LIMIT and now >= next_dose:
            on_crit = False
            reserve = 16
            if child != None:
                if has_finished(child):
                    on_crit = True
                    reserve = 8
            elif now - wave_t0 >= late:
                on_crit = True
                reserve = 12
                if s != 8:
                    reserve = 20
            if on_crit and num_items(Items.Pumpkin) < 199500000:
                if num_items(Items.Fertilizer) >= reserve:
                    if use_item(Items.Fertilizer):
                        doses += 1
                    next_dose = get_time() + 0.06
                else:
                    next_dose = now + 0.25
        stopped += 1
        if stopped == 96:
            if get_time() >= 320 and num_items(Items.Pumpkin) >= TARGET:
                return -1
            stopped = 0
    return pos


if __name__ == "__main__":
    lb_pumpkins()
