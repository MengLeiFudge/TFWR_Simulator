from __builtins__ import *
# 完整轮时间：实机 3:15.804（2026-12-10，37 轮，请求 618）。原版随机模拟 3:12.301（38 轮）。
# 8×8 单机扫雷。优先走相邻安全格，遇到断点就从静态表选择短跳落点。
# 约束按邻格增量更新，余一至两颗雷时用三进制表示约束并精确配对。

def lb_dynamite_single():
    size = get_world_size()
    n_cells = size * size
    total_mines = (n_cells * 135 + 500) // 1000
    half = size // 2

    d8 = [
        [0, 1, 2, 3, 4, 3, 2, 1],
        [1, 0, 1, 2, 3, 4, 3, 2],
        [2, 1, 0, 1, 2, 3, 4, 3],
        [3, 2, 1, 0, 1, 2, 3, 4],
        [4, 3, 2, 1, 0, 1, 2, 3],
        [3, 4, 3, 2, 1, 0, 1, 2],
        [2, 3, 4, 3, 2, 1, 0, 1],
        [1, 2, 3, 4, 3, 2, 1, 0],
    ]

    # 邻接表按 8×8 盘面展开。64 是越界哨兵。
    near = [
        [1, 8, 9], [0, 2, 8, 9, 10], [1, 3, 9, 10, 11], [2, 4, 10, 11, 12], [3, 5, 11, 12, 13], [4, 6, 12, 13, 14], [5, 7, 13, 14, 15], [6, 14, 15],
        [0, 1, 9, 16, 17], [0, 1, 2, 8, 10, 16, 17, 18], [1, 2, 3, 9, 11, 17, 18, 19], [2, 3, 4, 10, 12, 18, 19, 20], [3, 4, 5, 11, 13, 19, 20, 21], [4, 5, 6, 12, 14, 20, 21, 22], [5, 6, 7, 13, 15, 21, 22, 23], [6, 7, 14, 22, 23],
        [8, 9, 17, 24, 25], [8, 9, 10, 16, 18, 24, 25, 26], [9, 10, 11, 17, 19, 25, 26, 27], [10, 11, 12, 18, 20, 26, 27, 28], [11, 12, 13, 19, 21, 27, 28, 29], [12, 13, 14, 20, 22, 28, 29, 30], [13, 14, 15, 21, 23, 29, 30, 31], [14, 15, 22, 30, 31],
        [16, 17, 25, 32, 33], [16, 17, 18, 24, 26, 32, 33, 34], [17, 18, 19, 25, 27, 33, 34, 35], [18, 19, 20, 26, 28, 34, 35, 36], [19, 20, 21, 27, 29, 35, 36, 37], [20, 21, 22, 28, 30, 36, 37, 38], [21, 22, 23, 29, 31, 37, 38, 39], [22, 23, 30, 38, 39],
        [24, 25, 33, 40, 41], [24, 25, 26, 32, 34, 40, 41, 42], [25, 26, 27, 33, 35, 41, 42, 43], [26, 27, 28, 34, 36, 42, 43, 44], [27, 28, 29, 35, 37, 43, 44, 45], [28, 29, 30, 36, 38, 44, 45, 46], [29, 30, 31, 37, 39, 45, 46, 47], [30, 31, 38, 46, 47],
        [32, 33, 41, 48, 49], [32, 33, 34, 40, 42, 48, 49, 50], [33, 34, 35, 41, 43, 49, 50, 51], [34, 35, 36, 42, 44, 50, 51, 52], [35, 36, 37, 43, 45, 51, 52, 53], [36, 37, 38, 44, 46, 52, 53, 54], [37, 38, 39, 45, 47, 53, 54, 55], [38, 39, 46, 54, 55],
        [40, 41, 49, 56, 57], [40, 41, 42, 48, 50, 56, 57, 58], [41, 42, 43, 49, 51, 57, 58, 59], [42, 43, 44, 50, 52, 58, 59, 60], [43, 44, 45, 51, 53, 59, 60, 61], [44, 45, 46, 52, 54, 60, 61, 62], [45, 46, 47, 53, 55, 61, 62, 63], [46, 47, 54, 62, 63],
        [48, 49, 57], [48, 49, 50, 56, 58], [49, 50, 51, 57, 59], [50, 51, 52, 58, 60], [51, 52, 53, 59, 61], [52, 53, 54, 60, 62], [53, 54, 55, 61, 63], [54, 55, 62],
    ]

    ortho = [
        [1, 8], [0, 2, 9], [1, 3, 10], [2, 4, 11], [3, 5, 12], [4, 6, 13], [5, 7, 14], [6, 15],
        [0, 9, 16], [1, 8, 10, 17], [2, 9, 11, 18], [3, 10, 12, 19], [4, 11, 13, 20], [5, 12, 14, 21], [6, 13, 15, 22], [7, 14, 23],
        [8, 17, 24], [9, 16, 18, 25], [10, 17, 19, 26], [11, 18, 20, 27], [12, 19, 21, 28], [13, 20, 22, 29], [14, 21, 23, 30], [15, 22, 31],
        [16, 25, 32], [17, 24, 26, 33], [18, 25, 27, 34], [19, 26, 28, 35], [20, 27, 29, 36], [21, 28, 30, 37], [22, 29, 31, 38], [23, 30, 39],
        [24, 33, 40], [25, 32, 34, 41], [26, 33, 35, 42], [27, 34, 36, 43], [28, 35, 37, 44], [29, 36, 38, 45], [30, 37, 39, 46], [31, 38, 47],
        [32, 41, 48], [33, 40, 42, 49], [34, 41, 43, 50], [35, 42, 44, 51], [36, 43, 45, 52], [37, 44, 46, 53], [38, 45, 47, 54], [39, 46, 55],
        [40, 49, 56], [41, 48, 50, 57], [42, 49, 51, 58], [43, 50, 52, 59], [44, 51, 53, 60], [45, 52, 54, 61], [46, 53, 55, 62], [47, 54, 63],
        [48, 57], [49, 56, 58], [50, 57, 59], [51, 58, 60], [52, 59, 61], [53, 60, 62], [54, 61, 63], [55, 62],
    ]

    o0 = [
        64, 64, 64, 64, 64, 64, 64, 64,
        0, 1, 2, 3, 4, 5, 6, 7,
        8, 9, 10, 11, 12, 13, 14, 15,
        16, 17, 18, 19, 20, 21, 22, 23,
        24, 25, 26, 27, 28, 29, 30, 31,
        32, 33, 34, 35, 36, 37, 38, 39,
        40, 41, 42, 43, 44, 45, 46, 47,
        48, 49, 50, 51, 52, 53, 54, 55,
    ]

    o1 = [
        64, 0, 1, 2, 3, 4, 5, 6,
        64, 8, 9, 10, 11, 12, 13, 14,
        64, 16, 17, 18, 19, 20, 21, 22,
        64, 24, 25, 26, 27, 28, 29, 30,
        64, 32, 33, 34, 35, 36, 37, 38,
        64, 40, 41, 42, 43, 44, 45, 46,
        64, 48, 49, 50, 51, 52, 53, 54,
        64, 56, 57, 58, 59, 60, 61, 62,
    ]

    o2 = [
        1, 2, 3, 4, 5, 6, 7, 64,
        9, 10, 11, 12, 13, 14, 15, 64,
        17, 18, 19, 20, 21, 22, 23, 64,
        25, 26, 27, 28, 29, 30, 31, 64,
        33, 34, 35, 36, 37, 38, 39, 64,
        41, 42, 43, 44, 45, 46, 47, 64,
        49, 50, 51, 52, 53, 54, 55, 64,
        57, 58, 59, 60, 61, 62, 63, 64,
    ]

    o3 = [
        8, 9, 10, 11, 12, 13, 14, 15,
        16, 17, 18, 19, 20, 21, 22, 23,
        24, 25, 26, 27, 28, 29, 30, 31,
        32, 33, 34, 35, 36, 37, 38, 39,
        40, 41, 42, 43, 44, 45, 46, 47,
        48, 49, 50, 51, 52, 53, 54, 55,
        56, 57, 58, 59, 60, 61, 62, 63,
        64, 64, 64, 64, 64, 64, 64, 64,
    ]

    d0_c = [
        64, 64, 64, 64, 64, 64, 64, 64,
        64, 0, 1, 2, 3, 4, 5, 6,
        64, 8, 9, 10, 11, 12, 13, 14,
        64, 16, 17, 18, 19, 20, 21, 22,
        64, 24, 25, 26, 27, 28, 29, 30,
        64, 32, 33, 34, 35, 36, 37, 38,
        64, 40, 41, 42, 43, 44, 45, 46,
        64, 48, 49, 50, 51, 52, 53, 54,
    ]

    d1_c = [
        64, 64, 64, 64, 64, 64, 64, 64,
        1, 2, 3, 4, 5, 6, 7, 64,
        9, 10, 11, 12, 13, 14, 15, 64,
        17, 18, 19, 20, 21, 22, 23, 64,
        25, 26, 27, 28, 29, 30, 31, 64,
        33, 34, 35, 36, 37, 38, 39, 64,
        41, 42, 43, 44, 45, 46, 47, 64,
        49, 50, 51, 52, 53, 54, 55, 64,
    ]

    d2_c = [
        64, 8, 9, 10, 11, 12, 13, 14,
        64, 16, 17, 18, 19, 20, 21, 22,
        64, 24, 25, 26, 27, 28, 29, 30,
        64, 32, 33, 34, 35, 36, 37, 38,
        64, 40, 41, 42, 43, 44, 45, 46,
        64, 48, 49, 50, 51, 52, 53, 54,
        64, 56, 57, 58, 59, 60, 61, 62,
        64, 64, 64, 64, 64, 64, 64, 64,
    ]

    d3_c = [
        9, 10, 11, 12, 13, 14, 15, 64,
        17, 18, 19, 20, 21, 22, 23, 64,
        25, 26, 27, 28, 29, 30, 31, 64,
        33, 34, 35, 36, 37, 38, 39, 64,
        41, 42, 43, 44, 45, 46, 47, 64,
        49, 50, 51, 52, 53, 54, 55, 64,
        57, 58, 59, 60, 61, 62, 63, 64,
        64, 64, 64, 64, 64, 64, 64, 64,
    ]

    cx_tab = [
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
        0, 1, 2, 3, 4, 5, 6, 7,
    ]

    cy_tab = [
        0, 0, 0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1, 1, 1,
        2, 2, 2, 2, 2, 2, 2, 2,
        3, 3, 3, 3, 3, 3, 3, 3,
        4, 4, 4, 4, 4, 4, 4, 4,
        5, 5, 5, 5, 5, 5, 5, 5,
        6, 6, 6, 6, 6, 6, 6, 6,
        7, 7, 7, 7, 7, 7, 7, 7,
    ]

    # 低四位记录未判定格数量，每颗已知雷贡献 -16。
    clue_slots = [
        (64, 64, 64, 64, 1, 64, 8, 9), (64, 64, 64, 0, 2, 8, 9, 10), (64, 64, 64, 1, 3, 9, 10, 11), (64, 64, 64, 2, 4, 10, 11, 12),
        (64, 64, 64, 3, 5, 11, 12, 13), (64, 64, 64, 4, 6, 12, 13, 14), (64, 64, 64, 5, 7, 13, 14, 15), (64, 64, 64, 6, 64, 14, 15, 64),
        (64, 0, 1, 64, 9, 64, 16, 17), (0, 1, 2, 8, 10, 16, 17, 18), (1, 2, 3, 9, 11, 17, 18, 19), (2, 3, 4, 10, 12, 18, 19, 20),
        (3, 4, 5, 11, 13, 19, 20, 21), (4, 5, 6, 12, 14, 20, 21, 22), (5, 6, 7, 13, 15, 21, 22, 23), (6, 7, 64, 14, 64, 22, 23, 64),
        (64, 8, 9, 64, 17, 64, 24, 25), (8, 9, 10, 16, 18, 24, 25, 26), (9, 10, 11, 17, 19, 25, 26, 27), (10, 11, 12, 18, 20, 26, 27, 28),
        (11, 12, 13, 19, 21, 27, 28, 29), (12, 13, 14, 20, 22, 28, 29, 30), (13, 14, 15, 21, 23, 29, 30, 31), (14, 15, 64, 22, 64, 30, 31, 64),
        (64, 16, 17, 64, 25, 64, 32, 33), (16, 17, 18, 24, 26, 32, 33, 34), (17, 18, 19, 25, 27, 33, 34, 35), (18, 19, 20, 26, 28, 34, 35, 36),
        (19, 20, 21, 27, 29, 35, 36, 37), (20, 21, 22, 28, 30, 36, 37, 38), (21, 22, 23, 29, 31, 37, 38, 39), (22, 23, 64, 30, 64, 38, 39, 64),
        (64, 24, 25, 64, 33, 64, 40, 41), (24, 25, 26, 32, 34, 40, 41, 42), (25, 26, 27, 33, 35, 41, 42, 43), (26, 27, 28, 34, 36, 42, 43, 44),
        (27, 28, 29, 35, 37, 43, 44, 45), (28, 29, 30, 36, 38, 44, 45, 46), (29, 30, 31, 37, 39, 45, 46, 47), (30, 31, 64, 38, 64, 46, 47, 64),
        (64, 32, 33, 64, 41, 64, 48, 49), (32, 33, 34, 40, 42, 48, 49, 50), (33, 34, 35, 41, 43, 49, 50, 51), (34, 35, 36, 42, 44, 50, 51, 52),
        (35, 36, 37, 43, 45, 51, 52, 53), (36, 37, 38, 44, 46, 52, 53, 54), (37, 38, 39, 45, 47, 53, 54, 55), (38, 39, 64, 46, 64, 54, 55, 64),
        (64, 40, 41, 64, 49, 64, 56, 57), (40, 41, 42, 48, 50, 56, 57, 58), (41, 42, 43, 49, 51, 57, 58, 59), (42, 43, 44, 50, 52, 58, 59, 60),
        (43, 44, 45, 51, 53, 59, 60, 61), (44, 45, 46, 52, 54, 60, 61, 62), (45, 46, 47, 53, 55, 61, 62, 63), (46, 47, 64, 54, 64, 62, 63, 64),
        (64, 48, 49, 64, 57, 64, 64, 64), (48, 49, 50, 56, 58, 64, 64, 64), (49, 50, 51, 57, 59, 64, 64, 64), (50, 51, 52, 58, 60, 64, 64, 64),
        (51, 52, 53, 59, 61, 64, 64, 64), (52, 53, 54, 60, 62, 64, 64, 64), (53, 54, 55, 61, 63, 64, 64, 64), (54, 55, 64, 62, 64, 64, 64, 64),
    ]

    zeros65 = []
    ones65 = []
    for _ in range(n_cells):
        zeros65.append(0)
        ones65.append(1)
    zeros65.append(0)
    ones65.append(0)
    mark = list(zeros65)
    tag = 0

    paths = [
        (), (East,), (East, East), (East, East, East),
        (East, East, East, East), (West, West, West), (West, West), (West,),
        (North,), (East, North), (East, East, North), (East, East, East, North),
        (East, East, East, East, North), (West, West, West, North), (West, West, North), (West, North),
        (North, North), (East, North, North), (East, East, North, North), (East, East, East, North, North),
        (East, East, East, East, North, North), (West, West, West, North, North), (West, West, North, North), (West, North, North),
        (North, North, North), (East, North, North, North), (East, East, North, North, North), (East, East, East, North, North, North),
        (East, East, East, East, North, North, North), (West, West, West, North, North, North), (West, West, North, North, North), (West, North, North, North),
        (North, North, North, North), (East, North, North, North, North), (East, East, North, North, North, North), (East, East, East, North, North, North, North),
        (East, East, East, East, North, North, North, North), (West, West, West, North, North, North, North), (West, West, North, North, North, North), (West, North, North, North, North),
        (South, South, South), (East, South, South, South), (East, East, South, South, South), (East, East, East, South, South, South),
        (East, East, East, East, South, South, South), (West, West, West, South, South, South), (West, West, South, South, South), (West, South, South, South),
        (South, South), (East, South, South), (East, East, South, South), (East, East, East, South, South),
        (East, East, East, East, South, South), (West, West, West, South, South), (West, West, South, South), (West, South, South),
        (South,), (East, South), (East, East, South), (East, East, East, South),
        (East, East, East, East, South), (West, West, West, South), (West, West, South), (West, South),
    ]

    step_order = [
        (1, East, 8, North, 64, South, 64, West),
        (9, North, 0, West, 2, East, 64, South),
        (10, North, 1, West, 3, East, 64, South),
        (11, North, 2, West, 4, East, 64, South),
        (12, North, 3, West, 5, East, 64, South),
        (13, North, 4, West, 6, East, 64, South),
        (14, North, 5, West, 7, East, 64, South),
        (6, West, 15, North, 64, South, 64, East),
        (9, East, 0, South, 16, North, 64, West),
        (10, East, 17, North, 1, South, 8, West),
        (18, North, 9, West, 11, East, 2, South),
        (19, North, 10, West, 12, East, 3, South),
        (20, North, 11, West, 13, East, 4, South),
        (21, North, 12, West, 14, East, 5, South),
        (13, West, 22, North, 6, South, 15, East),
        (14, West, 7, South, 23, North, 64, East),
        (17, East, 8, South, 24, North, 64, West),
        (18, East, 9, South, 25, North, 16, West),
        (19, East, 26, North, 10, South, 17, West),
        (27, North, 18, West, 20, East, 11, South),
        (28, North, 19, West, 21, East, 12, South),
        (20, West, 29, North, 13, South, 22, East),
        (21, West, 14, South, 30, North, 23, East),
        (22, West, 15, South, 31, North, 64, East),
        (25, East, 16, South, 32, North, 64, West),
        (26, East, 17, South, 33, North, 24, West),
        (27, East, 18, South, 34, North, 25, West),
        (28, East, 35, North, 19, South, 26, West),
        (27, West, 36, North, 20, South, 29, East),
        (28, West, 21, South, 37, North, 30, East),
        (29, West, 22, South, 38, North, 31, East),
        (30, West, 23, South, 39, North, 64, East),
        (33, East, 24, South, 40, North, 64, West),
        (34, East, 25, South, 41, North, 32, West),
        (35, East, 26, South, 42, North, 33, West),
        (27, South, 36, East, 34, West, 43, North),
        (28, South, 35, West, 37, East, 44, North),
        (36, West, 29, South, 45, North, 38, East),
        (37, West, 30, South, 46, North, 39, East),
        (38, West, 31, South, 47, North, 64, East),
        (41, East, 32, South, 48, North, 64, West),
        (42, East, 33, South, 49, North, 40, West),
        (34, South, 43, East, 41, West, 50, North),
        (35, South, 42, West, 44, East, 51, North),
        (36, South, 43, West, 45, East, 52, North),
        (37, South, 44, West, 46, East, 53, North),
        (45, West, 38, South, 54, North, 47, East),
        (46, West, 39, South, 55, North, 64, East),
        (49, East, 40, South, 56, North, 64, West),
        (41, South, 50, East, 48, West, 57, North),
        (42, South, 49, West, 51, East, 58, North),
        (43, South, 50, West, 52, East, 59, North),
        (44, South, 51, West, 53, East, 60, North),
        (45, South, 52, West, 54, East, 61, North),
        (46, South, 53, West, 55, East, 62, North),
        (54, West, 47, South, 63, North, 64, East),
        (48, South, 57, East, 64, West, 64, North),
        (49, South, 56, West, 58, East, 64, North),
        (50, South, 57, West, 59, East, 64, North),
        (51, South, 58, West, 60, East, 64, North),
        (52, South, 59, West, 61, East, 64, North),
        (53, South, 60, West, 62, East, 64, North),
        (54, South, 61, West, 63, East, 64, North),
        (55, South, 62, West, 64, East, 64, North),
    ]

    short_landings = [
        (7, 56, 9, 2, 6, 15, 16, 48, 57, 63),
        (57, 10, 17, 49, 3, 7, 8, 56, 58),
        (58, 18, 9, 11, 50, 0, 4, 57, 59),
        (59, 19, 10, 12, 51, 1, 5, 58, 60),
        (60, 20, 11, 13, 52, 2, 6, 59, 61),
        (61, 21, 12, 14, 53, 3, 7, 60, 62),
        (62, 13, 22, 54, 0, 4, 15, 61, 63),
        (0, 63, 14, 1, 5, 8, 23, 55, 56, 62),
        (15, 10, 14, 17, 1, 7, 23, 24, 56),
        (18, 11, 25, 0, 2, 15, 16, 57),
        (19, 26, 12, 17, 1, 3, 8, 58),
        (27, 18, 20, 9, 13, 2, 4, 59),
        (28, 19, 21, 10, 14, 3, 5, 60),
        (20, 29, 11, 22, 4, 6, 15, 61),
        (21, 12, 30, 5, 7, 8, 23, 62),
        (8, 9, 13, 22, 0, 6, 16, 31, 63),
        (23, 18, 9, 22, 25, 0, 15, 31, 32),
        (19, 26, 10, 33, 1, 8, 23, 24),
        (27, 20, 34, 9, 11, 25, 2, 16),
        (28, 35, 21, 26, 10, 12, 17, 3),
        (27, 36, 18, 29, 11, 13, 22, 4),
        (28, 19, 37, 12, 14, 30, 5, 23),
        (20, 29, 13, 38, 6, 15, 16, 31),
        (16, 21, 14, 17, 30, 7, 8, 24, 39),
        (31, 26, 17, 30, 33, 8, 23, 39, 40),
        (27, 18, 34, 9, 41, 16, 31, 32),
        (28, 35, 19, 42, 10, 17, 33, 24),
        (36, 18, 20, 29, 34, 43, 11, 25),
        (35, 19, 21, 26, 37, 44, 12, 30),
        (27, 36, 20, 45, 13, 22, 38, 31),
        (28, 21, 37, 14, 46, 23, 24, 39),
        (24, 29, 22, 25, 38, 15, 16, 32, 47),
        (39, 34, 25, 38, 41, 16, 31, 47, 48),
        (35, 26, 42, 17, 49, 24, 39, 40),
        (27, 36, 18, 43, 25, 41, 50, 32),
        (28, 19, 26, 37, 42, 44, 33, 51),
        (27, 20, 29, 34, 43, 45, 38, 52),
        (28, 35, 21, 44, 30, 46, 53, 39),
        (36, 29, 45, 22, 54, 31, 32, 47),
        (32, 37, 30, 33, 46, 23, 24, 40, 55),
        (47, 42, 33, 46, 49, 24, 39, 55, 56),
        (34, 43, 25, 50, 32, 47, 48, 57),
        (35, 26, 44, 33, 49, 51, 40, 58),
        (27, 36, 34, 45, 41, 50, 52, 59),
        (28, 35, 37, 42, 46, 51, 53, 60),
        (36, 29, 43, 38, 52, 54, 47, 61),
        (37, 44, 30, 53, 39, 40, 55, 62),
        (40, 45, 38, 41, 54, 31, 32, 48, 63),
        (55, 41, 50, 54, 0, 32, 47, 57, 63),
        (42, 33, 51, 1, 40, 55, 56, 58),
        (34, 43, 41, 52, 2, 48, 57, 59),
        (35, 42, 44, 49, 53, 3, 58, 60),
        (36, 43, 45, 50, 54, 4, 59, 61),
        (37, 44, 46, 51, 5, 55, 60, 62),
        (45, 38, 52, 6, 47, 48, 61, 63),
        (48, 46, 49, 53, 7, 39, 40, 56, 62),
        (0, 63, 49, 1, 7, 8, 40, 55, 58, 62),
        (1, 9, 41, 50, 0, 2, 48, 59, 63),
        (2, 42, 10, 49, 51, 1, 3, 56, 60),
        (3, 43, 11, 50, 52, 2, 4, 57, 61),
        (4, 44, 12, 51, 53, 3, 5, 58, 62),
        (5, 45, 13, 52, 54, 4, 6, 59, 63),
        (6, 14, 46, 53, 5, 7, 55, 56, 60),
        (7, 56, 54, 0, 6, 15, 47, 48, 57, 61),
    ]

    prev_z = 0
    has_board = False
    cur_x = 0
    cur_y = 0

    for cycle in range(512):
        dyn = num_items(Items.Dynamite)
        if dyn >= 100000:
            quick_print("dynamite_done", True, get_time(), dyn)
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
            fast_move(cur_x, cur_y, 3, 3, paths)
            cur_x = 3
            cur_y = 3
            for _ in range(36):
                if get_ground_type() == Grounds.Dynamite:
                    found = True
                    break
                dz = prev_z - get_pos_z()
                if dz <= 5 or (dz >= 12 and dz <= 20):
                    use_item(Items.Dynamite)
                else:
                    if not dig():
                        break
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
            quick_print("dynamite_failed", "find", cycle)
            return
        start_cell = cur_x + cur_y * size
        depth = get_pos_z()
        prev_z = depth
        has_board = True
        dig()
        number = measure()
        if number == None:
            continue

        # state: 1=UNKNOWN, 0=SAFE/OPENED, -16=MINE (sentinel 64 = 0)
        # safe:  1=SAFE(unopened), 0=otherwise (sentinel 64 = 0)
        state = list(ones65)
        safe = list(zeros65)
        rem = list(zeros65)
        slack = list(zeros65)
        exposed = list(zeros65)
        watch = {}

        state[start_cell] = 0
        exposed[start_cell] = 1
        unk_total = n_cells - 1
        rem_m = total_mines
        all_safe = False
        pending = []
        active = []
        safe_q = []

        if not number:
            for nb in near[start_cell]:
                state[nb] = 0
                safe[nb] = 1
                exposed[nb] = 1
                unk_total -= 1
                safe_q.append(nb)
        else:
            for nb in ortho[start_cell]:
                exposed[nb] = 1
            u = len(near[start_cell])
            rem[start_cell] = number
            slack[start_cell] = u - number
            if number == u:
                pending.append(start_cell)
            else:
                active.append(start_cell)
                for nb in near[start_cell]:
                    if nb in watch:
                        watch[nb].append(start_cell)
                    else:
                        watch[nb] = [start_cell]

        cursor = start_cell

        for _ in range(256):
            while pending:
                clue = pending.pop()
                r = rem[clue]
                sl = slack[clue]
                if not r and not sl:
                    continue
                if not r:
                    slack[clue] = 0
                    for nb in near[clue]:
                        if state[nb] > 0:
                            state[nb] = 0
                            safe[nb] = 1
                            unk_total -= 1
                            safe_q.append(nb)
                            if nb in watch:
                                for cl in watch[nb]:
                                    s2 = slack[cl]
                                    if s2:
                                        s2 -= 1
                                        slack[cl] = s2
                                        if not s2:
                                            pending.append(cl)
                elif not sl:
                    rem[clue] = 0
                    for nb in near[clue]:
                        if state[nb] > 0:
                            state[nb] = -16
                            unk_total -= 1
                            rem_m -= 1
                            if nb in watch:
                                for cl in watch[nb]:
                                    r2 = rem[cl]
                                    if r2:
                                        r2 -= 1
                                        rem[cl] = r2
                                        if not r2:
                                            pending.append(cl)

            if not rem_m:
                all_safe = True
                rem_m = -1
                pending = []
                if unk_total:
                    for c in range(n_cells):
                        if state[c] > 0:
                            state[c] = 0
                            safe[c] = 1
                            safe_q.append(c)
                    unk_total = 0

            s, ds, w, dw, e, de, n, dn = step_order[cursor]
            if safe[s]:
                move(ds)
                cursor = s
            else:
                if safe[w]:
                    move(dw)
                    cursor = w
                else:
                    if safe[e]:
                        move(de)
                        cursor = e
                    else:
                        if safe[n]:
                            move(dn)
                            cursor = n
                        else:
                            short = -1
                            for nxt in short_landings[cursor]:
                                if safe[nxt] and exposed[nxt]:
                                    short = nxt
                                    break
                            if short >= 0:
                                fast_move(cx_tab[cursor], cy_tab[cursor], cx_tab[short], cy_tab[short], paths)
                                cursor = short
                            else:
                                cell = -1
                                if safe_q:
                                    cx = cx_tab[cursor]
                                    cy = cy_tab[cursor]
                                    dxrow = d8[cx]
                                    dyrow = d8[cy]
                                    best_i = -1
                                    best_sc = 999
                                    i = 0
                                    nq = len(safe_q)
                                    while i < nq:
                                        c = safe_q[i]
                                        if not safe[c]:
                                            nq -= 1
                                            safe_q[i] = safe_q[nq]
                                            safe_q.pop()
                                            continue
                                        sc = dxrow[cx_tab[c]] + dyrow[cy_tab[c]]
                                        if not exposed[c]:
                                            sc += 5
                                        if sc < best_sc:
                                            best_sc = sc
                                            best_i = i
                                            if sc == 1:
                                                break
                                        i += 1
                                    if best_i >= 0:
                                        cell = safe_q[best_i]
                                        safe_q[best_i] = safe_q[nq - 1]
                                        safe_q.pop()
                                        fast_move(cx, cy, cx_tab[cell], cy_tab[cell], paths)
                                        cursor = cell
                                        if not exposed[cell]:
                                            while get_pos_z() > depth:
                                                dig()
                                            exposed[cell] = 1
                                if cell < 0:
                                    if not unk_total:
                                        break
                                    rem_mines = rem_m
                                    progressed = False
                                    if not rem_mines or rem_mines == unk_total:
                                        if not rem_mines:
                                            for c in range(n_cells):
                                                if state[c] > 0:
                                                    state[c] = 0
                                                    safe[c] = 1
                                                    unk_total -= 1
                                                    safe_q.append(c)
                                                    if active:
                                                        for cl in near[c]:
                                                            s2 = slack[cl]
                                                            if s2:
                                                                s2 -= 1
                                                                slack[cl] = s2
                                                                if not s2:
                                                                    pending.append(cl)
                                        else:
                                            for c in range(n_cells):
                                                if state[c] > 0:
                                                    state[c] = -16
                                                    unk_total -= 1
                                                    rem_m -= 1
                                                    if active:
                                                        for cl in near[c]:
                                                            r2 = rem[cl]
                                                            if r2:
                                                                r2 -= 1
                                                                rem[cl] = r2
                                                                if not r2:
                                                                    pending.append(cl)
                                        progressed = True

                                    if not progressed:
                                        new_act = []
                                        u_lists = []
                                        for cl in active:
                                            if rem[cl] and slack[cl]:
                                                ua = []
                                                for nb in near[cl]:
                                                    if state[nb] > 0:
                                                        ua.append(nb)
                                                if ua:
                                                    new_act.append(cl)
                                                    u_lists.append(ua)
                                        active = new_act
                                        na = len(active)

                                        for ia in range(na):
                                            ca = active[ia]
                                            if not rem[ca] or not slack[ca]:
                                                continue
                                            xa = cx_tab[ca]
                                            ya = cy_tab[ca]
                                            ra = rem[ca]
                                            ua = u_lists[ia]
                                            n_ua = len(ua)
                                            ta = 0
                                            for ib in range(ia + 1, na):
                                                cb = active[ib]
                                                dc = cb - ca
                                                if dc < -18 or dc > 18:
                                                    continue
                                                dx = cx_tab[cb] - xa
                                                if dx < -2 or dx > 2:
                                                    continue
                                                dy = cy_tab[cb] - ya
                                                if dy < -2 or dy > 2:
                                                    continue
                                                if not rem[cb] or not slack[cb]:
                                                    continue
                                                if not ta:
                                                    tag += 1
                                                    ta = tag
                                                    for nb in ua:
                                                        mark[nb] = ta
                                                rb = rem[cb]
                                                ub = u_lists[ib]
                                                shared = 0
                                                for nb2 in ub:
                                                    if mark[nb2] == ta:
                                                        shared += 1
                                                if not shared:
                                                    continue
                                                n_only_a = n_ua - shared
                                                n_only_b = len(ub) - shared
                                                if not n_only_a and not n_only_b:
                                                    continue
                                                diff = ra - rb
                                                if diff == n_only_a or -diff == n_only_b:
                                                    only_b = []
                                                    for nb2 in ub:
                                                        if mark[nb2] != ta:
                                                            only_b.append(nb2)
                                                    tag += 1
                                                    tb = tag
                                                    for nb2 in ub:
                                                        mark[nb2] = tb
                                                    only_a = []
                                                    for nb in ua:
                                                        if mark[nb] != tb:
                                                            only_a.append(nb)
                                                    if diff == n_only_a:
                                                        mines_to_set = only_a
                                                        safes_to_set = only_b
                                                    else:
                                                        mines_to_set = only_b
                                                        safes_to_set = only_a
                                                    for c in mines_to_set:
                                                        if state[c] > 0:
                                                            state[c] = -16
                                                            unk_total -= 1
                                                            rem_m -= 1
                                                            for cl in near[c]:
                                                                r2 = rem[cl]
                                                                if r2:
                                                                    r2 -= 1
                                                                    rem[cl] = r2
                                                                    if not r2:
                                                                        pending.append(cl)
                                                    for c in safes_to_set:
                                                        if state[c] > 0:
                                                            state[c] = 0
                                                            safe[c] = 1
                                                            unk_total -= 1
                                                            safe_q.append(c)
                                                            for cl in near[c]:
                                                                s2 = slack[cl]
                                                                if s2:
                                                                    s2 -= 1
                                                                    slack[cl] = s2
                                                                    if not s2:
                                                                        pending.append(cl)
                                                    progressed = True
                                                    break
                                            if progressed and (safe_q or pending):
                                                break

                                    if progressed:
                                        continue

                                    small_mines = rem_mines <= 2 and len(active) <= 24
                                    if active and (small_mines or unk_total <= 9):
                                        if small_mines:
                                            csp_cell, csp_facts = solve_few_mines(active, u_lists, rem, state, rem_mines,
                                                                                cursor, cx_tab, cy_tab, d8, exposed)
                                        else:
                                            csp_cell, csp_facts = endgame_csp(active, u_lists, rem, state, n_cells, rem_mines, unk_total,
                                                                              exposed, cx_tab[cursor], cy_tab[cursor], cx_tab, cy_tab, d8)
                                        if csp_facts:
                                            for c, cv in csp_facts:
                                                if state[c] > 0:
                                                    unk_total -= 1
                                                    if cv == 1:
                                                        state[c] = 0
                                                        safe[c] = 1
                                                        safe_q.append(c)
                                                        for cl in near[c]:
                                                            s2 = slack[cl]
                                                            if s2:
                                                                s2 -= 1
                                                                slack[cl] = s2
                                                                if not s2:
                                                                    pending.append(cl)
                                                    else:
                                                        state[c] = -16
                                                        rem_m -= 1
                                                        for cl in near[c]:
                                                            r2 = rem[cl]
                                                            if r2:
                                                                r2 -= 1
                                                                rem[cl] = r2
                                                                if not r2:
                                                                    pending.append(cl)
                                            continue
                                        best_cell = csp_cell
                                    else:
                                        cx = cx_tab[cursor]
                                        cy = cy_tab[cursor]
                                        dxrow = d8[cx]
                                        dyrow = d8[cy]
                                        best_cell = -1
                                        best_p = 2.0
                                        best_d = 999
                                        tag += 1
                                        tf = tag
                                        f_cnt = 0
                                        max_r = 0
                                        for ia in range(na):
                                            r_a = rem[active[ia]]
                                            if r_a > max_r:
                                                max_r = r_a
                                            for nb in u_lists[ia]:
                                                if mark[nb] != tf:
                                                    mark[nb] = tf
                                                    f_cnt += 1
                                        outside = unk_total - f_cnt
                                        if outside > 0:
                                            est_out_m = rem_mines - max_r
                                            if est_out_m < 0:
                                                est_out_m = 0
                                            g_p = est_out_m / outside
                                        else:
                                            g_p = 2.0
                                        for c in range(n_cells):
                                            if state[c] <= 0:
                                                continue
                                            if mark[c] == tf:
                                                p = 0.0
                                                for cl in near[c]:
                                                    r2 = rem[cl]
                                                    s2 = slack[cl]
                                                    if r2 and s2:
                                                        ratio = r2 / (r2 + s2)
                                                        if ratio > p:
                                                            p = ratio
                                            else:
                                                p = g_p
                                            d = dxrow[cx_tab[c]] + dyrow[cy_tab[c]]
                                            if not exposed[c]:
                                                d += 4
                                            if p < best_p - 0.001 or (p <= best_p + 0.001 and d < best_d):
                                                best_p = p
                                                best_d = d
                                                best_cell = c

                                    if best_cell < 0:
                                        dig()
                                        break
                                    fast_move(cx_tab[cursor], cy_tab[cursor], cx_tab[best_cell], cy_tab[best_cell], paths)
                                    cursor = best_cell
                                    if not exposed[best_cell]:
                                        while get_pos_z() > depth:
                                            dig()
                                        exposed[best_cell] = 1
                                    dig()
                                    number = measure()
                                    if number == None:
                                        if get_entity_type() == Entities.Dynamite:
                                            for _ in range(200):
                                                if get_entity_type() != Entities.Dynamite:
                                                    break
                                        break
                                    state[best_cell] = 0
                                    unk_total -= 1
                                    if active:
                                        for cl in near[best_cell]:
                                            s2 = slack[cl]
                                            if s2:
                                                s2 -= 1
                                                slack[cl] = s2
                                                if not s2:
                                                    pending.append(cl)
                                    if not number:
                                        for nb in near[best_cell]:
                                            exposed[nb] = 1
                                            if state[nb]:
                                                state[nb] = 0
                                                safe[nb] = 1
                                                unk_total -= 1
                                                safe_q.append(nb)
                                                if active:
                                                    for cl in near[nb]:
                                                        s2 = slack[cl]
                                                        if s2:
                                                            s2 -= 1
                                                            slack[cl] = s2
                                                            if not s2:
                                                                pending.append(cl)
                                    else:
                                        exposed[o0[best_cell]] = 1
                                        exposed[o1[best_cell]] = 1
                                        exposed[o2[best_cell]] = 1
                                        exposed[o3[best_cell]] = 1
                                        a, b, c, d, e, f, g, h = clue_slots[best_cell]
                                        total = state[a] + state[b] + state[c] + state[d] + state[e] + state[f] + state[g] + state[h]
                                        u = total % 16
                                        r = number + total // 16
                                        if u:
                                            if not r:
                                                for nb in near[best_cell]:
                                                    if state[nb] > 0:
                                                        state[nb] = 0
                                                        safe[nb] = 1
                                                        unk_total -= 1
                                                        safe_q.append(nb)
                                                        if active:
                                                            for cl in near[nb]:
                                                                s2 = slack[cl]
                                                                if s2:
                                                                    s2 -= 1
                                                                    slack[cl] = s2
                                                                    if not s2:
                                                                        pending.append(cl)
                                            elif r == u:
                                                for nb in near[best_cell]:
                                                    if state[nb] > 0:
                                                        state[nb] = -16
                                                        unk_total -= 1
                                                        rem_m -= 1
                                                        if active:
                                                            for cl in near[nb]:
                                                                r2 = rem[cl]
                                                                if r2:
                                                                    r2 -= 1
                                                                    rem[cl] = r2
                                                                    if not r2:
                                                                        pending.append(cl)
                                            else:
                                                rem[best_cell] = r
                                                slack[best_cell] = u - r
                                                active.append(best_cell)
                                                for nb in near[best_cell]:
                                                    if state[nb] > 0:
                                                        if nb in watch:
                                                            watch[nb].append(best_cell)
                                                        else:
                                                            watch[nb] = [best_cell]
                                    continue

            dig()
            safe[cursor] = 0
            if all_safe:
                continue
            number = measure()
            if number == None:
                break
            if not number:
                for nb in near[cursor]:
                    exposed[nb] = 1
                    if state[nb]:
                        state[nb] = 0
                        safe[nb] = 1
                        unk_total -= 1
                        safe_q.append(nb)
                        if nb in watch:
                            for cl in watch[nb]:
                                s2 = slack[cl]
                                if s2:
                                    s2 -= 1
                                    slack[cl] = s2
                                    if not s2:
                                        pending.append(cl)
            else:
                exposed[o0[cursor]] = 1
                exposed[o1[cursor]] = 1
                exposed[o2[cursor]] = 1
                exposed[o3[cursor]] = 1
                a, b, c, d, e, f, g, h = clue_slots[cursor]
                total = state[a] + state[b] + state[c] + state[d] + state[e] + state[f] + state[g] + state[h]
                u = total % 16
                r = number + total // 16
                if u:
                    if u == 1:
                        for nb in near[cursor]:
                            if state[nb] > 0:
                                last_u = nb
                                break
                        if not r:
                            state[last_u] = 0
                            safe[last_u] = 1
                            unk_total -= 1
                            safe_q.append(last_u)
                            if last_u in watch:
                                for cl in watch[last_u]:
                                    s2 = slack[cl]
                                    if s2:
                                        s2 -= 1
                                        slack[cl] = s2
                                        if not s2:
                                            pending.append(cl)
                        else:
                            state[last_u] = -16
                            unk_total -= 1
                            rem_m -= 1
                            if last_u in watch:
                                for cl in watch[last_u]:
                                    r2 = rem[cl]
                                    if r2:
                                        r2 -= 1
                                        rem[cl] = r2
                                        if not r2:
                                            pending.append(cl)
                    elif not r:
                        for nb in near[cursor]:
                            if state[nb] > 0:
                                state[nb] = 0
                                safe[nb] = 1
                                unk_total -= 1
                                safe_q.append(nb)
                                if nb in watch:
                                    for cl in watch[nb]:
                                        s2 = slack[cl]
                                        if s2:
                                            s2 -= 1
                                            slack[cl] = s2
                                            if not s2:
                                                pending.append(cl)
                    elif r == u:
                        for nb in near[cursor]:
                            if state[nb] > 0:
                                state[nb] = -16
                                unk_total -= 1
                                rem_m -= 1
                                if nb in watch:
                                    for cl in watch[nb]:
                                        r2 = rem[cl]
                                        if r2:
                                            r2 -= 1
                                            rem[cl] = r2
                                            if not r2:
                                                pending.append(cl)
                    else:
                        rem[cursor] = r
                        slack[cursor] = u - r
                        active.append(cursor)
                        for nb in near[cursor]:
                            if state[nb] > 0:
                                if nb in watch:
                                    watch[nb].append(cursor)
                                else:
                                    watch[nb] = [cursor]
        cur_x = cx_tab[cursor]
        cur_y = cy_tab[cursor]

    quick_print("dynamite_failed", "cycle_limit")


