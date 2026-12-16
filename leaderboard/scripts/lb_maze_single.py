from __builtins__ import *
# 完整轮时间：1:53.721（原版 C# 游戏随机 160 轮均值，2026-12-16；固定种子 1–60 配对 59/60 胜，均省 4.209 秒）。

TARGET_GOLD = 616448
REUSE_LIMIT = 300
DIRS = [North, East, South, West]
DIR_IDX = {North: 0, East: 1, South: 2, West: 3}
BACK = [2, 3, 0, 1]
WEIGHTS = [1, 2, 4, 8]
MULT = 2 ** (num_unlocked(Unlocks.Mazes) - 1)
SCAN_GAP = 5
MOD1_UNTIL = 0
MOD2_UNTIL = 255
EP_UNTIL = 260

GRID = [(8, 1, -1, -1), (9, 2, -1, 0), (10, 3, -1, 1), (11, 4, -1, 2), (12, 5, -1, 3), (13, 6, -1, 4), (14, 7, -1, 5), (15, -1, -1, 6), (16, 9, 0, -1), (17, 10, 1, 8), (18, 11, 2, 9), (19, 12, 3, 10), (20, 13, 4, 11), (21, 14, 5, 12), (22, 15, 6, 13), (23, -1, 7, 14), (24, 17, 8, -1), (25, 18, 9, 16), (26, 19, 10, 17), (27, 20, 11, 18), (28, 21, 12, 19), (29, 22, 13, 20), (30, 23, 14, 21), (31, -1, 15, 22), (32, 25, 16, -1), (33, 26, 17, 24), (34, 27, 18, 25), (35, 28, 19, 26), (36, 29, 20, 27), (37, 30, 21, 28), (38, 31, 22, 29), (39, -1, 23, 30), (40, 33, 24, -1), (41, 34, 25, 32), (42, 35, 26, 33), (43, 36, 27, 34), (44, 37, 28, 35), (45, 38, 29, 36), (46, 39, 30, 37), (47, -1, 31, 38), (48, 41, 32, -1), (49, 42, 33, 40), (50, 43, 34, 41), (51, 44, 35, 42), (52, 45, 36, 43), (53, 46, 37, 44), (54, 47, 38, 45), (55, -1, 39, 46), (56, 49, 40, -1), (57, 50, 41, 48), (58, 51, 42, 49), (59, 52, 43, 50), (60, 53, 44, 51), (61, 54, 45, 52), (62, 55, 46, 53), (63, -1, 47, 54), (-1, 57, 48, -1), (-1, 58, 49, 56), (-1, 59, 50, 57), (-1, 60, 51, 58), (-1, 61, 52, 59), (-1, 62, 53, 60), (-1, 63, 54, 61), (-1, -1, 55, 62)]

def lb_maze_single():
    cost = 8 * MULT
    plant(Entities.Bush)
    use_item(Items.Weird_Substance, cost)
    solve_zt_astar(cost)

v0 = True
v1 = True
v2 = True
v3 = True
v4 = True
v5 = True
v6 = True
v7 = True
v8 = True
v9 = True
v10 = True
v11 = True
v12 = True
v13 = True
v14 = True
v15 = True
v16 = True
v17 = True
v18 = True
v19 = True
v20 = True
v21 = True
v22 = True
v23 = True
v24 = True
v25 = True
v26 = True
v27 = True
v28 = True
v29 = True
v30 = True
v31 = True
v32 = True
v33 = True
v34 = True
v35 = True
v36 = True
v37 = True
v38 = True
v39 = True
v40 = True
v41 = True
v42 = True
v43 = True
v44 = True
v45 = True
v46 = True
v47 = True
v48 = True
v49 = True
v50 = True
v51 = True
v52 = True
v53 = True
v54 = True
v55 = True
v56 = True
v57 = True
v58 = True
v59 = True
v60 = True
v61 = True
v62 = True
v63 = True
p0 = None
p1 = None
p2 = None
p3 = None
p4 = None
p5 = None
p6 = None
p7 = None
p8 = None
p9 = None
p10 = None
p11 = None
p12 = None
p13 = None
p14 = None
p15 = None
p16 = None
p17 = None
p18 = None
p19 = None
p20 = None
p21 = None
p22 = None
p23 = None
p24 = None
p25 = None
p26 = None
p27 = None
p28 = None
p29 = None
p30 = None
p31 = None
p32 = None
p33 = None
p34 = None
p35 = None
p36 = None
p37 = None
p38 = None
p39 = None
p40 = None
p41 = None
p42 = None
p43 = None
p44 = None
p45 = None
p46 = None
p47 = None
p48 = None
p49 = None
p50 = None
p51 = None
p52 = None
p53 = None
p54 = None
p55 = None
p56 = None
p57 = None
p58 = None
p59 = None
p60 = None
p61 = None
p62 = None
p63 = None
x0 = None
x1 = None
x2 = None
x3 = None
x4 = None
x5 = None
x6 = None
x7 = None
x8 = None
x9 = None
x10 = None
x11 = None
x12 = None
x13 = None
x14 = None
x15 = None
x16 = None
x17 = None
x18 = None
x19 = None
x20 = None
x21 = None
x22 = None
x23 = None
x24 = None
x25 = None
x26 = None
x27 = None
x28 = None
x29 = None
x30 = None
x31 = None
x32 = None
x33 = None
x34 = None
x35 = None
x36 = None
x37 = None
x38 = None
x39 = None
x40 = None
x41 = None
x42 = None
x43 = None
x44 = None
x45 = None
x46 = None
x47 = None
x48 = None
x49 = None
x50 = None
x51 = None
x52 = None
x53 = None
x54 = None
x55 = None
x56 = None
x57 = None
x58 = None
x59 = None
x60 = None
x61 = None
x62 = None
x63 = None
ny0 = None
ny1 = None
ny2 = None
ny3 = None
ny4 = None
ny5 = None
ny6 = None
sy1 = None
sy2 = None
sy3 = None
sy4 = None
sy5 = None
sy6 = None
sy7 = None
ex0 = None
ex1 = None
ex2 = None
ex3 = None
ex4 = None
ex5 = None
ex6 = None
wx1 = None
wx2 = None
wx3 = None
wx4 = None
wx5 = None
wx6 = None
wx7 = None
q0 = []
q1 = []
found = False
target = -1
pos = 0
goal = 0
reloc = 0
next_reloc = 8
scan_on = False
saved_x = None
known_cnt = 1
sensed_cnt = 0
scanner = None
masks = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
known = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
sensed = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
in_fr = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
next_scan = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1]
frontier = []
walls_dir = []
linked = []

def stop_bfs():
    global found
    found = True

def hit_goal():
    global pos
    pos = goal

def noop_exp():
    return

