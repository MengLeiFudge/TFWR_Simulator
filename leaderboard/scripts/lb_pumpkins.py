from __builtins__ import *
# 完整轮时间：5:45.167（2026-12-30 v18 Rust 固定 1–8 种子均值，8/8 全胜较 v17 省 3.106s；原版 C# seed 1 耗时 344.909s，较 v17 省 2.601s）。
# 生成自：leaderboard/research/lb_pumpkins/pumpkin_multi_gen.py
# 生成配置：leaderboard/research/lb_pumpkins/lb_pumpkins.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。

def lb_pumpkins():
    set_world_size(32)
    clear()
    dispatch(0, len(JOBS))

JOBS = ((0, 0, 6, 0, 1), (7, 0, 7, 2, 3), (15, 0, 8, 4, 5), (24, 0, 8, 4, 5), (0, 7, 7, 2, 3), (8, 8, 8, 4, 5), (16, 16, 8, 4, 5), (17, 9, 6, 0, 1), (9, 17, 6, 0, 1), (25, 18, 7, 2, 3), (24, 9, 8, 4, 5), (0, 15, 8, 4, 5), (0, 24, 8, 4, 5), (9, 24, 8, 4, 5), (18, 25, 7, 2, 3), (26, 26, 6, 0, 1))
FIRST = ((3, 3, 3, 3, 3, 3), (4, 4, 4, 4, 3, 3, 3), (4, 4, 4, 4, 4, 4, 4, 4))
BOUND_DT = (3.803, 3.6165, 3.4447, 3.2864, 3.1403, 3.0051, 2.8799, 2.7638, 2.6558, 2.5553, 2.4616, 2.3739, 2.2919, 2.2151, 2.1429, 2.075, 2.0111, 1.9509, 1.8939, 1.8401, 1.7891, 1.7407, 1.6948, 1.6512, 1.6097, 1.5702, 1.5325, 1.4965, 1.4622, 1.4293, 1.3978, 1.3678, 1.3389, 1.3111, 1.2845, 1.259, 1.2344, 1.2107, 1.1879, 1.166, 1.1448, 1.1243, 1.1046, 1.0855, 1.0672, 1.0494, 1.0321, 1.0154, 0.9992, 0.9836, 0.9685, 0.9537, 0.9395, 0.9256, 0.9121, 0.899, 0.8863, 0.8739, 0.8619, 0.8502, 0.8388, 0.8277, 0.8169, 0.8063, 0.7961)
WATER_RESERVE = 24
FORCE_LIMIT = 3
P0 = ((1, 0), (0, 0), (0, 1), (1, 1), (1, 2), (0, 2), (0, 3), (1, 3), (1, 4), (0, 4), (0, 5), (1, 5), (2, 5), (2, 4), (2, 3), (2, 2), (2, 1), (2, 0))
S0 = ((West, 1), (North, 2), (East, 3), (North, 4), (West, 5), (North, 6), (East, 7), (North, 8), (West, 9), (North, 10), (East, 11), (East, 12), (South, 13), (South, 14), (South, 15), (South, 16), (South, 17), (West, 0), )
R0 = (1, 0, 17, -1, -1, -1, 2, 3, 16, -1, -1, -1, 5, 4, 15, -1, -1, -1, 6, 7, 14, -1, -1, -1, 9, 8, 13, -1, -1, -1, 10, 11, 12, -1, -1, -1)
H0 = (((0, 0, None), (0, 0, West), (1, 3, West), (0, 0, North), (1, 3, North), (2, 4, West), (3, 7, West), (2, 4, North), (3, 7, North), (4, 8, West), (5, 11, West), (4, 8, North), (5, 11, East), (4, 8, East), (3, 7, East), (2, 4, East), (1, 3, East), (0, 0, East), ), ((0, 1, East), (0, 1, None), (0, 1, North), (1, 2, East), (2, 5, East), (1, 2, North), (2, 5, North), (3, 6, East), (4, 9, East), (3, 6, North), (4, 9, North), (5, 10, East), (6, 11, East), (7, 8, East), (8, 7, East), (9, 4, East), (10, 3, East), (11, 0, East), ), ((11, 3, South), (0, 2, South), (0, 2, None), (0, 2, East), (1, 5, East), (0, 2, North), (1, 5, North), (2, 6, East), (3, 9, East), (2, 6, North), (3, 9, North), (4, 10, East), (7, 11, East), (8, 8, East), (9, 7, East), (10, 4, East), (11, 3, East), (12, 16, South), ), ((0, 3, South), (13, 0, West), (0, 3, West), (0, 3, None), (0, 3, North), (1, 4, West), (2, 7, West), (1, 4, North), (2, 7, North), (3, 8, West), (4, 11, West), (3, 8, North), (4, 11, East), (3, 8, East), (2, 7, East), (1, 4, East), (0, 3, East), (11, 16, South), ), ((13, 3, South), (14, 0, West), (13, 3, West), (0, 4, South), (0, 4, None), (0, 4, West), (1, 7, West), (0, 4, North), (1, 7, North), (2, 8, West), (3, 11, West), (2, 8, North), (3, 11, East), (2, 8, East), (1, 7, East), (0, 4, East), (11, 15, South), (15, 16, South), ), ((15, 3, South), (13, 2, South), (0, 5, South), (11, 4, South), (0, 5, East), (0, 5, None), (0, 5, North), (1, 6, East), (2, 9, East), (1, 6, North), (2, 9, North), (3, 10, East), (8, 11, East), (9, 8, East), (10, 7, East), (11, 4, East), (12, 15, South), (16, 16, South), ), ((17, 3, South), (14, 2, South), (13, 5, South), (15, 4, South), (11, 7, South), (0, 6, South), (0, 6, None), (0, 6, East), (1, 9, East), (0, 6, North), (1, 9, North), (2, 10, East), (9, 11, East), (10, 8, East), (11, 7, East), (12, 14, South), (16, 15, South), (18, 16, South), ), ((14, 3, South), (19, 0, West), (14, 3, West), (13, 4, South), (0, 7, South), (13, 4, West), (0, 7, West), (0, 7, None), (0, 7, North), (1, 8, West), (2, 11, West), (1, 8, North), (2, 11, East), (1, 8, East), (0, 7, East), (11, 14, South), (15, 15, South), (17, 16, South), ), ((19, 3, South), (20, 0, West), (19, 3, West), (14, 4, South), (13, 7, South), (14, 4, West), (13, 7, West), (0, 8, South), (0, 8, None), (0, 8, West), (1, 11, West), (0, 8, North), (1, 11, East), (0, 8, East), (11, 13, South), (15, 14, South), (17, 15, South), (21, 16, South), ), ((21, 3, South), (19, 2, South), (14, 5, South), (17, 4, South), (15, 7, South), (13, 6, South), (0, 9, South), (11, 8, South), (0, 9, East), (0, 9, None), (0, 9, North), (1, 10, East), (10, 11, East), (11, 8, East), (12, 13, South), (16, 14, South), (18, 15, South), (22, 16, South), ), ((23, 3, South), (20, 2, South), (19, 5, South), (21, 4, South), (17, 7, South), (14, 6, South), (13, 9, South), (15, 8, South), (11, 11, South), (0, 10, South), (0, 10, None), (0, 10, East), (11, 11, East), (12, 12, South), (16, 13, South), (18, 14, South), (22, 15, South), (24, 16, South), ), ((20, 3, South), (25, 0, West), (20, 3, West), (19, 4, South), (14, 7, South), (19, 4, West), (14, 7, West), (13, 8, South), (0, 11, South), (13, 8, West), (0, 11, West), (0, 11, None), (0, 11, East), (11, 12, South), (15, 13, South), (17, 14, South), (21, 15, South), (23, 16, South), ), ((25, 17, West), (26, 0, West), (27, 3, West), (20, 16, West), (19, 15, West), (28, 4, West), (29, 7, West), (14, 14, West), (13, 13, West), (30, 8, West), (31, 11, West), (0, 12, West), (0, 12, None), (0, 12, South), (13, 13, South), (14, 14, South), (19, 15, South), (20, 16, South), ), ((20, 17, West), (27, 0, West), (28, 3, West), (19, 16, West), (14, 15, West), (29, 4, West), (30, 7, West), (13, 14, West), (0, 13, West), (31, 8, West), (32, 11, West), (1, 12, West), (0, 13, North), (0, 13, None), (0, 13, South), (13, 14, South), (14, 15, South), (19, 16, South), ), ((19, 17, West), (28, 0, West), (29, 3, West), (14, 16, West), (13, 15, West), (30, 4, West), (31, 7, West), (0, 14, West), (1, 13, West), (32, 8, West), (33, 11, West), (2, 12, West), (1, 13, North), (0, 14, North), (0, 14, None), (0, 14, South), (13, 15, South), (14, 16, South), ), ((14, 17, West), (29, 0, West), (30, 3, West), (13, 16, West), (0, 15, West), (31, 4, West), (32, 7, West), (1, 14, West), (2, 13, West), (33, 8, West), (34, 11, West), (3, 12, West), (2, 13, North), (1, 14, North), (0, 15, North), (0, 15, None), (0, 15, South), (13, 16, South), ), ((13, 17, West), (30, 0, West), (31, 3, West), (0, 16, West), (1, 15, West), (32, 4, West), (33, 7, West), (2, 14, West), (3, 13, West), (34, 8, West), (35, 11, West), (4, 12, West), (3, 13, North), (2, 14, North), (1, 15, North), (0, 16, North), (0, 16, None), (0, 16, South), ), ((0, 17, West), (31, 0, West), (32, 3, West), (1, 16, West), (2, 15, West), (33, 4, West), (34, 7, West), (3, 14, West), (4, 13, West), (35, 8, West), (36, 11, West), (5, 12, West), (4, 13, North), (3, 14, North), (2, 15, North), (1, 16, North), (0, 17, North), (0, 17, None), ), )
U0 = ((1, West, 3, North, None, 2, North, None, 1), (0, East, 2, North, None, 3, North, None, 0), (3, East, 5, North, None, 4, North, None, 1), (2, West, 4, North, None, 5, North, None, 0), (5, West, 7, North, None, 6, North, None, 1), (4, East, 6, North, None, 7, North, None, 0), (7, East, 9, North, None, 8, North, None, 1), (6, West, 8, North, None, 9, North, None, 0), (9, West, 11, North, None, 10, North, None, 1), (8, East, 10, North, None, 11, North, None, 0), (11, East, 12, East, East, 12, East, None, 1), (10, West, 12, East, None, 12, East, East, 0), None, None, None, None, None, None, )
D0 = ((99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 5, 4, 3, 2, 1), (1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 5, 4, 3, 2), (2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 4, 3, 2, 3), (1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 4, 3, 2, 1, 2), (2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 3, 2, 1, 2, 3), (3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 3, 2, 3, 4), (4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 5), (3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 2, 1, 2, 3, 4), (4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 1, 2, 3, 4, 5), (5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 6), (6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 3, 4, 5, 6, 7), (5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 4, 5, 6), (6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 3, 4, 5), (5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2, 1, 99, 1, 2, 3, 4), (4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3, 2, 1, 99, 1, 2, 3), (3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 2, 1, 99, 1, 2), (2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 4, 3, 2, 1, 99, 1), (1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 5, 4, 3, 2, 1, 99), )
def sow_0_0(bounds):
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 6

def sow_0_1(bounds):
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 7

def sow_0_2(bounds):
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 8

def sow_0_3(bounds):
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 9

def sow_0_4(bounds):
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 10

def sow_0_5(bounds):
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 11

def sow_0_6(bounds):
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 12

def sow_0_7(bounds):
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 13

def sow_0_8(bounds):
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 14

def sow_0_9(bounds):
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 15

def sow_0_10(bounds):
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 16

def sow_0_11(bounds):
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 17

def sow_0_12(bounds):
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 0

def sow_0_13(bounds):
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 1

def sow_0_14(bounds):
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 2

def sow_0_15(bounds):
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 3

def sow_0_16(bounds):
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 4

def sow_0_17(bounds):
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 5

