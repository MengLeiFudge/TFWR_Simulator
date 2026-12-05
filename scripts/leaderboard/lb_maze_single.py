from __builtins__ import *
# 完整轮时间：原版游戏随机模拟 1:57.044（62 轮，累计 7256.744 游戏秒）。
# 8×8 单机迷宫，在线探图后沿已知最短路收宝。

TARGET_GOLD = 616448
REUSE_LIMIT = 300
DIRS = [North, East, South, West]
BACK = [2, 3, 0, 1]
weights = [1, 2, 4, 8]
MULT = 2 ** (num_unlocked(Unlocks.Mazes) - 1)


def lb_maze_single():
    n = 8
    cost = 8 * MULT
    plant(Entities.Bush)
    use_item(Items.Weird_Substance, cost)
    solve_fast(n, cost)


def add_edge_dist(D, in_d_list, a, b):
    da = D[a]
    db = D[b]
    if da[b] <= 1:
        return
    left = []
    right = []
    for u, du in in_d_list:
        x = da[u]
        y = db[u]
        delta = x - y
        if delta < -1:
            left.append((u, x + 1, du))
        elif delta > 1:
            right.append((u, y, du))
    if len(left) > len(right):
        left, right = right, left
    for u, x, du in left:
        for v, y, dv in right:
            c = x + y
            if c < du[v]:
                du[v] = c
                dv[u] = c


def add_node_to_D(D, in_d, in_d_list, node, parent):
    in_d[node] = True
    dnode = D[node]
    dnode[node] = 0
    if parent != -1:
        dpar = D[parent]
        for u, du in in_d_list:
            d = dpar[u] + 1
            du[node] = d
            dnode[u] = d
    in_d_list.append((node, dnode))


def remove_wall_pair(walls, p, q):
    rem_p = []
    for item in walls[p]:
        if item[0] != q:
            rem_p.append(item)
    walls[p] = rem_p
    rem_q = []
    for item in walls[q]:
        if item[0] != p:
            rem_q.append(item)
    walls[q] = rem_q


def scan_cell_walls(p, reloc, walls, linked, masks, paths, dispatch, in_d, in_d_list, sensed, frontier, in_frontier, D, next_scan, scan_gap, prof_thresh):
    wp = walls[p]
    next_scan[p] = reloc + scan_gap
    opened = []
    for item in wp:
        if can_move(item[2]):
            opened.append(item)
    if not opened:
        return False
    lnkp = linked[p]
    updated = False
    rem_boxes = REUSE_LIMIT - reloc
    for q, d, dr, bdr in opened:
        b = BACK[d]
        lnkp[d] = True
        linked[q][b] = True
        remove_wall_pair(walls, p, q)
        if not walls[q]:
            next_scan[q] = 999
        admitted = True
        if not in_d[q]:
            add_node_to_D(D, in_d, in_d_list, q, p)
            updated = True
        else:
            admitted = rem_boxes * (D[p][q] - 1) >= prof_thresh
            if admitted:
                add_edge_dist(D, in_d_list, p, q)
                updated = True
        if admitted:
            masks[p] += weights[d]
            paths[p] = dispatch[p][masks[p]]
            masks[q] += weights[b]
            paths[q] = dispatch[q][masks[q]]
        if not sensed[q] and not in_frontier[q]:
            frontier.append(q)
            in_frontier[q] = True
    if not walls[p]:
        next_scan[p] = 999
    return updated