def fast_move(cx, cy, tx, ty, paths):
    for direction in paths[(tx - cx) % 8 + 8 * ((ty - cy) % 8)]:
        move(direction)


def solve_few_mines(active, u_lists, rem, state, mines, cursor, cx_tab, cy_tab, d8, exposed):
    # 每条线索占一个三进制位。最多两颗雷的编码相加，各位均不会进位。
    signatures = {}
    candidates = []
    for c in range(64):
        if state[c] > 0:
            candidates.append(c)
            signatures[c] = 0
    target = 0
    weight = 1
    for i in range(len(active)):
        target += weight * rem[active[i]]
        for c in u_lists[i]:
            signatures[c] += weight
        weight *= 3

    hits = {}
    total = 0
    if mines == 1:
        for c in candidates:
            hit = signatures[c] == target
            hits[c] = hit
            if hit:
                total += 1
    else:
        sizes = {}
        for c in candidates:
            code = signatures[c]
            if code in sizes:
                sizes[code] += 1
            else:
                sizes[code] = 1
        for c in candidates:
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
        return candidates[0], facts
    dx = d8[cx_tab[cursor]]
    dy = d8[cy_tab[cursor]]
    best = -1
    best_hits = total + 1
    nearest = 20
    for c in candidates:
        hit = hits[c]
        if not hit:
            facts.append((c, 1))
        elif hit == total:
            facts.append((c, -1))
        else:
            distance = dx[cx_tab[c]] + dy[cy_tab[c]]
            if not exposed[c]:
                distance += 4
            if hit < best_hits or (hit == best_hits and distance < nearest):
                best_hits = hit
                nearest = distance
                best = c
    return best, facts