W0 = (sow_0_0, sow_0_1, sow_0_2, sow_0_3, sow_0_4, sow_0_5, sow_0_6, sow_0_7, sow_0_8, sow_0_9, sow_0_10, sow_0_11, sow_0_12, sow_0_13, sow_0_14, sow_0_15, sow_0_16, sow_0_17, )
P1 = ((4, 0), (5, 0), (5, 1), (4, 1), (4, 2), (5, 2), (5, 3), (4, 3), (4, 4), (5, 4), (5, 5), (4, 5), (3, 5), (3, 4), (3, 3), (3, 2), (3, 1), (3, 0))
S1 = ((East, 1), (North, 2), (West, 3), (North, 4), (East, 5), (North, 6), (West, 7), (North, 8), (East, 9), (North, 10), (West, 11), (West, 12), (South, 13), (South, 14), (South, 15), (South, 16), (South, 17), (East, 0), )
R1 = (-1, -1, -1, 17, 0, 1, -1, -1, -1, 16, 3, 2, -1, -1, -1, 15, 4, 5, -1, -1, -1, 14, 7, 6, -1, -1, -1, 13, 8, 9, -1, -1, -1, 12, 11, 10)
H1 = (((0, 0, None), (0, 0, East), (1, 3, East), (0, 0, North), (1, 3, North), (2, 4, East), (3, 7, East), (2, 4, North), (3, 7, North), (4, 8, East), (5, 11, East), (4, 8, North), (5, 11, West), (4, 8, West), (3, 7, West), (2, 4, West), (1, 3, West), (0, 0, West), ), ((0, 1, West), (0, 1, None), (0, 1, North), (1, 2, West), (2, 5, West), (1, 2, North), (2, 5, North), (3, 6, West), (4, 9, West), (3, 6, North), (4, 9, North), (5, 10, West), (36, 11, West), (35, 8, West), (34, 7, West), (33, 4, West), (32, 3, West), (31, 0, West), ), ((13, 1, West), (0, 2, South), (0, 2, None), (0, 2, West), (1, 5, West), (0, 2, North), (1, 5, North), (2, 6, West), (3, 9, West), (2, 6, North), (3, 9, North), (4, 10, West), (35, 11, West), (34, 8, West), (33, 7, West), (32, 4, West), (31, 3, West), (30, 0, West), ), ((0, 3, South), (11, 2, South), (0, 3, East), (0, 3, None), (0, 3, North), (1, 4, East), (2, 7, East), (1, 4, North), (2, 7, North), (3, 8, East), (4, 11, East), (3, 8, North), (4, 11, West), (3, 8, West), (2, 7, West), (1, 4, West), (0, 3, West), (13, 0, West), ), ((13, 3, South), (15, 2, South), (11, 5, South), (0, 4, South), (0, 4, None), (0, 4, East), (1, 7, East), (0, 4, North), (1, 7, North), (2, 8, East), (3, 11, East), (2, 8, North), (3, 11, West), (2, 8, West), (1, 7, West), (0, 4, West), (13, 3, West), (14, 0, West), ), ((14, 1, West), (13, 2, South), (0, 5, South), (13, 2, West), (0, 5, West), (0, 5, None), (0, 5, North), (1, 6, West), (2, 9, West), (1, 6, North), (2, 9, North), (3, 10, West), (34, 11, West), (33, 8, West), (32, 7, West), (31, 4, West), (30, 3, West), (29, 0, West), ), ((19, 1, West), (14, 2, South), (13, 5, South), (14, 2, West), (13, 5, West), (0, 6, South), (0, 6, None), (0, 6, West), (1, 9, West), (0, 6, North), (1, 9, North), (2, 10, West), (33, 11, West), (32, 8, West), (31, 7, West), (30, 4, West), (29, 3, West), (28, 0, West), ), ((14, 3, South), (17, 2, South), (15, 5, South), (13, 4, South), (0, 7, South), (11, 6, South), (0, 7, East), (0, 7, None), (0, 7, North), (1, 8, East), (2, 11, East), (1, 8, North), (2, 11, West), (1, 8, West), (0, 7, West), (13, 4, West), (14, 3, West), (19, 0, West), ), ((19, 3, South), (21, 2, South), (17, 5, South), (14, 4, South), (13, 7, South), (15, 6, South), (11, 9, South), (0, 8, South), (0, 8, None), (0, 8, East), (1, 11, East), (0, 8, North), (1, 11, West), (0, 8, West), (13, 7, West), (14, 4, West), (19, 3, West), (20, 0, West), ), ((20, 1, West), (19, 2, South), (14, 5, South), (19, 2, West), (14, 5, West), (13, 6, South), (0, 9, South), (13, 6, West), (0, 9, West), (0, 9, None), (0, 9, North), (1, 10, West), (32, 11, West), (31, 8, West), (30, 7, West), (29, 4, West), (28, 3, West), (27, 0, West), ), ((25, 1, West), (20, 2, South), (19, 5, South), (20, 2, West), (19, 5, West), (14, 6, South), (13, 9, South), (14, 6, West), (13, 9, West), (0, 10, South), (0, 10, None), (0, 10, West), (31, 11, West), (30, 8, West), (29, 7, West), (28, 4, West), (27, 3, West), (26, 0, West), ), ((20, 3, South), (23, 2, South), (21, 5, South), (19, 4, South), (14, 7, South), (17, 6, South), (15, 9, South), (13, 8, South), (0, 11, South), (11, 10, South), (0, 11, East), (0, 11, None), (0, 11, West), (13, 8, West), (14, 7, West), (19, 4, West), (20, 3, West), (25, 0, West), ), ((23, 3, South), (24, 2, South), (22, 5, South), (21, 4, South), (17, 7, South), (18, 6, South), (16, 9, South), (15, 8, South), (11, 11, South), (12, 10, South), (11, 11, East), (0, 12, East), (0, 12, None), (0, 12, South), (13, 13, South), (14, 14, South), (19, 15, South), (20, 16, South), ), ((21, 3, South), (22, 2, South), (18, 5, South), (17, 4, South), (15, 7, South), (16, 6, South), (12, 9, South), (11, 8, South), (0, 13, East), (11, 8, East), (10, 11, East), (1, 12, East), (0, 13, North), (0, 13, None), (0, 13, South), (13, 14, South), (14, 15, South), (19, 16, South), ), ((17, 3, South), (18, 2, South), (16, 5, South), (15, 4, South), (11, 7, South), (12, 6, South), (11, 7, East), (0, 14, East), (1, 13, East), (10, 8, East), (9, 11, East), (2, 12, East), (1, 13, North), (0, 14, North), (0, 14, None), (0, 14, South), (13, 15, South), (14, 16, South), ), ((15, 3, South), (16, 2, South), (12, 5, South), (11, 4, South), (0, 15, East), (11, 4, East), (10, 7, East), (1, 14, East), (2, 13, East), (9, 8, East), (8, 11, East), (3, 12, East), (2, 13, North), (1, 14, North), (0, 15, North), (0, 15, None), (0, 15, South), (13, 16, South), ), ((11, 3, South), (12, 2, South), (11, 3, East), (0, 16, East), (1, 15, East), (10, 4, East), (9, 7, East), (2, 14, East), (3, 13, East), (8, 8, East), (7, 11, East), (4, 12, East), (3, 13, North), (2, 14, North), (1, 15, North), (0, 16, North), (0, 16, None), (0, 16, South), ), ((0, 17, East), (11, 0, East), (10, 3, East), (1, 16, East), (2, 15, East), (9, 4, East), (8, 7, East), (3, 14, East), (4, 13, East), (7, 8, East), (6, 11, East), (5, 12, East), (4, 13, North), (3, 14, North), (2, 15, North), (1, 16, North), (0, 17, North), (0, 17, None), ), )
U1 = ((1, East, 3, North, None, 2, North, None, 1), (0, West, 2, North, None, 3, North, None, 0), (3, West, 5, North, None, 4, North, None, 1), (2, East, 4, North, None, 5, North, None, 0), (5, East, 7, North, None, 6, North, None, 1), (4, West, 6, North, None, 7, North, None, 0), (7, West, 9, North, None, 8, North, None, 1), (6, East, 8, North, None, 9, North, None, 0), (9, East, 11, North, None, 10, North, None, 1), (8, West, 10, North, None, 11, North, None, 0), (11, West, 12, West, West, 12, West, None, 1), (10, East, 12, West, None, 12, West, West, 0), None, None, None, None, None, None, )
D1 = ((99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 5, 4, 3, 2, 1), (1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 5, 4, 3, 2), (2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 4, 3, 2, 3), (1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 4, 3, 2, 1, 2), (2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 3, 2, 1, 2, 3), (3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 3, 2, 3, 4), (4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 5), (3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 2, 1, 2, 3, 4), (4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 1, 2, 3, 4, 5), (5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 6), (6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 3, 4, 5, 6, 7), (5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 4, 5, 6), (6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 3, 4, 5), (5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2, 1, 99, 1, 2, 3, 4), (4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3, 2, 1, 99, 1, 2, 3), (3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 2, 1, 99, 1, 2), (2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 4, 3, 2, 1, 99, 1), (1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 5, 4, 3, 2, 1, 99), )
def sow_1_0(bounds):
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 6

def sow_1_1(bounds):
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 7

def sow_1_2(bounds):
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 8

def sow_1_3(bounds):
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 9

def sow_1_4(bounds):
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 10

def sow_1_5(bounds):
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 11

def sow_1_6(bounds):
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 12

def sow_1_7(bounds):
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 13

def sow_1_8(bounds):
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 14

def sow_1_9(bounds):
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 15

def sow_1_10(bounds):
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 16

def sow_1_11(bounds):
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 17

def sow_1_12(bounds):
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 0

def sow_1_13(bounds):
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 1

def sow_1_14(bounds):
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 2

def sow_1_15(bounds):
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 3

def sow_1_16(bounds):
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 4

def sow_1_17(bounds):
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 5