def bxy_0(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a1
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a0
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a1
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a0
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_1(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a1
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a0
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_2(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a1
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a0
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_3(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a1
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a0
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_4(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a1
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a0
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_5(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a1
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a0
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a0
    wx7 = a0
def bxy_6(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a1
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a0
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a0
def bxy_7(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a1
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a0
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a0
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a1
def bxy_8(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a1
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a0
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_9(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_10(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_11(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_12(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_13(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a0
    wx7 = a0
def bxy_14(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a0
def bxy_15(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a1
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a0
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a0
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a1
def bxy_16(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a1
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a0
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_17(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_18(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_19(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_20(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_21(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a0
    wx7 = a0
def bxy_22(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a0
def bxy_23(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a1
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a0
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a0
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a1
def bxy_24(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a1
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a0
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_25(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_26(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_27(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_28(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_29(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a0
    wx7 = a0
def bxy_30(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a0
def bxy_31(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a1
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a0
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a0
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a1
def bxy_32(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a1
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a0
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_33(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_34(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_35(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_36(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_37(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a0
    wx7 = a0
def bxy_38(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a0
def bxy_39(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a1
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a0
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a0
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a1
def bxy_40(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a0
    sy7 = a0
    ex0 = a1
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a0
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_41(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_42(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_43(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_44(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_45(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a0
    wx7 = a0
def bxy_46(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a0
def bxy_47(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a1
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a0
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a0
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a1
def bxy_48(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a0
    ex0 = a1
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a0
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_49(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a0
    ex0 = a0
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_50(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_51(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_52(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_53(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a0
    wx7 = a0
def bxy_54(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a0
def bxy_55(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a1
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a0
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a0
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a1
def bxy_56(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a0
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a1
    ex0 = a1
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a0
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_57(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a0
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a1
    ex0 = a0
    ex1 = a1
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a0
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_58(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a0
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a1
    ex0 = a0
    ex1 = a0
    ex2 = a1
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a0
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_59(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a0
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a1
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a1
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a0
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_60(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a0
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a1
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a1
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a0
    wx6 = a0
    wx7 = a0
def bxy_61(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a0
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a1
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a1
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a0
    wx7 = a0
def bxy_62(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a0
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a1
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a1
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a0
def bxy_63(a0, a1):
    global ny0
    global ny1
    global ny2
    global ny3
    global ny4
    global ny5
    global ny6
    global sy1
    global sy2
    global sy3
    global sy4
    global sy5
    global sy6
    global sy7
    global ex0
    global ex1
    global ex2
    global ex3
    global ex4
    global ex5
    global ex6
    global wx1
    global wx2
    global wx3
    global wx4
    global wx5
    global wx6
    global wx7
    ny0 = a0
    ny1 = a0
    ny2 = a0
    ny3 = a0
    ny4 = a0
    ny5 = a0
    ny6 = a0
    sy1 = a1
    sy2 = a1
    sy3 = a1
    sy4 = a1
    sy5 = a1
    sy6 = a1
    sy7 = a1
    ex0 = a0
    ex1 = a0
    ex2 = a0
    ex3 = a0
    ex4 = a0
    ex5 = a0
    ex6 = a0
    wx1 = a1
    wx2 = a1
    wx3 = a1
    wx4 = a1
    wx5 = a1
    wx6 = a1
    wx7 = a1
BIND_XY = [bxy_0, bxy_1, bxy_2, bxy_3, bxy_4, bxy_5, bxy_6, bxy_7, bxy_8, bxy_9, bxy_10, bxy_11, bxy_12, bxy_13, bxy_14, bxy_15, bxy_16, bxy_17, bxy_18, bxy_19, bxy_20, bxy_21, bxy_22, bxy_23, bxy_24, bxy_25, bxy_26, bxy_27, bxy_28, bxy_29, bxy_30, bxy_31, bxy_32, bxy_33, bxy_34, bxy_35, bxy_36, bxy_37, bxy_38, bxy_39, bxy_40, bxy_41, bxy_42, bxy_43, bxy_44, bxy_45, bxy_46, bxy_47, bxy_48, bxy_49, bxy_50, bxy_51, bxy_52, bxy_53, bxy_54, bxy_55, bxy_56, bxy_57, bxy_58, bxy_59, bxy_60, bxy_61, bxy_62, bxy_63]

def hf_0():
    global found
    global target
    found = True
    target = 0
def hf_1():
    global found
    global target
    found = True
    target = 1
def hf_2():
    global found
    global target
    found = True
    target = 2
def hf_3():
    global found
    global target
    found = True
    target = 3
def hf_4():
    global found
    global target
    found = True
    target = 4
def hf_5():
    global found
    global target
    found = True
    target = 5
def hf_6():
    global found
    global target
    found = True
    target = 6
def hf_7():
    global found
    global target
    found = True
    target = 7
def hf_8():
    global found
    global target
    found = True
    target = 8
def hf_9():
    global found
    global target
    found = True
    target = 9
def hf_10():
    global found
    global target
    found = True
    target = 10
def hf_11():
    global found
    global target
    found = True
    target = 11
def hf_12():
    global found
    global target
    found = True
    target = 12
def hf_13():
    global found
    global target
    found = True
    target = 13
def hf_14():
    global found
    global target
    found = True
    target = 14
def hf_15():
    global found
    global target
    found = True
    target = 15
def hf_16():
    global found
    global target
    found = True
    target = 16
def hf_17():
    global found
    global target
    found = True
    target = 17
def hf_18():
    global found
    global target
    found = True
    target = 18
def hf_19():
    global found
    global target
    found = True
    target = 19
def hf_20():
    global found
    global target
    found = True
    target = 20
def hf_21():
    global found
    global target
    found = True
    target = 21
def hf_22():
    global found
    global target
    found = True
    target = 22
def hf_23():
    global found
    global target
    found = True
    target = 23
def hf_24():
    global found
    global target
    found = True
    target = 24
def hf_25():
    global found
    global target
    found = True
    target = 25
def hf_26():
    global found
    global target
    found = True
    target = 26
def hf_27():
    global found
    global target
    found = True
    target = 27
def hf_28():
    global found
    global target
    found = True
    target = 28
def hf_29():
    global found
    global target
    found = True
    target = 29
def hf_30():
    global found
    global target
    found = True
    target = 30
def hf_31():
    global found
    global target
    found = True
    target = 31
def hf_32():
    global found
    global target
    found = True
    target = 32
def hf_33():
    global found
    global target
    found = True
    target = 33
def hf_34():
    global found
    global target
    found = True
    target = 34
def hf_35():
    global found
    global target
    found = True
    target = 35
def hf_36():
    global found
    global target
    found = True
    target = 36
def hf_37():
    global found
    global target
    found = True
    target = 37
def hf_38():
    global found
    global target
    found = True
    target = 38
def hf_39():
    global found
    global target
    found = True
    target = 39
def hf_40():
    global found
    global target
    found = True
    target = 40
def hf_41():
    global found
    global target
    found = True
    target = 41
def hf_42():
    global found
    global target
    found = True
    target = 42
def hf_43():
    global found
    global target
    found = True
    target = 43
def hf_44():
    global found
    global target
    found = True
    target = 44
def hf_45():
    global found
    global target
    found = True
    target = 45
def hf_46():
    global found
    global target
    found = True
    target = 46
def hf_47():
    global found
    global target
    found = True
    target = 47
def hf_48():
    global found
    global target
    found = True
    target = 48
def hf_49():
    global found
    global target
    found = True
    target = 49
def hf_50():
    global found
    global target
    found = True
    target = 50
def hf_51():
    global found
    global target
    found = True
    target = 51
def hf_52():
    global found
    global target
    found = True
    target = 52
def hf_53():
    global found
    global target
    found = True
    target = 53
def hf_54():
    global found
    global target
    found = True
    target = 54
def hf_55():
    global found
    global target
    found = True
    target = 55
def hf_56():
    global found
    global target
    found = True
    target = 56
def hf_57():
    global found
    global target
    found = True
    target = 57
def hf_58():
    global found
    global target
    found = True
    target = 58
def hf_59():
    global found
    global target
    found = True
    target = 59
def hf_60():
    global found
    global target
    found = True
    target = 60
def hf_61():
    global found
    global target
    found = True
    target = 61
def hf_62():
    global found
    global target
    found = True
    target = 62
def hf_63():
    global found
    global target
    found = True
    target = 63
HF_TBL = [hf_0, hf_1, hf_2, hf_3, hf_4, hf_5, hf_6, hf_7, hf_8, hf_9, hf_10, hf_11, hf_12, hf_13, hf_14, hf_15, hf_16, hf_17, hf_18, hf_19, hf_20, hf_21, hf_22, hf_23, hf_24, hf_25, hf_26, hf_27, hf_28, hf_29, hf_30, hf_31, hf_32, hf_33, hf_34, hf_35, hf_36, hf_37, hf_38, hf_39, hf_40, hf_41, hf_42, hf_43, hf_44, hf_45, hf_46, hf_47, hf_48, hf_49, hf_50, hf_51, hf_52, hf_53, hf_54, hf_55, hf_56, hf_57, hf_58, hf_59, hf_60, hf_61, hf_62, hf_63]

def reset_v():
    global v0
    global v1
    global v2
    global v3
    global v4
    global v5
    global v6
    global v7
    global v8
    global v9
    global v10
    global v11
    global v12
    global v13
    global v14
    global v15
    global v16
    global v17
    global v18
    global v19
    global v20
    global v21
    global v22
    global v23
    global v24
    global v25
    global v26
    global v27
    global v28
    global v29
    global v30
    global v31
    global v32
    global v33
    global v34
    global v35
    global v36
    global v37
    global v38
    global v39
    global v40
    global v41
    global v42
    global v43
    global v44
    global v45
    global v46
    global v47
    global v48
    global v49
    global v50
    global v51
    global v52
    global v53
    global v54
    global v55
    global v56
    global v57
    global v58
    global v59
    global v60
    global v61
    global v62
    global v63
    v0 = True
    v1 = True
    v2 = True
    v3 = True
    v4 = True
    v5 = True
    v6 = True
    v7 = True
    v8 = True
    v9 = True
    v10 = True
    v11 = True
    v12 = True
    v13 = True
    v14 = True
    v15 = True
    v16 = True
    v17 = True
    v18 = True
    v19 = True
    v20 = True
    v21 = True
    v22 = True
    v23 = True
    v24 = True
    v25 = True
    v26 = True
    v27 = True
    v28 = True
    v29 = True
    v30 = True
    v31 = True
    v32 = True
    v33 = True
    v34 = True
    v35 = True
    v36 = True
    v37 = True
    v38 = True
    v39 = True
    v40 = True
    v41 = True
    v42 = True
    v43 = True
    v44 = True
    v45 = True
    v46 = True
    v47 = True
    v48 = True
    v49 = True
    v50 = True
    v51 = True
    v52 = True
    v53 = True
    v54 = True
    v55 = True
    v56 = True
    v57 = True
    v58 = True
    v59 = True
    v60 = True
    v61 = True
    v62 = True
    v63 = True

def s_0_8():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[8]:
            if scanner(8):
                pos = 8
                return
    p8()
def s_0_1():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[1]:
            if scanner(1):
                pos = 1
                return
    p1()
def s_1_9():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[9]:
            if scanner(9):
                pos = 9
                return
    p9()
def s_1_2():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[2]:
            if scanner(2):
                pos = 2
                return
    p2()
def s_1_0():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[0]:
            if scanner(0):
                pos = 0
                return
    p0()
def s_2_10():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[10]:
            if scanner(10):
                pos = 10
                return
    p10()
def s_2_3():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[3]:
            if scanner(3):
                pos = 3
                return
    p3()
def s_2_1():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[1]:
            if scanner(1):
                pos = 1
                return
    p1()
def s_3_11():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[11]:
            if scanner(11):
                pos = 11
                return
    p11()
def s_3_4():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[4]:
            if scanner(4):
                pos = 4
                return
    p4()
def s_3_2():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[2]:
            if scanner(2):
                pos = 2
                return
    p2()
def s_4_12():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[12]:
            if scanner(12):
                pos = 12
                return
    p12()
def s_4_5():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[5]:
            if scanner(5):
                pos = 5
                return
    p5()
def s_4_3():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[3]:
            if scanner(3):
                pos = 3
                return
    p3()
def s_5_13():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[13]:
            if scanner(13):
                pos = 13
                return
    p13()
def s_5_6():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[6]:
            if scanner(6):
                pos = 6
                return
    p6()
def s_5_4():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[4]:
            if scanner(4):
                pos = 4
                return
    p4()
def s_6_14():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[14]:
            if scanner(14):
                pos = 14
                return
    p14()
def s_6_7():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[7]:
            if scanner(7):
                pos = 7
                return
    p7()
def s_6_5():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[5]:
            if scanner(5):
                pos = 5
                return
    p5()
def s_7_15():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[15]:
            if scanner(15):
                pos = 15
                return
    p15()
def s_7_6():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[6]:
            if scanner(6):
                pos = 6
                return
    p6()
def s_8_16():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[16]:
            if scanner(16):
                pos = 16
                return
    p16()
def s_8_9():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[9]:
            if scanner(9):
                pos = 9
                return
    p9()
def s_8_0():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[0]:
            if scanner(0):
                pos = 0
                return
    p0()
def s_9_17():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[17]:
            if scanner(17):
                pos = 17
                return
    p17()
def s_9_10():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[10]:
            if scanner(10):
                pos = 10
                return
    p10()
def s_9_1():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[1]:
            if scanner(1):
                pos = 1
                return
    p1()
def s_9_8():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[8]:
            if scanner(8):
                pos = 8
                return
    p8()
def s_10_18():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[18]:
            if scanner(18):
                pos = 18
                return
    p18()
def s_10_11():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[11]:
            if scanner(11):
                pos = 11
                return
    p11()
def s_10_2():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[2]:
            if scanner(2):
                pos = 2
                return
    p2()
def s_10_9():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[9]:
            if scanner(9):
                pos = 9
                return
    p9()
def s_11_19():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[19]:
            if scanner(19):
                pos = 19
                return
    p19()
def s_11_12():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[12]:
            if scanner(12):
                pos = 12
                return
    p12()
def s_11_3():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[3]:
            if scanner(3):
                pos = 3
                return
    p3()
def s_11_10():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[10]:
            if scanner(10):
                pos = 10
                return
    p10()
def s_12_20():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[20]:
            if scanner(20):
                pos = 20
                return
    p20()
def s_12_13():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[13]:
            if scanner(13):
                pos = 13
                return
    p13()
def s_12_4():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[4]:
            if scanner(4):
                pos = 4
                return
    p4()
def s_12_11():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[11]:
            if scanner(11):
                pos = 11
                return
    p11()
def s_13_21():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[21]:
            if scanner(21):
                pos = 21
                return
    p21()
def s_13_14():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[14]:
            if scanner(14):
                pos = 14
                return
    p14()
def s_13_5():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[5]:
            if scanner(5):
                pos = 5
                return
    p5()
def s_13_12():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[12]:
            if scanner(12):
                pos = 12
                return
    p12()
def s_14_22():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[22]:
            if scanner(22):
                pos = 22
                return
    p22()
def s_14_15():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[15]:
            if scanner(15):
                pos = 15
                return
    p15()
def s_14_6():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[6]:
            if scanner(6):
                pos = 6
                return
    p6()
def s_14_13():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[13]:
            if scanner(13):
                pos = 13
                return
    p13()
def s_15_23():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[23]:
            if scanner(23):
                pos = 23
                return
    p23()
def s_15_7():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[7]:
            if scanner(7):
                pos = 7
                return
    p7()
def s_15_14():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[14]:
            if scanner(14):
                pos = 14
                return
    p14()
def s_16_24():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[24]:
            if scanner(24):
                pos = 24
                return
    p24()
def s_16_17():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[17]:
            if scanner(17):
                pos = 17
                return
    p17()
def s_16_8():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[8]:
            if scanner(8):
                pos = 8
                return
    p8()
def s_17_25():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[25]:
            if scanner(25):
                pos = 25
                return
    p25()
def s_17_18():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[18]:
            if scanner(18):
                pos = 18
                return
    p18()
def s_17_9():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[9]:
            if scanner(9):
                pos = 9
                return
    p9()
def s_17_16():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[16]:
            if scanner(16):
                pos = 16
                return
    p16()
def s_18_26():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[26]:
            if scanner(26):
                pos = 26
                return
    p26()
def s_18_19():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[19]:
            if scanner(19):
                pos = 19
                return
    p19()
def s_18_10():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[10]:
            if scanner(10):
                pos = 10
                return
    p10()
def s_18_17():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[17]:
            if scanner(17):
                pos = 17
                return
    p17()
def s_19_27():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[27]:
            if scanner(27):
                pos = 27
                return
    p27()
def s_19_20():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[20]:
            if scanner(20):
                pos = 20
                return
    p20()
def s_19_11():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[11]:
            if scanner(11):
                pos = 11
                return
    p11()
def s_19_18():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[18]:
            if scanner(18):
                pos = 18
                return
    p18()
def s_20_28():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[28]:
            if scanner(28):
                pos = 28
                return
    p28()
def s_20_21():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[21]:
            if scanner(21):
                pos = 21
                return
    p21()
def s_20_12():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[12]:
            if scanner(12):
                pos = 12
                return
    p12()
def s_20_19():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[19]:
            if scanner(19):
                pos = 19
                return
    p19()
def s_21_29():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[29]:
            if scanner(29):
                pos = 29
                return
    p29()
def s_21_22():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[22]:
            if scanner(22):
                pos = 22
                return
    p22()
def s_21_13():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[13]:
            if scanner(13):
                pos = 13
                return
    p13()
def s_21_20():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[20]:
            if scanner(20):
                pos = 20
                return
    p20()
def s_22_30():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[30]:
            if scanner(30):
                pos = 30
                return
    p30()
def s_22_23():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[23]:
            if scanner(23):
                pos = 23
                return
    p23()
def s_22_14():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[14]:
            if scanner(14):
                pos = 14
                return
    p14()
def s_22_21():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[21]:
            if scanner(21):
                pos = 21
                return
    p21()
def s_23_31():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[31]:
            if scanner(31):
                pos = 31
                return
    p31()
def s_23_15():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[15]:
            if scanner(15):
                pos = 15
                return
    p15()
def s_23_22():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[22]:
            if scanner(22):
                pos = 22
                return
    p22()
def s_24_32():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[32]:
            if scanner(32):
                pos = 32
                return
    p32()
def s_24_25():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[25]:
            if scanner(25):
                pos = 25
                return
    p25()
def s_24_16():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[16]:
            if scanner(16):
                pos = 16
                return
    p16()
def s_25_33():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[33]:
            if scanner(33):
                pos = 33
                return
    p33()
def s_25_26():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[26]:
            if scanner(26):
                pos = 26
                return
    p26()
def s_25_17():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[17]:
            if scanner(17):
                pos = 17
                return
    p17()
def s_25_24():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[24]:
            if scanner(24):
                pos = 24
                return
    p24()
def s_26_34():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[34]:
            if scanner(34):
                pos = 34
                return
    p34()
def s_26_27():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[27]:
            if scanner(27):
                pos = 27
                return
    p27()
def s_26_18():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[18]:
            if scanner(18):
                pos = 18
                return
    p18()
def s_26_25():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[25]:
            if scanner(25):
                pos = 25
                return
    p25()
def s_27_35():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[35]:
            if scanner(35):
                pos = 35
                return
    p35()
def s_27_28():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[28]:
            if scanner(28):
                pos = 28
                return
    p28()
def s_27_19():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[19]:
            if scanner(19):
                pos = 19
                return
    p19()
def s_27_26():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[26]:
            if scanner(26):
                pos = 26
                return
    p26()
def s_28_36():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[36]:
            if scanner(36):
                pos = 36
                return
    p36()
def s_28_29():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[29]:
            if scanner(29):
                pos = 29
                return
    p29()
def s_28_20():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[20]:
            if scanner(20):
                pos = 20
                return
    p20()
def s_28_27():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[27]:
            if scanner(27):
                pos = 27
                return
    p27()
def s_29_37():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[37]:
            if scanner(37):
                pos = 37
                return
    p37()
def s_29_30():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[30]:
            if scanner(30):
                pos = 30
                return
    p30()
def s_29_21():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[21]:
            if scanner(21):
                pos = 21
                return
    p21()
def s_29_28():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[28]:
            if scanner(28):
                pos = 28
                return
    p28()
def s_30_38():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[38]:
            if scanner(38):
                pos = 38
                return
    p38()
def s_30_31():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[31]:
            if scanner(31):
                pos = 31
                return
    p31()
def s_30_22():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[22]:
            if scanner(22):
                pos = 22
                return
    p22()
def s_30_29():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[29]:
            if scanner(29):
                pos = 29
                return
    p29()
def s_31_39():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[39]:
            if scanner(39):
                pos = 39
                return
    p39()
def s_31_23():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[23]:
            if scanner(23):
                pos = 23
                return
    p23()
def s_31_30():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[30]:
            if scanner(30):
                pos = 30
                return
    p30()
def s_32_40():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[40]:
            if scanner(40):
                pos = 40
                return
    p40()
def s_32_33():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[33]:
            if scanner(33):
                pos = 33
                return
    p33()
def s_32_24():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[24]:
            if scanner(24):
                pos = 24
                return
    p24()
def s_33_41():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[41]:
            if scanner(41):
                pos = 41
                return
    p41()
def s_33_34():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[34]:
            if scanner(34):
                pos = 34
                return
    p34()
def s_33_25():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[25]:
            if scanner(25):
                pos = 25
                return
    p25()
def s_33_32():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[32]:
            if scanner(32):
                pos = 32
                return
    p32()
def s_34_42():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[42]:
            if scanner(42):
                pos = 42
                return
    p42()
def s_34_35():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[35]:
            if scanner(35):
                pos = 35
                return
    p35()
def s_34_26():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[26]:
            if scanner(26):
                pos = 26
                return
    p26()
def s_34_33():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[33]:
            if scanner(33):
                pos = 33
                return
    p33()
def s_35_43():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[43]:
            if scanner(43):
                pos = 43
                return
    p43()
def s_35_36():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[36]:
            if scanner(36):
                pos = 36
                return
    p36()
def s_35_27():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[27]:
            if scanner(27):
                pos = 27
                return
    p27()
def s_35_34():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[34]:
            if scanner(34):
                pos = 34
                return
    p34()
def s_36_44():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[44]:
            if scanner(44):
                pos = 44
                return
    p44()
def s_36_37():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[37]:
            if scanner(37):
                pos = 37
                return
    p37()
def s_36_28():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[28]:
            if scanner(28):
                pos = 28
                return
    p28()
def s_36_35():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[35]:
            if scanner(35):
                pos = 35
                return
    p35()
def s_37_45():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[45]:
            if scanner(45):
                pos = 45
                return
    p45()
def s_37_38():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[38]:
            if scanner(38):
                pos = 38
                return
    p38()
def s_37_29():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[29]:
            if scanner(29):
                pos = 29
                return
    p29()
def s_37_36():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[36]:
            if scanner(36):
                pos = 36
                return
    p36()
def s_38_46():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[46]:
            if scanner(46):
                pos = 46
                return
    p46()
def s_38_39():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[39]:
            if scanner(39):
                pos = 39
                return
    p39()
def s_38_30():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[30]:
            if scanner(30):
                pos = 30
                return
    p30()
def s_38_37():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[37]:
            if scanner(37):
                pos = 37
                return
    p37()
def s_39_47():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[47]:
            if scanner(47):
                pos = 47
                return
    p47()
def s_39_31():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[31]:
            if scanner(31):
                pos = 31
                return
    p31()
def s_39_38():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[38]:
            if scanner(38):
                pos = 38
                return
    p38()
def s_40_48():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[48]:
            if scanner(48):
                pos = 48
                return
    p48()
def s_40_41():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[41]:
            if scanner(41):
                pos = 41
                return
    p41()
def s_40_32():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[32]:
            if scanner(32):
                pos = 32
                return
    p32()
def s_41_49():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[49]:
            if scanner(49):
                pos = 49
                return
    p49()
def s_41_42():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[42]:
            if scanner(42):
                pos = 42
                return
    p42()
def s_41_33():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[33]:
            if scanner(33):
                pos = 33
                return
    p33()
def s_41_40():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[40]:
            if scanner(40):
                pos = 40
                return
    p40()
def s_42_50():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[50]:
            if scanner(50):
                pos = 50
                return
    p50()
def s_42_43():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[43]:
            if scanner(43):
                pos = 43
                return
    p43()
def s_42_34():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[34]:
            if scanner(34):
                pos = 34
                return
    p34()
def s_42_41():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[41]:
            if scanner(41):
                pos = 41
                return
    p41()
def s_43_51():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[51]:
            if scanner(51):
                pos = 51
                return
    p51()
def s_43_44():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[44]:
            if scanner(44):
                pos = 44
                return
    p44()
def s_43_35():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[35]:
            if scanner(35):
                pos = 35
                return
    p35()
def s_43_42():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[42]:
            if scanner(42):
                pos = 42
                return
    p42()
def s_44_52():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[52]:
            if scanner(52):
                pos = 52
                return
    p52()
def s_44_45():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[45]:
            if scanner(45):
                pos = 45
                return
    p45()
def s_44_36():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[36]:
            if scanner(36):
                pos = 36
                return
    p36()
def s_44_43():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[43]:
            if scanner(43):
                pos = 43
                return
    p43()
def s_45_53():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[53]:
            if scanner(53):
                pos = 53
                return
    p53()
def s_45_46():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[46]:
            if scanner(46):
                pos = 46
                return
    p46()
def s_45_37():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[37]:
            if scanner(37):
                pos = 37
                return
    p37()
def s_45_44():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[44]:
            if scanner(44):
                pos = 44
                return
    p44()
def s_46_54():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[54]:
            if scanner(54):
                pos = 54
                return
    p54()
def s_46_47():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[47]:
            if scanner(47):
                pos = 47
                return
    p47()
def s_46_38():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[38]:
            if scanner(38):
                pos = 38
                return
    p38()
def s_46_45():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[45]:
            if scanner(45):
                pos = 45
                return
    p45()
def s_47_55():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[55]:
            if scanner(55):
                pos = 55
                return
    p55()
def s_47_39():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[39]:
            if scanner(39):
                pos = 39
                return
    p39()
def s_47_46():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[46]:
            if scanner(46):
                pos = 46
                return
    p46()
def s_48_56():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[56]:
            if scanner(56):
                pos = 56
                return
    p56()
def s_48_49():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[49]:
            if scanner(49):
                pos = 49
                return
    p49()
def s_48_40():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[40]:
            if scanner(40):
                pos = 40
                return
    p40()
def s_49_57():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[57]:
            if scanner(57):
                pos = 57
                return
    p57()
def s_49_50():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[50]:
            if scanner(50):
                pos = 50
                return
    p50()
def s_49_41():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[41]:
            if scanner(41):
                pos = 41
                return
    p41()
def s_49_48():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[48]:
            if scanner(48):
                pos = 48
                return
    p48()
def s_50_58():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[58]:
            if scanner(58):
                pos = 58
                return
    p58()
def s_50_51():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[51]:
            if scanner(51):
                pos = 51
                return
    p51()
def s_50_42():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[42]:
            if scanner(42):
                pos = 42
                return
    p42()
def s_50_49():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[49]:
            if scanner(49):
                pos = 49
                return
    p49()
def s_51_59():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[59]:
            if scanner(59):
                pos = 59
                return
    p59()
def s_51_52():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[52]:
            if scanner(52):
                pos = 52
                return
    p52()
def s_51_43():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[43]:
            if scanner(43):
                pos = 43
                return
    p43()
def s_51_50():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[50]:
            if scanner(50):
                pos = 50
                return
    p50()
def s_52_60():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[60]:
            if scanner(60):
                pos = 60
                return
    p60()
def s_52_53():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[53]:
            if scanner(53):
                pos = 53
                return
    p53()
def s_52_44():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[44]:
            if scanner(44):
                pos = 44
                return
    p44()
def s_52_51():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[51]:
            if scanner(51):
                pos = 51
                return
    p51()
def s_53_61():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[61]:
            if scanner(61):
                pos = 61
                return
    p61()
def s_53_54():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[54]:
            if scanner(54):
                pos = 54
                return
    p54()
def s_53_45():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[45]:
            if scanner(45):
                pos = 45
                return
    p45()
def s_53_52():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[52]:
            if scanner(52):
                pos = 52
                return
    p52()
def s_54_62():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[62]:
            if scanner(62):
                pos = 62
                return
    p62()
def s_54_55():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[55]:
            if scanner(55):
                pos = 55
                return
    p55()
def s_54_46():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[46]:
            if scanner(46):
                pos = 46
                return
    p46()
def s_54_53():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[53]:
            if scanner(53):
                pos = 53
                return
    p53()
def s_55_63():
    global pos
    move(North)
    if scan_on:
        if reloc >= next_scan[63]:
            if scanner(63):
                pos = 63
                return
    p63()
def s_55_47():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[47]:
            if scanner(47):
                pos = 47
                return
    p47()
def s_55_54():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[54]:
            if scanner(54):
                pos = 54
                return
    p54()
def s_56_57():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[57]:
            if scanner(57):
                pos = 57
                return
    p57()
def s_56_48():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[48]:
            if scanner(48):
                pos = 48
                return
    p48()
def s_57_58():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[58]:
            if scanner(58):
                pos = 58
                return
    p58()
def s_57_49():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[49]:
            if scanner(49):
                pos = 49
                return
    p49()
def s_57_56():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[56]:
            if scanner(56):
                pos = 56
                return
    p56()
def s_58_59():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[59]:
            if scanner(59):
                pos = 59
                return
    p59()
def s_58_50():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[50]:
            if scanner(50):
                pos = 50
                return
    p50()
def s_58_57():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[57]:
            if scanner(57):
                pos = 57
                return
    p57()
def s_59_60():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[60]:
            if scanner(60):
                pos = 60
                return
    p60()
def s_59_51():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[51]:
            if scanner(51):
                pos = 51
                return
    p51()
def s_59_58():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[58]:
            if scanner(58):
                pos = 58
                return
    p58()
def s_60_61():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[61]:
            if scanner(61):
                pos = 61
                return
    p61()
def s_60_52():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[52]:
            if scanner(52):
                pos = 52
                return
    p52()
def s_60_59():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[59]:
            if scanner(59):
                pos = 59
                return
    p59()
def s_61_62():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[62]:
            if scanner(62):
                pos = 62
                return
    p62()
def s_61_53():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[53]:
            if scanner(53):
                pos = 53
                return
    p53()
def s_61_60():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[60]:
            if scanner(60):
                pos = 60
                return
    p60()
def s_62_63():
    global pos
    move(East)
    if scan_on:
        if reloc >= next_scan[63]:
            if scanner(63):
                pos = 63
                return
    p63()
def s_62_54():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[54]:
            if scanner(54):
                pos = 54
                return
    p54()
def s_62_61():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[61]:
            if scanner(61):
                pos = 61
                return
    p61()
def s_63_55():
    global pos
    move(South)
    if scan_on:
        if reloc >= next_scan[55]:
            if scanner(55):
                pos = 55
                return
    p55()
def s_63_62():
    global pos
    move(West)
    if scan_on:
        if reloc >= next_scan[62]:
            if scanner(62):
                pos = 62
                return
    p62()
REV_STEP = {s_0_8: (8, South), s_0_1: (1, West), s_1_9: (9, South), s_1_2: (2, West), s_1_0: (0, East), s_2_10: (10, South), s_2_3: (3, West), s_2_1: (1, East), s_3_11: (11, South), s_3_4: (4, West), s_3_2: (2, East), s_4_12: (12, South), s_4_5: (5, West), s_4_3: (3, East), s_5_13: (13, South), s_5_6: (6, West), s_5_4: (4, East), s_6_14: (14, South), s_6_7: (7, West), s_6_5: (5, East), s_7_15: (15, South), s_7_6: (6, East), s_8_16: (16, South), s_8_9: (9, West), s_8_0: (0, North), s_9_17: (17, South), s_9_10: (10, West), s_9_1: (1, North), s_9_8: (8, East), s_10_18: (18, South), s_10_11: (11, West), s_10_2: (2, North), s_10_9: (9, East), s_11_19: (19, South), s_11_12: (12, West), s_11_3: (3, North), s_11_10: (10, East), s_12_20: (20, South), s_12_13: (13, West), s_12_4: (4, North), s_12_11: (11, East), s_13_21: (21, South), s_13_14: (14, West), s_13_5: (5, North), s_13_12: (12, East), s_14_22: (22, South), s_14_15: (15, West), s_14_6: (6, North), s_14_13: (13, East), s_15_23: (23, South), s_15_7: (7, North), s_15_14: (14, East), s_16_24: (24, South), s_16_17: (17, West), s_16_8: (8, North), s_17_25: (25, South), s_17_18: (18, West), s_17_9: (9, North), s_17_16: (16, East), s_18_26: (26, South), s_18_19: (19, West), s_18_10: (10, North), s_18_17: (17, East), s_19_27: (27, South), s_19_20: (20, West), s_19_11: (11, North), s_19_18: (18, East), s_20_28: (28, South), s_20_21: (21, West), s_20_12: (12, North), s_20_19: (19, East), s_21_29: (29, South), s_21_22: (22, West), s_21_13: (13, North), s_21_20: (20, East), s_22_30: (30, South), s_22_23: (23, West), s_22_14: (14, North), s_22_21: (21, East), s_23_31: (31, South), s_23_15: (15, North), s_23_22: (22, East), s_24_32: (32, South), s_24_25: (25, West), s_24_16: (16, North), s_25_33: (33, South), s_25_26: (26, West), s_25_17: (17, North), s_25_24: (24, East), s_26_34: (34, South), s_26_27: (27, West), s_26_18: (18, North), s_26_25: (25, East), s_27_35: (35, South), s_27_28: (28, West), s_27_19: (19, North), s_27_26: (26, East), s_28_36: (36, South), s_28_29: (29, West), s_28_20: (20, North), s_28_27: (27, East), s_29_37: (37, South), s_29_30: (30, West), s_29_21: (21, North), s_29_28: (28, East), s_30_38: (38, South), s_30_31: (31, West), s_30_22: (22, North), s_30_29: (29, East), s_31_39: (39, South), s_31_23: (23, North), s_31_30: (30, East), s_32_40: (40, South), s_32_33: (33, West), s_32_24: (24, North), s_33_41: (41, South), s_33_34: (34, West), s_33_25: (25, North), s_33_32: (32, East), s_34_42: (42, South), s_34_35: (35, West), s_34_26: (26, North), s_34_33: (33, East), s_35_43: (43, South), s_35_36: (36, West), s_35_27: (27, North), s_35_34: (34, East), s_36_44: (44, South), s_36_37: (37, West), s_36_28: (28, North), s_36_35: (35, East), s_37_45: (45, South), s_37_38: (38, West), s_37_29: (29, North), s_37_36: (36, East), s_38_46: (46, South), s_38_39: (39, West), s_38_30: (30, North), s_38_37: (37, East), s_39_47: (47, South), s_39_31: (31, North), s_39_38: (38, East), s_40_48: (48, South), s_40_41: (41, West), s_40_32: (32, North), s_41_49: (49, South), s_41_42: (42, West), s_41_33: (33, North), s_41_40: (40, East), s_42_50: (50, South), s_42_43: (43, West), s_42_34: (34, North), s_42_41: (41, East), s_43_51: (51, South), s_43_44: (44, West), s_43_35: (35, North), s_43_42: (42, East), s_44_52: (52, South), s_44_45: (45, West), s_44_36: (36, North), s_44_43: (43, East), s_45_53: (53, South), s_45_46: (46, West), s_45_37: (37, North), s_45_44: (44, East), s_46_54: (54, South), s_46_47: (47, West), s_46_38: (38, North), s_46_45: (45, East), s_47_55: (55, South), s_47_39: (39, North), s_47_46: (46, East), s_48_56: (56, South), s_48_49: (49, West), s_48_40: (40, North), s_49_57: (57, South), s_49_50: (50, West), s_49_41: (41, North), s_49_48: (48, East), s_50_58: (58, South), s_50_51: (51, West), s_50_42: (42, North), s_50_49: (49, East), s_51_59: (59, South), s_51_52: (52, West), s_51_43: (43, North), s_51_50: (50, East), s_52_60: (60, South), s_52_53: (53, West), s_52_44: (44, North), s_52_51: (51, East), s_53_61: (61, South), s_53_54: (54, West), s_53_45: (45, North), s_53_52: (52, East), s_54_62: (62, South), s_54_55: (55, West), s_54_46: (46, North), s_54_53: (53, East), s_55_63: (63, South), s_55_47: (47, North), s_55_54: (54, East), s_56_57: (57, West), s_56_48: (48, North), s_57_58: (58, West), s_57_49: (49, North), s_57_56: (56, East), s_58_59: (59, West), s_58_50: (50, North), s_58_57: (57, East), s_59_60: (60, West), s_59_51: (51, North), s_59_58: (58, East), s_60_61: (61, West), s_60_52: (52, North), s_60_59: (59, East), s_61_62: (62, West), s_61_53: (53, North), s_61_60: (60, East), s_62_63: (63, West), s_62_54: (54, North), s_62_61: (61, East), s_63_55: (55, North), s_63_62: (62, East)}

def e_0_1():
    global v8
    global p8
    if v8:
        v8 = False
        p8 = s_8_0
        ny0(x8)
def e_0_2():
    global v1
    global p1
    if v1:
        v1 = False
        p1 = s_1_0
        ex0(x1)
def e_0_3():
    global v8
    global p8
    global v1
    global p1
    if v8:
        v8 = False
        p8 = s_8_0
        ny0(x8)
    if v1:
        v1 = False
        p1 = s_1_0
        ex0(x1)
def e_1_1():
    global v9
    global p9
    if v9:
        v9 = False
        p9 = s_9_1
        ny0(x9)
def e_1_2():
    global v2
    global p2
    if v2:
        v2 = False
        p2 = s_2_1
        ex1(x2)
def e_1_3():
    global v9
    global p9
    global v2
    global p2
    if v9:
        v9 = False
        p9 = s_9_1
        ny0(x9)
    if v2:
        v2 = False
        p2 = s_2_1
        ex1(x2)
def e_1_8():
    global v0
    global p0
    if v0:
        v0 = False
        p0 = s_0_1
        wx1(x0)
def e_1_9():
    global v9
    global p9
    global v0
    global p0
    if v9:
        v9 = False
        p9 = s_9_1
        ny0(x9)
    if v0:
        v0 = False
        p0 = s_0_1
        wx1(x0)
def e_1_10():
    global v2
    global p2
    global v0
    global p0
    if v2:
        v2 = False
        p2 = s_2_1
        ex1(x2)
    if v0:
        v0 = False
        p0 = s_0_1
        wx1(x0)
def e_1_11():
    global v9
    global p9
    global v2
    global p2
    global v0
    global p0
    if v9:
        v9 = False
        p9 = s_9_1
        ny0(x9)
    if v2:
        v2 = False
        p2 = s_2_1
        ex1(x2)
    if v0:
        v0 = False
        p0 = s_0_1
        wx1(x0)
def e_2_1():
    global v10
    global p10
    if v10:
        v10 = False
        p10 = s_10_2
        ny0(x10)
def e_2_2():
    global v3
    global p3
    if v3:
        v3 = False
        p3 = s_3_2
        ex2(x3)
def e_2_3():
    global v10
    global p10
    global v3
    global p3
    if v10:
        v10 = False
        p10 = s_10_2
        ny0(x10)
    if v3:
        v3 = False
        p3 = s_3_2
        ex2(x3)
def e_2_8():
    global v1
    global p1
    if v1:
        v1 = False
        p1 = s_1_2
        wx2(x1)
def e_2_9():
    global v10
    global p10
    global v1
    global p1
    if v10:
        v10 = False
        p10 = s_10_2
        ny0(x10)
    if v1:
        v1 = False
        p1 = s_1_2
        wx2(x1)
def e_2_10():
    global v3
    global p3
    global v1
    global p1
    if v3:
        v3 = False
        p3 = s_3_2
        ex2(x3)
    if v1:
        v1 = False
        p1 = s_1_2
        wx2(x1)
def e_2_11():
    global v10
    global p10
    global v3
    global p3
    global v1
    global p1
    if v10:
        v10 = False
        p10 = s_10_2
        ny0(x10)
    if v3:
        v3 = False
        p3 = s_3_2
        ex2(x3)
    if v1:
        v1 = False
        p1 = s_1_2
        wx2(x1)
def e_3_1():
    global v11
    global p11
    if v11:
        v11 = False
        p11 = s_11_3
        ny0(x11)
def e_3_2():
    global v4
    global p4
    if v4:
        v4 = False
        p4 = s_4_3
        ex3(x4)
def e_3_3():
    global v11
    global p11
    global v4
    global p4
    if v11:
        v11 = False
        p11 = s_11_3
        ny0(x11)
    if v4:
        v4 = False
        p4 = s_4_3
        ex3(x4)
def e_3_8():
    global v2
    global p2
    if v2:
        v2 = False
        p2 = s_2_3
        wx3(x2)
def e_3_9():
    global v11
    global p11
    global v2
    global p2
    if v11:
        v11 = False
        p11 = s_11_3
        ny0(x11)
    if v2:
        v2 = False
        p2 = s_2_3
        wx3(x2)
def e_3_10():
    global v4
    global p4
    global v2
    global p2
    if v4:
        v4 = False
        p4 = s_4_3
        ex3(x4)
    if v2:
        v2 = False
        p2 = s_2_3
        wx3(x2)
def e_3_11():
    global v11
    global p11
    global v4
    global p4
    global v2
    global p2
    if v11:
        v11 = False
        p11 = s_11_3
        ny0(x11)
    if v4:
        v4 = False
        p4 = s_4_3
        ex3(x4)
    if v2:
        v2 = False
        p2 = s_2_3
        wx3(x2)
def e_4_1():
    global v12
    global p12
    if v12:
        v12 = False
        p12 = s_12_4
        ny0(x12)
def e_4_2():
    global v5
    global p5
    if v5:
        v5 = False
        p5 = s_5_4
        ex4(x5)
def e_4_3():
    global v12
    global p12
    global v5
    global p5
    if v12:
        v12 = False
        p12 = s_12_4
        ny0(x12)
    if v5:
        v5 = False
        p5 = s_5_4
        ex4(x5)
def e_4_8():
    global v3
    global p3
    if v3:
        v3 = False
        p3 = s_3_4
        wx4(x3)
def e_4_9():
    global v12
    global p12
    global v3
    global p3
    if v12:
        v12 = False
        p12 = s_12_4
        ny0(x12)
    if v3:
        v3 = False
        p3 = s_3_4
        wx4(x3)
def e_4_10():
    global v5
    global p5
    global v3
    global p3
    if v5:
        v5 = False
        p5 = s_5_4
        ex4(x5)
    if v3:
        v3 = False
        p3 = s_3_4
        wx4(x3)
def e_4_11():
    global v12
    global p12
    global v5
    global p5
    global v3
    global p3
    if v12:
        v12 = False
        p12 = s_12_4
        ny0(x12)
    if v5:
        v5 = False
        p5 = s_5_4
        ex4(x5)
    if v3:
        v3 = False
        p3 = s_3_4
        wx4(x3)
def e_5_1():
    global v13
    global p13
    if v13:
        v13 = False
        p13 = s_13_5
        ny0(x13)
def e_5_2():
    global v6
    global p6
    if v6:
        v6 = False
        p6 = s_6_5
        ex5(x6)
def e_5_3():
    global v13
    global p13
    global v6
    global p6
    if v13:
        v13 = False
        p13 = s_13_5
        ny0(x13)
    if v6:
        v6 = False
        p6 = s_6_5
        ex5(x6)
def e_5_8():
    global v4
    global p4
    if v4:
        v4 = False
        p4 = s_4_5
        wx5(x4)
def e_5_9():
    global v13
    global p13
    global v4
    global p4
    if v13:
        v13 = False
        p13 = s_13_5
        ny0(x13)
    if v4:
        v4 = False
        p4 = s_4_5
        wx5(x4)
def e_5_10():
    global v6
    global p6
    global v4
    global p4
    if v6:
        v6 = False
        p6 = s_6_5
        ex5(x6)
    if v4:
        v4 = False
        p4 = s_4_5
        wx5(x4)
def e_5_11():
    global v13
    global p13
    global v6
    global p6
    global v4
    global p4
    if v13:
        v13 = False
        p13 = s_13_5
        ny0(x13)
    if v6:
        v6 = False
        p6 = s_6_5
        ex5(x6)
    if v4:
        v4 = False
        p4 = s_4_5
        wx5(x4)
def e_6_1():
    global v14
    global p14
    if v14:
        v14 = False
        p14 = s_14_6
        ny0(x14)
def e_6_2():
    global v7
    global p7
    if v7:
        v7 = False
        p7 = s_7_6
        ex6(x7)
def e_6_3():
    global v14
    global p14
    global v7
    global p7
    if v14:
        v14 = False
        p14 = s_14_6
        ny0(x14)
    if v7:
        v7 = False
        p7 = s_7_6
        ex6(x7)
def e_6_8():
    global v5
    global p5
    if v5:
        v5 = False
        p5 = s_5_6
        wx6(x5)
def e_6_9():
    global v14
    global p14
    global v5
    global p5
    if v14:
        v14 = False
        p14 = s_14_6
        ny0(x14)
    if v5:
        v5 = False
        p5 = s_5_6
        wx6(x5)
def e_6_10():
    global v7
    global p7
    global v5
    global p5
    if v7:
        v7 = False
        p7 = s_7_6
        ex6(x7)
    if v5:
        v5 = False
        p5 = s_5_6
        wx6(x5)
def e_6_11():
    global v14
    global p14
    global v7
    global p7
    global v5
    global p5
    if v14:
        v14 = False
        p14 = s_14_6
        ny0(x14)
    if v7:
        v7 = False
        p7 = s_7_6
        ex6(x7)
    if v5:
        v5 = False
        p5 = s_5_6
        wx6(x5)
def e_7_1():
    global v15
    global p15
    if v15:
        v15 = False
        p15 = s_15_7
        ny0(x15)
def e_7_8():
    global v6
    global p6
    if v6:
        v6 = False
        p6 = s_6_7
        wx7(x6)
def e_7_9():
    global v15
    global p15
    global v6
    global p6
    if v15:
        v15 = False
        p15 = s_15_7
        ny0(x15)
    if v6:
        v6 = False
        p6 = s_6_7
        wx7(x6)
def e_8_1():
    global v16
    global p16
    if v16:
        v16 = False
        p16 = s_16_8
        ny1(x16)
def e_8_2():
    global v9
    global p9
    if v9:
        v9 = False
        p9 = s_9_8
        ex0(x9)
def e_8_3():
    global v16
    global p16
    global v9
    global p9
    if v16:
        v16 = False
        p16 = s_16_8
        ny1(x16)
    if v9:
        v9 = False
        p9 = s_9_8
        ex0(x9)
def e_8_4():
    global v0
    global p0
    if v0:
        v0 = False
        p0 = s_0_8
        sy1(x0)
def e_8_5():
    global v16
    global p16
    global v0
    global p0
    if v16:
        v16 = False
        p16 = s_16_8
        ny1(x16)
    if v0:
        v0 = False
        p0 = s_0_8
        sy1(x0)
def e_8_6():
    global v9
    global p9
    global v0
    global p0
    if v9:
        v9 = False
        p9 = s_9_8
        ex0(x9)
    if v0:
        v0 = False
        p0 = s_0_8
        sy1(x0)
def e_8_7():
    global v16
    global p16
    global v9
    global p9
    global v0
    global p0
    if v16:
        v16 = False
        p16 = s_16_8
        ny1(x16)
    if v9:
        v9 = False
        p9 = s_9_8
        ex0(x9)
    if v0:
        v0 = False
        p0 = s_0_8
        sy1(x0)
def e_9_1():
    global v17
    global p17
    if v17:
        v17 = False
        p17 = s_17_9
        ny1(x17)
def e_9_2():
    global v10
    global p10
    if v10:
        v10 = False
        p10 = s_10_9
        ex1(x10)
def e_9_3():
    global v17
    global p17
    global v10
    global p10
    if v17:
        v17 = False
        p17 = s_17_9
        ny1(x17)
    if v10:
        v10 = False
        p10 = s_10_9
        ex1(x10)
def e_9_4():
    global v1
    global p1
    if v1:
        v1 = False
        p1 = s_1_9
        sy1(x1)
def e_9_5():
    global v17
    global p17
    global v1
    global p1
    if v17:
        v17 = False
        p17 = s_17_9
        ny1(x17)
    if v1:
        v1 = False
        p1 = s_1_9
        sy1(x1)
def e_9_6():
    global v10
    global p10
    global v1
    global p1
    if v10:
        v10 = False
        p10 = s_10_9
        ex1(x10)
    if v1:
        v1 = False
        p1 = s_1_9
        sy1(x1)
def e_9_7():
    global v17
    global p17
    global v10
    global p10
    global v1
    global p1
    if v17:
        v17 = False
        p17 = s_17_9
        ny1(x17)
    if v10:
        v10 = False
        p10 = s_10_9
        ex1(x10)
    if v1:
        v1 = False
        p1 = s_1_9
        sy1(x1)
def e_9_8():
    global v8
    global p8
    if v8:
        v8 = False
        p8 = s_8_9
        wx1(x8)
def e_9_9():
    global v17
    global p17
    global v8
    global p8
    if v17:
        v17 = False
        p17 = s_17_9
        ny1(x17)
    if v8:
        v8 = False
        p8 = s_8_9
        wx1(x8)
def e_9_10():
    global v10
    global p10
    global v8
    global p8
    if v10:
        v10 = False
        p10 = s_10_9
        ex1(x10)
    if v8:
        v8 = False
        p8 = s_8_9
        wx1(x8)
def e_9_11():
    global v17
    global p17
    global v10
    global p10
    global v8
    global p8
    if v17:
        v17 = False
        p17 = s_17_9
        ny1(x17)
    if v10:
        v10 = False
        p10 = s_10_9
        ex1(x10)
    if v8:
        v8 = False
        p8 = s_8_9
        wx1(x8)
def e_9_12():
    global v1
    global p1
    global v8
    global p8
    if v1:
        v1 = False
        p1 = s_1_9
        sy1(x1)
    if v8:
        v8 = False
        p8 = s_8_9
        wx1(x8)
def e_9_13():
    global v17
    global p17
    global v1
    global p1
    global v8
    global p8
    if v17:
        v17 = False
        p17 = s_17_9
        ny1(x17)
    if v1:
        v1 = False
        p1 = s_1_9
        sy1(x1)
    if v8:
        v8 = False
        p8 = s_8_9
        wx1(x8)
def e_9_14():
    global v10
    global p10
    global v1
    global p1
    global v8
    global p8
    if v10:
        v10 = False
        p10 = s_10_9
        ex1(x10)
    if v1:
        v1 = False
        p1 = s_1_9
        sy1(x1)
    if v8:
        v8 = False
        p8 = s_8_9
        wx1(x8)
def e_9_15():
    global v17
    global p17
    global v10
    global p10
    global v1
    global p1
    global v8
    global p8
    if v17:
        v17 = False
        p17 = s_17_9
        ny1(x17)
    if v10:
        v10 = False
        p10 = s_10_9
        ex1(x10)
    if v1:
        v1 = False
        p1 = s_1_9
        sy1(x1)
    if v8:
        v8 = False
        p8 = s_8_9
        wx1(x8)
def e_10_1():
    global v18
    global p18
    if v18:
        v18 = False
        p18 = s_18_10
        ny1(x18)
def e_10_2():
    global v11
    global p11
    if v11:
        v11 = False
        p11 = s_11_10
        ex2(x11)
def e_10_3():
    global v18
    global p18
    global v11
    global p11
    if v18:
        v18 = False
        p18 = s_18_10
        ny1(x18)
    if v11:
        v11 = False
        p11 = s_11_10
        ex2(x11)
def e_10_4():
    global v2
    global p2
    if v2:
        v2 = False
        p2 = s_2_10
        sy1(x2)
def e_10_5():
    global v18
    global p18
    global v2
    global p2
    if v18:
        v18 = False
        p18 = s_18_10
        ny1(x18)
    if v2:
        v2 = False
        p2 = s_2_10
        sy1(x2)
def e_10_6():
    global v11
    global p11
    global v2
    global p2
    if v11:
        v11 = False
        p11 = s_11_10
        ex2(x11)
    if v2:
        v2 = False
        p2 = s_2_10
        sy1(x2)
def e_10_7():
    global v18
    global p18
    global v11
    global p11
    global v2
    global p2
    if v18:
        v18 = False
        p18 = s_18_10
        ny1(x18)
    if v11:
        v11 = False
        p11 = s_11_10
        ex2(x11)
    if v2:
        v2 = False
        p2 = s_2_10
        sy1(x2)
def e_10_8():
    global v9
    global p9
    if v9:
        v9 = False
        p9 = s_9_10
        wx2(x9)
def e_10_9():
    global v18
    global p18
    global v9
    global p9
    if v18:
        v18 = False
        p18 = s_18_10
        ny1(x18)
    if v9:
        v9 = False
        p9 = s_9_10
        wx2(x9)
def e_10_10():
    global v11
    global p11
    global v9
    global p9
    if v11:
        v11 = False
        p11 = s_11_10
        ex2(x11)
    if v9:
        v9 = False
        p9 = s_9_10
        wx2(x9)
def e_10_11():
    global v18
    global p18
    global v11
    global p11
    global v9
    global p9
    if v18:
        v18 = False
        p18 = s_18_10
        ny1(x18)
    if v11:
        v11 = False
        p11 = s_11_10
        ex2(x11)
    if v9:
        v9 = False
        p9 = s_9_10
        wx2(x9)
def e_10_12():
    global v2
    global p2
    global v9
    global p9
    if v2:
        v2 = False
        p2 = s_2_10
        sy1(x2)
    if v9:
        v9 = False
        p9 = s_9_10
        wx2(x9)
def e_10_13():
    global v18
    global p18
    global v2
    global p2
    global v9
    global p9
    if v18:
        v18 = False
        p18 = s_18_10
        ny1(x18)
    if v2:
        v2 = False
        p2 = s_2_10
        sy1(x2)
    if v9:
        v9 = False
        p9 = s_9_10
        wx2(x9)
def e_10_14():
    global v11
    global p11
    global v2
    global p2
    global v9
    global p9
    if v11:
        v11 = False
        p11 = s_11_10
        ex2(x11)
    if v2:
        v2 = False
        p2 = s_2_10
        sy1(x2)
    if v9:
        v9 = False
        p9 = s_9_10
        wx2(x9)
def e_10_15():
    global v18
    global p18
    global v11
    global p11
    global v2
    global p2
    global v9
    global p9
    if v18:
        v18 = False
        p18 = s_18_10
        ny1(x18)
    if v11:
        v11 = False
        p11 = s_11_10
        ex2(x11)
    if v2:
        v2 = False
        p2 = s_2_10
        sy1(x2)
    if v9:
        v9 = False
        p9 = s_9_10
        wx2(x9)
def e_11_1():
    global v19
    global p19
    if v19:
        v19 = False
        p19 = s_19_11
        ny1(x19)
def e_11_2():
    global v12
    global p12
    if v12:
        v12 = False
        p12 = s_12_11
        ex3(x12)
def e_11_3():
    global v19
    global p19
    global v12
    global p12
    if v19:
        v19 = False
        p19 = s_19_11
        ny1(x19)
    if v12:
        v12 = False
        p12 = s_12_11
        ex3(x12)
def e_11_4():
    global v3
    global p3
    if v3:
        v3 = False
        p3 = s_3_11
        sy1(x3)
def e_11_5():
    global v19
    global p19
    global v3
    global p3
    if v19:
        v19 = False
        p19 = s_19_11
        ny1(x19)
    if v3:
        v3 = False
        p3 = s_3_11
        sy1(x3)
def e_11_6():
    global v12
    global p12
    global v3
    global p3
    if v12:
        v12 = False
        p12 = s_12_11
        ex3(x12)
    if v3:
        v3 = False
        p3 = s_3_11
        sy1(x3)
def e_11_7():
    global v19
    global p19
    global v12
    global p12
    global v3
    global p3
    if v19:
        v19 = False
        p19 = s_19_11
        ny1(x19)
    if v12:
        v12 = False
        p12 = s_12_11
        ex3(x12)
    if v3:
        v3 = False
        p3 = s_3_11
        sy1(x3)
def e_11_8():
    global v10
    global p10
    if v10:
        v10 = False
        p10 = s_10_11
        wx3(x10)
def e_11_9():
    global v19
    global p19
    global v10
    global p10
    if v19:
        v19 = False
        p19 = s_19_11
        ny1(x19)
    if v10:
        v10 = False
        p10 = s_10_11
        wx3(x10)
def e_11_10():
    global v12
    global p12
    global v10
    global p10
    if v12:
        v12 = False
        p12 = s_12_11
        ex3(x12)
    if v10:
        v10 = False
        p10 = s_10_11
        wx3(x10)
def e_11_11():
    global v19
    global p19
    global v12
    global p12
    global v10
    global p10
    if v19:
        v19 = False
        p19 = s_19_11
        ny1(x19)
    if v12:
        v12 = False
        p12 = s_12_11
        ex3(x12)
    if v10:
        v10 = False
        p10 = s_10_11
        wx3(x10)
def e_11_12():
    global v3
    global p3
    global v10
    global p10
    if v3:
        v3 = False
        p3 = s_3_11
        sy1(x3)
    if v10:
        v10 = False
        p10 = s_10_11
        wx3(x10)
def e_11_13():
    global v19
    global p19
    global v3
    global p3
    global v10
    global p10
    if v19:
        v19 = False
        p19 = s_19_11
        ny1(x19)
    if v3:
        v3 = False
        p3 = s_3_11
        sy1(x3)
    if v10:
        v10 = False
        p10 = s_10_11
        wx3(x10)
def e_11_14():
    global v12
    global p12
    global v3
    global p3
    global v10
    global p10
    if v12:
        v12 = False
        p12 = s_12_11
        ex3(x12)
    if v3:
        v3 = False
        p3 = s_3_11
        sy1(x3)
    if v10:
        v10 = False
        p10 = s_10_11
        wx3(x10)
def e_11_15():
    global v19
    global p19
    global v12
    global p12
    global v3
    global p3
    global v10
    global p10
    if v19:
        v19 = False
        p19 = s_19_11
        ny1(x19)
    if v12:
        v12 = False
        p12 = s_12_11
        ex3(x12)
    if v3:
        v3 = False
        p3 = s_3_11
        sy1(x3)
    if v10:
        v10 = False
        p10 = s_10_11
        wx3(x10)
def e_12_1():
    global v20
    global p20
    if v20:
        v20 = False
        p20 = s_20_12
        ny1(x20)
def e_12_2():
    global v13
    global p13
    if v13:
        v13 = False
        p13 = s_13_12
        ex4(x13)
def e_12_3():
    global v20
    global p20
    global v13
    global p13
    if v20:
        v20 = False
        p20 = s_20_12
        ny1(x20)
    if v13:
        v13 = False
        p13 = s_13_12
        ex4(x13)
def e_12_4():
    global v4
    global p4
    if v4:
        v4 = False
        p4 = s_4_12
        sy1(x4)
def e_12_5():
    global v20
    global p20
    global v4
    global p4
    if v20:
        v20 = False
        p20 = s_20_12
        ny1(x20)
    if v4:
        v4 = False
        p4 = s_4_12
        sy1(x4)
def e_12_6():
    global v13
    global p13
    global v4
    global p4
    if v13:
        v13 = False
        p13 = s_13_12
        ex4(x13)
    if v4:
        v4 = False
        p4 = s_4_12
        sy1(x4)
def e_12_7():
    global v20
    global p20
    global v13
    global p13
    global v4
    global p4
    if v20:
        v20 = False
        p20 = s_20_12
        ny1(x20)
    if v13:
        v13 = False
        p13 = s_13_12
        ex4(x13)
    if v4:
        v4 = False
        p4 = s_4_12
        sy1(x4)
def e_12_8():
    global v11
    global p11
    if v11:
        v11 = False
        p11 = s_11_12
        wx4(x11)
def e_12_9():
    global v20
    global p20
    global v11
    global p11
    if v20:
        v20 = False
        p20 = s_20_12
        ny1(x20)
    if v11:
        v11 = False
        p11 = s_11_12
        wx4(x11)
def e_12_10():
    global v13
    global p13
    global v11
    global p11
    if v13:
        v13 = False
        p13 = s_13_12
        ex4(x13)
    if v11:
        v11 = False
        p11 = s_11_12
        wx4(x11)
def e_12_11():
    global v20
    global p20
    global v13
    global p13
    global v11
    global p11
    if v20:
        v20 = False
        p20 = s_20_12
        ny1(x20)
    if v13:
        v13 = False
        p13 = s_13_12
        ex4(x13)
    if v11:
        v11 = False
        p11 = s_11_12
        wx4(x11)
def e_12_12():
    global v4
    global p4
    global v11
    global p11
    if v4:
        v4 = False
        p4 = s_4_12
        sy1(x4)
    if v11:
        v11 = False
        p11 = s_11_12
        wx4(x11)
def e_12_13():
    global v20
    global p20
    global v4
    global p4
    global v11
    global p11
    if v20:
        v20 = False
        p20 = s_20_12
        ny1(x20)
    if v4:
        v4 = False
        p4 = s_4_12
        sy1(x4)
    if v11:
        v11 = False
        p11 = s_11_12
        wx4(x11)
def e_12_14():
    global v13
    global p13
    global v4
    global p4
    global v11
    global p11
    if v13:
        v13 = False
        p13 = s_13_12
        ex4(x13)
    if v4:
        v4 = False
        p4 = s_4_12
        sy1(x4)
    if v11:
        v11 = False
        p11 = s_11_12
        wx4(x11)
def e_12_15():
    global v20
    global p20
    global v13
    global p13
    global v4
    global p4
    global v11
    global p11
    if v20:
        v20 = False
        p20 = s_20_12
        ny1(x20)
    if v13:
        v13 = False
        p13 = s_13_12
        ex4(x13)
    if v4:
        v4 = False
        p4 = s_4_12
        sy1(x4)
    if v11:
        v11 = False
        p11 = s_11_12
        wx4(x11)
def e_13_1():
    global v21
    global p21
    if v21:
        v21 = False
        p21 = s_21_13
        ny1(x21)
def e_13_2():
    global v14
    global p14
    if v14:
        v14 = False
        p14 = s_14_13
        ex5(x14)
def e_13_3():
    global v21
    global p21
    global v14
    global p14
    if v21:
        v21 = False
        p21 = s_21_13
        ny1(x21)
    if v14:
        v14 = False
        p14 = s_14_13
        ex5(x14)
def e_13_4():
    global v5
    global p5
    if v5:
        v5 = False
        p5 = s_5_13
        sy1(x5)
def e_13_5():
    global v21
    global p21
    global v5
    global p5
    if v21:
        v21 = False
        p21 = s_21_13
        ny1(x21)
    if v5:
        v5 = False
        p5 = s_5_13
        sy1(x5)
def e_13_6():
    global v14
    global p14
    global v5
    global p5
    if v14:
        v14 = False
        p14 = s_14_13
        ex5(x14)
    if v5:
        v5 = False
        p5 = s_5_13
        sy1(x5)
def e_13_7():
    global v21
    global p21
    global v14
    global p14
    global v5
    global p5
    if v21:
        v21 = False
        p21 = s_21_13
        ny1(x21)
    if v14:
        v14 = False
        p14 = s_14_13
        ex5(x14)
    if v5:
        v5 = False
        p5 = s_5_13
        sy1(x5)
def e_13_8():
    global v12
    global p12
    if v12:
        v12 = False
        p12 = s_12_13
        wx5(x12)
def e_13_9():
    global v21
    global p21
    global v12
    global p12
    if v21:
        v21 = False
        p21 = s_21_13
        ny1(x21)
    if v12:
        v12 = False
        p12 = s_12_13
        wx5(x12)
def e_13_10():
    global v14
    global p14
    global v12
    global p12
    if v14:
        v14 = False
        p14 = s_14_13
        ex5(x14)
    if v12:
        v12 = False
        p12 = s_12_13
        wx5(x12)
def e_13_11():
    global v21
    global p21
    global v14
    global p14
    global v12
    global p12
    if v21:
        v21 = False
        p21 = s_21_13
        ny1(x21)
    if v14:
        v14 = False
        p14 = s_14_13
        ex5(x14)
    if v12:
        v12 = False
        p12 = s_12_13
        wx5(x12)
def e_13_12():
    global v5
    global p5
    global v12
    global p12
    if v5:
        v5 = False
        p5 = s_5_13
        sy1(x5)
    if v12:
        v12 = False
        p12 = s_12_13
        wx5(x12)
def e_13_13():
    global v21
    global p21
    global v5
    global p5
    global v12
    global p12
    if v21:
        v21 = False
        p21 = s_21_13
        ny1(x21)
    if v5:
        v5 = False
        p5 = s_5_13
        sy1(x5)
    if v12:
        v12 = False
        p12 = s_12_13
        wx5(x12)
def e_13_14():
    global v14
    global p14
    global v5
    global p5
    global v12
    global p12
    if v14:
        v14 = False
        p14 = s_14_13
        ex5(x14)
    if v5:
        v5 = False
        p5 = s_5_13
        sy1(x5)
    if v12:
        v12 = False
        p12 = s_12_13
        wx5(x12)
def e_13_15():
    global v21
    global p21
    global v14
    global p14
    global v5
    global p5
    global v12
    global p12
    if v21:
        v21 = False
        p21 = s_21_13
        ny1(x21)
    if v14:
        v14 = False
        p14 = s_14_13
        ex5(x14)
    if v5:
        v5 = False
        p5 = s_5_13
        sy1(x5)
    if v12:
        v12 = False
        p12 = s_12_13
        wx5(x12)
def e_14_1():
    global v22
    global p22
    if v22:
        v22 = False
        p22 = s_22_14
        ny1(x22)
def e_14_2():
    global v15
    global p15
    if v15:
        v15 = False
        p15 = s_15_14
        ex6(x15)
def e_14_3():
    global v22
    global p22
    global v15
    global p15
    if v22:
        v22 = False
        p22 = s_22_14
        ny1(x22)
    if v15:
        v15 = False
        p15 = s_15_14
        ex6(x15)
def e_14_4():
    global v6
    global p6
    if v6:
        v6 = False
        p6 = s_6_14
        sy1(x6)
def e_14_5():
    global v22
    global p22
    global v6
    global p6
    if v22:
        v22 = False
        p22 = s_22_14
        ny1(x22)
    if v6:
        v6 = False
        p6 = s_6_14
        sy1(x6)
def e_14_6():
    global v15
    global p15
    global v6
    global p6
    if v15:
        v15 = False
        p15 = s_15_14
        ex6(x15)
    if v6:
        v6 = False
        p6 = s_6_14
        sy1(x6)
def e_14_7():
    global v22
    global p22
    global v15
    global p15
    global v6
    global p6
    if v22:
        v22 = False
        p22 = s_22_14
        ny1(x22)
    if v15:
        v15 = False
        p15 = s_15_14
        ex6(x15)
    if v6:
        v6 = False
        p6 = s_6_14
        sy1(x6)
def e_14_8():
    global v13
    global p13
    if v13:
        v13 = False
        p13 = s_13_14
        wx6(x13)
def e_14_9():
    global v22
    global p22
    global v13
    global p13
    if v22:
        v22 = False
        p22 = s_22_14
        ny1(x22)
    if v13:
        v13 = False
        p13 = s_13_14
        wx6(x13)
def e_14_10():
    global v15
    global p15
    global v13
    global p13
    if v15:
        v15 = False
        p15 = s_15_14
        ex6(x15)
    if v13:
        v13 = False
        p13 = s_13_14
        wx6(x13)
def e_14_11():
    global v22
    global p22
    global v15
    global p15
    global v13
    global p13
    if v22:
        v22 = False
        p22 = s_22_14
        ny1(x22)
    if v15:
        v15 = False
        p15 = s_15_14
        ex6(x15)
    if v13:
        v13 = False
        p13 = s_13_14
        wx6(x13)
def e_14_12():
    global v6
    global p6
    global v13
    global p13
    if v6:
        v6 = False
        p6 = s_6_14
        sy1(x6)
    if v13:
        v13 = False
        p13 = s_13_14
        wx6(x13)
def e_14_13():
    global v22
    global p22
    global v6
    global p6
    global v13
    global p13
    if v22:
        v22 = False
        p22 = s_22_14
        ny1(x22)
    if v6:
        v6 = False
        p6 = s_6_14
        sy1(x6)
    if v13:
        v13 = False
        p13 = s_13_14
        wx6(x13)
def e_14_14():
    global v15
    global p15
    global v6
    global p6
    global v13
    global p13
    if v15:
        v15 = False
        p15 = s_15_14
        ex6(x15)
    if v6:
        v6 = False
        p6 = s_6_14
        sy1(x6)
    if v13:
        v13 = False
        p13 = s_13_14
        wx6(x13)
def e_14_15():
    global v22
    global p22
    global v15
    global p15
    global v6
    global p6
    global v13
    global p13
    if v22:
        v22 = False
        p22 = s_22_14
        ny1(x22)
    if v15:
        v15 = False
        p15 = s_15_14
        ex6(x15)
    if v6:
        v6 = False
        p6 = s_6_14
        sy1(x6)
    if v13:
        v13 = False
        p13 = s_13_14
        wx6(x13)
def e_15_1():
    global v23
    global p23
    if v23:
        v23 = False
        p23 = s_23_15
        ny1(x23)
def e_15_4():
    global v7
    global p7
    if v7:
        v7 = False
        p7 = s_7_15
        sy1(x7)
def e_15_5():
    global v23
    global p23
    global v7
    global p7
    if v23:
        v23 = False
        p23 = s_23_15
        ny1(x23)
    if v7:
        v7 = False
        p7 = s_7_15
        sy1(x7)
def e_15_8():
    global v14
    global p14
    if v14:
        v14 = False
        p14 = s_14_15
        wx7(x14)
def e_15_9():
    global v23
    global p23
    global v14
    global p14
    if v23:
        v23 = False
        p23 = s_23_15
        ny1(x23)
    if v14:
        v14 = False
        p14 = s_14_15
        wx7(x14)
def e_15_12():
    global v7
    global p7
    global v14
    global p14
    if v7:
        v7 = False
        p7 = s_7_15
        sy1(x7)
    if v14:
        v14 = False
        p14 = s_14_15
        wx7(x14)
def e_15_13():
    global v23
    global p23
    global v7
    global p7
    global v14
    global p14
    if v23:
        v23 = False
        p23 = s_23_15
        ny1(x23)
    if v7:
        v7 = False
        p7 = s_7_15
        sy1(x7)
    if v14:
        v14 = False
        p14 = s_14_15
        wx7(x14)
def e_16_1():
    global v24
    global p24
    if v24:
        v24 = False
        p24 = s_24_16
        ny2(x24)
def e_16_2():
    global v17
    global p17
    if v17:
        v17 = False
        p17 = s_17_16
        ex0(x17)
def e_16_3():
    global v24
    global p24
    global v17
    global p17
    if v24:
        v24 = False
        p24 = s_24_16
        ny2(x24)
    if v17:
        v17 = False
        p17 = s_17_16
        ex0(x17)
def e_16_4():
    global v8
    global p8
    if v8:
        v8 = False
        p8 = s_8_16
        sy2(x8)
def e_16_5():
    global v24
    global p24
    global v8
    global p8
    if v24:
        v24 = False
        p24 = s_24_16
        ny2(x24)
    if v8:
        v8 = False
        p8 = s_8_16
        sy2(x8)
def e_16_6():
    global v17
    global p17
    global v8
    global p8
    if v17:
        v17 = False
        p17 = s_17_16
        ex0(x17)
    if v8:
        v8 = False
        p8 = s_8_16
        sy2(x8)
def e_16_7():
    global v24
    global p24
    global v17
    global p17
    global v8
    global p8
    if v24:
        v24 = False
        p24 = s_24_16
        ny2(x24)
    if v17:
        v17 = False
        p17 = s_17_16
        ex0(x17)
    if v8:
        v8 = False
        p8 = s_8_16
        sy2(x8)
def e_17_1():
    global v25
    global p25
    if v25:
        v25 = False
        p25 = s_25_17
        ny2(x25)
def e_17_2():
    global v18
    global p18
    if v18:
        v18 = False
        p18 = s_18_17
        ex1(x18)
def e_17_3():
    global v25
    global p25
    global v18
    global p18
    if v25:
        v25 = False
        p25 = s_25_17
        ny2(x25)
    if v18:
        v18 = False
        p18 = s_18_17
        ex1(x18)
def e_17_4():
    global v9
    global p9
    if v9:
        v9 = False
        p9 = s_9_17
        sy2(x9)
def e_17_5():
    global v25
    global p25
    global v9
    global p9
    if v25:
        v25 = False
        p25 = s_25_17
        ny2(x25)
    if v9:
        v9 = False
        p9 = s_9_17
        sy2(x9)
def e_17_6():
    global v18
    global p18
    global v9
    global p9
    if v18:
        v18 = False
        p18 = s_18_17
        ex1(x18)
    if v9:
        v9 = False
        p9 = s_9_17
        sy2(x9)
def e_17_7():
    global v25
    global p25
    global v18
    global p18
    global v9
    global p9
    if v25:
        v25 = False
        p25 = s_25_17
        ny2(x25)
    if v18:
        v18 = False
        p18 = s_18_17
        ex1(x18)
    if v9:
        v9 = False
        p9 = s_9_17
        sy2(x9)
def e_17_8():
    global v16
    global p16
    if v16:
        v16 = False
        p16 = s_16_17
        wx1(x16)
def e_17_9():
    global v25
    global p25
    global v16
    global p16
    if v25:
        v25 = False
        p25 = s_25_17
        ny2(x25)
    if v16:
        v16 = False
        p16 = s_16_17
        wx1(x16)
def e_17_10():
    global v18
    global p18
    global v16
    global p16
    if v18:
        v18 = False
        p18 = s_18_17
        ex1(x18)
    if v16:
        v16 = False
        p16 = s_16_17
        wx1(x16)
def e_17_11():
    global v25
    global p25
    global v18
    global p18
    global v16
    global p16
    if v25:
        v25 = False
        p25 = s_25_17
        ny2(x25)
    if v18:
        v18 = False
        p18 = s_18_17
        ex1(x18)
    if v16:
        v16 = False
        p16 = s_16_17
        wx1(x16)
def e_17_12():
    global v9
    global p9
    global v16
    global p16
    if v9:
        v9 = False
        p9 = s_9_17
        sy2(x9)
    if v16:
        v16 = False
        p16 = s_16_17
        wx1(x16)
def e_17_13():
    global v25
    global p25
    global v9
    global p9
    global v16
    global p16
    if v25:
        v25 = False
        p25 = s_25_17
        ny2(x25)
    if v9:
        v9 = False
        p9 = s_9_17
        sy2(x9)
    if v16:
        v16 = False
        p16 = s_16_17
        wx1(x16)
def e_17_14():
    global v18
    global p18
    global v9
    global p9
    global v16
    global p16
    if v18:
        v18 = False
        p18 = s_18_17
        ex1(x18)
    if v9:
        v9 = False
        p9 = s_9_17
        sy2(x9)
    if v16:
        v16 = False
        p16 = s_16_17
        wx1(x16)
def e_17_15():
    global v25
    global p25
    global v18
    global p18
    global v9
    global p9
    global v16
    global p16
    if v25:
        v25 = False
        p25 = s_25_17
        ny2(x25)
    if v18:
        v18 = False
        p18 = s_18_17
        ex1(x18)
    if v9:
        v9 = False
        p9 = s_9_17
        sy2(x9)
    if v16:
        v16 = False
        p16 = s_16_17
        wx1(x16)
def e_18_1():
    global v26
    global p26
    if v26:
        v26 = False
        p26 = s_26_18
        ny2(x26)
def e_18_2():
    global v19
    global p19
    if v19:
        v19 = False
        p19 = s_19_18
        ex2(x19)
def e_18_3():
    global v26
    global p26
    global v19
    global p19
    if v26:
        v26 = False
        p26 = s_26_18
        ny2(x26)
    if v19:
        v19 = False
        p19 = s_19_18
        ex2(x19)
def e_18_4():
    global v10
    global p10
    if v10:
        v10 = False
        p10 = s_10_18
        sy2(x10)
def e_18_5():
    global v26
    global p26
    global v10
    global p10
    if v26:
        v26 = False
        p26 = s_26_18
        ny2(x26)
    if v10:
        v10 = False
        p10 = s_10_18
        sy2(x10)
def e_18_6():
    global v19
    global p19
    global v10
    global p10
    if v19:
        v19 = False
        p19 = s_19_18
        ex2(x19)
    if v10:
        v10 = False
        p10 = s_10_18
        sy2(x10)
def e_18_7():
    global v26
    global p26
    global v19
    global p19
    global v10
    global p10
    if v26:
        v26 = False
        p26 = s_26_18
        ny2(x26)
    if v19:
        v19 = False
        p19 = s_19_18
        ex2(x19)
    if v10:
        v10 = False
        p10 = s_10_18
        sy2(x10)
def e_18_8():
    global v17
    global p17
    if v17:
        v17 = False
        p17 = s_17_18
        wx2(x17)
def e_18_9():
    global v26
    global p26
    global v17
    global p17
    if v26:
        v26 = False
        p26 = s_26_18
        ny2(x26)
    if v17:
        v17 = False
        p17 = s_17_18
        wx2(x17)
def e_18_10():
    global v19
    global p19
    global v17
    global p17
    if v19:
        v19 = False
        p19 = s_19_18
        ex2(x19)
    if v17:
        v17 = False
        p17 = s_17_18
        wx2(x17)
def e_18_11():
    global v26
    global p26
    global v19
    global p19
    global v17
    global p17
    if v26:
        v26 = False
        p26 = s_26_18
        ny2(x26)
    if v19:
        v19 = False
        p19 = s_19_18
        ex2(x19)
    if v17:
        v17 = False
        p17 = s_17_18
        wx2(x17)
def e_18_12():
    global v10
    global p10
    global v17
    global p17
    if v10:
        v10 = False
        p10 = s_10_18
        sy2(x10)
    if v17:
        v17 = False
        p17 = s_17_18
        wx2(x17)
def e_18_13():
    global v26
    global p26
    global v10
    global p10
    global v17
    global p17
    if v26:
        v26 = False
        p26 = s_26_18
        ny2(x26)
    if v10:
        v10 = False
        p10 = s_10_18
        sy2(x10)
    if v17:
        v17 = False
        p17 = s_17_18
        wx2(x17)
def e_18_14():
    global v19
    global p19
    global v10
    global p10
    global v17
    global p17
    if v19:
        v19 = False
        p19 = s_19_18
        ex2(x19)
    if v10:
        v10 = False
        p10 = s_10_18
        sy2(x10)
    if v17:
        v17 = False
        p17 = s_17_18
        wx2(x17)
def e_18_15():
    global v26
    global p26
    global v19
    global p19
    global v10
    global p10
    global v17
    global p17
    if v26:
        v26 = False
        p26 = s_26_18
        ny2(x26)
    if v19:
        v19 = False
        p19 = s_19_18
        ex2(x19)
    if v10:
        v10 = False
        p10 = s_10_18
        sy2(x10)
    if v17:
        v17 = False
        p17 = s_17_18
        wx2(x17)
def e_19_1():
    global v27
    global p27
    if v27:
        v27 = False
        p27 = s_27_19
        ny2(x27)
def e_19_2():
    global v20
    global p20
    if v20:
        v20 = False
        p20 = s_20_19
        ex3(x20)
def e_19_3():
    global v27
    global p27
    global v20
    global p20
    if v27:
        v27 = False
        p27 = s_27_19
        ny2(x27)
    if v20:
        v20 = False
        p20 = s_20_19
        ex3(x20)
def e_19_4():
    global v11
    global p11
    if v11:
        v11 = False
        p11 = s_11_19
        sy2(x11)
def e_19_5():
    global v27
    global p27
    global v11
    global p11
    if v27:
        v27 = False
        p27 = s_27_19
        ny2(x27)
    if v11:
        v11 = False
        p11 = s_11_19
        sy2(x11)
def e_19_6():
    global v20
    global p20
    global v11
    global p11
    if v20:
        v20 = False
        p20 = s_20_19
        ex3(x20)
    if v11:
        v11 = False
        p11 = s_11_19
        sy2(x11)
def e_19_7():
    global v27
    global p27
    global v20
    global p20
    global v11
    global p11
    if v27:
        v27 = False
        p27 = s_27_19
        ny2(x27)
    if v20:
        v20 = False
        p20 = s_20_19
        ex3(x20)
    if v11:
        v11 = False
        p11 = s_11_19
        sy2(x11)
def e_19_8():
    global v18
    global p18
    if v18:
        v18 = False
        p18 = s_18_19
        wx3(x18)
def e_19_9():
    global v27
    global p27
    global v18
    global p18
    if v27:
        v27 = False
        p27 = s_27_19
        ny2(x27)
    if v18:
        v18 = False
        p18 = s_18_19
        wx3(x18)
def e_19_10():
    global v20
    global p20
    global v18
    global p18
    if v20:
        v20 = False
        p20 = s_20_19
        ex3(x20)
    if v18:
        v18 = False
        p18 = s_18_19
        wx3(x18)
def e_19_11():
    global v27
    global p27
    global v20
    global p20
    global v18
    global p18
    if v27:
        v27 = False
        p27 = s_27_19
        ny2(x27)
    if v20:
        v20 = False
        p20 = s_20_19
        ex3(x20)
    if v18:
        v18 = False
        p18 = s_18_19
        wx3(x18)
def e_19_12():
    global v11
    global p11
    global v18
    global p18
    if v11:
        v11 = False
        p11 = s_11_19
        sy2(x11)
    if v18:
        v18 = False
        p18 = s_18_19
        wx3(x18)
def e_19_13():
    global v27
    global p27
    global v11
    global p11
    global v18
    global p18
    if v27:
        v27 = False
        p27 = s_27_19
        ny2(x27)
    if v11:
        v11 = False
        p11 = s_11_19
        sy2(x11)
    if v18:
        v18 = False
        p18 = s_18_19
        wx3(x18)
def e_19_14():
    global v20
    global p20
    global v11
    global p11
    global v18
    global p18
    if v20:
        v20 = False
        p20 = s_20_19
        ex3(x20)
    if v11:
        v11 = False
        p11 = s_11_19
        sy2(x11)
    if v18:
        v18 = False
        p18 = s_18_19
        wx3(x18)
def e_19_15():
    global v27
    global p27
    global v20
    global p20
    global v11
    global p11
    global v18
    global p18
    if v27:
        v27 = False
        p27 = s_27_19
        ny2(x27)
    if v20:
        v20 = False
        p20 = s_20_19
        ex3(x20)
    if v11:
        v11 = False
        p11 = s_11_19
        sy2(x11)
    if v18:
        v18 = False
        p18 = s_18_19
        wx3(x18)
def e_20_1():
    global v28
    global p28
    if v28:
        v28 = False
        p28 = s_28_20
        ny2(x28)
def e_20_2():
    global v21
    global p21
    if v21:
        v21 = False
        p21 = s_21_20
        ex4(x21)
def e_20_3():
    global v28
    global p28
    global v21
    global p21
    if v28:
        v28 = False
        p28 = s_28_20
        ny2(x28)
    if v21:
        v21 = False
        p21 = s_21_20
        ex4(x21)
def e_20_4():
    global v12
    global p12
    if v12:
        v12 = False
        p12 = s_12_20
        sy2(x12)
def e_20_5():
    global v28
    global p28
    global v12
    global p12
    if v28:
        v28 = False
        p28 = s_28_20
        ny2(x28)
    if v12:
        v12 = False
        p12 = s_12_20
        sy2(x12)
def e_20_6():
    global v21
    global p21
    global v12
    global p12
    if v21:
        v21 = False
        p21 = s_21_20
        ex4(x21)
    if v12:
        v12 = False
        p12 = s_12_20
        sy2(x12)
def e_20_7():
    global v28
    global p28
    global v21
    global p21
    global v12
    global p12
    if v28:
        v28 = False
        p28 = s_28_20
        ny2(x28)
    if v21:
        v21 = False
        p21 = s_21_20
        ex4(x21)
    if v12:
        v12 = False
        p12 = s_12_20
        sy2(x12)
def e_20_8():
    global v19
    global p19
    if v19:
        v19 = False
        p19 = s_19_20
        wx4(x19)
def e_20_9():
    global v28
    global p28
    global v19
    global p19
    if v28:
        v28 = False
        p28 = s_28_20
        ny2(x28)
    if v19:
        v19 = False
        p19 = s_19_20
        wx4(x19)
def e_20_10():
    global v21
    global p21
    global v19
    global p19
    if v21:
        v21 = False
        p21 = s_21_20
        ex4(x21)
    if v19:
        v19 = False
        p19 = s_19_20
        wx4(x19)
def e_20_11():
    global v28
    global p28
    global v21
    global p21
    global v19
    global p19
    if v28:
        v28 = False
        p28 = s_28_20
        ny2(x28)
    if v21:
        v21 = False
        p21 = s_21_20
        ex4(x21)
    if v19:
        v19 = False
        p19 = s_19_20
        wx4(x19)
def e_20_12():
    global v12
    global p12
    global v19
    global p19
    if v12:
        v12 = False
        p12 = s_12_20
        sy2(x12)
    if v19:
        v19 = False
        p19 = s_19_20
        wx4(x19)
def e_20_13():
    global v28
    global p28
    global v12
    global p12
    global v19
    global p19
    if v28:
        v28 = False
        p28 = s_28_20
        ny2(x28)
    if v12:
        v12 = False
        p12 = s_12_20
        sy2(x12)
    if v19:
        v19 = False
        p19 = s_19_20
        wx4(x19)
def e_20_14():
    global v21
    global p21
    global v12
    global p12
    global v19
    global p19
    if v21:
        v21 = False
        p21 = s_21_20
        ex4(x21)
    if v12:
        v12 = False
        p12 = s_12_20
        sy2(x12)
    if v19:
        v19 = False
        p19 = s_19_20
        wx4(x19)
def e_20_15():
    global v28
    global p28
    global v21
    global p21
    global v12
    global p12
    global v19
    global p19
    if v28:
        v28 = False
        p28 = s_28_20
        ny2(x28)
    if v21:
        v21 = False
        p21 = s_21_20
        ex4(x21)
    if v12:
        v12 = False
        p12 = s_12_20
        sy2(x12)
    if v19:
        v19 = False
        p19 = s_19_20
        wx4(x19)
def e_21_1():
    global v29
    global p29
    if v29:
        v29 = False
        p29 = s_29_21
        ny2(x29)
def e_21_2():
    global v22
    global p22
    if v22:
        v22 = False
        p22 = s_22_21
        ex5(x22)
def e_21_3():
    global v29
    global p29
    global v22
    global p22
    if v29:
        v29 = False
        p29 = s_29_21
        ny2(x29)
    if v22:
        v22 = False
        p22 = s_22_21
        ex5(x22)
def e_21_4():
    global v13
    global p13
    if v13:
        v13 = False
        p13 = s_13_21
        sy2(x13)
def e_21_5():
    global v29
    global p29
    global v13
    global p13
    if v29:
        v29 = False
        p29 = s_29_21
        ny2(x29)
    if v13:
        v13 = False
        p13 = s_13_21
        sy2(x13)
def e_21_6():
    global v22
    global p22
    global v13
    global p13
    if v22:
        v22 = False
        p22 = s_22_21
        ex5(x22)
    if v13:
        v13 = False
        p13 = s_13_21
        sy2(x13)
def e_21_7():
    global v29
    global p29
    global v22
    global p22
    global v13
    global p13
    if v29:
        v29 = False
        p29 = s_29_21
        ny2(x29)
    if v22:
        v22 = False
        p22 = s_22_21
        ex5(x22)
    if v13:
        v13 = False
        p13 = s_13_21
        sy2(x13)
def e_21_8():
    global v20
    global p20
    if v20:
        v20 = False
        p20 = s_20_21
        wx5(x20)
def e_21_9():
    global v29
    global p29
    global v20
    global p20
    if v29:
        v29 = False
        p29 = s_29_21
        ny2(x29)
    if v20:
        v20 = False
        p20 = s_20_21
        wx5(x20)
def e_21_10():
    global v22
    global p22
    global v20
    global p20
    if v22:
        v22 = False
        p22 = s_22_21
        ex5(x22)
    if v20:
        v20 = False
        p20 = s_20_21
        wx5(x20)
def e_21_11():
    global v29
    global p29
    global v22
    global p22
    global v20
    global p20
    if v29:
        v29 = False
        p29 = s_29_21
        ny2(x29)
    if v22:
        v22 = False
        p22 = s_22_21
        ex5(x22)
    if v20:
        v20 = False
        p20 = s_20_21
        wx5(x20)
def e_21_12():
    global v13
    global p13
    global v20
    global p20
    if v13:
        v13 = False
        p13 = s_13_21
        sy2(x13)
    if v20:
        v20 = False
        p20 = s_20_21
        wx5(x20)
def e_21_13():
    global v29
    global p29
    global v13
    global p13
    global v20
    global p20
    if v29:
        v29 = False
        p29 = s_29_21
        ny2(x29)
    if v13:
        v13 = False
        p13 = s_13_21
        sy2(x13)
    if v20:
        v20 = False
        p20 = s_20_21
        wx5(x20)
def e_21_14():
    global v22
    global p22
    global v13
    global p13
    global v20
    global p20
    if v22:
        v22 = False
        p22 = s_22_21
        ex5(x22)
    if v13:
        v13 = False
        p13 = s_13_21
        sy2(x13)
    if v20:
        v20 = False
        p20 = s_20_21
        wx5(x20)
def e_21_15():
    global v29
    global p29
    global v22
    global p22
    global v13
    global p13
    global v20
    global p20
    if v29:
        v29 = False
        p29 = s_29_21
        ny2(x29)
    if v22:
        v22 = False
        p22 = s_22_21
        ex5(x22)
    if v13:
        v13 = False
        p13 = s_13_21
        sy2(x13)
    if v20:
        v20 = False
        p20 = s_20_21
        wx5(x20)
def e_22_1():
    global v30
    global p30
    if v30:
        v30 = False
        p30 = s_30_22
        ny2(x30)
def e_22_2():
    global v23
    global p23
    if v23:
        v23 = False
        p23 = s_23_22
        ex6(x23)
def e_22_3():
    global v30
    global p30
    global v23
    global p23
    if v30:
        v30 = False
        p30 = s_30_22
        ny2(x30)
    if v23:
        v23 = False
        p23 = s_23_22
        ex6(x23)
def e_22_4():
    global v14
    global p14
    if v14:
        v14 = False
        p14 = s_14_22
        sy2(x14)
def e_22_5():
    global v30
    global p30
    global v14
    global p14
    if v30:
        v30 = False
        p30 = s_30_22
        ny2(x30)
    if v14:
        v14 = False
        p14 = s_14_22
        sy2(x14)
def e_22_6():
    global v23
    global p23
    global v14
    global p14
    if v23:
        v23 = False
        p23 = s_23_22
        ex6(x23)
    if v14:
        v14 = False
        p14 = s_14_22
        sy2(x14)
def e_22_7():
    global v30
    global p30
    global v23
    global p23
    global v14
    global p14
    if v30:
        v30 = False
        p30 = s_30_22
        ny2(x30)
    if v23:
        v23 = False
        p23 = s_23_22
        ex6(x23)
    if v14:
        v14 = False
        p14 = s_14_22
        sy2(x14)
def e_22_8():
    global v21
    global p21
    if v21:
        v21 = False
        p21 = s_21_22
        wx6(x21)
def e_22_9():
    global v30
    global p30
    global v21
    global p21
    if v30:
        v30 = False
        p30 = s_30_22
        ny2(x30)
    if v21:
        v21 = False
        p21 = s_21_22
        wx6(x21)
def e_22_10():
    global v23
    global p23
    global v21
    global p21
    if v23:
        v23 = False
        p23 = s_23_22
        ex6(x23)
    if v21:
        v21 = False
        p21 = s_21_22
        wx6(x21)
def e_22_11():
    global v30
    global p30
    global v23
    global p23
    global v21
    global p21
    if v30:
        v30 = False
        p30 = s_30_22
        ny2(x30)
    if v23:
        v23 = False
        p23 = s_23_22
        ex6(x23)
    if v21:
        v21 = False
        p21 = s_21_22
        wx6(x21)
def e_22_12():
    global v14
    global p14
    global v21
    global p21
    if v14:
        v14 = False
        p14 = s_14_22
        sy2(x14)
    if v21:
        v21 = False
        p21 = s_21_22
        wx6(x21)
def e_22_13():
    global v30
    global p30
    global v14
    global p14
    global v21
    global p21
    if v30:
        v30 = False
        p30 = s_30_22
        ny2(x30)
    if v14:
        v14 = False
        p14 = s_14_22
        sy2(x14)
    if v21:
        v21 = False
        p21 = s_21_22
        wx6(x21)
def e_22_14():
    global v23
    global p23
    global v14
    global p14
    global v21
    global p21
    if v23:
        v23 = False
        p23 = s_23_22
        ex6(x23)
    if v14:
        v14 = False
        p14 = s_14_22
        sy2(x14)
    if v21:
        v21 = False
        p21 = s_21_22
        wx6(x21)
def e_22_15():
    global v30
    global p30
    global v23
    global p23
    global v14
    global p14
    global v21
    global p21
    if v30:
        v30 = False
        p30 = s_30_22
        ny2(x30)
    if v23:
        v23 = False
        p23 = s_23_22
        ex6(x23)
    if v14:
        v14 = False
        p14 = s_14_22
        sy2(x14)
    if v21:
        v21 = False
        p21 = s_21_22
        wx6(x21)
def e_23_1():
    global v31
    global p31
    if v31:
        v31 = False
        p31 = s_31_23
        ny2(x31)
def e_23_4():
    global v15
    global p15
    if v15:
        v15 = False
        p15 = s_15_23
        sy2(x15)
def e_23_5():
    global v31
    global p31
    global v15
    global p15
    if v31:
        v31 = False
        p31 = s_31_23
        ny2(x31)
    if v15:
        v15 = False
        p15 = s_15_23
        sy2(x15)
def e_23_8():
    global v22
    global p22
    if v22:
        v22 = False
        p22 = s_22_23
        wx7(x22)
def e_23_9():
    global v31
    global p31
    global v22
    global p22
    if v31:
        v31 = False
        p31 = s_31_23
        ny2(x31)
    if v22:
        v22 = False
        p22 = s_22_23
        wx7(x22)
def e_23_12():
    global v15
    global p15
    global v22
    global p22
    if v15:
        v15 = False
        p15 = s_15_23
        sy2(x15)
    if v22:
        v22 = False
        p22 = s_22_23
        wx7(x22)
def e_23_13():
    global v31
    global p31
    global v15
    global p15
    global v22
    global p22
    if v31:
        v31 = False
        p31 = s_31_23
        ny2(x31)
    if v15:
        v15 = False
        p15 = s_15_23
        sy2(x15)
    if v22:
        v22 = False
        p22 = s_22_23
        wx7(x22)
def e_24_1():
    global v32
    global p32
    if v32:
        v32 = False
        p32 = s_32_24
        ny3(x32)
def e_24_2():
    global v25
    global p25
    if v25:
        v25 = False
        p25 = s_25_24
        ex0(x25)
def e_24_3():
    global v32
    global p32
    global v25
    global p25
    if v32:
        v32 = False
        p32 = s_32_24
        ny3(x32)
    if v25:
        v25 = False
        p25 = s_25_24
        ex0(x25)
def e_24_4():
    global v16
    global p16
    if v16:
        v16 = False
        p16 = s_16_24
        sy3(x16)
def e_24_5():
    global v32
    global p32
    global v16
    global p16
    if v32:
        v32 = False
        p32 = s_32_24
        ny3(x32)
    if v16:
        v16 = False
        p16 = s_16_24
        sy3(x16)
def e_24_6():
    global v25
    global p25
    global v16
    global p16
    if v25:
        v25 = False
        p25 = s_25_24
        ex0(x25)
    if v16:
        v16 = False
        p16 = s_16_24
        sy3(x16)
def e_24_7():
    global v32
    global p32
    global v25
    global p25
    global v16
    global p16
    if v32:
        v32 = False
        p32 = s_32_24
        ny3(x32)
    if v25:
        v25 = False
        p25 = s_25_24
        ex0(x25)
    if v16:
        v16 = False
        p16 = s_16_24
        sy3(x16)
def e_25_1():
    global v33
    global p33
    if v33:
        v33 = False
        p33 = s_33_25
        ny3(x33)
def e_25_2():
    global v26
    global p26
    if v26:
        v26 = False
        p26 = s_26_25
        ex1(x26)
def e_25_3():
    global v33
    global p33
    global v26
    global p26
    if v33:
        v33 = False
        p33 = s_33_25
        ny3(x33)
    if v26:
        v26 = False
        p26 = s_26_25
        ex1(x26)
def e_25_4():
    global v17
    global p17
    if v17:
        v17 = False
        p17 = s_17_25
        sy3(x17)
def e_25_5():
    global v33
    global p33
    global v17
    global p17
    if v33:
        v33 = False
        p33 = s_33_25
        ny3(x33)
    if v17:
        v17 = False
        p17 = s_17_25
        sy3(x17)
def e_25_6():
    global v26
    global p26
    global v17
    global p17
    if v26:
        v26 = False
        p26 = s_26_25
        ex1(x26)
    if v17:
        v17 = False
        p17 = s_17_25
        sy3(x17)
def e_25_7():
    global v33
    global p33
    global v26
    global p26
    global v17
    global p17
    if v33:
        v33 = False
        p33 = s_33_25
        ny3(x33)
    if v26:
        v26 = False
        p26 = s_26_25
        ex1(x26)
    if v17:
        v17 = False
        p17 = s_17_25
        sy3(x17)
def e_25_8():
    global v24
    global p24
    if v24:
        v24 = False
        p24 = s_24_25
        wx1(x24)
def e_25_9():
    global v33
    global p33
    global v24
    global p24
    if v33:
        v33 = False
        p33 = s_33_25
        ny3(x33)
    if v24:
        v24 = False
        p24 = s_24_25
        wx1(x24)
def e_25_10():
    global v26
    global p26
    global v24
    global p24
    if v26:
        v26 = False
        p26 = s_26_25
        ex1(x26)
    if v24:
        v24 = False
        p24 = s_24_25
        wx1(x24)
def e_25_11():
    global v33
    global p33
    global v26
    global p26
    global v24
    global p24
    if v33:
        v33 = False
        p33 = s_33_25
        ny3(x33)
    if v26:
        v26 = False
        p26 = s_26_25
        ex1(x26)
    if v24:
        v24 = False
        p24 = s_24_25
        wx1(x24)
def e_25_12():
    global v17
    global p17
    global v24
    global p24
    if v17:
        v17 = False
        p17 = s_17_25
        sy3(x17)
    if v24:
        v24 = False
        p24 = s_24_25
        wx1(x24)
def e_25_13():
    global v33
    global p33
    global v17
    global p17
    global v24
    global p24
    if v33:
        v33 = False
        p33 = s_33_25
        ny3(x33)
    if v17:
        v17 = False
        p17 = s_17_25
        sy3(x17)
    if v24:
        v24 = False
        p24 = s_24_25
        wx1(x24)
def e_25_14():
    global v26
    global p26
    global v17
    global p17
    global v24
    global p24
    if v26:
        v26 = False
        p26 = s_26_25
        ex1(x26)
    if v17:
        v17 = False
        p17 = s_17_25
        sy3(x17)
    if v24:
        v24 = False
        p24 = s_24_25
        wx1(x24)
def e_25_15():
    global v33
    global p33
    global v26
    global p26
    global v17
    global p17
    global v24
    global p24
    if v33:
        v33 = False
        p33 = s_33_25
        ny3(x33)
    if v26:
        v26 = False
        p26 = s_26_25
        ex1(x26)
    if v17:
        v17 = False
        p17 = s_17_25
        sy3(x17)
    if v24:
        v24 = False
        p24 = s_24_25
        wx1(x24)
def e_26_1():
    global v34
    global p34
    if v34:
        v34 = False
        p34 = s_34_26
        ny3(x34)
def e_26_2():
    global v27
    global p27
    if v27:
        v27 = False
        p27 = s_27_26
        ex2(x27)
def e_26_3():
    global v34
    global p34
    global v27
    global p27
    if v34:
        v34 = False
        p34 = s_34_26
        ny3(x34)
    if v27:
        v27 = False
        p27 = s_27_26
        ex2(x27)
def e_26_4():
    global v18
    global p18
    if v18:
        v18 = False
        p18 = s_18_26
        sy3(x18)
def e_26_5():
    global v34
    global p34
    global v18
    global p18
    if v34:
        v34 = False
        p34 = s_34_26
        ny3(x34)
    if v18:
        v18 = False
        p18 = s_18_26
        sy3(x18)
def e_26_6():
    global v27
    global p27
    global v18
    global p18
    if v27:
        v27 = False
        p27 = s_27_26
        ex2(x27)
    if v18:
        v18 = False
        p18 = s_18_26
        sy3(x18)
def e_26_7():
    global v34
    global p34
    global v27
    global p27
    global v18
    global p18
    if v34:
        v34 = False
        p34 = s_34_26
        ny3(x34)
    if v27:
        v27 = False
        p27 = s_27_26
        ex2(x27)
    if v18:
        v18 = False
        p18 = s_18_26
        sy3(x18)
def e_26_8():
    global v25
    global p25
    if v25:
        v25 = False
        p25 = s_25_26
        wx2(x25)
def e_26_9():
    global v34
    global p34
    global v25
    global p25
    if v34:
        v34 = False
        p34 = s_34_26
        ny3(x34)
    if v25:
        v25 = False
        p25 = s_25_26
        wx2(x25)
def e_26_10():
    global v27
    global p27
    global v25
    global p25
    if v27:
        v27 = False
        p27 = s_27_26
        ex2(x27)
    if v25:
        v25 = False
        p25 = s_25_26
        wx2(x25)
def e_26_11():
    global v34
    global p34
    global v27
    global p27
    global v25
    global p25
    if v34:
        v34 = False
        p34 = s_34_26
        ny3(x34)
    if v27:
        v27 = False
        p27 = s_27_26
        ex2(x27)
    if v25:
        v25 = False
        p25 = s_25_26
        wx2(x25)
def e_26_12():
    global v18
    global p18
    global v25
    global p25
    if v18:
        v18 = False
        p18 = s_18_26
        sy3(x18)
    if v25:
        v25 = False
        p25 = s_25_26
        wx2(x25)
def e_26_13():
    global v34
    global p34
    global v18
    global p18
    global v25
    global p25
    if v34:
        v34 = False
        p34 = s_34_26
        ny3(x34)
    if v18:
        v18 = False
        p18 = s_18_26
        sy3(x18)
    if v25:
        v25 = False
        p25 = s_25_26
        wx2(x25)
def e_26_14():
    global v27
    global p27
    global v18
    global p18
    global v25
    global p25
    if v27:
        v27 = False
        p27 = s_27_26
        ex2(x27)
    if v18:
        v18 = False
        p18 = s_18_26
        sy3(x18)
    if v25:
        v25 = False
        p25 = s_25_26
        wx2(x25)
def e_26_15():
    global v34
    global p34
    global v27
    global p27
    global v18
    global p18
    global v25
    global p25
    if v34:
        v34 = False
        p34 = s_34_26
        ny3(x34)
    if v27:
        v27 = False
        p27 = s_27_26
        ex2(x27)
    if v18:
        v18 = False
        p18 = s_18_26
        sy3(x18)
    if v25:
        v25 = False
        p25 = s_25_26
        wx2(x25)
def e_27_1():
    global v35
    global p35
    if v35:
        v35 = False
        p35 = s_35_27
        ny3(x35)
def e_27_2():
    global v28
    global p28
    if v28:
        v28 = False
        p28 = s_28_27
        ex3(x28)
def e_27_3():
    global v35
    global p35
    global v28
    global p28
    if v35:
        v35 = False
        p35 = s_35_27
        ny3(x35)
    if v28:
        v28 = False
        p28 = s_28_27
        ex3(x28)
def e_27_4():
    global v19
    global p19
    if v19:
        v19 = False
        p19 = s_19_27
        sy3(x19)
def e_27_5():
    global v35
    global p35
    global v19
    global p19
    if v35:
        v35 = False
        p35 = s_35_27
        ny3(x35)
    if v19:
        v19 = False
        p19 = s_19_27
        sy3(x19)
def e_27_6():
    global v28
    global p28
    global v19
    global p19
    if v28:
        v28 = False
        p28 = s_28_27
        ex3(x28)
    if v19:
        v19 = False
        p19 = s_19_27
        sy3(x19)
def e_27_7():
    global v35
    global p35
    global v28
    global p28
    global v19
    global p19
    if v35:
        v35 = False
        p35 = s_35_27
        ny3(x35)
    if v28:
        v28 = False
        p28 = s_28_27
        ex3(x28)
    if v19:
        v19 = False
        p19 = s_19_27
        sy3(x19)
def e_27_8():
    global v26
    global p26
    if v26:
        v26 = False
        p26 = s_26_27
        wx3(x26)
def e_27_9():
    global v35
    global p35
    global v26
    global p26
    if v35:
        v35 = False
        p35 = s_35_27
        ny3(x35)
    if v26:
        v26 = False
        p26 = s_26_27
        wx3(x26)
def e_27_10():
    global v28
    global p28
    global v26
    global p26
    if v28:
        v28 = False
        p28 = s_28_27
        ex3(x28)
    if v26:
        v26 = False
        p26 = s_26_27
        wx3(x26)
def e_27_11():
    global v35
    global p35
    global v28
    global p28
    global v26
    global p26
    if v35:
        v35 = False
        p35 = s_35_27
        ny3(x35)
    if v28:
        v28 = False
        p28 = s_28_27
        ex3(x28)
    if v26:
        v26 = False
        p26 = s_26_27
        wx3(x26)
def e_27_12():
    global v19
    global p19
    global v26
    global p26
    if v19:
        v19 = False
        p19 = s_19_27
        sy3(x19)
    if v26:
        v26 = False
        p26 = s_26_27
        wx3(x26)
def e_27_13():
    global v35
    global p35
    global v19
    global p19
    global v26
    global p26
    if v35:
        v35 = False
        p35 = s_35_27
        ny3(x35)
    if v19:
        v19 = False
        p19 = s_19_27
        sy3(x19)
    if v26:
        v26 = False
        p26 = s_26_27
        wx3(x26)
def e_27_14():
    global v28
    global p28
    global v19
    global p19
    global v26
    global p26
    if v28:
        v28 = False
        p28 = s_28_27
        ex3(x28)
    if v19:
        v19 = False
        p19 = s_19_27
        sy3(x19)
    if v26:
        v26 = False
        p26 = s_26_27
        wx3(x26)
def e_27_15():
    global v35
    global p35
    global v28
    global p28
    global v19
    global p19
    global v26
    global p26
    if v35:
        v35 = False
        p35 = s_35_27
        ny3(x35)
    if v28:
        v28 = False
        p28 = s_28_27
        ex3(x28)
    if v19:
        v19 = False
        p19 = s_19_27
        sy3(x19)
    if v26:
        v26 = False
        p26 = s_26_27
        wx3(x26)
def e_28_1():
    global v36
    global p36
    if v36:
        v36 = False
        p36 = s_36_28
        ny3(x36)
def e_28_2():
    global v29
    global p29
    if v29:
        v29 = False
        p29 = s_29_28
        ex4(x29)
def e_28_3():
    global v36
    global p36
    global v29
    global p29
    if v36:
        v36 = False
        p36 = s_36_28
        ny3(x36)
    if v29:
        v29 = False
        p29 = s_29_28
        ex4(x29)
def e_28_4():
    global v20
    global p20
    if v20:
        v20 = False
        p20 = s_20_28
        sy3(x20)
def e_28_5():
    global v36
    global p36
    global v20
    global p20
    if v36:
        v36 = False
        p36 = s_36_28
        ny3(x36)
    if v20:
        v20 = False
        p20 = s_20_28
        sy3(x20)
def e_28_6():
    global v29
    global p29
    global v20
    global p20
    if v29:
        v29 = False
        p29 = s_29_28
        ex4(x29)
    if v20:
        v20 = False
        p20 = s_20_28
        sy3(x20)
def e_28_7():
    global v36
    global p36
    global v29
    global p29
    global v20
    global p20
    if v36:
        v36 = False
        p36 = s_36_28
        ny3(x36)
    if v29:
        v29 = False
        p29 = s_29_28
        ex4(x29)
    if v20:
        v20 = False
        p20 = s_20_28
        sy3(x20)
def e_28_8():
    global v27
    global p27
    if v27:
        v27 = False
        p27 = s_27_28
        wx4(x27)
def e_28_9():
    global v36
    global p36
    global v27
    global p27
    if v36:
        v36 = False
        p36 = s_36_28
        ny3(x36)
    if v27:
        v27 = False
        p27 = s_27_28
        wx4(x27)
def e_28_10():
    global v29
    global p29
    global v27
    global p27
    if v29:
        v29 = False
        p29 = s_29_28
        ex4(x29)
    if v27:
        v27 = False
        p27 = s_27_28
        wx4(x27)
def e_28_11():
    global v36
    global p36
    global v29
    global p29
    global v27
    global p27
    if v36:
        v36 = False
        p36 = s_36_28
        ny3(x36)
    if v29:
        v29 = False
        p29 = s_29_28
        ex4(x29)
    if v27:
        v27 = False
        p27 = s_27_28
        wx4(x27)
def e_28_12():
    global v20
    global p20
    global v27
    global p27
    if v20:
        v20 = False
        p20 = s_20_28
        sy3(x20)
    if v27:
        v27 = False
        p27 = s_27_28
        wx4(x27)
def e_28_13():
    global v36
    global p36
    global v20
    global p20
    global v27
    global p27
    if v36:
        v36 = False
        p36 = s_36_28
        ny3(x36)
    if v20:
        v20 = False
        p20 = s_20_28
        sy3(x20)
    if v27:
        v27 = False
        p27 = s_27_28
        wx4(x27)
def e_28_14():
    global v29
    global p29
    global v20
    global p20
    global v27
    global p27
    if v29:
        v29 = False
        p29 = s_29_28
        ex4(x29)
    if v20:
        v20 = False
        p20 = s_20_28
        sy3(x20)
    if v27:
        v27 = False
        p27 = s_27_28
        wx4(x27)
def e_28_15():
    global v36
    global p36
    global v29
    global p29
    global v20
    global p20
    global v27
    global p27
    if v36:
        v36 = False
        p36 = s_36_28
        ny3(x36)
    if v29:
        v29 = False
        p29 = s_29_28
        ex4(x29)
    if v20:
        v20 = False
        p20 = s_20_28
        sy3(x20)
    if v27:
        v27 = False
        p27 = s_27_28
        wx4(x27)
def e_29_1():
    global v37
    global p37
    if v37:
        v37 = False
        p37 = s_37_29
        ny3(x37)
def e_29_2():
    global v30
    global p30
    if v30:
        v30 = False
        p30 = s_30_29
        ex5(x30)
def e_29_3():
    global v37
    global p37
    global v30
    global p30
    if v37:
        v37 = False
        p37 = s_37_29
        ny3(x37)
    if v30:
        v30 = False
        p30 = s_30_29
        ex5(x30)
def e_29_4():
    global v21
    global p21
    if v21:
        v21 = False
        p21 = s_21_29
        sy3(x21)
def e_29_5():
    global v37
    global p37
    global v21
    global p21
    if v37:
        v37 = False
        p37 = s_37_29
        ny3(x37)
    if v21:
        v21 = False
        p21 = s_21_29
        sy3(x21)
def e_29_6():
    global v30
    global p30
    global v21
    global p21
    if v30:
        v30 = False
        p30 = s_30_29
        ex5(x30)
    if v21:
        v21 = False
        p21 = s_21_29
        sy3(x21)
def e_29_7():
    global v37
    global p37
    global v30
    global p30
    global v21
    global p21
    if v37:
        v37 = False
        p37 = s_37_29
        ny3(x37)
    if v30:
        v30 = False
        p30 = s_30_29
        ex5(x30)
    if v21:
        v21 = False
        p21 = s_21_29
        sy3(x21)
def e_29_8():
    global v28
    global p28
    if v28:
        v28 = False
        p28 = s_28_29
        wx5(x28)
def e_29_9():
    global v37
    global p37
    global v28
    global p28
    if v37:
        v37 = False
        p37 = s_37_29
        ny3(x37)
    if v28:
        v28 = False
        p28 = s_28_29
        wx5(x28)
def e_29_10():
    global v30
    global p30
    global v28
    global p28
    if v30:
        v30 = False
        p30 = s_30_29
        ex5(x30)
    if v28:
        v28 = False
        p28 = s_28_29
        wx5(x28)
def e_29_11():
    global v37
    global p37
    global v30
    global p30
    global v28
    global p28
    if v37:
        v37 = False
        p37 = s_37_29
        ny3(x37)
    if v30:
        v30 = False
        p30 = s_30_29
        ex5(x30)
    if v28:
        v28 = False
        p28 = s_28_29
        wx5(x28)
def e_29_12():
    global v21
    global p21
    global v28
    global p28
    if v21:
        v21 = False
        p21 = s_21_29
        sy3(x21)
    if v28:
        v28 = False
        p28 = s_28_29
        wx5(x28)
def e_29_13():
    global v37
    global p37
    global v21
    global p21
    global v28
    global p28
    if v37:
        v37 = False
        p37 = s_37_29
        ny3(x37)
    if v21:
        v21 = False
        p21 = s_21_29
        sy3(x21)
    if v28:
        v28 = False
        p28 = s_28_29
        wx5(x28)
def e_29_14():
    global v30
    global p30
    global v21
    global p21
    global v28
    global p28
    if v30:
        v30 = False
        p30 = s_30_29
        ex5(x30)
    if v21:
        v21 = False
        p21 = s_21_29
        sy3(x21)
    if v28:
        v28 = False
        p28 = s_28_29
        wx5(x28)
def e_29_15():
    global v37
    global p37
    global v30
    global p30
    global v21
    global p21
    global v28
    global p28
    if v37:
        v37 = False
        p37 = s_37_29
        ny3(x37)
    if v30:
        v30 = False
        p30 = s_30_29
        ex5(x30)
    if v21:
        v21 = False
        p21 = s_21_29
        sy3(x21)
    if v28:
        v28 = False
        p28 = s_28_29
        wx5(x28)
def e_30_1():
    global v38
    global p38
    if v38:
        v38 = False
        p38 = s_38_30
        ny3(x38)
def e_30_2():
    global v31
    global p31
    if v31:
        v31 = False
        p31 = s_31_30
        ex6(x31)
def e_30_3():
    global v38
    global p38
    global v31
    global p31
    if v38:
        v38 = False
        p38 = s_38_30
        ny3(x38)
    if v31:
        v31 = False
        p31 = s_31_30
        ex6(x31)
def e_30_4():
    global v22
    global p22
    if v22:
        v22 = False
        p22 = s_22_30
        sy3(x22)
def e_30_5():
    global v38
    global p38
    global v22
    global p22
    if v38:
        v38 = False
        p38 = s_38_30
        ny3(x38)
    if v22:
        v22 = False
        p22 = s_22_30
        sy3(x22)
def e_30_6():
    global v31
    global p31
    global v22
    global p22
    if v31:
        v31 = False
        p31 = s_31_30
        ex6(x31)
    if v22:
        v22 = False
        p22 = s_22_30
        sy3(x22)
def e_30_7():
    global v38
    global p38
    global v31
    global p31
    global v22
    global p22
    if v38:
        v38 = False
        p38 = s_38_30
        ny3(x38)
    if v31:
        v31 = False
        p31 = s_31_30
        ex6(x31)
    if v22:
        v22 = False
        p22 = s_22_30
        sy3(x22)
def e_30_8():
    global v29
    global p29
    if v29:
        v29 = False
        p29 = s_29_30
        wx6(x29)
def e_30_9():
    global v38
    global p38
    global v29
    global p29
    if v38:
        v38 = False
        p38 = s_38_30
        ny3(x38)
    if v29:
        v29 = False
        p29 = s_29_30
        wx6(x29)
def e_30_10():
    global v31
    global p31
    global v29
    global p29
    if v31:
        v31 = False
        p31 = s_31_30
        ex6(x31)
    if v29:
        v29 = False
        p29 = s_29_30
        wx6(x29)
def e_30_11():
    global v38
    global p38
    global v31
    global p31
    global v29
    global p29
    if v38:
        v38 = False
        p38 = s_38_30
        ny3(x38)
    if v31:
        v31 = False
        p31 = s_31_30
        ex6(x31)
    if v29:
        v29 = False
        p29 = s_29_30
        wx6(x29)
def e_30_12():
    global v22
    global p22
    global v29
    global p29
    if v22:
        v22 = False
        p22 = s_22_30
        sy3(x22)
    if v29:
        v29 = False
        p29 = s_29_30
        wx6(x29)
def e_30_13():
    global v38
    global p38
    global v22
    global p22
    global v29
    global p29
    if v38:
        v38 = False
        p38 = s_38_30
        ny3(x38)
    if v22:
        v22 = False
        p22 = s_22_30
        sy3(x22)
    if v29:
        v29 = False
        p29 = s_29_30
        wx6(x29)
def e_30_14():
    global v31
    global p31
    global v22
    global p22
    global v29
    global p29
    if v31:
        v31 = False
        p31 = s_31_30
        ex6(x31)
    if v22:
        v22 = False
        p22 = s_22_30
        sy3(x22)
    if v29:
        v29 = False
        p29 = s_29_30
        wx6(x29)
def e_30_15():
    global v38
    global p38
    global v31
    global p31
    global v22
    global p22
    global v29
    global p29
    if v38:
        v38 = False
        p38 = s_38_30
        ny3(x38)
    if v31:
        v31 = False
        p31 = s_31_30
        ex6(x31)
    if v22:
        v22 = False
        p22 = s_22_30
        sy3(x22)
    if v29:
        v29 = False
        p29 = s_29_30
        wx6(x29)
def e_31_1():
    global v39
    global p39
    if v39:
        v39 = False
        p39 = s_39_31
        ny3(x39)
def e_31_4():
    global v23
    global p23
    if v23:
        v23 = False
        p23 = s_23_31
        sy3(x23)
def e_31_5():
    global v39
    global p39
    global v23
    global p23
    if v39:
        v39 = False
        p39 = s_39_31
        ny3(x39)
    if v23:
        v23 = False
        p23 = s_23_31
        sy3(x23)
def e_31_8():
    global v30
    global p30
    if v30:
        v30 = False
        p30 = s_30_31
        wx7(x30)
def e_31_9():
    global v39
    global p39
    global v30
    global p30
    if v39:
        v39 = False
        p39 = s_39_31
        ny3(x39)
    if v30:
        v30 = False
        p30 = s_30_31
        wx7(x30)
def e_31_12():
    global v23
    global p23
    global v30
    global p30
    if v23:
        v23 = False
        p23 = s_23_31
        sy3(x23)
    if v30:
        v30 = False
        p30 = s_30_31
        wx7(x30)
def e_31_13():
    global v39
    global p39
    global v23
    global p23
    global v30
    global p30
    if v39:
        v39 = False
        p39 = s_39_31
        ny3(x39)
    if v23:
        v23 = False
        p23 = s_23_31
        sy3(x23)
    if v30:
        v30 = False
        p30 = s_30_31
        wx7(x30)
def e_32_1():
    global v40
    global p40
    if v40:
        v40 = False
        p40 = s_40_32
        ny4(x40)
def e_32_2():
    global v33
    global p33
    if v33:
        v33 = False
        p33 = s_33_32
        ex0(x33)
def e_32_3():
    global v40
    global p40
    global v33
    global p33
    if v40:
        v40 = False
        p40 = s_40_32
        ny4(x40)
    if v33:
        v33 = False
        p33 = s_33_32
        ex0(x33)
def e_32_4():
    global v24
    global p24
    if v24:
        v24 = False
        p24 = s_24_32
        sy4(x24)
def e_32_5():
    global v40
    global p40
    global v24
    global p24
    if v40:
        v40 = False
        p40 = s_40_32
        ny4(x40)
    if v24:
        v24 = False
        p24 = s_24_32
        sy4(x24)
def e_32_6():
    global v33
    global p33
    global v24
    global p24
    if v33:
        v33 = False
        p33 = s_33_32
        ex0(x33)
    if v24:
        v24 = False
        p24 = s_24_32
        sy4(x24)
def e_32_7():
    global v40
    global p40
    global v33
    global p33
    global v24
    global p24
    if v40:
        v40 = False
        p40 = s_40_32
        ny4(x40)
    if v33:
        v33 = False
        p33 = s_33_32
        ex0(x33)
    if v24:
        v24 = False
        p24 = s_24_32
        sy4(x24)
def e_33_1():
    global v41
    global p41
    if v41:
        v41 = False
        p41 = s_41_33
        ny4(x41)
def e_33_2():
    global v34
    global p34
    if v34:
        v34 = False
        p34 = s_34_33
        ex1(x34)
def e_33_3():
    global v41
    global p41
    global v34
    global p34
    if v41:
        v41 = False
        p41 = s_41_33
        ny4(x41)
    if v34:
        v34 = False
        p34 = s_34_33
        ex1(x34)
def e_33_4():
    global v25
    global p25
    if v25:
        v25 = False
        p25 = s_25_33
        sy4(x25)
def e_33_5():
    global v41
    global p41
    global v25
    global p25
    if v41:
        v41 = False
        p41 = s_41_33
        ny4(x41)
    if v25:
        v25 = False
        p25 = s_25_33
        sy4(x25)
def e_33_6():
    global v34
    global p34
    global v25
    global p25
    if v34:
        v34 = False
        p34 = s_34_33
        ex1(x34)
    if v25:
        v25 = False
        p25 = s_25_33
        sy4(x25)
def e_33_7():
    global v41
    global p41
    global v34
    global p34
    global v25
    global p25
    if v41:
        v41 = False
        p41 = s_41_33
        ny4(x41)
    if v34:
        v34 = False
        p34 = s_34_33
        ex1(x34)
    if v25:
        v25 = False
        p25 = s_25_33
        sy4(x25)
def e_33_8():
    global v32
    global p32
    if v32:
        v32 = False
        p32 = s_32_33
        wx1(x32)
def e_33_9():
    global v41
    global p41
    global v32
    global p32
    if v41:
        v41 = False
        p41 = s_41_33
        ny4(x41)
    if v32:
        v32 = False
        p32 = s_32_33
        wx1(x32)
def e_33_10():
    global v34
    global p34
    global v32
    global p32
    if v34:
        v34 = False
        p34 = s_34_33
        ex1(x34)
    if v32:
        v32 = False
        p32 = s_32_33
        wx1(x32)
def e_33_11():
    global v41
    global p41
    global v34
    global p34
    global v32
    global p32
    if v41:
        v41 = False
        p41 = s_41_33
        ny4(x41)
    if v34:
        v34 = False
        p34 = s_34_33
        ex1(x34)
    if v32:
        v32 = False
        p32 = s_32_33
        wx1(x32)
def e_33_12():
    global v25
    global p25
    global v32
    global p32
    if v25:
        v25 = False
        p25 = s_25_33
        sy4(x25)
    if v32:
        v32 = False
        p32 = s_32_33
        wx1(x32)
def e_33_13():
    global v41
    global p41
    global v25
    global p25
    global v32
    global p32
    if v41:
        v41 = False
        p41 = s_41_33
        ny4(x41)
    if v25:
        v25 = False
        p25 = s_25_33
        sy4(x25)
    if v32:
        v32 = False
        p32 = s_32_33
        wx1(x32)
def e_33_14():
    global v34
    global p34
    global v25
    global p25
    global v32
    global p32
    if v34:
        v34 = False
        p34 = s_34_33
        ex1(x34)
    if v25:
        v25 = False
        p25 = s_25_33
        sy4(x25)
    if v32:
        v32 = False
        p32 = s_32_33
        wx1(x32)
def e_33_15():
    global v41
    global p41
    global v34
    global p34
    global v25
    global p25
    global v32
    global p32
    if v41:
        v41 = False
        p41 = s_41_33
        ny4(x41)
    if v34:
        v34 = False
        p34 = s_34_33
        ex1(x34)
    if v25:
        v25 = False
        p25 = s_25_33
        sy4(x25)
    if v32:
        v32 = False
        p32 = s_32_33
        wx1(x32)
def e_34_1():
    global v42
    global p42
    if v42:
        v42 = False
        p42 = s_42_34
        ny4(x42)
def e_34_2():
    global v35
    global p35
    if v35:
        v35 = False
        p35 = s_35_34
        ex2(x35)
def e_34_3():
    global v42
    global p42
    global v35
    global p35
    if v42:
        v42 = False
        p42 = s_42_34
        ny4(x42)
    if v35:
        v35 = False
        p35 = s_35_34
        ex2(x35)
def e_34_4():
    global v26
    global p26
    if v26:
        v26 = False
        p26 = s_26_34
        sy4(x26)
def e_34_5():
    global v42
    global p42
    global v26
    global p26
    if v42:
        v42 = False
        p42 = s_42_34
        ny4(x42)
    if v26:
        v26 = False
        p26 = s_26_34
        sy4(x26)
def e_34_6():
    global v35
    global p35
    global v26
    global p26
    if v35:
        v35 = False
        p35 = s_35_34
        ex2(x35)
    if v26:
        v26 = False
        p26 = s_26_34
        sy4(x26)
def e_34_7():
    global v42
    global p42
    global v35
    global p35
    global v26
    global p26
    if v42:
        v42 = False
        p42 = s_42_34
        ny4(x42)
    if v35:
        v35 = False
        p35 = s_35_34
        ex2(x35)
    if v26:
        v26 = False
        p26 = s_26_34
        sy4(x26)
def e_34_8():
    global v33
    global p33
    if v33:
        v33 = False
        p33 = s_33_34
        wx2(x33)
def e_34_9():
    global v42
    global p42
    global v33
    global p33
    if v42:
        v42 = False
        p42 = s_42_34
        ny4(x42)
    if v33:
        v33 = False
        p33 = s_33_34
        wx2(x33)
def e_34_10():
    global v35
    global p35
    global v33
    global p33
    if v35:
        v35 = False
        p35 = s_35_34
        ex2(x35)
    if v33:
        v33 = False
        p33 = s_33_34
        wx2(x33)
def e_34_11():
    global v42
    global p42
    global v35
    global p35
    global v33
    global p33
    if v42:
        v42 = False
        p42 = s_42_34
        ny4(x42)
    if v35:
        v35 = False
        p35 = s_35_34
        ex2(x35)
    if v33:
        v33 = False
        p33 = s_33_34
        wx2(x33)
def e_34_12():
    global v26
    global p26
    global v33
    global p33
    if v26:
        v26 = False
        p26 = s_26_34
        sy4(x26)
    if v33:
        v33 = False
        p33 = s_33_34
        wx2(x33)
def e_34_13():
    global v42
    global p42
    global v26
    global p26
    global v33
    global p33
    if v42:
        v42 = False
        p42 = s_42_34
        ny4(x42)
    if v26:
        v26 = False
        p26 = s_26_34
        sy4(x26)
    if v33:
        v33 = False
        p33 = s_33_34
        wx2(x33)
def e_34_14():
    global v35
    global p35
    global v26
    global p26
    global v33
    global p33
    if v35:
        v35 = False
        p35 = s_35_34
        ex2(x35)
    if v26:
        v26 = False
        p26 = s_26_34
        sy4(x26)
    if v33:
        v33 = False
        p33 = s_33_34
        wx2(x33)
def e_34_15():
    global v42
    global p42
    global v35
    global p35
    global v26
    global p26
    global v33
    global p33
    if v42:
        v42 = False
        p42 = s_42_34
        ny4(x42)
    if v35:
        v35 = False
        p35 = s_35_34
        ex2(x35)
    if v26:
        v26 = False
        p26 = s_26_34
        sy4(x26)
    if v33:
        v33 = False
        p33 = s_33_34
        wx2(x33)
def e_35_1():
    global v43
    global p43
    if v43:
        v43 = False
        p43 = s_43_35
        ny4(x43)
def e_35_2():
    global v36
    global p36
    if v36:
        v36 = False
        p36 = s_36_35
        ex3(x36)
def e_35_3():
    global v43
    global p43
    global v36
    global p36
    if v43:
        v43 = False
        p43 = s_43_35
        ny4(x43)
    if v36:
        v36 = False
        p36 = s_36_35
        ex3(x36)
def e_35_4():
    global v27
    global p27
    if v27:
        v27 = False
        p27 = s_27_35
        sy4(x27)
def e_35_5():
    global v43
    global p43
    global v27
    global p27
    if v43:
        v43 = False
        p43 = s_43_35
        ny4(x43)
    if v27:
        v27 = False
        p27 = s_27_35
        sy4(x27)
def e_35_6():
    global v36
    global p36
    global v27
    global p27
    if v36:
        v36 = False
        p36 = s_36_35
        ex3(x36)
    if v27:
        v27 = False
        p27 = s_27_35
        sy4(x27)
def e_35_7():
    global v43
    global p43
    global v36
    global p36
    global v27
    global p27
    if v43:
        v43 = False
        p43 = s_43_35
        ny4(x43)
    if v36:
        v36 = False
        p36 = s_36_35
        ex3(x36)
    if v27:
        v27 = False
        p27 = s_27_35
        sy4(x27)
def e_35_8():
    global v34
    global p34
    if v34:
        v34 = False
        p34 = s_34_35
        wx3(x34)
def e_35_9():
    global v43
    global p43
    global v34
    global p34
    if v43:
        v43 = False
        p43 = s_43_35
        ny4(x43)
    if v34:
        v34 = False
        p34 = s_34_35
        wx3(x34)
def e_35_10():
    global v36
    global p36
    global v34
    global p34
    if v36:
        v36 = False
        p36 = s_36_35
        ex3(x36)
    if v34:
        v34 = False
        p34 = s_34_35
        wx3(x34)
def e_35_11():
    global v43
    global p43
    global v36
    global p36
    global v34
    global p34
    if v43:
        v43 = False
        p43 = s_43_35
        ny4(x43)
    if v36:
        v36 = False
        p36 = s_36_35
        ex3(x36)
    if v34:
        v34 = False
        p34 = s_34_35
        wx3(x34)
def e_35_12():
    global v27
    global p27
    global v34
    global p34
    if v27:
        v27 = False
        p27 = s_27_35
        sy4(x27)
    if v34:
        v34 = False
        p34 = s_34_35
        wx3(x34)
def e_35_13():
    global v43
    global p43
    global v27
    global p27
    global v34
    global p34
    if v43:
        v43 = False
        p43 = s_43_35
        ny4(x43)
    if v27:
        v27 = False
        p27 = s_27_35
        sy4(x27)
    if v34:
        v34 = False
        p34 = s_34_35
        wx3(x34)
def e_35_14():
    global v36
    global p36
    global v27
    global p27
    global v34
    global p34
    if v36:
        v36 = False
        p36 = s_36_35
        ex3(x36)
    if v27:
        v27 = False
        p27 = s_27_35
        sy4(x27)
    if v34:
        v34 = False
        p34 = s_34_35
        wx3(x34)
def e_35_15():
    global v43
    global p43
    global v36
    global p36
    global v27
    global p27
    global v34
    global p34
    if v43:
        v43 = False
        p43 = s_43_35
        ny4(x43)
    if v36:
        v36 = False
        p36 = s_36_35
        ex3(x36)
    if v27:
        v27 = False
        p27 = s_27_35
        sy4(x27)
    if v34:
        v34 = False
        p34 = s_34_35
        wx3(x34)
def e_36_1():
    global v44
    global p44
    if v44:
        v44 = False
        p44 = s_44_36
        ny4(x44)
def e_36_2():
    global v37
    global p37
    if v37:
        v37 = False
        p37 = s_37_36
        ex4(x37)
def e_36_3():
    global v44
    global p44
    global v37
    global p37
    if v44:
        v44 = False
        p44 = s_44_36
        ny4(x44)
    if v37:
        v37 = False
        p37 = s_37_36
        ex4(x37)
def e_36_4():
    global v28
    global p28
    if v28:
        v28 = False
        p28 = s_28_36
        sy4(x28)
def e_36_5():
    global v44
    global p44
    global v28
    global p28
    if v44:
        v44 = False
        p44 = s_44_36
        ny4(x44)
    if v28:
        v28 = False
        p28 = s_28_36
        sy4(x28)
def e_36_6():
    global v37
    global p37
    global v28
    global p28
    if v37:
        v37 = False
        p37 = s_37_36
        ex4(x37)
    if v28:
        v28 = False
        p28 = s_28_36
        sy4(x28)
def e_36_7():
    global v44
    global p44
    global v37
    global p37
    global v28
    global p28
    if v44:
        v44 = False
        p44 = s_44_36
        ny4(x44)
    if v37:
        v37 = False
        p37 = s_37_36
        ex4(x37)
    if v28:
        v28 = False
        p28 = s_28_36
        sy4(x28)
def e_36_8():
    global v35
    global p35
    if v35:
        v35 = False
        p35 = s_35_36
        wx4(x35)
def e_36_9():
    global v44
    global p44
    global v35
    global p35
    if v44:
        v44 = False
        p44 = s_44_36
        ny4(x44)
    if v35:
        v35 = False
        p35 = s_35_36
        wx4(x35)
def e_36_10():
    global v37
    global p37
    global v35
    global p35
    if v37:
        v37 = False
        p37 = s_37_36
        ex4(x37)
    if v35:
        v35 = False
        p35 = s_35_36
        wx4(x35)
def e_36_11():
    global v44
    global p44
    global v37
    global p37
    global v35
    global p35
    if v44:
        v44 = False
        p44 = s_44_36
        ny4(x44)
    if v37:
        v37 = False
        p37 = s_37_36
        ex4(x37)
    if v35:
        v35 = False
        p35 = s_35_36
        wx4(x35)
def e_36_12():
    global v28
    global p28
    global v35
    global p35
    if v28:
        v28 = False
        p28 = s_28_36
        sy4(x28)
    if v35:
        v35 = False
        p35 = s_35_36
        wx4(x35)
def e_36_13():
    global v44
    global p44
    global v28
    global p28
    global v35
    global p35
    if v44:
        v44 = False
        p44 = s_44_36
        ny4(x44)
    if v28:
        v28 = False
        p28 = s_28_36
        sy4(x28)
    if v35:
        v35 = False
        p35 = s_35_36
        wx4(x35)
def e_36_14():
    global v37
    global p37
    global v28
    global p28
    global v35
    global p35
    if v37:
        v37 = False
        p37 = s_37_36
        ex4(x37)
    if v28:
        v28 = False
        p28 = s_28_36
        sy4(x28)
    if v35:
        v35 = False
        p35 = s_35_36
        wx4(x35)
def e_36_15():
    global v44
    global p44
    global v37
    global p37
    global v28
    global p28
    global v35
    global p35
    if v44:
        v44 = False
        p44 = s_44_36
        ny4(x44)
    if v37:
        v37 = False
        p37 = s_37_36
        ex4(x37)
    if v28:
        v28 = False
        p28 = s_28_36
        sy4(x28)
    if v35:
        v35 = False
        p35 = s_35_36
        wx4(x35)
def e_37_1():
    global v45
    global p45
    if v45:
        v45 = False
        p45 = s_45_37
        ny4(x45)
def e_37_2():
    global v38
    global p38
    if v38:
        v38 = False
        p38 = s_38_37
        ex5(x38)
def e_37_3():
    global v45
    global p45
    global v38
    global p38
    if v45:
        v45 = False
        p45 = s_45_37
        ny4(x45)
    if v38:
        v38 = False
        p38 = s_38_37
        ex5(x38)
def e_37_4():
    global v29
    global p29
    if v29:
        v29 = False
        p29 = s_29_37
        sy4(x29)
def e_37_5():
    global v45
    global p45
    global v29
    global p29
    if v45:
        v45 = False
        p45 = s_45_37
        ny4(x45)
    if v29:
        v29 = False
        p29 = s_29_37
        sy4(x29)
def e_37_6():
    global v38
    global p38
    global v29
    global p29
    if v38:
        v38 = False
        p38 = s_38_37
        ex5(x38)
    if v29:
        v29 = False
        p29 = s_29_37
        sy4(x29)
def e_37_7():
    global v45
    global p45
    global v38
    global p38
    global v29
    global p29
    if v45:
        v45 = False
        p45 = s_45_37
        ny4(x45)
    if v38:
        v38 = False
        p38 = s_38_37
        ex5(x38)
    if v29:
        v29 = False
        p29 = s_29_37
        sy4(x29)
def e_37_8():
    global v36
    global p36
    if v36:
        v36 = False
        p36 = s_36_37
        wx5(x36)
def e_37_9():
    global v45
    global p45
    global v36
    global p36
    if v45:
        v45 = False
        p45 = s_45_37
        ny4(x45)
    if v36:
        v36 = False
        p36 = s_36_37
        wx5(x36)
def e_37_10():
    global v38
    global p38
    global v36
    global p36
    if v38:
        v38 = False
        p38 = s_38_37
        ex5(x38)
    if v36:
        v36 = False
        p36 = s_36_37
        wx5(x36)
def e_37_11():
    global v45
    global p45
    global v38
    global p38
    global v36
    global p36
    if v45:
        v45 = False
        p45 = s_45_37
        ny4(x45)
    if v38:
        v38 = False
        p38 = s_38_37
        ex5(x38)
    if v36:
        v36 = False
        p36 = s_36_37
        wx5(x36)
def e_37_12():
    global v29
    global p29
    global v36
    global p36
    if v29:
        v29 = False
        p29 = s_29_37
        sy4(x29)
    if v36:
        v36 = False
        p36 = s_36_37
        wx5(x36)
def e_37_13():
    global v45
    global p45
    global v29
    global p29
    global v36
    global p36
    if v45:
        v45 = False
        p45 = s_45_37
        ny4(x45)
    if v29:
        v29 = False
        p29 = s_29_37
        sy4(x29)
    if v36:
        v36 = False
        p36 = s_36_37
        wx5(x36)
def e_37_14():
    global v38
    global p38
    global v29
    global p29
    global v36
    global p36
    if v38:
        v38 = False
        p38 = s_38_37
        ex5(x38)
    if v29:
        v29 = False
        p29 = s_29_37
        sy4(x29)
    if v36:
        v36 = False
        p36 = s_36_37
        wx5(x36)
def e_37_15():
    global v45
    global p45
    global v38
    global p38
    global v29
    global p29
    global v36
    global p36
    if v45:
        v45 = False
        p45 = s_45_37
        ny4(x45)
    if v38:
        v38 = False
        p38 = s_38_37
        ex5(x38)
    if v29:
        v29 = False
        p29 = s_29_37
        sy4(x29)
    if v36:
        v36 = False
        p36 = s_36_37
        wx5(x36)
def e_38_1():
    global v46
    global p46
    if v46:
        v46 = False
        p46 = s_46_38
        ny4(x46)
def e_38_2():
    global v39
    global p39
    if v39:
        v39 = False
        p39 = s_39_38
        ex6(x39)
def e_38_3():
    global v46
    global p46
    global v39
    global p39
    if v46:
        v46 = False
        p46 = s_46_38
        ny4(x46)
    if v39:
        v39 = False
        p39 = s_39_38
        ex6(x39)
def e_38_4():
    global v30
    global p30
    if v30:
        v30 = False
        p30 = s_30_38
        sy4(x30)
def e_38_5():
    global v46
    global p46
    global v30
    global p30
    if v46:
        v46 = False
        p46 = s_46_38
        ny4(x46)
    if v30:
        v30 = False
        p30 = s_30_38
        sy4(x30)
def e_38_6():
    global v39
    global p39
    global v30
    global p30
    if v39:
        v39 = False
        p39 = s_39_38
        ex6(x39)
    if v30:
        v30 = False
        p30 = s_30_38
        sy4(x30)
def e_38_7():
    global v46
    global p46
    global v39
    global p39
    global v30
    global p30
    if v46:
        v46 = False
        p46 = s_46_38
        ny4(x46)
    if v39:
        v39 = False
        p39 = s_39_38
        ex6(x39)
    if v30:
        v30 = False
        p30 = s_30_38
        sy4(x30)
def e_38_8():
    global v37
    global p37
    if v37:
        v37 = False
        p37 = s_37_38
        wx6(x37)
def e_38_9():
    global v46
    global p46
    global v37
    global p37
    if v46:
        v46 = False
        p46 = s_46_38
        ny4(x46)
    if v37:
        v37 = False
        p37 = s_37_38
        wx6(x37)
def e_38_10():
    global v39
    global p39
    global v37
    global p37
    if v39:
        v39 = False
        p39 = s_39_38
        ex6(x39)
    if v37:
        v37 = False
        p37 = s_37_38
        wx6(x37)
def e_38_11():
    global v46
    global p46
    global v39
    global p39
    global v37
    global p37
    if v46:
        v46 = False
        p46 = s_46_38
        ny4(x46)
    if v39:
        v39 = False
        p39 = s_39_38
        ex6(x39)
    if v37:
        v37 = False
        p37 = s_37_38
        wx6(x37)
def e_38_12():
    global v30
    global p30
    global v37
    global p37
    if v30:
        v30 = False
        p30 = s_30_38
        sy4(x30)
    if v37:
        v37 = False
        p37 = s_37_38
        wx6(x37)
def e_38_13():
    global v46
    global p46
    global v30
    global p30
    global v37
    global p37
    if v46:
        v46 = False
        p46 = s_46_38
        ny4(x46)
    if v30:
        v30 = False
        p30 = s_30_38
        sy4(x30)
    if v37:
        v37 = False
        p37 = s_37_38
        wx6(x37)
def e_38_14():
    global v39
    global p39
    global v30
    global p30
    global v37
    global p37
    if v39:
        v39 = False
        p39 = s_39_38
        ex6(x39)
    if v30:
        v30 = False
        p30 = s_30_38
        sy4(x30)
    if v37:
        v37 = False
        p37 = s_37_38
        wx6(x37)
def e_38_15():
    global v46
    global p46
    global v39
    global p39
    global v30
    global p30
    global v37
    global p37
    if v46:
        v46 = False
        p46 = s_46_38
        ny4(x46)
    if v39:
        v39 = False
        p39 = s_39_38
        ex6(x39)
    if v30:
        v30 = False
        p30 = s_30_38
        sy4(x30)
    if v37:
        v37 = False
        p37 = s_37_38
        wx6(x37)
def e_39_1():
    global v47
    global p47
    if v47:
        v47 = False
        p47 = s_47_39
        ny4(x47)
def e_39_4():
    global v31
    global p31
    if v31:
        v31 = False
        p31 = s_31_39
        sy4(x31)
def e_39_5():
    global v47
    global p47
    global v31
    global p31
    if v47:
        v47 = False
        p47 = s_47_39
        ny4(x47)
    if v31:
        v31 = False
        p31 = s_31_39
        sy4(x31)
def e_39_8():
    global v38
    global p38
    if v38:
        v38 = False
        p38 = s_38_39
        wx7(x38)
def e_39_9():
    global v47
    global p47
    global v38
    global p38
    if v47:
        v47 = False
        p47 = s_47_39
        ny4(x47)
    if v38:
        v38 = False
        p38 = s_38_39
        wx7(x38)
def e_39_12():
    global v31
    global p31
    global v38
    global p38
    if v31:
        v31 = False
        p31 = s_31_39
        sy4(x31)
    if v38:
        v38 = False
        p38 = s_38_39
        wx7(x38)
def e_39_13():
    global v47
    global p47
    global v31
    global p31
    global v38
    global p38
    if v47:
        v47 = False
        p47 = s_47_39
        ny4(x47)
    if v31:
        v31 = False
        p31 = s_31_39
        sy4(x31)
    if v38:
        v38 = False
        p38 = s_38_39
        wx7(x38)
def e_40_1():
    global v48
    global p48
    if v48:
        v48 = False
        p48 = s_48_40
        ny5(x48)
def e_40_2():
    global v41
    global p41
    if v41:
        v41 = False
        p41 = s_41_40
        ex0(x41)
def e_40_3():
    global v48
    global p48
    global v41
    global p41
    if v48:
        v48 = False
        p48 = s_48_40
        ny5(x48)
    if v41:
        v41 = False
        p41 = s_41_40
        ex0(x41)
def e_40_4():
    global v32
    global p32
    if v32:
        v32 = False
        p32 = s_32_40
        sy5(x32)
def e_40_5():
    global v48
    global p48
    global v32
    global p32
    if v48:
        v48 = False
        p48 = s_48_40
        ny5(x48)
    if v32:
        v32 = False
        p32 = s_32_40
        sy5(x32)
def e_40_6():
    global v41
    global p41
    global v32
    global p32
    if v41:
        v41 = False
        p41 = s_41_40
        ex0(x41)
    if v32:
        v32 = False
        p32 = s_32_40
        sy5(x32)
def e_40_7():
    global v48
    global p48
    global v41
    global p41
    global v32
    global p32
    if v48:
        v48 = False
        p48 = s_48_40
        ny5(x48)
    if v41:
        v41 = False
        p41 = s_41_40
        ex0(x41)
    if v32:
        v32 = False
        p32 = s_32_40
        sy5(x32)
def e_41_1():
    global v49
    global p49
    if v49:
        v49 = False
        p49 = s_49_41
        ny5(x49)
def e_41_2():
    global v42
    global p42
    if v42:
        v42 = False
        p42 = s_42_41
        ex1(x42)
def e_41_3():
    global v49
    global p49
    global v42
    global p42
    if v49:
        v49 = False
        p49 = s_49_41
        ny5(x49)
    if v42:
        v42 = False
        p42 = s_42_41
        ex1(x42)
def e_41_4():
    global v33
    global p33
    if v33:
        v33 = False
        p33 = s_33_41
        sy5(x33)
def e_41_5():
    global v49
    global p49
    global v33
    global p33
    if v49:
        v49 = False
        p49 = s_49_41
        ny5(x49)
    if v33:
        v33 = False
        p33 = s_33_41
        sy5(x33)
def e_41_6():
    global v42
    global p42
    global v33
    global p33
    if v42:
        v42 = False
        p42 = s_42_41
        ex1(x42)
    if v33:
        v33 = False
        p33 = s_33_41
        sy5(x33)
def e_41_7():
    global v49
    global p49
    global v42
    global p42
    global v33
    global p33
    if v49:
        v49 = False
        p49 = s_49_41
        ny5(x49)
    if v42:
        v42 = False
        p42 = s_42_41
        ex1(x42)
    if v33:
        v33 = False
        p33 = s_33_41
        sy5(x33)
def e_41_8():
    global v40
    global p40
    if v40:
        v40 = False
        p40 = s_40_41
        wx1(x40)
def e_41_9():
    global v49
    global p49
    global v40
    global p40
    if v49:
        v49 = False
        p49 = s_49_41
        ny5(x49)
    if v40:
        v40 = False
        p40 = s_40_41
        wx1(x40)
def e_41_10():
    global v42
    global p42
    global v40
    global p40
    if v42:
        v42 = False
        p42 = s_42_41
        ex1(x42)
    if v40:
        v40 = False
        p40 = s_40_41
        wx1(x40)
def e_41_11():
    global v49
    global p49
    global v42
    global p42
    global v40
    global p40
    if v49:
        v49 = False
        p49 = s_49_41
        ny5(x49)
    if v42:
        v42 = False
        p42 = s_42_41
        ex1(x42)
    if v40:
        v40 = False
        p40 = s_40_41
        wx1(x40)
def e_41_12():
    global v33
    global p33
    global v40
    global p40
    if v33:
        v33 = False
        p33 = s_33_41
        sy5(x33)
    if v40:
        v40 = False
        p40 = s_40_41
        wx1(x40)
def e_41_13():
    global v49
    global p49
    global v33
    global p33
    global v40
    global p40
    if v49:
        v49 = False
        p49 = s_49_41
        ny5(x49)
    if v33:
        v33 = False
        p33 = s_33_41
        sy5(x33)
    if v40:
        v40 = False
        p40 = s_40_41
        wx1(x40)
def e_41_14():
    global v42
    global p42
    global v33
    global p33
    global v40
    global p40
    if v42:
        v42 = False
        p42 = s_42_41
        ex1(x42)
    if v33:
        v33 = False
        p33 = s_33_41
        sy5(x33)
    if v40:
        v40 = False
        p40 = s_40_41
        wx1(x40)
def e_41_15():
    global v49
    global p49
    global v42
    global p42
    global v33
    global p33
    global v40
    global p40
    if v49:
        v49 = False
        p49 = s_49_41
        ny5(x49)
    if v42:
        v42 = False
        p42 = s_42_41
        ex1(x42)
    if v33:
        v33 = False
        p33 = s_33_41
        sy5(x33)
    if v40:
        v40 = False
        p40 = s_40_41
        wx1(x40)
def e_42_1():
    global v50
    global p50
    if v50:
        v50 = False
        p50 = s_50_42
        ny5(x50)
def e_42_2():
    global v43
    global p43
    if v43:
        v43 = False
        p43 = s_43_42
        ex2(x43)
def e_42_3():
    global v50
    global p50
    global v43
    global p43
    if v50:
        v50 = False
        p50 = s_50_42
        ny5(x50)
    if v43:
        v43 = False
        p43 = s_43_42
        ex2(x43)
def e_42_4():
    global v34
    global p34
    if v34:
        v34 = False
        p34 = s_34_42
        sy5(x34)
def e_42_5():
    global v50
    global p50
    global v34
    global p34
    if v50:
        v50 = False
        p50 = s_50_42
        ny5(x50)
    if v34:
        v34 = False
        p34 = s_34_42
        sy5(x34)
def e_42_6():
    global v43
    global p43
    global v34
    global p34
    if v43:
        v43 = False
        p43 = s_43_42
        ex2(x43)
    if v34:
        v34 = False
        p34 = s_34_42
        sy5(x34)
def e_42_7():
    global v50
    global p50
    global v43
    global p43
    global v34
    global p34
    if v50:
        v50 = False
        p50 = s_50_42
        ny5(x50)
    if v43:
        v43 = False
        p43 = s_43_42
        ex2(x43)
    if v34:
        v34 = False
        p34 = s_34_42
        sy5(x34)
def e_42_8():
    global v41
    global p41
    if v41:
        v41 = False
        p41 = s_41_42
        wx2(x41)
def e_42_9():
    global v50
    global p50
    global v41
    global p41
    if v50:
        v50 = False
        p50 = s_50_42
        ny5(x50)
    if v41:
        v41 = False
        p41 = s_41_42
        wx2(x41)
def e_42_10():
    global v43
    global p43
    global v41
    global p41
    if v43:
        v43 = False
        p43 = s_43_42
        ex2(x43)
    if v41:
        v41 = False
        p41 = s_41_42
        wx2(x41)
def e_42_11():
    global v50
    global p50
    global v43
    global p43
    global v41
    global p41
    if v50:
        v50 = False
        p50 = s_50_42
        ny5(x50)
    if v43:
        v43 = False
        p43 = s_43_42
        ex2(x43)
    if v41:
        v41 = False
        p41 = s_41_42
        wx2(x41)
def e_42_12():
    global v34
    global p34
    global v41
    global p41
    if v34:
        v34 = False
        p34 = s_34_42
        sy5(x34)
    if v41:
        v41 = False
        p41 = s_41_42
        wx2(x41)
def e_42_13():
    global v50
    global p50
    global v34
    global p34
    global v41
    global p41
    if v50:
        v50 = False
        p50 = s_50_42
        ny5(x50)
    if v34:
        v34 = False
        p34 = s_34_42
        sy5(x34)
    if v41:
        v41 = False
        p41 = s_41_42
        wx2(x41)
def e_42_14():
    global v43
    global p43
    global v34
    global p34
    global v41
    global p41
    if v43:
        v43 = False
        p43 = s_43_42
        ex2(x43)
    if v34:
        v34 = False
        p34 = s_34_42
        sy5(x34)
    if v41:
        v41 = False
        p41 = s_41_42
        wx2(x41)
def e_42_15():
    global v50
    global p50
    global v43
    global p43
    global v34
    global p34
    global v41
    global p41
    if v50:
        v50 = False
        p50 = s_50_42
        ny5(x50)
    if v43:
        v43 = False
        p43 = s_43_42
        ex2(x43)
    if v34:
        v34 = False
        p34 = s_34_42
        sy5(x34)
    if v41:
        v41 = False
        p41 = s_41_42
        wx2(x41)
def e_43_1():
    global v51
    global p51
    if v51:
        v51 = False
        p51 = s_51_43
        ny5(x51)
def e_43_2():
    global v44
    global p44
    if v44:
        v44 = False
        p44 = s_44_43
        ex3(x44)
def e_43_3():
    global v51
    global p51
    global v44
    global p44
    if v51:
        v51 = False
        p51 = s_51_43
        ny5(x51)
    if v44:
        v44 = False
        p44 = s_44_43
        ex3(x44)
def e_43_4():
    global v35
    global p35
    if v35:
        v35 = False
        p35 = s_35_43
        sy5(x35)
def e_43_5():
    global v51
    global p51
    global v35
    global p35
    if v51:
        v51 = False
        p51 = s_51_43
        ny5(x51)
    if v35:
        v35 = False
        p35 = s_35_43
        sy5(x35)
def e_43_6():
    global v44
    global p44
    global v35
    global p35
    if v44:
        v44 = False
        p44 = s_44_43
        ex3(x44)
    if v35:
        v35 = False
        p35 = s_35_43
        sy5(x35)
def e_43_7():
    global v51
    global p51
    global v44
    global p44
    global v35
    global p35
    if v51:
        v51 = False
        p51 = s_51_43
        ny5(x51)
    if v44:
        v44 = False
        p44 = s_44_43
        ex3(x44)
    if v35:
        v35 = False
        p35 = s_35_43
        sy5(x35)
def e_43_8():
    global v42
    global p42
    if v42:
        v42 = False
        p42 = s_42_43
        wx3(x42)
def e_43_9():
    global v51
    global p51
    global v42
    global p42
    if v51:
        v51 = False
        p51 = s_51_43
        ny5(x51)
    if v42:
        v42 = False
        p42 = s_42_43
        wx3(x42)
def e_43_10():
    global v44
    global p44
    global v42
    global p42
    if v44:
        v44 = False
        p44 = s_44_43
        ex3(x44)
    if v42:
        v42 = False
        p42 = s_42_43
        wx3(x42)
def e_43_11():
    global v51
    global p51
    global v44
    global p44
    global v42
    global p42
    if v51:
        v51 = False
        p51 = s_51_43
        ny5(x51)
    if v44:
        v44 = False
        p44 = s_44_43
        ex3(x44)
    if v42:
        v42 = False
        p42 = s_42_43
        wx3(x42)
def e_43_12():
    global v35
    global p35
    global v42
    global p42
    if v35:
        v35 = False
        p35 = s_35_43
        sy5(x35)
    if v42:
        v42 = False
        p42 = s_42_43
        wx3(x42)
def e_43_13():
    global v51
    global p51
    global v35
    global p35
    global v42
    global p42
    if v51:
        v51 = False
        p51 = s_51_43
        ny5(x51)
    if v35:
        v35 = False
        p35 = s_35_43
        sy5(x35)
    if v42:
        v42 = False
        p42 = s_42_43
        wx3(x42)
def e_43_14():
    global v44
    global p44
    global v35
    global p35
    global v42
    global p42
    if v44:
        v44 = False
        p44 = s_44_43
        ex3(x44)
    if v35:
        v35 = False
        p35 = s_35_43
        sy5(x35)
    if v42:
        v42 = False
        p42 = s_42_43
        wx3(x42)
def e_43_15():
    global v51
    global p51
    global v44
    global p44
    global v35
    global p35
    global v42
    global p42
    if v51:
        v51 = False
        p51 = s_51_43
        ny5(x51)
    if v44:
        v44 = False
        p44 = s_44_43
        ex3(x44)
    if v35:
        v35 = False
        p35 = s_35_43
        sy5(x35)
    if v42:
        v42 = False
        p42 = s_42_43
        wx3(x42)
def e_44_1():
    global v52
    global p52
    if v52:
        v52 = False
        p52 = s_52_44
        ny5(x52)
def e_44_2():
    global v45
    global p45
    if v45:
        v45 = False
        p45 = s_45_44
        ex4(x45)
def e_44_3():
    global v52
    global p52
    global v45
    global p45
    if v52:
        v52 = False
        p52 = s_52_44
        ny5(x52)
    if v45:
        v45 = False
        p45 = s_45_44
        ex4(x45)
def e_44_4():
    global v36
    global p36
    if v36:
        v36 = False
        p36 = s_36_44
        sy5(x36)
def e_44_5():
    global v52
    global p52
    global v36
    global p36
    if v52:
        v52 = False
        p52 = s_52_44
        ny5(x52)
    if v36:
        v36 = False
        p36 = s_36_44
        sy5(x36)
def e_44_6():
    global v45
    global p45
    global v36
    global p36
    if v45:
        v45 = False
        p45 = s_45_44
        ex4(x45)
    if v36:
        v36 = False
        p36 = s_36_44
        sy5(x36)
def e_44_7():
    global v52
    global p52
    global v45
    global p45
    global v36
    global p36
    if v52:
        v52 = False
        p52 = s_52_44
        ny5(x52)
    if v45:
        v45 = False
        p45 = s_45_44
        ex4(x45)
    if v36:
        v36 = False
        p36 = s_36_44
        sy5(x36)
def e_44_8():
    global v43
    global p43
    if v43:
        v43 = False
        p43 = s_43_44
        wx4(x43)
def e_44_9():
    global v52
    global p52
    global v43
    global p43
    if v52:
        v52 = False
        p52 = s_52_44
        ny5(x52)
    if v43:
        v43 = False
        p43 = s_43_44
        wx4(x43)
def e_44_10():
    global v45
    global p45
    global v43
    global p43
    if v45:
        v45 = False
        p45 = s_45_44
        ex4(x45)
    if v43:
        v43 = False
        p43 = s_43_44
        wx4(x43)
def e_44_11():
    global v52
    global p52
    global v45
    global p45
    global v43
    global p43
    if v52:
        v52 = False
        p52 = s_52_44
        ny5(x52)
    if v45:
        v45 = False
        p45 = s_45_44
        ex4(x45)
    if v43:
        v43 = False
        p43 = s_43_44
        wx4(x43)
def e_44_12():
    global v36
    global p36
    global v43
    global p43
    if v36:
        v36 = False
        p36 = s_36_44
        sy5(x36)
    if v43:
        v43 = False
        p43 = s_43_44
        wx4(x43)
def e_44_13():
    global v52
    global p52
    global v36
    global p36
    global v43
    global p43
    if v52:
        v52 = False
        p52 = s_52_44
        ny5(x52)
    if v36:
        v36 = False
        p36 = s_36_44
        sy5(x36)
    if v43:
        v43 = False
        p43 = s_43_44
        wx4(x43)
def e_44_14():
    global v45
    global p45
    global v36
    global p36
    global v43
    global p43
    if v45:
        v45 = False
        p45 = s_45_44
        ex4(x45)
    if v36:
        v36 = False
        p36 = s_36_44
        sy5(x36)
    if v43:
        v43 = False
        p43 = s_43_44
        wx4(x43)
def e_44_15():
    global v52
    global p52
    global v45
    global p45
    global v36
    global p36
    global v43
    global p43
    if v52:
        v52 = False
        p52 = s_52_44
        ny5(x52)
    if v45:
        v45 = False
        p45 = s_45_44
        ex4(x45)
    if v36:
        v36 = False
        p36 = s_36_44
        sy5(x36)
    if v43:
        v43 = False
        p43 = s_43_44
        wx4(x43)
def e_45_1():
    global v53
    global p53
    if v53:
        v53 = False
        p53 = s_53_45
        ny5(x53)
def e_45_2():
    global v46
    global p46
    if v46:
        v46 = False
        p46 = s_46_45
        ex5(x46)
def e_45_3():
    global v53
    global p53
    global v46
    global p46
    if v53:
        v53 = False
        p53 = s_53_45
        ny5(x53)
    if v46:
        v46 = False
        p46 = s_46_45
        ex5(x46)
def e_45_4():
    global v37
    global p37
    if v37:
        v37 = False
        p37 = s_37_45
        sy5(x37)
def e_45_5():
    global v53
    global p53
    global v37
    global p37
    if v53:
        v53 = False
        p53 = s_53_45
        ny5(x53)
    if v37:
        v37 = False
        p37 = s_37_45
        sy5(x37)
def e_45_6():
    global v46
    global p46
    global v37
    global p37
    if v46:
        v46 = False
        p46 = s_46_45
        ex5(x46)
    if v37:
        v37 = False
        p37 = s_37_45
        sy5(x37)
def e_45_7():
    global v53
    global p53
    global v46
    global p46
    global v37
    global p37
    if v53:
        v53 = False
        p53 = s_53_45
        ny5(x53)
    if v46:
        v46 = False
        p46 = s_46_45
        ex5(x46)
    if v37:
        v37 = False
        p37 = s_37_45
        sy5(x37)
def e_45_8():
    global v44
    global p44
    if v44:
        v44 = False
        p44 = s_44_45
        wx5(x44)
def e_45_9():
    global v53
    global p53
    global v44
    global p44
    if v53:
        v53 = False
        p53 = s_53_45
        ny5(x53)
    if v44:
        v44 = False
        p44 = s_44_45
        wx5(x44)
def e_45_10():
    global v46
    global p46
    global v44
    global p44
    if v46:
        v46 = False
        p46 = s_46_45
        ex5(x46)
    if v44:
        v44 = False
        p44 = s_44_45
        wx5(x44)
def e_45_11():
    global v53
    global p53
    global v46
    global p46
    global v44
    global p44
    if v53:
        v53 = False
        p53 = s_53_45
        ny5(x53)
    if v46:
        v46 = False
        p46 = s_46_45
        ex5(x46)
    if v44:
        v44 = False
        p44 = s_44_45
        wx5(x44)
def e_45_12():
    global v37
    global p37
    global v44
    global p44
    if v37:
        v37 = False
        p37 = s_37_45
        sy5(x37)
    if v44:
        v44 = False
        p44 = s_44_45
        wx5(x44)
def e_45_13():
    global v53
    global p53
    global v37
    global p37
    global v44
    global p44
    if v53:
        v53 = False
        p53 = s_53_45
        ny5(x53)
    if v37:
        v37 = False
        p37 = s_37_45
        sy5(x37)
    if v44:
        v44 = False
        p44 = s_44_45
        wx5(x44)
def e_45_14():
    global v46
    global p46
    global v37
    global p37
    global v44
    global p44
    if v46:
        v46 = False
        p46 = s_46_45
        ex5(x46)
    if v37:
        v37 = False
        p37 = s_37_45
        sy5(x37)
    if v44:
        v44 = False
        p44 = s_44_45
        wx5(x44)
def e_45_15():
    global v53
    global p53
    global v46
    global p46
    global v37
    global p37
    global v44
    global p44
    if v53:
        v53 = False
        p53 = s_53_45
        ny5(x53)
    if v46:
        v46 = False
        p46 = s_46_45
        ex5(x46)
    if v37:
        v37 = False
        p37 = s_37_45
        sy5(x37)
    if v44:
        v44 = False
        p44 = s_44_45
        wx5(x44)
def e_46_1():
    global v54
    global p54
    if v54:
        v54 = False
        p54 = s_54_46
        ny5(x54)
def e_46_2():
    global v47
    global p47
    if v47:
        v47 = False
        p47 = s_47_46
        ex6(x47)
def e_46_3():
    global v54
    global p54
    global v47
    global p47
    if v54:
        v54 = False
        p54 = s_54_46
        ny5(x54)
    if v47:
        v47 = False
        p47 = s_47_46
        ex6(x47)
def e_46_4():
    global v38
    global p38
    if v38:
        v38 = False
        p38 = s_38_46
        sy5(x38)
def e_46_5():
    global v54
    global p54
    global v38
    global p38
    if v54:
        v54 = False
        p54 = s_54_46
        ny5(x54)
    if v38:
        v38 = False
        p38 = s_38_46
        sy5(x38)
def e_46_6():
    global v47
    global p47
    global v38
    global p38
    if v47:
        v47 = False
        p47 = s_47_46
        ex6(x47)
    if v38:
        v38 = False
        p38 = s_38_46
        sy5(x38)
def e_46_7():
    global v54
    global p54
    global v47
    global p47
    global v38
    global p38
    if v54:
        v54 = False
        p54 = s_54_46
        ny5(x54)
    if v47:
        v47 = False
        p47 = s_47_46
        ex6(x47)
    if v38:
        v38 = False
        p38 = s_38_46
        sy5(x38)
def e_46_8():
    global v45
    global p45
    if v45:
        v45 = False
        p45 = s_45_46
        wx6(x45)
def e_46_9():
    global v54
    global p54
    global v45
    global p45
    if v54:
        v54 = False
        p54 = s_54_46
        ny5(x54)
    if v45:
        v45 = False
        p45 = s_45_46
        wx6(x45)
def e_46_10():
    global v47
    global p47
    global v45
    global p45
    if v47:
        v47 = False
        p47 = s_47_46
        ex6(x47)
    if v45:
        v45 = False
        p45 = s_45_46
        wx6(x45)
def e_46_11():
    global v54
    global p54
    global v47
    global p47
    global v45
    global p45
    if v54:
        v54 = False
        p54 = s_54_46
        ny5(x54)
    if v47:
        v47 = False
        p47 = s_47_46
        ex6(x47)
    if v45:
        v45 = False
        p45 = s_45_46
        wx6(x45)
def e_46_12():
    global v38
    global p38
    global v45
    global p45
    if v38:
        v38 = False
        p38 = s_38_46
        sy5(x38)
    if v45:
        v45 = False
        p45 = s_45_46
        wx6(x45)
def e_46_13():
    global v54
    global p54
    global v38
    global p38
    global v45
    global p45
    if v54:
        v54 = False
        p54 = s_54_46
        ny5(x54)
    if v38:
        v38 = False
        p38 = s_38_46
        sy5(x38)
    if v45:
        v45 = False
        p45 = s_45_46
        wx6(x45)
def e_46_14():
    global v47
    global p47
    global v38
    global p38
    global v45
    global p45
    if v47:
        v47 = False
        p47 = s_47_46
        ex6(x47)
    if v38:
        v38 = False
        p38 = s_38_46
        sy5(x38)
    if v45:
        v45 = False
        p45 = s_45_46
        wx6(x45)
def e_46_15():
    global v54
    global p54
    global v47
    global p47
    global v38
    global p38
    global v45
    global p45
    if v54:
        v54 = False
        p54 = s_54_46
        ny5(x54)
    if v47:
        v47 = False
        p47 = s_47_46
        ex6(x47)
    if v38:
        v38 = False
        p38 = s_38_46
        sy5(x38)
    if v45:
        v45 = False
        p45 = s_45_46
        wx6(x45)
def e_47_1():
    global v55
    global p55
    if v55:
        v55 = False
        p55 = s_55_47
        ny5(x55)
def e_47_4():
    global v39
    global p39
    if v39:
        v39 = False
        p39 = s_39_47
        sy5(x39)
def e_47_5():
    global v55
    global p55
    global v39
    global p39
    if v55:
        v55 = False
        p55 = s_55_47
        ny5(x55)
    if v39:
        v39 = False
        p39 = s_39_47
        sy5(x39)
def e_47_8():
    global v46
    global p46
    if v46:
        v46 = False
        p46 = s_46_47
        wx7(x46)
def e_47_9():
    global v55
    global p55
    global v46
    global p46
    if v55:
        v55 = False
        p55 = s_55_47
        ny5(x55)
    if v46:
        v46 = False
        p46 = s_46_47
        wx7(x46)
def e_47_12():
    global v39
    global p39
    global v46
    global p46
    if v39:
        v39 = False
        p39 = s_39_47
        sy5(x39)
    if v46:
        v46 = False
        p46 = s_46_47
        wx7(x46)
def e_47_13():
    global v55
    global p55
    global v39
    global p39
    global v46
    global p46
    if v55:
        v55 = False
        p55 = s_55_47
        ny5(x55)
    if v39:
        v39 = False
        p39 = s_39_47
        sy5(x39)
    if v46:
        v46 = False
        p46 = s_46_47
        wx7(x46)
def e_48_1():
    global v56
    global p56
    if v56:
        v56 = False
        p56 = s_56_48
        ny6(x56)
def e_48_2():
    global v49
    global p49
    if v49:
        v49 = False
        p49 = s_49_48
        ex0(x49)
def e_48_3():
    global v56
    global p56
    global v49
    global p49
    if v56:
        v56 = False
        p56 = s_56_48
        ny6(x56)
    if v49:
        v49 = False
        p49 = s_49_48
        ex0(x49)
def e_48_4():
    global v40
    global p40
    if v40:
        v40 = False
        p40 = s_40_48
        sy6(x40)
def e_48_5():
    global v56
    global p56
    global v40
    global p40
    if v56:
        v56 = False
        p56 = s_56_48
        ny6(x56)
    if v40:
        v40 = False
        p40 = s_40_48
        sy6(x40)
def e_48_6():
    global v49
    global p49
    global v40
    global p40
    if v49:
        v49 = False
        p49 = s_49_48
        ex0(x49)
    if v40:
        v40 = False
        p40 = s_40_48
        sy6(x40)
def e_48_7():
    global v56
    global p56
    global v49
    global p49
    global v40
    global p40
    if v56:
        v56 = False
        p56 = s_56_48
        ny6(x56)
    if v49:
        v49 = False
        p49 = s_49_48
        ex0(x49)
    if v40:
        v40 = False
        p40 = s_40_48
        sy6(x40)
def e_49_1():
    global v57
    global p57
    if v57:
        v57 = False
        p57 = s_57_49
        ny6(x57)
def e_49_2():
    global v50
    global p50
    if v50:
        v50 = False
        p50 = s_50_49
        ex1(x50)
def e_49_3():
    global v57
    global p57
    global v50
    global p50
    if v57:
        v57 = False
        p57 = s_57_49
        ny6(x57)
    if v50:
        v50 = False
        p50 = s_50_49
        ex1(x50)
def e_49_4():
    global v41
    global p41
    if v41:
        v41 = False
        p41 = s_41_49
        sy6(x41)
def e_49_5():
    global v57
    global p57
    global v41
    global p41
    if v57:
        v57 = False
        p57 = s_57_49
        ny6(x57)
    if v41:
        v41 = False
        p41 = s_41_49
        sy6(x41)
def e_49_6():
    global v50
    global p50
    global v41
    global p41
    if v50:
        v50 = False
        p50 = s_50_49
        ex1(x50)
    if v41:
        v41 = False
        p41 = s_41_49
        sy6(x41)
def e_49_7():
    global v57
    global p57
    global v50
    global p50
    global v41
    global p41
    if v57:
        v57 = False
        p57 = s_57_49
        ny6(x57)
    if v50:
        v50 = False
        p50 = s_50_49
        ex1(x50)
    if v41:
        v41 = False
        p41 = s_41_49
        sy6(x41)
def e_49_8():
    global v48
    global p48
    if v48:
        v48 = False
        p48 = s_48_49
        wx1(x48)
def e_49_9():
    global v57
    global p57
    global v48
    global p48
    if v57:
        v57 = False
        p57 = s_57_49
        ny6(x57)
    if v48:
        v48 = False
        p48 = s_48_49
        wx1(x48)
def e_49_10():
    global v50
    global p50
    global v48
    global p48
    if v50:
        v50 = False
        p50 = s_50_49
        ex1(x50)
    if v48:
        v48 = False
        p48 = s_48_49
        wx1(x48)
def e_49_11():
    global v57
    global p57
    global v50
    global p50
    global v48
    global p48
    if v57:
        v57 = False
        p57 = s_57_49
        ny6(x57)
    if v50:
        v50 = False
        p50 = s_50_49
        ex1(x50)
    if v48:
        v48 = False
        p48 = s_48_49
        wx1(x48)
def e_49_12():
    global v41
    global p41
    global v48
    global p48
    if v41:
        v41 = False
        p41 = s_41_49
        sy6(x41)
    if v48:
        v48 = False
        p48 = s_48_49
        wx1(x48)
def e_49_13():
    global v57
    global p57
    global v41
    global p41
    global v48
    global p48
    if v57:
        v57 = False
        p57 = s_57_49
        ny6(x57)
    if v41:
        v41 = False
        p41 = s_41_49
        sy6(x41)
    if v48:
        v48 = False
        p48 = s_48_49
        wx1(x48)
def e_49_14():
    global v50
    global p50
    global v41
    global p41
    global v48
    global p48
    if v50:
        v50 = False
        p50 = s_50_49
        ex1(x50)
    if v41:
        v41 = False
        p41 = s_41_49
        sy6(x41)
    if v48:
        v48 = False
        p48 = s_48_49
        wx1(x48)
def e_49_15():
    global v57
    global p57
    global v50
    global p50
    global v41
    global p41
    global v48
    global p48
    if v57:
        v57 = False
        p57 = s_57_49
        ny6(x57)
    if v50:
        v50 = False
        p50 = s_50_49
        ex1(x50)
    if v41:
        v41 = False
        p41 = s_41_49
        sy6(x41)
    if v48:
        v48 = False
        p48 = s_48_49
        wx1(x48)
def e_50_1():
    global v58
    global p58
    if v58:
        v58 = False
        p58 = s_58_50
        ny6(x58)
def e_50_2():
    global v51
    global p51
    if v51:
        v51 = False
        p51 = s_51_50
        ex2(x51)
def e_50_3():
    global v58
    global p58
    global v51
    global p51
    if v58:
        v58 = False
        p58 = s_58_50
        ny6(x58)
    if v51:
        v51 = False
        p51 = s_51_50
        ex2(x51)
def e_50_4():
    global v42
    global p42
    if v42:
        v42 = False
        p42 = s_42_50
        sy6(x42)
def e_50_5():
    global v58
    global p58
    global v42
    global p42
    if v58:
        v58 = False
        p58 = s_58_50
        ny6(x58)
    if v42:
        v42 = False
        p42 = s_42_50
        sy6(x42)
def e_50_6():
    global v51
    global p51
    global v42
    global p42
    if v51:
        v51 = False
        p51 = s_51_50
        ex2(x51)
    if v42:
        v42 = False
        p42 = s_42_50
        sy6(x42)
def e_50_7():
    global v58
    global p58
    global v51
    global p51
    global v42
    global p42
    if v58:
        v58 = False
        p58 = s_58_50
        ny6(x58)
    if v51:
        v51 = False
        p51 = s_51_50
        ex2(x51)
    if v42:
        v42 = False
        p42 = s_42_50
        sy6(x42)
def e_50_8():
    global v49
    global p49
    if v49:
        v49 = False
        p49 = s_49_50
        wx2(x49)
def e_50_9():
    global v58
    global p58
    global v49
    global p49
    if v58:
        v58 = False
        p58 = s_58_50
        ny6(x58)
    if v49:
        v49 = False
        p49 = s_49_50
        wx2(x49)
def e_50_10():
    global v51
    global p51
    global v49
    global p49
    if v51:
        v51 = False
        p51 = s_51_50
        ex2(x51)
    if v49:
        v49 = False
        p49 = s_49_50
        wx2(x49)
def e_50_11():
    global v58
    global p58
    global v51
    global p51
    global v49
    global p49
    if v58:
        v58 = False
        p58 = s_58_50
        ny6(x58)
    if v51:
        v51 = False
        p51 = s_51_50
        ex2(x51)
    if v49:
        v49 = False
        p49 = s_49_50
        wx2(x49)
def e_50_12():
    global v42
    global p42
    global v49
    global p49
    if v42:
        v42 = False
        p42 = s_42_50
        sy6(x42)
    if v49:
        v49 = False
        p49 = s_49_50
        wx2(x49)
def e_50_13():
    global v58
    global p58
    global v42
    global p42
    global v49
    global p49
    if v58:
        v58 = False
        p58 = s_58_50
        ny6(x58)
    if v42:
        v42 = False
        p42 = s_42_50
        sy6(x42)
    if v49:
        v49 = False
        p49 = s_49_50
        wx2(x49)
def e_50_14():
    global v51
    global p51
    global v42
    global p42
    global v49
    global p49
    if v51:
        v51 = False
        p51 = s_51_50
        ex2(x51)
    if v42:
        v42 = False
        p42 = s_42_50
        sy6(x42)
    if v49:
        v49 = False
        p49 = s_49_50
        wx2(x49)
def e_50_15():
    global v58
    global p58
    global v51
    global p51
    global v42
    global p42
    global v49
    global p49
    if v58:
        v58 = False
        p58 = s_58_50
        ny6(x58)
    if v51:
        v51 = False
        p51 = s_51_50
        ex2(x51)
    if v42:
        v42 = False
        p42 = s_42_50
        sy6(x42)
    if v49:
        v49 = False
        p49 = s_49_50
        wx2(x49)
def e_51_1():
    global v59
    global p59
    if v59:
        v59 = False
        p59 = s_59_51
        ny6(x59)
def e_51_2():
    global v52
    global p52
    if v52:
        v52 = False
        p52 = s_52_51
        ex3(x52)
def e_51_3():
    global v59
    global p59
    global v52
    global p52
    if v59:
        v59 = False
        p59 = s_59_51
        ny6(x59)
    if v52:
        v52 = False
        p52 = s_52_51
        ex3(x52)
def e_51_4():
    global v43
    global p43
    if v43:
        v43 = False
        p43 = s_43_51
        sy6(x43)
def e_51_5():
    global v59
    global p59
    global v43
    global p43
    if v59:
        v59 = False
        p59 = s_59_51
        ny6(x59)
    if v43:
        v43 = False
        p43 = s_43_51
        sy6(x43)
def e_51_6():
    global v52
    global p52
    global v43
    global p43
    if v52:
        v52 = False
        p52 = s_52_51
        ex3(x52)
    if v43:
        v43 = False
        p43 = s_43_51
        sy6(x43)
def e_51_7():
    global v59
    global p59
    global v52
    global p52
    global v43
    global p43
    if v59:
        v59 = False
        p59 = s_59_51
        ny6(x59)
    if v52:
        v52 = False
        p52 = s_52_51
        ex3(x52)
    if v43:
        v43 = False
        p43 = s_43_51
        sy6(x43)
def e_51_8():
    global v50
    global p50
    if v50:
        v50 = False
        p50 = s_50_51
        wx3(x50)
def e_51_9():
    global v59
    global p59
    global v50
    global p50
    if v59:
        v59 = False
        p59 = s_59_51
        ny6(x59)
    if v50:
        v50 = False
        p50 = s_50_51
        wx3(x50)
def e_51_10():
    global v52
    global p52
    global v50
    global p50
    if v52:
        v52 = False
        p52 = s_52_51
        ex3(x52)
    if v50:
        v50 = False
        p50 = s_50_51
        wx3(x50)
def e_51_11():
    global v59
    global p59
    global v52
    global p52
    global v50
    global p50
    if v59:
        v59 = False
        p59 = s_59_51
        ny6(x59)
    if v52:
        v52 = False
        p52 = s_52_51
        ex3(x52)
    if v50:
        v50 = False
        p50 = s_50_51
        wx3(x50)
def e_51_12():
    global v43
    global p43
    global v50
    global p50
    if v43:
        v43 = False
        p43 = s_43_51
        sy6(x43)
    if v50:
        v50 = False
        p50 = s_50_51
        wx3(x50)
def e_51_13():
    global v59
    global p59
    global v43
    global p43
    global v50
    global p50
    if v59:
        v59 = False
        p59 = s_59_51
        ny6(x59)
    if v43:
        v43 = False
        p43 = s_43_51
        sy6(x43)
    if v50:
        v50 = False
        p50 = s_50_51
        wx3(x50)
def e_51_14():
    global v52
    global p52
    global v43
    global p43
    global v50
    global p50
    if v52:
        v52 = False
        p52 = s_52_51
        ex3(x52)
    if v43:
        v43 = False
        p43 = s_43_51
        sy6(x43)
    if v50:
        v50 = False
        p50 = s_50_51
        wx3(x50)
def e_51_15():
    global v59
    global p59
    global v52
    global p52
    global v43
    global p43
    global v50
    global p50
    if v59:
        v59 = False
        p59 = s_59_51
        ny6(x59)
    if v52:
        v52 = False
        p52 = s_52_51
        ex3(x52)
    if v43:
        v43 = False
        p43 = s_43_51
        sy6(x43)
    if v50:
        v50 = False
        p50 = s_50_51
        wx3(x50)
def e_52_1():
    global v60
    global p60
    if v60:
        v60 = False
        p60 = s_60_52
        ny6(x60)
def e_52_2():
    global v53
    global p53
    if v53:
        v53 = False
        p53 = s_53_52
        ex4(x53)
def e_52_3():
    global v60
    global p60
    global v53
    global p53
    if v60:
        v60 = False
        p60 = s_60_52
        ny6(x60)
    if v53:
        v53 = False
        p53 = s_53_52
        ex4(x53)
def e_52_4():
    global v44
    global p44
    if v44:
        v44 = False
        p44 = s_44_52
        sy6(x44)
def e_52_5():
    global v60
    global p60
    global v44
    global p44
    if v60:
        v60 = False
        p60 = s_60_52
        ny6(x60)
    if v44:
        v44 = False
        p44 = s_44_52
        sy6(x44)
def e_52_6():
    global v53
    global p53
    global v44
    global p44
    if v53:
        v53 = False
        p53 = s_53_52
        ex4(x53)
    if v44:
        v44 = False
        p44 = s_44_52
        sy6(x44)
def e_52_7():
    global v60
    global p60
    global v53
    global p53
    global v44
    global p44
    if v60:
        v60 = False
        p60 = s_60_52
        ny6(x60)
    if v53:
        v53 = False
        p53 = s_53_52
        ex4(x53)
    if v44:
        v44 = False
        p44 = s_44_52
        sy6(x44)
def e_52_8():
    global v51
    global p51
    if v51:
        v51 = False
        p51 = s_51_52
        wx4(x51)
def e_52_9():
    global v60
    global p60
    global v51
    global p51
    if v60:
        v60 = False
        p60 = s_60_52
        ny6(x60)
    if v51:
        v51 = False
        p51 = s_51_52
        wx4(x51)
def e_52_10():
    global v53
    global p53
    global v51
    global p51
    if v53:
        v53 = False
        p53 = s_53_52
        ex4(x53)
    if v51:
        v51 = False
        p51 = s_51_52
        wx4(x51)
def e_52_11():
    global v60
    global p60
    global v53
    global p53
    global v51
    global p51
    if v60:
        v60 = False
        p60 = s_60_52
        ny6(x60)
    if v53:
        v53 = False
        p53 = s_53_52
        ex4(x53)
    if v51:
        v51 = False
        p51 = s_51_52
        wx4(x51)
def e_52_12():
    global v44
    global p44
    global v51
    global p51
    if v44:
        v44 = False
        p44 = s_44_52
        sy6(x44)
    if v51:
        v51 = False
        p51 = s_51_52
        wx4(x51)
def e_52_13():
    global v60
    global p60
    global v44
    global p44
    global v51
    global p51
    if v60:
        v60 = False
        p60 = s_60_52
        ny6(x60)
    if v44:
        v44 = False
        p44 = s_44_52
        sy6(x44)
    if v51:
        v51 = False
        p51 = s_51_52
        wx4(x51)
def e_52_14():
    global v53
    global p53
    global v44
    global p44
    global v51
    global p51
    if v53:
        v53 = False
        p53 = s_53_52
        ex4(x53)
    if v44:
        v44 = False
        p44 = s_44_52
        sy6(x44)
    if v51:
        v51 = False
        p51 = s_51_52
        wx4(x51)
def e_52_15():
    global v60
    global p60
    global v53
    global p53
    global v44
    global p44
    global v51
    global p51
    if v60:
        v60 = False
        p60 = s_60_52
        ny6(x60)
    if v53:
        v53 = False
        p53 = s_53_52
        ex4(x53)
    if v44:
        v44 = False
        p44 = s_44_52
        sy6(x44)
    if v51:
        v51 = False
        p51 = s_51_52
        wx4(x51)
def e_53_1():
    global v61
    global p61
    if v61:
        v61 = False
        p61 = s_61_53
        ny6(x61)
def e_53_2():
    global v54
    global p54
    if v54:
        v54 = False
        p54 = s_54_53
        ex5(x54)
def e_53_3():
    global v61
    global p61
    global v54
    global p54
    if v61:
        v61 = False
        p61 = s_61_53
        ny6(x61)
    if v54:
        v54 = False
        p54 = s_54_53
        ex5(x54)
def e_53_4():
    global v45
    global p45
    if v45:
        v45 = False
        p45 = s_45_53
        sy6(x45)
def e_53_5():
    global v61
    global p61
    global v45
    global p45
    if v61:
        v61 = False
        p61 = s_61_53
        ny6(x61)
    if v45:
        v45 = False
        p45 = s_45_53
        sy6(x45)
def e_53_6():
    global v54
    global p54
    global v45
    global p45
    if v54:
        v54 = False
        p54 = s_54_53
        ex5(x54)
    if v45:
        v45 = False
        p45 = s_45_53
        sy6(x45)
def e_53_7():
    global v61
    global p61
    global v54
    global p54
    global v45
    global p45
    if v61:
        v61 = False
        p61 = s_61_53
        ny6(x61)
    if v54:
        v54 = False
        p54 = s_54_53
        ex5(x54)
    if v45:
        v45 = False
        p45 = s_45_53
        sy6(x45)
def e_53_8():
    global v52
    global p52
    if v52:
        v52 = False
        p52 = s_52_53
        wx5(x52)
def e_53_9():
    global v61
    global p61
    global v52
    global p52
    if v61:
        v61 = False
        p61 = s_61_53
        ny6(x61)
    if v52:
        v52 = False
        p52 = s_52_53
        wx5(x52)
def e_53_10():
    global v54
    global p54
    global v52
    global p52
    if v54:
        v54 = False
        p54 = s_54_53
        ex5(x54)
    if v52:
        v52 = False
        p52 = s_52_53
        wx5(x52)
def e_53_11():
    global v61
    global p61
    global v54
    global p54
    global v52
    global p52
    if v61:
        v61 = False
        p61 = s_61_53
        ny6(x61)
    if v54:
        v54 = False
        p54 = s_54_53
        ex5(x54)
    if v52:
        v52 = False
        p52 = s_52_53
        wx5(x52)
def e_53_12():
    global v45
    global p45
    global v52
    global p52
    if v45:
        v45 = False
        p45 = s_45_53
        sy6(x45)
    if v52:
        v52 = False
        p52 = s_52_53
        wx5(x52)
def e_53_13():
    global v61
    global p61
    global v45
    global p45
    global v52
    global p52
    if v61:
        v61 = False
        p61 = s_61_53
        ny6(x61)
    if v45:
        v45 = False
        p45 = s_45_53
        sy6(x45)
    if v52:
        v52 = False
        p52 = s_52_53
        wx5(x52)
def e_53_14():
    global v54
    global p54
    global v45
    global p45
    global v52
    global p52
    if v54:
        v54 = False
        p54 = s_54_53
        ex5(x54)
    if v45:
        v45 = False
        p45 = s_45_53
        sy6(x45)
    if v52:
        v52 = False
        p52 = s_52_53
        wx5(x52)
def e_53_15():
    global v61
    global p61
    global v54
    global p54
    global v45
    global p45
    global v52
    global p52
    if v61:
        v61 = False
        p61 = s_61_53
        ny6(x61)
    if v54:
        v54 = False
        p54 = s_54_53
        ex5(x54)
    if v45:
        v45 = False
        p45 = s_45_53
        sy6(x45)
    if v52:
        v52 = False
        p52 = s_52_53
        wx5(x52)
def e_54_1():
    global v62
    global p62
    if v62:
        v62 = False
        p62 = s_62_54
        ny6(x62)
def e_54_2():
    global v55
    global p55
    if v55:
        v55 = False
        p55 = s_55_54
        ex6(x55)
def e_54_3():
    global v62
    global p62
    global v55
    global p55
    if v62:
        v62 = False
        p62 = s_62_54
        ny6(x62)
    if v55:
        v55 = False
        p55 = s_55_54
        ex6(x55)
def e_54_4():
    global v46
    global p46
    if v46:
        v46 = False
        p46 = s_46_54
        sy6(x46)
def e_54_5():
    global v62
    global p62
    global v46
    global p46
    if v62:
        v62 = False
        p62 = s_62_54
        ny6(x62)
    if v46:
        v46 = False
        p46 = s_46_54
        sy6(x46)
def e_54_6():
    global v55
    global p55
    global v46
    global p46
    if v55:
        v55 = False
        p55 = s_55_54
        ex6(x55)
    if v46:
        v46 = False
        p46 = s_46_54
        sy6(x46)
def e_54_7():
    global v62
    global p62
    global v55
    global p55
    global v46
    global p46
    if v62:
        v62 = False
        p62 = s_62_54
        ny6(x62)
    if v55:
        v55 = False
        p55 = s_55_54
        ex6(x55)
    if v46:
        v46 = False
        p46 = s_46_54
        sy6(x46)
def e_54_8():
    global v53
    global p53
    if v53:
        v53 = False
        p53 = s_53_54
        wx6(x53)
def e_54_9():
    global v62
    global p62
    global v53
    global p53
    if v62:
        v62 = False
        p62 = s_62_54
        ny6(x62)
    if v53:
        v53 = False
        p53 = s_53_54
        wx6(x53)
def e_54_10():
    global v55
    global p55
    global v53
    global p53
    if v55:
        v55 = False
        p55 = s_55_54
        ex6(x55)
    if v53:
        v53 = False
        p53 = s_53_54
        wx6(x53)
def e_54_11():
    global v62
    global p62
    global v55
    global p55
    global v53
    global p53
    if v62:
        v62 = False
        p62 = s_62_54
        ny6(x62)
    if v55:
        v55 = False
        p55 = s_55_54
        ex6(x55)
    if v53:
        v53 = False
        p53 = s_53_54
        wx6(x53)
def e_54_12():
    global v46
    global p46
    global v53
    global p53
    if v46:
        v46 = False
        p46 = s_46_54
        sy6(x46)
    if v53:
        v53 = False
        p53 = s_53_54
        wx6(x53)
def e_54_13():
    global v62
    global p62
    global v46
    global p46
    global v53
    global p53
    if v62:
        v62 = False
        p62 = s_62_54
        ny6(x62)
    if v46:
        v46 = False
        p46 = s_46_54
        sy6(x46)
    if v53:
        v53 = False
        p53 = s_53_54
        wx6(x53)
def e_54_14():
    global v55
    global p55
    global v46
    global p46
    global v53
    global p53
    if v55:
        v55 = False
        p55 = s_55_54
        ex6(x55)
    if v46:
        v46 = False
        p46 = s_46_54
        sy6(x46)
    if v53:
        v53 = False
        p53 = s_53_54
        wx6(x53)
def e_54_15():
    global v62
    global p62
    global v55
    global p55
    global v46
    global p46
    global v53
    global p53
    if v62:
        v62 = False
        p62 = s_62_54
        ny6(x62)
    if v55:
        v55 = False
        p55 = s_55_54
        ex6(x55)
    if v46:
        v46 = False
        p46 = s_46_54
        sy6(x46)
    if v53:
        v53 = False
        p53 = s_53_54
        wx6(x53)
def e_55_1():
    global v63
    global p63
    if v63:
        v63 = False
        p63 = s_63_55
        ny6(x63)
def e_55_4():
    global v47
    global p47
    if v47:
        v47 = False
        p47 = s_47_55
        sy6(x47)
def e_55_5():
    global v63
    global p63
    global v47
    global p47
    if v63:
        v63 = False
        p63 = s_63_55
        ny6(x63)
    if v47:
        v47 = False
        p47 = s_47_55
        sy6(x47)
def e_55_8():
    global v54
    global p54
    if v54:
        v54 = False
        p54 = s_54_55
        wx7(x54)
def e_55_9():
    global v63
    global p63
    global v54
    global p54
    if v63:
        v63 = False
        p63 = s_63_55
        ny6(x63)
    if v54:
        v54 = False
        p54 = s_54_55
        wx7(x54)
def e_55_12():
    global v47
    global p47
    global v54
    global p54
    if v47:
        v47 = False
        p47 = s_47_55
        sy6(x47)
    if v54:
        v54 = False
        p54 = s_54_55
        wx7(x54)
def e_55_13():
    global v63
    global p63
    global v47
    global p47
    global v54
    global p54
    if v63:
        v63 = False
        p63 = s_63_55
        ny6(x63)
    if v47:
        v47 = False
        p47 = s_47_55
        sy6(x47)
    if v54:
        v54 = False
        p54 = s_54_55
        wx7(x54)
def e_56_2():
    global v57
    global p57
    if v57:
        v57 = False
        p57 = s_57_56
        ex0(x57)
def e_56_4():
    global v48
    global p48
    if v48:
        v48 = False
        p48 = s_48_56
        sy7(x48)
def e_56_6():
    global v57
    global p57
    global v48
    global p48
    if v57:
        v57 = False
        p57 = s_57_56
        ex0(x57)
    if v48:
        v48 = False
        p48 = s_48_56
        sy7(x48)
def e_57_2():
    global v58
    global p58
    if v58:
        v58 = False
        p58 = s_58_57
        ex1(x58)
def e_57_4():
    global v49
    global p49
    if v49:
        v49 = False
        p49 = s_49_57
        sy7(x49)
def e_57_6():
    global v58
    global p58
    global v49
    global p49
    if v58:
        v58 = False
        p58 = s_58_57
        ex1(x58)
    if v49:
        v49 = False
        p49 = s_49_57
        sy7(x49)
def e_57_8():
    global v56
    global p56
    if v56:
        v56 = False
        p56 = s_56_57
        wx1(x56)
def e_57_10():
    global v58
    global p58
    global v56
    global p56
    if v58:
        v58 = False
        p58 = s_58_57
        ex1(x58)
    if v56:
        v56 = False
        p56 = s_56_57
        wx1(x56)
def e_57_12():
    global v49
    global p49
    global v56
    global p56
    if v49:
        v49 = False
        p49 = s_49_57
        sy7(x49)
    if v56:
        v56 = False
        p56 = s_56_57
        wx1(x56)
def e_57_14():
    global v58
    global p58
    global v49
    global p49
    global v56
    global p56
    if v58:
        v58 = False
        p58 = s_58_57
        ex1(x58)
    if v49:
        v49 = False
        p49 = s_49_57
        sy7(x49)
    if v56:
        v56 = False
        p56 = s_56_57
        wx1(x56)
def e_58_2():
    global v59
    global p59
    if v59:
        v59 = False
        p59 = s_59_58
        ex2(x59)
def e_58_4():
    global v50
    global p50
    if v50:
        v50 = False
        p50 = s_50_58
        sy7(x50)
def e_58_6():
    global v59
    global p59
    global v50
    global p50
    if v59:
        v59 = False
        p59 = s_59_58
        ex2(x59)
    if v50:
        v50 = False
        p50 = s_50_58
        sy7(x50)
def e_58_8():
    global v57
    global p57
    if v57:
        v57 = False
        p57 = s_57_58
        wx2(x57)
def e_58_10():
    global v59
    global p59
    global v57
    global p57
    if v59:
        v59 = False
        p59 = s_59_58
        ex2(x59)
    if v57:
        v57 = False
        p57 = s_57_58
        wx2(x57)
def e_58_12():
    global v50
    global p50
    global v57
    global p57
    if v50:
        v50 = False
        p50 = s_50_58
        sy7(x50)
    if v57:
        v57 = False
        p57 = s_57_58
        wx2(x57)
def e_58_14():
    global v59
    global p59
    global v50
    global p50
    global v57
    global p57
    if v59:
        v59 = False
        p59 = s_59_58
        ex2(x59)
    if v50:
        v50 = False
        p50 = s_50_58
        sy7(x50)
    if v57:
        v57 = False
        p57 = s_57_58
        wx2(x57)
def e_59_2():
    global v60
    global p60
    if v60:
        v60 = False
        p60 = s_60_59
        ex3(x60)
def e_59_4():
    global v51
    global p51
    if v51:
        v51 = False
        p51 = s_51_59
        sy7(x51)
def e_59_6():
    global v60
    global p60
    global v51
    global p51
    if v60:
        v60 = False
        p60 = s_60_59
        ex3(x60)
    if v51:
        v51 = False
        p51 = s_51_59
        sy7(x51)
def e_59_8():
    global v58
    global p58
    if v58:
        v58 = False
        p58 = s_58_59
        wx3(x58)
def e_59_10():
    global v60
    global p60
    global v58
    global p58
    if v60:
        v60 = False
        p60 = s_60_59
        ex3(x60)
    if v58:
        v58 = False
        p58 = s_58_59
        wx3(x58)
def e_59_12():
    global v51
    global p51
    global v58
    global p58
    if v51:
        v51 = False
        p51 = s_51_59
        sy7(x51)
    if v58:
        v58 = False
        p58 = s_58_59
        wx3(x58)
def e_59_14():
    global v60
    global p60
    global v51
    global p51
    global v58
    global p58
    if v60:
        v60 = False
        p60 = s_60_59
        ex3(x60)
    if v51:
        v51 = False
        p51 = s_51_59
        sy7(x51)
    if v58:
        v58 = False
        p58 = s_58_59
        wx3(x58)
def e_60_2():
    global v61
    global p61
    if v61:
        v61 = False
        p61 = s_61_60
        ex4(x61)
def e_60_4():
    global v52
    global p52
    if v52:
        v52 = False
        p52 = s_52_60
        sy7(x52)
def e_60_6():
    global v61
    global p61
    global v52
    global p52
    if v61:
        v61 = False
        p61 = s_61_60
        ex4(x61)
    if v52:
        v52 = False
        p52 = s_52_60
        sy7(x52)
def e_60_8():
    global v59
    global p59
    if v59:
        v59 = False
        p59 = s_59_60
        wx4(x59)
def e_60_10():
    global v61
    global p61
    global v59
    global p59
    if v61:
        v61 = False
        p61 = s_61_60
        ex4(x61)
    if v59:
        v59 = False
        p59 = s_59_60
        wx4(x59)
def e_60_12():
    global v52
    global p52
    global v59
    global p59
    if v52:
        v52 = False
        p52 = s_52_60
        sy7(x52)
    if v59:
        v59 = False
        p59 = s_59_60
        wx4(x59)
def e_60_14():
    global v61
    global p61
    global v52
    global p52
    global v59
    global p59
    if v61:
        v61 = False
        p61 = s_61_60
        ex4(x61)
    if v52:
        v52 = False
        p52 = s_52_60
        sy7(x52)
    if v59:
        v59 = False
        p59 = s_59_60
        wx4(x59)
def e_61_2():
    global v62
    global p62
    if v62:
        v62 = False
        p62 = s_62_61
        ex5(x62)
def e_61_4():
    global v53
    global p53
    if v53:
        v53 = False
        p53 = s_53_61
        sy7(x53)
def e_61_6():
    global v62
    global p62
    global v53
    global p53
    if v62:
        v62 = False
        p62 = s_62_61
        ex5(x62)
    if v53:
        v53 = False
        p53 = s_53_61
        sy7(x53)
def e_61_8():
    global v60
    global p60
    if v60:
        v60 = False
        p60 = s_60_61
        wx5(x60)
def e_61_10():
    global v62
    global p62
    global v60
    global p60
    if v62:
        v62 = False
        p62 = s_62_61
        ex5(x62)
    if v60:
        v60 = False
        p60 = s_60_61
        wx5(x60)
def e_61_12():
    global v53
    global p53
    global v60
    global p60
    if v53:
        v53 = False
        p53 = s_53_61
        sy7(x53)
    if v60:
        v60 = False
        p60 = s_60_61
        wx5(x60)
def e_61_14():
    global v62
    global p62
    global v53
    global p53
    global v60
    global p60
    if v62:
        v62 = False
        p62 = s_62_61
        ex5(x62)
    if v53:
        v53 = False
        p53 = s_53_61
        sy7(x53)
    if v60:
        v60 = False
        p60 = s_60_61
        wx5(x60)
def e_62_2():
    global v63
    global p63
    if v63:
        v63 = False
        p63 = s_63_62
        ex6(x63)
def e_62_4():
    global v54
    global p54
    if v54:
        v54 = False
        p54 = s_54_62
        sy7(x54)
def e_62_6():
    global v63
    global p63
    global v54
    global p54
    if v63:
        v63 = False
        p63 = s_63_62
        ex6(x63)
    if v54:
        v54 = False
        p54 = s_54_62
        sy7(x54)
def e_62_8():
    global v61
    global p61
    if v61:
        v61 = False
        p61 = s_61_62
        wx6(x61)
def e_62_10():
    global v63
    global p63
    global v61
    global p61
    if v63:
        v63 = False
        p63 = s_63_62
        ex6(x63)
    if v61:
        v61 = False
        p61 = s_61_62
        wx6(x61)
def e_62_12():
    global v54
    global p54
    global v61
    global p61
    if v54:
        v54 = False
        p54 = s_54_62
        sy7(x54)
    if v61:
        v61 = False
        p61 = s_61_62
        wx6(x61)
def e_62_14():
    global v63
    global p63
    global v54
    global p54
    global v61
    global p61
    if v63:
        v63 = False
        p63 = s_63_62
        ex6(x63)
    if v54:
        v54 = False
        p54 = s_54_62
        sy7(x54)
    if v61:
        v61 = False
        p61 = s_61_62
        wx6(x61)
def e_63_4():
    global v55
    global p55
    if v55:
        v55 = False
        p55 = s_55_63
        sy7(x55)
def e_63_8():
    global v62
    global p62
    if v62:
        v62 = False
        p62 = s_62_63
        wx7(x62)
def e_63_12():
    global v55
    global p55
    global v62
    global p62
    if v55:
        v55 = False
        p55 = s_55_63
        sy7(x55)
    if v62:
        v62 = False
        p62 = s_62_63
        wx7(x62)
DISPATCH = [
    [noop_exp, e_0_1, e_0_2, e_0_3],
    [noop_exp, e_1_1, e_1_2, e_1_3, None, None, None, None, e_1_8, e_1_9, e_1_10, e_1_11],
    [noop_exp, e_2_1, e_2_2, e_2_3, None, None, None, None, e_2_8, e_2_9, e_2_10, e_2_11],
    [noop_exp, e_3_1, e_3_2, e_3_3, None, None, None, None, e_3_8, e_3_9, e_3_10, e_3_11],
    [noop_exp, e_4_1, e_4_2, e_4_3, None, None, None, None, e_4_8, e_4_9, e_4_10, e_4_11],
    [noop_exp, e_5_1, e_5_2, e_5_3, None, None, None, None, e_5_8, e_5_9, e_5_10, e_5_11],
    [noop_exp, e_6_1, e_6_2, e_6_3, None, None, None, None, e_6_8, e_6_9, e_6_10, e_6_11],
    [noop_exp, e_7_1, None, None, None, None, None, None, e_7_8, e_7_9],
    [noop_exp, e_8_1, e_8_2, e_8_3, e_8_4, e_8_5, e_8_6, e_8_7],
    [noop_exp, e_9_1, e_9_2, e_9_3, e_9_4, e_9_5, e_9_6, e_9_7, e_9_8, e_9_9, e_9_10, e_9_11, e_9_12, e_9_13, e_9_14, e_9_15],
    [noop_exp, e_10_1, e_10_2, e_10_3, e_10_4, e_10_5, e_10_6, e_10_7, e_10_8, e_10_9, e_10_10, e_10_11, e_10_12, e_10_13, e_10_14, e_10_15],
    [noop_exp, e_11_1, e_11_2, e_11_3, e_11_4, e_11_5, e_11_6, e_11_7, e_11_8, e_11_9, e_11_10, e_11_11, e_11_12, e_11_13, e_11_14, e_11_15],
    [noop_exp, e_12_1, e_12_2, e_12_3, e_12_4, e_12_5, e_12_6, e_12_7, e_12_8, e_12_9, e_12_10, e_12_11, e_12_12, e_12_13, e_12_14, e_12_15],
    [noop_exp, e_13_1, e_13_2, e_13_3, e_13_4, e_13_5, e_13_6, e_13_7, e_13_8, e_13_9, e_13_10, e_13_11, e_13_12, e_13_13, e_13_14, e_13_15],
    [noop_exp, e_14_1, e_14_2, e_14_3, e_14_4, e_14_5, e_14_6, e_14_7, e_14_8, e_14_9, e_14_10, e_14_11, e_14_12, e_14_13, e_14_14, e_14_15],
    [noop_exp, e_15_1, None, None, e_15_4, e_15_5, None, None, e_15_8, e_15_9, None, None, e_15_12, e_15_13],
    [noop_exp, e_16_1, e_16_2, e_16_3, e_16_4, e_16_5, e_16_6, e_16_7],
    [noop_exp, e_17_1, e_17_2, e_17_3, e_17_4, e_17_5, e_17_6, e_17_7, e_17_8, e_17_9, e_17_10, e_17_11, e_17_12, e_17_13, e_17_14, e_17_15],
    [noop_exp, e_18_1, e_18_2, e_18_3, e_18_4, e_18_5, e_18_6, e_18_7, e_18_8, e_18_9, e_18_10, e_18_11, e_18_12, e_18_13, e_18_14, e_18_15],
    [noop_exp, e_19_1, e_19_2, e_19_3, e_19_4, e_19_5, e_19_6, e_19_7, e_19_8, e_19_9, e_19_10, e_19_11, e_19_12, e_19_13, e_19_14, e_19_15],
    [noop_exp, e_20_1, e_20_2, e_20_3, e_20_4, e_20_5, e_20_6, e_20_7, e_20_8, e_20_9, e_20_10, e_20_11, e_20_12, e_20_13, e_20_14, e_20_15],
    [noop_exp, e_21_1, e_21_2, e_21_3, e_21_4, e_21_5, e_21_6, e_21_7, e_21_8, e_21_9, e_21_10, e_21_11, e_21_12, e_21_13, e_21_14, e_21_15],
    [noop_exp, e_22_1, e_22_2, e_22_3, e_22_4, e_22_5, e_22_6, e_22_7, e_22_8, e_22_9, e_22_10, e_22_11, e_22_12, e_22_13, e_22_14, e_22_15],
    [noop_exp, e_23_1, None, None, e_23_4, e_23_5, None, None, e_23_8, e_23_9, None, None, e_23_12, e_23_13],
    [noop_exp, e_24_1, e_24_2, e_24_3, e_24_4, e_24_5, e_24_6, e_24_7],
    [noop_exp, e_25_1, e_25_2, e_25_3, e_25_4, e_25_5, e_25_6, e_25_7, e_25_8, e_25_9, e_25_10, e_25_11, e_25_12, e_25_13, e_25_14, e_25_15],
    [noop_exp, e_26_1, e_26_2, e_26_3, e_26_4, e_26_5, e_26_6, e_26_7, e_26_8, e_26_9, e_26_10, e_26_11, e_26_12, e_26_13, e_26_14, e_26_15],
    [noop_exp, e_27_1, e_27_2, e_27_3, e_27_4, e_27_5, e_27_6, e_27_7, e_27_8, e_27_9, e_27_10, e_27_11, e_27_12, e_27_13, e_27_14, e_27_15],
    [noop_exp, e_28_1, e_28_2, e_28_3, e_28_4, e_28_5, e_28_6, e_28_7, e_28_8, e_28_9, e_28_10, e_28_11, e_28_12, e_28_13, e_28_14, e_28_15],
    [noop_exp, e_29_1, e_29_2, e_29_3, e_29_4, e_29_5, e_29_6, e_29_7, e_29_8, e_29_9, e_29_10, e_29_11, e_29_12, e_29_13, e_29_14, e_29_15],
    [noop_exp, e_30_1, e_30_2, e_30_3, e_30_4, e_30_5, e_30_6, e_30_7, e_30_8, e_30_9, e_30_10, e_30_11, e_30_12, e_30_13, e_30_14, e_30_15],
    [noop_exp, e_31_1, None, None, e_31_4, e_31_5, None, None, e_31_8, e_31_9, None, None, e_31_12, e_31_13],
    [noop_exp, e_32_1, e_32_2, e_32_3, e_32_4, e_32_5, e_32_6, e_32_7],
    [noop_exp, e_33_1, e_33_2, e_33_3, e_33_4, e_33_5, e_33_6, e_33_7, e_33_8, e_33_9, e_33_10, e_33_11, e_33_12, e_33_13, e_33_14, e_33_15],
    [noop_exp, e_34_1, e_34_2, e_34_3, e_34_4, e_34_5, e_34_6, e_34_7, e_34_8, e_34_9, e_34_10, e_34_11, e_34_12, e_34_13, e_34_14, e_34_15],
    [noop_exp, e_35_1, e_35_2, e_35_3, e_35_4, e_35_5, e_35_6, e_35_7, e_35_8, e_35_9, e_35_10, e_35_11, e_35_12, e_35_13, e_35_14, e_35_15],
    [noop_exp, e_36_1, e_36_2, e_36_3, e_36_4, e_36_5, e_36_6, e_36_7, e_36_8, e_36_9, e_36_10, e_36_11, e_36_12, e_36_13, e_36_14, e_36_15],
    [noop_exp, e_37_1, e_37_2, e_37_3, e_37_4, e_37_5, e_37_6, e_37_7, e_37_8, e_37_9, e_37_10, e_37_11, e_37_12, e_37_13, e_37_14, e_37_15],
    [noop_exp, e_38_1, e_38_2, e_38_3, e_38_4, e_38_5, e_38_6, e_38_7, e_38_8, e_38_9, e_38_10, e_38_11, e_38_12, e_38_13, e_38_14, e_38_15],
    [noop_exp, e_39_1, None, None, e_39_4, e_39_5, None, None, e_39_8, e_39_9, None, None, e_39_12, e_39_13],
    [noop_exp, e_40_1, e_40_2, e_40_3, e_40_4, e_40_5, e_40_6, e_40_7],
    [noop_exp, e_41_1, e_41_2, e_41_3, e_41_4, e_41_5, e_41_6, e_41_7, e_41_8, e_41_9, e_41_10, e_41_11, e_41_12, e_41_13, e_41_14, e_41_15],
    [noop_exp, e_42_1, e_42_2, e_42_3, e_42_4, e_42_5, e_42_6, e_42_7, e_42_8, e_42_9, e_42_10, e_42_11, e_42_12, e_42_13, e_42_14, e_42_15],
    [noop_exp, e_43_1, e_43_2, e_43_3, e_43_4, e_43_5, e_43_6, e_43_7, e_43_8, e_43_9, e_43_10, e_43_11, e_43_12, e_43_13, e_43_14, e_43_15],
    [noop_exp, e_44_1, e_44_2, e_44_3, e_44_4, e_44_5, e_44_6, e_44_7, e_44_8, e_44_9, e_44_10, e_44_11, e_44_12, e_44_13, e_44_14, e_44_15],
    [noop_exp, e_45_1, e_45_2, e_45_3, e_45_4, e_45_5, e_45_6, e_45_7, e_45_8, e_45_9, e_45_10, e_45_11, e_45_12, e_45_13, e_45_14, e_45_15],
    [noop_exp, e_46_1, e_46_2, e_46_3, e_46_4, e_46_5, e_46_6, e_46_7, e_46_8, e_46_9, e_46_10, e_46_11, e_46_12, e_46_13, e_46_14, e_46_15],
    [noop_exp, e_47_1, None, None, e_47_4, e_47_5, None, None, e_47_8, e_47_9, None, None, e_47_12, e_47_13],
    [noop_exp, e_48_1, e_48_2, e_48_3, e_48_4, e_48_5, e_48_6, e_48_7],
    [noop_exp, e_49_1, e_49_2, e_49_3, e_49_4, e_49_5, e_49_6, e_49_7, e_49_8, e_49_9, e_49_10, e_49_11, e_49_12, e_49_13, e_49_14, e_49_15],
    [noop_exp, e_50_1, e_50_2, e_50_3, e_50_4, e_50_5, e_50_6, e_50_7, e_50_8, e_50_9, e_50_10, e_50_11, e_50_12, e_50_13, e_50_14, e_50_15],
    [noop_exp, e_51_1, e_51_2, e_51_3, e_51_4, e_51_5, e_51_6, e_51_7, e_51_8, e_51_9, e_51_10, e_51_11, e_51_12, e_51_13, e_51_14, e_51_15],
    [noop_exp, e_52_1, e_52_2, e_52_3, e_52_4, e_52_5, e_52_6, e_52_7, e_52_8, e_52_9, e_52_10, e_52_11, e_52_12, e_52_13, e_52_14, e_52_15],
    [noop_exp, e_53_1, e_53_2, e_53_3, e_53_4, e_53_5, e_53_6, e_53_7, e_53_8, e_53_9, e_53_10, e_53_11, e_53_12, e_53_13, e_53_14, e_53_15],
    [noop_exp, e_54_1, e_54_2, e_54_3, e_54_4, e_54_5, e_54_6, e_54_7, e_54_8, e_54_9, e_54_10, e_54_11, e_54_12, e_54_13, e_54_14, e_54_15],
    [noop_exp, e_55_1, None, None, e_55_4, e_55_5, None, None, e_55_8, e_55_9, None, None, e_55_12, e_55_13],
    [noop_exp, None, e_56_2, None, e_56_4, None, e_56_6],
    [noop_exp, None, e_57_2, None, e_57_4, None, e_57_6, None, e_57_8, None, e_57_10, None, e_57_12, None, e_57_14],
    [noop_exp, None, e_58_2, None, e_58_4, None, e_58_6, None, e_58_8, None, e_58_10, None, e_58_12, None, e_58_14],
    [noop_exp, None, e_59_2, None, e_59_4, None, e_59_6, None, e_59_8, None, e_59_10, None, e_59_12, None, e_59_14],
    [noop_exp, None, e_60_2, None, e_60_4, None, e_60_6, None, e_60_8, None, e_60_10, None, e_60_12, None, e_60_14],
    [noop_exp, None, e_61_2, None, e_61_4, None, e_61_6, None, e_61_8, None, e_61_10, None, e_61_12, None, e_61_14],
    [noop_exp, None, e_62_2, None, e_62_4, None, e_62_6, None, e_62_8, None, e_62_10, None, e_62_12, None, e_62_14],
    [noop_exp, None, None, None, e_63_4, None, None, None, e_63_8, None, None, None, e_63_12],
]

def sd_0():
    global v0
    global p0
    v0 = False
    p0 = hit_goal
    q0.append(x0)
def sd_1():
    global v1
    global p1
    v1 = False
    p1 = hit_goal
    q0.append(x1)
def sd_2():
    global v2
    global p2
    v2 = False
    p2 = hit_goal
    q0.append(x2)
def sd_3():
    global v3
    global p3
    v3 = False
    p3 = hit_goal
    q0.append(x3)
def sd_4():
    global v4
    global p4
    v4 = False
    p4 = hit_goal
    q0.append(x4)
def sd_5():
    global v5
    global p5
    v5 = False
    p5 = hit_goal
    q0.append(x5)
def sd_6():
    global v6
    global p6
    v6 = False
    p6 = hit_goal
    q0.append(x6)
def sd_7():
    global v7
    global p7
    v7 = False
    p7 = hit_goal
    q0.append(x7)
def sd_8():
    global v8
    global p8
    v8 = False
    p8 = hit_goal
    q0.append(x8)
def sd_9():
    global v9
    global p9
    v9 = False
    p9 = hit_goal
    q0.append(x9)
def sd_10():
    global v10
    global p10
    v10 = False
    p10 = hit_goal
    q0.append(x10)
def sd_11():
    global v11
    global p11
    v11 = False
    p11 = hit_goal
    q0.append(x11)
def sd_12():
    global v12
    global p12
    v12 = False
    p12 = hit_goal
    q0.append(x12)
def sd_13():
    global v13
    global p13
    v13 = False
    p13 = hit_goal
    q0.append(x13)
def sd_14():
    global v14
    global p14
    v14 = False
    p14 = hit_goal
    q0.append(x14)
def sd_15():
    global v15
    global p15
    v15 = False
    p15 = hit_goal
    q0.append(x15)
def sd_16():
    global v16
    global p16
    v16 = False
    p16 = hit_goal
    q0.append(x16)
def sd_17():
    global v17
    global p17
    v17 = False
    p17 = hit_goal
    q0.append(x17)
def sd_18():
    global v18
    global p18
    v18 = False
    p18 = hit_goal
    q0.append(x18)
def sd_19():
    global v19
    global p19
    v19 = False
    p19 = hit_goal
    q0.append(x19)
def sd_20():
    global v20
    global p20
    v20 = False
    p20 = hit_goal
    q0.append(x20)
def sd_21():
    global v21
    global p21
    v21 = False
    p21 = hit_goal
    q0.append(x21)
def sd_22():
    global v22
    global p22
    v22 = False
    p22 = hit_goal
    q0.append(x22)
def sd_23():
    global v23
    global p23
    v23 = False
    p23 = hit_goal
    q0.append(x23)
def sd_24():
    global v24
    global p24
    v24 = False
    p24 = hit_goal
    q0.append(x24)
def sd_25():
    global v25
    global p25
    v25 = False
    p25 = hit_goal
    q0.append(x25)
def sd_26():
    global v26
    global p26
    v26 = False
    p26 = hit_goal
    q0.append(x26)
def sd_27():
    global v27
    global p27
    v27 = False
    p27 = hit_goal
    q0.append(x27)
def sd_28():
    global v28
    global p28
    v28 = False
    p28 = hit_goal
    q0.append(x28)
def sd_29():
    global v29
    global p29
    v29 = False
    p29 = hit_goal
    q0.append(x29)
def sd_30():
    global v30
    global p30
    v30 = False
    p30 = hit_goal
    q0.append(x30)
def sd_31():
    global v31
    global p31
    v31 = False
    p31 = hit_goal
    q0.append(x31)
def sd_32():
    global v32
    global p32
    v32 = False
    p32 = hit_goal
    q0.append(x32)
def sd_33():
    global v33
    global p33
    v33 = False
    p33 = hit_goal
    q0.append(x33)
def sd_34():
    global v34
    global p34
    v34 = False
    p34 = hit_goal
    q0.append(x34)
def sd_35():
    global v35
    global p35
    v35 = False
    p35 = hit_goal
    q0.append(x35)
def sd_36():
    global v36
    global p36
    v36 = False
    p36 = hit_goal
    q0.append(x36)
def sd_37():
    global v37
    global p37
    v37 = False
    p37 = hit_goal
    q0.append(x37)
def sd_38():
    global v38
    global p38
    v38 = False
    p38 = hit_goal
    q0.append(x38)
def sd_39():
    global v39
    global p39
    v39 = False
    p39 = hit_goal
    q0.append(x39)
def sd_40():
    global v40
    global p40
    v40 = False
    p40 = hit_goal
    q0.append(x40)
def sd_41():
    global v41
    global p41
    v41 = False
    p41 = hit_goal
    q0.append(x41)
def sd_42():
    global v42
    global p42
    v42 = False
    p42 = hit_goal
    q0.append(x42)
def sd_43():
    global v43
    global p43
    v43 = False
    p43 = hit_goal
    q0.append(x43)
def sd_44():
    global v44
    global p44
    v44 = False
    p44 = hit_goal
    q0.append(x44)
def sd_45():
    global v45
    global p45
    v45 = False
    p45 = hit_goal
    q0.append(x45)
def sd_46():
    global v46
    global p46
    v46 = False
    p46 = hit_goal
    q0.append(x46)
def sd_47():
    global v47
    global p47
    v47 = False
    p47 = hit_goal
    q0.append(x47)
def sd_48():
    global v48
    global p48
    v48 = False
    p48 = hit_goal
    q0.append(x48)
def sd_49():
    global v49
    global p49
    v49 = False
    p49 = hit_goal
    q0.append(x49)
def sd_50():
    global v50
    global p50
    v50 = False
    p50 = hit_goal
    q0.append(x50)
def sd_51():
    global v51
    global p51
    v51 = False
    p51 = hit_goal
    q0.append(x51)
def sd_52():
    global v52
    global p52
    v52 = False
    p52 = hit_goal
    q0.append(x52)
def sd_53():
    global v53
    global p53
    v53 = False
    p53 = hit_goal
    q0.append(x53)
def sd_54():
    global v54
    global p54
    v54 = False
    p54 = hit_goal
    q0.append(x54)
def sd_55():
    global v55
    global p55
    v55 = False
    p55 = hit_goal
    q0.append(x55)
def sd_56():
    global v56
    global p56
    v56 = False
    p56 = hit_goal
    q0.append(x56)
def sd_57():
    global v57
    global p57
    v57 = False
    p57 = hit_goal
    q0.append(x57)
def sd_58():
    global v58
    global p58
    v58 = False
    p58 = hit_goal
    q0.append(x58)
def sd_59():
    global v59
    global p59
    v59 = False
    p59 = hit_goal
    q0.append(x59)
def sd_60():
    global v60
    global p60
    v60 = False
    p60 = hit_goal
    q0.append(x60)
def sd_61():
    global v61
    global p61
    v61 = False
    p61 = hit_goal
    q0.append(x61)
def sd_62():
    global v62
    global p62
    v62 = False
    p62 = hit_goal
    q0.append(x62)
def sd_63():
    global v63
    global p63
    v63 = False
    p63 = hit_goal
    q0.append(x63)
START_DST = [sd_0, sd_1, sd_2, sd_3, sd_4, sd_5, sd_6, sd_7, sd_8, sd_9, sd_10, sd_11, sd_12, sd_13, sd_14, sd_15, sd_16, sd_17, sd_18, sd_19, sd_20, sd_21, sd_22, sd_23, sd_24, sd_25, sd_26, sd_27, sd_28, sd_29, sd_30, sd_31, sd_32, sd_33, sd_34, sd_35, sd_36, sd_37, sd_38, sd_39, sd_40, sd_41, sd_42, sd_43, sd_44, sd_45, sd_46, sd_47, sd_48, sd_49, sd_50, sd_51, sd_52, sd_53, sd_54, sd_55, sd_56, sd_57, sd_58, sd_59, sd_60, sd_61, sd_62, sd_63]
def as_0():
    global saved_x
    global x0
    saved_x = x0
    x0 = stop_bfs
def as_1():
    global saved_x
    global x1
    saved_x = x1
    x1 = stop_bfs
def as_2():
    global saved_x
    global x2
    saved_x = x2
    x2 = stop_bfs
def as_3():
    global saved_x
    global x3
    saved_x = x3
    x3 = stop_bfs
def as_4():
    global saved_x
    global x4
    saved_x = x4
    x4 = stop_bfs
def as_5():
    global saved_x
    global x5
    saved_x = x5
    x5 = stop_bfs
def as_6():
    global saved_x
    global x6
    saved_x = x6
    x6 = stop_bfs
def as_7():
    global saved_x
    global x7
    saved_x = x7
    x7 = stop_bfs
def as_8():
    global saved_x
    global x8
    saved_x = x8
    x8 = stop_bfs
def as_9():
    global saved_x
    global x9
    saved_x = x9
    x9 = stop_bfs
def as_10():
    global saved_x
    global x10
    saved_x = x10
    x10 = stop_bfs
def as_11():
    global saved_x
    global x11
    saved_x = x11
    x11 = stop_bfs
def as_12():
    global saved_x
    global x12
    saved_x = x12
    x12 = stop_bfs
def as_13():
    global saved_x
    global x13
    saved_x = x13
    x13 = stop_bfs
def as_14():
    global saved_x
    global x14
    saved_x = x14
    x14 = stop_bfs
def as_15():
    global saved_x
    global x15
    saved_x = x15
    x15 = stop_bfs
def as_16():
    global saved_x
    global x16
    saved_x = x16
    x16 = stop_bfs
def as_17():
    global saved_x
    global x17
    saved_x = x17
    x17 = stop_bfs
def as_18():
    global saved_x
    global x18
    saved_x = x18
    x18 = stop_bfs
def as_19():
    global saved_x
    global x19
    saved_x = x19
    x19 = stop_bfs
def as_20():
    global saved_x
    global x20
    saved_x = x20
    x20 = stop_bfs
def as_21():
    global saved_x
    global x21
    saved_x = x21
    x21 = stop_bfs
def as_22():
    global saved_x
    global x22
    saved_x = x22
    x22 = stop_bfs
def as_23():
    global saved_x
    global x23
    saved_x = x23
    x23 = stop_bfs
def as_24():
    global saved_x
    global x24
    saved_x = x24
    x24 = stop_bfs
def as_25():
    global saved_x
    global x25
    saved_x = x25
    x25 = stop_bfs
def as_26():
    global saved_x
    global x26
    saved_x = x26
    x26 = stop_bfs
def as_27():
    global saved_x
    global x27
    saved_x = x27
    x27 = stop_bfs
def as_28():
    global saved_x
    global x28
    saved_x = x28
    x28 = stop_bfs
def as_29():
    global saved_x
    global x29
    saved_x = x29
    x29 = stop_bfs
def as_30():
    global saved_x
    global x30
    saved_x = x30
    x30 = stop_bfs
def as_31():
    global saved_x
    global x31
    saved_x = x31
    x31 = stop_bfs
def as_32():
    global saved_x
    global x32
    saved_x = x32
    x32 = stop_bfs
def as_33():
    global saved_x
    global x33
    saved_x = x33
    x33 = stop_bfs
def as_34():
    global saved_x
    global x34
    saved_x = x34
    x34 = stop_bfs
def as_35():
    global saved_x
    global x35
    saved_x = x35
    x35 = stop_bfs
def as_36():
    global saved_x
    global x36
    saved_x = x36
    x36 = stop_bfs
def as_37():
    global saved_x
    global x37
    saved_x = x37
    x37 = stop_bfs
def as_38():
    global saved_x
    global x38
    saved_x = x38
    x38 = stop_bfs
def as_39():
    global saved_x
    global x39
    saved_x = x39
    x39 = stop_bfs
def as_40():
    global saved_x
    global x40
    saved_x = x40
    x40 = stop_bfs
def as_41():
    global saved_x
    global x41
    saved_x = x41
    x41 = stop_bfs
def as_42():
    global saved_x
    global x42
    saved_x = x42
    x42 = stop_bfs
def as_43():
    global saved_x
    global x43
    saved_x = x43
    x43 = stop_bfs
def as_44():
    global saved_x
    global x44
    saved_x = x44
    x44 = stop_bfs
def as_45():
    global saved_x
    global x45
    saved_x = x45
    x45 = stop_bfs
def as_46():
    global saved_x
    global x46
    saved_x = x46
    x46 = stop_bfs
def as_47():
    global saved_x
    global x47
    saved_x = x47
    x47 = stop_bfs
def as_48():
    global saved_x
    global x48
    saved_x = x48
    x48 = stop_bfs
def as_49():
    global saved_x
    global x49
    saved_x = x49
    x49 = stop_bfs
def as_50():
    global saved_x
    global x50
    saved_x = x50
    x50 = stop_bfs
def as_51():
    global saved_x
    global x51
    saved_x = x51
    x51 = stop_bfs
def as_52():
    global saved_x
    global x52
    saved_x = x52
    x52 = stop_bfs
def as_53():
    global saved_x
    global x53
    saved_x = x53
    x53 = stop_bfs
def as_54():
    global saved_x
    global x54
    saved_x = x54
    x54 = stop_bfs
def as_55():
    global saved_x
    global x55
    saved_x = x55
    x55 = stop_bfs
def as_56():
    global saved_x
    global x56
    saved_x = x56
    x56 = stop_bfs
def as_57():
    global saved_x
    global x57
    saved_x = x57
    x57 = stop_bfs
def as_58():
    global saved_x
    global x58
    saved_x = x58
    x58 = stop_bfs
def as_59():
    global saved_x
    global x59
    saved_x = x59
    x59 = stop_bfs
def as_60():
    global saved_x
    global x60
    saved_x = x60
    x60 = stop_bfs
def as_61():
    global saved_x
    global x61
    saved_x = x61
    x61 = stop_bfs
def as_62():
    global saved_x
    global x62
    saved_x = x62
    x62 = stop_bfs
def as_63():
    global saved_x
    global x63
    saved_x = x63
    x63 = stop_bfs
ARM_SRC = [as_0, as_1, as_2, as_3, as_4, as_5, as_6, as_7, as_8, as_9, as_10, as_11, as_12, as_13, as_14, as_15, as_16, as_17, as_18, as_19, as_20, as_21, as_22, as_23, as_24, as_25, as_26, as_27, as_28, as_29, as_30, as_31, as_32, as_33, as_34, as_35, as_36, as_37, as_38, as_39, as_40, as_41, as_42, as_43, as_44, as_45, as_46, as_47, as_48, as_49, as_50, as_51, as_52, as_53, as_54, as_55, as_56, as_57, as_58, as_59, as_60, as_61, as_62, as_63]
def ds_0():
    global x0
    x0 = saved_x
def ds_1():
    global x1
    x1 = saved_x
def ds_2():
    global x2
    x2 = saved_x
def ds_3():
    global x3
    x3 = saved_x
def ds_4():
    global x4
    x4 = saved_x
def ds_5():
    global x5
    x5 = saved_x
def ds_6():
    global x6
    x6 = saved_x
def ds_7():
    global x7
    x7 = saved_x
def ds_8():
    global x8
    x8 = saved_x
def ds_9():
    global x9
    x9 = saved_x
def ds_10():
    global x10
    x10 = saved_x
def ds_11():
    global x11
    x11 = saved_x
def ds_12():
    global x12
    x12 = saved_x
def ds_13():
    global x13
    x13 = saved_x
def ds_14():
    global x14
    x14 = saved_x
def ds_15():
    global x15
    x15 = saved_x
def ds_16():
    global x16
    x16 = saved_x
def ds_17():
    global x17
    x17 = saved_x
def ds_18():
    global x18
    x18 = saved_x
def ds_19():
    global x19
    x19 = saved_x
def ds_20():
    global x20
    x20 = saved_x
def ds_21():
    global x21
    x21 = saved_x
def ds_22():
    global x22
    x22 = saved_x
def ds_23():
    global x23
    x23 = saved_x
def ds_24():
    global x24
    x24 = saved_x
def ds_25():
    global x25
    x25 = saved_x
def ds_26():
    global x26
    x26 = saved_x
def ds_27():
    global x27
    x27 = saved_x
def ds_28():
    global x28
    x28 = saved_x
def ds_29():
    global x29
    x29 = saved_x
def ds_30():
    global x30
    x30 = saved_x
def ds_31():
    global x31
    x31 = saved_x
def ds_32():
    global x32
    x32 = saved_x
def ds_33():
    global x33
    x33 = saved_x
def ds_34():
    global x34
    x34 = saved_x
def ds_35():
    global x35
    x35 = saved_x
def ds_36():
    global x36
    x36 = saved_x
def ds_37():
    global x37
    x37 = saved_x
def ds_38():
    global x38
    x38 = saved_x
def ds_39():
    global x39
    x39 = saved_x
def ds_40():
    global x40
    x40 = saved_x
def ds_41():
    global x41
    x41 = saved_x
def ds_42():
    global x42
    x42 = saved_x
def ds_43():
    global x43
    x43 = saved_x
def ds_44():
    global x44
    x44 = saved_x
def ds_45():
    global x45
    x45 = saved_x
def ds_46():
    global x46
    x46 = saved_x
def ds_47():
    global x47
    x47 = saved_x
def ds_48():
    global x48
    x48 = saved_x
def ds_49():
    global x49
    x49 = saved_x
def ds_50():
    global x50
    x50 = saved_x
def ds_51():
    global x51
    x51 = saved_x
def ds_52():
    global x52
    x52 = saved_x
def ds_53():
    global x53
    x53 = saved_x
def ds_54():
    global x54
    x54 = saved_x
def ds_55():
    global x55
    x55 = saved_x
def ds_56():
    global x56
    x56 = saved_x
def ds_57():
    global x57
    x57 = saved_x
def ds_58():
    global x58
    x58 = saved_x
def ds_59():
    global x59
    x59 = saved_x
def ds_60():
    global x60
    x60 = saved_x
def ds_61():
    global x61
    x61 = saved_x
def ds_62():
    global x62
    x62 = saved_x
def ds_63():
    global x63
    x63 = saved_x
DISARM_SRC = [ds_0, ds_1, ds_2, ds_3, ds_4, ds_5, ds_6, ds_7, ds_8, ds_9, ds_10, ds_11, ds_12, ds_13, ds_14, ds_15, ds_16, ds_17, ds_18, ds_19, ds_20, ds_21, ds_22, ds_23, ds_24, ds_25, ds_26, ds_27, ds_28, ds_29, ds_30, ds_31, ds_32, ds_33, ds_34, ds_35, ds_36, ds_37, ds_38, ds_39, ds_40, ds_41, ds_42, ds_43, ds_44, ds_45, ds_46, ds_47, ds_48, ds_49, ds_50, ds_51, ds_52, ds_53, ds_54, ds_55, ds_56, ds_57, ds_58, ds_59, ds_60, ds_61, ds_62, ds_63]
def sx_0(fn):
    global x0
    x0 = fn
def sx_1(fn):
    global x1
    x1 = fn
def sx_2(fn):
    global x2
    x2 = fn
def sx_3(fn):
    global x3
    x3 = fn
def sx_4(fn):
    global x4
    x4 = fn
def sx_5(fn):
    global x5
    x5 = fn
def sx_6(fn):
    global x6
    x6 = fn
def sx_7(fn):
    global x7
    x7 = fn
def sx_8(fn):
    global x8
    x8 = fn
def sx_9(fn):
    global x9
    x9 = fn
def sx_10(fn):
    global x10
    x10 = fn
def sx_11(fn):
    global x11
    x11 = fn
def sx_12(fn):
    global x12
    x12 = fn
def sx_13(fn):
    global x13
    x13 = fn
def sx_14(fn):
    global x14
    x14 = fn
def sx_15(fn):
    global x15
    x15 = fn
def sx_16(fn):
    global x16
    x16 = fn
def sx_17(fn):
    global x17
    x17 = fn
def sx_18(fn):
    global x18
    x18 = fn
def sx_19(fn):
    global x19
    x19 = fn
def sx_20(fn):
    global x20
    x20 = fn
def sx_21(fn):
    global x21
    x21 = fn
def sx_22(fn):
    global x22
    x22 = fn
def sx_23(fn):
    global x23
    x23 = fn
def sx_24(fn):
    global x24
    x24 = fn
def sx_25(fn):
    global x25
    x25 = fn
def sx_26(fn):
    global x26
    x26 = fn
def sx_27(fn):
    global x27
    x27 = fn
def sx_28(fn):
    global x28
    x28 = fn
def sx_29(fn):
    global x29
    x29 = fn
def sx_30(fn):
    global x30
    x30 = fn
def sx_31(fn):
    global x31
    x31 = fn
def sx_32(fn):
    global x32
    x32 = fn
def sx_33(fn):
    global x33
    x33 = fn
def sx_34(fn):
    global x34
    x34 = fn
def sx_35(fn):
    global x35
    x35 = fn
def sx_36(fn):
    global x36
    x36 = fn
def sx_37(fn):
    global x37
    x37 = fn
def sx_38(fn):
    global x38
    x38 = fn
def sx_39(fn):
    global x39
    x39 = fn
def sx_40(fn):
    global x40
    x40 = fn
def sx_41(fn):
    global x41
    x41 = fn
def sx_42(fn):
    global x42
    x42 = fn
def sx_43(fn):
    global x43
    x43 = fn
def sx_44(fn):
    global x44
    x44 = fn
def sx_45(fn):
    global x45
    x45 = fn
def sx_46(fn):
    global x46
    x46 = fn
def sx_47(fn):
    global x47
    x47 = fn
def sx_48(fn):
    global x48
    x48 = fn
def sx_49(fn):
    global x49
    x49 = fn
def sx_50(fn):
    global x50
    x50 = fn
def sx_51(fn):
    global x51
    x51 = fn
def sx_52(fn):
    global x52
    x52 = fn
def sx_53(fn):
    global x53
    x53 = fn
def sx_54(fn):
    global x54
    x54 = fn
def sx_55(fn):
    global x55
    x55 = fn
def sx_56(fn):
    global x56
    x56 = fn
def sx_57(fn):
    global x57
    x57 = fn
def sx_58(fn):
    global x58
    x58 = fn
def sx_59(fn):
    global x59
    x59 = fn
def sx_60(fn):
    global x60
    x60 = fn
def sx_61(fn):
    global x61
    x61 = fn
def sx_62(fn):
    global x62
    x62 = fn
def sx_63(fn):
    global x63
    x63 = fn
SET_X = [sx_0, sx_1, sx_2, sx_3, sx_4, sx_5, sx_6, sx_7, sx_8, sx_9, sx_10, sx_11, sx_12, sx_13, sx_14, sx_15, sx_16, sx_17, sx_18, sx_19, sx_20, sx_21, sx_22, sx_23, sx_24, sx_25, sx_26, sx_27, sx_28, sx_29, sx_30, sx_31, sx_32, sx_33, sx_34, sx_35, sx_36, sx_37, sx_38, sx_39, sx_40, sx_41, sx_42, sx_43, sx_44, sx_45, sx_46, sx_47, sx_48, sx_49, sx_50, sx_51, sx_52, sx_53, sx_54, sx_55, sx_56, sx_57, sx_58, sx_59, sx_60, sx_61, sx_62, sx_63]
def wf_0():
    p0()
def wf_1():
    p1()
def wf_2():
    p2()
def wf_3():
    p3()
def wf_4():
    p4()
def wf_5():
    p5()
def wf_6():
    p6()
def wf_7():
    p7()
def wf_8():
    p8()
def wf_9():
    p9()
def wf_10():
    p10()
def wf_11():
    p11()
def wf_12():
    p12()
def wf_13():
    p13()
def wf_14():
    p14()
def wf_15():
    p15()
def wf_16():
    p16()
def wf_17():
    p17()
def wf_18():
    p18()
def wf_19():
    p19()
def wf_20():
    p20()
def wf_21():
    p21()
def wf_22():
    p22()
def wf_23():
    p23()
def wf_24():
    p24()
def wf_25():
    p25()
def wf_26():
    p26()
def wf_27():
    p27()
def wf_28():
    p28()
def wf_29():
    p29()
def wf_30():
    p30()
def wf_31():
    p31()
def wf_32():
    p32()
def wf_33():
    p33()
def wf_34():
    p34()
def wf_35():
    p35()
def wf_36():
    p36()
def wf_37():
    p37()
def wf_38():
    p38()
def wf_39():
    p39()
def wf_40():
    p40()
def wf_41():
    p41()
def wf_42():
    p42()
def wf_43():
    p43()
def wf_44():
    p44()
def wf_45():
    p45()
def wf_46():
    p46()
def wf_47():
    p47()
def wf_48():
    p48()
def wf_49():
    p49()
def wf_50():
    p50()
def wf_51():
    p51()
def wf_52():
    p52()
def wf_53():
    p53()
def wf_54():
    p54()
def wf_55():
    p55()
def wf_56():
    p56()
def wf_57():
    p57()
def wf_58():
    p58()
def wf_59():
    p59()
def wf_60():
    p60()
def wf_61():
    p61()
def wf_62():
    p62()
def wf_63():
    p63()
WALK_FROM = [wf_0, wf_1, wf_2, wf_3, wf_4, wf_5, wf_6, wf_7, wf_8, wf_9, wf_10, wf_11, wf_12, wf_13, wf_14, wf_15, wf_16, wf_17, wf_18, wf_19, wf_20, wf_21, wf_22, wf_23, wf_24, wf_25, wf_26, wf_27, wf_28, wf_29, wf_30, wf_31, wf_32, wf_33, wf_34, wf_35, wf_36, wf_37, wf_38, wf_39, wf_40, wf_41, wf_42, wf_43, wf_44, wf_45, wf_46, wf_47, wf_48, wf_49, wf_50, wf_51, wf_52, wf_53, wf_54, wf_55, wf_56, wf_57, wf_58, wf_59, wf_60, wf_61, wf_62, wf_63]
def gp_0():
    return p0
def gp_1():
    return p1
def gp_2():
    return p2
def gp_3():
    return p3
def gp_4():
    return p4
def gp_5():
    return p5
def gp_6():
    return p6
def gp_7():
    return p7
def gp_8():
    return p8
def gp_9():
    return p9
def gp_10():
    return p10
def gp_11():
    return p11
def gp_12():
    return p12
def gp_13():
    return p13
def gp_14():
    return p14
def gp_15():
    return p15
def gp_16():
    return p16
def gp_17():
    return p17
def gp_18():
    return p18
def gp_19():
    return p19
def gp_20():
    return p20
def gp_21():
    return p21
def gp_22():
    return p22
def gp_23():
    return p23
def gp_24():
    return p24
def gp_25():
    return p25
def gp_26():
    return p26
def gp_27():
    return p27
def gp_28():
    return p28
def gp_29():
    return p29
def gp_30():
    return p30
def gp_31():
    return p31
def gp_32():
    return p32
def gp_33():
    return p33
def gp_34():
    return p34
def gp_35():
    return p35
def gp_36():
    return p36
def gp_37():
    return p37
def gp_38():
    return p38
def gp_39():
    return p39
def gp_40():
    return p40
def gp_41():
    return p41
def gp_42():
    return p42
def gp_43():
    return p43
def gp_44():
    return p44
def gp_45():
    return p45
def gp_46():
    return p46
def gp_47():
    return p47
def gp_48():
    return p48
def gp_49():
    return p49
def gp_50():
    return p50
def gp_51():
    return p51
def gp_52():
    return p52
def gp_53():
    return p53
def gp_54():
    return p54
def gp_55():
    return p55
def gp_56():
    return p56
def gp_57():
    return p57
def gp_58():
    return p58
def gp_59():
    return p59
def gp_60():
    return p60
def gp_61():
    return p61
def gp_62():
    return p62
def gp_63():
    return p63
GET_P = [gp_0, gp_1, gp_2, gp_3, gp_4, gp_5, gp_6, gp_7, gp_8, gp_9, gp_10, gp_11, gp_12, gp_13, gp_14, gp_15, gp_16, gp_17, gp_18, gp_19, gp_20, gp_21, gp_22, gp_23, gp_24, gp_25, gp_26, gp_27, gp_28, gp_29, gp_30, gp_31, gp_32, gp_33, gp_34, gp_35, gp_36, gp_37, gp_38, gp_39, gp_40, gp_41, gp_42, gp_43, gp_44, gp_45, gp_46, gp_47, gp_48, gp_49, gp_50, gp_51, gp_52, gp_53, gp_54, gp_55, gp_56, gp_57, gp_58, gp_59, gp_60, gp_61, gp_62, gp_63]

def open_edge(u, d, q, b):
    global known_cnt
    linked[u][d] = True
    linked[q][b] = True
    mu = masks[u] + WEIGHTS[d]
    masks[u] = mu
    SET_X[u](DISPATCH[u][mu])
    mq = masks[q] + WEIGHTS[b]
    masks[q] = mq
    SET_X[q](DISPATCH[q][mq])
    if not known[q]:
        known[q] = True
        known_cnt += 1
    if not sensed[q] and not in_fr[q]:
        frontier.append(q)
        in_fr[q] = True

def sense_cell(u):
    global sensed_cnt
    global scanner
    sensed[u] = True
    sensed_cnt += 1
    if sensed_cnt == 64:
        scanner = scan_post
    in_fr[u] = False
    row = GRID[u]
    lnku = linked[u]
    wu = walls_dir[u]
    for d in range(4):
        q = row[d]
        if q == -1 or lnku[d]:
            continue
        dr = DIRS[d]
        b = BACK[d]
        if can_move(dr):
            if sensed[q]:
                wu.remove(dr)
                wq = walls_dir[q]
                wq.remove(DIRS[b])
                if not wq:
                    next_scan[q] = 999
            open_edge(u, d, q, b)
        else:
            if not sensed[q]:
                wu.append(dr)
                walls_dir[q].append(DIRS[b])
    if wu:
        ns = next_reloc
        if ns < 8:
            ns = 8
        next_scan[u] = ns
    else:
        next_scan[u] = 999

def open_found(u, first_dr):
    wu = walls_dir[u]
    opened = [first_dr]
    for dr in wu:
        if dr != first_dr and can_move(dr):
            opened.append(dr)
    row = GRID[u]
    for dr in opened:
        d = DIR_IDX[dr]
        q = row[d]
        b = BACK[d]
        wu.remove(dr)
        wq = walls_dir[q]
        wq.remove(DIRS[b])
        if not wq:
            next_scan[q] = 999
        open_edge(u, d, q, b)
    if not wu:
        next_scan[u] = 999
    return True

def scan_post(u):
    next_scan[u] = next_reloc
    for dr in walls_dir[u]:
        if can_move(dr):
            return open_found(u, dr)
    return False

def scan_expl(u):
    if not sensed[u]:
        sense_cell(u)
        return True
    next_scan[u] = next_reloc
    for dr in walls_dir[u]:
        if can_move(dr):
            return open_found(u, dr)
    return False

def run_astar(src, dst):
    global q0
    global q1
    global found
    reset_v()
    q0 = []
    q1 = []
    found = False
    ARM_SRC[src]()
    START_DST[dst]()
    bxy = BIND_XY[src]
    bxy(q0.append, q1.append)
    while True:
        for fn in q0:
            fn()
            if found:
                DISARM_SRC[src]()
                return
        q0 = q1
        q1 = []
        bxy(q0.append, q1.append)

def solve_zt_astar(cost):
    global pos
    global goal
    global reloc
    global next_reloc
    global scan_on
    global found
    global target
    global q0
    global q1
    global known_cnt
    global sensed_cnt
    global scanner
    global frontier
    global walls_dir
    global linked
    pos = 0
    known_cnt = 1
    sensed_cnt = 0
    scanner = scan_expl
    frontier = []
    walls_dir = []
    linked = []
    for i in range(64):
        masks[i] = 0
        known[i] = False
        sensed[i] = False
        in_fr[i] = False
        next_scan[i] = -1
        walls_dir.append([])
        linked.append([False, False, False, False])
        SET_X[i](noop_exp)
    known[0] = True
    reloc = 0
    next_reloc = SCAN_GAP
    sense_cell(0)
    substance = Items.Weird_Substance
    even_flag = True
    for reloc in range(REUSE_LIMIT + 1):
        next_reloc = reloc + SCAN_GAP
        gx, gy = measure()
        goal = gy * 8 + gx
        if sensed_cnt == 64:
            if pos != goal:
                if reloc < EP_UNTIL and reloc >= next_scan[pos]:
                    scan_post(pos)
                if reloc < MOD1_UNTIL:
                    scan_on = True
                elif reloc < MOD2_UNTIL:
                    scan_on = even_flag
                else:
                    scan_on = False
                while pos != goal:
                    run_astar(pos, goal)
                    WALK_FROM[pos]()
        else:
            while pos != goal:
                if not sensed[pos]:
                    sense_cell(pos)
                if known[goal]:
                    if reloc < EP_UNTIL and reloc >= next_scan[pos]:
                        scan_post(pos)
                    scan_on = True
                    run_astar(pos, goal)
                    WALK_FROM[pos]()
                else:
                    nf = []
                    for f in frontier:
                        if not sensed[f]:
                            nf.append(f)
                            SET_X[f](HF_TBL[f])
                    frontier = nf
                    reset_v()
                    q0 = []
                    q1 = []
                    found = False
                    target = -1
                    START_DST[pos]()
                    bxy = BIND_XY[goal]
                    bxy(q0.append, q1.append)
                    while not found:
                        for fn in q0:
                            fn()
                            if found:
                                break
                        if not found:
                            q0 = q1
                            q1 = []
                            bxy(q0.append, q1.append)
                    for f in frontier:
                        SET_X[f](DISPATCH[f][masks[f]])
                    path = []
                    cur = target
                    while cur != pos:
                        par, dr = REV_STEP[GET_P[cur]()]
                        path.append((cur, dr))
                        cur = par
                    i = len(path) - 1
                    while i >= 0:
                        nv, dr = path[i]
                        move(dr)
                        pos = nv
                        if not sensed[pos]:
                            sense_cell(pos)
                            if known[goal]:
                                break
                        i -= 1
            if not sensed[pos]:
                sense_cell(pos)
        even_flag = not even_flag
        if reloc < REUSE_LIMIT:
            use_item(substance, cost)
        else:
            harvest()

if __name__ == "__main__":
    lb_maze_single()