def endgame_csp(active, u_lists, rem, state, n_cells, rem_mines, unk_total,
                exposed, cx, cy, cx_tab, cy_tab, d8):
    vars_list = []
    var_idx = {}
    for c in range(n_cells):
        if state[c] > 0:
            var_idx[c] = len(vars_list)
            vars_list.append(c)
    n_vars = len(vars_list)
    v_cons = []
    for _ in range(n_vars):
        v_cons.append([])
    c_rem = []
    c_unk = []
    for ci in range(len(active)):
        c_rem.append(rem[active[ci]])
        ua = u_lists[ci]
        c_unk.append(len(ua))
        for v in ua:
            v_cons[var_idx[v]].append(ci)
    assign = []
    hits = []
    for _ in range(n_vars):
        assign.append(0)
        hits.append(0)
    sol_count = [0]
    budget = [120]
    def dfs(i, m_used):
        if budget[0] <= 0:
            return
        budget[0] -= 1
        if m_used > rem_mines or m_used + (n_vars - i) < rem_mines:
            return
        if i == n_vars:
            sol_count[0] += 1
            for j in range(n_vars):
                if assign[j]:
                    hits[j] += 1
            return
        for val_b in (0, 1):
            ok = True
            for ci in v_cons[i]:
                c_unk[ci] -= 1
                c_rem[ci] -= val_b
                if c_rem[ci] < 0 or c_rem[ci] > c_unk[ci]:
                    ok = False
            if ok:
                assign[i] = val_b
                dfs(i + 1, m_used + val_b)
            for ci in v_cons[i]:
                c_unk[ci] += 1
                c_rem[ci] += val_b
    dfs(0, 0)
    sc = sol_count[0]
    facts = []
    if sc > 0 and budget[0] > 0:
        for j in range(n_vars):
            if not hits[j]:
                facts.append((vars_list[j], 1))
            elif hits[j] == sc:
                facts.append((vars_list[j], -1))
        if facts:
            return -1, facts
        dxrow = d8[cx]
        dyrow = d8[cy]
        best_cell = -1
        best_h = sc + 1
        best_d = 999
        for j in range(n_vars):
            h = hits[j]
            c = vars_list[j]
            d = dxrow[cx_tab[c]] + dyrow[cy_tab[c]]
            if not exposed[c]:
                d += 4
            if h < best_h or (h == best_h and d < best_d):
                best_h = h
                best_d = d
                best_cell = c
        return best_cell, facts
    return vars_list[0], facts


if __name__ == "__main__":
    lb_dynamite_single()