W1 = (sow_1_0, sow_1_1, sow_1_2, sow_1_3, sow_1_4, sow_1_5, sow_1_6, sow_1_7, sow_1_8, sow_1_9, sow_1_10, sow_1_11, sow_1_12, sow_1_13, sow_1_14, sow_1_15, sow_1_16, sow_1_17, )
P2 = ((2, 6), (2, 5), (2, 4), (2, 3), (3, 3), (3, 2), (2, 2), (2, 1), (3, 1), (3, 0), (2, 0), (1, 0), (0, 0), (0, 1), (1, 1), (1, 2), (0, 2), (0, 3), (1, 3), (1, 4), (0, 4), (0, 5), (1, 5), (1, 6), (0, 6))
S2 = ((South, None, 1), (South, None, 2), (South, None, 3), (East, None, 4), (South, None, 5), (West, None, 6), (South, None, 7), (East, None, 8), (South, None, 9), (West, None, 10), (West, None, 11), (West, None, 12), (North, None, 13), (East, None, 14), (North, None, 15), (West, None, 16), (North, None, 17), (East, None, 18), (North, None, 19), (West, None, 20), (North, None, 21), (East, None, 22), (North, None, 23), (West, None, 24), (East, East, 0), )
R2 = (12, 11, 10, 9, -1, -1, -1, 13, 14, 7, 8, -1, -1, -1, 16, 15, 6, 5, -1, -1, -1, 17, 18, 3, 4, -1, -1, -1, 20, 19, 2, -1, -1, -1, -1, 21, 22, 1, -1, -1, -1, -1, 24, 23, 0, -1, -1, -1, -1)
H2 = (((0, 0, None), (0, 0, South), (13, 1, South), (14, 2, South), (19, 3, East), (37, 4, South), (19, 3, South), (20, 6, South), (38, 5, South), (39, 8, South), (25, 7, South), (40, 10, West), (41, 11, West), (26, 14, West), (25, 7, West), (20, 6, West), (27, 15, West), (28, 18, West), (19, 3, West), (14, 2, West), (29, 19, West), (30, 22, West), (13, 1, West), (0, 0, West), (31, 23, West), ), ((0, 1, North), (0, 1, None), (0, 1, South), (13, 2, South), (14, 3, East), (42, 4, South), (14, 3, South), (19, 6, South), (43, 5, South), (44, 8, South), (20, 7, South), (25, 10, West), (26, 11, West), (27, 14, West), (20, 7, West), (19, 6, West), (28, 15, West), (29, 18, West), (14, 3, West), (13, 2, West), (30, 19, West), (31, 22, West), (0, 1, West), (1, 0, West), (32, 23, West), ), ((1, 1, North), (0, 2, North), (0, 2, None), (0, 2, South), (13, 3, East), (45, 4, South), (13, 3, South), (14, 6, South), (46, 5, South), (47, 8, South), (19, 7, South), (20, 10, West), (27, 11, West), (28, 14, West), (19, 7, West), (14, 6, West), (29, 15, West), (30, 18, West), (13, 3, West), (0, 2, West), (31, 19, West), (32, 22, West), (1, 1, West), (2, 0, West), (33, 23, West), ), ((2, 1, North), (1, 2, North), (0, 3, North), (0, 3, None), (0, 3, East), (11, 4, South), (0, 3, South), (13, 6, South), (15, 5, South), (17, 8, South), (14, 7, South), (19, 10, West), (28, 11, West), (29, 14, West), (14, 7, West), (13, 6, West), (30, 15, West), (31, 18, West), (0, 3, West), (1, 2, West), (32, 19, West), (33, 22, West), (2, 1, West), (3, 0, West), (34, 23, West), ), ((48, 1, North), (49, 2, North), (31, 3, North), (0, 4, West), (0, 4, None), (0, 4, South), (13, 5, West), (14, 8, West), (13, 5, South), (14, 8, South), (19, 9, West), (28, 10, West), (50, 11, West), (51, 14, West), (29, 7, West), (30, 6, West), (52, 15, West), (53, 18, West), (31, 3, West), (49, 2, West), (54, 19, West), (55, 22, West), (48, 1, West), (56, 0, West), (57, 23, West), ), ((58, 1, North), (59, 2, North), (32, 3, North), (1, 4, West), (0, 5, North), (0, 5, None), (0, 5, West), (13, 8, West), (0, 5, South), (13, 8, South), (14, 9, West), (29, 10, West), (51, 11, West), (52, 14, West), (30, 7, West), (31, 6, West), (53, 15, West), (60, 18, West), (32, 3, West), (59, 2, West), (61, 19, West), (62, 22, West), (58, 1, West), (63, 0, West), (64, 23, West), ), ((3, 1, North), (2, 2, North), (1, 3, North), (0, 6, North), (1, 3, East), (0, 6, East), (0, 6, None), (0, 6, South), (11, 5, South), (15, 8, South), (13, 7, South), (14, 10, West), (29, 11, West), (30, 14, West), (13, 7, West), (0, 6, West), (31, 15, West), (32, 18, West), (1, 3, West), (2, 2, West), (33, 19, West), (34, 22, West), (3, 1, West), (4, 0, West), (35, 23, West), ), ((4, 1, North), (3, 2, North), (2, 3, North), (1, 6, North), (2, 3, East), (1, 6, East), (0, 7, North), (0, 7, None), (0, 7, East), (11, 8, South), (0, 7, South), (13, 10, West), (30, 11, West), (31, 14, West), (0, 7, West), (1, 6, West), (32, 15, West), (33, 18, West), (2, 3, West), (3, 2, West), (34, 19, West), (35, 22, West), (4, 1, West), (5, 0, West), (36, 23, West), ), ((65, 1, North), (66, 2, North), (33, 3, North), (2, 4, West), (1, 5, North), (0, 8, North), (1, 5, West), (0, 8, West), (0, 8, None), (0, 8, South), (13, 9, West), (30, 10, West), (52, 11, West), (53, 14, West), (31, 7, West), (32, 6, West), (60, 15, West), (67, 18, West), (33, 3, West), (66, 2, West), (68, 19, West), (69, 22, West), (65, 1, West), (70, 0, West), (71, 23, West), ), ((72, 1, North), (73, 2, North), (34, 3, North), (3, 4, West), (2, 5, North), (1, 8, North), (2, 5, West), (1, 8, West), (0, 9, North), (0, 9, None), (0, 9, West), (31, 10, West), (53, 11, West), (60, 14, West), (32, 7, West), (33, 6, West), (67, 15, West), (74, 18, West), (34, 3, West), (73, 2, West), (75, 19, West), (76, 22, West), (72, 1, West), (77, 0, West), (78, 23, West), ), ((5, 1, North), (4, 2, North), (3, 3, North), (2, 6, North), (3, 3, East), (2, 6, East), (1, 7, North), (0, 10, North), (1, 7, East), (0, 10, East), (0, 10, None), (0, 10, West), (31, 11, West), (32, 14, West), (1, 7, West), (2, 6, West), (33, 15, West), (34, 18, West), (3, 3, West), (4, 2, West), (35, 19, West), (36, 22, West), (5, 1, West), (79, 0, West), (80, 23, West), ), ((79, 23, East), (5, 22, East), (4, 19, East), (3, 18, East), (8, 3, East), (9, 6, East), (2, 15, East), (1, 14, East), (10, 7, East), (11, 10, East), (0, 11, East), (0, 11, None), (0, 11, West), (1, 14, West), (0, 11, North), (1, 14, North), (2, 15, West), (3, 18, West), (2, 15, North), (3, 18, North), (4, 19, West), (5, 22, West), (4, 19, North), (5, 22, North), (79, 23, West), ), ((81, 23, East), (6, 22, East), (7, 19, East), (8, 18, East), (82, 3, East), (83, 6, East), (9, 15, East), (10, 14, East), (84, 7, East), (12, 10, East), (11, 11, East), (0, 12, East), (0, 12, None), (0, 12, North), (1, 13, East), (2, 16, East), (1, 13, North), (2, 16, North), (3, 17, East), (4, 20, East), (3, 17, North), (4, 20, North), (5, 21, East), (79, 24, East), (5, 21, North), ), ((6, 23, East), (7, 22, East), (8, 19, East), (9, 18, East), (83, 3, East), (84, 6, East), (10, 15, East), (11, 14, East), (12, 7, East), (85, 8, South), (12, 7, South), (11, 14, South), (0, 13, South), (0, 13, None), (0, 13, East), (1, 16, East), (0, 13, North), (1, 16, North), (2, 17, East), (3, 20, East), (2, 17, North), (3, 20, North), (4, 21, East), (5, 24, East), (4, 21, North), ), ((5, 23, East), (4, 22, East), (3, 19, East), (2, 18, East), (9, 3, East), (10, 6, East), (1, 15, East), (0, 14, East), (11, 7, East), (12, 8, South), (11, 7, South), (0, 14, South), (13, 11, West), (0, 14, West), (0, 14, None), (0, 14, North), (1, 15, West), (2, 18, West), (1, 15, North), (2, 18, North), (3, 19, West), (4, 22, West), (3, 19, North), (4, 22, North), (5, 23, West), ), ((4, 23, East), (3, 22, East), (2, 19, East), (1, 18, East), (10, 3, East), (11, 6, East), (0, 15, East), (11, 6, South), (12, 5, South), (16, 8, South), (15, 7, South), (13, 14, South), (14, 11, West), (13, 14, West), (0, 15, South), (0, 15, None), (0, 15, West), (1, 18, West), (0, 15, North), (1, 18, North), (2, 19, West), (3, 22, West), (2, 19, North), (3, 22, North), (4, 23, West), ), ((7, 23, East), (8, 22, East), (9, 19, East), (10, 18, East), (84, 3, East), (12, 6, East), (11, 15, East), (12, 6, South), (85, 5, South), (86, 8, South), (16, 7, South), (15, 14, South), (13, 13, South), (0, 16, South), (11, 15, South), (0, 16, East), (0, 16, None), (0, 16, North), (1, 17, East), (2, 20, East), (1, 17, North), (2, 20, North), (3, 21, East), (4, 24, East), (3, 21, North), ), ((8, 23, East), (9, 22, East), (10, 19, East), (11, 18, East), (12, 3, East), (85, 4, South), (12, 3, South), (16, 6, South), (86, 5, South), (87, 8, South), (18, 7, South), (17, 14, South), (14, 13, South), (13, 16, South), (15, 15, South), (11, 18, South), (0, 17, South), (0, 17, None), (0, 17, East), (1, 20, East), (0, 17, North), (1, 20, North), (2, 21, East), (3, 24, East), (2, 21, North), ), ((3, 23, East), (2, 22, East), (1, 19, East), (0, 18, East), (11, 3, East), (12, 4, South), (11, 3, South), (15, 6, South), (16, 5, South), (18, 8, South), (17, 7, South), (14, 14, South), (19, 11, West), (14, 14, West), (13, 15, South), (0, 18, South), (13, 15, West), (0, 18, West), (0, 18, None), (0, 18, North), (1, 19, West), (2, 22, West), (1, 19, North), (2, 22, North), (3, 23, West), ), ((2, 23, East), (1, 22, East), (0, 19, East), (11, 2, South), (15, 3, East), (88, 4, South), (15, 3, South), (17, 6, South), (89, 5, South), (90, 8, South), (21, 7, South), (19, 14, South), (20, 11, West), (19, 14, West), (14, 15, South), (13, 18, South), (14, 15, West), (13, 18, West), (0, 19, South), (0, 19, None), (0, 19, West), (1, 22, West), (0, 19, North), (1, 22, North), (2, 23, West), ), ((9, 23, East), (10, 22, East), (11, 19, East), (12, 2, South), (16, 3, East), (91, 4, South), (16, 3, South), (18, 6, South), (92, 5, South), (93, 8, South), (22, 7, South), (21, 14, South), (19, 13, South), (14, 16, South), (17, 15, South), (15, 18, South), (13, 17, South), (0, 20, South), (11, 19, South), (0, 20, East), (0, 20, None), (0, 20, North), (1, 21, East), (2, 24, East), (1, 21, North), ), ((10, 23, East), (11, 22, East), (12, 1, South), (16, 2, South), (18, 3, East), (94, 4, South), (18, 3, South), (22, 6, South), (95, 5, South), (96, 8, South), (24, 7, South), (23, 14, South), (20, 13, South), (19, 16, South), (21, 15, South), (17, 18, South), (14, 17, South), (13, 20, South), (15, 19, South), (11, 22, South), (0, 21, South), (0, 21, None), (0, 21, East), (1, 24, East), (0, 21, North), ), ((1, 23, East), (0, 22, East), (11, 1, South), (15, 2, South), (17, 3, East), (97, 4, South), (17, 3, South), (21, 6, South), (98, 5, South), (99, 8, South), (23, 7, South), (20, 14, South), (25, 11, West), (20, 14, West), (19, 15, South), (14, 18, South), (19, 15, West), (14, 18, West), (13, 19, South), (0, 22, South), (13, 19, West), (0, 22, West), (0, 22, None), (0, 22, North), (1, 23, West), ), ((0, 23, East), (11, 0, South), (15, 1, South), (17, 2, South), (21, 3, East), (100, 4, South), (21, 3, South), (23, 6, South), (101, 5, South), (102, 8, South), (103, 7, South), (25, 14, South), (40, 11, West), (25, 14, West), (20, 15, South), (19, 18, South), (20, 15, West), (19, 18, West), (14, 19, South), (13, 22, South), (14, 19, West), (13, 22, West), (0, 23, South), (0, 23, None), (0, 23, West), ), ((11, 23, East), (12, 0, South), (16, 1, South), (18, 2, South), (22, 3, East), (104, 4, South), (22, 3, South), (24, 6, South), (105, 5, South), (106, 8, South), (107, 7, South), (103, 14, South), (25, 13, South), (20, 16, South), (23, 15, South), (21, 18, South), (19, 17, South), (14, 20, South), (17, 19, South), (15, 22, South), (13, 21, South), (0, 24, South), (11, 23, South), (0, 24, East), (0, 24, None), ), )
U2 = (None, None, None, (4, East, 6, South, None, 5, South, None, 1), (3, West, 5, South, None, 6, South, None, 0), (6, West, 8, South, None, 7, South, None, 1), (5, East, 7, South, None, 8, South, None, 0), (8, East, 10, South, None, 9, South, None, 1), (7, West, 9, South, None, 10, South, None, 0), (10, West, 11, West, West, 11, West, None, 1), (9, East, 11, West, None, 11, West, West, 0), (12, West, 14, North, None, 13, North, None, 1), (11, East, 13, North, None, 14, North, None, 0), (14, East, 16, North, None, 15, North, None, 1), (13, West, 15, North, None, 16, North, None, 0), (16, West, 18, North, None, 17, North, None, 1), (15, East, 17, North, None, 18, North, None, 0), (18, East, 20, North, None, 19, North, None, 1), (17, West, 19, North, None, 20, North, None, 0), (20, West, 22, North, None, 21, North, None, 1), (19, East, 21, North, None, 22, North, None, 0), (22, East, 24, North, None, 23, North, None, 1), (21, West, 23, North, None, 24, North, None, 0), (24, West, 0, East, None, 0, East, East, 1), (23, East, 0, East, East, 0, East, None, 0), )
D2 = ((99, 1, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2), (1, 99, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3), (2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2, 3, 4), (3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5), (4, 3, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 5, 4, 5, 6), (5, 4, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7), (4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6), (5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7), (6, 5, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 4, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8), (7, 6, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 8, 9), (6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8), (7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7), (8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (7, 6, 5, 4, 5, 4, 3, 2, 3, 4, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5), (6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6), (5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5), (6, 5, 4, 3, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4), (5, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3), (4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4), (3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3), (4, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2), (3, 2, 3, 4, 5, 6, 5, 6, 7, 8, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1), (2, 1, 2, 3, 4, 5, 4, 5, 6, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2), (1, 2, 3, 4, 5, 6, 5, 6, 7, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1), (2, 3, 4, 5, 6, 7, 6, 7, 8, 9, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99), )
def sow_2_0(bounds):
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 5

def sow_2_1(bounds):
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 6

def sow_2_2(bounds):
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 7

def sow_2_3(bounds):
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 8

def sow_2_4(bounds):
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 9

def sow_2_5(bounds):
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 10

def sow_2_6(bounds):
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 11

def sow_2_7(bounds):
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 12

def sow_2_8(bounds):
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 13

def sow_2_9(bounds):
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 14

def sow_2_10(bounds):
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 15

def sow_2_11(bounds):
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 16

def sow_2_12(bounds):
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 17

def sow_2_13(bounds):
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 18

def sow_2_14(bounds):
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 19

def sow_2_15(bounds):
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 20

def sow_2_16(bounds):
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 21

def sow_2_17(bounds):
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 22

def sow_2_18(bounds):
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 23

def sow_2_19(bounds):
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 24

def sow_2_20(bounds):
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    move(East)
    return 0

def sow_2_21(bounds):
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 1

def sow_2_22(bounds):
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 2

def sow_2_23(bounds):
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 3

def sow_2_24(bounds):
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 4

W2 = (sow_2_0, sow_2_1, sow_2_2, sow_2_3, sow_2_4, sow_2_5, sow_2_6, sow_2_7, sow_2_8, sow_2_9, sow_2_10, sow_2_11, sow_2_12, sow_2_13, sow_2_14, sow_2_15, sow_2_16, sow_2_17, sow_2_18, sow_2_19, sow_2_20, sow_2_21, sow_2_22, sow_2_23, sow_2_24, )
P3 = ((4, 0), (4, 1), (4, 2), (4, 3), (4, 4), (3, 4), (3, 5), (3, 6), (4, 6), (4, 5), (5, 5), (5, 6), (6, 6), (6, 5), (6, 4), (5, 4), (5, 3), (6, 3), (6, 2), (5, 2), (5, 1), (6, 1), (6, 0), (5, 0))
S3 = ((North, 1), (North, 2), (North, 3), (North, 4), (West, 5), (North, 6), (North, 7), (East, 8), (South, 9), (East, 10), (North, 11), (East, 12), (South, 13), (South, 14), (West, 15), (South, 16), (East, 17), (South, 18), (West, 19), (South, 20), (East, 21), (South, 22), (West, 23), (West, 0), )
R3 = (-1, -1, -1, -1, 0, 23, 22, -1, -1, -1, -1, 1, 20, 21, -1, -1, -1, -1, 2, 19, 18, -1, -1, -1, -1, 3, 16, 17, -1, -1, -1, 5, 4, 15, 14, -1, -1, -1, 6, 9, 10, 13, -1, -1, -1, 7, 8, 11, 12)
H3 = (((0, 0, None), (0, 0, North), (1, 1, North), (2, 2, North), (3, 3, North), (4, 4, West), (5, 9, West), (79, 8, West), (5, 9, North), (4, 4, North), (5, 9, East), (79, 8, East), (81, 11, East), (6, 10, East), (7, 15, East), (4, 4, East), (3, 3, East), (8, 16, East), (9, 19, East), (2, 2, East), (1, 1, East), (10, 20, East), (11, 23, East), (0, 0, East), ), ((0, 1, South), (0, 1, None), (0, 1, North), (1, 2, North), (2, 3, North), (3, 4, West), (4, 9, West), (5, 8, West), (4, 9, North), (3, 4, North), (4, 9, East), (5, 8, East), (6, 11, East), (7, 10, East), (8, 15, East), (3, 4, East), (2, 3, East), (9, 16, East), (10, 19, East), (1, 2, East), (0, 1, East), (11, 20, East), (12, 21, South), (11, 20, South), ), ((13, 1, South), (0, 2, South), (0, 2, None), (0, 2, North), (1, 3, North), (2, 4, West), (3, 9, West), (4, 8, West), (3, 9, North), (2, 4, North), (3, 9, East), (4, 8, East), (7, 11, East), (8, 10, East), (9, 15, East), (2, 4, East), (1, 3, East), (10, 16, East), (11, 19, East), (0, 2, East), (11, 19, South), (12, 18, South), (16, 21, South), (15, 20, South), ), ((14, 1, South), (13, 2, South), (0, 3, South), (0, 3, None), (0, 3, North), (1, 4, West), (2, 9, West), (3, 8, West), (2, 9, North), (1, 4, North), (2, 9, East), (3, 8, East), (8, 11, East), (9, 10, East), (10, 15, East), (1, 4, East), (0, 3, East), (11, 16, East), (12, 17, South), (11, 16, South), (15, 19, South), (16, 18, South), (18, 21, South), (17, 20, South), ), ((19, 1, South), (14, 2, South), (13, 3, South), (0, 4, South), (0, 4, None), (0, 4, West), (1, 9, West), (2, 8, West), (1, 9, North), (0, 4, North), (1, 9, East), (2, 8, East), (9, 11, East), (10, 10, East), (11, 15, East), (0, 4, East), (11, 15, South), (12, 14, South), (16, 17, South), (15, 16, South), (17, 19, South), (18, 18, South), (22, 21, South), (21, 20, South), ), ((21, 1, South), (17, 2, South), (15, 3, South), (11, 4, South), (0, 5, East), (0, 5, None), (0, 5, North), (1, 6, North), (2, 7, East), (1, 6, East), (10, 9, East), (9, 8, East), (83, 11, East), (84, 10, East), (12, 15, East), (11, 4, East), (12, 15, South), (85, 14, South), (86, 17, South), (16, 16, South), (18, 19, South), (87, 18, South), (108, 21, South), (22, 20, South), ), ((23, 1, South), (21, 2, South), (17, 3, South), (15, 4, South), (11, 9, South), (0, 6, South), (0, 6, None), (0, 6, North), (1, 7, East), (0, 6, East), (11, 9, East), (10, 8, East), (84, 11, East), (12, 10, East), (85, 13, South), (12, 10, South), (16, 15, South), (86, 14, South), (87, 17, South), (18, 16, South), (22, 19, South), (108, 18, South), (109, 21, South), (24, 20, South), ), ((103, 1, South), (23, 2, South), (21, 3, South), (17, 4, South), (15, 9, South), (13, 6, South), (0, 7, South), (0, 7, None), (0, 7, East), (11, 8, South), (12, 11, South), (11, 8, East), (12, 11, East), (85, 12, South), (86, 13, South), (16, 10, South), (18, 15, South), (87, 14, South), (108, 17, South), (22, 16, South), (24, 19, South), (109, 18, South), (110, 21, South), (107, 20, South), ), ((25, 1, South), (20, 2, South), (19, 3, South), (14, 4, South), (13, 9, South), (14, 4, West), (13, 9, West), (0, 8, West), (0, 8, None), (0, 8, South), (11, 11, South), (0, 8, East), (11, 11, East), (12, 12, South), (16, 13, South), (15, 10, South), (17, 15, South), (18, 14, South), (22, 17, South), (21, 16, South), (23, 19, South), (24, 18, South), (107, 21, South), (103, 20, South), ), ((20, 1, South), (19, 2, South), (14, 3, South), (13, 4, South), (0, 9, South), (13, 4, West), (0, 9, West), (1, 8, West), (0, 9, North), (0, 9, None), (0, 9, East), (1, 8, East), (10, 11, East), (11, 10, East), (12, 13, South), (11, 10, South), (15, 15, South), (16, 14, South), (18, 17, South), (17, 16, South), (21, 19, South), (22, 18, South), (24, 21, South), (23, 20, South), ), ((25, 23, West), (20, 20, West), (19, 19, West), (14, 16, West), (13, 15, West), (30, 4, West), (31, 9, West), (32, 8, West), (1, 11, West), (0, 10, West), (0, 10, None), (0, 10, North), (1, 11, East), (0, 10, East), (11, 13, South), (0, 10, South), (13, 15, South), (15, 14, South), (17, 17, South), (14, 16, South), (19, 19, South), (21, 18, South), (23, 21, South), (20, 20, South), ), ((40, 23, West), (25, 20, West), (20, 19, West), (19, 16, West), (14, 15, West), (29, 4, West), (30, 9, West), (31, 8, West), (0, 11, West), (13, 10, West), (0, 11, South), (0, 11, None), (0, 11, East), (11, 12, South), (15, 13, South), (13, 10, South), (14, 15, South), (17, 14, South), (21, 17, South), (19, 16, South), (20, 19, South), (23, 18, South), (103, 21, South), (25, 20, South), ), ((41, 23, West), (26, 20, West), (27, 19, West), (28, 16, West), (29, 15, West), (51, 4, West), (52, 9, West), (53, 8, West), (31, 11, West), (30, 10, West), (13, 13, West), (0, 12, West), (0, 12, None), (0, 12, South), (13, 13, South), (14, 14, West), (19, 17, West), (14, 14, South), (19, 17, South), (20, 18, West), (25, 21, West), (20, 18, South), (25, 21, South), (40, 22, West), ), ((26, 23, West), (27, 20, West), (28, 19, West), (29, 16, West), (30, 15, West), (52, 4, West), (53, 9, West), (60, 8, West), (32, 11, West), (31, 10, West), (0, 13, West), (1, 12, West), (0, 13, North), (0, 13, None), (0, 13, South), (13, 14, West), (14, 17, West), (13, 14, South), (14, 17, South), (19, 18, West), (20, 21, West), (19, 18, South), (20, 21, South), (25, 22, West), ), ((27, 23, West), (28, 20, West), (29, 19, West), (30, 16, West), (31, 15, West), (53, 4, West), (60, 9, West), (67, 8, West), (33, 11, West), (32, 10, West), (1, 13, West), (2, 12, West), (1, 13, North), (0, 14, North), (0, 14, None), (0, 14, West), (13, 17, West), (0, 14, South), (13, 17, South), (14, 18, West), (19, 21, West), (14, 18, South), (19, 21, South), (20, 22, West), ), ((20, 23, West), (19, 20, West), (14, 19, West), (13, 16, West), (0, 15, West), (31, 4, West), (32, 9, West), (33, 8, West), (2, 11, West), (1, 10, West), (0, 15, North), (1, 10, North), (2, 11, East), (1, 10, East), (0, 15, East), (0, 15, None), (0, 15, South), (11, 14, South), (15, 17, South), (13, 16, South), (14, 19, South), (17, 18, South), (21, 21, South), (19, 20, South), ), ((19, 23, West), (14, 20, West), (13, 19, West), (0, 16, West), (1, 15, West), (32, 4, West), (33, 9, West), (34, 8, West), (3, 11, West), (2, 10, West), (1, 15, North), (2, 10, North), (3, 11, East), (2, 10, East), (1, 15, East), (0, 16, North), (0, 16, None), (0, 16, East), (11, 17, South), (0, 16, South), (13, 19, South), (15, 18, South), (17, 21, South), (14, 20, South), ), ((28, 23, West), (29, 20, West), (30, 19, West), (31, 16, West), (32, 15, West), (60, 4, West), (67, 9, West), (74, 8, West), (34, 11, West), (33, 10, West), (2, 13, West), (3, 12, West), (2, 13, North), (1, 14, North), (0, 17, North), (1, 14, West), (0, 17, West), (0, 17, None), (0, 17, South), (13, 18, West), (14, 21, West), (13, 18, South), (14, 21, South), (19, 22, West), ), ((29, 23, West), (30, 20, West), (31, 19, West), (32, 16, West), (33, 15, West), (67, 4, West), (74, 9, West), (111, 8, West), (35, 11, West), (34, 10, West), (3, 13, West), (4, 12, West), (3, 13, North), (2, 14, North), (1, 17, North), (2, 14, West), (1, 17, West), (0, 18, North), (0, 18, None), (0, 18, West), (13, 21, West), (0, 18, South), (13, 21, South), (14, 22, West), ), ((14, 23, West), (13, 20, West), (0, 19, West), (1, 16, West), (2, 15, West), (33, 4, West), (34, 9, West), (35, 8, West), (4, 11, West), (3, 10, West), (2, 15, North), (3, 10, North), (4, 11, East), (3, 10, East), (2, 15, East), (1, 16, North), (0, 19, North), (1, 16, East), (0, 19, East), (0, 19, None), (0, 19, South), (11, 18, South), (15, 21, South), (13, 20, South), ), ((13, 23, West), (0, 20, West), (1, 19, West), (2, 16, West), (3, 15, West), (34, 4, West), (35, 9, West), (36, 8, West), (5, 11, West), (4, 10, West), (3, 15, North), (4, 10, North), (5, 11, East), (4, 10, East), (3, 15, East), (2, 16, North), (1, 19, North), (2, 16, East), (1, 19, East), (0, 20, North), (0, 20, None), (0, 20, East), (11, 21, South), (0, 20, South), ), ((30, 23, West), (31, 20, West), (32, 19, West), (33, 16, West), (34, 15, West), (74, 4, West), (111, 9, West), (112, 8, West), (36, 11, West), (35, 10, West), (4, 13, West), (5, 12, West), (4, 13, North), (3, 14, North), (2, 17, North), (3, 14, West), (2, 17, West), (1, 18, North), (0, 21, North), (1, 18, West), (0, 21, West), (0, 21, None), (0, 21, South), (13, 22, West), ), ((31, 23, West), (32, 20, West), (33, 19, West), (34, 16, West), (35, 15, West), (111, 4, West), (112, 9, West), (113, 8, West), (80, 11, West), (36, 10, West), (5, 13, West), (79, 12, West), (5, 13, North), (4, 14, North), (3, 17, North), (4, 14, West), (3, 17, West), (2, 18, North), (1, 21, North), (2, 18, West), (1, 21, West), (0, 22, North), (0, 22, None), (0, 22, West), ), ((0, 23, West), (1, 20, West), (2, 19, West), (3, 16, West), (4, 15, West), (35, 4, West), (36, 9, West), (80, 8, West), (79, 11, West), (5, 10, West), (4, 15, North), (5, 10, North), (79, 11, East), (5, 10, East), (4, 15, East), (3, 16, North), (2, 19, North), (3, 16, East), (2, 19, East), (1, 20, North), (0, 23, North), (1, 20, East), (0, 23, East), (0, 23, None), ), )
U3 = (None, None, None, None, (5, West, 6, North, West, 6, North, None, 1), (4, East, 6, North, None, 6, North, West, 0), None, (8, East, 9, East, South, 9, South, None, 1), (7, West, 9, South, None, 9, East, South, 0), (10, East, 11, North, East, 11, North, None, 1), (9, West, 11, North, None, 11, North, East, 0), (12, East, 13, East, South, 13, South, None, 1), (11, West, 13, South, None, 13, East, South, 0), None, (15, West, 17, South, None, 16, South, None, 1), (14, East, 16, South, None, 17, South, None, 0), (17, East, 19, South, None, 18, South, None, 1), (16, West, 18, South, None, 19, South, None, 0), (19, West, 21, South, None, 20, South, None, 1), (18, East, 20, South, None, 21, South, None, 0), (21, East, 23, South, None, 22, South, None, 1), (20, West, 22, South, None, 23, South, None, 0), (23, West, 0, West, West, 0, West, None, 1), (22, East, 0, West, None, 0, West, West, 0), )
D3 = ((99, 1, 2, 3, 4, 5, 6, 7, 6, 5, 6, 7, 8, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1), (1, 99, 1, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2), (2, 1, 99, 1, 2, 3, 4, 5, 4, 3, 4, 5, 6, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3), (3, 2, 1, 99, 1, 2, 3, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4), (4, 3, 2, 1, 99, 1, 2, 3, 2, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5), (5, 4, 3, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (6, 5, 4, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7), (7, 6, 5, 4, 3, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 9, 8), (6, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7), (5, 4, 3, 2, 1, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (6, 5, 4, 3, 2, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5), (7, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (8, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7), (7, 6, 5, 4, 3, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6), (6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5), (5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 2, 3, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4), (4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3), (5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4), (4, 3, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3), (3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2), (2, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 6, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1), (3, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2), (2, 3, 4, 5, 6, 7, 8, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1), (1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 7, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99), )
def sow_3_0(bounds):
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 8

def sow_3_1(bounds):
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 9

def sow_3_2(bounds):
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 10

def sow_3_3(bounds):
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 11

def sow_3_4(bounds):
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 12

def sow_3_5(bounds):
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 13

def sow_3_6(bounds):
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 14

def sow_3_7(bounds):
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 15

def sow_3_8(bounds):
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 16

def sow_3_9(bounds):
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 17

def sow_3_10(bounds):
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 18

def sow_3_11(bounds):
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 19

def sow_3_12(bounds):
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 20

def sow_3_13(bounds):
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 21

def sow_3_14(bounds):
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 22

def sow_3_15(bounds):
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 23

def sow_3_16(bounds):
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 0

def sow_3_17(bounds):
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 1

def sow_3_18(bounds):
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 2

def sow_3_19(bounds):
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 3

def sow_3_20(bounds):
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 4

def sow_3_21(bounds):
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 5

def sow_3_22(bounds):
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 6

def sow_3_23(bounds):
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 7

W3 = (sow_3_0, sow_3_1, sow_3_2, sow_3_3, sow_3_4, sow_3_5, sow_3_6, sow_3_7, sow_3_8, sow_3_9, sow_3_10, sow_3_11, sow_3_12, sow_3_13, sow_3_14, sow_3_15, sow_3_16, sow_3_17, sow_3_18, sow_3_19, sow_3_20, sow_3_21, sow_3_22, sow_3_23, )
P4 = ((1, 0), (0, 0), (0, 1), (1, 1), (1, 2), (0, 2), (0, 3), (1, 3), (1, 4), (0, 4), (0, 5), (1, 5), (1, 6), (0, 6), (0, 7), (1, 7), (2, 7), (3, 7), (3, 6), (2, 6), (2, 5), (3, 5), (3, 4), (2, 4), (2, 3), (3, 3), (3, 2), (2, 2), (2, 1), (3, 1), (3, 0), (2, 0))
S4 = ((West, 1), (North, 2), (East, 3), (North, 4), (West, 5), (North, 6), (East, 7), (North, 8), (West, 9), (North, 10), (East, 11), (North, 12), (West, 13), (North, 14), (East, 15), (East, 16), (East, 17), (South, 18), (West, 19), (South, 20), (East, 21), (South, 22), (West, 23), (South, 24), (East, 25), (South, 26), (West, 27), (South, 28), (East, 29), (South, 30), (West, 31), (West, 0), )
R4 = (1, 0, 31, 30, -1, -1, -1, -1, 2, 3, 28, 29, -1, -1, -1, -1, 5, 4, 27, 26, -1, -1, -1, -1, 6, 7, 24, 25, -1, -1, -1, -1, 9, 8, 23, 22, -1, -1, -1, -1, 10, 11, 20, 21, -1, -1, -1, -1, 13, 12, 19, 18, -1, -1, -1, -1, 14, 15, 16, 17, -1, -1, -1, -1)
H4 = (((0, 0, None), (0, 0, West), (1, 3, West), (0, 0, North), (1, 3, North), (2, 4, West), (3, 7, West), (2, 4, North), (3, 7, North), (4, 8, West), (5, 11, West), (4, 8, North), (5, 11, North), (79, 12, West), (114, 15, West), (79, 12, North), (114, 15, East), (115, 16, East), (81, 19, East), (79, 12, East), (5, 11, East), (6, 20, East), (7, 23, East), (4, 8, East), (3, 7, East), (8, 24, East), (9, 27, East), (2, 4, East), (1, 3, East), (10, 28, East), (11, 31, East), (0, 0, East), ), ((0, 1, East), (0, 1, None), (0, 1, North), (1, 2, East), (2, 5, East), (1, 2, North), (2, 5, North), (3, 6, East), (4, 9, East), (3, 6, North), (4, 9, North), (5, 10, East), (79, 13, East), (5, 10, North), (79, 13, North), (114, 14, East), (115, 15, East), (116, 16, East), (117, 19, East), (81, 12, East), (6, 11, East), (118, 20, East), (119, 23, East), (7, 8, East), (8, 7, East), (82, 24, East), (83, 27, East), (9, 4, East), (10, 3, East), (84, 28, East), (12, 31, East), (11, 0, East), ), ((11, 3, South), (0, 2, South), (0, 2, None), (0, 2, East), (1, 5, East), (0, 2, North), (1, 5, North), (2, 6, East), (3, 9, East), (2, 6, North), (3, 9, North), (4, 10, East), (5, 13, East), (4, 10, North), (5, 13, North), (79, 14, East), (81, 15, East), (117, 16, East), (118, 19, East), (6, 12, East), (7, 11, East), (119, 20, East), (82, 23, East), (8, 8, East), (9, 7, East), (83, 24, East), (84, 27, East), (10, 4, East), (11, 3, East), (12, 28, East), (85, 29, South), (12, 28, South), ), ((0, 3, South), (13, 0, West), (0, 3, West), (0, 3, None), (0, 3, North), (1, 4, West), (2, 7, West), (1, 4, North), (2, 7, North), (3, 8, West), (4, 11, West), (3, 8, North), (4, 11, North), (5, 12, West), (79, 15, West), (5, 12, North), (79, 15, East), (81, 16, East), (6, 19, East), (5, 12, East), (4, 11, East), (7, 20, East), (8, 23, East), (3, 8, East), (2, 7, East), (9, 24, East), (10, 27, East), (1, 4, East), (0, 3, East), (11, 28, East), (12, 29, South), (11, 28, South), ), ((13, 3, South), (14, 0, West), (13, 3, West), (0, 4, South), (0, 4, None), (0, 4, West), (1, 7, West), (0, 4, North), (1, 7, North), (2, 8, West), (3, 11, West), (2, 8, North), (3, 11, North), (4, 12, West), (5, 15, West), (4, 12, North), (5, 15, East), (6, 16, East), (7, 19, East), (4, 12, East), (3, 11, East), (8, 20, East), (9, 23, East), (2, 8, East), (1, 7, East), (10, 24, East), (11, 27, East), (0, 4, East), (11, 27, South), (12, 26, South), (16, 29, South), (15, 28, South), ), ((15, 3, South), (13, 2, South), (0, 5, South), (11, 4, South), (0, 5, East), (0, 5, None), (0, 5, North), (1, 6, East), (2, 9, East), (1, 6, North), (2, 9, North), (3, 10, East), (4, 13, East), (3, 10, North), (4, 13, North), (5, 14, East), (6, 15, East), (118, 16, East), (119, 19, East), (7, 12, East), (8, 11, East), (82, 20, East), (83, 23, East), (9, 8, East), (10, 7, East), (84, 24, East), (12, 27, East), (11, 4, East), (12, 27, South), (85, 26, South), (86, 29, South), (16, 28, South), ), ((17, 3, South), (14, 2, South), (13, 5, South), (15, 4, South), (11, 7, South), (0, 6, South), (0, 6, None), (0, 6, East), (1, 9, East), (0, 6, North), (1, 9, North), (2, 10, East), (3, 13, East), (2, 10, North), (3, 13, North), (4, 14, East), (7, 15, East), (119, 16, East), (82, 19, East), (8, 12, East), (9, 11, East), (83, 20, East), (84, 23, East), (10, 8, East), (11, 7, East), (12, 24, East), (85, 25, South), (12, 24, South), (16, 27, South), (86, 26, South), (87, 29, South), (18, 28, South), ), ((14, 3, South), (19, 0, West), (14, 3, West), (13, 4, South), (0, 7, South), (13, 4, West), (0, 7, West), (0, 7, None), (0, 7, North), (1, 8, West), (2, 11, West), (1, 8, North), (2, 11, North), (3, 12, West), (4, 15, West), (3, 12, North), (4, 15, East), (7, 16, East), (8, 19, East), (3, 12, East), (2, 11, East), (9, 20, East), (10, 23, East), (1, 8, East), (0, 7, East), (11, 24, East), (12, 25, South), (11, 24, South), (15, 27, South), (16, 26, South), (18, 29, South), (17, 28, South), ), ((19, 3, South), (20, 0, West), (19, 3, West), (14, 4, South), (13, 7, South), (14, 4, West), (13, 7, West), (0, 8, South), (0, 8, None), (0, 8, West), (1, 11, West), (0, 8, North), (1, 11, North), (2, 12, West), (3, 15, West), (2, 12, North), (3, 15, East), (8, 16, East), (9, 19, East), (2, 12, East), (1, 11, East), (10, 20, East), (11, 23, East), (0, 8, East), (11, 23, South), (12, 22, South), (16, 25, South), (15, 24, South), (17, 27, South), (18, 26, South), (22, 29, South), (21, 28, South), ), ((21, 3, South), (19, 2, South), (14, 5, South), (17, 4, South), (15, 7, South), (13, 6, South), (0, 9, South), (11, 8, South), (0, 9, East), (0, 9, None), (0, 9, North), (1, 10, East), (2, 13, East), (1, 10, North), (2, 13, North), (3, 14, East), (8, 15, East), (82, 16, East), (83, 19, East), (9, 12, East), (10, 11, East), (84, 20, East), (12, 23, East), (11, 8, East), (12, 23, South), (85, 22, South), (86, 25, South), (16, 24, South), (18, 27, South), (87, 26, South), (108, 29, South), (22, 28, South), ), ((23, 3, South), (20, 2, South), (19, 5, South), (21, 4, South), (17, 7, South), (14, 6, South), (13, 9, South), (15, 8, South), (11, 11, South), (0, 10, South), (0, 10, None), (0, 10, East), (1, 13, East), (0, 10, North), (1, 13, North), (2, 14, East), (9, 15, East), (83, 16, East), (84, 19, East), (10, 12, East), (11, 11, East), (12, 20, East), (85, 21, South), (12, 20, South), (16, 23, South), (86, 22, South), (87, 25, South), (18, 24, South), (22, 27, South), (108, 26, South), (109, 29, South), (24, 28, South), ), ((20, 3, South), (25, 0, West), (20, 3, West), (19, 4, South), (14, 7, South), (19, 4, West), (14, 7, West), (13, 8, South), (0, 11, South), (13, 8, West), (0, 11, West), (0, 11, None), (0, 11, North), (1, 12, West), (2, 15, West), (1, 12, North), (2, 15, East), (9, 16, East), (10, 19, East), (1, 12, East), (0, 11, East), (11, 20, East), (12, 21, South), (11, 20, South), (15, 23, South), (16, 22, South), (18, 25, South), (17, 24, South), (21, 27, South), (22, 26, South), (24, 29, South), (23, 28, South), ), ((25, 3, South), (40, 0, West), (25, 3, West), (20, 4, South), (19, 7, South), (20, 4, West), (19, 7, West), (14, 8, South), (13, 11, South), (14, 8, West), (13, 11, West), (0, 12, South), (0, 12, None), (0, 12, West), (1, 15, West), (0, 12, North), (1, 15, East), (10, 16, East), (11, 19, East), (0, 12, East), (11, 19, South), (12, 18, South), (16, 21, South), (15, 20, South), (17, 23, South), (18, 22, South), (22, 25, South), (21, 24, South), (23, 27, South), (24, 26, South), (107, 29, South), (103, 28, South), ), ((103, 3, South), (25, 2, South), (20, 5, South), (23, 4, South), (21, 7, South), (19, 6, South), (14, 9, South), (17, 8, South), (15, 11, South), (13, 10, South), (0, 13, South), (11, 12, South), (0, 13, East), (0, 13, None), (0, 13, North), (1, 14, East), (10, 15, East), (84, 16, East), (12, 19, East), (11, 12, East), (12, 19, South), (85, 18, South), (86, 21, South), (16, 20, South), (18, 23, South), (87, 22, South), (108, 25, South), (22, 24, South), (24, 27, South), (109, 26, South), (110, 29, South), (107, 28, South), ), ((120, 3, South), (40, 2, South), (25, 5, South), (103, 4, South), (23, 7, South), (20, 6, South), (19, 9, South), (21, 8, South), (17, 11, South), (14, 10, South), (13, 13, South), (15, 12, South), (11, 15, South), (0, 14, South), (0, 14, None), (0, 14, East), (11, 15, East), (12, 16, East), (85, 17, South), (12, 16, South), (16, 19, South), (86, 18, South), (87, 21, South), (18, 20, South), (22, 23, South), (108, 22, South), (109, 25, South), (24, 24, South), (107, 27, South), (110, 26, South), (121, 29, South), (122, 28, South), ), ((40, 3, South), (123, 0, West), (40, 3, West), (25, 4, South), (20, 7, South), (25, 4, West), (20, 7, West), (19, 8, South), (14, 11, South), (19, 8, West), (14, 11, West), (13, 12, South), (0, 15, South), (13, 12, West), (0, 15, West), (0, 15, None), (0, 15, East), (11, 16, East), (12, 17, South), (11, 16, South), (15, 19, South), (16, 18, South), (18, 21, South), (17, 20, South), (21, 23, South), (22, 22, South), (24, 25, South), (23, 24, South), (103, 27, South), (107, 26, South), (122, 29, South), (120, 28, South), ), ((123, 31, West), (124, 0, West), (41, 3, West), (40, 28, West), (25, 27, West), (26, 4, West), (27, 7, West), (20, 24, West), (19, 23, West), (28, 8, West), (29, 11, West), (14, 20, West), (13, 19, West), (30, 12, West), (31, 15, West), (0, 16, West), (0, 16, None), (0, 16, East), (11, 17, South), (0, 16, South), (13, 19, South), (15, 18, South), (17, 21, South), (14, 20, South), (19, 23, South), (21, 22, South), (23, 25, South), (20, 24, South), (25, 27, South), (103, 26, South), (120, 29, South), (40, 28, South), ), ((124, 31, West), (125, 0, West), (126, 3, West), (41, 28, West), (26, 27, West), (127, 4, West), (128, 7, West), (27, 24, West), (28, 23, West), (50, 8, West), (51, 11, West), (29, 20, West), (30, 19, West), (52, 12, West), (53, 15, West), (31, 16, West), (0, 17, West), (0, 17, None), (0, 17, South), (13, 18, West), (14, 21, West), (13, 18, South), (14, 21, South), (19, 22, West), (20, 25, West), (19, 22, South), (20, 25, South), (25, 26, West), (40, 29, West), (25, 26, South), (40, 29, South), (123, 30, West), ), ((41, 31, West), (126, 0, West), (127, 3, West), (26, 28, West), (27, 27, West), (128, 4, West), (50, 7, West), (28, 24, West), (29, 23, West), (51, 8, West), (52, 11, West), (30, 20, West), (31, 19, West), (53, 12, West), (60, 15, West), (32, 16, West), (1, 17, West), (0, 18, North), (0, 18, None), (0, 18, West), (13, 21, West), (0, 18, South), (13, 21, South), (14, 22, West), (19, 25, West), (14, 22, South), (19, 25, South), (20, 26, West), (25, 29, West), (20, 26, South), (25, 29, South), (40, 30, West), ), ((40, 31, West), (41, 0, West), (26, 3, West), (25, 28, West), (20, 27, West), (27, 4, West), (28, 7, West), (19, 24, West), (14, 23, West), (29, 8, West), (30, 11, West), (13, 20, West), (0, 19, West), (31, 12, West), (32, 15, West), (1, 16, West), (0, 19, North), (1, 16, East), (0, 19, East), (0, 19, None), (0, 19, South), (11, 18, South), (15, 21, South), (13, 20, South), (14, 23, South), (17, 22, South), (21, 25, South), (19, 24, South), (20, 27, South), (23, 26, South), (103, 29, South), (25, 28, South), ), ((25, 31, West), (26, 0, West), (27, 3, West), (20, 28, West), (19, 27, West), (28, 4, West), (29, 7, West), (14, 24, West), (13, 23, West), (30, 8, West), (31, 11, West), (0, 20, West), (1, 19, West), (32, 12, West), (33, 15, West), (2, 16, West), (1, 19, North), (2, 16, East), (1, 19, East), (0, 20, North), (0, 20, None), (0, 20, East), (11, 21, South), (0, 20, South), (13, 23, South), (15, 22, South), (17, 25, South), (14, 24, South), (19, 27, South), (21, 26, South), (23, 29, South), (20, 28, South), ), ((26, 31, West), (127, 0, West), (128, 3, West), (27, 28, West), (28, 27, West), (50, 4, West), (51, 7, West), (29, 24, West), (30, 23, West), (52, 8, West), (53, 11, West), (31, 20, West), (32, 19, West), (60, 12, West), (67, 15, West), (33, 16, West), (2, 17, West), (1, 18, North), (0, 21, North), (1, 18, West), (0, 21, West), (0, 21, None), (0, 21, South), (13, 22, West), (14, 25, West), (13, 22, South), (14, 25, South), (19, 26, West), (20, 29, West), (19, 26, South), (20, 29, South), (25, 30, West), ), ((27, 31, West), (128, 0, West), (50, 3, West), (28, 28, West), (29, 27, West), (51, 4, West), (52, 7, West), (30, 24, West), (31, 23, West), (53, 8, West), (60, 11, West), (32, 20, West), (33, 19, West), (67, 12, West), (74, 15, West), (34, 16, West), (3, 17, West), (2, 18, North), (1, 21, North), (2, 18, West), (1, 21, West), (0, 22, North), (0, 22, None), (0, 22, West), (13, 25, West), (0, 22, South), (13, 25, South), (14, 26, West), (19, 29, West), (14, 26, South), (19, 29, South), (20, 30, West), ), ((20, 31, West), (27, 0, West), (28, 3, West), (19, 28, West), (14, 27, West), (29, 4, West), (30, 7, West), (13, 24, West), (0, 23, West), (31, 8, West), (32, 11, West), (1, 20, West), (2, 19, West), (33, 12, West), (34, 15, West), (3, 16, West), (2, 19, North), (3, 16, East), (2, 19, East), (1, 20, North), (0, 23, North), (1, 20, East), (0, 23, East), (0, 23, None), (0, 23, South), (11, 22, South), (15, 25, South), (13, 24, South), (14, 27, South), (17, 26, South), (21, 29, South), (19, 28, South), ), ((19, 31, West), (28, 0, West), (29, 3, West), (14, 28, West), (13, 27, West), (30, 4, West), (31, 7, West), (0, 24, West), (1, 23, West), (32, 8, West), (33, 11, West), (2, 20, West), (3, 19, West), (34, 12, West), (35, 15, West), (4, 16, West), (3, 19, North), (4, 16, East), (3, 19, East), (2, 20, North), (1, 23, North), (2, 20, East), (1, 23, East), (0, 24, North), (0, 24, None), (0, 24, East), (11, 25, South), (0, 24, South), (13, 27, South), (15, 26, South), (17, 29, South), (14, 28, South), ), ((28, 31, West), (50, 0, West), (51, 3, West), (29, 28, West), (30, 27, West), (52, 4, West), (53, 7, West), (31, 24, West), (32, 23, West), (60, 8, West), (67, 11, West), (33, 20, West), (34, 19, West), (74, 12, West), (111, 15, West), (35, 16, West), (4, 17, West), (3, 18, North), (2, 21, North), (3, 18, West), (2, 21, West), (1, 22, North), (0, 25, North), (1, 22, West), (0, 25, West), (0, 25, None), (0, 25, South), (13, 26, West), (14, 29, West), (13, 26, South), (14, 29, South), (19, 30, West), ), ((29, 31, West), (51, 0, West), (52, 3, West), (30, 28, West), (31, 27, West), (53, 4, West), (60, 7, West), (32, 24, West), (33, 23, West), (67, 8, West), (74, 11, West), (34, 20, West), (35, 19, West), (111, 12, West), (112, 15, West), (36, 16, West), (5, 17, West), (4, 18, North), (3, 21, North), (4, 18, West), (3, 21, West), (2, 22, North), (1, 25, North), (2, 22, West), (1, 25, West), (0, 26, North), (0, 26, None), (0, 26, West), (13, 29, West), (0, 26, South), (13, 29, South), (14, 30, West), ), ((14, 31, West), (29, 0, West), (30, 3, West), (13, 28, West), (0, 27, West), (31, 4, West), (32, 7, West), (1, 24, West), (2, 23, West), (33, 8, West), (34, 11, West), (3, 20, West), (4, 19, West), (35, 12, West), (36, 15, West), (5, 16, West), (4, 19, North), (5, 16, East), (4, 19, East), (3, 20, North), (2, 23, North), (3, 20, East), (2, 23, East), (1, 24, North), (0, 27, North), (1, 24, East), (0, 27, East), (0, 27, None), (0, 27, South), (11, 26, South), (15, 29, South), (13, 28, South), ), ((13, 31, West), (30, 0, West), (31, 3, West), (0, 28, West), (1, 27, West), (32, 4, West), (33, 7, West), (2, 24, West), (3, 23, West), (34, 8, West), (35, 11, West), (4, 20, West), (5, 19, West), (36, 12, West), (80, 15, West), (79, 16, West), (5, 19, North), (79, 16, East), (5, 19, East), (4, 20, North), (3, 23, North), (4, 20, East), (3, 23, East), (2, 24, North), (1, 27, North), (2, 24, East), (1, 27, East), (0, 28, North), (0, 28, None), (0, 28, East), (11, 29, South), (0, 28, South), ), ((30, 31, West), (52, 0, West), (53, 3, West), (31, 28, West), (32, 27, West), (60, 4, West), (67, 7, West), (33, 24, West), (34, 23, West), (74, 8, West), (111, 11, West), (35, 20, West), (36, 19, West), (112, 12, West), (113, 15, West), (80, 16, West), (79, 17, West), (5, 18, North), (4, 21, North), (5, 18, West), (4, 21, West), (3, 22, North), (2, 25, North), (3, 22, West), (2, 25, West), (1, 26, North), (0, 29, North), (1, 26, West), (0, 29, West), (0, 29, None), (0, 29, South), (13, 30, West), ), ((31, 31, West), (53, 0, West), (60, 3, West), (32, 28, West), (33, 27, West), (67, 4, West), (74, 7, West), (34, 24, West), (35, 23, West), (111, 8, West), (112, 11, West), (36, 20, West), (80, 19, West), (113, 12, West), (129, 15, West), (130, 16, West), (114, 17, West), (79, 18, North), (5, 21, North), (79, 18, West), (5, 21, West), (4, 22, North), (3, 25, North), (4, 22, West), (3, 25, West), (2, 26, North), (1, 29, North), (2, 26, West), (1, 29, West), (0, 30, North), (0, 30, None), (0, 30, West), ), ((0, 31, West), (31, 0, West), (32, 3, West), (1, 28, West), (2, 27, West), (33, 4, West), (34, 7, West), (3, 24, West), (4, 23, West), (35, 8, West), (36, 11, West), (5, 20, West), (79, 19, West), (80, 12, West), (130, 15, West), (114, 16, West), (79, 19, North), (114, 16, East), (79, 19, East), (5, 20, North), (4, 23, North), (5, 20, East), (4, 23, East), (3, 24, North), (2, 27, North), (3, 24, East), (2, 27, East), (1, 28, North), (0, 31, North), (1, 28, East), (0, 31, East), (0, 31, None), ), )
U4 = ((1, West, 3, North, None, 2, North, None, 1), (0, East, 2, North, None, 3, North, None, 0), (3, East, 5, North, None, 4, North, None, 1), (2, West, 4, North, None, 5, North, None, 0), (5, West, 7, North, None, 6, North, None, 1), (4, East, 6, North, None, 7, North, None, 0), (7, East, 9, North, None, 8, North, None, 1), (6, West, 8, North, None, 9, North, None, 0), (9, West, 11, North, None, 10, North, None, 1), (8, East, 10, North, None, 11, North, None, 0), (11, East, 13, North, None, 12, North, None, 1), (10, West, 12, North, None, 13, North, None, 0), (13, West, 15, North, None, 14, North, None, 1), (12, East, 14, North, None, 15, North, None, 0), (15, East, 16, East, East, 16, East, None, 1), (14, West, 16, East, None, 16, East, East, 0), (17, East, 19, South, None, 18, South, None, 1), (16, West, 18, South, None, 19, South, None, 0), (19, West, 21, South, None, 20, South, None, 1), (18, East, 20, South, None, 21, South, None, 0), (21, East, 23, South, None, 22, South, None, 1), (20, West, 22, South, None, 23, South, None, 0), (23, West, 25, South, None, 24, South, None, 1), (22, East, 24, South, None, 25, South, None, 0), (25, East, 27, South, None, 26, South, None, 1), (24, West, 26, South, None, 27, South, None, 0), (27, West, 29, South, None, 28, South, None, 1), (26, East, 28, South, None, 29, South, None, 0), (29, East, 31, South, None, 30, South, None, 1), (28, West, 30, South, None, 31, South, None, 0), (31, West, 0, West, West, 0, West, None, 1), (30, East, 0, West, None, 0, West, West, 0), )
D4 = ((99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 8, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1), (1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 9, 10, 9, 8, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2), (2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 4, 3), (1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2), (2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3), (3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 5, 4), (4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5), (3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4), (4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5), (5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7), (5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7), (7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 4, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 9, 8), (8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 8, 9, 10, 9), (7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 9, 8), (8, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7), (9, 10, 9, 8, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8), (8, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 4, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7), (7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5), (7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6), (6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5), (5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4), (4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3), (5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4), (4, 5, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3), (3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2), (2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1), (3, 4, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 9, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2), (2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 8, 9, 10, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1), (1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 9, 8, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99), )
def sow_4_0(bounds):
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 8

def sow_4_1(bounds):
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 9

def sow_4_2(bounds):
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 10

def sow_4_3(bounds):
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 11

def sow_4_4(bounds):
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 12

def sow_4_5(bounds):
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 13

def sow_4_6(bounds):
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 14

def sow_4_7(bounds):
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 15

def sow_4_8(bounds):
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 16

def sow_4_9(bounds):
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 17

def sow_4_10(bounds):
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 18

def sow_4_11(bounds):
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 19

def sow_4_12(bounds):
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 20

def sow_4_13(bounds):
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 21

def sow_4_14(bounds):
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 22

def sow_4_15(bounds):
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 23

def sow_4_16(bounds):
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 24

def sow_4_17(bounds):
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 25

def sow_4_18(bounds):
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 26

def sow_4_19(bounds):
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 27

def sow_4_20(bounds):
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 28

def sow_4_21(bounds):
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 29

def sow_4_22(bounds):
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 30

def sow_4_23(bounds):
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 31

def sow_4_24(bounds):
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 0

def sow_4_25(bounds):
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 1

def sow_4_26(bounds):
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 2

def sow_4_27(bounds):
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 3

def sow_4_28(bounds):
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 4

def sow_4_29(bounds):
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 5

def sow_4_30(bounds):
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 6

def sow_4_31(bounds):
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 7

W4 = (sow_4_0, sow_4_1, sow_4_2, sow_4_3, sow_4_4, sow_4_5, sow_4_6, sow_4_7, sow_4_8, sow_4_9, sow_4_10, sow_4_11, sow_4_12, sow_4_13, sow_4_14, sow_4_15, sow_4_16, sow_4_17, sow_4_18, sow_4_19, sow_4_20, sow_4_21, sow_4_22, sow_4_23, sow_4_24, sow_4_25, sow_4_26, sow_4_27, sow_4_28, sow_4_29, sow_4_30, sow_4_31, )
P5 = ((6, 0), (7, 0), (7, 1), (6, 1), (6, 2), (7, 2), (7, 3), (6, 3), (6, 4), (7, 4), (7, 5), (6, 5), (6, 6), (7, 6), (7, 7), (6, 7), (5, 7), (4, 7), (4, 6), (5, 6), (5, 5), (4, 5), (4, 4), (5, 4), (5, 3), (4, 3), (4, 2), (5, 2), (5, 1), (4, 1), (4, 0), (5, 0))
S5 = ((East, 1), (North, 2), (West, 3), (North, 4), (East, 5), (North, 6), (West, 7), (North, 8), (East, 9), (North, 10), (West, 11), (North, 12), (East, 13), (North, 14), (West, 15), (West, 16), (West, 17), (South, 18), (East, 19), (South, 20), (West, 21), (South, 22), (East, 23), (South, 24), (West, 25), (South, 26), (East, 27), (South, 28), (West, 29), (South, 30), (East, 31), (East, 0), )
R5 = (-1, -1, -1, -1, 30, 31, 0, 1, -1, -1, -1, -1, 29, 28, 3, 2, -1, -1, -1, -1, 26, 27, 4, 5, -1, -1, -1, -1, 25, 24, 7, 6, -1, -1, -1, -1, 22, 23, 8, 9, -1, -1, -1, -1, 21, 20, 11, 10, -1, -1, -1, -1, 18, 19, 12, 13, -1, -1, -1, -1, 17, 16, 15, 14)
H5 = (((0, 0, None), (0, 0, East), (1, 3, East), (0, 0, North), (1, 3, North), (2, 4, East), (3, 7, East), (2, 4, North), (3, 7, North), (4, 8, East), (5, 11, East), (4, 8, North), (5, 11, North), (79, 12, East), (114, 15, East), (79, 12, North), (114, 15, West), (130, 16, West), (80, 19, West), (79, 12, West), (5, 11, West), (36, 20, West), (35, 23, West), (4, 8, West), (3, 7, West), (34, 24, West), (33, 27, West), (2, 4, West), (1, 3, West), (32, 28, West), (31, 31, West), (0, 0, West), ), ((0, 1, West), (0, 1, None), (0, 1, North), (1, 2, West), (2, 5, West), (1, 2, North), (2, 5, North), (3, 6, West), (4, 9, West), (3, 6, North), (4, 9, North), (5, 10, West), (79, 13, West), (5, 10, North), (79, 13, North), (114, 14, West), (130, 15, West), (129, 16, West), (113, 19, West), (80, 12, West), (36, 11, West), (112, 20, West), (111, 23, West), (35, 8, West), (34, 7, West), (74, 24, West), (67, 27, West), (33, 4, West), (32, 3, West), (60, 28, West), (53, 31, West), (31, 0, West), ), ((13, 1, West), (0, 2, South), (0, 2, None), (0, 2, West), (1, 5, West), (0, 2, North), (1, 5, North), (2, 6, West), (3, 9, West), (2, 6, North), (3, 9, North), (4, 10, West), (5, 13, West), (4, 10, North), (5, 13, North), (79, 14, West), (80, 15, West), (113, 16, West), (112, 19, West), (36, 12, West), (35, 11, West), (111, 20, West), (74, 23, West), (34, 8, West), (33, 7, West), (67, 24, West), (60, 27, West), (32, 4, West), (31, 3, West), (53, 28, West), (52, 31, West), (30, 0, West), ), ((0, 3, South), (11, 2, South), (0, 3, East), (0, 3, None), (0, 3, North), (1, 4, East), (2, 7, East), (1, 4, North), (2, 7, North), (3, 8, East), (4, 11, East), (3, 8, North), (4, 11, North), (5, 12, East), (79, 15, East), (5, 12, North), (79, 15, West), (80, 16, West), (36, 19, West), (5, 12, West), (4, 11, West), (35, 20, West), (34, 23, West), (3, 8, West), (2, 7, West), (33, 24, West), (32, 27, West), (1, 4, West), (0, 3, West), (31, 28, West), (30, 31, West), (13, 0, West), ), ((13, 3, South), (15, 2, South), (11, 5, South), (0, 4, South), (0, 4, None), (0, 4, East), (1, 7, East), (0, 4, North), (1, 7, North), (2, 8, East), (3, 11, East), (2, 8, North), (3, 11, North), (4, 12, East), (5, 15, East), (4, 12, North), (5, 15, West), (36, 16, West), (35, 19, West), (4, 12, West), (3, 11, West), (34, 20, West), (33, 23, West), (2, 8, West), (1, 7, West), (32, 24, West), (31, 27, West), (0, 4, West), (13, 3, West), (30, 28, West), (29, 31, West), (14, 0, West), ), ((14, 1, West), (13, 2, South), (0, 5, South), (13, 2, West), (0, 5, West), (0, 5, None), (0, 5, North), (1, 6, West), (2, 9, West), (1, 6, North), (2, 9, North), (3, 10, West), (4, 13, West), (3, 10, North), (4, 13, North), (5, 14, West), (36, 15, West), (112, 16, West), (111, 19, West), (35, 12, West), (34, 11, West), (74, 20, West), (67, 23, West), (33, 8, West), (32, 7, West), (60, 24, West), (53, 27, West), (31, 4, West), (30, 3, West), (52, 28, West), (51, 31, West), (29, 0, West), ), ((19, 1, West), (14, 2, South), (13, 5, South), (14, 2, West), (13, 5, West), (0, 6, South), (0, 6, None), (0, 6, West), (1, 9, West), (0, 6, North), (1, 9, North), (2, 10, West), (3, 13, West), (2, 10, North), (3, 13, North), (4, 14, West), (35, 15, West), (111, 16, West), (74, 19, West), (34, 12, West), (33, 11, West), (67, 20, West), (60, 23, West), (32, 8, West), (31, 7, West), (53, 24, West), (52, 27, West), (30, 4, West), (29, 3, West), (51, 28, West), (50, 31, West), (28, 0, West), ), ((14, 3, South), (17, 2, South), (15, 5, South), (13, 4, South), (0, 7, South), (11, 6, South), (0, 7, East), (0, 7, None), (0, 7, North), (1, 8, East), (2, 11, East), (1, 8, North), (2, 11, North), (3, 12, East), (4, 15, East), (3, 12, North), (4, 15, West), (35, 16, West), (34, 19, West), (3, 12, West), (2, 11, West), (33, 20, West), (32, 23, West), (1, 8, West), (0, 7, West), (31, 24, West), (30, 27, West), (13, 4, West), (14, 3, West), (29, 28, West), (28, 31, West), (19, 0, West), ), ((19, 3, South), (21, 2, South), (17, 5, South), (14, 4, South), (13, 7, South), (15, 6, South), (11, 9, South), (0, 8, South), (0, 8, None), (0, 8, East), (1, 11, East), (0, 8, North), (1, 11, North), (2, 12, East), (3, 15, East), (2, 12, North), (3, 15, West), (34, 16, West), (33, 19, West), (2, 12, West), (1, 11, West), (32, 20, West), (31, 23, West), (0, 8, West), (13, 7, West), (30, 24, West), (29, 27, West), (14, 4, West), (19, 3, West), (28, 28, West), (27, 31, West), (20, 0, West), ), ((20, 1, West), (19, 2, South), (14, 5, South), (19, 2, West), (14, 5, West), (13, 6, South), (0, 9, South), (13, 6, West), (0, 9, West), (0, 9, None), (0, 9, North), (1, 10, West), (2, 13, West), (1, 10, North), (2, 13, North), (3, 14, West), (34, 15, West), (74, 16, West), (67, 19, West), (33, 12, West), (32, 11, West), (60, 20, West), (53, 23, West), (31, 8, West), (30, 7, West), (52, 24, West), (51, 27, West), (29, 4, West), (28, 3, West), (50, 28, West), (128, 31, West), (27, 0, West), ), ((25, 1, West), (20, 2, South), (19, 5, South), (20, 2, West), (19, 5, West), (14, 6, South), (13, 9, South), (14, 6, West), (13, 9, West), (0, 10, South), (0, 10, None), (0, 10, West), (1, 13, West), (0, 10, North), (1, 13, North), (2, 14, West), (33, 15, West), (67, 16, West), (60, 19, West), (32, 12, West), (31, 11, West), (53, 20, West), (52, 23, West), (30, 8, West), (29, 7, West), (51, 24, West), (50, 27, West), (28, 4, West), (27, 3, West), (128, 28, West), (127, 31, West), (26, 0, West), ), ((20, 3, South), (23, 2, South), (21, 5, South), (19, 4, South), (14, 7, South), (17, 6, South), (15, 9, South), (13, 8, South), (0, 11, South), (11, 10, South), (0, 11, East), (0, 11, None), (0, 11, North), (1, 12, East), (2, 15, East), (1, 12, North), (2, 15, West), (33, 16, West), (32, 19, West), (1, 12, West), (0, 11, West), (31, 20, West), (30, 23, West), (13, 8, West), (14, 7, West), (29, 24, West), (28, 27, West), (19, 4, West), (20, 3, West), (27, 28, West), (26, 31, West), (25, 0, West), ), ((25, 3, South), (103, 2, South), (23, 5, South), (20, 4, South), (19, 7, South), (21, 6, South), (17, 9, South), (14, 8, South), (13, 11, South), (15, 10, South), (11, 13, South), (0, 12, South), (0, 12, None), (0, 12, East), (1, 15, East), (0, 12, North), (1, 15, West), (32, 16, West), (31, 19, West), (0, 12, West), (13, 11, West), (30, 20, West), (29, 23, West), (14, 8, West), (19, 7, West), (28, 24, West), (27, 27, West), (20, 4, West), (25, 3, West), (26, 28, West), (41, 31, West), (40, 0, West), ), ((40, 1, West), (25, 2, South), (20, 5, South), (25, 2, West), (20, 5, West), (19, 6, South), (14, 9, South), (19, 6, West), (14, 9, West), (13, 10, South), (0, 13, South), (13, 10, West), (0, 13, West), (0, 13, None), (0, 13, North), (1, 14, West), (32, 15, West), (60, 16, West), (53, 19, West), (31, 12, West), (30, 11, West), (52, 20, West), (51, 23, West), (29, 8, West), (28, 7, West), (50, 24, West), (128, 27, West), (27, 4, West), (26, 3, West), (127, 28, West), (126, 31, West), (41, 0, West), ), ((123, 1, West), (40, 2, South), (25, 5, South), (40, 2, West), (25, 5, West), (20, 6, South), (19, 9, South), (20, 6, West), (19, 9, West), (14, 10, South), (13, 13, South), (14, 10, West), (13, 13, West), (0, 14, South), (0, 14, None), (0, 14, West), (31, 15, West), (53, 16, West), (52, 19, West), (30, 12, West), (29, 11, West), (51, 20, West), (50, 23, West), (28, 8, West), (27, 7, West), (128, 24, West), (127, 27, West), (26, 4, West), (41, 3, West), (126, 28, West), (125, 31, West), (124, 0, West), ), ((40, 3, South), (120, 2, South), (103, 5, South), (25, 4, South), (20, 7, South), (23, 6, South), (21, 9, South), (19, 8, South), (14, 11, South), (17, 10, South), (15, 13, South), (13, 12, South), (0, 15, South), (11, 14, South), (0, 15, East), (0, 15, None), (0, 15, West), (31, 16, West), (30, 19, West), (13, 12, West), (14, 11, West), (29, 20, West), (28, 23, West), (19, 8, West), (20, 7, West), (27, 24, West), (26, 27, West), (25, 4, West), (40, 3, West), (41, 28, West), (124, 31, West), (123, 0, West), ), ((120, 3, South), (122, 2, South), (107, 5, South), (103, 4, South), (23, 7, South), (24, 6, South), (22, 9, South), (21, 8, South), (17, 11, South), (18, 10, South), (16, 13, South), (15, 12, South), (11, 15, South), (12, 14, South), (11, 15, East), (0, 16, East), (0, 16, None), (0, 16, West), (13, 19, West), (0, 16, South), (13, 19, South), (14, 20, West), (19, 23, West), (14, 20, South), (19, 23, South), (20, 24, West), (25, 27, West), (20, 24, South), (25, 27, South), (40, 28, West), (123, 31, West), (40, 28, South), ), ((122, 3, South), (121, 2, South), (110, 5, South), (107, 4, South), (24, 7, South), (109, 6, South), (108, 9, South), (22, 8, South), (18, 11, South), (87, 10, South), (86, 13, South), (16, 12, South), (12, 15, South), (85, 14, South), (12, 15, East), (11, 16, East), (0, 17, East), (0, 17, None), (0, 17, South), (11, 16, South), (15, 19, South), (13, 18, South), (14, 21, South), (17, 20, South), (21, 23, South), (19, 22, South), (20, 25, South), (23, 24, South), (103, 27, South), (25, 26, South), (40, 29, South), (120, 28, South), ), ((107, 3, South), (110, 2, South), (109, 5, South), (24, 4, South), (22, 7, South), (108, 6, South), (87, 9, South), (18, 8, South), (16, 11, South), (86, 10, South), (85, 13, South), (12, 12, South), (11, 19, East), (12, 12, East), (84, 15, East), (10, 16, East), (1, 17, East), (0, 18, North), (0, 18, None), (0, 18, East), (11, 19, South), (0, 18, South), (13, 21, South), (15, 20, South), (17, 23, South), (14, 22, South), (19, 25, South), (21, 24, South), (23, 27, South), (20, 26, South), (25, 29, South), (103, 28, South), ), ((103, 3, South), (107, 2, South), (24, 5, South), (23, 4, South), (21, 7, South), (22, 6, South), (18, 9, South), (17, 8, South), (15, 11, South), (16, 10, South), (12, 13, South), (11, 12, South), (0, 19, East), (11, 12, East), (10, 15, East), (1, 16, East), (0, 19, North), (1, 16, West), (0, 19, West), (0, 19, None), (0, 19, South), (13, 20, West), (14, 23, West), (13, 20, South), (14, 23, South), (19, 24, West), (20, 27, West), (19, 24, South), (20, 27, South), (25, 28, West), (40, 31, West), (25, 28, South), ), ((23, 3, South), (24, 2, South), (22, 5, South), (21, 4, South), (17, 7, South), (18, 6, South), (16, 9, South), (15, 8, South), (11, 11, South), (12, 10, South), (11, 11, East), (0, 20, East), (1, 19, East), (10, 12, East), (9, 15, East), (2, 16, East), (1, 19, North), (2, 16, West), (1, 19, West), (0, 20, North), (0, 20, None), (0, 20, West), (13, 23, West), (0, 20, South), (13, 23, South), (14, 24, West), (19, 27, West), (14, 24, South), (19, 27, South), (20, 28, West), (25, 31, West), (20, 28, South), ), ((24, 3, South), (109, 2, South), (108, 5, South), (22, 4, South), (18, 7, South), (87, 6, South), (86, 9, South), (16, 8, South), (12, 11, South), (85, 10, South), (12, 11, East), (11, 20, East), (10, 19, East), (84, 12, East), (83, 15, East), (9, 16, East), (2, 17, East), (1, 18, North), (0, 21, North), (1, 18, East), (0, 21, East), (0, 21, None), (0, 21, South), (11, 20, South), (15, 23, South), (13, 22, South), (14, 25, South), (17, 24, South), (21, 27, South), (19, 26, South), (20, 29, South), (23, 28, South), ), ((22, 3, South), (108, 2, South), (87, 5, South), (18, 4, South), (16, 7, South), (86, 6, South), (85, 9, South), (12, 8, South), (11, 23, East), (12, 8, East), (84, 11, East), (10, 20, East), (9, 19, East), (83, 12, East), (82, 15, East), (8, 16, East), (3, 17, East), (2, 18, North), (1, 21, North), (2, 18, East), (1, 21, East), (0, 22, North), (0, 22, None), (0, 22, East), (11, 23, South), (0, 22, South), (13, 25, South), (15, 24, South), (17, 27, South), (14, 26, South), (19, 29, South), (21, 28, South), ), ((21, 3, South), (22, 2, South), (18, 5, South), (17, 4, South), (15, 7, South), (16, 6, South), (12, 9, South), (11, 8, South), (0, 23, East), (11, 8, East), (10, 11, East), (1, 20, East), (2, 19, East), (9, 12, East), (8, 15, East), (3, 16, East), (2, 19, North), (3, 16, West), (2, 19, West), (1, 20, North), (0, 23, North), (1, 20, West), (0, 23, West), (0, 23, None), (0, 23, South), (13, 24, West), (14, 27, West), (13, 24, South), (14, 27, South), (19, 28, West), (20, 31, West), (19, 28, South), ), ((17, 3, South), (18, 2, South), (16, 5, South), (15, 4, South), (11, 7, South), (12, 6, South), (11, 7, East), (0, 24, East), (1, 23, East), (10, 8, East), (9, 11, East), (2, 20, East), (3, 19, East), (8, 12, East), (7, 15, East), (4, 16, East), (3, 19, North), (4, 16, West), (3, 19, West), (2, 20, North), (1, 23, North), (2, 20, West), (1, 23, West), (0, 24, North), (0, 24, None), (0, 24, West), (13, 27, West), (0, 24, South), (13, 27, South), (14, 28, West), (19, 31, West), (14, 28, South), ), ((18, 3, South), (87, 2, South), (86, 5, South), (16, 4, South), (12, 7, South), (85, 6, South), (12, 7, East), (11, 24, East), (10, 23, East), (84, 8, East), (83, 11, East), (9, 20, East), (8, 19, East), (82, 12, East), (119, 15, East), (7, 16, East), (4, 17, East), (3, 18, North), (2, 21, North), (3, 18, East), (2, 21, East), (1, 22, North), (0, 25, North), (1, 22, East), (0, 25, East), (0, 25, None), (0, 25, South), (11, 24, South), (15, 27, South), (13, 26, South), (14, 29, South), (17, 28, South), ), ((16, 3, South), (86, 2, South), (85, 5, South), (12, 4, South), (11, 27, East), (12, 4, East), (84, 7, East), (10, 24, East), (9, 23, East), (83, 8, East), (82, 11, East), (8, 20, East), (7, 19, East), (119, 12, East), (118, 15, East), (6, 16, East), (5, 17, East), (4, 18, North), (3, 21, North), (4, 18, East), (3, 21, East), (2, 22, North), (1, 25, North), (2, 22, East), (1, 25, East), (0, 26, North), (0, 26, None), (0, 26, East), (11, 27, South), (0, 26, South), (13, 29, South), (15, 28, South), ), ((15, 3, South), (16, 2, South), (12, 5, South), (11, 4, South), (0, 27, East), (11, 4, East), (10, 7, East), (1, 24, East), (2, 23, East), (9, 8, East), (8, 11, East), (3, 20, East), (4, 19, East), (7, 12, East), (6, 15, East), (5, 16, East), (4, 19, North), (5, 16, West), (4, 19, West), (3, 20, North), (2, 23, North), (3, 20, West), (2, 23, West), (1, 24, North), (0, 27, North), (1, 24, West), (0, 27, West), (0, 27, None), (0, 27, South), (13, 28, West), (14, 31, West), (13, 28, South), ), ((11, 3, South), (12, 2, South), (11, 3, East), (0, 28, East), (1, 27, East), (10, 4, East), (9, 7, East), (2, 24, East), (3, 23, East), (8, 8, East), (7, 11, East), (4, 20, East), (5, 19, East), (6, 12, East), (81, 15, East), (79, 16, East), (5, 19, North), (79, 16, West), (5, 19, West), (4, 20, North), (3, 23, North), (4, 20, West), (3, 23, West), (2, 24, North), (1, 27, North), (2, 24, West), (1, 27, West), (0, 28, North), (0, 28, None), (0, 28, West), (13, 31, West), (0, 28, South), ), ((12, 3, South), (85, 2, South), (12, 3, East), (11, 28, East), (10, 27, East), (84, 4, East), (83, 7, East), (9, 24, East), (8, 23, East), (82, 8, East), (119, 11, East), (7, 20, East), (6, 19, East), (118, 12, East), (117, 15, East), (81, 16, East), (79, 17, East), (5, 18, North), (4, 21, North), (5, 18, East), (4, 21, East), (3, 22, North), (2, 25, North), (3, 22, East), (2, 25, East), (1, 26, North), (0, 29, North), (1, 26, East), (0, 29, East), (0, 29, None), (0, 29, South), (11, 28, South), ), ((11, 31, East), (12, 0, East), (84, 3, East), (10, 28, East), (9, 27, East), (83, 4, East), (82, 7, East), (8, 24, East), (7, 23, East), (119, 8, East), (118, 11, East), (6, 20, East), (81, 19, East), (117, 12, East), (116, 15, East), (115, 16, East), (114, 17, East), (79, 18, North), (5, 21, North), (79, 18, East), (5, 21, East), (4, 22, North), (3, 25, North), (4, 22, East), (3, 25, East), (2, 26, North), (1, 29, North), (2, 26, East), (1, 29, East), (0, 30, North), (0, 30, None), (0, 30, East), ), ((0, 31, East), (11, 0, East), (10, 3, East), (1, 28, East), (2, 27, East), (9, 4, East), (8, 7, East), (3, 24, East), (4, 23, East), (7, 8, East), (6, 11, East), (5, 20, East), (79, 19, East), (81, 12, East), (115, 15, East), (114, 16, East), (79, 19, North), (114, 16, West), (79, 19, West), (5, 20, North), (4, 23, North), (5, 20, West), (4, 23, West), (3, 24, North), (2, 27, North), (3, 24, West), (2, 27, West), (1, 28, North), (0, 31, North), (1, 28, West), (0, 31, West), (0, 31, None), ), )
U5 = ((1, East, 3, North, None, 2, North, None, 1), (0, West, 2, North, None, 3, North, None, 0), (3, West, 5, North, None, 4, North, None, 1), (2, East, 4, North, None, 5, North, None, 0), (5, East, 7, North, None, 6, North, None, 1), (4, West, 6, North, None, 7, North, None, 0), (7, West, 9, North, None, 8, North, None, 1), (6, East, 8, North, None, 9, North, None, 0), (9, East, 11, North, None, 10, North, None, 1), (8, West, 10, North, None, 11, North, None, 0), (11, West, 13, North, None, 12, North, None, 1), (10, East, 12, North, None, 13, North, None, 0), (13, East, 15, North, None, 14, North, None, 1), (12, West, 14, North, None, 15, North, None, 0), (15, West, 16, West, West, 16, West, None, 1), (14, East, 16, West, None, 16, West, West, 0), (17, West, 19, South, None, 18, South, None, 1), (16, East, 18, South, None, 19, South, None, 0), (19, East, 21, South, None, 20, South, None, 1), (18, West, 20, South, None, 21, South, None, 0), (21, West, 23, South, None, 22, South, None, 1), (20, East, 22, South, None, 23, South, None, 0), (23, East, 25, South, None, 24, South, None, 1), (22, West, 24, South, None, 25, South, None, 0), (25, West, 27, South, None, 26, South, None, 1), (24, East, 26, South, None, 27, South, None, 0), (27, East, 29, South, None, 28, South, None, 1), (26, West, 28, South, None, 29, South, None, 0), (29, West, 31, South, None, 30, South, None, 1), (28, East, 30, South, None, 31, South, None, 0), (31, East, 0, East, East, 0, East, None, 1), (30, West, 0, East, None, 0, East, East, 0), )
D5 = ((99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 8, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1), (1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 9, 10, 9, 8, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2), (2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 4, 3), (1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2), (2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3), (3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 5, 4), (4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5), (3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4), (4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5), (5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7), (5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7), (7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 4, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 9, 8), (8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 8, 9, 10, 9), (7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 9, 8), (8, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7), (9, 10, 9, 8, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8), (8, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 4, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7), (7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6), (6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5), (7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6), (6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3, 4, 5), (5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4, 5, 4), (4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3, 4, 3), (5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2, 3, 4), (4, 5, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1, 2, 3), (3, 4, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2, 3, 2), (2, 3, 2, 1, 2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1, 2, 1), (3, 4, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 9, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99, 1, 2), (2, 3, 4, 3, 4, 5, 6, 5, 6, 7, 8, 7, 8, 9, 10, 9, 8, 7, 6, 7, 6, 5, 4, 5, 4, 3, 2, 3, 2, 1, 99, 1), (1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8, 9, 8, 7, 8, 7, 6, 5, 6, 5, 4, 3, 4, 3, 2, 1, 2, 1, 99), )
def sow_5_0(bounds):
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 8

def sow_5_1(bounds):
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 9

def sow_5_2(bounds):
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 10

def sow_5_3(bounds):
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 11

def sow_5_4(bounds):
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 12

def sow_5_5(bounds):
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 13

def sow_5_6(bounds):
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 14

def sow_5_7(bounds):
    bounds[7] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 15

def sow_5_8(bounds):
    bounds[8] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 16

def sow_5_9(bounds):
    bounds[9] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 17

def sow_5_10(bounds):
    bounds[10] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 18

def sow_5_11(bounds):
    bounds[11] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 19

def sow_5_12(bounds):
    bounds[12] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 20

def sow_5_13(bounds):
    bounds[13] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 21

def sow_5_14(bounds):
    bounds[14] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 22

def sow_5_15(bounds):
    bounds[15] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 23

def sow_5_16(bounds):
    bounds[16] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 24

def sow_5_17(bounds):
    bounds[17] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 25

def sow_5_18(bounds):
    bounds[18] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 26

def sow_5_19(bounds):
    bounds[19] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 27

def sow_5_20(bounds):
    bounds[20] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 28

def sow_5_21(bounds):
    bounds[21] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 29

def sow_5_22(bounds):
    bounds[22] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    return 30

def sow_5_23(bounds):
    bounds[23] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 31

def sow_5_24(bounds):
    bounds[24] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 0

def sow_5_25(bounds):
    bounds[25] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 1

def sow_5_26(bounds):
    bounds[26] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 2

def sow_5_27(bounds):
    bounds[27] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 3

def sow_5_28(bounds):
    bounds[28] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 4

def sow_5_29(bounds):
    bounds[29] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(South)
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    return 5

def sow_5_30(bounds):
    bounds[30] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    return 6

def sow_5_31(bounds):
    bounds[31] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[0] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[1] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[2] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    bounds[3] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[4] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(East)
    bounds[5] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(North)
    bounds[6] = BOUND_DT[get_water() * 64] + get_time()
    plant(PUMPKIN)
    move(West)
    return 7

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
    move(East)
def jump_7():
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
def jump_8():
    move(North)
    move(North)
    move(North)
    move(East)
def jump_9():
    move(North)
    move(North)
    move(East)
def jump_10():
    move(North)
    move(East)
def jump_11():
    move(East)
def jump_12():
    move(East)
    move(East)
def jump_13():
    move(South)
def jump_14():
    move(South)
    move(South)
def jump_15():
    move(East)
    move(South)
def jump_16():
    move(East)
    move(East)
    move(South)
def jump_17():
    move(East)
    move(South)
    move(South)
def jump_18():
    move(East)
    move(East)
    move(South)
    move(South)
def jump_19():
    move(South)
    move(South)
    move(South)
def jump_20():
    move(South)
    move(South)
    move(South)
    move(South)
def jump_21():
    move(East)
    move(South)
    move(South)
    move(South)
def jump_22():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
def jump_23():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_24():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_25():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_26():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
def jump_27():
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
def jump_28():
    move(South)
    move(South)
    move(South)
    move(West)
def jump_29():
    move(South)
    move(South)
    move(West)
def jump_30():
    move(South)
    move(West)
def jump_31():
    move(West)
def jump_32():
    move(North)
    move(West)
def jump_33():
    move(North)
    move(North)
    move(West)
def jump_34():
    move(North)
    move(North)
    move(North)
    move(West)
def jump_35():
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_36():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_37():
    move(South)
    move(South)
    move(South)
    move(East)
def jump_38():
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_39():
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
    move(South)
def jump_40():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_41():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
def jump_42():
    move(South)
    move(South)
    move(East)
def jump_43():
    move(South)
    move(South)
    move(East)
    move(South)
def jump_44():
    move(South)
    move(South)
    move(East)
    move(South)
    move(South)
def jump_45():
    move(South)
    move(East)
def jump_46():
    move(South)
    move(East)
    move(South)
def jump_47():
    move(South)
    move(East)
    move(South)
    move(South)
def jump_48():
    move(West)
    move(North)
    move(North)
def jump_49():
    move(West)
    move(North)
def jump_50():
    move(South)
    move(South)
    move(South)
    move(West)
    move(West)
def jump_51():
    move(South)
    move(South)
    move(West)
    move(West)
def jump_52():
    move(South)
    move(West)
    move(West)
def jump_53():
    move(West)
    move(West)
def jump_54():
    move(West)
    move(North)
    move(West)
def jump_55():
    move(West)
    move(North)
    move(North)
    move(West)
def jump_56():
    move(West)
    move(North)
    move(North)
    move(North)
def jump_57():
    move(West)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_58():
    move(North)
    move(West)
    move(North)
    move(North)
def jump_59():
    move(North)
    move(West)
    move(North)
def jump_60():
    move(North)
    move(West)
    move(West)
def jump_61():
    move(North)
    move(West)
    move(North)
    move(West)
def jump_62():
    move(North)
    move(West)
    move(North)
    move(North)
    move(West)
def jump_63():
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
def jump_64():
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_65():
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
def jump_66():
    move(North)
    move(North)
    move(West)
    move(North)
def jump_67():
    move(North)
    move(North)
    move(West)
    move(West)
def jump_68():
    move(North)
    move(North)
    move(West)
    move(North)
    move(West)
def jump_69():
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
    move(West)
def jump_70():
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
def jump_71():
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_72():
    move(North)
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
def jump_73():
    move(North)
    move(North)
    move(North)
    move(West)
    move(North)
def jump_74():
    move(North)
    move(North)
    move(North)
    move(West)
    move(West)
def jump_75():
    move(North)
    move(North)
    move(North)
    move(West)
    move(North)
    move(West)
def jump_76():
    move(North)
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
    move(West)
def jump_77():
    move(North)
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
def jump_78():
    move(North)
    move(North)
    move(North)
    move(West)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_79():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
def jump_80():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
def jump_81():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
def jump_82():
    move(North)
    move(North)
    move(North)
    move(East)
    move(East)
def jump_83():
    move(North)
    move(North)
    move(East)
    move(East)
def jump_84():
    move(North)
    move(East)
    move(East)
def jump_85():
    move(East)
    move(East)
    move(East)
def jump_86():
    move(East)
    move(East)
    move(East)
    move(South)
def jump_87():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
def jump_88():
    move(East)
    move(South)
    move(East)
def jump_89():
    move(East)
    move(South)
    move(East)
    move(South)
def jump_90():
    move(East)
    move(South)
    move(East)
    move(South)
    move(South)
def jump_91():
    move(East)
    move(East)
    move(South)
    move(East)
def jump_92():
    move(East)
    move(East)
    move(South)
    move(East)
    move(South)
def jump_93():
    move(East)
    move(East)
    move(South)
    move(East)
    move(South)
    move(South)
def jump_94():
    move(East)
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
    move(South)
    move(South)
def jump_97():
    move(East)
    move(South)
    move(South)
    move(East)
def jump_98():
    move(East)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_99():
    move(East)
    move(South)
    move(South)
    move(East)
    move(South)
    move(South)
def jump_100():
    move(East)
    move(South)
    move(South)
    move(South)
    move(East)
def jump_101():
    move(East)
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_102():
    move(East)
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
    move(South)
def jump_103():
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_104():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(East)
def jump_105():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
def jump_106():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(East)
    move(South)
    move(South)
def jump_107():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_108():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
def jump_109():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_110():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_111():
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
    move(West)
def jump_112():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
    move(West)
def jump_113():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
    move(West)
def jump_114():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
def jump_115():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
def jump_116():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
    move(East)
def jump_117():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
    move(East)
def jump_118():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
    move(East)
def jump_119():
    move(North)
    move(North)
    move(North)
    move(North)
    move(East)
    move(East)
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
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_123():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
def jump_124():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
def jump_125():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
    move(West)
def jump_126():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
    move(West)
def jump_127():
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
    move(West)
def jump_128():
    move(South)
    move(South)
    move(South)
    move(South)
    move(West)
    move(West)
def jump_129():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
    move(West)
def jump_130():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(West)
JUMPS = (jump_0, jump_1, jump_2, jump_3, jump_4, jump_5, jump_6, jump_7, jump_8, jump_9, jump_10, jump_11, jump_12, jump_13, jump_14, jump_15, jump_16, jump_17, jump_18, jump_19, jump_20, jump_21, jump_22, jump_23, jump_24, jump_25, jump_26, jump_27, jump_28, jump_29, jump_30, jump_31, jump_32, jump_33, jump_34, jump_35, jump_36, jump_37, jump_38, jump_39, jump_40, jump_41, jump_42, jump_43, jump_44, jump_45, jump_46, jump_47, jump_48, jump_49, jump_50, jump_51, jump_52, jump_53, jump_54, jump_55, jump_56, jump_57, jump_58, jump_59, jump_60, jump_61, jump_62, jump_63, jump_64, jump_65, jump_66, jump_67, jump_68, jump_69, jump_70, jump_71, jump_72, jump_73, jump_74, jump_75, jump_76, jump_77, jump_78, jump_79, jump_80, jump_81, jump_82, jump_83, jump_84, jump_85, jump_86, jump_87, jump_88, jump_89, jump_90, jump_91, jump_92, jump_93, jump_94, jump_95, jump_96, jump_97, jump_98, jump_99, jump_100, jump_101, jump_102, jump_103, jump_104, jump_105, jump_106, jump_107, jump_108, jump_109, jump_110, jump_111, jump_112, jump_113, jump_114, jump_115, jump_116, jump_117, jump_118, jump_119, jump_120, jump_121, jump_122, jump_123, jump_124, jump_125, jump_126, jump_127, jump_128, jump_129, jump_130, )
ROUTES = ((P0, S0, R0, H0, U0, W0, D0, 0), (P1, S1, R1, H1, U1, W1, D1, 0), (P2, S2, R2, H2, U2, W2, D2, 1), (P3, S3, R3, H3, U3, W3, D3, 0), (P4, S4, R4, H4, U4, W4, D4, 0), (P5, S5, R5, H5, U5, W5, D5, 0), )

PUMPKIN = Entities.Pumpkin
DEAD = Entities.Dead_Pumpkin
TARGET = 200000000


def dispatch(lo, hi):
    if hi - lo == 1:
        work(JOBS[lo])
        if num_items(Items.Pumpkin) >= TARGET:
            clear()
        return
    mid = (lo + hi) // 2
    child = spawn_drone(dispatch, mid, hi)
    dispatch(lo, mid)


def get_w():
    t = get_time()
    if t >= 68:
        return 0.73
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
        if pos >= 0:
            if not has_finished(child):
                cx, cy = points[pos]
                entry = FIRST[own_id // 2][cy]
                own_rank = own[2]
                while cx + 1 < entry:
                    if has_finished(child):
                        break
                    nx = cx + 1
                    np = own_rank[nx + s * cy]
                    if np < 0:
                        break
                    move(East)
                    cx = nx
                    pos = np
                if not has_finished(child):
                    if measure(East) == None:
                        move(East)
                        if get_entity_type() == DEAD:
                            plant(PUMPKIN)
                            wet_tail()
                            if settle_last(pos, w, s, child, get_time() - 3.6) < 0:
                                pos = -1
                        move(West)
                    if pos >= 0 and not has_finished(child):
                        d_pat = North
                        dy_pat = 1
                        if cy * 2 >= s:
                            d_pat = South
                            dy_pat = -1
                        steps_p = 8
                        while steps_p and not has_finished(child):
                            ny = cy + dy_pat
                            if ny < 0 or ny >= s:
                                break
                            if FIRST[own_id // 2][ny] != cx + 1:
                                break
                            np = own_rank[cx + s * ny]
                            if np < 0:
                                break
                            move(d_pat)
                            cy = ny
                            pos = np
                            steps_p -= 1
                            if measure(East) == None:
                                move(East)
                                if get_entity_type() == DEAD:
                                    plant(PUMPKIN)
                                    wet_tail()
                                    if settle_last(pos, w, s, child, get_time() - 3.6) < 0:
                                        pos = -1
                                        move(West)
                                        break
                                move(West)
        right = wait_for(child)
        if pos < 0:
            return
        if not right:
            return
        if num_items(Items.Pumpkin) >= TARGET:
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
            continue
    pos = half(route, pos, cold, w, s, None)
    if pos >= 0:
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
    if get_water() < w:
        if num_items(Items.Water) >= WATER_RESERVE:
            use_item(Items.Water)


def wet_tail():
    water = get_water()
    if water < 0.76:
        stock = num_items(Items.Water)
        if water < 0.50:
            if stock >= 16:
                use_item(Items.Water, 2)
            elif stock >= WATER_RESERVE:
                use_item(Items.Water)
        elif stock >= WATER_RESERVE:
            use_item(Items.Water)


def half(route, pos, cold, w, s, child):
    points, steps, rank, paths, uturn, warm, dist, is2 = route
    n = len(points)
    wave_t0 = get_time()
    pending = []
    bounds = {}
    if True:
        if cold:
            for i in range(n):
                till()
                bounds[pos] = BOUND_DT[get_water() * 64] + get_time()
                plant(PUMPKIN)
                if is2:
                    step, extra, pos = steps[pos]
                    move(step)
                    if extra:
                        move(extra)
                else:
                    step, pos = steps[pos]
                    move(step)
        elif n == 32:
            for i in range(4):
                pos = warm[pos](bounds)
        elif n == 25:
            for i in range(5):
                pos = warm[pos](bounds)
        else:
            for i in range(3):
                pos = warm[pos](bounds)
        rem = n
        last_single = -1
        p0 = uturn[pos]
        if p0 != None:
            if not p0[8]:
                if not can_harvest():
                    if get_entity_type() == DEAD:
                        plant(PUMPKIN)
                        if get_water() < w:
                            if num_items(Items.Water) >= WATER_RESERVE:
                                use_item(Items.Water)
                        bounds[pos] = BOUND_DT[get_water() * 64] + get_time()
                    elif get_water() < w:
                        if num_items(Items.Water) >= WATER_RESERVE:
                            use_item(Items.Water)
                    pending.append(pos)
                last_single = p0[0]
                if is2:
                    step, extra, pos = steps[pos]
                    move(step)
                    if extra:
                        move(extra)
                else:
                    step, pos = steps[pos]
                    move(step)
                rem -= 1
        while rem:
            a_ripe = can_harvest()
            if not a_ripe:
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                    if get_water() < w:
                        if num_items(Items.Water) >= WATER_RESERVE:
                            use_item(Items.Water)
                    bounds[pos] = BOUND_DT[get_water() * 64] + get_time()
                elif get_water() < w:
                    if num_items(Items.Water) >= WATER_RESERVE:
                        use_item(Items.Water)
                pending.append(pos)
            u = uturn[pos]
            if u != None:
                if rem >= 2:
                    other, dir_co, ns, s1, s2, no, o1, o2, is_f = u
                    now = get_time()
                    mo = measure(dir_co)
                    other_ok = False
                    if mo != None:
                        if now >= bounds[other]:
                            other_ok = True
                        elif a_ripe:
                            if mo == measure():
                                other_ok = True
                    if other_ok:
                        if rem > 2:
                            if rem == 3:
                                if last_single >= 0:
                                    app, near, lk = paths[pos][last_single]
                                    if app:
                                        JUMPS[app]()
                                    if lk:
                                        move(lk)
                                    pos = last_single
                                    rem -= 2
                                    continue
                            move(s1)
                            if s2:
                                move(s2)
                            pos = ns
                    else:
                        move(dir_co)
                        pos = other
                        if mo == None:
                            plant(PUMPKIN)
                            if get_water() < w:
                                if num_items(Items.Water) >= WATER_RESERVE:
                                    use_item(Items.Water)
                            bounds[other] = BOUND_DT[get_water() * 64] + get_time()
                            pending.append(other)
                        elif not can_harvest():
                            if get_entity_type() == DEAD:
                                plant(PUMPKIN)
                                if get_water() < w:
                                    if num_items(Items.Water) >= WATER_RESERVE:
                                        use_item(Items.Water)
                                bounds[other] = BOUND_DT[get_water() * 64] + get_time()
                            elif get_water() < w:
                                if num_items(Items.Water) >= WATER_RESERVE:
                                    use_item(Items.Water)
                            pending.append(other)
                        if rem > 2:
                            if rem == 3:
                                if last_single >= 0:
                                    app, near, lk = paths[pos][last_single]
                                    if app:
                                        JUMPS[app]()
                                    if lk:
                                        move(lk)
                                    pos = last_single
                                    rem -= 2
                                    continue
                            move(o1)
                            if o2:
                                move(o2)
                            pos = no
                    rem -= 2
                    continue
            if rem > 1:
                if rem == 2:
                    if last_single >= 0:
                        app, near, lk = paths[pos][last_single]
                        if app:
                            JUMPS[app]()
                        if lk:
                            move(lk)
                        pos = last_single
                        rem -= 1
                        continue
                if is2:
                    step, extra, pos = steps[pos]
                    move(step)
                    if extra:
                        move(extra)
                else:
                    step, pos = steps[pos]
                    move(step)
            rem -= 1
    else:
        if cold:
            for i in range(n):
                till()
                plant(PUMPKIN)
                step, pos = steps[pos]
                move(step)
        else:
            for i in range(3):
                pos = warm[pos]()
        rem = n
        while rem:
            a_ripe = can_harvest()
            if not a_ripe:
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                    wet(w)
                    bounds[pos] = BOUND_DT[get_water() * 64] + get_time()
                elif get_water() < w:
                    if num_items(Items.Water) >= WATER_RESERVE:
                        use_item(Items.Water)
                pending.append(pos)
            else:
                u = uturn[pos]
                if u != None:
                    if rem >= 4:
                        b, c, d, dir_ab, dir_ad, dir_dc, dir_cd = u
                        mb = measure(dir_ab)
                        if mb != None:
                            if mb == measure():
                                move(dir_ad)
                                pos = d
                                d_ripe = can_harvest()
                                if not d_ripe:
                                    if get_entity_type() == DEAD:
                                        plant(PUMPKIN)
                                    if get_water() < w:
                                        if num_items(Items.Water) >= WATER_RESERVE:
                                            use_item(Items.Water)
                                    pending.append(pos)
                                    c_ok = False
                                    c_dead = False
                                else:
                                    mc = measure(dir_dc)
                                    if mc == None:
                                        c_ok = False
                                        c_dead = True
                                    elif mc == measure():
                                        c_ok = True
                                        c_dead = False
                                    else:
                                        c_ok = False
                                        c_dead = False
                                if not c_ok:
                                    move(dir_dc)
                                    if c_dead:
                                        plant(PUMPKIN)
                                        if get_water() < w:
                                            if num_items(Items.Water) >= WATER_RESERVE:
                                                use_item(Items.Water)
                                        pending.append(c)
                                    elif not can_harvest():
                                        if get_entity_type() == DEAD:
                                            plant(PUMPKIN)
                                        if get_water() < w:
                                            if num_items(Items.Water) >= WATER_RESERVE:
                                                use_item(Items.Water)
                                        pending.append(c)
                                    if rem > 4:
                                        move(dir_cd)
                                        step, pos = steps[d]
                                        move(step)
                                    else:
                                        pos = c
                                elif rem > 4:
                                    step, pos = steps[d]
                                    move(step)
                                rem -= 4
                                continue
            if rem > 1:
                step, pos = steps[pos]
                move(step)
            rem -= 1
    return finish(pos, pending, paths, dist, bounds, w, s, child, wave_t0)


def finish(pos, pending, paths, dist, bounds, w, s, child, wave_t0):
    active = len(pending)
    checks = 0
    while active:
        if not checks:
            if get_time() >= 335:
                if num_items(Items.Pumpkin) >= TARGET:
                    return -1
        checks += 1
        if checks == 12:
            checks = 0
        if active == 1:
            target = pending[0]
            approach, near, look = paths[pos][target]
            if approach:
                JUMPS[approach]()
            pos = near
            if look:
                now = get_time()
                ml = measure(look)
                if ml != None:
                    if now >= bounds[target]:
                        return pos
                    if ml == measure():
                        return pos
                    move(look)
                    pos = target
                    return settle_last(pos, w, s, child, wave_t0)
                move(look)
                pos = target
                plant(PUMPKIN)
                wet_tail()
                return settle_last(pos, w, s, child, wave_t0)
            return settle_last(pos, w, s, child, wave_t0)
        rest = []
        if active >= 3:
            for target in pending:
                approach, near, look = paths[pos][target]
                if approach:
                    JUMPS[approach]()
                pos = near
                if look:
                    now = get_time()
                    ml = measure(look)
                    if ml == None:
                        move(look)
                        pos = target
                        plant(PUMPKIN)
                        if active <= 2:
                            wet_tail()
                        else:
                            wet(w)
                        bounds[target] = BOUND_DT[get_water() * 64] + get_time()
                        if active == 1:
                            return settle_last(target, w, s, child, wave_t0)
                        rest.append(target)
                        continue
                    if now >= bounds[target]:
                        active -= 1
                        continue
                    if ml == measure():
                        active -= 1
                        continue
                    move(look)
                    pos = target
                if active == 1:
                    return settle_last(target, w, s, child, wave_t0)
                if can_harvest():
                    active -= 1
                    continue
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                    if active <= 2:
                        wet_tail()
                    else:
                        wet(w)
                    bounds[target] = BOUND_DT[get_water() * 64] + get_time()
                rest.append(target)
        else:
            c0 = pending[0]
            c1 = pending[1]
            row = dist[pos]
            if row[c1] < row[c0]:
                c0, c1 = c1, c0
            for target in (c0, c1):
                approach, near, look = paths[pos][target]
                if approach:
                    JUMPS[approach]()
                pos = near
                if look:
                    now = get_time()
                    ml = measure(look)
                    if ml == None:
                        move(look)
                        pos = target
                        plant(PUMPKIN)
                        if active <= 2:
                            wet_tail()
                        else:
                            wet(w)
                        bounds[target] = BOUND_DT[get_water() * 64] + get_time()
                        if active == 1:
                            return settle_last(target, w, s, child, wave_t0)
                        rest.append(target)
                        continue
                    if now >= bounds[target]:
                        active -= 1
                        continue
                    if ml == measure():
                        active -= 1
                        continue
                    move(look)
                    pos = target
                if active == 1:
                    return settle_last(target, w, s, child, wave_t0)
                if can_harvest():
                    active -= 1
                    continue
                if get_entity_type() == DEAD:
                    plant(PUMPKIN)
                    if active <= 2:
                        wet_tail()
                    else:
                        wet(w)
                    bounds[target] = BOUND_DT[get_water() * 64] + get_time()
                rest.append(target)
        pending = rest
    return pos


def settle_last(pos, w, s, child, wave_t0):
    doses = 0
    next_dose = get_time()
    stopped = 0
    late = 3.6
    if s == 6:
        late = 2.2
    elif s == 7:
        late = 2.9
    if not can_harvest():
        wet_tail()
    while not can_harvest():
        if get_entity_type() == DEAD:
            plant(PUMPKIN)
            wet_tail()
            next_dose = get_time()
        if doses < FORCE_LIMIT:
            now = get_time()
            if now >= next_dose:
                on_crit = False
                reserve = 16
                if child != None:
                    if has_finished(child):
                        on_crit = True
                        reserve = 1
                        if s == 7:
                            reserve = 4
                        elif s == 6:
                            reserve = 8
                elif now - wave_t0 >= late:
                    on_crit = True
                    reserve = 2
                    if s == 7:
                        reserve = 6
                    elif s == 6:
                        reserve = 10
                if on_crit:
                    if num_items(Items.Pumpkin) < 199500000:
                        if num_items(Items.Fertilizer) >= reserve:
                            if use_item(Items.Fertilizer):
                                doses += 1
                            next_dose = get_time() + 0.06
                        else:
                            next_dose = now + 0.25
        stopped += 1
        if stopped == 96:
            if get_time() >= 335:
                if num_items(Items.Pumpkin) >= TARGET:
                    return -1
            stopped = 0
    return pos


if __name__ == "__main__":
    lb_pumpkins()