def solve_fast(n, cost):
    count = 64
    grid = [(8, 1, -1, -1), (9, 2, -1, 0), (10, 3, -1, 1), (11, 4, -1, 2), (12, 5, -1, 3), (13, 6, -1, 4), (14, 7, -1, 5), (15, -1, -1, 6), (16, 9, 0, -1), (17, 10, 1, 8), (18, 11, 2, 9), (19, 12, 3, 10), (20, 13, 4, 11), (21, 14, 5, 12), (22, 15, 6, 13), (23, -1, 7, 14), (24, 17, 8, -1), (25, 18, 9, 16), (26, 19, 10, 17), (27, 20, 11, 18), (28, 21, 12, 19), (29, 22, 13, 20), (30, 23, 14, 21), (31, -1, 15, 22), (32, 25, 16, -1), (33, 26, 17, 24), (34, 27, 18, 25), (35, 28, 19, 26), (36, 29, 20, 27), (37, 30, 21, 28), (38, 31, 22, 29), (39, -1, 23, 30), (40, 33, 24, -1), (41, 34, 25, 32), (42, 35, 26, 33), (43, 36, 27, 34), (44, 37, 28, 35), (45, 38, 29, 36), (46, 39, 30, 37), (47, -1, 31, 38), (48, 41, 32, -1), (49, 42, 33, 40), (50, 43, 34, 41), (51, 44, 35, 42), (52, 45, 36, 43), (53, 46, 37, 44), (54, 47, 38, 45), (55, -1, 39, 46), (56, 49, 40, -1), (57, 50, 41, 48), (58, 51, 42, 49), (59, 52, 43, 50), (60, 53, 44, 51), (61, 54, 45, 52), (62, 55, 46, 53), (63, -1, 47, 54), (-1, 57, 48, -1), (-1, 58, 49, 56), (-1, 59, 50, 57), (-1, 60, 51, 58), (-1, 61, 52, 59), (-1, 62, 53, 60), (-1, 63, 54, 61), (-1, -1, 55, 62)]
    cx = [0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7]
    cy = [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 7, 7]
    masks = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    paths = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
    def step_0_1(depth):
        move(North)
        return 8

    def step_0_2(depth):
        move(East)
        return 1

    def step_0_3(depth):
        if d8 < depth:
            move(North)
            return 8
        move(East)
        return 1

    def step_1_1(depth):
        move(North)
        return 9

    def step_1_2(depth):
        move(East)
        return 2

    def step_1_3(depth):
        if d9 < depth:
            move(North)
            return 9
        move(East)
        return 2

    def step_1_8(depth):
        move(West)
        return 0

    def step_1_9(depth):
        if d9 < depth:
            move(North)
            return 9
        move(West)
        return 0

    def step_1_10(depth):
        if d2 < depth:
            move(East)
            return 2
        move(West)
        return 0

    def step_1_11(depth):
        if d9 < depth:
            move(North)
            return 9
        if d2 < depth:
            move(East)
            return 2
        move(West)
        return 0

    def step_2_1(depth):
        move(North)
        return 10

    def step_2_2(depth):
        move(East)
        return 3

    def step_2_3(depth):
        if d10 < depth:
            move(North)
            return 10
        move(East)
        return 3

    def step_2_8(depth):
        move(West)
        return 1

    def step_2_9(depth):
        if d10 < depth:
            move(North)
            return 10
        move(West)
        return 1

    def step_2_10(depth):
        if d3 < depth:
            move(East)
            return 3
        move(West)
        return 1

    def step_2_11(depth):
        if d10 < depth:
            move(North)
            return 10
        if d3 < depth:
            move(East)
            return 3
        move(West)
        return 1

    def step_3_1(depth):
        move(North)
        return 11

    def step_3_2(depth):
        move(East)
        return 4

    def step_3_3(depth):
        if d11 < depth:
            move(North)
            return 11
        move(East)
        return 4

    def step_3_8(depth):
        move(West)
        return 2

    def step_3_9(depth):
        if d11 < depth:
            move(North)
            return 11
        move(West)
        return 2

    def step_3_10(depth):
        if d4 < depth:
            move(East)
            return 4
        move(West)
        return 2

    def step_3_11(depth):
        if d11 < depth:
            move(North)
            return 11
        if d4 < depth:
            move(East)
            return 4
        move(West)
        return 2

    def step_4_1(depth):
        move(North)
        return 12

    def step_4_2(depth):
        move(East)
        return 5

    def step_4_3(depth):
        if d12 < depth:
            move(North)
            return 12
        move(East)
        return 5

    def step_4_8(depth):
        move(West)
        return 3

    def step_4_9(depth):
        if d12 < depth:
            move(North)
            return 12
        move(West)
        return 3

    def step_4_10(depth):
        if d5 < depth:
            move(East)
            return 5
        move(West)
        return 3

    def step_4_11(depth):
        if d12 < depth:
            move(North)
            return 12
        if d5 < depth:
            move(East)
            return 5
        move(West)
        return 3

    def step_5_1(depth):
        move(North)
        return 13

    def step_5_2(depth):
        move(East)
        return 6

    def step_5_3(depth):
        if d13 < depth:
            move(North)
            return 13
        move(East)
        return 6

    def step_5_8(depth):
        move(West)
        return 4

    def step_5_9(depth):
        if d13 < depth:
            move(North)
            return 13
        move(West)
        return 4

    def step_5_10(depth):
        if d6 < depth:
            move(East)
            return 6
        move(West)
        return 4

    def step_5_11(depth):
        if d13 < depth:
            move(North)
            return 13
        if d6 < depth:
            move(East)
            return 6
        move(West)
        return 4

    def step_6_1(depth):
        move(North)
        return 14

    def step_6_2(depth):
        move(East)
        return 7

    def step_6_3(depth):
        if d14 < depth:
            move(North)
            return 14
        move(East)
        return 7

    def step_6_8(depth):
        move(West)
        return 5

    def step_6_9(depth):
        if d14 < depth:
            move(North)
            return 14
        move(West)
        return 5

    def step_6_10(depth):
        if d7 < depth:
            move(East)
            return 7
        move(West)
        return 5

    def step_6_11(depth):
        if d14 < depth:
            move(North)
            return 14
        if d7 < depth:
            move(East)
            return 7
        move(West)
        return 5

    def step_7_1(depth):
        move(North)
        return 15

    def step_7_8(depth):
        move(West)
        return 6

    def step_7_9(depth):
        if d15 < depth:
            move(North)
            return 15
        move(West)
        return 6

    def step_8_1(depth):
        move(North)
        return 16

    def step_8_2(depth):
        move(East)
        return 9

    def step_8_3(depth):
        if d16 < depth:
            move(North)
            return 16
        move(East)
        return 9

    def step_8_4(depth):
        move(South)
        return 0

    def step_8_5(depth):
        if d16 < depth:
            move(North)
            return 16
        move(South)
        return 0

    def step_8_6(depth):
        if d9 < depth:
            move(East)
            return 9
        move(South)
        return 0

    def step_8_7(depth):
        if d16 < depth:
            move(North)
            return 16
        if d9 < depth:
            move(East)
            return 9
        move(South)
        return 0

    def step_9_1(depth):
        move(North)
        return 17

    def step_9_2(depth):
        move(East)
        return 10

    def step_9_3(depth):
        if d17 < depth:
            move(North)
            return 17
        move(East)
        return 10

    def step_9_4(depth):
        move(South)
        return 1

    def step_9_5(depth):
        if d17 < depth:
            move(North)
            return 17
        move(South)
        return 1

    def step_9_6(depth):
        if d10 < depth:
            move(East)
            return 10
        move(South)
        return 1

    def step_9_7(depth):
        if d17 < depth:
            move(North)
            return 17
        if d10 < depth:
            move(East)
            return 10
        move(South)
        return 1

    def step_9_8(depth):
        move(West)
        return 8

    def step_9_9(depth):
        if d17 < depth:
            move(North)
            return 17
        move(West)
        return 8

    def step_9_10(depth):
        if d10 < depth:
            move(East)
            return 10
        move(West)
        return 8

    def step_9_11(depth):
        if d17 < depth:
            move(North)
            return 17
        if d10 < depth:
            move(East)
            return 10
        move(West)
        return 8

    def step_9_12(depth):
        if d1 < depth:
            move(South)
            return 1
        move(West)
        return 8

    def step_9_13(depth):
        if d17 < depth:
            move(North)
            return 17
        if d1 < depth:
            move(South)
            return 1
        move(West)
        return 8

    def step_9_14(depth):
        if d10 < depth:
            move(East)
            return 10
        if d1 < depth:
            move(South)
            return 1
        move(West)
        return 8

    def step_9_15(depth):
        if d17 < depth:
            move(North)
            return 17
        if d10 < depth:
            move(East)
            return 10
        if d1 < depth:
            move(South)
            return 1
        move(West)
        return 8

    def step_10_1(depth):
        move(North)
        return 18

    def step_10_2(depth):
        move(East)
        return 11

    def step_10_3(depth):
        if d18 < depth:
            move(North)
            return 18
        move(East)
        return 11

    def step_10_4(depth):
        move(South)
        return 2

    def step_10_5(depth):
        if d18 < depth:
            move(North)
            return 18
        move(South)
        return 2

    def step_10_6(depth):
        if d11 < depth:
            move(East)
            return 11
        move(South)
        return 2

    def step_10_7(depth):
        if d18 < depth:
            move(North)
            return 18
        if d11 < depth:
            move(East)
            return 11
        move(South)
        return 2

    def step_10_8(depth):
        move(West)
        return 9

    def step_10_9(depth):
        if d18 < depth:
            move(North)
            return 18
        move(West)
        return 9

    def step_10_10(depth):
        if d11 < depth:
            move(East)
            return 11
        move(West)
        return 9

    def step_10_11(depth):
        if d18 < depth:
            move(North)
            return 18
        if d11 < depth:
            move(East)
            return 11
        move(West)
        return 9

    def step_10_12(depth):
        if d2 < depth:
            move(South)
            return 2
        move(West)
        return 9

    def step_10_13(depth):
        if d18 < depth:
            move(North)
            return 18
        if d2 < depth:
            move(South)
            return 2
        move(West)
        return 9

    def step_10_14(depth):
        if d11 < depth:
            move(East)
            return 11
        if d2 < depth:
            move(South)
            return 2
        move(West)
        return 9

    def step_10_15(depth):
        if d18 < depth:
            move(North)
            return 18
        if d11 < depth:
            move(East)
            return 11
        if d2 < depth:
            move(South)
            return 2
        move(West)
        return 9

    def step_11_1(depth):
        move(North)
        return 19

    def step_11_2(depth):
        move(East)
        return 12

    def step_11_3(depth):
        if d19 < depth:
            move(North)
            return 19
        move(East)
        return 12

    def step_11_4(depth):
        move(South)
        return 3

    def step_11_5(depth):
        if d19 < depth:
            move(North)
            return 19
        move(South)
        return 3

    def step_11_6(depth):
        if d12 < depth:
            move(East)
            return 12
        move(South)
        return 3

    def step_11_7(depth):
        if d19 < depth:
            move(North)
            return 19
        if d12 < depth:
            move(East)
            return 12
        move(South)
        return 3

    def step_11_8(depth):
        move(West)
        return 10

    def step_11_9(depth):
        if d19 < depth:
            move(North)
            return 19
        move(West)
        return 10

    def step_11_10(depth):
        if d12 < depth:
            move(East)
            return 12
        move(West)
        return 10

    def step_11_11(depth):
        if d19 < depth:
            move(North)
            return 19
        if d12 < depth:
            move(East)
            return 12
        move(West)
        return 10

    def step_11_12(depth):
        if d3 < depth:
            move(South)
            return 3
        move(West)
        return 10

    def step_11_13(depth):
        if d19 < depth:
            move(North)
            return 19
        if d3 < depth:
            move(South)
            return 3
        move(West)
        return 10

    def step_11_14(depth):
        if d12 < depth:
            move(East)
            return 12
        if d3 < depth:
            move(South)
            return 3
        move(West)
        return 10

    def step_11_15(depth):
        if d19 < depth:
            move(North)
            return 19
        if d12 < depth:
            move(East)
            return 12
        if d3 < depth:
            move(South)
            return 3
        move(West)
        return 10

    def step_12_1(depth):
        move(North)
        return 20

    def step_12_2(depth):
        move(East)
        return 13

    def step_12_3(depth):
        if d20 < depth:
            move(North)
            return 20
        move(East)
        return 13

    def step_12_4(depth):
        move(South)
        return 4

    def step_12_5(depth):
        if d20 < depth:
            move(North)
            return 20
        move(South)
        return 4

    def step_12_6(depth):
        if d13 < depth:
            move(East)
            return 13
        move(South)
        return 4

    def step_12_7(depth):
        if d20 < depth:
            move(North)
            return 20
        if d13 < depth:
            move(East)
            return 13
        move(South)
        return 4

    def step_12_8(depth):
        move(West)
        return 11

    def step_12_9(depth):
        if d20 < depth:
            move(North)
            return 20
        move(West)
        return 11

    def step_12_10(depth):
        if d13 < depth:
            move(East)
            return 13
        move(West)
        return 11

    def step_12_11(depth):
        if d20 < depth:
            move(North)
            return 20
        if d13 < depth:
            move(East)
            return 13
        move(West)
        return 11

    def step_12_12(depth):
        if d4 < depth:
            move(South)
            return 4
        move(West)
        return 11

    def step_12_13(depth):
        if d20 < depth:
            move(North)
            return 20
        if d4 < depth:
            move(South)
            return 4
        move(West)
        return 11

    def step_12_14(depth):
        if d13 < depth:
            move(East)
            return 13
        if d4 < depth:
            move(South)
            return 4
        move(West)
        return 11

    def step_12_15(depth):
        if d20 < depth:
            move(North)
            return 20
        if d13 < depth:
            move(East)
            return 13
        if d4 < depth:
            move(South)
            return 4
        move(West)
        return 11

    def step_13_1(depth):
        move(North)
        return 21

    def step_13_2(depth):
        move(East)
        return 14

    def step_13_3(depth):
        if d21 < depth:
            move(North)
            return 21
        move(East)
        return 14

    def step_13_4(depth):
        move(South)
        return 5

    def step_13_5(depth):
        if d21 < depth:
            move(North)
            return 21
        move(South)
        return 5

    def step_13_6(depth):
        if d14 < depth:
            move(East)
            return 14
        move(South)
        return 5

    def step_13_7(depth):
        if d21 < depth:
            move(North)
            return 21
        if d14 < depth:
            move(East)
            return 14
        move(South)
        return 5

    def step_13_8(depth):
        move(West)
        return 12

    def step_13_9(depth):
        if d21 < depth:
            move(North)
            return 21
        move(West)
        return 12

    def step_13_10(depth):
        if d14 < depth:
            move(East)
            return 14
        move(West)
        return 12

    def step_13_11(depth):
        if d21 < depth:
            move(North)
            return 21
        if d14 < depth:
            move(East)
            return 14
        move(West)
        return 12

    def step_13_12(depth):
        if d5 < depth:
            move(South)
            return 5
        move(West)
        return 12

    def step_13_13(depth):
        if d21 < depth:
            move(North)
            return 21
        if d5 < depth:
            move(South)
            return 5
        move(West)
        return 12

    def step_13_14(depth):
        if d14 < depth:
            move(East)
            return 14
        if d5 < depth:
            move(South)
            return 5
        move(West)
        return 12

    def step_13_15(depth):
        if d21 < depth:
            move(North)
            return 21
        if d14 < depth:
            move(East)
            return 14
        if d5 < depth:
            move(South)
            return 5
        move(West)
        return 12

    def step_14_1(depth):
        move(North)
        return 22

    def step_14_2(depth):
        move(East)
        return 15

    def step_14_3(depth):
        if d22 < depth:
            move(North)
            return 22
        move(East)
        return 15

    def step_14_4(depth):
        move(South)
        return 6

    def step_14_5(depth):
        if d22 < depth:
            move(North)
            return 22
        move(South)
        return 6

    def step_14_6(depth):
        if d15 < depth:
            move(East)
            return 15
        move(South)
        return 6

    def step_14_7(depth):
        if d22 < depth:
            move(North)
            return 22
        if d15 < depth:
            move(East)
            return 15
        move(South)
        return 6

    def step_14_8(depth):
        move(West)
        return 13

    def step_14_9(depth):
        if d22 < depth:
            move(North)
            return 22
        move(West)
        return 13

    def step_14_10(depth):
        if d15 < depth:
            move(East)
            return 15
        move(West)
        return 13

    def step_14_11(depth):
        if d22 < depth:
            move(North)
            return 22
        if d15 < depth:
            move(East)
            return 15
        move(West)
        return 13

    def step_14_12(depth):
        if d6 < depth:
            move(South)
            return 6
        move(West)
        return 13

    def step_14_13(depth):
        if d22 < depth:
            move(North)
            return 22
        if d6 < depth:
            move(South)
            return 6
        move(West)
        return 13

    def step_14_14(depth):
        if d15 < depth:
            move(East)
            return 15
        if d6 < depth:
            move(South)
            return 6
        move(West)
        return 13

    def step_14_15(depth):
        if d22 < depth:
            move(North)
            return 22
        if d15 < depth:
            move(East)
            return 15
        if d6 < depth:
            move(South)
            return 6
        move(West)
        return 13

    def step_15_1(depth):
        move(North)
        return 23

    def step_15_4(depth):
        move(South)
        return 7

    def step_15_5(depth):
        if d23 < depth:
            move(North)
            return 23
        move(South)
        return 7

    def step_15_8(depth):
        move(West)
        return 14

    def step_15_9(depth):
        if d23 < depth:
            move(North)
            return 23
        move(West)
        return 14

    def step_15_12(depth):
        if d7 < depth:
            move(South)
            return 7
        move(West)
        return 14

    def step_15_13(depth):
        if d23 < depth:
            move(North)
            return 23
        if d7 < depth:
            move(South)
            return 7
        move(West)
        return 14

    def step_16_1(depth):
        move(North)
        return 24

    def step_16_2(depth):
        move(East)
        return 17

    def step_16_3(depth):
        if d24 < depth:
            move(North)
            return 24
        move(East)
        return 17

    def step_16_4(depth):
        move(South)
        return 8

    def step_16_5(depth):
        if d24 < depth:
            move(North)
            return 24
        move(South)
        return 8

    def step_16_6(depth):
        if d17 < depth:
            move(East)
            return 17
        move(South)
        return 8

    def step_16_7(depth):
        if d24 < depth:
            move(North)
            return 24
        if d17 < depth:
            move(East)
            return 17
        move(South)
        return 8

    def step_17_1(depth):
        move(North)
        return 25

    def step_17_2(depth):
        move(East)
        return 18

    def step_17_3(depth):
        if d25 < depth:
            move(North)
            return 25
        move(East)
        return 18

    def step_17_4(depth):
        move(South)
        return 9

    def step_17_5(depth):
        if d25 < depth:
            move(North)
            return 25
        move(South)
        return 9

    def step_17_6(depth):
        if d18 < depth:
            move(East)
            return 18
        move(South)
        return 9

    def step_17_7(depth):
        if d25 < depth:
            move(North)
            return 25
        if d18 < depth:
            move(East)
            return 18
        move(South)
        return 9

    def step_17_8(depth):
        move(West)
        return 16

    def step_17_9(depth):
        if d25 < depth:
            move(North)
            return 25
        move(West)
        return 16

    def step_17_10(depth):
        if d18 < depth:
            move(East)
            return 18
        move(West)
        return 16

    def step_17_11(depth):
        if d25 < depth:
            move(North)
            return 25
        if d18 < depth:
            move(East)
            return 18
        move(West)
        return 16

    def step_17_12(depth):
        if d9 < depth:
            move(South)
            return 9
        move(West)
        return 16

    def step_17_13(depth):
        if d25 < depth:
            move(North)
            return 25
        if d9 < depth:
            move(South)
            return 9
        move(West)
        return 16

    def step_17_14(depth):
        if d18 < depth:
            move(East)
            return 18
        if d9 < depth:
            move(South)
            return 9
        move(West)
        return 16

    def step_17_15(depth):
        if d25 < depth:
            move(North)
            return 25
        if d18 < depth:
            move(East)
            return 18
        if d9 < depth:
            move(South)
            return 9
        move(West)
        return 16

    def step_18_1(depth):
        move(North)
        return 26

    def step_18_2(depth):
        move(East)
        return 19

    def step_18_3(depth):
        if d26 < depth:
            move(North)
            return 26
        move(East)
        return 19

    def step_18_4(depth):
        move(South)
        return 10

    def step_18_5(depth):
        if d26 < depth:
            move(North)
            return 26
        move(South)
        return 10

    def step_18_6(depth):
        if d19 < depth:
            move(East)
            return 19
        move(South)
        return 10

    def step_18_7(depth):
        if d26 < depth:
            move(North)
            return 26
        if d19 < depth:
            move(East)
            return 19
        move(South)
        return 10

    def step_18_8(depth):
        move(West)
        return 17

    def step_18_9(depth):
        if d26 < depth:
            move(North)
            return 26
        move(West)
        return 17

    def step_18_10(depth):
        if d19 < depth:
            move(East)
            return 19
        move(West)
        return 17

    def step_18_11(depth):
        if d26 < depth:
            move(North)
            return 26
        if d19 < depth:
            move(East)
            return 19
        move(West)
        return 17

    def step_18_12(depth):
        if d10 < depth:
            move(South)
            return 10
        move(West)
        return 17

    def step_18_13(depth):
        if d26 < depth:
            move(North)
            return 26
        if d10 < depth:
            move(South)
            return 10
        move(West)
        return 17

    def step_18_14(depth):
        if d19 < depth:
            move(East)
            return 19
        if d10 < depth:
            move(South)
            return 10
        move(West)
        return 17

    def step_18_15(depth):
        if d26 < depth:
            move(North)
            return 26
        if d19 < depth:
            move(East)
            return 19
        if d10 < depth:
            move(South)
            return 10
        move(West)
        return 17

    def step_19_1(depth):
        move(North)
        return 27

    def step_19_2(depth):
        move(East)
        return 20

    def step_19_3(depth):
        if d27 < depth:
            move(North)
            return 27
        move(East)
        return 20

    def step_19_4(depth):
        move(South)
        return 11

    def step_19_5(depth):
        if d27 < depth:
            move(North)
            return 27
        move(South)
        return 11

    def step_19_6(depth):
        if d20 < depth:
            move(East)
            return 20
        move(South)
        return 11

    def step_19_7(depth):
        if d27 < depth:
            move(North)
            return 27
        if d20 < depth:
            move(East)
            return 20
        move(South)
        return 11

    def step_19_8(depth):
        move(West)
        return 18

    def step_19_9(depth):
        if d27 < depth:
            move(North)
            return 27
        move(West)
        return 18

    def step_19_10(depth):
        if d20 < depth:
            move(East)
            return 20
        move(West)
        return 18

    def step_19_11(depth):
        if d27 < depth:
            move(North)
            return 27
        if d20 < depth:
            move(East)
            return 20
        move(West)
        return 18

    def step_19_12(depth):
        if d11 < depth:
            move(South)
            return 11
        move(West)
        return 18

    def step_19_13(depth):
        if d27 < depth:
            move(North)
            return 27
        if d11 < depth:
            move(South)
            return 11
        move(West)
        return 18

    def step_19_14(depth):
        if d20 < depth:
            move(East)
            return 20
        if d11 < depth:
            move(South)
            return 11
        move(West)
        return 18

    def step_19_15(depth):
        if d27 < depth:
            move(North)
            return 27
        if d20 < depth:
            move(East)
            return 20
        if d11 < depth:
            move(South)
            return 11
        move(West)
        return 18

    def step_20_1(depth):
        move(North)
        return 28

    def step_20_2(depth):
        move(East)
        return 21

    def step_20_3(depth):
        if d28 < depth:
            move(North)
            return 28
        move(East)
        return 21

    def step_20_4(depth):
        move(South)
        return 12

    def step_20_5(depth):
        if d28 < depth:
            move(North)
            return 28
        move(South)
        return 12

    def step_20_6(depth):
        if d21 < depth:
            move(East)
            return 21
        move(South)
        return 12

    def step_20_7(depth):
        if d28 < depth:
            move(North)
            return 28
        if d21 < depth:
            move(East)
            return 21
        move(South)
        return 12

    def step_20_8(depth):
        move(West)
        return 19

    def step_20_9(depth):
        if d28 < depth:
            move(North)
            return 28
        move(West)
        return 19

    def step_20_10(depth):
        if d21 < depth:
            move(East)
            return 21
        move(West)
        return 19

    def step_20_11(depth):
        if d28 < depth:
            move(North)
            return 28
        if d21 < depth:
            move(East)
            return 21
        move(West)
        return 19

    def step_20_12(depth):
        if d12 < depth:
            move(South)
            return 12
        move(West)
        return 19

    def step_20_13(depth):
        if d28 < depth:
            move(North)
            return 28
        if d12 < depth:
            move(South)
            return 12
        move(West)
        return 19

    def step_20_14(depth):
        if d21 < depth:
            move(East)
            return 21
        if d12 < depth:
            move(South)
            return 12
        move(West)
        return 19

    def step_20_15(depth):
        if d28 < depth:
            move(North)
            return 28
        if d21 < depth:
            move(East)
            return 21
        if d12 < depth:
            move(South)
            return 12
        move(West)
        return 19

    def step_21_1(depth):
        move(North)
        return 29

    def step_21_2(depth):
        move(East)
        return 22

    def step_21_3(depth):
        if d29 < depth:
            move(North)
            return 29
        move(East)
        return 22

    def step_21_4(depth):
        move(South)
        return 13

    def step_21_5(depth):
        if d29 < depth:
            move(North)
            return 29
        move(South)
        return 13

    def step_21_6(depth):
        if d22 < depth:
            move(East)
            return 22
        move(South)
        return 13

    def step_21_7(depth):
        if d29 < depth:
            move(North)
            return 29
        if d22 < depth:
            move(East)
            return 22
        move(South)
        return 13

    def step_21_8(depth):
        move(West)
        return 20

    def step_21_9(depth):
        if d29 < depth:
            move(North)
            return 29
        move(West)
        return 20

    def step_21_10(depth):
        if d22 < depth:
            move(East)
            return 22
        move(West)
        return 20

    def step_21_11(depth):
        if d29 < depth:
            move(North)
            return 29
        if d22 < depth:
            move(East)
            return 22
        move(West)
        return 20

    def step_21_12(depth):
        if d13 < depth:
            move(South)
            return 13
        move(West)
        return 20

    def step_21_13(depth):
        if d29 < depth:
            move(North)
            return 29
        if d13 < depth:
            move(South)
            return 13
        move(West)
        return 20

    def step_21_14(depth):
        if d22 < depth:
            move(East)
            return 22
        if d13 < depth:
            move(South)
            return 13
        move(West)
        return 20

    def step_21_15(depth):
        if d29 < depth:
            move(North)
            return 29
        if d22 < depth:
            move(East)
            return 22
        if d13 < depth:
            move(South)
            return 13
        move(West)
        return 20

    def step_22_1(depth):
        move(North)
        return 30

    def step_22_2(depth):
        move(East)
        return 23

    def step_22_3(depth):
        if d30 < depth:
            move(North)
            return 30
        move(East)
        return 23

    def step_22_4(depth):
        move(South)
        return 14

    def step_22_5(depth):
        if d30 < depth:
            move(North)
            return 30
        move(South)
        return 14

    def step_22_6(depth):
        if d23 < depth:
            move(East)
            return 23
        move(South)
        return 14

    def step_22_7(depth):
        if d30 < depth:
            move(North)
            return 30
        if d23 < depth:
            move(East)
            return 23
        move(South)
        return 14

    def step_22_8(depth):
        move(West)
        return 21

    def step_22_9(depth):
        if d30 < depth:
            move(North)
            return 30
        move(West)
        return 21

    def step_22_10(depth):
        if d23 < depth:
            move(East)
            return 23
        move(West)
        return 21

    def step_22_11(depth):
        if d30 < depth:
            move(North)
            return 30
        if d23 < depth:
            move(East)
            return 23
        move(West)
        return 21

    def step_22_12(depth):
        if d14 < depth:
            move(South)
            return 14
        move(West)
        return 21

    def step_22_13(depth):
        if d30 < depth:
            move(North)
            return 30
        if d14 < depth:
            move(South)
            return 14
        move(West)
        return 21

    def step_22_14(depth):
        if d23 < depth:
            move(East)
            return 23
        if d14 < depth:
            move(South)
            return 14
        move(West)
        return 21

    def step_22_15(depth):
        if d30 < depth:
            move(North)
            return 30
        if d23 < depth:
            move(East)
            return 23
        if d14 < depth:
            move(South)
            return 14
        move(West)
        return 21

    def step_23_1(depth):
        move(North)
        return 31

    def step_23_4(depth):
        move(South)
        return 15

    def step_23_5(depth):
        if d31 < depth:
            move(North)
            return 31
        move(South)
        return 15

    def step_23_8(depth):
        move(West)
        return 22

    def step_23_9(depth):
        if d31 < depth:
            move(North)
            return 31
        move(West)
        return 22

    def step_23_12(depth):
        if d15 < depth:
            move(South)
            return 15
        move(West)
        return 22

    def step_23_13(depth):
        if d31 < depth:
            move(North)
            return 31
        if d15 < depth:
            move(South)
            return 15
        move(West)
        return 22

    def step_24_1(depth):
        move(North)
        return 32

    def step_24_2(depth):
        move(East)
        return 25

    def step_24_3(depth):
        if d32 < depth:
            move(North)
            return 32
        move(East)
        return 25

    def step_24_4(depth):
        move(South)
        return 16

    def step_24_5(depth):
        if d32 < depth:
            move(North)
            return 32
        move(South)
        return 16

    def step_24_6(depth):
        if d25 < depth:
            move(East)
            return 25
        move(South)
        return 16

    def step_24_7(depth):
        if d32 < depth:
            move(North)
            return 32
        if d25 < depth:
            move(East)
            return 25
        move(South)
        return 16

    def step_25_1(depth):
        move(North)
        return 33

    def step_25_2(depth):
        move(East)
        return 26

    def step_25_3(depth):
        if d33 < depth:
            move(North)
            return 33
        move(East)
        return 26

    def step_25_4(depth):
        move(South)
        return 17

    def step_25_5(depth):
        if d33 < depth:
            move(North)
            return 33
        move(South)
        return 17

    def step_25_6(depth):
        if d26 < depth:
            move(East)
            return 26
        move(South)
        return 17

    def step_25_7(depth):
        if d33 < depth:
            move(North)
            return 33
        if d26 < depth:
            move(East)
            return 26
        move(South)
        return 17

    def step_25_8(depth):
        move(West)
        return 24

    def step_25_9(depth):
        if d33 < depth:
            move(North)
            return 33
        move(West)
        return 24

    def step_25_10(depth):
        if d26 < depth:
            move(East)
            return 26
        move(West)
        return 24

    def step_25_11(depth):
        if d33 < depth:
            move(North)
            return 33
        if d26 < depth:
            move(East)
            return 26
        move(West)
        return 24

    def step_25_12(depth):
        if d17 < depth:
            move(South)
            return 17
        move(West)
        return 24

    def step_25_13(depth):
        if d33 < depth:
            move(North)
            return 33
        if d17 < depth:
            move(South)
            return 17
        move(West)
        return 24

    def step_25_14(depth):
        if d26 < depth:
            move(East)
            return 26
        if d17 < depth:
            move(South)
            return 17
        move(West)
        return 24

    def step_25_15(depth):
        if d33 < depth:
            move(North)
            return 33
        if d26 < depth:
            move(East)
            return 26
        if d17 < depth:
            move(South)
            return 17
        move(West)
        return 24

    def step_26_1(depth):
        move(North)
        return 34

    def step_26_2(depth):
        move(East)
        return 27

    def step_26_3(depth):
        if d34 < depth:
            move(North)
            return 34
        move(East)
        return 27

    def step_26_4(depth):
        move(South)
        return 18

    def step_26_5(depth):
        if d34 < depth:
            move(North)
            return 34
        move(South)
        return 18

    def step_26_6(depth):
        if d27 < depth:
            move(East)
            return 27
        move(South)
        return 18

    def step_26_7(depth):
        if d34 < depth:
            move(North)
            return 34
        if d27 < depth:
            move(East)
            return 27
        move(South)
        return 18

    def step_26_8(depth):
        move(West)
        return 25

    def step_26_9(depth):
        if d34 < depth:
            move(North)
            return 34
        move(West)
        return 25

    def step_26_10(depth):
        if d27 < depth:
            move(East)
            return 27
        move(West)
        return 25

    def step_26_11(depth):
        if d34 < depth:
            move(North)
            return 34
        if d27 < depth:
            move(East)
            return 27
        move(West)
        return 25

    def step_26_12(depth):
        if d18 < depth:
            move(South)
            return 18
        move(West)
        return 25

    def step_26_13(depth):
        if d34 < depth:
            move(North)
            return 34
        if d18 < depth:
            move(South)
            return 18
        move(West)
        return 25

    def step_26_14(depth):
        if d27 < depth:
            move(East)
            return 27
        if d18 < depth:
            move(South)
            return 18
        move(West)
        return 25

    def step_26_15(depth):
        if d34 < depth:
            move(North)
            return 34
        if d27 < depth:
            move(East)
            return 27
        if d18 < depth:
            move(South)
            return 18
        move(West)
        return 25

    def step_27_1(depth):
        move(North)
        return 35

    def step_27_2(depth):
        move(East)
        return 28

    def step_27_3(depth):
        if d35 < depth:
            move(North)
            return 35
        move(East)
        return 28

    def step_27_4(depth):
        move(South)
        return 19

    def step_27_5(depth):
        if d35 < depth:
            move(North)
            return 35
        move(South)
        return 19

    def step_27_6(depth):
        if d28 < depth:
            move(East)
            return 28
        move(South)
        return 19

    def step_27_7(depth):
        if d35 < depth:
            move(North)
            return 35
        if d28 < depth:
            move(East)
            return 28
        move(South)
        return 19

    def step_27_8(depth):
        move(West)
        return 26

    def step_27_9(depth):
        if d35 < depth:
            move(North)
            return 35
        move(West)
        return 26

    def step_27_10(depth):
        if d28 < depth:
            move(East)
            return 28
        move(West)
        return 26

    def step_27_11(depth):
        if d35 < depth:
            move(North)
            return 35
        if d28 < depth:
            move(East)
            return 28
        move(West)
        return 26

    def step_27_12(depth):
        if d19 < depth:
            move(South)
            return 19
        move(West)
        return 26

    def step_27_13(depth):
        if d35 < depth:
            move(North)
            return 35
        if d19 < depth:
            move(South)
            return 19
        move(West)
        return 26

    def step_27_14(depth):
        if d28 < depth:
            move(East)
            return 28
        if d19 < depth:
            move(South)
            return 19
        move(West)
        return 26

    def step_27_15(depth):
        if d35 < depth:
            move(North)
            return 35
        if d28 < depth:
            move(East)
            return 28
        if d19 < depth:
            move(South)
            return 19
        move(West)
        return 26

    def step_28_1(depth):
        move(North)
        return 36

    def step_28_2(depth):
        move(East)
        return 29

    def step_28_3(depth):
        if d36 < depth:
            move(North)
            return 36
        move(East)
        return 29

    def step_28_4(depth):
        move(South)
        return 20

    def step_28_5(depth):
        if d36 < depth:
            move(North)
            return 36
        move(South)
        return 20

    def step_28_6(depth):
        if d29 < depth:
            move(East)
            return 29
        move(South)
        return 20

    def step_28_7(depth):
        if d36 < depth:
            move(North)
            return 36
        if d29 < depth:
            move(East)
            return 29
        move(South)
        return 20

    def step_28_8(depth):
        move(West)
        return 27

    def step_28_9(depth):
        if d36 < depth:
            move(North)
            return 36
        move(West)
        return 27

    def step_28_10(depth):
        if d29 < depth:
            move(East)
            return 29
        move(West)
        return 27

    def step_28_11(depth):
        if d36 < depth:
            move(North)
            return 36
        if d29 < depth:
            move(East)
            return 29
        move(West)
        return 27

    def step_28_12(depth):
        if d20 < depth:
            move(South)
            return 20
        move(West)
        return 27

    def step_28_13(depth):
        if d36 < depth:
            move(North)
            return 36
        if d20 < depth:
            move(South)
            return 20
        move(West)
        return 27

    def step_28_14(depth):
        if d29 < depth:
            move(East)
            return 29
        if d20 < depth:
            move(South)
            return 20
        move(West)
        return 27

    def step_28_15(depth):
        if d36 < depth:
            move(North)
            return 36
        if d29 < depth:
            move(East)
            return 29
        if d20 < depth:
            move(South)
            return 20
        move(West)
        return 27

    def step_29_1(depth):
        move(North)
        return 37

    def step_29_2(depth):
        move(East)
        return 30

    def step_29_3(depth):
        if d37 < depth:
            move(North)
            return 37
        move(East)
        return 30

    def step_29_4(depth):
        move(South)
        return 21

    def step_29_5(depth):
        if d37 < depth:
            move(North)
            return 37
        move(South)
        return 21

    def step_29_6(depth):
        if d30 < depth:
            move(East)
            return 30
        move(South)
        return 21

    def step_29_7(depth):
        if d37 < depth:
            move(North)
            return 37
        if d30 < depth:
            move(East)
            return 30
        move(South)
        return 21

    def step_29_8(depth):
        move(West)
        return 28

    def step_29_9(depth):
        if d37 < depth:
            move(North)
            return 37
        move(West)
        return 28

    def step_29_10(depth):
        if d30 < depth:
            move(East)
            return 30
        move(West)
        return 28

    def step_29_11(depth):
        if d37 < depth:
            move(North)
            return 37
        if d30 < depth:
            move(East)
            return 30
        move(West)
        return 28

    def step_29_12(depth):
        if d21 < depth:
            move(South)
            return 21
        move(West)
        return 28

    def step_29_13(depth):
        if d37 < depth:
            move(North)
            return 37
        if d21 < depth:
            move(South)
            return 21
        move(West)
        return 28

    def step_29_14(depth):
        if d30 < depth:
            move(East)
            return 30
        if d21 < depth:
            move(South)
            return 21
        move(West)
        return 28

    def step_29_15(depth):
        if d37 < depth:
            move(North)
            return 37
        if d30 < depth:
            move(East)
            return 30
        if d21 < depth:
            move(South)
            return 21
        move(West)
        return 28

    def step_30_1(depth):
        move(North)
        return 38

    def step_30_2(depth):
        move(East)
        return 31

    def step_30_3(depth):
        if d38 < depth:
            move(North)
            return 38
        move(East)
        return 31

    def step_30_4(depth):
        move(South)
        return 22

    def step_30_5(depth):
        if d38 < depth:
            move(North)
            return 38
        move(South)
        return 22

    def step_30_6(depth):
        if d31 < depth:
            move(East)
            return 31
        move(South)
        return 22

    def step_30_7(depth):
        if d38 < depth:
            move(North)
            return 38
        if d31 < depth:
            move(East)
            return 31
        move(South)
        return 22

    def step_30_8(depth):
        move(West)
        return 29

    def step_30_9(depth):
        if d38 < depth:
            move(North)
            return 38
        move(West)
        return 29

    def step_30_10(depth):
        if d31 < depth:
            move(East)
            return 31
        move(West)
        return 29

    def step_30_11(depth):
        if d38 < depth:
            move(North)
            return 38
        if d31 < depth:
            move(East)
            return 31
        move(West)
        return 29

    def step_30_12(depth):
        if d22 < depth:
            move(South)
            return 22
        move(West)
        return 29

    def step_30_13(depth):
        if d38 < depth:
            move(North)
            return 38
        if d22 < depth:
            move(South)
            return 22
        move(West)
        return 29

    def step_30_14(depth):
        if d31 < depth:
            move(East)
            return 31
        if d22 < depth:
            move(South)
            return 22
        move(West)
        return 29

    def step_30_15(depth):
        if d38 < depth:
            move(North)
            return 38
        if d31 < depth:
            move(East)
            return 31
        if d22 < depth:
            move(South)
            return 22
        move(West)
        return 29

    def step_31_1(depth):
        move(North)
        return 39

    def step_31_4(depth):
        move(South)
        return 23

    def step_31_5(depth):
        if d39 < depth:
            move(North)
            return 39
        move(South)
        return 23

    def step_31_8(depth):
        move(West)
        return 30

    def step_31_9(depth):
        if d39 < depth:
            move(North)
            return 39
        move(West)
        return 30

    def step_31_12(depth):
        if d23 < depth:
            move(South)
            return 23
        move(West)
        return 30

    def step_31_13(depth):
        if d39 < depth:
            move(North)
            return 39
        if d23 < depth:
            move(South)
            return 23
        move(West)
        return 30

    def step_32_1(depth):
        move(North)
        return 40

    def step_32_2(depth):
        move(East)
        return 33

    def step_32_3(depth):
        if d40 < depth:
            move(North)
            return 40
        move(East)
        return 33

    def step_32_4(depth):
        move(South)
        return 24

    def step_32_5(depth):
        if d40 < depth:
            move(North)
            return 40
        move(South)
        return 24

    def step_32_6(depth):
        if d33 < depth:
            move(East)
            return 33
        move(South)
        return 24

    def step_32_7(depth):
        if d40 < depth:
            move(North)
            return 40
        if d33 < depth:
            move(East)
            return 33
        move(South)
        return 24

    def step_33_1(depth):
        move(North)
        return 41

    def step_33_2(depth):
        move(East)
        return 34

    def step_33_3(depth):
        if d41 < depth:
            move(North)
            return 41
        move(East)
        return 34

    def step_33_4(depth):
        move(South)
        return 25

    def step_33_5(depth):
        if d41 < depth:
            move(North)
            return 41
        move(South)
        return 25

    def step_33_6(depth):
        if d34 < depth:
            move(East)
            return 34
        move(South)
        return 25

    def step_33_7(depth):
        if d41 < depth:
            move(North)
            return 41
        if d34 < depth:
            move(East)
            return 34
        move(South)
        return 25

    def step_33_8(depth):
        move(West)
        return 32

    def step_33_9(depth):
        if d41 < depth:
            move(North)
            return 41
        move(West)
        return 32

    def step_33_10(depth):
        if d34 < depth:
            move(East)
            return 34
        move(West)
        return 32

    def step_33_11(depth):
        if d41 < depth:
            move(North)
            return 41
        if d34 < depth:
            move(East)
            return 34
        move(West)
        return 32

    def step_33_12(depth):
        if d25 < depth:
            move(South)
            return 25
        move(West)
        return 32

    def step_33_13(depth):
        if d41 < depth:
            move(North)
            return 41
        if d25 < depth:
            move(South)
            return 25
        move(West)
        return 32

    def step_33_14(depth):
        if d34 < depth:
            move(East)
            return 34
        if d25 < depth:
            move(South)
            return 25
        move(West)
        return 32

    def step_33_15(depth):
        if d41 < depth:
            move(North)
            return 41
        if d34 < depth:
            move(East)
            return 34
        if d25 < depth:
            move(South)
            return 25
        move(West)
        return 32

    def step_34_1(depth):
        move(North)
        return 42

    def step_34_2(depth):
        move(East)
        return 35

    def step_34_3(depth):
        if d42 < depth:
            move(North)
            return 42
        move(East)
        return 35

    def step_34_4(depth):
        move(South)
        return 26

    def step_34_5(depth):
        if d42 < depth:
            move(North)
            return 42
        move(South)
        return 26

    def step_34_6(depth):
        if d35 < depth:
            move(East)
            return 35
        move(South)
        return 26

    def step_34_7(depth):
        if d42 < depth:
            move(North)
            return 42
        if d35 < depth:
            move(East)
            return 35
        move(South)
        return 26

    def step_34_8(depth):
        move(West)
        return 33

    def step_34_9(depth):
        if d42 < depth:
            move(North)
            return 42
        move(West)
        return 33

    def step_34_10(depth):
        if d35 < depth:
            move(East)
            return 35
        move(West)
        return 33

    def step_34_11(depth):
        if d42 < depth:
            move(North)
            return 42
        if d35 < depth:
            move(East)
            return 35
        move(West)
        return 33

    def step_34_12(depth):
        if d26 < depth:
            move(South)
            return 26
        move(West)
        return 33

    def step_34_13(depth):
        if d42 < depth:
            move(North)
            return 42
        if d26 < depth:
            move(South)
            return 26
        move(West)
        return 33

    def step_34_14(depth):
        if d35 < depth:
            move(East)
            return 35
        if d26 < depth:
            move(South)
            return 26
        move(West)
        return 33

    def step_34_15(depth):
        if d42 < depth:
            move(North)
            return 42
        if d35 < depth:
            move(East)
            return 35
        if d26 < depth:
            move(South)
            return 26
        move(West)
        return 33

    def step_35_1(depth):
        move(North)
        return 43

    def step_35_2(depth):
        move(East)
        return 36

    def step_35_3(depth):
        if d43 < depth:
            move(North)
            return 43
        move(East)
        return 36

    def step_35_4(depth):
        move(South)
        return 27

    def step_35_5(depth):
        if d43 < depth:
            move(North)
            return 43
        move(South)
        return 27

    def step_35_6(depth):
        if d36 < depth:
            move(East)
            return 36
        move(South)
        return 27

    def step_35_7(depth):
        if d43 < depth:
            move(North)
            return 43
        if d36 < depth:
            move(East)
            return 36
        move(South)
        return 27

    def step_35_8(depth):
        move(West)
        return 34

    def step_35_9(depth):
        if d43 < depth:
            move(North)
            return 43
        move(West)
        return 34

    def step_35_10(depth):
        if d36 < depth:
            move(East)
            return 36
        move(West)
        return 34

    def step_35_11(depth):
        if d43 < depth:
            move(North)
            return 43
        if d36 < depth:
            move(East)
            return 36
        move(West)
        return 34

    def step_35_12(depth):
        if d27 < depth:
            move(South)
            return 27
        move(West)
        return 34

    def step_35_13(depth):
        if d43 < depth:
            move(North)
            return 43
        if d27 < depth:
            move(South)
            return 27
        move(West)
        return 34

    def step_35_14(depth):
        if d36 < depth:
            move(East)
            return 36
        if d27 < depth:
            move(South)
            return 27
        move(West)
        return 34

    def step_35_15(depth):
        if d43 < depth:
            move(North)
            return 43
        if d36 < depth:
            move(East)
            return 36
        if d27 < depth:
            move(South)
            return 27
        move(West)
        return 34

    def step_36_1(depth):
        move(North)
        return 44

    def step_36_2(depth):
        move(East)
        return 37

    def step_36_3(depth):
        if d44 < depth:
            move(North)
            return 44
        move(East)
        return 37

    def step_36_4(depth):
        move(South)
        return 28

    def step_36_5(depth):
        if d44 < depth:
            move(North)
            return 44
        move(South)
        return 28

    def step_36_6(depth):
        if d37 < depth:
            move(East)
            return 37
        move(South)
        return 28

    def step_36_7(depth):
        if d44 < depth:
            move(North)
            return 44
        if d37 < depth:
            move(East)
            return 37
        move(South)
        return 28

    def step_36_8(depth):
        move(West)
        return 35

    def step_36_9(depth):
        if d44 < depth:
            move(North)
            return 44
        move(West)
        return 35

    def step_36_10(depth):
        if d37 < depth:
            move(East)
            return 37
        move(West)
        return 35

    def step_36_11(depth):
        if d44 < depth:
            move(North)
            return 44
        if d37 < depth:
            move(East)
            return 37
        move(West)
        return 35

    def step_36_12(depth):
        if d28 < depth:
            move(South)
            return 28
        move(West)
        return 35

    def step_36_13(depth):
        if d44 < depth:
            move(North)
            return 44
        if d28 < depth:
            move(South)
            return 28
        move(West)
        return 35

    def step_36_14(depth):
        if d37 < depth:
            move(East)
            return 37
        if d28 < depth:
            move(South)
            return 28
        move(West)
        return 35

    def step_36_15(depth):
        if d44 < depth:
            move(North)
            return 44
        if d37 < depth:
            move(East)
            return 37
        if d28 < depth:
            move(South)
            return 28
        move(West)
        return 35

    def step_37_1(depth):
        move(North)
        return 45

    def step_37_2(depth):
        move(East)
        return 38

    def step_37_3(depth):
        if d45 < depth:
            move(North)
            return 45
        move(East)
        return 38

    def step_37_4(depth):
        move(South)
        return 29

    def step_37_5(depth):
        if d45 < depth:
            move(North)
            return 45
        move(South)
        return 29

    def step_37_6(depth):
        if d38 < depth:
            move(East)
            return 38
        move(South)
        return 29

    def step_37_7(depth):
        if d45 < depth:
            move(North)
            return 45
        if d38 < depth:
            move(East)
            return 38
        move(South)
        return 29

    def step_37_8(depth):
        move(West)
        return 36

    def step_37_9(depth):
        if d45 < depth:
            move(North)
            return 45
        move(West)
        return 36

    def step_37_10(depth):
        if d38 < depth:
            move(East)
            return 38
        move(West)
        return 36

    def step_37_11(depth):
        if d45 < depth:
            move(North)
            return 45
        if d38 < depth:
            move(East)
            return 38
        move(West)
        return 36

    def step_37_12(depth):
        if d29 < depth:
            move(South)
            return 29
        move(West)
        return 36

    def step_37_13(depth):
        if d45 < depth:
            move(North)
            return 45
        if d29 < depth:
            move(South)
            return 29
        move(West)
        return 36

    def step_37_14(depth):
        if d38 < depth:
            move(East)
            return 38
        if d29 < depth:
            move(South)
            return 29
        move(West)
        return 36

    def step_37_15(depth):
        if d45 < depth:
            move(North)
            return 45
        if d38 < depth:
            move(East)
            return 38
        if d29 < depth:
            move(South)
            return 29
        move(West)
        return 36

    def step_38_1(depth):
        move(North)
        return 46

    def step_38_2(depth):
        move(East)
        return 39

    def step_38_3(depth):
        if d46 < depth:
            move(North)
            return 46
        move(East)
        return 39

    def step_38_4(depth):
        move(South)
        return 30

    def step_38_5(depth):
        if d46 < depth:
            move(North)
            return 46
        move(South)
        return 30

    def step_38_6(depth):
        if d39 < depth:
            move(East)
            return 39
        move(South)
        return 30

    def step_38_7(depth):
        if d46 < depth:
            move(North)
            return 46
        if d39 < depth:
            move(East)
            return 39
        move(South)
        return 30

    def step_38_8(depth):
        move(West)
        return 37

    def step_38_9(depth):
        if d46 < depth:
            move(North)
            return 46
        move(West)
        return 37

    def step_38_10(depth):
        if d39 < depth:
            move(East)
            return 39
        move(West)
        return 37

    def step_38_11(depth):
        if d46 < depth:
            move(North)
            return 46
        if d39 < depth:
            move(East)
            return 39
        move(West)
        return 37

    def step_38_12(depth):
        if d30 < depth:
            move(South)
            return 30
        move(West)
        return 37

    def step_38_13(depth):
        if d46 < depth:
            move(North)
            return 46
        if d30 < depth:
            move(South)
            return 30
        move(West)
        return 37

    def step_38_14(depth):
        if d39 < depth:
            move(East)
            return 39
        if d30 < depth:
            move(South)
            return 30
        move(West)
        return 37

    def step_38_15(depth):
        if d46 < depth:
            move(North)
            return 46
        if d39 < depth:
            move(East)
            return 39
        if d30 < depth:
            move(South)
            return 30
        move(West)
        return 37

    def step_39_1(depth):
        move(North)
        return 47

    def step_39_4(depth):
        move(South)
        return 31

    def step_39_5(depth):
        if d47 < depth:
            move(North)
            return 47
        move(South)
        return 31

    def step_39_8(depth):
        move(West)
        return 38

    def step_39_9(depth):
        if d47 < depth:
            move(North)
            return 47
        move(West)
        return 38

    def step_39_12(depth):
        if d31 < depth:
            move(South)
            return 31
        move(West)
        return 38

    def step_39_13(depth):
        if d47 < depth:
            move(North)
            return 47
        if d31 < depth:
            move(South)
            return 31
        move(West)
        return 38

    def step_40_1(depth):
        move(North)
        return 48

    def step_40_2(depth):
        move(East)
        return 41

    def step_40_3(depth):
        if d48 < depth:
            move(North)
            return 48
        move(East)
        return 41

    def step_40_4(depth):
        move(South)
        return 32

    def step_40_5(depth):
        if d48 < depth:
            move(North)
            return 48
        move(South)
        return 32

    def step_40_6(depth):
        if d41 < depth:
            move(East)
            return 41
        move(South)
        return 32

    def step_40_7(depth):
        if d48 < depth:
            move(North)
            return 48
        if d41 < depth:
            move(East)
            return 41
        move(South)
        return 32

    def step_41_1(depth):
        move(North)
        return 49

    def step_41_2(depth):
        move(East)
        return 42

    def step_41_3(depth):
        if d49 < depth:
            move(North)
            return 49
        move(East)
        return 42

    def step_41_4(depth):
        move(South)
        return 33

    def step_41_5(depth):
        if d49 < depth:
            move(North)
            return 49
        move(South)
        return 33

    def step_41_6(depth):
        if d42 < depth:
            move(East)
            return 42
        move(South)
        return 33

    def step_41_7(depth):
        if d49 < depth:
            move(North)
            return 49
        if d42 < depth:
            move(East)
            return 42
        move(South)
        return 33

    def step_41_8(depth):
        move(West)
        return 40

    def step_41_9(depth):
        if d49 < depth:
            move(North)
            return 49
        move(West)
        return 40

    def step_41_10(depth):
        if d42 < depth:
            move(East)
            return 42
        move(West)
        return 40

    def step_41_11(depth):
        if d49 < depth:
            move(North)
            return 49
        if d42 < depth:
            move(East)
            return 42
        move(West)
        return 40

    def step_41_12(depth):
        if d33 < depth:
            move(South)
            return 33
        move(West)
        return 40

    def step_41_13(depth):
        if d49 < depth:
            move(North)
            return 49
        if d33 < depth:
            move(South)
            return 33
        move(West)
        return 40

    def step_41_14(depth):
        if d42 < depth:
            move(East)
            return 42
        if d33 < depth:
            move(South)
            return 33
        move(West)
        return 40

    def step_41_15(depth):
        if d49 < depth:
            move(North)
            return 49
        if d42 < depth:
            move(East)
            return 42
        if d33 < depth:
            move(South)
            return 33
        move(West)
        return 40

    def step_42_1(depth):
        move(North)
        return 50

    def step_42_2(depth):
        move(East)
        return 43

    def step_42_3(depth):
        if d50 < depth:
            move(North)
            return 50
        move(East)
        return 43

    def step_42_4(depth):
        move(South)
        return 34

    def step_42_5(depth):
        if d50 < depth:
            move(North)
            return 50
        move(South)
        return 34

    def step_42_6(depth):
        if d43 < depth:
            move(East)
            return 43
        move(South)
        return 34

    def step_42_7(depth):
        if d50 < depth:
            move(North)
            return 50
        if d43 < depth:
            move(East)
            return 43
        move(South)
        return 34

    def step_42_8(depth):
        move(West)
        return 41

    def step_42_9(depth):
        if d50 < depth:
            move(North)
            return 50
        move(West)
        return 41

    def step_42_10(depth):
        if d43 < depth:
            move(East)
            return 43
        move(West)
        return 41

    def step_42_11(depth):
        if d50 < depth:
            move(North)
            return 50
        if d43 < depth:
            move(East)
            return 43
        move(West)
        return 41

    def step_42_12(depth):
        if d34 < depth:
            move(South)
            return 34
        move(West)
        return 41

    def step_42_13(depth):
        if d50 < depth:
            move(North)
            return 50
        if d34 < depth:
            move(South)
            return 34
        move(West)
        return 41

    def step_42_14(depth):
        if d43 < depth:
            move(East)
            return 43
        if d34 < depth:
            move(South)
            return 34
        move(West)
        return 41

    def step_42_15(depth):
        if d50 < depth:
            move(North)
            return 50
        if d43 < depth:
            move(East)
            return 43
        if d34 < depth:
            move(South)
            return 34
        move(West)
        return 41

    def step_43_1(depth):
        move(North)
        return 51

    def step_43_2(depth):
        move(East)
        return 44

    def step_43_3(depth):
        if d51 < depth:
            move(North)
            return 51
        move(East)
        return 44

    def step_43_4(depth):
        move(South)
        return 35

    def step_43_5(depth):
        if d51 < depth:
            move(North)
            return 51
        move(South)
        return 35

    def step_43_6(depth):
        if d44 < depth:
            move(East)
            return 44
        move(South)
        return 35

    def step_43_7(depth):
        if d51 < depth:
            move(North)
            return 51
        if d44 < depth:
            move(East)
            return 44
        move(South)
        return 35

    def step_43_8(depth):
        move(West)
        return 42

    def step_43_9(depth):
        if d51 < depth:
            move(North)
            return 51
        move(West)
        return 42

    def step_43_10(depth):
        if d44 < depth:
            move(East)
            return 44
        move(West)
        return 42

    def step_43_11(depth):
        if d51 < depth:
            move(North)
            return 51
        if d44 < depth:
            move(East)
            return 44
        move(West)
        return 42

    def step_43_12(depth):
        if d35 < depth:
            move(South)
            return 35
        move(West)
        return 42

    def step_43_13(depth):
        if d51 < depth:
            move(North)
            return 51
        if d35 < depth:
            move(South)
            return 35
        move(West)
        return 42

    def step_43_14(depth):
        if d44 < depth:
            move(East)
            return 44
        if d35 < depth:
            move(South)
            return 35
        move(West)
        return 42

    def step_43_15(depth):
        if d51 < depth:
            move(North)
            return 51
        if d44 < depth:
            move(East)
            return 44
        if d35 < depth:
            move(South)
            return 35
        move(West)
        return 42

    def step_44_1(depth):
        move(North)
        return 52

    def step_44_2(depth):
        move(East)
        return 45

    def step_44_3(depth):
        if d52 < depth:
            move(North)
            return 52
        move(East)
        return 45

    def step_44_4(depth):
        move(South)
        return 36

    def step_44_5(depth):
        if d52 < depth:
            move(North)
            return 52
        move(South)
        return 36

    def step_44_6(depth):
        if d45 < depth:
            move(East)
            return 45
        move(South)
        return 36

    def step_44_7(depth):
        if d52 < depth:
            move(North)
            return 52
        if d45 < depth:
            move(East)
            return 45
        move(South)
        return 36

    def step_44_8(depth):
        move(West)
        return 43

    def step_44_9(depth):
        if d52 < depth:
            move(North)
            return 52
        move(West)
        return 43

    def step_44_10(depth):
        if d45 < depth:
            move(East)
            return 45
        move(West)
        return 43

    def step_44_11(depth):
        if d52 < depth:
            move(North)
            return 52
        if d45 < depth:
            move(East)
            return 45
        move(West)
        return 43

    def step_44_12(depth):
        if d36 < depth:
            move(South)
            return 36
        move(West)
        return 43

    def step_44_13(depth):
        if d52 < depth:
            move(North)
            return 52
        if d36 < depth:
            move(South)
            return 36
        move(West)
        return 43

    def step_44_14(depth):
        if d45 < depth:
            move(East)
            return 45
        if d36 < depth:
            move(South)
            return 36
        move(West)
        return 43

    def step_44_15(depth):
        if d52 < depth:
            move(North)
            return 52
        if d45 < depth:
            move(East)
            return 45
        if d36 < depth:
            move(South)
            return 36
        move(West)
        return 43

    def step_45_1(depth):
        move(North)
        return 53

    def step_45_2(depth):
        move(East)
        return 46

    def step_45_3(depth):
        if d53 < depth:
            move(North)
            return 53
        move(East)
        return 46

    def step_45_4(depth):
        move(South)
        return 37

    def step_45_5(depth):
        if d53 < depth:
            move(North)
            return 53
        move(South)
        return 37

    def step_45_6(depth):
        if d46 < depth:
            move(East)
            return 46
        move(South)
        return 37

    def step_45_7(depth):
        if d53 < depth:
            move(North)
            return 53
        if d46 < depth:
            move(East)
            return 46
        move(South)
        return 37

    def step_45_8(depth):
        move(West)
        return 44

    def step_45_9(depth):
        if d53 < depth:
            move(North)
            return 53
        move(West)
        return 44

    def step_45_10(depth):
        if d46 < depth:
            move(East)
            return 46
        move(West)
        return 44

    def step_45_11(depth):
        if d53 < depth:
            move(North)
            return 53
        if d46 < depth:
            move(East)
            return 46
        move(West)
        return 44

    def step_45_12(depth):
        if d37 < depth:
            move(South)
            return 37
        move(West)
        return 44

    def step_45_13(depth):
        if d53 < depth:
            move(North)
            return 53
        if d37 < depth:
            move(South)
            return 37
        move(West)
        return 44

    def step_45_14(depth):
        if d46 < depth:
            move(East)
            return 46
        if d37 < depth:
            move(South)
            return 37
        move(West)
        return 44

    def step_45_15(depth):
        if d53 < depth:
            move(North)
            return 53
        if d46 < depth:
            move(East)
            return 46
        if d37 < depth:
            move(South)
            return 37
        move(West)
        return 44

    def step_46_1(depth):
        move(North)
        return 54

    def step_46_2(depth):
        move(East)
        return 47

    def step_46_3(depth):
        if d54 < depth:
            move(North)
            return 54
        move(East)
        return 47

    def step_46_4(depth):
        move(South)
        return 38

    def step_46_5(depth):
        if d54 < depth:
            move(North)
            return 54
        move(South)
        return 38

    def step_46_6(depth):
        if d47 < depth:
            move(East)
            return 47
        move(South)
        return 38

    def step_46_7(depth):
        if d54 < depth:
            move(North)
            return 54
        if d47 < depth:
            move(East)
            return 47
        move(South)
        return 38

    def step_46_8(depth):
        move(West)
        return 45

    def step_46_9(depth):
        if d54 < depth:
            move(North)
            return 54
        move(West)
        return 45

    def step_46_10(depth):
        if d47 < depth:
            move(East)
            return 47
        move(West)
        return 45

    def step_46_11(depth):
        if d54 < depth:
            move(North)
            return 54
        if d47 < depth:
            move(East)
            return 47
        move(West)
        return 45

    def step_46_12(depth):
        if d38 < depth:
            move(South)
            return 38
        move(West)
        return 45

    def step_46_13(depth):
        if d54 < depth:
            move(North)
            return 54
        if d38 < depth:
            move(South)
            return 38
        move(West)
        return 45

    def step_46_14(depth):
        if d47 < depth:
            move(East)
            return 47
        if d38 < depth:
            move(South)
            return 38
        move(West)
        return 45

    def step_46_15(depth):
        if d54 < depth:
            move(North)
            return 54
        if d47 < depth:
            move(East)
            return 47
        if d38 < depth:
            move(South)
            return 38
        move(West)
        return 45

    def step_47_1(depth):
        move(North)
        return 55

    def step_47_4(depth):
        move(South)
        return 39

    def step_47_5(depth):
        if d55 < depth:
            move(North)
            return 55
        move(South)
        return 39

    def step_47_8(depth):
        move(West)
        return 46

    def step_47_9(depth):
        if d55 < depth:
            move(North)
            return 55
        move(West)
        return 46

    def step_47_12(depth):
        if d39 < depth:
            move(South)
            return 39
        move(West)
        return 46

    def step_47_13(depth):
        if d55 < depth:
            move(North)
            return 55
        if d39 < depth:
            move(South)
            return 39
        move(West)
        return 46

    def step_48_1(depth):
        move(North)
        return 56

    def step_48_2(depth):
        move(East)
        return 49

    def step_48_3(depth):
        if d56 < depth:
            move(North)
            return 56
        move(East)
        return 49

    def step_48_4(depth):
        move(South)
        return 40

    def step_48_5(depth):
        if d56 < depth:
            move(North)
            return 56
        move(South)
        return 40

    def step_48_6(depth):
        if d49 < depth:
            move(East)
            return 49
        move(South)
        return 40

    def step_48_7(depth):
        if d56 < depth:
            move(North)
            return 56
        if d49 < depth:
            move(East)
            return 49
        move(South)
        return 40

    def step_49_1(depth):
        move(North)
        return 57

    def step_49_2(depth):
        move(East)
        return 50

    def step_49_3(depth):
        if d57 < depth:
            move(North)
            return 57
        move(East)
        return 50

    def step_49_4(depth):
        move(South)
        return 41

    def step_49_5(depth):
        if d57 < depth:
            move(North)
            return 57
        move(South)
        return 41

    def step_49_6(depth):
        if d50 < depth:
            move(East)
            return 50
        move(South)
        return 41

    def step_49_7(depth):
        if d57 < depth:
            move(North)
            return 57
        if d50 < depth:
            move(East)
            return 50
        move(South)
        return 41

    def step_49_8(depth):
        move(West)
        return 48

    def step_49_9(depth):
        if d57 < depth:
            move(North)
            return 57
        move(West)
        return 48

    def step_49_10(depth):
        if d50 < depth:
            move(East)
            return 50
        move(West)
        return 48

    def step_49_11(depth):
        if d57 < depth:
            move(North)
            return 57
        if d50 < depth:
            move(East)
            return 50
        move(West)
        return 48

    def step_49_12(depth):
        if d41 < depth:
            move(South)
            return 41
        move(West)
        return 48

    def step_49_13(depth):
        if d57 < depth:
            move(North)
            return 57
        if d41 < depth:
            move(South)
            return 41
        move(West)
        return 48

    def step_49_14(depth):
        if d50 < depth:
            move(East)
            return 50
        if d41 < depth:
            move(South)
            return 41
        move(West)
        return 48

    def step_49_15(depth):
        if d57 < depth:
            move(North)
            return 57
        if d50 < depth:
            move(East)
            return 50
        if d41 < depth:
            move(South)
            return 41
        move(West)
        return 48

    def step_50_1(depth):
        move(North)
        return 58

    def step_50_2(depth):
        move(East)
        return 51

    def step_50_3(depth):
        if d58 < depth:
            move(North)
            return 58
        move(East)
        return 51

    def step_50_4(depth):
        move(South)
        return 42

    def step_50_5(depth):
        if d58 < depth:
            move(North)
            return 58
        move(South)
        return 42

    def step_50_6(depth):
        if d51 < depth:
            move(East)
            return 51
        move(South)
        return 42

    def step_50_7(depth):
        if d58 < depth:
            move(North)
            return 58
        if d51 < depth:
            move(East)
            return 51
        move(South)
        return 42

    def step_50_8(depth):
        move(West)
        return 49

    def step_50_9(depth):
        if d58 < depth:
            move(North)
            return 58
        move(West)
        return 49

    def step_50_10(depth):
        if d51 < depth:
            move(East)
            return 51
        move(West)
        return 49

    def step_50_11(depth):
        if d58 < depth:
            move(North)
            return 58
        if d51 < depth:
            move(East)
            return 51
        move(West)
        return 49

    def step_50_12(depth):
        if d42 < depth:
            move(South)
            return 42
        move(West)
        return 49

    def step_50_13(depth):
        if d58 < depth:
            move(North)
            return 58
        if d42 < depth:
            move(South)
            return 42
        move(West)
        return 49

    def step_50_14(depth):
        if d51 < depth:
            move(East)
            return 51
        if d42 < depth:
            move(South)
            return 42
        move(West)
        return 49

    def step_50_15(depth):
        if d58 < depth:
            move(North)
            return 58
        if d51 < depth:
            move(East)
            return 51
        if d42 < depth:
            move(South)
            return 42
        move(West)
        return 49

    def step_51_1(depth):
        move(North)
        return 59

    def step_51_2(depth):
        move(East)
        return 52

    def step_51_3(depth):
        if d59 < depth:
            move(North)
            return 59
        move(East)
        return 52

    def step_51_4(depth):
        move(South)
        return 43

    def step_51_5(depth):
        if d59 < depth:
            move(North)
            return 59
        move(South)
        return 43

    def step_51_6(depth):
        if d52 < depth:
            move(East)
            return 52
        move(South)
        return 43

    def step_51_7(depth):
        if d59 < depth:
            move(North)
            return 59
        if d52 < depth:
            move(East)
            return 52
        move(South)
        return 43

    def step_51_8(depth):
        move(West)
        return 50

    def step_51_9(depth):
        if d59 < depth:
            move(North)
            return 59
        move(West)
        return 50

    def step_51_10(depth):
        if d52 < depth:
            move(East)
            return 52
        move(West)
        return 50

    def step_51_11(depth):
        if d59 < depth:
            move(North)
            return 59
        if d52 < depth:
            move(East)
            return 52
        move(West)
        return 50

    def step_51_12(depth):
        if d43 < depth:
            move(South)
            return 43
        move(West)
        return 50

    def step_51_13(depth):
        if d59 < depth:
            move(North)
            return 59
        if d43 < depth:
            move(South)
            return 43
        move(West)
        return 50

    def step_51_14(depth):
        if d52 < depth:
            move(East)
            return 52
        if d43 < depth:
            move(South)
            return 43
        move(West)
        return 50

    def step_51_15(depth):
        if d59 < depth:
            move(North)
            return 59
        if d52 < depth:
            move(East)
            return 52
        if d43 < depth:
            move(South)
            return 43
        move(West)
        return 50

    def step_52_1(depth):
        move(North)
        return 60

    def step_52_2(depth):
        move(East)
        return 53

    def step_52_3(depth):
        if d60 < depth:
            move(North)
            return 60
        move(East)
        return 53

    def step_52_4(depth):
        move(South)
        return 44

    def step_52_5(depth):
        if d60 < depth:
            move(North)
            return 60
        move(South)
        return 44

    def step_52_6(depth):
        if d53 < depth:
            move(East)
            return 53
        move(South)
        return 44

    def step_52_7(depth):
        if d60 < depth:
            move(North)
            return 60
        if d53 < depth:
            move(East)
            return 53
        move(South)
        return 44

    def step_52_8(depth):
        move(West)
        return 51

    def step_52_9(depth):
        if d60 < depth:
            move(North)
            return 60
        move(West)
        return 51

    def step_52_10(depth):
        if d53 < depth:
            move(East)
            return 53
        move(West)
        return 51

    def step_52_11(depth):
        if d60 < depth:
            move(North)
            return 60
        if d53 < depth:
            move(East)
            return 53
        move(West)
        return 51

    def step_52_12(depth):
        if d44 < depth:
            move(South)
            return 44
        move(West)
        return 51

    def step_52_13(depth):
        if d60 < depth:
            move(North)
            return 60
        if d44 < depth:
            move(South)
            return 44
        move(West)
        return 51

    def step_52_14(depth):
        if d53 < depth:
            move(East)
            return 53
        if d44 < depth:
            move(South)
            return 44
        move(West)
        return 51

    def step_52_15(depth):
        if d60 < depth:
            move(North)
            return 60
        if d53 < depth:
            move(East)
            return 53
        if d44 < depth:
            move(South)
            return 44
        move(West)
        return 51

    def step_53_1(depth):
        move(North)
        return 61

    def step_53_2(depth):
        move(East)
        return 54

    def step_53_3(depth):
        if d61 < depth:
            move(North)
            return 61
        move(East)
        return 54

    def step_53_4(depth):
        move(South)
        return 45

    def step_53_5(depth):
        if d61 < depth:
            move(North)
            return 61
        move(South)
        return 45

    def step_53_6(depth):
        if d54 < depth:
            move(East)
            return 54
        move(South)
        return 45

    def step_53_7(depth):
        if d61 < depth:
            move(North)
            return 61
        if d54 < depth:
            move(East)
            return 54
        move(South)
        return 45

    def step_53_8(depth):
        move(West)
        return 52

    def step_53_9(depth):
        if d61 < depth:
            move(North)
            return 61
        move(West)
        return 52

    def step_53_10(depth):
        if d54 < depth:
            move(East)
            return 54
        move(West)
        return 52

    def step_53_11(depth):
        if d61 < depth:
            move(North)
            return 61
        if d54 < depth:
            move(East)
            return 54
        move(West)
        return 52

    def step_53_12(depth):
        if d45 < depth:
            move(South)
            return 45
        move(West)
        return 52

    def step_53_13(depth):
        if d61 < depth:
            move(North)
            return 61
        if d45 < depth:
            move(South)
            return 45
        move(West)
        return 52

    def step_53_14(depth):
        if d54 < depth:
            move(East)
            return 54
        if d45 < depth:
            move(South)
            return 45
        move(West)
        return 52

    def step_53_15(depth):
        if d61 < depth:
            move(North)
            return 61
        if d54 < depth:
            move(East)
            return 54
        if d45 < depth:
            move(South)
            return 45
        move(West)
        return 52

    def step_54_1(depth):
        move(North)
        return 62

    def step_54_2(depth):
        move(East)
        return 55

    def step_54_3(depth):
        if d62 < depth:
            move(North)
            return 62
        move(East)
        return 55

    def step_54_4(depth):
        move(South)
        return 46

    def step_54_5(depth):
        if d62 < depth:
            move(North)
            return 62
        move(South)
        return 46

    def step_54_6(depth):
        if d55 < depth:
            move(East)
            return 55
        move(South)
        return 46

    def step_54_7(depth):
        if d62 < depth:
            move(North)
            return 62
        if d55 < depth:
            move(East)
            return 55
        move(South)
        return 46

    def step_54_8(depth):
        move(West)
        return 53

    def step_54_9(depth):
        if d62 < depth:
            move(North)
            return 62
        move(West)
        return 53

    def step_54_10(depth):
        if d55 < depth:
            move(East)
            return 55
        move(West)
        return 53

    def step_54_11(depth):
        if d62 < depth:
            move(North)
            return 62
        if d55 < depth:
            move(East)
            return 55
        move(West)
        return 53

    def step_54_12(depth):
        if d46 < depth:
            move(South)
            return 46
        move(West)
        return 53

    def step_54_13(depth):
        if d62 < depth:
            move(North)
            return 62
        if d46 < depth:
            move(South)
            return 46
        move(West)
        return 53

    def step_54_14(depth):
        if d55 < depth:
            move(East)
            return 55
        if d46 < depth:
            move(South)
            return 46
        move(West)
        return 53

    def step_54_15(depth):
        if d62 < depth:
            move(North)
            return 62
        if d55 < depth:
            move(East)
            return 55
        if d46 < depth:
            move(South)
            return 46
        move(West)
        return 53

    def step_55_1(depth):
        move(North)
        return 63

    def step_55_4(depth):
        move(South)
        return 47

    def step_55_5(depth):
        if d63 < depth:
            move(North)
            return 63
        move(South)
        return 47

    def step_55_8(depth):
        move(West)
        return 54

    def step_55_9(depth):
        if d63 < depth:
            move(North)
            return 63
        move(West)
        return 54

    def step_55_12(depth):
        if d47 < depth:
            move(South)
            return 47
        move(West)
        return 54

    def step_55_13(depth):
        if d63 < depth:
            move(North)
            return 63
        if d47 < depth:
            move(South)
            return 47
        move(West)
        return 54

    def step_56_2(depth):
        move(East)
        return 57

    def step_56_4(depth):
        move(South)
        return 48

    def step_56_6(depth):
        if d57 < depth:
            move(East)
            return 57
        move(South)
        return 48

    def step_57_2(depth):
        move(East)
        return 58

    def step_57_4(depth):
        move(South)
        return 49

    def step_57_6(depth):
        if d58 < depth:
            move(East)
            return 58
        move(South)
        return 49

    def step_57_8(depth):
        move(West)
        return 56

    def step_57_10(depth):
        if d58 < depth:
            move(East)
            return 58
        move(West)
        return 56

    def step_57_12(depth):
        if d49 < depth:
            move(South)
            return 49
        move(West)
        return 56

    def step_57_14(depth):
        if d58 < depth:
            move(East)
            return 58
        if d49 < depth:
            move(South)
            return 49
        move(West)
        return 56

    def step_58_2(depth):
        move(East)
        return 59

    def step_58_4(depth):
        move(South)
        return 50

    def step_58_6(depth):
        if d59 < depth:
            move(East)
            return 59
        move(South)
        return 50

    def step_58_8(depth):
        move(West)
        return 57

    def step_58_10(depth):
        if d59 < depth:
            move(East)
            return 59
        move(West)
        return 57

    def step_58_12(depth):
        if d50 < depth:
            move(South)
            return 50
        move(West)
        return 57

    def step_58_14(depth):
        if d59 < depth:
            move(East)
            return 59
        if d50 < depth:
            move(South)
            return 50
        move(West)
        return 57

    def step_59_2(depth):
        move(East)
        return 60

    def step_59_4(depth):
        move(South)
        return 51

    def step_59_6(depth):
        if d60 < depth:
            move(East)
            return 60
        move(South)
        return 51

    def step_59_8(depth):
        move(West)
        return 58

    def step_59_10(depth):
        if d60 < depth:
            move(East)
            return 60
        move(West)
        return 58

    def step_59_12(depth):
        if d51 < depth:
            move(South)
            return 51
        move(West)
        return 58

    def step_59_14(depth):
        if d60 < depth:
            move(East)
            return 60
        if d51 < depth:
            move(South)
            return 51
        move(West)
        return 58

    def step_60_2(depth):
        move(East)
        return 61

    def step_60_4(depth):
        move(South)
        return 52

    def step_60_6(depth):
        if d61 < depth:
            move(East)
            return 61
        move(South)
        return 52

    def step_60_8(depth):
        move(West)
        return 59

    def step_60_10(depth):
        if d61 < depth:
            move(East)
            return 61
        move(West)
        return 59

    def step_60_12(depth):
        if d52 < depth:
            move(South)
            return 52
        move(West)
        return 59

    def step_60_14(depth):
        if d61 < depth:
            move(East)
            return 61
        if d52 < depth:
            move(South)
            return 52
        move(West)
        return 59

    def step_61_2(depth):
        move(East)
        return 62

    def step_61_4(depth):
        move(South)
        return 53

    def step_61_6(depth):
        if d62 < depth:
            move(East)
            return 62
        move(South)
        return 53

    def step_61_8(depth):
        move(West)
        return 60

    def step_61_10(depth):
        if d62 < depth:
            move(East)
            return 62
        move(West)
        return 60

    def step_61_12(depth):
        if d53 < depth:
            move(South)
            return 53
        move(West)
        return 60

    def step_61_14(depth):
        if d62 < depth:
            move(East)
            return 62
        if d53 < depth:
            move(South)
            return 53
        move(West)
        return 60

    def step_62_2(depth):
        move(East)
        return 63

    def step_62_4(depth):
        move(South)
        return 54

    def step_62_6(depth):
        if d63 < depth:
            move(East)
            return 63
        move(South)
        return 54

    def step_62_8(depth):
        move(West)
        return 61

    def step_62_10(depth):
        if d63 < depth:
            move(East)
            return 63
        move(West)
        return 61

    def step_62_12(depth):
        if d54 < depth:
            move(South)
            return 54
        move(West)
        return 61

    def step_62_14(depth):
        if d63 < depth:
            move(East)
            return 63
        if d54 < depth:
            move(South)
            return 54
        move(West)
        return 61

    def step_63_4(depth):
        move(South)
        return 55

    def step_63_8(depth):
        move(West)
        return 62

    def step_63_12(depth):
        if d55 < depth:
            move(South)
            return 55
        move(West)
        return 62

    dispatch = [
        [None, step_0_1, step_0_2, step_0_3],
        [None, step_1_1, step_1_2, step_1_3, None, None, None, None, step_1_8, step_1_9, step_1_10, step_1_11],
        [None, step_2_1, step_2_2, step_2_3, None, None, None, None, step_2_8, step_2_9, step_2_10, step_2_11],
        [None, step_3_1, step_3_2, step_3_3, None, None, None, None, step_3_8, step_3_9, step_3_10, step_3_11],
        [None, step_4_1, step_4_2, step_4_3, None, None, None, None, step_4_8, step_4_9, step_4_10, step_4_11],
        [None, step_5_1, step_5_2, step_5_3, None, None, None, None, step_5_8, step_5_9, step_5_10, step_5_11],
        [None, step_6_1, step_6_2, step_6_3, None, None, None, None, step_6_8, step_6_9, step_6_10, step_6_11],
        [None, step_7_1, None, None, None, None, None, None, step_7_8, step_7_9],
        [None, step_8_1, step_8_2, step_8_3, step_8_4, step_8_5, step_8_6, step_8_7],
        [None, step_9_1, step_9_2, step_9_3, step_9_4, step_9_5, step_9_6, step_9_7, step_9_8, step_9_9, step_9_10, step_9_11, step_9_12, step_9_13, step_9_14, step_9_15],
        [None, step_10_1, step_10_2, step_10_3, step_10_4, step_10_5, step_10_6, step_10_7, step_10_8, step_10_9, step_10_10, step_10_11, step_10_12, step_10_13, step_10_14, step_10_15],
        [None, step_11_1, step_11_2, step_11_3, step_11_4, step_11_5, step_11_6, step_11_7, step_11_8, step_11_9, step_11_10, step_11_11, step_11_12, step_11_13, step_11_14, step_11_15],
        [None, step_12_1, step_12_2, step_12_3, step_12_4, step_12_5, step_12_6, step_12_7, step_12_8, step_12_9, step_12_10, step_12_11, step_12_12, step_12_13, step_12_14, step_12_15],
        [None, step_13_1, step_13_2, step_13_3, step_13_4, step_13_5, step_13_6, step_13_7, step_13_8, step_13_9, step_13_10, step_13_11, step_13_12, step_13_13, step_13_14, step_13_15],
        [None, step_14_1, step_14_2, step_14_3, step_14_4, step_14_5, step_14_6, step_14_7, step_14_8, step_14_9, step_14_10, step_14_11, step_14_12, step_14_13, step_14_14, step_14_15],
        [None, step_15_1, None, None, step_15_4, step_15_5, None, None, step_15_8, step_15_9, None, None, step_15_12, step_15_13],
        [None, step_16_1, step_16_2, step_16_3, step_16_4, step_16_5, step_16_6, step_16_7],
        [None, step_17_1, step_17_2, step_17_3, step_17_4, step_17_5, step_17_6, step_17_7, step_17_8, step_17_9, step_17_10, step_17_11, step_17_12, step_17_13, step_17_14, step_17_15],
        [None, step_18_1, step_18_2, step_18_3, step_18_4, step_18_5, step_18_6, step_18_7, step_18_8, step_18_9, step_18_10, step_18_11, step_18_12, step_18_13, step_18_14, step_18_15],
        [None, step_19_1, step_19_2, step_19_3, step_19_4, step_19_5, step_19_6, step_19_7, step_19_8, step_19_9, step_19_10, step_19_11, step_19_12, step_19_13, step_19_14, step_19_15],
        [None, step_20_1, step_20_2, step_20_3, step_20_4, step_20_5, step_20_6, step_20_7, step_20_8, step_20_9, step_20_10, step_20_11, step_20_12, step_20_13, step_20_14, step_20_15],
        [None, step_21_1, step_21_2, step_21_3, step_21_4, step_21_5, step_21_6, step_21_7, step_21_8, step_21_9, step_21_10, step_21_11, step_21_12, step_21_13, step_21_14, step_21_15],
        [None, step_22_1, step_22_2, step_22_3, step_22_4, step_22_5, step_22_6, step_22_7, step_22_8, step_22_9, step_22_10, step_22_11, step_22_12, step_22_13, step_22_14, step_22_15],
        [None, step_23_1, None, None, step_23_4, step_23_5, None, None, step_23_8, step_23_9, None, None, step_23_12, step_23_13],
        [None, step_24_1, step_24_2, step_24_3, step_24_4, step_24_5, step_24_6, step_24_7],
        [None, step_25_1, step_25_2, step_25_3, step_25_4, step_25_5, step_25_6, step_25_7, step_25_8, step_25_9, step_25_10, step_25_11, step_25_12, step_25_13, step_25_14, step_25_15],
        [None, step_26_1, step_26_2, step_26_3, step_26_4, step_26_5, step_26_6, step_26_7, step_26_8, step_26_9, step_26_10, step_26_11, step_26_12, step_26_13, step_26_14, step_26_15],
        [None, step_27_1, step_27_2, step_27_3, step_27_4, step_27_5, step_27_6, step_27_7, step_27_8, step_27_9, step_27_10, step_27_11, step_27_12, step_27_13, step_27_14, step_27_15],
        [None, step_28_1, step_28_2, step_28_3, step_28_4, step_28_5, step_28_6, step_28_7, step_28_8, step_28_9, step_28_10, step_28_11, step_28_12, step_28_13, step_28_14, step_28_15],
        [None, step_29_1, step_29_2, step_29_3, step_29_4, step_29_5, step_29_6, step_29_7, step_29_8, step_29_9, step_29_10, step_29_11, step_29_12, step_29_13, step_29_14, step_29_15],
        [None, step_30_1, step_30_2, step_30_3, step_30_4, step_30_5, step_30_6, step_30_7, step_30_8, step_30_9, step_30_10, step_30_11, step_30_12, step_30_13, step_30_14, step_30_15],
        [None, step_31_1, None, None, step_31_4, step_31_5, None, None, step_31_8, step_31_9, None, None, step_31_12, step_31_13],
        [None, step_32_1, step_32_2, step_32_3, step_32_4, step_32_5, step_32_6, step_32_7],
        [None, step_33_1, step_33_2, step_33_3, step_33_4, step_33_5, step_33_6, step_33_7, step_33_8, step_33_9, step_33_10, step_33_11, step_33_12, step_33_13, step_33_14, step_33_15],
        [None, step_34_1, step_34_2, step_34_3, step_34_4, step_34_5, step_34_6, step_34_7, step_34_8, step_34_9, step_34_10, step_34_11, step_34_12, step_34_13, step_34_14, step_34_15],
        [None, step_35_1, step_35_2, step_35_3, step_35_4, step_35_5, step_35_6, step_35_7, step_35_8, step_35_9, step_35_10, step_35_11, step_35_12, step_35_13, step_35_14, step_35_15],
        [None, step_36_1, step_36_2, step_36_3, step_36_4, step_36_5, step_36_6, step_36_7, step_36_8, step_36_9, step_36_10, step_36_11, step_36_12, step_36_13, step_36_14, step_36_15],
        [None, step_37_1, step_37_2, step_37_3, step_37_4, step_37_5, step_37_6, step_37_7, step_37_8, step_37_9, step_37_10, step_37_11, step_37_12, step_37_13, step_37_14, step_37_15],
        [None, step_38_1, step_38_2, step_38_3, step_38_4, step_38_5, step_38_6, step_38_7, step_38_8, step_38_9, step_38_10, step_38_11, step_38_12, step_38_13, step_38_14, step_38_15],
        [None, step_39_1, None, None, step_39_4, step_39_5, None, None, step_39_8, step_39_9, None, None, step_39_12, step_39_13],
        [None, step_40_1, step_40_2, step_40_3, step_40_4, step_40_5, step_40_6, step_40_7],
        [None, step_41_1, step_41_2, step_41_3, step_41_4, step_41_5, step_41_6, step_41_7, step_41_8, step_41_9, step_41_10, step_41_11, step_41_12, step_41_13, step_41_14, step_41_15],
        [None, step_42_1, step_42_2, step_42_3, step_42_4, step_42_5, step_42_6, step_42_7, step_42_8, step_42_9, step_42_10, step_42_11, step_42_12, step_42_13, step_42_14, step_42_15],
        [None, step_43_1, step_43_2, step_43_3, step_43_4, step_43_5, step_43_6, step_43_7, step_43_8, step_43_9, step_43_10, step_43_11, step_43_12, step_43_13, step_43_14, step_43_15],
        [None, step_44_1, step_44_2, step_44_3, step_44_4, step_44_5, step_44_6, step_44_7, step_44_8, step_44_9, step_44_10, step_44_11, step_44_12, step_44_13, step_44_14, step_44_15],
        [None, step_45_1, step_45_2, step_45_3, step_45_4, step_45_5, step_45_6, step_45_7, step_45_8, step_45_9, step_45_10, step_45_11, step_45_12, step_45_13, step_45_14, step_45_15],
        [None, step_46_1, step_46_2, step_46_3, step_46_4, step_46_5, step_46_6, step_46_7, step_46_8, step_46_9, step_46_10, step_46_11, step_46_12, step_46_13, step_46_14, step_46_15],
        [None, step_47_1, None, None, step_47_4, step_47_5, None, None, step_47_8, step_47_9, None, None, step_47_12, step_47_13],
        [None, step_48_1, step_48_2, step_48_3, step_48_4, step_48_5, step_48_6, step_48_7],
        [None, step_49_1, step_49_2, step_49_3, step_49_4, step_49_5, step_49_6, step_49_7, step_49_8, step_49_9, step_49_10, step_49_11, step_49_12, step_49_13, step_49_14, step_49_15],
        [None, step_50_1, step_50_2, step_50_3, step_50_4, step_50_5, step_50_6, step_50_7, step_50_8, step_50_9, step_50_10, step_50_11, step_50_12, step_50_13, step_50_14, step_50_15],
        [None, step_51_1, step_51_2, step_51_3, step_51_4, step_51_5, step_51_6, step_51_7, step_51_8, step_51_9, step_51_10, step_51_11, step_51_12, step_51_13, step_51_14, step_51_15],
        [None, step_52_1, step_52_2, step_52_3, step_52_4, step_52_5, step_52_6, step_52_7, step_52_8, step_52_9, step_52_10, step_52_11, step_52_12, step_52_13, step_52_14, step_52_15],
        [None, step_53_1, step_53_2, step_53_3, step_53_4, step_53_5, step_53_6, step_53_7, step_53_8, step_53_9, step_53_10, step_53_11, step_53_12, step_53_13, step_53_14, step_53_15],
        [None, step_54_1, step_54_2, step_54_3, step_54_4, step_54_5, step_54_6, step_54_7, step_54_8, step_54_9, step_54_10, step_54_11, step_54_12, step_54_13, step_54_14, step_54_15],
        [None, step_55_1, None, None, step_55_4, step_55_5, None, None, step_55_8, step_55_9, None, None, step_55_12, step_55_13],
        [None, None, step_56_2, None, step_56_4, None, step_56_6],
        [None, None, step_57_2, None, step_57_4, None, step_57_6, None, step_57_8, None, step_57_10, None, step_57_12, None, step_57_14],
        [None, None, step_58_2, None, step_58_4, None, step_58_6, None, step_58_8, None, step_58_10, None, step_58_12, None, step_58_14],
        [None, None, step_59_2, None, step_59_4, None, step_59_6, None, step_59_8, None, step_59_10, None, step_59_12, None, step_59_14],
        [None, None, step_60_2, None, step_60_4, None, step_60_6, None, step_60_8, None, step_60_10, None, step_60_12, None, step_60_14],
        [None, None, step_61_2, None, step_61_4, None, step_61_6, None, step_61_8, None, step_61_10, None, step_61_12, None, step_61_14],
        [None, None, step_62_2, None, step_62_4, None, step_62_6, None, step_62_8, None, step_62_10, None, step_62_12, None, step_62_14],
        [None, None, None, None, step_63_4, None, None, None, step_63_8, None, None, None, step_63_12],
    ]
    blank_d = [999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999]
    D = [
        list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d),
        list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d),
        list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d),
        list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d),
        list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d),
        list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d),
        list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d),
        list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d), list(blank_d),
    ]
    walls = [[], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], [], []]
    linked = [[False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False], [False, False, False, False]]
    in_d = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    sensed = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    next_scan = [999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999]
    in_frontier = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    in_d_list = []
    delta_dir = {8: North, 1: East, -8: South, -1: West}
    frontier = []
    scan_gap = 6
    prof_thresh = 150
    path_scan_mod = 2
    stop_scan = 255

    def sense_cell(u, reloc):
        sensed[u] = True
        in_frontier[u] = False
        rowp = grid[u]
        lnkp = linked[u]
        extra = []
        for d in range(4):
            q = rowp[d]
            if q == -1 or lnkp[d]:
                continue
            dr = DIRS[d]
            b = BACK[d]
            bdr = DIRS[b]
            if can_move(dr):
                lnkp[d] = True
                linked[q][b] = True
                masks[u] += weights[d]
                paths[u] = dispatch[u][masks[u]]
                masks[q] += weights[b]
                paths[q] = dispatch[q][masks[q]]
                if sensed[q]:
                    remove_wall_pair(walls, u, q)
                    if not walls[q]:
                        next_scan[q] = 999
                if not in_d[q]:
                    add_node_to_D(D, in_d, in_d_list, q, u)
                else:
                    extra.append(q)
                if not sensed[q] and not in_frontier[q]:
                    frontier.append(q)
                    in_frontier[q] = True
            else:
                if not sensed[q]:
                    walls[u].append((q, d, dr, bdr))
                    walls[q].append((u, b, bdr, dr))
        if walls[u]:
            ns = reloc + scan_gap
            if ns < 10:
                ns = 10
            next_scan[u] = ns
        for q in extra:
            add_edge_dist(D, in_d_list, u, q)

    p = 0
    add_node_to_D(D, in_d, in_d_list, 0, -1)
    sense_cell(0, 0)

    substance = Items.Weird_Substance
    for relocations in range(REUSE_LIMIT + 1):
        gx, gy = measure()
        goal = gy * n + gx

        if len(in_d_list) == count:
            if p != goal:
                if relocations < stop_scan and relocations >= next_scan[p]:
                    scan_cell_walls(p, relocations, walls, linked, masks, paths, dispatch, in_d, in_d_list, sensed, frontier, in_frontier, D, next_scan, scan_gap, prof_thresh)
                dg = D[goal]
                d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23, d24, d25, d26, d27, d28, d29, d30, d31, d32, d33, d34, d35, d36, d37, d38, d39, d40, d41, d42, d43, d44, d45, d46, d47, d48, d49, d50, d51, d52, d53, d54, d55, d56, d57, d58, d59, d60, d61, d62, d63 = dg
                cur_d = dg[p]
                if relocations < stop_scan and relocations % path_scan_mod == 0:
                    while cur_d > 1:
                        p = paths[p](cur_d)
                        cur_d -= 1
                        if relocations >= next_scan[p]:
                            if scan_cell_walls(p, relocations, walls, linked, masks, paths, dispatch, in_d, in_d_list, sensed, frontier, in_frontier, D, next_scan, scan_gap, prof_thresh):
                                d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23, d24, d25, d26, d27, d28, d29, d30, d31, d32, d33, d34, d35, d36, d37, d38, d39, d40, d41, d42, d43, d44, d45, d46, d47, d48, d49, d50, d51, d52, d53, d54, d55, d56, d57, d58, d59, d60, d61, d62, d63 = dg
                                cur_d = dg[p]
                    if cur_d == 1:
                        move(delta_dir[goal - p])
                        p = goal
                else:
                    for cur_d in range(cur_d, 0, -1):
                        p = paths[p](cur_d)
        else:
            while p != goal:
                if in_d[goal]:
                    if not sensed[p]:
                        sense_cell(p, relocations)
                    elif relocations < stop_scan and relocations >= next_scan[p]:
                        scan_cell_walls(p, relocations, walls, linked, masks, paths, dispatch, in_d, in_d_list, sensed, frontier, in_frontier, D, next_scan, scan_gap, prof_thresh)
                    dg = D[goal]
                    d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23, d24, d25, d26, d27, d28, d29, d30, d31, d32, d33, d34, d35, d36, d37, d38, d39, d40, d41, d42, d43, d44, d45, d46, d47, d48, d49, d50, d51, d52, d53, d54, d55, d56, d57, d58, d59, d60, d61, d62, d63 = dg
                    cur_d = dg[p]
                    if relocations < stop_scan and relocations > 8 and relocations % path_scan_mod == 0:
                        while cur_d > 1:
                            p = paths[p](cur_d)
                            cur_d -= 1
                            if not sensed[p]:
                                sense_cell(p, relocations)
                                d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23, d24, d25, d26, d27, d28, d29, d30, d31, d32, d33, d34, d35, d36, d37, d38, d39, d40, d41, d42, d43, d44, d45, d46, d47, d48, d49, d50, d51, d52, d53, d54, d55, d56, d57, d58, d59, d60, d61, d62, d63 = dg
                                cur_d = dg[p]
                            elif relocations >= next_scan[p]:
                                if scan_cell_walls(p, relocations, walls, linked, masks, paths, dispatch, in_d, in_d_list, sensed, frontier, in_frontier, D, next_scan, scan_gap, prof_thresh):
                                    d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23, d24, d25, d26, d27, d28, d29, d30, d31, d32, d33, d34, d35, d36, d37, d38, d39, d40, d41, d42, d43, d44, d45, d46, d47, d48, d49, d50, d51, d52, d53, d54, d55, d56, d57, d58, d59, d60, d61, d62, d63 = dg
                                    cur_d = dg[p]
                        if cur_d == 1:
                            move(delta_dir[goal - p])
                            p = goal
                        if not sensed[p]:
                            sense_cell(p, relocations)
                    else:
                        for cur_d in range(cur_d, 0, -1):
                            p = paths[p](cur_d)
                            if not sensed[p]:
                                sense_cell(p, relocations)
                                d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23, d24, d25, d26, d27, d28, d29, d30, d31, d32, d33, d34, d35, d36, d37, d38, d39, d40, d41, d42, d43, d44, d45, d46, d47, d48, d49, d50, d51, d52, d53, d54, d55, d56, d57, d58, d59, d60, d61, d62, d63 = dg
                                if dg[p] < cur_d - 1:
                                    break
                else:
                    dp = D[p]
                    best_f = -1
                    best_score = 99999
                    new_frontier = []
                    for f in frontier:
                        if not sensed[f]:
                            new_frontier.append(f)
                            dx = cx[f] - gx
                            if dx < 0:
                                dx = -dx
                            dy = cy[f] - gy
                            if dy < 0:
                                dy = -dy
                            sc = dp[f] + dx + dy
                            if sc < best_score:
                                best_score = sc
                                best_f = f
                    frontier = new_frontier

                    df = D[best_f]
                    d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23, d24, d25, d26, d27, d28, d29, d30, d31, d32, d33, d34, d35, d36, d37, d38, d39, d40, d41, d42, d43, d44, d45, d46, d47, d48, d49, d50, d51, d52, d53, d54, d55, d56, d57, d58, d59, d60, d61, d62, d63 = df
                    for cur_d in range(df[p], 0, -1):
                        p = paths[p](cur_d)
                        if not sensed[p]:
                            sense_cell(p, relocations)
                            d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23, d24, d25, d26, d27, d28, d29, d30, d31, d32, d33, d34, d35, d36, d37, d38, d39, d40, d41, d42, d43, d44, d45, d46, d47, d48, d49, d50, d51, d52, d53, d54, d55, d56, d57, d58, d59, d60, d61, d62, d63 = df
                            if in_d[goal] or df[p] < cur_d - 1:
                                break

            if not sensed[p]:
                sense_cell(p, relocations)

        if relocations < REUSE_LIMIT:
            use_item(substance, cost)
        else:
            harvest()


if __name__ == "__main__":
    lb_maze_single()
