from __builtins__ import *
# 完整轮时间：1:48.129（2026-12-23 v16 C# 自适应随机 67 轮均值；C# 40/40 配对全胜 -3.046s；待实机）。

TARGET_GOLD = 616448
REUSE_LIMIT = 300
DIRS = (North, East, South, West)
DIR_IDX = {North: 0, East: 1, South: 2, West: 3}
BACK = (2, 3, 0, 1)
WEIGHTS = (1, 2, 4, 8)
MULT = 2 ** (num_unlocked(Unlocks.Mazes) - 1)
SCAN_GAP = 4
MOD2_UNTIL = 270
EP_UNTIL = 275

GRID = ((8, 1, -1, -1), (9, 2, -1, 0), (10, 3, -1, 1), (11, 4, -1, 2), (12, 5, -1, 3), (13, 6, -1, 4), (14, 7, -1, 5), (15, -1, -1, 6), (16, 9, 0, -1), (17, 10, 1, 8), (18, 11, 2, 9), (19, 12, 3, 10), (20, 13, 4, 11), (21, 14, 5, 12), (22, 15, 6, 13), (23, -1, 7, 14), (24, 17, 8, -1), (25, 18, 9, 16), (26, 19, 10, 17), (27, 20, 11, 18), (28, 21, 12, 19), (29, 22, 13, 20), (30, 23, 14, 21), (31, -1, 15, 22), (32, 25, 16, -1), (33, 26, 17, 24), (34, 27, 18, 25), (35, 28, 19, 26), (36, 29, 20, 27), (37, 30, 21, 28), (38, 31, 22, 29), (39, -1, 23, 30), (40, 33, 24, -1), (41, 34, 25, 32), (42, 35, 26, 33), (43, 36, 27, 34), (44, 37, 28, 35), (45, 38, 29, 36), (46, 39, 30, 37), (47, -1, 31, 38), (48, 41, 32, -1), (49, 42, 33, 40), (50, 43, 34, 41), (51, 44, 35, 42), (52, 45, 36, 43), (53, 46, 37, 44), (54, 47, 38, 45), (55, -1, 39, 46), (56, 49, 40, -1), (57, 50, 41, 48), (58, 51, 42, 49), (59, 52, 43, 50), (60, 53, 44, 51), (61, 54, 45, 52), (62, 55, 46, 53), (63, -1, 47, 54), (-1, 57, 48, -1), (-1, 58, 49, 56), (-1, 59, 50, 57), (-1, 60, 51, 58), (-1, 61, 52, 59), (-1, 62, 53, 60), (-1, 63, 54, 61), (-1, -1, 55, 62))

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
d0 = False
d1 = False
d2 = False
d3 = False
d4 = False
d5 = False
d6 = False
d7 = False
d8 = False
d9 = False
d10 = False
d11 = False
d12 = False
d13 = False
d14 = False
d15 = False
d16 = False
d17 = False
d18 = False
d19 = False
d20 = False
d21 = False
d22 = False
d23 = False
d24 = False
d25 = False
d26 = False
d27 = False
d28 = False
d29 = False
d30 = False
d31 = False
d32 = False
d33 = False
d34 = False
d35 = False
d36 = False
d37 = False
d38 = False
d39 = False
d40 = False
d41 = False
d42 = False
d43 = False
d44 = False
d45 = False
d46 = False
d47 = False
d48 = False
d49 = False
d50 = False
d51 = False
d52 = False
d53 = False
d54 = False
d55 = False
d56 = False
d57 = False
d58 = False
d59 = False
d60 = False
d61 = False
d62 = False
d63 = False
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
ns0 = -1
ns1 = -1
ns2 = -1
ns3 = -1
ns4 = -1
ns5 = -1
ns6 = -1
ns7 = -1
ns8 = -1
ns9 = -1
ns10 = -1
ns11 = -1
ns12 = -1
ns13 = -1
ns14 = -1
ns15 = -1
ns16 = -1
ns17 = -1
ns18 = -1
ns19 = -1
ns20 = -1
ns21 = -1
ns22 = -1
ns23 = -1
ns24 = -1
ns25 = -1
ns26 = -1
ns27 = -1
ns28 = -1
ns29 = -1
ns30 = -1
ns31 = -1
ns32 = -1
ns33 = -1
ns34 = -1
ns35 = -1
ns36 = -1
ns37 = -1
ns38 = -1
ns39 = -1
ns40 = -1
ns41 = -1
ns42 = -1
ns43 = -1
ns44 = -1
ns45 = -1
ns46 = -1
ns47 = -1
ns48 = -1
ns49 = -1
ns50 = -1
ns51 = -1
ns52 = -1
ns53 = -1
ns54 = -1
ns55 = -1
ns56 = -1
ns57 = -1
ns58 = -1
ns59 = -1
ns60 = -1
ns61 = -1
ns62 = -1
ns63 = -1
ny0 = False
ny1 = False
ny2 = False
ny3 = False
ny4 = False
ny5 = False
ny6 = False
sy1 = False
sy2 = False
sy3 = False
sy4 = False
sy5 = False
sy6 = False
sy7 = False
ex0 = False
ex1 = False
ex2 = False
ex3 = False
ex4 = False
ex5 = False
ex6 = False
wx1 = False
wx2 = False
wx3 = False
wx4 = False
wx5 = False
wx6 = False
wx7 = False
q1 = []
found = False
target = -1
pos = 0
goal = 0
reloc = 0
next_reloc = 8
scan_active = False
known_cnt = 1
sensed_cnt = 0
masks = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
known = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
sensed = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
in_fr = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
next_scan = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1]
cur_upd = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
frontier = []
walls_dir = []
linked = []

def hit_goal():
    global pos
    pos = goal

def noop_exp():
    return

def kill_v():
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
    v0 = False
    v1 = False
    v2 = False
    v3 = False
    v4 = False
    v5 = False
    v6 = False
    v7 = False
    v8 = False
    v9 = False
    v10 = False
    v11 = False
    v12 = False
    v13 = False
    v14 = False
    v15 = False
    v16 = False
    v17 = False
    v18 = False
    v19 = False
    v20 = False
    v21 = False
    v22 = False
    v23 = False
    v24 = False
    v25 = False
    v26 = False
    v27 = False
    v28 = False
    v29 = False
    v30 = False
    v31 = False
    v32 = False
    v33 = False
    v34 = False
    v35 = False
    v36 = False
    v37 = False
    v38 = False
    v39 = False
    v40 = False
    v41 = False
    v42 = False
    v43 = False
    v44 = False
    v45 = False
    v46 = False
    v47 = False
    v48 = False
    v49 = False
    v50 = False
    v51 = False
    v52 = False
    v53 = False
    v54 = False
    v55 = False
    v56 = False
    v57 = False
    v58 = False
    v59 = False
    v60 = False
    v61 = False
    v62 = False
    v63 = False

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
    v0 = d0
    v1 = d1
    v2 = d2
    v3 = d3
    v4 = d4
    v5 = d5
    v6 = d6
    v7 = d7
    v8 = d8
    v9 = d9
    v10 = d10
    v11 = d11
    v12 = d12
    v13 = d13
    v14 = d14
    v15 = d15
    v16 = d16
    v17 = d17
    v18 = d18
    v19 = d19
    v20 = d20
    v21 = d21
    v22 = d22
    v23 = d23
    v24 = d24
    v25 = d25
    v26 = d26
    v27 = d27
    v28 = d28
    v29 = d29
    v30 = d30
    v31 = d31
    v32 = d32
    v33 = d33
    v34 = d34
    v35 = d35
    v36 = d36
    v37 = d37
    v38 = d38
    v39 = d39
    v40 = d40
    v41 = d41
    v42 = d42
    v43 = d43
    v44 = d44
    v45 = d45
    v46 = d46
    v47 = d47
    v48 = d48
    v49 = d49
    v50 = d50
    v51 = d51
    v52 = d52
    v53 = d53
    v54 = d54
    v55 = d55
    v56 = d56
    v57 = d57
    v58 = d58
    v59 = d59
    v60 = d60
    v61 = d61
    v62 = d62
    v63 = d63

def stop_bfs():
    global found
    found = True
    kill_v()

def scan_step(nb, ns):
    return

def bxy_0():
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
    ny0 = False
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = True
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = False
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = True
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_1():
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
    ny0 = False
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = True
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_2():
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
    ny0 = False
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = True
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_3():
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
    ny0 = False
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = True
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_4():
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
    ny0 = False
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = True
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_5():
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
    ny0 = False
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = True
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = True
    wx7 = True
def bxy_6():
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
    ny0 = False
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = True
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = True
def bxy_7():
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
    ny0 = False
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = True
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = True
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = False
def bxy_8():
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
    ny0 = True
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = False
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = True
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_9():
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
    ny0 = True
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_10():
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
    ny0 = True
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_11():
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
    ny0 = True
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_12():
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
    ny0 = True
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_13():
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
    ny0 = True
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = True
    wx7 = True
def bxy_14():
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
    ny0 = True
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = True
def bxy_15():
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
    ny0 = True
    ny1 = False
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = True
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = True
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = False
def bxy_16():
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
    ny0 = True
    ny1 = True
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = False
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = True
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_17():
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
    ny0 = True
    ny1 = True
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_18():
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
    ny0 = True
    ny1 = True
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_19():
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
    ny0 = True
    ny1 = True
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_20():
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
    ny0 = True
    ny1 = True
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_21():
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
    ny0 = True
    ny1 = True
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = True
    wx7 = True
def bxy_22():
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
    ny0 = True
    ny1 = True
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = True
def bxy_23():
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
    ny0 = True
    ny1 = True
    ny2 = False
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = True
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = True
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = False
def bxy_24():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = False
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = True
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_25():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_26():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_27():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_28():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_29():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = True
    wx7 = True
def bxy_30():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = True
def bxy_31():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = False
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = True
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = True
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = False
def bxy_32():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = False
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = True
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_33():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_34():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_35():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_36():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_37():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = True
    wx7 = True
def bxy_38():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = True
def bxy_39():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = False
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = True
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = True
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = False
def bxy_40():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = True
    sy7 = True
    ex0 = False
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = True
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_41():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_42():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_43():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_44():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_45():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = True
    wx7 = True
def bxy_46():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = True
def bxy_47():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = False
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = True
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = True
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = False
def bxy_48():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = True
    ex0 = False
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = True
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_49():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = True
    ex0 = True
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_50():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_51():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_52():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_53():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = True
    wx7 = True
def bxy_54():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = True
def bxy_55():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = False
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = True
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = True
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = False
def bxy_56():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = True
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = False
    ex0 = False
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = True
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_57():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = True
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = False
    ex0 = True
    ex1 = False
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = True
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_58():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = True
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = False
    ex0 = True
    ex1 = True
    ex2 = False
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = True
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_59():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = True
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = False
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = False
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = True
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_60():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = True
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = False
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = False
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = True
    wx6 = True
    wx7 = True
def bxy_61():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = True
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = False
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = False
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = True
    wx7 = True
def bxy_62():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = True
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = False
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = False
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = True
def bxy_63():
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
    ny0 = True
    ny1 = True
    ny2 = True
    ny3 = True
    ny4 = True
    ny5 = True
    ny6 = True
    sy1 = False
    sy2 = False
    sy3 = False
    sy4 = False
    sy5 = False
    sy6 = False
    sy7 = False
    ex0 = True
    ex1 = True
    ex2 = True
    ex3 = True
    ex4 = True
    ex5 = True
    ex6 = True
    wx1 = False
    wx2 = False
    wx3 = False
    wx4 = False
    wx5 = False
    wx6 = False
    wx7 = False
BIND_XY = (bxy_0, bxy_1, bxy_2, bxy_3, bxy_4, bxy_5, bxy_6, bxy_7, bxy_8, bxy_9, bxy_10, bxy_11, bxy_12, bxy_13, bxy_14, bxy_15, bxy_16, bxy_17, bxy_18, bxy_19, bxy_20, bxy_21, bxy_22, bxy_23, bxy_24, bxy_25, bxy_26, bxy_27, bxy_28, bxy_29, bxy_30, bxy_31, bxy_32, bxy_33, bxy_34, bxy_35, bxy_36, bxy_37, bxy_38, bxy_39, bxy_40, bxy_41, bxy_42, bxy_43, bxy_44, bxy_45, bxy_46, bxy_47, bxy_48, bxy_49, bxy_50, bxy_51, bxy_52, bxy_53, bxy_54, bxy_55, bxy_56, bxy_57, bxy_58, bxy_59, bxy_60, bxy_61, bxy_62, bxy_63)

def s_0_8():
    move(North)
    scan_step(8, ns8)
    p8()
def s_0_1():
    move(East)
    scan_step(1, ns1)
    p1()
def s_1_9():
    move(North)
    scan_step(9, ns9)
    p9()
def s_1_2():
    move(East)
    scan_step(2, ns2)
    p2()
def s_1_0():
    move(West)
    scan_step(0, ns0)
    p0()
def s_2_10():
    move(North)
    scan_step(10, ns10)
    p10()
def s_2_3():
    move(East)
    scan_step(3, ns3)
    p3()
def s_2_1():
    move(West)
    scan_step(1, ns1)
    p1()
def s_3_11():
    move(North)
    scan_step(11, ns11)
    p11()
def s_3_4():
    move(East)
    scan_step(4, ns4)
    p4()
def s_3_2():
    move(West)
    scan_step(2, ns2)
    p2()
def s_4_12():
    move(North)
    scan_step(12, ns12)
    p12()
def s_4_5():
    move(East)
    scan_step(5, ns5)
    p5()
def s_4_3():
    move(West)
    scan_step(3, ns3)
    p3()
def s_5_13():
    move(North)
    scan_step(13, ns13)
    p13()
def s_5_6():
    move(East)
    scan_step(6, ns6)
    p6()
def s_5_4():
    move(West)
    scan_step(4, ns4)
    p4()
def s_6_14():
    move(North)
    scan_step(14, ns14)
    p14()
def s_6_7():
    move(East)
    scan_step(7, ns7)
    p7()
def s_6_5():
    move(West)
    scan_step(5, ns5)
    p5()
def s_7_15():
    move(North)
    scan_step(15, ns15)
    p15()
def s_7_6():
    move(West)
    scan_step(6, ns6)
    p6()
def s_8_16():
    move(North)
    scan_step(16, ns16)
    p16()
def s_8_9():
    move(East)
    scan_step(9, ns9)
    p9()
def s_8_0():
    move(South)
    scan_step(0, ns0)
    p0()
def s_9_17():
    move(North)
    scan_step(17, ns17)
    p17()
def s_9_10():
    move(East)
    scan_step(10, ns10)
    p10()
def s_9_1():
    move(South)
    scan_step(1, ns1)
    p1()
def s_9_8():
    move(West)
    scan_step(8, ns8)
    p8()
def s_10_18():
    move(North)
    scan_step(18, ns18)
    p18()
def s_10_11():
    move(East)
    scan_step(11, ns11)
    p11()
def s_10_2():
    move(South)
    scan_step(2, ns2)
    p2()
def s_10_9():
    move(West)
    scan_step(9, ns9)
    p9()
def s_11_19():
    move(North)
    scan_step(19, ns19)
    p19()
def s_11_12():
    move(East)
    scan_step(12, ns12)
    p12()
def s_11_3():
    move(South)
    scan_step(3, ns3)
    p3()
def s_11_10():
    move(West)
    scan_step(10, ns10)
    p10()
def s_12_20():
    move(North)
    scan_step(20, ns20)
    p20()
def s_12_13():
    move(East)
    scan_step(13, ns13)
    p13()
def s_12_4():
    move(South)
    scan_step(4, ns4)
    p4()
def s_12_11():
    move(West)
    scan_step(11, ns11)
    p11()
def s_13_21():
    move(North)
    scan_step(21, ns21)
    p21()
def s_13_14():
    move(East)
    scan_step(14, ns14)
    p14()
def s_13_5():
    move(South)
    scan_step(5, ns5)
    p5()
def s_13_12():
    move(West)
    scan_step(12, ns12)
    p12()
def s_14_22():
    move(North)
    scan_step(22, ns22)
    p22()
def s_14_15():
    move(East)
    scan_step(15, ns15)
    p15()
def s_14_6():
    move(South)
    scan_step(6, ns6)
    p6()
def s_14_13():
    move(West)
    scan_step(13, ns13)
    p13()
def s_15_23():
    move(North)
    scan_step(23, ns23)
    p23()
def s_15_7():
    move(South)
    scan_step(7, ns7)
    p7()
def s_15_14():
    move(West)
    scan_step(14, ns14)
    p14()
def s_16_24():
    move(North)
    scan_step(24, ns24)
    p24()
def s_16_17():
    move(East)
    scan_step(17, ns17)
    p17()
def s_16_8():
    move(South)
    scan_step(8, ns8)
    p8()
def s_17_25():
    move(North)
    scan_step(25, ns25)
    p25()
def s_17_18():
    move(East)
    scan_step(18, ns18)
    p18()
def s_17_9():
    move(South)
    scan_step(9, ns9)
    p9()
def s_17_16():
    move(West)
    scan_step(16, ns16)
    p16()
def s_18_26():
    move(North)
    scan_step(26, ns26)
    p26()
def s_18_19():
    move(East)
    scan_step(19, ns19)
    p19()
def s_18_10():
    move(South)
    scan_step(10, ns10)
    p10()
def s_18_17():
    move(West)
    scan_step(17, ns17)
    p17()
def s_19_27():
    move(North)
    scan_step(27, ns27)
    p27()
def s_19_20():
    move(East)
    scan_step(20, ns20)
    p20()
def s_19_11():
    move(South)
    scan_step(11, ns11)
    p11()
def s_19_18():
    move(West)
    scan_step(18, ns18)
    p18()
def s_20_28():
    move(North)
    scan_step(28, ns28)
    p28()
def s_20_21():
    move(East)
    scan_step(21, ns21)
    p21()
def s_20_12():
    move(South)
    scan_step(12, ns12)
    p12()
def s_20_19():
    move(West)
    scan_step(19, ns19)
    p19()
def s_21_29():
    move(North)
    scan_step(29, ns29)
    p29()
def s_21_22():
    move(East)
    scan_step(22, ns22)
    p22()
def s_21_13():
    move(South)
    scan_step(13, ns13)
    p13()
def s_21_20():
    move(West)
    scan_step(20, ns20)
    p20()
def s_22_30():
    move(North)
    scan_step(30, ns30)
    p30()
def s_22_23():
    move(East)
    scan_step(23, ns23)
    p23()
def s_22_14():
    move(South)
    scan_step(14, ns14)
    p14()
def s_22_21():
    move(West)
    scan_step(21, ns21)
    p21()
def s_23_31():
    move(North)
    scan_step(31, ns31)
    p31()
def s_23_15():
    move(South)
    scan_step(15, ns15)
    p15()
def s_23_22():
    move(West)
    scan_step(22, ns22)
    p22()
def s_24_32():
    move(North)
    scan_step(32, ns32)
    p32()
def s_24_25():
    move(East)
    scan_step(25, ns25)
    p25()
def s_24_16():
    move(South)
    scan_step(16, ns16)
    p16()
def s_25_33():
    move(North)
    scan_step(33, ns33)
    p33()
def s_25_26():
    move(East)
    scan_step(26, ns26)
    p26()
def s_25_17():
    move(South)
    scan_step(17, ns17)
    p17()
def s_25_24():
    move(West)
    scan_step(24, ns24)
    p24()
def s_26_34():
    move(North)
    scan_step(34, ns34)
    p34()
def s_26_27():
    move(East)
    scan_step(27, ns27)
    p27()
def s_26_18():
    move(South)
    scan_step(18, ns18)
    p18()
def s_26_25():
    move(West)
    scan_step(25, ns25)
    p25()
def s_27_35():
    move(North)
    scan_step(35, ns35)
    p35()
def s_27_28():
    move(East)
    scan_step(28, ns28)
    p28()
def s_27_19():
    move(South)
    scan_step(19, ns19)
    p19()
def s_27_26():
    move(West)
    scan_step(26, ns26)
    p26()
def s_28_36():
    move(North)
    scan_step(36, ns36)
    p36()
def s_28_29():
    move(East)
    scan_step(29, ns29)
    p29()
def s_28_20():
    move(South)
    scan_step(20, ns20)
    p20()
def s_28_27():
    move(West)
    scan_step(27, ns27)
    p27()
def s_29_37():
    move(North)
    scan_step(37, ns37)
    p37()
def s_29_30():
    move(East)
    scan_step(30, ns30)
    p30()
def s_29_21():
    move(South)
    scan_step(21, ns21)
    p21()
def s_29_28():
    move(West)
    scan_step(28, ns28)
    p28()
def s_30_38():
    move(North)
    scan_step(38, ns38)
    p38()
def s_30_31():
    move(East)
    scan_step(31, ns31)
    p31()
def s_30_22():
    move(South)
    scan_step(22, ns22)
    p22()
def s_30_29():
    move(West)
    scan_step(29, ns29)
    p29()
def s_31_39():
    move(North)
    scan_step(39, ns39)
    p39()
def s_31_23():
    move(South)
    scan_step(23, ns23)
    p23()
def s_31_30():
    move(West)
    scan_step(30, ns30)
    p30()
def s_32_40():
    move(North)
    scan_step(40, ns40)
    p40()
def s_32_33():
    move(East)
    scan_step(33, ns33)
    p33()
def s_32_24():
    move(South)
    scan_step(24, ns24)
    p24()
def s_33_41():
    move(North)
    scan_step(41, ns41)
    p41()
def s_33_34():
    move(East)
    scan_step(34, ns34)
    p34()
def s_33_25():
    move(South)
    scan_step(25, ns25)
    p25()
def s_33_32():
    move(West)
    scan_step(32, ns32)
    p32()
def s_34_42():
    move(North)
    scan_step(42, ns42)
    p42()
def s_34_35():
    move(East)
    scan_step(35, ns35)
    p35()
def s_34_26():
    move(South)
    scan_step(26, ns26)
    p26()
def s_34_33():
    move(West)
    scan_step(33, ns33)
    p33()
def s_35_43():
    move(North)
    scan_step(43, ns43)
    p43()
def s_35_36():
    move(East)
    scan_step(36, ns36)
    p36()
def s_35_27():
    move(South)
    scan_step(27, ns27)
    p27()
def s_35_34():
    move(West)
    scan_step(34, ns34)
    p34()
def s_36_44():
    move(North)
    scan_step(44, ns44)
    p44()
def s_36_37():
    move(East)
    scan_step(37, ns37)
    p37()
def s_36_28():
    move(South)
    scan_step(28, ns28)
    p28()
def s_36_35():
    move(West)
    scan_step(35, ns35)
    p35()
def s_37_45():
    move(North)
    scan_step(45, ns45)
    p45()
def s_37_38():
    move(East)
    scan_step(38, ns38)
    p38()
def s_37_29():
    move(South)
    scan_step(29, ns29)
    p29()
def s_37_36():
    move(West)
    scan_step(36, ns36)
    p36()
def s_38_46():
    move(North)
    scan_step(46, ns46)
    p46()
def s_38_39():
    move(East)
    scan_step(39, ns39)
    p39()
def s_38_30():
    move(South)
    scan_step(30, ns30)
    p30()
def s_38_37():
    move(West)
    scan_step(37, ns37)
    p37()
def s_39_47():
    move(North)
    scan_step(47, ns47)
    p47()
def s_39_31():
    move(South)
    scan_step(31, ns31)
    p31()
def s_39_38():
    move(West)
    scan_step(38, ns38)
    p38()
def s_40_48():
    move(North)
    scan_step(48, ns48)
    p48()
def s_40_41():
    move(East)
    scan_step(41, ns41)
    p41()
def s_40_32():
    move(South)
    scan_step(32, ns32)
    p32()
def s_41_49():
    move(North)
    scan_step(49, ns49)
    p49()
def s_41_42():
    move(East)
    scan_step(42, ns42)
    p42()
def s_41_33():
    move(South)
    scan_step(33, ns33)
    p33()
def s_41_40():
    move(West)
    scan_step(40, ns40)
    p40()
def s_42_50():
    move(North)
    scan_step(50, ns50)
    p50()
def s_42_43():
    move(East)
    scan_step(43, ns43)
    p43()
def s_42_34():
    move(South)
    scan_step(34, ns34)
    p34()
def s_42_41():
    move(West)
    scan_step(41, ns41)
    p41()
def s_43_51():
    move(North)
    scan_step(51, ns51)
    p51()
def s_43_44():
    move(East)
    scan_step(44, ns44)
    p44()
def s_43_35():
    move(South)
    scan_step(35, ns35)
    p35()
def s_43_42():
    move(West)
    scan_step(42, ns42)
    p42()
def s_44_52():
    move(North)
    scan_step(52, ns52)
    p52()
def s_44_45():
    move(East)
    scan_step(45, ns45)
    p45()
def s_44_36():
    move(South)
    scan_step(36, ns36)
    p36()
def s_44_43():
    move(West)
    scan_step(43, ns43)
    p43()
def s_45_53():
    move(North)
    scan_step(53, ns53)
    p53()
def s_45_46():
    move(East)
    scan_step(46, ns46)
    p46()
def s_45_37():
    move(South)
    scan_step(37, ns37)
    p37()
def s_45_44():
    move(West)
    scan_step(44, ns44)
    p44()
def s_46_54():
    move(North)
    scan_step(54, ns54)
    p54()
def s_46_47():
    move(East)
    scan_step(47, ns47)
    p47()
def s_46_38():
    move(South)
    scan_step(38, ns38)
    p38()
def s_46_45():
    move(West)
    scan_step(45, ns45)
    p45()
def s_47_55():
    move(North)
    scan_step(55, ns55)
    p55()
def s_47_39():
    move(South)
    scan_step(39, ns39)
    p39()
def s_47_46():
    move(West)
    scan_step(46, ns46)
    p46()
def s_48_56():
    move(North)
    scan_step(56, ns56)
    p56()
def s_48_49():
    move(East)
    scan_step(49, ns49)
    p49()
def s_48_40():
    move(South)
    scan_step(40, ns40)
    p40()
def s_49_57():
    move(North)
    scan_step(57, ns57)
    p57()
def s_49_50():
    move(East)
    scan_step(50, ns50)
    p50()
def s_49_41():
    move(South)
    scan_step(41, ns41)
    p41()
def s_49_48():
    move(West)
    scan_step(48, ns48)
    p48()
def s_50_58():
    move(North)
    scan_step(58, ns58)
    p58()
def s_50_51():
    move(East)
    scan_step(51, ns51)
    p51()
def s_50_42():
    move(South)
    scan_step(42, ns42)
    p42()
def s_50_49():
    move(West)
    scan_step(49, ns49)
    p49()
def s_51_59():
    move(North)
    scan_step(59, ns59)
    p59()
def s_51_52():
    move(East)
    scan_step(52, ns52)
    p52()
def s_51_43():
    move(South)
    scan_step(43, ns43)
    p43()
def s_51_50():
    move(West)
    scan_step(50, ns50)
    p50()
def s_52_60():
    move(North)
    scan_step(60, ns60)
    p60()
def s_52_53():
    move(East)
    scan_step(53, ns53)
    p53()
def s_52_44():
    move(South)
    scan_step(44, ns44)
    p44()
def s_52_51():
    move(West)
    scan_step(51, ns51)
    p51()
def s_53_61():
    move(North)
    scan_step(61, ns61)
    p61()
def s_53_54():
    move(East)
    scan_step(54, ns54)
    p54()
def s_53_45():
    move(South)
    scan_step(45, ns45)
    p45()
def s_53_52():
    move(West)
    scan_step(52, ns52)
    p52()
def s_54_62():
    move(North)
    scan_step(62, ns62)
    p62()
def s_54_55():
    move(East)
    scan_step(55, ns55)
    p55()
def s_54_46():
    move(South)
    scan_step(46, ns46)
    p46()
def s_54_53():
    move(West)
    scan_step(53, ns53)
    p53()
def s_55_63():
    move(North)
    scan_step(63, ns63)
    p63()
def s_55_47():
    move(South)
    scan_step(47, ns47)
    p47()
def s_55_54():
    move(West)
    scan_step(54, ns54)
    p54()
def s_56_57():
    move(East)
    scan_step(57, ns57)
    p57()
def s_56_48():
    move(South)
    scan_step(48, ns48)
    p48()
def s_57_58():
    move(East)
    scan_step(58, ns58)
    p58()
def s_57_49():
    move(South)
    scan_step(49, ns49)
    p49()
def s_57_56():
    move(West)
    scan_step(56, ns56)
    p56()
def s_58_59():
    move(East)
    scan_step(59, ns59)
    p59()
def s_58_50():
    move(South)
    scan_step(50, ns50)
    p50()
def s_58_57():
    move(West)
    scan_step(57, ns57)
    p57()
def s_59_60():
    move(East)
    scan_step(60, ns60)
    p60()
def s_59_51():
    move(South)
    scan_step(51, ns51)
    p51()
def s_59_58():
    move(West)
    scan_step(58, ns58)
    p58()
def s_60_61():
    move(East)
    scan_step(61, ns61)
    p61()
def s_60_52():
    move(South)
    scan_step(52, ns52)
    p52()
def s_60_59():
    move(West)
    scan_step(59, ns59)
    p59()
def s_61_62():
    move(East)
    scan_step(62, ns62)
    p62()
def s_61_53():
    move(South)
    scan_step(53, ns53)
    p53()
def s_61_60():
    move(West)
    scan_step(60, ns60)
    p60()
def s_62_63():
    move(East)
    scan_step(63, ns63)
    p63()
def s_62_54():
    move(South)
    scan_step(54, ns54)
    p54()
def s_62_61():
    move(West)
    scan_step(61, ns61)
    p61()
def s_63_55():
    move(South)
    scan_step(55, ns55)
    p55()
def s_63_62():
    move(West)
    scan_step(62, ns62)
    p62()
REV_STEP = {s_0_8: (8, South), s_0_1: (1, West), s_1_9: (9, South), s_1_2: (2, West), s_1_0: (0, East), s_2_10: (10, South), s_2_3: (3, West), s_2_1: (1, East), s_3_11: (11, South), s_3_4: (4, West), s_3_2: (2, East), s_4_12: (12, South), s_4_5: (5, West), s_4_3: (3, East), s_5_13: (13, South), s_5_6: (6, West), s_5_4: (4, East), s_6_14: (14, South), s_6_7: (7, West), s_6_5: (5, East), s_7_15: (15, South), s_7_6: (6, East), s_8_16: (16, South), s_8_9: (9, West), s_8_0: (0, North), s_9_17: (17, South), s_9_10: (10, West), s_9_1: (1, North), s_9_8: (8, East), s_10_18: (18, South), s_10_11: (11, West), s_10_2: (2, North), s_10_9: (9, East), s_11_19: (19, South), s_11_12: (12, West), s_11_3: (3, North), s_11_10: (10, East), s_12_20: (20, South), s_12_13: (13, West), s_12_4: (4, North), s_12_11: (11, East), s_13_21: (21, South), s_13_14: (14, West), s_13_5: (5, North), s_13_12: (12, East), s_14_22: (22, South), s_14_15: (15, West), s_14_6: (6, North), s_14_13: (13, East), s_15_23: (23, South), s_15_7: (7, North), s_15_14: (14, East), s_16_24: (24, South), s_16_17: (17, West), s_16_8: (8, North), s_17_25: (25, South), s_17_18: (18, West), s_17_9: (9, North), s_17_16: (16, East), s_18_26: (26, South), s_18_19: (19, West), s_18_10: (10, North), s_18_17: (17, East), s_19_27: (27, South), s_19_20: (20, West), s_19_11: (11, North), s_19_18: (18, East), s_20_28: (28, South), s_20_21: (21, West), s_20_12: (12, North), s_20_19: (19, East), s_21_29: (29, South), s_21_22: (22, West), s_21_13: (13, North), s_21_20: (20, East), s_22_30: (30, South), s_22_23: (23, West), s_22_14: (14, North), s_22_21: (21, East), s_23_31: (31, South), s_23_15: (15, North), s_23_22: (22, East), s_24_32: (32, South), s_24_25: (25, West), s_24_16: (16, North), s_25_33: (33, South), s_25_26: (26, West), s_25_17: (17, North), s_25_24: (24, East), s_26_34: (34, South), s_26_27: (27, West), s_26_18: (18, North), s_26_25: (25, East), s_27_35: (35, South), s_27_28: (28, West), s_27_19: (19, North), s_27_26: (26, East), s_28_36: (36, South), s_28_29: (29, West), s_28_20: (20, North), s_28_27: (27, East), s_29_37: (37, South), s_29_30: (30, West), s_29_21: (21, North), s_29_28: (28, East), s_30_38: (38, South), s_30_31: (31, West), s_30_22: (22, North), s_30_29: (29, East), s_31_39: (39, South), s_31_23: (23, North), s_31_30: (30, East), s_32_40: (40, South), s_32_33: (33, West), s_32_24: (24, North), s_33_41: (41, South), s_33_34: (34, West), s_33_25: (25, North), s_33_32: (32, East), s_34_42: (42, South), s_34_35: (35, West), s_34_26: (26, North), s_34_33: (33, East), s_35_43: (43, South), s_35_36: (36, West), s_35_27: (27, North), s_35_34: (34, East), s_36_44: (44, South), s_36_37: (37, West), s_36_28: (28, North), s_36_35: (35, East), s_37_45: (45, South), s_37_38: (38, West), s_37_29: (29, North), s_37_36: (36, East), s_38_46: (46, South), s_38_39: (39, West), s_38_30: (30, North), s_38_37: (37, East), s_39_47: (47, South), s_39_31: (31, North), s_39_38: (38, East), s_40_48: (48, South), s_40_41: (41, West), s_40_32: (32, North), s_41_49: (49, South), s_41_42: (42, West), s_41_33: (33, North), s_41_40: (40, East), s_42_50: (50, South), s_42_43: (43, West), s_42_34: (34, North), s_42_41: (41, East), s_43_51: (51, South), s_43_44: (44, West), s_43_35: (35, North), s_43_42: (42, East), s_44_52: (52, South), s_44_45: (45, West), s_44_36: (36, North), s_44_43: (43, East), s_45_53: (53, South), s_45_46: (46, West), s_45_37: (37, North), s_45_44: (44, East), s_46_54: (54, South), s_46_47: (47, West), s_46_38: (38, North), s_46_45: (45, East), s_47_55: (55, South), s_47_39: (39, North), s_47_46: (46, East), s_48_56: (56, South), s_48_49: (49, West), s_48_40: (40, North), s_49_57: (57, South), s_49_50: (50, West), s_49_41: (41, North), s_49_48: (48, East), s_50_58: (58, South), s_50_51: (51, West), s_50_42: (42, North), s_50_49: (49, East), s_51_59: (59, South), s_51_52: (52, West), s_51_43: (43, North), s_51_50: (50, East), s_52_60: (60, South), s_52_53: (53, West), s_52_44: (44, North), s_52_51: (51, East), s_53_61: (61, South), s_53_54: (54, West), s_53_45: (45, North), s_53_52: (52, East), s_54_62: (62, South), s_54_55: (55, West), s_54_46: (46, North), s_54_53: (53, East), s_55_63: (63, South), s_55_47: (47, North), s_55_54: (54, East), s_56_57: (57, West), s_56_48: (48, North), s_57_58: (58, West), s_57_49: (49, North), s_57_56: (56, East), s_58_59: (59, West), s_58_50: (50, North), s_58_57: (57, East), s_59_60: (60, West), s_59_51: (51, North), s_59_58: (58, East), s_60_61: (61, West), s_60_52: (52, North), s_60_59: (59, East), s_61_62: (62, West), s_61_53: (53, North), s_61_60: (60, East), s_62_63: (63, West), s_62_54: (54, North), s_62_61: (61, East), s_63_55: (55, North), s_63_62: (62, East)}

def x0():
    return
def x0_0():
    return
def x0_1():
    return
def x1():
    return
def x1_0():
    return
def x1_1():
    return
def x1_3():
    return
def x2():
    return
def x2_0():
    return
def x2_1():
    return
def x2_3():
    return
def x3():
    return
def x3_0():
    return
def x3_1():
    return
def x3_3():
    return
def x4():
    return
def x4_0():
    return
def x4_1():
    return
def x4_3():
    return
def x5():
    return
def x5_0():
    return
def x5_1():
    return
def x5_3():
    return
def x6():
    return
def x6_0():
    return
def x6_1():
    return
def x6_3():
    return
def x7():
    return
def x7_0():
    return
def x7_3():
    return
def x8():
    return
def x8_0():
    return
def x8_1():
    return
def x8_2():
    return
def x9():
    return
def x9_0():
    return
def x9_1():
    return
def x9_2():
    return
def x9_3():
    return
def x10():
    return
def x10_0():
    return
def x10_1():
    return
def x10_2():
    return
def x10_3():
    return
def x11():
    return
def x11_0():
    return
def x11_1():
    return
def x11_2():
    return
def x11_3():
    return
def x12():
    return
def x12_0():
    return
def x12_1():
    return
def x12_2():
    return
def x12_3():
    return
def x13():
    return
def x13_0():
    return
def x13_1():
    return
def x13_2():
    return
def x13_3():
    return
def x14():
    return
def x14_0():
    return
def x14_1():
    return
def x14_2():
    return
def x14_3():
    return
def x15():
    return
def x15_0():
    return
def x15_2():
    return
def x15_3():
    return
def x16():
    return
def x16_0():
    return
def x16_1():
    return
def x16_2():
    return
def x17():
    return
def x17_0():
    return
def x17_1():
    return
def x17_2():
    return
def x17_3():
    return
def x18():
    return
def x18_0():
    return
def x18_1():
    return
def x18_2():
    return
def x18_3():
    return
def x19():
    return
def x19_0():
    return
def x19_1():
    return
def x19_2():
    return
def x19_3():
    return
def x20():
    return
def x20_0():
    return
def x20_1():
    return
def x20_2():
    return
def x20_3():
    return
def x21():
    return
def x21_0():
    return
def x21_1():
    return
def x21_2():
    return
def x21_3():
    return
def x22():
    return
def x22_0():
    return
def x22_1():
    return
def x22_2():
    return
def x22_3():
    return
def x23():
    return
def x23_0():
    return
def x23_2():
    return
def x23_3():
    return
def x24():
    return
def x24_0():
    return
def x24_1():
    return
def x24_2():
    return
def x25():
    return
def x25_0():
    return
def x25_1():
    return
def x25_2():
    return
def x25_3():
    return
def x26():
    return
def x26_0():
    return
def x26_1():
    return
def x26_2():
    return
def x26_3():
    return
def x27():
    return
def x27_0():
    return
def x27_1():
    return
def x27_2():
    return
def x27_3():
    return
def x28():
    return
def x28_0():
    return
def x28_1():
    return
def x28_2():
    return
def x28_3():
    return
def x29():
    return
def x29_0():
    return
def x29_1():
    return
def x29_2():
    return
def x29_3():
    return
def x30():
    return
def x30_0():
    return
def x30_1():
    return
def x30_2():
    return
def x30_3():
    return
def x31():
    return
def x31_0():
    return
def x31_2():
    return
def x31_3():
    return
def x32():
    return
def x32_0():
    return
def x32_1():
    return
def x32_2():
    return
def x33():
    return
def x33_0():
    return
def x33_1():
    return
def x33_2():
    return
def x33_3():
    return
def x34():
    return
def x34_0():
    return
def x34_1():
    return
def x34_2():
    return
def x34_3():
    return
def x35():
    return
def x35_0():
    return
def x35_1():
    return
def x35_2():
    return
def x35_3():
    return
def x36():
    return
def x36_0():
    return
def x36_1():
    return
def x36_2():
    return
def x36_3():
    return
def x37():
    return
def x37_0():
    return
def x37_1():
    return
def x37_2():
    return
def x37_3():
    return
def x38():
    return
def x38_0():
    return
def x38_1():
    return
def x38_2():
    return
def x38_3():
    return
def x39():
    return
def x39_0():
    return
def x39_2():
    return
def x39_3():
    return
def x40():
    return
def x40_0():
    return
def x40_1():
    return
def x40_2():
    return
def x41():
    return
def x41_0():
    return
def x41_1():
    return
def x41_2():
    return
def x41_3():
    return
def x42():
    return
def x42_0():
    return
def x42_1():
    return
def x42_2():
    return
def x42_3():
    return
def x43():
    return
def x43_0():
    return
def x43_1():
    return
def x43_2():
    return
def x43_3():
    return
def x44():
    return
def x44_0():
    return
def x44_1():
    return
def x44_2():
    return
def x44_3():
    return
def x45():
    return
def x45_0():
    return
def x45_1():
    return
def x45_2():
    return
def x45_3():
    return
def x46():
    return
def x46_0():
    return
def x46_1():
    return
def x46_2():
    return
def x46_3():
    return
def x47():
    return
def x47_0():
    return
def x47_2():
    return
def x47_3():
    return
def x48():
    return
def x48_0():
    return
def x48_1():
    return
def x48_2():
    return
def x49():
    return
def x49_0():
    return
def x49_1():
    return
def x49_2():
    return
def x49_3():
    return
def x50():
    return
def x50_0():
    return
def x50_1():
    return
def x50_2():
    return
def x50_3():
    return
def x51():
    return
def x51_0():
    return
def x51_1():
    return
def x51_2():
    return
def x51_3():
    return
def x52():
    return
def x52_0():
    return
def x52_1():
    return
def x52_2():
    return
def x52_3():
    return
def x53():
    return
def x53_0():
    return
def x53_1():
    return
def x53_2():
    return
def x53_3():
    return
def x54():
    return
def x54_0():
    return
def x54_1():
    return
def x54_2():
    return
def x54_3():
    return
def x55():
    return
def x55_0():
    return
def x55_2():
    return
def x55_3():
    return
def x56():
    return
def x56_1():
    return
def x56_2():
    return
def x57():
    return
def x57_1():
    return
def x57_2():
    return
def x57_3():
    return
def x58():
    return
def x58_1():
    return
def x58_2():
    return
def x58_3():
    return
def x59():
    return
def x59_1():
    return
def x59_2():
    return
def x59_3():
    return
def x60():
    return
def x60_1():
    return
def x60_2():
    return
def x60_3():
    return
def x61():
    return
def x61_1():
    return
def x61_2():
    return
def x61_3():
    return
def x62():
    return
def x62_1():
    return
def x62_2():
    return
def x62_3():
    return
def x63():
    return
def x63_2():
    return
def x63_3():
    return

def q1_0_0():
    global v0
    if v0:
        v0 = False
        x0_0()
def q1_0_1():
    global v0
    if v0:
        v0 = False
        x0_1()
def q1_1_0():
    global v1
    if v1:
        v1 = False
        x1_0()
def q1_1_1():
    global v1
    if v1:
        v1 = False
        x1_1()
def q1_1_3():
    global v1
    if v1:
        v1 = False
        x1_3()
def q1_2_0():
    global v2
    if v2:
        v2 = False
        x2_0()
def q1_2_1():
    global v2
    if v2:
        v2 = False
        x2_1()
def q1_2_3():
    global v2
    if v2:
        v2 = False
        x2_3()
def q1_3_0():
    global v3
    if v3:
        v3 = False
        x3_0()
def q1_3_1():
    global v3
    if v3:
        v3 = False
        x3_1()
def q1_3_3():
    global v3
    if v3:
        v3 = False
        x3_3()
def q1_4_0():
    global v4
    if v4:
        v4 = False
        x4_0()
def q1_4_1():
    global v4
    if v4:
        v4 = False
        x4_1()
def q1_4_3():
    global v4
    if v4:
        v4 = False
        x4_3()
def q1_5_0():
    global v5
    if v5:
        v5 = False
        x5_0()
def q1_5_1():
    global v5
    if v5:
        v5 = False
        x5_1()
def q1_5_3():
    global v5
    if v5:
        v5 = False
        x5_3()
def q1_6_0():
    global v6
    if v6:
        v6 = False
        x6_0()
def q1_6_1():
    global v6
    if v6:
        v6 = False
        x6_1()
def q1_6_3():
    global v6
    if v6:
        v6 = False
        x6_3()
def q1_7_0():
    global v7
    if v7:
        v7 = False
        x7_0()
def q1_7_3():
    global v7
    if v7:
        v7 = False
        x7_3()
def q1_8_0():
    global v8
    if v8:
        v8 = False
        x8_0()
def q1_8_1():
    global v8
    if v8:
        v8 = False
        x8_1()
def q1_8_2():
    global v8
    if v8:
        v8 = False
        x8_2()
def q1_9_0():
    global v9
    if v9:
        v9 = False
        x9_0()
def q1_9_1():
    global v9
    if v9:
        v9 = False
        x9_1()
def q1_9_2():
    global v9
    if v9:
        v9 = False
        x9_2()
def q1_9_3():
    global v9
    if v9:
        v9 = False
        x9_3()
def q1_10_0():
    global v10
    if v10:
        v10 = False
        x10_0()
def q1_10_1():
    global v10
    if v10:
        v10 = False
        x10_1()
def q1_10_2():
    global v10
    if v10:
        v10 = False
        x10_2()
def q1_10_3():
    global v10
    if v10:
        v10 = False
        x10_3()
def q1_11_0():
    global v11
    if v11:
        v11 = False
        x11_0()
def q1_11_1():
    global v11
    if v11:
        v11 = False
        x11_1()
def q1_11_2():
    global v11
    if v11:
        v11 = False
        x11_2()
def q1_11_3():
    global v11
    if v11:
        v11 = False
        x11_3()
def q1_12_0():
    global v12
    if v12:
        v12 = False
        x12_0()
def q1_12_1():
    global v12
    if v12:
        v12 = False
        x12_1()
def q1_12_2():
    global v12
    if v12:
        v12 = False
        x12_2()
def q1_12_3():
    global v12
    if v12:
        v12 = False
        x12_3()
def q1_13_0():
    global v13
    if v13:
        v13 = False
        x13_0()
def q1_13_1():
    global v13
    if v13:
        v13 = False
        x13_1()
def q1_13_2():
    global v13
    if v13:
        v13 = False
        x13_2()
def q1_13_3():
    global v13
    if v13:
        v13 = False
        x13_3()
def q1_14_0():
    global v14
    if v14:
        v14 = False
        x14_0()
def q1_14_1():
    global v14
    if v14:
        v14 = False
        x14_1()
def q1_14_2():
    global v14
    if v14:
        v14 = False
        x14_2()
def q1_14_3():
    global v14
    if v14:
        v14 = False
        x14_3()
def q1_15_0():
    global v15
    if v15:
        v15 = False
        x15_0()
def q1_15_2():
    global v15
    if v15:
        v15 = False
        x15_2()
def q1_15_3():
    global v15
    if v15:
        v15 = False
        x15_3()
def q1_16_0():
    global v16
    if v16:
        v16 = False
        x16_0()
def q1_16_1():
    global v16
    if v16:
        v16 = False
        x16_1()
def q1_16_2():
    global v16
    if v16:
        v16 = False
        x16_2()
def q1_17_0():
    global v17
    if v17:
        v17 = False
        x17_0()
def q1_17_1():
    global v17
    if v17:
        v17 = False
        x17_1()
def q1_17_2():
    global v17
    if v17:
        v17 = False
        x17_2()
def q1_17_3():
    global v17
    if v17:
        v17 = False
        x17_3()
def q1_18_0():
    global v18
    if v18:
        v18 = False
        x18_0()
def q1_18_1():
    global v18
    if v18:
        v18 = False
        x18_1()
def q1_18_2():
    global v18
    if v18:
        v18 = False
        x18_2()
def q1_18_3():
    global v18
    if v18:
        v18 = False
        x18_3()
def q1_19_0():
    global v19
    if v19:
        v19 = False
        x19_0()
def q1_19_1():
    global v19
    if v19:
        v19 = False
        x19_1()
def q1_19_2():
    global v19
    if v19:
        v19 = False
        x19_2()
def q1_19_3():
    global v19
    if v19:
        v19 = False
        x19_3()
def q1_20_0():
    global v20
    if v20:
        v20 = False
        x20_0()
def q1_20_1():
    global v20
    if v20:
        v20 = False
        x20_1()
def q1_20_2():
    global v20
    if v20:
        v20 = False
        x20_2()
def q1_20_3():
    global v20
    if v20:
        v20 = False
        x20_3()
def q1_21_0():
    global v21
    if v21:
        v21 = False
        x21_0()
def q1_21_1():
    global v21
    if v21:
        v21 = False
        x21_1()
def q1_21_2():
    global v21
    if v21:
        v21 = False
        x21_2()
def q1_21_3():
    global v21
    if v21:
        v21 = False
        x21_3()
def q1_22_0():
    global v22
    if v22:
        v22 = False
        x22_0()
def q1_22_1():
    global v22
    if v22:
        v22 = False
        x22_1()
def q1_22_2():
    global v22
    if v22:
        v22 = False
        x22_2()
def q1_22_3():
    global v22
    if v22:
        v22 = False
        x22_3()
def q1_23_0():
    global v23
    if v23:
        v23 = False
        x23_0()
def q1_23_2():
    global v23
    if v23:
        v23 = False
        x23_2()
def q1_23_3():
    global v23
    if v23:
        v23 = False
        x23_3()
def q1_24_0():
    global v24
    if v24:
        v24 = False
        x24_0()
def q1_24_1():
    global v24
    if v24:
        v24 = False
        x24_1()
def q1_24_2():
    global v24
    if v24:
        v24 = False
        x24_2()
def q1_25_0():
    global v25
    if v25:
        v25 = False
        x25_0()
def q1_25_1():
    global v25
    if v25:
        v25 = False
        x25_1()
def q1_25_2():
    global v25
    if v25:
        v25 = False
        x25_2()
def q1_25_3():
    global v25
    if v25:
        v25 = False
        x25_3()
def q1_26_0():
    global v26
    if v26:
        v26 = False
        x26_0()
def q1_26_1():
    global v26
    if v26:
        v26 = False
        x26_1()
def q1_26_2():
    global v26
    if v26:
        v26 = False
        x26_2()
def q1_26_3():
    global v26
    if v26:
        v26 = False
        x26_3()
def q1_27_0():
    global v27
    if v27:
        v27 = False
        x27_0()
def q1_27_1():
    global v27
    if v27:
        v27 = False
        x27_1()
def q1_27_2():
    global v27
    if v27:
        v27 = False
        x27_2()
def q1_27_3():
    global v27
    if v27:
        v27 = False
        x27_3()
def q1_28_0():
    global v28
    if v28:
        v28 = False
        x28_0()
def q1_28_1():
    global v28
    if v28:
        v28 = False
        x28_1()
def q1_28_2():
    global v28
    if v28:
        v28 = False
        x28_2()
def q1_28_3():
    global v28
    if v28:
        v28 = False
        x28_3()
def q1_29_0():
    global v29
    if v29:
        v29 = False
        x29_0()
def q1_29_1():
    global v29
    if v29:
        v29 = False
        x29_1()
def q1_29_2():
    global v29
    if v29:
        v29 = False
        x29_2()
def q1_29_3():
    global v29
    if v29:
        v29 = False
        x29_3()
def q1_30_0():
    global v30
    if v30:
        v30 = False
        x30_0()
def q1_30_1():
    global v30
    if v30:
        v30 = False
        x30_1()
def q1_30_2():
    global v30
    if v30:
        v30 = False
        x30_2()
def q1_30_3():
    global v30
    if v30:
        v30 = False
        x30_3()
def q1_31_0():
    global v31
    if v31:
        v31 = False
        x31_0()
def q1_31_2():
    global v31
    if v31:
        v31 = False
        x31_2()
def q1_31_3():
    global v31
    if v31:
        v31 = False
        x31_3()
def q1_32_0():
    global v32
    if v32:
        v32 = False
        x32_0()
def q1_32_1():
    global v32
    if v32:
        v32 = False
        x32_1()
def q1_32_2():
    global v32
    if v32:
        v32 = False
        x32_2()
def q1_33_0():
    global v33
    if v33:
        v33 = False
        x33_0()
def q1_33_1():
    global v33
    if v33:
        v33 = False
        x33_1()
def q1_33_2():
    global v33
    if v33:
        v33 = False
        x33_2()
def q1_33_3():
    global v33
    if v33:
        v33 = False
        x33_3()
def q1_34_0():
    global v34
    if v34:
        v34 = False
        x34_0()
def q1_34_1():
    global v34
    if v34:
        v34 = False
        x34_1()
def q1_34_2():
    global v34
    if v34:
        v34 = False
        x34_2()
def q1_34_3():
    global v34
    if v34:
        v34 = False
        x34_3()
def q1_35_0():
    global v35
    if v35:
        v35 = False
        x35_0()
def q1_35_1():
    global v35
    if v35:
        v35 = False
        x35_1()
def q1_35_2():
    global v35
    if v35:
        v35 = False
        x35_2()
def q1_35_3():
    global v35
    if v35:
        v35 = False
        x35_3()
def q1_36_0():
    global v36
    if v36:
        v36 = False
        x36_0()
def q1_36_1():
    global v36
    if v36:
        v36 = False
        x36_1()
def q1_36_2():
    global v36
    if v36:
        v36 = False
        x36_2()
def q1_36_3():
    global v36
    if v36:
        v36 = False
        x36_3()
def q1_37_0():
    global v37
    if v37:
        v37 = False
        x37_0()
def q1_37_1():
    global v37
    if v37:
        v37 = False
        x37_1()
def q1_37_2():
    global v37
    if v37:
        v37 = False
        x37_2()
def q1_37_3():
    global v37
    if v37:
        v37 = False
        x37_3()
def q1_38_0():
    global v38
    if v38:
        v38 = False
        x38_0()
def q1_38_1():
    global v38
    if v38:
        v38 = False
        x38_1()
def q1_38_2():
    global v38
    if v38:
        v38 = False
        x38_2()
def q1_38_3():
    global v38
    if v38:
        v38 = False
        x38_3()
def q1_39_0():
    global v39
    if v39:
        v39 = False
        x39_0()
def q1_39_2():
    global v39
    if v39:
        v39 = False
        x39_2()
def q1_39_3():
    global v39
    if v39:
        v39 = False
        x39_3()
def q1_40_0():
    global v40
    if v40:
        v40 = False
        x40_0()
def q1_40_1():
    global v40
    if v40:
        v40 = False
        x40_1()
def q1_40_2():
    global v40
    if v40:
        v40 = False
        x40_2()
def q1_41_0():
    global v41
    if v41:
        v41 = False
        x41_0()
def q1_41_1():
    global v41
    if v41:
        v41 = False
        x41_1()
def q1_41_2():
    global v41
    if v41:
        v41 = False
        x41_2()
def q1_41_3():
    global v41
    if v41:
        v41 = False
        x41_3()
def q1_42_0():
    global v42
    if v42:
        v42 = False
        x42_0()
def q1_42_1():
    global v42
    if v42:
        v42 = False
        x42_1()
def q1_42_2():
    global v42
    if v42:
        v42 = False
        x42_2()
def q1_42_3():
    global v42
    if v42:
        v42 = False
        x42_3()
def q1_43_0():
    global v43
    if v43:
        v43 = False
        x43_0()
def q1_43_1():
    global v43
    if v43:
        v43 = False
        x43_1()
def q1_43_2():
    global v43
    if v43:
        v43 = False
        x43_2()
def q1_43_3():
    global v43
    if v43:
        v43 = False
        x43_3()
def q1_44_0():
    global v44
    if v44:
        v44 = False
        x44_0()
def q1_44_1():
    global v44
    if v44:
        v44 = False
        x44_1()
def q1_44_2():
    global v44
    if v44:
        v44 = False
        x44_2()
def q1_44_3():
    global v44
    if v44:
        v44 = False
        x44_3()
def q1_45_0():
    global v45
    if v45:
        v45 = False
        x45_0()
def q1_45_1():
    global v45
    if v45:
        v45 = False
        x45_1()
def q1_45_2():
    global v45
    if v45:
        v45 = False
        x45_2()
def q1_45_3():
    global v45
    if v45:
        v45 = False
        x45_3()
def q1_46_0():
    global v46
    if v46:
        v46 = False
        x46_0()
def q1_46_1():
    global v46
    if v46:
        v46 = False
        x46_1()
def q1_46_2():
    global v46
    if v46:
        v46 = False
        x46_2()
def q1_46_3():
    global v46
    if v46:
        v46 = False
        x46_3()
def q1_47_0():
    global v47
    if v47:
        v47 = False
        x47_0()
def q1_47_2():
    global v47
    if v47:
        v47 = False
        x47_2()
def q1_47_3():
    global v47
    if v47:
        v47 = False
        x47_3()
def q1_48_0():
    global v48
    if v48:
        v48 = False
        x48_0()
def q1_48_1():
    global v48
    if v48:
        v48 = False
        x48_1()
def q1_48_2():
    global v48
    if v48:
        v48 = False
        x48_2()
def q1_49_0():
    global v49
    if v49:
        v49 = False
        x49_0()
def q1_49_1():
    global v49
    if v49:
        v49 = False
        x49_1()
def q1_49_2():
    global v49
    if v49:
        v49 = False
        x49_2()
def q1_49_3():
    global v49
    if v49:
        v49 = False
        x49_3()
def q1_50_0():
    global v50
    if v50:
        v50 = False
        x50_0()
def q1_50_1():
    global v50
    if v50:
        v50 = False
        x50_1()
def q1_50_2():
    global v50
    if v50:
        v50 = False
        x50_2()
def q1_50_3():
    global v50
    if v50:
        v50 = False
        x50_3()
def q1_51_0():
    global v51
    if v51:
        v51 = False
        x51_0()
def q1_51_1():
    global v51
    if v51:
        v51 = False
        x51_1()
def q1_51_2():
    global v51
    if v51:
        v51 = False
        x51_2()
def q1_51_3():
    global v51
    if v51:
        v51 = False
        x51_3()
def q1_52_0():
    global v52
    if v52:
        v52 = False
        x52_0()
def q1_52_1():
    global v52
    if v52:
        v52 = False
        x52_1()
def q1_52_2():
    global v52
    if v52:
        v52 = False
        x52_2()
def q1_52_3():
    global v52
    if v52:
        v52 = False
        x52_3()
def q1_53_0():
    global v53
    if v53:
        v53 = False
        x53_0()
def q1_53_1():
    global v53
    if v53:
        v53 = False
        x53_1()
def q1_53_2():
    global v53
    if v53:
        v53 = False
        x53_2()
def q1_53_3():
    global v53
    if v53:
        v53 = False
        x53_3()
def q1_54_0():
    global v54
    if v54:
        v54 = False
        x54_0()
def q1_54_1():
    global v54
    if v54:
        v54 = False
        x54_1()
def q1_54_2():
    global v54
    if v54:
        v54 = False
        x54_2()
def q1_54_3():
    global v54
    if v54:
        v54 = False
        x54_3()
def q1_55_0():
    global v55
    if v55:
        v55 = False
        x55_0()
def q1_55_2():
    global v55
    if v55:
        v55 = False
        x55_2()
def q1_55_3():
    global v55
    if v55:
        v55 = False
        x55_3()
def q1_56_1():
    global v56
    if v56:
        v56 = False
        x56_1()
def q1_56_2():
    global v56
    if v56:
        v56 = False
        x56_2()
def q1_57_1():
    global v57
    if v57:
        v57 = False
        x57_1()
def q1_57_2():
    global v57
    if v57:
        v57 = False
        x57_2()
def q1_57_3():
    global v57
    if v57:
        v57 = False
        x57_3()
def q1_58_1():
    global v58
    if v58:
        v58 = False
        x58_1()
def q1_58_2():
    global v58
    if v58:
        v58 = False
        x58_2()
def q1_58_3():
    global v58
    if v58:
        v58 = False
        x58_3()
def q1_59_1():
    global v59
    if v59:
        v59 = False
        x59_1()
def q1_59_2():
    global v59
    if v59:
        v59 = False
        x59_2()
def q1_59_3():
    global v59
    if v59:
        v59 = False
        x59_3()
def q1_60_1():
    global v60
    if v60:
        v60 = False
        x60_1()
def q1_60_2():
    global v60
    if v60:
        v60 = False
        x60_2()
def q1_60_3():
    global v60
    if v60:
        v60 = False
        x60_3()
def q1_61_1():
    global v61
    if v61:
        v61 = False
        x61_1()
def q1_61_2():
    global v61
    if v61:
        v61 = False
        x61_2()
def q1_61_3():
    global v61
    if v61:
        v61 = False
        x61_3()
def q1_62_1():
    global v62
    if v62:
        v62 = False
        x62_1()
def q1_62_2():
    global v62
    if v62:
        v62 = False
        x62_2()
def q1_62_3():
    global v62
    if v62:
        v62 = False
        x62_3()
def q1_63_2():
    global v63
    if v63:
        v63 = False
        x63_2()
def q1_63_3():
    global v63
    if v63:
        v63 = False
        x63_3()

def e_0_1():
    global v8
    global p8
    if v8:
        p8 = s_8_0
        if ny0:
            v8 = False
            x8_2()
        else:
            q1.append(q1_8_2)
def e_0_2():
    global v1
    global p1
    if v1:
        p1 = s_1_0
        if ex0:
            v1 = False
            x1_3()
        else:
            q1.append(q1_1_3)
def e_0_3():
    global v8
    global p8
    global v1
    global p1
    if v8:
        p8 = s_8_0
        if ny0:
            v8 = False
            x8_2()
        else:
            q1.append(q1_8_2)
    if v1:
        p1 = s_1_0
        if ex0:
            v1 = False
            x1_3()
        else:
            q1.append(q1_1_3)
def e_1_1():
    global v9
    global p9
    if v9:
        p9 = s_9_1
        if ny0:
            v9 = False
            x9_2()
        else:
            q1.append(q1_9_2)
def e_1_2():
    global v2
    global p2
    if v2:
        p2 = s_2_1
        if ex1:
            v2 = False
            x2_3()
        else:
            q1.append(q1_2_3)
def e_1_3():
    global v9
    global p9
    global v2
    global p2
    if v9:
        p9 = s_9_1
        if ny0:
            v9 = False
            x9_2()
        else:
            q1.append(q1_9_2)
    if v2:
        p2 = s_2_1
        if ex1:
            v2 = False
            x2_3()
        else:
            q1.append(q1_2_3)
def e_1_8():
    global v0
    global p0
    if v0:
        p0 = s_0_1
        if wx1:
            v0 = False
            x0_1()
        else:
            q1.append(q1_0_1)
def e_1_9():
    global v9
    global p9
    global v0
    global p0
    if v9:
        p9 = s_9_1
        if ny0:
            v9 = False
            x9_2()
        else:
            q1.append(q1_9_2)
    if v0:
        p0 = s_0_1
        if wx1:
            v0 = False
            x0_1()
        else:
            q1.append(q1_0_1)
def e_1_10():
    global v2
    global p2
    global v0
    global p0
    if v2:
        p2 = s_2_1
        if ex1:
            v2 = False
            x2_3()
        else:
            q1.append(q1_2_3)
    if v0:
        p0 = s_0_1
        if wx1:
            v0 = False
            x0_1()
        else:
            q1.append(q1_0_1)
def e_1_11():
    global v9
    global p9
    global v2
    global p2
    global v0
    global p0
    if v9:
        p9 = s_9_1
        if ny0:
            v9 = False
            x9_2()
        else:
            q1.append(q1_9_2)
    if v2:
        p2 = s_2_1
        if ex1:
            v2 = False
            x2_3()
        else:
            q1.append(q1_2_3)
    if v0:
        p0 = s_0_1
        if wx1:
            v0 = False
            x0_1()
        else:
            q1.append(q1_0_1)
def e_2_1():
    global v10
    global p10
    if v10:
        p10 = s_10_2
        if ny0:
            v10 = False
            x10_2()
        else:
            q1.append(q1_10_2)
def e_2_2():
    global v3
    global p3
    if v3:
        p3 = s_3_2
        if ex2:
            v3 = False
            x3_3()
        else:
            q1.append(q1_3_3)
def e_2_3():
    global v10
    global p10
    global v3
    global p3
    if v10:
        p10 = s_10_2
        if ny0:
            v10 = False
            x10_2()
        else:
            q1.append(q1_10_2)
    if v3:
        p3 = s_3_2
        if ex2:
            v3 = False
            x3_3()
        else:
            q1.append(q1_3_3)
def e_2_8():
    global v1
    global p1
    if v1:
        p1 = s_1_2
        if wx2:
            v1 = False
            x1_1()
        else:
            q1.append(q1_1_1)
def e_2_9():
    global v10
    global p10
    global v1
    global p1
    if v10:
        p10 = s_10_2
        if ny0:
            v10 = False
            x10_2()
        else:
            q1.append(q1_10_2)
    if v1:
        p1 = s_1_2
        if wx2:
            v1 = False
            x1_1()
        else:
            q1.append(q1_1_1)
def e_2_10():
    global v3
    global p3
    global v1
    global p1
    if v3:
        p3 = s_3_2
        if ex2:
            v3 = False
            x3_3()
        else:
            q1.append(q1_3_3)
    if v1:
        p1 = s_1_2
        if wx2:
            v1 = False
            x1_1()
        else:
            q1.append(q1_1_1)
def e_2_11():
    global v10
    global p10
    global v3
    global p3
    global v1
    global p1
    if v10:
        p10 = s_10_2
        if ny0:
            v10 = False
            x10_2()
        else:
            q1.append(q1_10_2)
    if v3:
        p3 = s_3_2
        if ex2:
            v3 = False
            x3_3()
        else:
            q1.append(q1_3_3)
    if v1:
        p1 = s_1_2
        if wx2:
            v1 = False
            x1_1()
        else:
            q1.append(q1_1_1)
def e_3_1():
    global v11
    global p11
    if v11:
        p11 = s_11_3
        if ny0:
            v11 = False
            x11_2()
        else:
            q1.append(q1_11_2)
def e_3_2():
    global v4
    global p4
    if v4:
        p4 = s_4_3
        if ex3:
            v4 = False
            x4_3()
        else:
            q1.append(q1_4_3)
def e_3_3():
    global v11
    global p11
    global v4
    global p4
    if v11:
        p11 = s_11_3
        if ny0:
            v11 = False
            x11_2()
        else:
            q1.append(q1_11_2)
    if v4:
        p4 = s_4_3
        if ex3:
            v4 = False
            x4_3()
        else:
            q1.append(q1_4_3)
def e_3_8():
    global v2
    global p2
    if v2:
        p2 = s_2_3
        if wx3:
            v2 = False
            x2_1()
        else:
            q1.append(q1_2_1)
def e_3_9():
    global v11
    global p11
    global v2
    global p2
    if v11:
        p11 = s_11_3
        if ny0:
            v11 = False
            x11_2()
        else:
            q1.append(q1_11_2)
    if v2:
        p2 = s_2_3
        if wx3:
            v2 = False
            x2_1()
        else:
            q1.append(q1_2_1)
def e_3_10():
    global v4
    global p4
    global v2
    global p2
    if v4:
        p4 = s_4_3
        if ex3:
            v4 = False
            x4_3()
        else:
            q1.append(q1_4_3)
    if v2:
        p2 = s_2_3
        if wx3:
            v2 = False
            x2_1()
        else:
            q1.append(q1_2_1)
def e_3_11():
    global v11
    global p11
    global v4
    global p4
    global v2
    global p2
    if v11:
        p11 = s_11_3
        if ny0:
            v11 = False
            x11_2()
        else:
            q1.append(q1_11_2)
    if v4:
        p4 = s_4_3
        if ex3:
            v4 = False
            x4_3()
        else:
            q1.append(q1_4_3)
    if v2:
        p2 = s_2_3
        if wx3:
            v2 = False
            x2_1()
        else:
            q1.append(q1_2_1)
def e_4_1():
    global v12
    global p12
    if v12:
        p12 = s_12_4
        if ny0:
            v12 = False
            x12_2()
        else:
            q1.append(q1_12_2)
def e_4_2():
    global v5
    global p5
    if v5:
        p5 = s_5_4
        if ex4:
            v5 = False
            x5_3()
        else:
            q1.append(q1_5_3)
def e_4_3():
    global v12
    global p12
    global v5
    global p5
    if v12:
        p12 = s_12_4
        if ny0:
            v12 = False
            x12_2()
        else:
            q1.append(q1_12_2)
    if v5:
        p5 = s_5_4
        if ex4:
            v5 = False
            x5_3()
        else:
            q1.append(q1_5_3)
def e_4_8():
    global v3
    global p3
    if v3:
        p3 = s_3_4
        if wx4:
            v3 = False
            x3_1()
        else:
            q1.append(q1_3_1)
def e_4_9():
    global v12
    global p12
    global v3
    global p3
    if v12:
        p12 = s_12_4
        if ny0:
            v12 = False
            x12_2()
        else:
            q1.append(q1_12_2)
    if v3:
        p3 = s_3_4
        if wx4:
            v3 = False
            x3_1()
        else:
            q1.append(q1_3_1)
def e_4_10():
    global v5
    global p5
    global v3
    global p3
    if v5:
        p5 = s_5_4
        if ex4:
            v5 = False
            x5_3()
        else:
            q1.append(q1_5_3)
    if v3:
        p3 = s_3_4
        if wx4:
            v3 = False
            x3_1()
        else:
            q1.append(q1_3_1)
def e_4_11():
    global v12
    global p12
    global v5
    global p5
    global v3
    global p3
    if v12:
        p12 = s_12_4
        if ny0:
            v12 = False
            x12_2()
        else:
            q1.append(q1_12_2)
    if v5:
        p5 = s_5_4
        if ex4:
            v5 = False
            x5_3()
        else:
            q1.append(q1_5_3)
    if v3:
        p3 = s_3_4
        if wx4:
            v3 = False
            x3_1()
        else:
            q1.append(q1_3_1)
def e_5_1():
    global v13
    global p13
    if v13:
        p13 = s_13_5
        if ny0:
            v13 = False
            x13_2()
        else:
            q1.append(q1_13_2)
def e_5_2():
    global v6
    global p6
    if v6:
        p6 = s_6_5
        if ex5:
            v6 = False
            x6_3()
        else:
            q1.append(q1_6_3)
def e_5_3():
    global v13
    global p13
    global v6
    global p6
    if v13:
        p13 = s_13_5
        if ny0:
            v13 = False
            x13_2()
        else:
            q1.append(q1_13_2)
    if v6:
        p6 = s_6_5
        if ex5:
            v6 = False
            x6_3()
        else:
            q1.append(q1_6_3)
def e_5_8():
    global v4
    global p4
    if v4:
        p4 = s_4_5
        if wx5:
            v4 = False
            x4_1()
        else:
            q1.append(q1_4_1)
def e_5_9():
    global v13
    global p13
    global v4
    global p4
    if v13:
        p13 = s_13_5
        if ny0:
            v13 = False
            x13_2()
        else:
            q1.append(q1_13_2)
    if v4:
        p4 = s_4_5
        if wx5:
            v4 = False
            x4_1()
        else:
            q1.append(q1_4_1)
def e_5_10():
    global v6
    global p6
    global v4
    global p4
    if v6:
        p6 = s_6_5
        if ex5:
            v6 = False
            x6_3()
        else:
            q1.append(q1_6_3)
    if v4:
        p4 = s_4_5
        if wx5:
            v4 = False
            x4_1()
        else:
            q1.append(q1_4_1)
def e_5_11():
    global v13
    global p13
    global v6
    global p6
    global v4
    global p4
    if v13:
        p13 = s_13_5
        if ny0:
            v13 = False
            x13_2()
        else:
            q1.append(q1_13_2)
    if v6:
        p6 = s_6_5
        if ex5:
            v6 = False
            x6_3()
        else:
            q1.append(q1_6_3)
    if v4:
        p4 = s_4_5
        if wx5:
            v4 = False
            x4_1()
        else:
            q1.append(q1_4_1)
def e_6_1():
    global v14
    global p14
    if v14:
        p14 = s_14_6
        if ny0:
            v14 = False
            x14_2()
        else:
            q1.append(q1_14_2)
def e_6_2():
    global v7
    global p7
    if v7:
        p7 = s_7_6
        if ex6:
            v7 = False
            x7_3()
        else:
            q1.append(q1_7_3)
def e_6_3():
    global v14
    global p14
    global v7
    global p7
    if v14:
        p14 = s_14_6
        if ny0:
            v14 = False
            x14_2()
        else:
            q1.append(q1_14_2)
    if v7:
        p7 = s_7_6
        if ex6:
            v7 = False
            x7_3()
        else:
            q1.append(q1_7_3)
def e_6_8():
    global v5
    global p5
    if v5:
        p5 = s_5_6
        if wx6:
            v5 = False
            x5_1()
        else:
            q1.append(q1_5_1)
def e_6_9():
    global v14
    global p14
    global v5
    global p5
    if v14:
        p14 = s_14_6
        if ny0:
            v14 = False
            x14_2()
        else:
            q1.append(q1_14_2)
    if v5:
        p5 = s_5_6
        if wx6:
            v5 = False
            x5_1()
        else:
            q1.append(q1_5_1)
def e_6_10():
    global v7
    global p7
    global v5
    global p5
    if v7:
        p7 = s_7_6
        if ex6:
            v7 = False
            x7_3()
        else:
            q1.append(q1_7_3)
    if v5:
        p5 = s_5_6
        if wx6:
            v5 = False
            x5_1()
        else:
            q1.append(q1_5_1)
def e_6_11():
    global v14
    global p14
    global v7
    global p7
    global v5
    global p5
    if v14:
        p14 = s_14_6
        if ny0:
            v14 = False
            x14_2()
        else:
            q1.append(q1_14_2)
    if v7:
        p7 = s_7_6
        if ex6:
            v7 = False
            x7_3()
        else:
            q1.append(q1_7_3)
    if v5:
        p5 = s_5_6
        if wx6:
            v5 = False
            x5_1()
        else:
            q1.append(q1_5_1)
def e_7_1():
    global v15
    global p15
    if v15:
        p15 = s_15_7
        if ny0:
            v15 = False
            x15_2()
        else:
            q1.append(q1_15_2)
def e_7_8():
    global v6
    global p6
    if v6:
        p6 = s_6_7
        if wx7:
            v6 = False
            x6_1()
        else:
            q1.append(q1_6_1)
def e_7_9():
    global v15
    global p15
    global v6
    global p6
    if v15:
        p15 = s_15_7
        if ny0:
            v15 = False
            x15_2()
        else:
            q1.append(q1_15_2)
    if v6:
        p6 = s_6_7
        if wx7:
            v6 = False
            x6_1()
        else:
            q1.append(q1_6_1)
def e_8_1():
    global v16
    global p16
    if v16:
        p16 = s_16_8
        if ny1:
            v16 = False
            x16_2()
        else:
            q1.append(q1_16_2)
def e_8_2():
    global v9
    global p9
    if v9:
        p9 = s_9_8
        if ex0:
            v9 = False
            x9_3()
        else:
            q1.append(q1_9_3)
def e_8_3():
    global v16
    global p16
    global v9
    global p9
    if v16:
        p16 = s_16_8
        if ny1:
            v16 = False
            x16_2()
        else:
            q1.append(q1_16_2)
    if v9:
        p9 = s_9_8
        if ex0:
            v9 = False
            x9_3()
        else:
            q1.append(q1_9_3)
def e_8_4():
    global v0
    global p0
    if v0:
        p0 = s_0_8
        if sy1:
            v0 = False
            x0_0()
        else:
            q1.append(q1_0_0)
def e_8_5():
    global v16
    global p16
    global v0
    global p0
    if v16:
        p16 = s_16_8
        if ny1:
            v16 = False
            x16_2()
        else:
            q1.append(q1_16_2)
    if v0:
        p0 = s_0_8
        if sy1:
            v0 = False
            x0_0()
        else:
            q1.append(q1_0_0)
def e_8_6():
    global v9
    global p9
    global v0
    global p0
    if v9:
        p9 = s_9_8
        if ex0:
            v9 = False
            x9_3()
        else:
            q1.append(q1_9_3)
    if v0:
        p0 = s_0_8
        if sy1:
            v0 = False
            x0_0()
        else:
            q1.append(q1_0_0)
def e_8_7():
    global v16
    global p16
    global v9
    global p9
    global v0
    global p0
    if v16:
        p16 = s_16_8
        if ny1:
            v16 = False
            x16_2()
        else:
            q1.append(q1_16_2)
    if v9:
        p9 = s_9_8
        if ex0:
            v9 = False
            x9_3()
        else:
            q1.append(q1_9_3)
    if v0:
        p0 = s_0_8
        if sy1:
            v0 = False
            x0_0()
        else:
            q1.append(q1_0_0)
def e_9_1():
    global v17
    global p17
    if v17:
        p17 = s_17_9
        if ny1:
            v17 = False
            x17_2()
        else:
            q1.append(q1_17_2)
def e_9_2():
    global v10
    global p10
    if v10:
        p10 = s_10_9
        if ex1:
            v10 = False
            x10_3()
        else:
            q1.append(q1_10_3)
def e_9_3():
    global v17
    global p17
    global v10
    global p10
    if v17:
        p17 = s_17_9
        if ny1:
            v17 = False
            x17_2()
        else:
            q1.append(q1_17_2)
    if v10:
        p10 = s_10_9
        if ex1:
            v10 = False
            x10_3()
        else:
            q1.append(q1_10_3)
def e_9_4():
    global v1
    global p1
    if v1:
        p1 = s_1_9
        if sy1:
            v1 = False
            x1_0()
        else:
            q1.append(q1_1_0)
def e_9_5():
    global v17
    global p17
    global v1
    global p1
    if v17:
        p17 = s_17_9
        if ny1:
            v17 = False
            x17_2()
        else:
            q1.append(q1_17_2)
    if v1:
        p1 = s_1_9
        if sy1:
            v1 = False
            x1_0()
        else:
            q1.append(q1_1_0)
def e_9_6():
    global v10
    global p10
    global v1
    global p1
    if v10:
        p10 = s_10_9
        if ex1:
            v10 = False
            x10_3()
        else:
            q1.append(q1_10_3)
    if v1:
        p1 = s_1_9
        if sy1:
            v1 = False
            x1_0()
        else:
            q1.append(q1_1_0)
def e_9_7():
    global v17
    global p17
    global v10
    global p10
    global v1
    global p1
    if v17:
        p17 = s_17_9
        if ny1:
            v17 = False
            x17_2()
        else:
            q1.append(q1_17_2)
    if v10:
        p10 = s_10_9
        if ex1:
            v10 = False
            x10_3()
        else:
            q1.append(q1_10_3)
    if v1:
        p1 = s_1_9
        if sy1:
            v1 = False
            x1_0()
        else:
            q1.append(q1_1_0)
def e_9_8():
    global v8
    global p8
    if v8:
        p8 = s_8_9
        if wx1:
            v8 = False
            x8_1()
        else:
            q1.append(q1_8_1)
def e_9_9():
    global v17
    global p17
    global v8
    global p8
    if v17:
        p17 = s_17_9
        if ny1:
            v17 = False
            x17_2()
        else:
            q1.append(q1_17_2)
    if v8:
        p8 = s_8_9
        if wx1:
            v8 = False
            x8_1()
        else:
            q1.append(q1_8_1)
def e_9_10():
    global v10
    global p10
    global v8
    global p8
    if v10:
        p10 = s_10_9
        if ex1:
            v10 = False
            x10_3()
        else:
            q1.append(q1_10_3)
    if v8:
        p8 = s_8_9
        if wx1:
            v8 = False
            x8_1()
        else:
            q1.append(q1_8_1)
def e_9_11():
    global v17
    global p17
    global v10
    global p10
    global v8
    global p8
    if v17:
        p17 = s_17_9
        if ny1:
            v17 = False
            x17_2()
        else:
            q1.append(q1_17_2)
    if v10:
        p10 = s_10_9
        if ex1:
            v10 = False
            x10_3()
        else:
            q1.append(q1_10_3)
    if v8:
        p8 = s_8_9
        if wx1:
            v8 = False
            x8_1()
        else:
            q1.append(q1_8_1)
def e_9_12():
    global v1
    global p1
    global v8
    global p8
    if v1:
        p1 = s_1_9
        if sy1:
            v1 = False
            x1_0()
        else:
            q1.append(q1_1_0)
    if v8:
        p8 = s_8_9
        if wx1:
            v8 = False
            x8_1()
        else:
            q1.append(q1_8_1)
def e_9_13():
    global v17
    global p17
    global v1
    global p1
    global v8
    global p8
    if v17:
        p17 = s_17_9
        if ny1:
            v17 = False
            x17_2()
        else:
            q1.append(q1_17_2)
    if v1:
        p1 = s_1_9
        if sy1:
            v1 = False
            x1_0()
        else:
            q1.append(q1_1_0)
    if v8:
        p8 = s_8_9
        if wx1:
            v8 = False
            x8_1()
        else:
            q1.append(q1_8_1)
def e_9_14():
    global v10
    global p10
    global v1
    global p1
    global v8
    global p8
    if v10:
        p10 = s_10_9
        if ex1:
            v10 = False
            x10_3()
        else:
            q1.append(q1_10_3)
    if v1:
        p1 = s_1_9
        if sy1:
            v1 = False
            x1_0()
        else:
            q1.append(q1_1_0)
    if v8:
        p8 = s_8_9
        if wx1:
            v8 = False
            x8_1()
        else:
            q1.append(q1_8_1)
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
        p17 = s_17_9
        if ny1:
            v17 = False
            x17_2()
        else:
            q1.append(q1_17_2)
    if v10:
        p10 = s_10_9
        if ex1:
            v10 = False
            x10_3()
        else:
            q1.append(q1_10_3)
    if v1:
        p1 = s_1_9
        if sy1:
            v1 = False
            x1_0()
        else:
            q1.append(q1_1_0)
    if v8:
        p8 = s_8_9
        if wx1:
            v8 = False
            x8_1()
        else:
            q1.append(q1_8_1)
def e_10_1():
    global v18
    global p18
    if v18:
        p18 = s_18_10
        if ny1:
            v18 = False
            x18_2()
        else:
            q1.append(q1_18_2)
def e_10_2():
    global v11
    global p11
    if v11:
        p11 = s_11_10
        if ex2:
            v11 = False
            x11_3()
        else:
            q1.append(q1_11_3)
def e_10_3():
    global v18
    global p18
    global v11
    global p11
    if v18:
        p18 = s_18_10
        if ny1:
            v18 = False
            x18_2()
        else:
            q1.append(q1_18_2)
    if v11:
        p11 = s_11_10
        if ex2:
            v11 = False
            x11_3()
        else:
            q1.append(q1_11_3)
def e_10_4():
    global v2
    global p2
    if v2:
        p2 = s_2_10
        if sy1:
            v2 = False
            x2_0()
        else:
            q1.append(q1_2_0)
def e_10_5():
    global v18
    global p18
    global v2
    global p2
    if v18:
        p18 = s_18_10
        if ny1:
            v18 = False
            x18_2()
        else:
            q1.append(q1_18_2)
    if v2:
        p2 = s_2_10
        if sy1:
            v2 = False
            x2_0()
        else:
            q1.append(q1_2_0)
def e_10_6():
    global v11
    global p11
    global v2
    global p2
    if v11:
        p11 = s_11_10
        if ex2:
            v11 = False
            x11_3()
        else:
            q1.append(q1_11_3)
    if v2:
        p2 = s_2_10
        if sy1:
            v2 = False
            x2_0()
        else:
            q1.append(q1_2_0)
def e_10_7():
    global v18
    global p18
    global v11
    global p11
    global v2
    global p2
    if v18:
        p18 = s_18_10
        if ny1:
            v18 = False
            x18_2()
        else:
            q1.append(q1_18_2)
    if v11:
        p11 = s_11_10
        if ex2:
            v11 = False
            x11_3()
        else:
            q1.append(q1_11_3)
    if v2:
        p2 = s_2_10
        if sy1:
            v2 = False
            x2_0()
        else:
            q1.append(q1_2_0)
def e_10_8():
    global v9
    global p9
    if v9:
        p9 = s_9_10
        if wx2:
            v9 = False
            x9_1()
        else:
            q1.append(q1_9_1)
def e_10_9():
    global v18
    global p18
    global v9
    global p9
    if v18:
        p18 = s_18_10
        if ny1:
            v18 = False
            x18_2()
        else:
            q1.append(q1_18_2)
    if v9:
        p9 = s_9_10
        if wx2:
            v9 = False
            x9_1()
        else:
            q1.append(q1_9_1)
def e_10_10():
    global v11
    global p11
    global v9
    global p9
    if v11:
        p11 = s_11_10
        if ex2:
            v11 = False
            x11_3()
        else:
            q1.append(q1_11_3)
    if v9:
        p9 = s_9_10
        if wx2:
            v9 = False
            x9_1()
        else:
            q1.append(q1_9_1)
def e_10_11():
    global v18
    global p18
    global v11
    global p11
    global v9
    global p9
    if v18:
        p18 = s_18_10
        if ny1:
            v18 = False
            x18_2()
        else:
            q1.append(q1_18_2)
    if v11:
        p11 = s_11_10
        if ex2:
            v11 = False
            x11_3()
        else:
            q1.append(q1_11_3)
    if v9:
        p9 = s_9_10
        if wx2:
            v9 = False
            x9_1()
        else:
            q1.append(q1_9_1)
def e_10_12():
    global v2
    global p2
    global v9
    global p9
    if v2:
        p2 = s_2_10
        if sy1:
            v2 = False
            x2_0()
        else:
            q1.append(q1_2_0)
    if v9:
        p9 = s_9_10
        if wx2:
            v9 = False
            x9_1()
        else:
            q1.append(q1_9_1)
def e_10_13():
    global v18
    global p18
    global v2
    global p2
    global v9
    global p9
    if v18:
        p18 = s_18_10
        if ny1:
            v18 = False
            x18_2()
        else:
            q1.append(q1_18_2)
    if v2:
        p2 = s_2_10
        if sy1:
            v2 = False
            x2_0()
        else:
            q1.append(q1_2_0)
    if v9:
        p9 = s_9_10
        if wx2:
            v9 = False
            x9_1()
        else:
            q1.append(q1_9_1)
def e_10_14():
    global v11
    global p11
    global v2
    global p2
    global v9
    global p9
    if v11:
        p11 = s_11_10
        if ex2:
            v11 = False
            x11_3()
        else:
            q1.append(q1_11_3)
    if v2:
        p2 = s_2_10
        if sy1:
            v2 = False
            x2_0()
        else:
            q1.append(q1_2_0)
    if v9:
        p9 = s_9_10
        if wx2:
            v9 = False
            x9_1()
        else:
            q1.append(q1_9_1)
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
        p18 = s_18_10
        if ny1:
            v18 = False
            x18_2()
        else:
            q1.append(q1_18_2)
    if v11:
        p11 = s_11_10
        if ex2:
            v11 = False
            x11_3()
        else:
            q1.append(q1_11_3)
    if v2:
        p2 = s_2_10
        if sy1:
            v2 = False
            x2_0()
        else:
            q1.append(q1_2_0)
    if v9:
        p9 = s_9_10
        if wx2:
            v9 = False
            x9_1()
        else:
            q1.append(q1_9_1)
def e_11_1():
    global v19
    global p19
    if v19:
        p19 = s_19_11
        if ny1:
            v19 = False
            x19_2()
        else:
            q1.append(q1_19_2)
def e_11_2():
    global v12
    global p12
    if v12:
        p12 = s_12_11
        if ex3:
            v12 = False
            x12_3()
        else:
            q1.append(q1_12_3)
def e_11_3():
    global v19
    global p19
    global v12
    global p12
    if v19:
        p19 = s_19_11
        if ny1:
            v19 = False
            x19_2()
        else:
            q1.append(q1_19_2)
    if v12:
        p12 = s_12_11
        if ex3:
            v12 = False
            x12_3()
        else:
            q1.append(q1_12_3)
def e_11_4():
    global v3
    global p3
    if v3:
        p3 = s_3_11
        if sy1:
            v3 = False
            x3_0()
        else:
            q1.append(q1_3_0)
def e_11_5():
    global v19
    global p19
    global v3
    global p3
    if v19:
        p19 = s_19_11
        if ny1:
            v19 = False
            x19_2()
        else:
            q1.append(q1_19_2)
    if v3:
        p3 = s_3_11
        if sy1:
            v3 = False
            x3_0()
        else:
            q1.append(q1_3_0)
def e_11_6():
    global v12
    global p12
    global v3
    global p3
    if v12:
        p12 = s_12_11
        if ex3:
            v12 = False
            x12_3()
        else:
            q1.append(q1_12_3)
    if v3:
        p3 = s_3_11
        if sy1:
            v3 = False
            x3_0()
        else:
            q1.append(q1_3_0)
def e_11_7():
    global v19
    global p19
    global v12
    global p12
    global v3
    global p3
    if v19:
        p19 = s_19_11
        if ny1:
            v19 = False
            x19_2()
        else:
            q1.append(q1_19_2)
    if v12:
        p12 = s_12_11
        if ex3:
            v12 = False
            x12_3()
        else:
            q1.append(q1_12_3)
    if v3:
        p3 = s_3_11
        if sy1:
            v3 = False
            x3_0()
        else:
            q1.append(q1_3_0)
def e_11_8():
    global v10
    global p10
    if v10:
        p10 = s_10_11
        if wx3:
            v10 = False
            x10_1()
        else:
            q1.append(q1_10_1)
def e_11_9():
    global v19
    global p19
    global v10
    global p10
    if v19:
        p19 = s_19_11
        if ny1:
            v19 = False
            x19_2()
        else:
            q1.append(q1_19_2)
    if v10:
        p10 = s_10_11
        if wx3:
            v10 = False
            x10_1()
        else:
            q1.append(q1_10_1)
def e_11_10():
    global v12
    global p12
    global v10
    global p10
    if v12:
        p12 = s_12_11
        if ex3:
            v12 = False
            x12_3()
        else:
            q1.append(q1_12_3)
    if v10:
        p10 = s_10_11
        if wx3:
            v10 = False
            x10_1()
        else:
            q1.append(q1_10_1)
def e_11_11():
    global v19
    global p19
    global v12
    global p12
    global v10
    global p10
    if v19:
        p19 = s_19_11
        if ny1:
            v19 = False
            x19_2()
        else:
            q1.append(q1_19_2)
    if v12:
        p12 = s_12_11
        if ex3:
            v12 = False
            x12_3()
        else:
            q1.append(q1_12_3)
    if v10:
        p10 = s_10_11
        if wx3:
            v10 = False
            x10_1()
        else:
            q1.append(q1_10_1)
def e_11_12():
    global v3
    global p3
    global v10
    global p10
    if v3:
        p3 = s_3_11
        if sy1:
            v3 = False
            x3_0()
        else:
            q1.append(q1_3_0)
    if v10:
        p10 = s_10_11
        if wx3:
            v10 = False
            x10_1()
        else:
            q1.append(q1_10_1)
def e_11_13():
    global v19
    global p19
    global v3
    global p3
    global v10
    global p10
    if v19:
        p19 = s_19_11
        if ny1:
            v19 = False
            x19_2()
        else:
            q1.append(q1_19_2)
    if v3:
        p3 = s_3_11
        if sy1:
            v3 = False
            x3_0()
        else:
            q1.append(q1_3_0)
    if v10:
        p10 = s_10_11
        if wx3:
            v10 = False
            x10_1()
        else:
            q1.append(q1_10_1)
def e_11_14():
    global v12
    global p12
    global v3
    global p3
    global v10
    global p10
    if v12:
        p12 = s_12_11
        if ex3:
            v12 = False
            x12_3()
        else:
            q1.append(q1_12_3)
    if v3:
        p3 = s_3_11
        if sy1:
            v3 = False
            x3_0()
        else:
            q1.append(q1_3_0)
    if v10:
        p10 = s_10_11
        if wx3:
            v10 = False
            x10_1()
        else:
            q1.append(q1_10_1)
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
        p19 = s_19_11
        if ny1:
            v19 = False
            x19_2()
        else:
            q1.append(q1_19_2)
    if v12:
        p12 = s_12_11
        if ex3:
            v12 = False
            x12_3()
        else:
            q1.append(q1_12_3)
    if v3:
        p3 = s_3_11
        if sy1:
            v3 = False
            x3_0()
        else:
            q1.append(q1_3_0)
    if v10:
        p10 = s_10_11
        if wx3:
            v10 = False
            x10_1()
        else:
            q1.append(q1_10_1)
def e_12_1():
    global v20
    global p20
    if v20:
        p20 = s_20_12
        if ny1:
            v20 = False
            x20_2()
        else:
            q1.append(q1_20_2)
def e_12_2():
    global v13
    global p13
    if v13:
        p13 = s_13_12
        if ex4:
            v13 = False
            x13_3()
        else:
            q1.append(q1_13_3)
def e_12_3():
    global v20
    global p20
    global v13
    global p13
    if v20:
        p20 = s_20_12
        if ny1:
            v20 = False
            x20_2()
        else:
            q1.append(q1_20_2)
    if v13:
        p13 = s_13_12
        if ex4:
            v13 = False
            x13_3()
        else:
            q1.append(q1_13_3)
def e_12_4():
    global v4
    global p4
    if v4:
        p4 = s_4_12
        if sy1:
            v4 = False
            x4_0()
        else:
            q1.append(q1_4_0)
def e_12_5():
    global v20
    global p20
    global v4
    global p4
    if v20:
        p20 = s_20_12
        if ny1:
            v20 = False
            x20_2()
        else:
            q1.append(q1_20_2)
    if v4:
        p4 = s_4_12
        if sy1:
            v4 = False
            x4_0()
        else:
            q1.append(q1_4_0)
def e_12_6():
    global v13
    global p13
    global v4
    global p4
    if v13:
        p13 = s_13_12
        if ex4:
            v13 = False
            x13_3()
        else:
            q1.append(q1_13_3)
    if v4:
        p4 = s_4_12
        if sy1:
            v4 = False
            x4_0()
        else:
            q1.append(q1_4_0)
def e_12_7():
    global v20
    global p20
    global v13
    global p13
    global v4
    global p4
    if v20:
        p20 = s_20_12
        if ny1:
            v20 = False
            x20_2()
        else:
            q1.append(q1_20_2)
    if v13:
        p13 = s_13_12
        if ex4:
            v13 = False
            x13_3()
        else:
            q1.append(q1_13_3)
    if v4:
        p4 = s_4_12
        if sy1:
            v4 = False
            x4_0()
        else:
            q1.append(q1_4_0)
def e_12_8():
    global v11
    global p11
    if v11:
        p11 = s_11_12
        if wx4:
            v11 = False
            x11_1()
        else:
            q1.append(q1_11_1)
def e_12_9():
    global v20
    global p20
    global v11
    global p11
    if v20:
        p20 = s_20_12
        if ny1:
            v20 = False
            x20_2()
        else:
            q1.append(q1_20_2)
    if v11:
        p11 = s_11_12
        if wx4:
            v11 = False
            x11_1()
        else:
            q1.append(q1_11_1)
def e_12_10():
    global v13
    global p13
    global v11
    global p11
    if v13:
        p13 = s_13_12
        if ex4:
            v13 = False
            x13_3()
        else:
            q1.append(q1_13_3)
    if v11:
        p11 = s_11_12
        if wx4:
            v11 = False
            x11_1()
        else:
            q1.append(q1_11_1)
def e_12_11():
    global v20
    global p20
    global v13
    global p13
    global v11
    global p11
    if v20:
        p20 = s_20_12
        if ny1:
            v20 = False
            x20_2()
        else:
            q1.append(q1_20_2)
    if v13:
        p13 = s_13_12
        if ex4:
            v13 = False
            x13_3()
        else:
            q1.append(q1_13_3)
    if v11:
        p11 = s_11_12
        if wx4:
            v11 = False
            x11_1()
        else:
            q1.append(q1_11_1)
def e_12_12():
    global v4
    global p4
    global v11
    global p11
    if v4:
        p4 = s_4_12
        if sy1:
            v4 = False
            x4_0()
        else:
            q1.append(q1_4_0)
    if v11:
        p11 = s_11_12
        if wx4:
            v11 = False
            x11_1()
        else:
            q1.append(q1_11_1)
def e_12_13():
    global v20
    global p20
    global v4
    global p4
    global v11
    global p11
    if v20:
        p20 = s_20_12
        if ny1:
            v20 = False
            x20_2()
        else:
            q1.append(q1_20_2)
    if v4:
        p4 = s_4_12
        if sy1:
            v4 = False
            x4_0()
        else:
            q1.append(q1_4_0)
    if v11:
        p11 = s_11_12
        if wx4:
            v11 = False
            x11_1()
        else:
            q1.append(q1_11_1)
def e_12_14():
    global v13
    global p13
    global v4
    global p4
    global v11
    global p11
    if v13:
        p13 = s_13_12
        if ex4:
            v13 = False
            x13_3()
        else:
            q1.append(q1_13_3)
    if v4:
        p4 = s_4_12
        if sy1:
            v4 = False
            x4_0()
        else:
            q1.append(q1_4_0)
    if v11:
        p11 = s_11_12
        if wx4:
            v11 = False
            x11_1()
        else:
            q1.append(q1_11_1)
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
        p20 = s_20_12
        if ny1:
            v20 = False
            x20_2()
        else:
            q1.append(q1_20_2)
    if v13:
        p13 = s_13_12
        if ex4:
            v13 = False
            x13_3()
        else:
            q1.append(q1_13_3)
    if v4:
        p4 = s_4_12
        if sy1:
            v4 = False
            x4_0()
        else:
            q1.append(q1_4_0)
    if v11:
        p11 = s_11_12
        if wx4:
            v11 = False
            x11_1()
        else:
            q1.append(q1_11_1)
def e_13_1():
    global v21
    global p21
    if v21:
        p21 = s_21_13
        if ny1:
            v21 = False
            x21_2()
        else:
            q1.append(q1_21_2)
def e_13_2():
    global v14
    global p14
    if v14:
        p14 = s_14_13
        if ex5:
            v14 = False
            x14_3()
        else:
            q1.append(q1_14_3)
def e_13_3():
    global v21
    global p21
    global v14
    global p14
    if v21:
        p21 = s_21_13
        if ny1:
            v21 = False
            x21_2()
        else:
            q1.append(q1_21_2)
    if v14:
        p14 = s_14_13
        if ex5:
            v14 = False
            x14_3()
        else:
            q1.append(q1_14_3)
def e_13_4():
    global v5
    global p5
    if v5:
        p5 = s_5_13
        if sy1:
            v5 = False
            x5_0()
        else:
            q1.append(q1_5_0)
def e_13_5():
    global v21
    global p21
    global v5
    global p5
    if v21:
        p21 = s_21_13
        if ny1:
            v21 = False
            x21_2()
        else:
            q1.append(q1_21_2)
    if v5:
        p5 = s_5_13
        if sy1:
            v5 = False
            x5_0()
        else:
            q1.append(q1_5_0)
def e_13_6():
    global v14
    global p14
    global v5
    global p5
    if v14:
        p14 = s_14_13
        if ex5:
            v14 = False
            x14_3()
        else:
            q1.append(q1_14_3)
    if v5:
        p5 = s_5_13
        if sy1:
            v5 = False
            x5_0()
        else:
            q1.append(q1_5_0)
def e_13_7():
    global v21
    global p21
    global v14
    global p14
    global v5
    global p5
    if v21:
        p21 = s_21_13
        if ny1:
            v21 = False
            x21_2()
        else:
            q1.append(q1_21_2)
    if v14:
        p14 = s_14_13
        if ex5:
            v14 = False
            x14_3()
        else:
            q1.append(q1_14_3)
    if v5:
        p5 = s_5_13
        if sy1:
            v5 = False
            x5_0()
        else:
            q1.append(q1_5_0)
def e_13_8():
    global v12
    global p12
    if v12:
        p12 = s_12_13
        if wx5:
            v12 = False
            x12_1()
        else:
            q1.append(q1_12_1)
def e_13_9():
    global v21
    global p21
    global v12
    global p12
    if v21:
        p21 = s_21_13
        if ny1:
            v21 = False
            x21_2()
        else:
            q1.append(q1_21_2)
    if v12:
        p12 = s_12_13
        if wx5:
            v12 = False
            x12_1()
        else:
            q1.append(q1_12_1)
def e_13_10():
    global v14
    global p14
    global v12
    global p12
    if v14:
        p14 = s_14_13
        if ex5:
            v14 = False
            x14_3()
        else:
            q1.append(q1_14_3)
    if v12:
        p12 = s_12_13
        if wx5:
            v12 = False
            x12_1()
        else:
            q1.append(q1_12_1)
def e_13_11():
    global v21
    global p21
    global v14
    global p14
    global v12
    global p12
    if v21:
        p21 = s_21_13
        if ny1:
            v21 = False
            x21_2()
        else:
            q1.append(q1_21_2)
    if v14:
        p14 = s_14_13
        if ex5:
            v14 = False
            x14_3()
        else:
            q1.append(q1_14_3)
    if v12:
        p12 = s_12_13
        if wx5:
            v12 = False
            x12_1()
        else:
            q1.append(q1_12_1)
def e_13_12():
    global v5
    global p5
    global v12
    global p12
    if v5:
        p5 = s_5_13
        if sy1:
            v5 = False
            x5_0()
        else:
            q1.append(q1_5_0)
    if v12:
        p12 = s_12_13
        if wx5:
            v12 = False
            x12_1()
        else:
            q1.append(q1_12_1)
def e_13_13():
    global v21
    global p21
    global v5
    global p5
    global v12
    global p12
    if v21:
        p21 = s_21_13
        if ny1:
            v21 = False
            x21_2()
        else:
            q1.append(q1_21_2)
    if v5:
        p5 = s_5_13
        if sy1:
            v5 = False
            x5_0()
        else:
            q1.append(q1_5_0)
    if v12:
        p12 = s_12_13
        if wx5:
            v12 = False
            x12_1()
        else:
            q1.append(q1_12_1)
def e_13_14():
    global v14
    global p14
    global v5
    global p5
    global v12
    global p12
    if v14:
        p14 = s_14_13
        if ex5:
            v14 = False
            x14_3()
        else:
            q1.append(q1_14_3)
    if v5:
        p5 = s_5_13
        if sy1:
            v5 = False
            x5_0()
        else:
            q1.append(q1_5_0)
    if v12:
        p12 = s_12_13
        if wx5:
            v12 = False
            x12_1()
        else:
            q1.append(q1_12_1)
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
        p21 = s_21_13
        if ny1:
            v21 = False
            x21_2()
        else:
            q1.append(q1_21_2)
    if v14:
        p14 = s_14_13
        if ex5:
            v14 = False
            x14_3()
        else:
            q1.append(q1_14_3)
    if v5:
        p5 = s_5_13
        if sy1:
            v5 = False
            x5_0()
        else:
            q1.append(q1_5_0)
    if v12:
        p12 = s_12_13
        if wx5:
            v12 = False
            x12_1()
        else:
            q1.append(q1_12_1)
def e_14_1():
    global v22
    global p22
    if v22:
        p22 = s_22_14
        if ny1:
            v22 = False
            x22_2()
        else:
            q1.append(q1_22_2)
def e_14_2():
    global v15
    global p15
    if v15:
        p15 = s_15_14
        if ex6:
            v15 = False
            x15_3()
        else:
            q1.append(q1_15_3)
def e_14_3():
    global v22
    global p22
    global v15
    global p15
    if v22:
        p22 = s_22_14
        if ny1:
            v22 = False
            x22_2()
        else:
            q1.append(q1_22_2)
    if v15:
        p15 = s_15_14
        if ex6:
            v15 = False
            x15_3()
        else:
            q1.append(q1_15_3)
def e_14_4():
    global v6
    global p6
    if v6:
        p6 = s_6_14
        if sy1:
            v6 = False
            x6_0()
        else:
            q1.append(q1_6_0)
def e_14_5():
    global v22
    global p22
    global v6
    global p6
    if v22:
        p22 = s_22_14
        if ny1:
            v22 = False
            x22_2()
        else:
            q1.append(q1_22_2)
    if v6:
        p6 = s_6_14
        if sy1:
            v6 = False
            x6_0()
        else:
            q1.append(q1_6_0)
def e_14_6():
    global v15
    global p15
    global v6
    global p6
    if v15:
        p15 = s_15_14
        if ex6:
            v15 = False
            x15_3()
        else:
            q1.append(q1_15_3)
    if v6:
        p6 = s_6_14
        if sy1:
            v6 = False
            x6_0()
        else:
            q1.append(q1_6_0)
def e_14_7():
    global v22
    global p22
    global v15
    global p15
    global v6
    global p6
    if v22:
        p22 = s_22_14
        if ny1:
            v22 = False
            x22_2()
        else:
            q1.append(q1_22_2)
    if v15:
        p15 = s_15_14
        if ex6:
            v15 = False
            x15_3()
        else:
            q1.append(q1_15_3)
    if v6:
        p6 = s_6_14
        if sy1:
            v6 = False
            x6_0()
        else:
            q1.append(q1_6_0)
def e_14_8():
    global v13
    global p13
    if v13:
        p13 = s_13_14
        if wx6:
            v13 = False
            x13_1()
        else:
            q1.append(q1_13_1)
def e_14_9():
    global v22
    global p22
    global v13
    global p13
    if v22:
        p22 = s_22_14
        if ny1:
            v22 = False
            x22_2()
        else:
            q1.append(q1_22_2)
    if v13:
        p13 = s_13_14
        if wx6:
            v13 = False
            x13_1()
        else:
            q1.append(q1_13_1)
def e_14_10():
    global v15
    global p15
    global v13
    global p13
    if v15:
        p15 = s_15_14
        if ex6:
            v15 = False
            x15_3()
        else:
            q1.append(q1_15_3)
    if v13:
        p13 = s_13_14
        if wx6:
            v13 = False
            x13_1()
        else:
            q1.append(q1_13_1)
def e_14_11():
    global v22
    global p22
    global v15
    global p15
    global v13
    global p13
    if v22:
        p22 = s_22_14
        if ny1:
            v22 = False
            x22_2()
        else:
            q1.append(q1_22_2)
    if v15:
        p15 = s_15_14
        if ex6:
            v15 = False
            x15_3()
        else:
            q1.append(q1_15_3)
    if v13:
        p13 = s_13_14
        if wx6:
            v13 = False
            x13_1()
        else:
            q1.append(q1_13_1)
def e_14_12():
    global v6
    global p6
    global v13
    global p13
    if v6:
        p6 = s_6_14
        if sy1:
            v6 = False
            x6_0()
        else:
            q1.append(q1_6_0)
    if v13:
        p13 = s_13_14
        if wx6:
            v13 = False
            x13_1()
        else:
            q1.append(q1_13_1)
def e_14_13():
    global v22
    global p22
    global v6
    global p6
    global v13
    global p13
    if v22:
        p22 = s_22_14
        if ny1:
            v22 = False
            x22_2()
        else:
            q1.append(q1_22_2)
    if v6:
        p6 = s_6_14
        if sy1:
            v6 = False
            x6_0()
        else:
            q1.append(q1_6_0)
    if v13:
        p13 = s_13_14
        if wx6:
            v13 = False
            x13_1()
        else:
            q1.append(q1_13_1)
def e_14_14():
    global v15
    global p15
    global v6
    global p6
    global v13
    global p13
    if v15:
        p15 = s_15_14
        if ex6:
            v15 = False
            x15_3()
        else:
            q1.append(q1_15_3)
    if v6:
        p6 = s_6_14
        if sy1:
            v6 = False
            x6_0()
        else:
            q1.append(q1_6_0)
    if v13:
        p13 = s_13_14
        if wx6:
            v13 = False
            x13_1()
        else:
            q1.append(q1_13_1)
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
        p22 = s_22_14
        if ny1:
            v22 = False
            x22_2()
        else:
            q1.append(q1_22_2)
    if v15:
        p15 = s_15_14
        if ex6:
            v15 = False
            x15_3()
        else:
            q1.append(q1_15_3)
    if v6:
        p6 = s_6_14
        if sy1:
            v6 = False
            x6_0()
        else:
            q1.append(q1_6_0)
    if v13:
        p13 = s_13_14
        if wx6:
            v13 = False
            x13_1()
        else:
            q1.append(q1_13_1)
def e_15_1():
    global v23
    global p23
    if v23:
        p23 = s_23_15
        if ny1:
            v23 = False
            x23_2()
        else:
            q1.append(q1_23_2)
def e_15_4():
    global v7
    global p7
    if v7:
        p7 = s_7_15
        if sy1:
            v7 = False
            x7_0()
        else:
            q1.append(q1_7_0)
def e_15_5():
    global v23
    global p23
    global v7
    global p7
    if v23:
        p23 = s_23_15
        if ny1:
            v23 = False
            x23_2()
        else:
            q1.append(q1_23_2)
    if v7:
        p7 = s_7_15
        if sy1:
            v7 = False
            x7_0()
        else:
            q1.append(q1_7_0)
def e_15_8():
    global v14
    global p14
    if v14:
        p14 = s_14_15
        if wx7:
            v14 = False
            x14_1()
        else:
            q1.append(q1_14_1)
def e_15_9():
    global v23
    global p23
    global v14
    global p14
    if v23:
        p23 = s_23_15
        if ny1:
            v23 = False
            x23_2()
        else:
            q1.append(q1_23_2)
    if v14:
        p14 = s_14_15
        if wx7:
            v14 = False
            x14_1()
        else:
            q1.append(q1_14_1)
def e_15_12():
    global v7
    global p7
    global v14
    global p14
    if v7:
        p7 = s_7_15
        if sy1:
            v7 = False
            x7_0()
        else:
            q1.append(q1_7_0)
    if v14:
        p14 = s_14_15
        if wx7:
            v14 = False
            x14_1()
        else:
            q1.append(q1_14_1)
def e_15_13():
    global v23
    global p23
    global v7
    global p7
    global v14
    global p14
    if v23:
        p23 = s_23_15
        if ny1:
            v23 = False
            x23_2()
        else:
            q1.append(q1_23_2)
    if v7:
        p7 = s_7_15
        if sy1:
            v7 = False
            x7_0()
        else:
            q1.append(q1_7_0)
    if v14:
        p14 = s_14_15
        if wx7:
            v14 = False
            x14_1()
        else:
            q1.append(q1_14_1)
def e_16_1():
    global v24
    global p24
    if v24:
        p24 = s_24_16
        if ny2:
            v24 = False
            x24_2()
        else:
            q1.append(q1_24_2)
def e_16_2():
    global v17
    global p17
    if v17:
        p17 = s_17_16
        if ex0:
            v17 = False
            x17_3()
        else:
            q1.append(q1_17_3)
def e_16_3():
    global v24
    global p24
    global v17
    global p17
    if v24:
        p24 = s_24_16
        if ny2:
            v24 = False
            x24_2()
        else:
            q1.append(q1_24_2)
    if v17:
        p17 = s_17_16
        if ex0:
            v17 = False
            x17_3()
        else:
            q1.append(q1_17_3)
def e_16_4():
    global v8
    global p8
    if v8:
        p8 = s_8_16
        if sy2:
            v8 = False
            x8_0()
        else:
            q1.append(q1_8_0)
def e_16_5():
    global v24
    global p24
    global v8
    global p8
    if v24:
        p24 = s_24_16
        if ny2:
            v24 = False
            x24_2()
        else:
            q1.append(q1_24_2)
    if v8:
        p8 = s_8_16
        if sy2:
            v8 = False
            x8_0()
        else:
            q1.append(q1_8_0)
def e_16_6():
    global v17
    global p17
    global v8
    global p8
    if v17:
        p17 = s_17_16
        if ex0:
            v17 = False
            x17_3()
        else:
            q1.append(q1_17_3)
    if v8:
        p8 = s_8_16
        if sy2:
            v8 = False
            x8_0()
        else:
            q1.append(q1_8_0)
def e_16_7():
    global v24
    global p24
    global v17
    global p17
    global v8
    global p8
    if v24:
        p24 = s_24_16
        if ny2:
            v24 = False
            x24_2()
        else:
            q1.append(q1_24_2)
    if v17:
        p17 = s_17_16
        if ex0:
            v17 = False
            x17_3()
        else:
            q1.append(q1_17_3)
    if v8:
        p8 = s_8_16
        if sy2:
            v8 = False
            x8_0()
        else:
            q1.append(q1_8_0)
def e_17_1():
    global v25
    global p25
    if v25:
        p25 = s_25_17
        if ny2:
            v25 = False
            x25_2()
        else:
            q1.append(q1_25_2)
def e_17_2():
    global v18
    global p18
    if v18:
        p18 = s_18_17
        if ex1:
            v18 = False
            x18_3()
        else:
            q1.append(q1_18_3)
def e_17_3():
    global v25
    global p25
    global v18
    global p18
    if v25:
        p25 = s_25_17
        if ny2:
            v25 = False
            x25_2()
        else:
            q1.append(q1_25_2)
    if v18:
        p18 = s_18_17
        if ex1:
            v18 = False
            x18_3()
        else:
            q1.append(q1_18_3)
def e_17_4():
    global v9
    global p9
    if v9:
        p9 = s_9_17
        if sy2:
            v9 = False
            x9_0()
        else:
            q1.append(q1_9_0)
def e_17_5():
    global v25
    global p25
    global v9
    global p9
    if v25:
        p25 = s_25_17
        if ny2:
            v25 = False
            x25_2()
        else:
            q1.append(q1_25_2)
    if v9:
        p9 = s_9_17
        if sy2:
            v9 = False
            x9_0()
        else:
            q1.append(q1_9_0)
def e_17_6():
    global v18
    global p18
    global v9
    global p9
    if v18:
        p18 = s_18_17
        if ex1:
            v18 = False
            x18_3()
        else:
            q1.append(q1_18_3)
    if v9:
        p9 = s_9_17
        if sy2:
            v9 = False
            x9_0()
        else:
            q1.append(q1_9_0)
def e_17_7():
    global v25
    global p25
    global v18
    global p18
    global v9
    global p9
    if v25:
        p25 = s_25_17
        if ny2:
            v25 = False
            x25_2()
        else:
            q1.append(q1_25_2)
    if v18:
        p18 = s_18_17
        if ex1:
            v18 = False
            x18_3()
        else:
            q1.append(q1_18_3)
    if v9:
        p9 = s_9_17
        if sy2:
            v9 = False
            x9_0()
        else:
            q1.append(q1_9_0)
def e_17_8():
    global v16
    global p16
    if v16:
        p16 = s_16_17
        if wx1:
            v16 = False
            x16_1()
        else:
            q1.append(q1_16_1)
def e_17_9():
    global v25
    global p25
    global v16
    global p16
    if v25:
        p25 = s_25_17
        if ny2:
            v25 = False
            x25_2()
        else:
            q1.append(q1_25_2)
    if v16:
        p16 = s_16_17
        if wx1:
            v16 = False
            x16_1()
        else:
            q1.append(q1_16_1)
def e_17_10():
    global v18
    global p18
    global v16
    global p16
    if v18:
        p18 = s_18_17
        if ex1:
            v18 = False
            x18_3()
        else:
            q1.append(q1_18_3)
    if v16:
        p16 = s_16_17
        if wx1:
            v16 = False
            x16_1()
        else:
            q1.append(q1_16_1)
def e_17_11():
    global v25
    global p25
    global v18
    global p18
    global v16
    global p16
    if v25:
        p25 = s_25_17
        if ny2:
            v25 = False
            x25_2()
        else:
            q1.append(q1_25_2)
    if v18:
        p18 = s_18_17
        if ex1:
            v18 = False
            x18_3()
        else:
            q1.append(q1_18_3)
    if v16:
        p16 = s_16_17
        if wx1:
            v16 = False
            x16_1()
        else:
            q1.append(q1_16_1)
def e_17_12():
    global v9
    global p9
    global v16
    global p16
    if v9:
        p9 = s_9_17
        if sy2:
            v9 = False
            x9_0()
        else:
            q1.append(q1_9_0)
    if v16:
        p16 = s_16_17
        if wx1:
            v16 = False
            x16_1()
        else:
            q1.append(q1_16_1)
def e_17_13():
    global v25
    global p25
    global v9
    global p9
    global v16
    global p16
    if v25:
        p25 = s_25_17
        if ny2:
            v25 = False
            x25_2()
        else:
            q1.append(q1_25_2)
    if v9:
        p9 = s_9_17
        if sy2:
            v9 = False
            x9_0()
        else:
            q1.append(q1_9_0)
    if v16:
        p16 = s_16_17
        if wx1:
            v16 = False
            x16_1()
        else:
            q1.append(q1_16_1)
def e_17_14():
    global v18
    global p18
    global v9
    global p9
    global v16
    global p16
    if v18:
        p18 = s_18_17
        if ex1:
            v18 = False
            x18_3()
        else:
            q1.append(q1_18_3)
    if v9:
        p9 = s_9_17
        if sy2:
            v9 = False
            x9_0()
        else:
            q1.append(q1_9_0)
    if v16:
        p16 = s_16_17
        if wx1:
            v16 = False
            x16_1()
        else:
            q1.append(q1_16_1)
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
        p25 = s_25_17
        if ny2:
            v25 = False
            x25_2()
        else:
            q1.append(q1_25_2)
    if v18:
        p18 = s_18_17
        if ex1:
            v18 = False
            x18_3()
        else:
            q1.append(q1_18_3)
    if v9:
        p9 = s_9_17
        if sy2:
            v9 = False
            x9_0()
        else:
            q1.append(q1_9_0)
    if v16:
        p16 = s_16_17
        if wx1:
            v16 = False
            x16_1()
        else:
            q1.append(q1_16_1)
def e_18_1():
    global v26
    global p26
    if v26:
        p26 = s_26_18
        if ny2:
            v26 = False
            x26_2()
        else:
            q1.append(q1_26_2)
def e_18_2():
    global v19
    global p19
    if v19:
        p19 = s_19_18
        if ex2:
            v19 = False
            x19_3()
        else:
            q1.append(q1_19_3)
def e_18_3():
    global v26
    global p26
    global v19
    global p19
    if v26:
        p26 = s_26_18
        if ny2:
            v26 = False
            x26_2()
        else:
            q1.append(q1_26_2)
    if v19:
        p19 = s_19_18
        if ex2:
            v19 = False
            x19_3()
        else:
            q1.append(q1_19_3)
def e_18_4():
    global v10
    global p10
    if v10:
        p10 = s_10_18
        if sy2:
            v10 = False
            x10_0()
        else:
            q1.append(q1_10_0)
def e_18_5():
    global v26
    global p26
    global v10
    global p10
    if v26:
        p26 = s_26_18
        if ny2:
            v26 = False
            x26_2()
        else:
            q1.append(q1_26_2)
    if v10:
        p10 = s_10_18
        if sy2:
            v10 = False
            x10_0()
        else:
            q1.append(q1_10_0)
def e_18_6():
    global v19
    global p19
    global v10
    global p10
    if v19:
        p19 = s_19_18
        if ex2:
            v19 = False
            x19_3()
        else:
            q1.append(q1_19_3)
    if v10:
        p10 = s_10_18
        if sy2:
            v10 = False
            x10_0()
        else:
            q1.append(q1_10_0)
def e_18_7():
    global v26
    global p26
    global v19
    global p19
    global v10
    global p10
    if v26:
        p26 = s_26_18
        if ny2:
            v26 = False
            x26_2()
        else:
            q1.append(q1_26_2)
    if v19:
        p19 = s_19_18
        if ex2:
            v19 = False
            x19_3()
        else:
            q1.append(q1_19_3)
    if v10:
        p10 = s_10_18
        if sy2:
            v10 = False
            x10_0()
        else:
            q1.append(q1_10_0)
def e_18_8():
    global v17
    global p17
    if v17:
        p17 = s_17_18
        if wx2:
            v17 = False
            x17_1()
        else:
            q1.append(q1_17_1)
def e_18_9():
    global v26
    global p26
    global v17
    global p17
    if v26:
        p26 = s_26_18
        if ny2:
            v26 = False
            x26_2()
        else:
            q1.append(q1_26_2)
    if v17:
        p17 = s_17_18
        if wx2:
            v17 = False
            x17_1()
        else:
            q1.append(q1_17_1)
def e_18_10():
    global v19
    global p19
    global v17
    global p17
    if v19:
        p19 = s_19_18
        if ex2:
            v19 = False
            x19_3()
        else:
            q1.append(q1_19_3)
    if v17:
        p17 = s_17_18
        if wx2:
            v17 = False
            x17_1()
        else:
            q1.append(q1_17_1)
def e_18_11():
    global v26
    global p26
    global v19
    global p19
    global v17
    global p17
    if v26:
        p26 = s_26_18
        if ny2:
            v26 = False
            x26_2()
        else:
            q1.append(q1_26_2)
    if v19:
        p19 = s_19_18
        if ex2:
            v19 = False
            x19_3()
        else:
            q1.append(q1_19_3)
    if v17:
        p17 = s_17_18
        if wx2:
            v17 = False
            x17_1()
        else:
            q1.append(q1_17_1)
def e_18_12():
    global v10
    global p10
    global v17
    global p17
    if v10:
        p10 = s_10_18
        if sy2:
            v10 = False
            x10_0()
        else:
            q1.append(q1_10_0)
    if v17:
        p17 = s_17_18
        if wx2:
            v17 = False
            x17_1()
        else:
            q1.append(q1_17_1)
def e_18_13():
    global v26
    global p26
    global v10
    global p10
    global v17
    global p17
    if v26:
        p26 = s_26_18
        if ny2:
            v26 = False
            x26_2()
        else:
            q1.append(q1_26_2)
    if v10:
        p10 = s_10_18
        if sy2:
            v10 = False
            x10_0()
        else:
            q1.append(q1_10_0)
    if v17:
        p17 = s_17_18
        if wx2:
            v17 = False
            x17_1()
        else:
            q1.append(q1_17_1)
def e_18_14():
    global v19
    global p19
    global v10
    global p10
    global v17
    global p17
    if v19:
        p19 = s_19_18
        if ex2:
            v19 = False
            x19_3()
        else:
            q1.append(q1_19_3)
    if v10:
        p10 = s_10_18
        if sy2:
            v10 = False
            x10_0()
        else:
            q1.append(q1_10_0)
    if v17:
        p17 = s_17_18
        if wx2:
            v17 = False
            x17_1()
        else:
            q1.append(q1_17_1)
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
        p26 = s_26_18
        if ny2:
            v26 = False
            x26_2()
        else:
            q1.append(q1_26_2)
    if v19:
        p19 = s_19_18
        if ex2:
            v19 = False
            x19_3()
        else:
            q1.append(q1_19_3)
    if v10:
        p10 = s_10_18
        if sy2:
            v10 = False
            x10_0()
        else:
            q1.append(q1_10_0)
    if v17:
        p17 = s_17_18
        if wx2:
            v17 = False
            x17_1()
        else:
            q1.append(q1_17_1)
def e_19_1():
    global v27
    global p27
    if v27:
        p27 = s_27_19
        if ny2:
            v27 = False
            x27_2()
        else:
            q1.append(q1_27_2)
def e_19_2():
    global v20
    global p20
    if v20:
        p20 = s_20_19
        if ex3:
            v20 = False
            x20_3()
        else:
            q1.append(q1_20_3)
def e_19_3():
    global v27
    global p27
    global v20
    global p20
    if v27:
        p27 = s_27_19
        if ny2:
            v27 = False
            x27_2()
        else:
            q1.append(q1_27_2)
    if v20:
        p20 = s_20_19
        if ex3:
            v20 = False
            x20_3()
        else:
            q1.append(q1_20_3)
def e_19_4():
    global v11
    global p11
    if v11:
        p11 = s_11_19
        if sy2:
            v11 = False
            x11_0()
        else:
            q1.append(q1_11_0)
def e_19_5():
    global v27
    global p27
    global v11
    global p11
    if v27:
        p27 = s_27_19
        if ny2:
            v27 = False
            x27_2()
        else:
            q1.append(q1_27_2)
    if v11:
        p11 = s_11_19
        if sy2:
            v11 = False
            x11_0()
        else:
            q1.append(q1_11_0)
def e_19_6():
    global v20
    global p20
    global v11
    global p11
    if v20:
        p20 = s_20_19
        if ex3:
            v20 = False
            x20_3()
        else:
            q1.append(q1_20_3)
    if v11:
        p11 = s_11_19
        if sy2:
            v11 = False
            x11_0()
        else:
            q1.append(q1_11_0)
def e_19_7():
    global v27
    global p27
    global v20
    global p20
    global v11
    global p11
    if v27:
        p27 = s_27_19
        if ny2:
            v27 = False
            x27_2()
        else:
            q1.append(q1_27_2)
    if v20:
        p20 = s_20_19
        if ex3:
            v20 = False
            x20_3()
        else:
            q1.append(q1_20_3)
    if v11:
        p11 = s_11_19
        if sy2:
            v11 = False
            x11_0()
        else:
            q1.append(q1_11_0)
def e_19_8():
    global v18
    global p18
    if v18:
        p18 = s_18_19
        if wx3:
            v18 = False
            x18_1()
        else:
            q1.append(q1_18_1)
def e_19_9():
    global v27
    global p27
    global v18
    global p18
    if v27:
        p27 = s_27_19
        if ny2:
            v27 = False
            x27_2()
        else:
            q1.append(q1_27_2)
    if v18:
        p18 = s_18_19
        if wx3:
            v18 = False
            x18_1()
        else:
            q1.append(q1_18_1)
def e_19_10():
    global v20
    global p20
    global v18
    global p18
    if v20:
        p20 = s_20_19
        if ex3:
            v20 = False
            x20_3()
        else:
            q1.append(q1_20_3)
    if v18:
        p18 = s_18_19
        if wx3:
            v18 = False
            x18_1()
        else:
            q1.append(q1_18_1)
def e_19_11():
    global v27
    global p27
    global v20
    global p20
    global v18
    global p18
    if v27:
        p27 = s_27_19
        if ny2:
            v27 = False
            x27_2()
        else:
            q1.append(q1_27_2)
    if v20:
        p20 = s_20_19
        if ex3:
            v20 = False
            x20_3()
        else:
            q1.append(q1_20_3)
    if v18:
        p18 = s_18_19
        if wx3:
            v18 = False
            x18_1()
        else:
            q1.append(q1_18_1)
def e_19_12():
    global v11
    global p11
    global v18
    global p18
    if v11:
        p11 = s_11_19
        if sy2:
            v11 = False
            x11_0()
        else:
            q1.append(q1_11_0)
    if v18:
        p18 = s_18_19
        if wx3:
            v18 = False
            x18_1()
        else:
            q1.append(q1_18_1)
def e_19_13():
    global v27
    global p27
    global v11
    global p11
    global v18
    global p18
    if v27:
        p27 = s_27_19
        if ny2:
            v27 = False
            x27_2()
        else:
            q1.append(q1_27_2)
    if v11:
        p11 = s_11_19
        if sy2:
            v11 = False
            x11_0()
        else:
            q1.append(q1_11_0)
    if v18:
        p18 = s_18_19
        if wx3:
            v18 = False
            x18_1()
        else:
            q1.append(q1_18_1)
def e_19_14():
    global v20
    global p20
    global v11
    global p11
    global v18
    global p18
    if v20:
        p20 = s_20_19
        if ex3:
            v20 = False
            x20_3()
        else:
            q1.append(q1_20_3)
    if v11:
        p11 = s_11_19
        if sy2:
            v11 = False
            x11_0()
        else:
            q1.append(q1_11_0)
    if v18:
        p18 = s_18_19
        if wx3:
            v18 = False
            x18_1()
        else:
            q1.append(q1_18_1)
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
        p27 = s_27_19
        if ny2:
            v27 = False
            x27_2()
        else:
            q1.append(q1_27_2)
    if v20:
        p20 = s_20_19
        if ex3:
            v20 = False
            x20_3()
        else:
            q1.append(q1_20_3)
    if v11:
        p11 = s_11_19
        if sy2:
            v11 = False
            x11_0()
        else:
            q1.append(q1_11_0)
    if v18:
        p18 = s_18_19
        if wx3:
            v18 = False
            x18_1()
        else:
            q1.append(q1_18_1)
def e_20_1():
    global v28
    global p28
    if v28:
        p28 = s_28_20
        if ny2:
            v28 = False
            x28_2()
        else:
            q1.append(q1_28_2)
def e_20_2():
    global v21
    global p21
    if v21:
        p21 = s_21_20
        if ex4:
            v21 = False
            x21_3()
        else:
            q1.append(q1_21_3)
def e_20_3():
    global v28
    global p28
    global v21
    global p21
    if v28:
        p28 = s_28_20
        if ny2:
            v28 = False
            x28_2()
        else:
            q1.append(q1_28_2)
    if v21:
        p21 = s_21_20
        if ex4:
            v21 = False
            x21_3()
        else:
            q1.append(q1_21_3)
def e_20_4():
    global v12
    global p12
    if v12:
        p12 = s_12_20
        if sy2:
            v12 = False
            x12_0()
        else:
            q1.append(q1_12_0)
def e_20_5():
    global v28
    global p28
    global v12
    global p12
    if v28:
        p28 = s_28_20
        if ny2:
            v28 = False
            x28_2()
        else:
            q1.append(q1_28_2)
    if v12:
        p12 = s_12_20
        if sy2:
            v12 = False
            x12_0()
        else:
            q1.append(q1_12_0)
def e_20_6():
    global v21
    global p21
    global v12
    global p12
    if v21:
        p21 = s_21_20
        if ex4:
            v21 = False
            x21_3()
        else:
            q1.append(q1_21_3)
    if v12:
        p12 = s_12_20
        if sy2:
            v12 = False
            x12_0()
        else:
            q1.append(q1_12_0)
def e_20_7():
    global v28
    global p28
    global v21
    global p21
    global v12
    global p12
    if v28:
        p28 = s_28_20
        if ny2:
            v28 = False
            x28_2()
        else:
            q1.append(q1_28_2)
    if v21:
        p21 = s_21_20
        if ex4:
            v21 = False
            x21_3()
        else:
            q1.append(q1_21_3)
    if v12:
        p12 = s_12_20
        if sy2:
            v12 = False
            x12_0()
        else:
            q1.append(q1_12_0)
def e_20_8():
    global v19
    global p19
    if v19:
        p19 = s_19_20
        if wx4:
            v19 = False
            x19_1()
        else:
            q1.append(q1_19_1)
def e_20_9():
    global v28
    global p28
    global v19
    global p19
    if v28:
        p28 = s_28_20
        if ny2:
            v28 = False
            x28_2()
        else:
            q1.append(q1_28_2)
    if v19:
        p19 = s_19_20
        if wx4:
            v19 = False
            x19_1()
        else:
            q1.append(q1_19_1)
def e_20_10():
    global v21
    global p21
    global v19
    global p19
    if v21:
        p21 = s_21_20
        if ex4:
            v21 = False
            x21_3()
        else:
            q1.append(q1_21_3)
    if v19:
        p19 = s_19_20
        if wx4:
            v19 = False
            x19_1()
        else:
            q1.append(q1_19_1)
def e_20_11():
    global v28
    global p28
    global v21
    global p21
    global v19
    global p19
    if v28:
        p28 = s_28_20
        if ny2:
            v28 = False
            x28_2()
        else:
            q1.append(q1_28_2)
    if v21:
        p21 = s_21_20
        if ex4:
            v21 = False
            x21_3()
        else:
            q1.append(q1_21_3)
    if v19:
        p19 = s_19_20
        if wx4:
            v19 = False
            x19_1()
        else:
            q1.append(q1_19_1)
def e_20_12():
    global v12
    global p12
    global v19
    global p19
    if v12:
        p12 = s_12_20
        if sy2:
            v12 = False
            x12_0()
        else:
            q1.append(q1_12_0)
    if v19:
        p19 = s_19_20
        if wx4:
            v19 = False
            x19_1()
        else:
            q1.append(q1_19_1)
def e_20_13():
    global v28
    global p28
    global v12
    global p12
    global v19
    global p19
    if v28:
        p28 = s_28_20
        if ny2:
            v28 = False
            x28_2()
        else:
            q1.append(q1_28_2)
    if v12:
        p12 = s_12_20
        if sy2:
            v12 = False
            x12_0()
        else:
            q1.append(q1_12_0)
    if v19:
        p19 = s_19_20
        if wx4:
            v19 = False
            x19_1()
        else:
            q1.append(q1_19_1)
def e_20_14():
    global v21
    global p21
    global v12
    global p12
    global v19
    global p19
    if v21:
        p21 = s_21_20
        if ex4:
            v21 = False
            x21_3()
        else:
            q1.append(q1_21_3)
    if v12:
        p12 = s_12_20
        if sy2:
            v12 = False
            x12_0()
        else:
            q1.append(q1_12_0)
    if v19:
        p19 = s_19_20
        if wx4:
            v19 = False
            x19_1()
        else:
            q1.append(q1_19_1)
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
        p28 = s_28_20
        if ny2:
            v28 = False
            x28_2()
        else:
            q1.append(q1_28_2)
    if v21:
        p21 = s_21_20
        if ex4:
            v21 = False
            x21_3()
        else:
            q1.append(q1_21_3)
    if v12:
        p12 = s_12_20
        if sy2:
            v12 = False
            x12_0()
        else:
            q1.append(q1_12_0)
    if v19:
        p19 = s_19_20
        if wx4:
            v19 = False
            x19_1()
        else:
            q1.append(q1_19_1)
def e_21_1():
    global v29
    global p29
    if v29:
        p29 = s_29_21
        if ny2:
            v29 = False
            x29_2()
        else:
            q1.append(q1_29_2)
def e_21_2():
    global v22
    global p22
    if v22:
        p22 = s_22_21
        if ex5:
            v22 = False
            x22_3()
        else:
            q1.append(q1_22_3)
def e_21_3():
    global v29
    global p29
    global v22
    global p22
    if v29:
        p29 = s_29_21
        if ny2:
            v29 = False
            x29_2()
        else:
            q1.append(q1_29_2)
    if v22:
        p22 = s_22_21
        if ex5:
            v22 = False
            x22_3()
        else:
            q1.append(q1_22_3)
def e_21_4():
    global v13
    global p13
    if v13:
        p13 = s_13_21
        if sy2:
            v13 = False
            x13_0()
        else:
            q1.append(q1_13_0)
def e_21_5():
    global v29
    global p29
    global v13
    global p13
    if v29:
        p29 = s_29_21
        if ny2:
            v29 = False
            x29_2()
        else:
            q1.append(q1_29_2)
    if v13:
        p13 = s_13_21
        if sy2:
            v13 = False
            x13_0()
        else:
            q1.append(q1_13_0)
def e_21_6():
    global v22
    global p22
    global v13
    global p13
    if v22:
        p22 = s_22_21
        if ex5:
            v22 = False
            x22_3()
        else:
            q1.append(q1_22_3)
    if v13:
        p13 = s_13_21
        if sy2:
            v13 = False
            x13_0()
        else:
            q1.append(q1_13_0)
def e_21_7():
    global v29
    global p29
    global v22
    global p22
    global v13
    global p13
    if v29:
        p29 = s_29_21
        if ny2:
            v29 = False
            x29_2()
        else:
            q1.append(q1_29_2)
    if v22:
        p22 = s_22_21
        if ex5:
            v22 = False
            x22_3()
        else:
            q1.append(q1_22_3)
    if v13:
        p13 = s_13_21
        if sy2:
            v13 = False
            x13_0()
        else:
            q1.append(q1_13_0)
def e_21_8():
    global v20
    global p20
    if v20:
        p20 = s_20_21
        if wx5:
            v20 = False
            x20_1()
        else:
            q1.append(q1_20_1)
def e_21_9():
    global v29
    global p29
    global v20
    global p20
    if v29:
        p29 = s_29_21
        if ny2:
            v29 = False
            x29_2()
        else:
            q1.append(q1_29_2)
    if v20:
        p20 = s_20_21
        if wx5:
            v20 = False
            x20_1()
        else:
            q1.append(q1_20_1)
def e_21_10():
    global v22
    global p22
    global v20
    global p20
    if v22:
        p22 = s_22_21
        if ex5:
            v22 = False
            x22_3()
        else:
            q1.append(q1_22_3)
    if v20:
        p20 = s_20_21
        if wx5:
            v20 = False
            x20_1()
        else:
            q1.append(q1_20_1)
def e_21_11():
    global v29
    global p29
    global v22
    global p22
    global v20
    global p20
    if v29:
        p29 = s_29_21
        if ny2:
            v29 = False
            x29_2()
        else:
            q1.append(q1_29_2)
    if v22:
        p22 = s_22_21
        if ex5:
            v22 = False
            x22_3()
        else:
            q1.append(q1_22_3)
    if v20:
        p20 = s_20_21
        if wx5:
            v20 = False
            x20_1()
        else:
            q1.append(q1_20_1)
def e_21_12():
    global v13
    global p13
    global v20
    global p20
    if v13:
        p13 = s_13_21
        if sy2:
            v13 = False
            x13_0()
        else:
            q1.append(q1_13_0)
    if v20:
        p20 = s_20_21
        if wx5:
            v20 = False
            x20_1()
        else:
            q1.append(q1_20_1)
def e_21_13():
    global v29
    global p29
    global v13
    global p13
    global v20
    global p20
    if v29:
        p29 = s_29_21
        if ny2:
            v29 = False
            x29_2()
        else:
            q1.append(q1_29_2)
    if v13:
        p13 = s_13_21
        if sy2:
            v13 = False
            x13_0()
        else:
            q1.append(q1_13_0)
    if v20:
        p20 = s_20_21
        if wx5:
            v20 = False
            x20_1()
        else:
            q1.append(q1_20_1)
def e_21_14():
    global v22
    global p22
    global v13
    global p13
    global v20
    global p20
    if v22:
        p22 = s_22_21
        if ex5:
            v22 = False
            x22_3()
        else:
            q1.append(q1_22_3)
    if v13:
        p13 = s_13_21
        if sy2:
            v13 = False
            x13_0()
        else:
            q1.append(q1_13_0)
    if v20:
        p20 = s_20_21
        if wx5:
            v20 = False
            x20_1()
        else:
            q1.append(q1_20_1)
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
        p29 = s_29_21
        if ny2:
            v29 = False
            x29_2()
        else:
            q1.append(q1_29_2)
    if v22:
        p22 = s_22_21
        if ex5:
            v22 = False
            x22_3()
        else:
            q1.append(q1_22_3)
    if v13:
        p13 = s_13_21
        if sy2:
            v13 = False
            x13_0()
        else:
            q1.append(q1_13_0)
    if v20:
        p20 = s_20_21
        if wx5:
            v20 = False
            x20_1()
        else:
            q1.append(q1_20_1)
def e_22_1():
    global v30
    global p30
    if v30:
        p30 = s_30_22
        if ny2:
            v30 = False
            x30_2()
        else:
            q1.append(q1_30_2)
def e_22_2():
    global v23
    global p23
    if v23:
        p23 = s_23_22
        if ex6:
            v23 = False
            x23_3()
        else:
            q1.append(q1_23_3)
def e_22_3():
    global v30
    global p30
    global v23
    global p23
    if v30:
        p30 = s_30_22
        if ny2:
            v30 = False
            x30_2()
        else:
            q1.append(q1_30_2)
    if v23:
        p23 = s_23_22
        if ex6:
            v23 = False
            x23_3()
        else:
            q1.append(q1_23_3)
def e_22_4():
    global v14
    global p14
    if v14:
        p14 = s_14_22
        if sy2:
            v14 = False
            x14_0()
        else:
            q1.append(q1_14_0)
def e_22_5():
    global v30
    global p30
    global v14
    global p14
    if v30:
        p30 = s_30_22
        if ny2:
            v30 = False
            x30_2()
        else:
            q1.append(q1_30_2)
    if v14:
        p14 = s_14_22
        if sy2:
            v14 = False
            x14_0()
        else:
            q1.append(q1_14_0)
def e_22_6():
    global v23
    global p23
    global v14
    global p14
    if v23:
        p23 = s_23_22
        if ex6:
            v23 = False
            x23_3()
        else:
            q1.append(q1_23_3)
    if v14:
        p14 = s_14_22
        if sy2:
            v14 = False
            x14_0()
        else:
            q1.append(q1_14_0)
def e_22_7():
    global v30
    global p30
    global v23
    global p23
    global v14
    global p14
    if v30:
        p30 = s_30_22
        if ny2:
            v30 = False
            x30_2()
        else:
            q1.append(q1_30_2)
    if v23:
        p23 = s_23_22
        if ex6:
            v23 = False
            x23_3()
        else:
            q1.append(q1_23_3)
    if v14:
        p14 = s_14_22
        if sy2:
            v14 = False
            x14_0()
        else:
            q1.append(q1_14_0)
def e_22_8():
    global v21
    global p21
    if v21:
        p21 = s_21_22
        if wx6:
            v21 = False
            x21_1()
        else:
            q1.append(q1_21_1)
def e_22_9():
    global v30
    global p30
    global v21
    global p21
    if v30:
        p30 = s_30_22
        if ny2:
            v30 = False
            x30_2()
        else:
            q1.append(q1_30_2)
    if v21:
        p21 = s_21_22
        if wx6:
            v21 = False
            x21_1()
        else:
            q1.append(q1_21_1)
def e_22_10():
    global v23
    global p23
    global v21
    global p21
    if v23:
        p23 = s_23_22
        if ex6:
            v23 = False
            x23_3()
        else:
            q1.append(q1_23_3)
    if v21:
        p21 = s_21_22
        if wx6:
            v21 = False
            x21_1()
        else:
            q1.append(q1_21_1)
def e_22_11():
    global v30
    global p30
    global v23
    global p23
    global v21
    global p21
    if v30:
        p30 = s_30_22
        if ny2:
            v30 = False
            x30_2()
        else:
            q1.append(q1_30_2)
    if v23:
        p23 = s_23_22
        if ex6:
            v23 = False
            x23_3()
        else:
            q1.append(q1_23_3)
    if v21:
        p21 = s_21_22
        if wx6:
            v21 = False
            x21_1()
        else:
            q1.append(q1_21_1)
def e_22_12():
    global v14
    global p14
    global v21
    global p21
    if v14:
        p14 = s_14_22
        if sy2:
            v14 = False
            x14_0()
        else:
            q1.append(q1_14_0)
    if v21:
        p21 = s_21_22
        if wx6:
            v21 = False
            x21_1()
        else:
            q1.append(q1_21_1)
def e_22_13():
    global v30
    global p30
    global v14
    global p14
    global v21
    global p21
    if v30:
        p30 = s_30_22
        if ny2:
            v30 = False
            x30_2()
        else:
            q1.append(q1_30_2)
    if v14:
        p14 = s_14_22
        if sy2:
            v14 = False
            x14_0()
        else:
            q1.append(q1_14_0)
    if v21:
        p21 = s_21_22
        if wx6:
            v21 = False
            x21_1()
        else:
            q1.append(q1_21_1)
def e_22_14():
    global v23
    global p23
    global v14
    global p14
    global v21
    global p21
    if v23:
        p23 = s_23_22
        if ex6:
            v23 = False
            x23_3()
        else:
            q1.append(q1_23_3)
    if v14:
        p14 = s_14_22
        if sy2:
            v14 = False
            x14_0()
        else:
            q1.append(q1_14_0)
    if v21:
        p21 = s_21_22
        if wx6:
            v21 = False
            x21_1()
        else:
            q1.append(q1_21_1)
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
        p30 = s_30_22
        if ny2:
            v30 = False
            x30_2()
        else:
            q1.append(q1_30_2)
    if v23:
        p23 = s_23_22
        if ex6:
            v23 = False
            x23_3()
        else:
            q1.append(q1_23_3)
    if v14:
        p14 = s_14_22
        if sy2:
            v14 = False
            x14_0()
        else:
            q1.append(q1_14_0)
    if v21:
        p21 = s_21_22
        if wx6:
            v21 = False
            x21_1()
        else:
            q1.append(q1_21_1)
def e_23_1():
    global v31
    global p31
    if v31:
        p31 = s_31_23
        if ny2:
            v31 = False
            x31_2()
        else:
            q1.append(q1_31_2)
def e_23_4():
    global v15
    global p15
    if v15:
        p15 = s_15_23
        if sy2:
            v15 = False
            x15_0()
        else:
            q1.append(q1_15_0)
def e_23_5():
    global v31
    global p31
    global v15
    global p15
    if v31:
        p31 = s_31_23
        if ny2:
            v31 = False
            x31_2()
        else:
            q1.append(q1_31_2)
    if v15:
        p15 = s_15_23
        if sy2:
            v15 = False
            x15_0()
        else:
            q1.append(q1_15_0)
def e_23_8():
    global v22
    global p22
    if v22:
        p22 = s_22_23
        if wx7:
            v22 = False
            x22_1()
        else:
            q1.append(q1_22_1)
def e_23_9():
    global v31
    global p31
    global v22
    global p22
    if v31:
        p31 = s_31_23
        if ny2:
            v31 = False
            x31_2()
        else:
            q1.append(q1_31_2)
    if v22:
        p22 = s_22_23
        if wx7:
            v22 = False
            x22_1()
        else:
            q1.append(q1_22_1)
def e_23_12():
    global v15
    global p15
    global v22
    global p22
    if v15:
        p15 = s_15_23
        if sy2:
            v15 = False
            x15_0()
        else:
            q1.append(q1_15_0)
    if v22:
        p22 = s_22_23
        if wx7:
            v22 = False
            x22_1()
        else:
            q1.append(q1_22_1)
def e_23_13():
    global v31
    global p31
    global v15
    global p15
    global v22
    global p22
    if v31:
        p31 = s_31_23
        if ny2:
            v31 = False
            x31_2()
        else:
            q1.append(q1_31_2)
    if v15:
        p15 = s_15_23
        if sy2:
            v15 = False
            x15_0()
        else:
            q1.append(q1_15_0)
    if v22:
        p22 = s_22_23
        if wx7:
            v22 = False
            x22_1()
        else:
            q1.append(q1_22_1)
def e_24_1():
    global v32
    global p32
    if v32:
        p32 = s_32_24
        if ny3:
            v32 = False
            x32_2()
        else:
            q1.append(q1_32_2)
def e_24_2():
    global v25
    global p25
    if v25:
        p25 = s_25_24
        if ex0:
            v25 = False
            x25_3()
        else:
            q1.append(q1_25_3)
def e_24_3():
    global v32
    global p32
    global v25
    global p25
    if v32:
        p32 = s_32_24
        if ny3:
            v32 = False
            x32_2()
        else:
            q1.append(q1_32_2)
    if v25:
        p25 = s_25_24
        if ex0:
            v25 = False
            x25_3()
        else:
            q1.append(q1_25_3)
def e_24_4():
    global v16
    global p16
    if v16:
        p16 = s_16_24
        if sy3:
            v16 = False
            x16_0()
        else:
            q1.append(q1_16_0)
def e_24_5():
    global v32
    global p32
    global v16
    global p16
    if v32:
        p32 = s_32_24
        if ny3:
            v32 = False
            x32_2()
        else:
            q1.append(q1_32_2)
    if v16:
        p16 = s_16_24
        if sy3:
            v16 = False
            x16_0()
        else:
            q1.append(q1_16_0)
def e_24_6():
    global v25
    global p25
    global v16
    global p16
    if v25:
        p25 = s_25_24
        if ex0:
            v25 = False
            x25_3()
        else:
            q1.append(q1_25_3)
    if v16:
        p16 = s_16_24
        if sy3:
            v16 = False
            x16_0()
        else:
            q1.append(q1_16_0)
def e_24_7():
    global v32
    global p32
    global v25
    global p25
    global v16
    global p16
    if v32:
        p32 = s_32_24
        if ny3:
            v32 = False
            x32_2()
        else:
            q1.append(q1_32_2)
    if v25:
        p25 = s_25_24
        if ex0:
            v25 = False
            x25_3()
        else:
            q1.append(q1_25_3)
    if v16:
        p16 = s_16_24
        if sy3:
            v16 = False
            x16_0()
        else:
            q1.append(q1_16_0)
def e_25_1():
    global v33
    global p33
    if v33:
        p33 = s_33_25
        if ny3:
            v33 = False
            x33_2()
        else:
            q1.append(q1_33_2)
def e_25_2():
    global v26
    global p26
    if v26:
        p26 = s_26_25
        if ex1:
            v26 = False
            x26_3()
        else:
            q1.append(q1_26_3)
def e_25_3():
    global v33
    global p33
    global v26
    global p26
    if v33:
        p33 = s_33_25
        if ny3:
            v33 = False
            x33_2()
        else:
            q1.append(q1_33_2)
    if v26:
        p26 = s_26_25
        if ex1:
            v26 = False
            x26_3()
        else:
            q1.append(q1_26_3)
def e_25_4():
    global v17
    global p17
    if v17:
        p17 = s_17_25
        if sy3:
            v17 = False
            x17_0()
        else:
            q1.append(q1_17_0)
def e_25_5():
    global v33
    global p33
    global v17
    global p17
    if v33:
        p33 = s_33_25
        if ny3:
            v33 = False
            x33_2()
        else:
            q1.append(q1_33_2)
    if v17:
        p17 = s_17_25
        if sy3:
            v17 = False
            x17_0()
        else:
            q1.append(q1_17_0)
def e_25_6():
    global v26
    global p26
    global v17
    global p17
    if v26:
        p26 = s_26_25
        if ex1:
            v26 = False
            x26_3()
        else:
            q1.append(q1_26_3)
    if v17:
        p17 = s_17_25
        if sy3:
            v17 = False
            x17_0()
        else:
            q1.append(q1_17_0)
def e_25_7():
    global v33
    global p33
    global v26
    global p26
    global v17
    global p17
    if v33:
        p33 = s_33_25
        if ny3:
            v33 = False
            x33_2()
        else:
            q1.append(q1_33_2)
    if v26:
        p26 = s_26_25
        if ex1:
            v26 = False
            x26_3()
        else:
            q1.append(q1_26_3)
    if v17:
        p17 = s_17_25
        if sy3:
            v17 = False
            x17_0()
        else:
            q1.append(q1_17_0)
def e_25_8():
    global v24
    global p24
    if v24:
        p24 = s_24_25
        if wx1:
            v24 = False
            x24_1()
        else:
            q1.append(q1_24_1)
def e_25_9():
    global v33
    global p33
    global v24
    global p24
    if v33:
        p33 = s_33_25
        if ny3:
            v33 = False
            x33_2()
        else:
            q1.append(q1_33_2)
    if v24:
        p24 = s_24_25
        if wx1:
            v24 = False
            x24_1()
        else:
            q1.append(q1_24_1)
def e_25_10():
    global v26
    global p26
    global v24
    global p24
    if v26:
        p26 = s_26_25
        if ex1:
            v26 = False
            x26_3()
        else:
            q1.append(q1_26_3)
    if v24:
        p24 = s_24_25
        if wx1:
            v24 = False
            x24_1()
        else:
            q1.append(q1_24_1)
def e_25_11():
    global v33
    global p33
    global v26
    global p26
    global v24
    global p24
    if v33:
        p33 = s_33_25
        if ny3:
            v33 = False
            x33_2()
        else:
            q1.append(q1_33_2)
    if v26:
        p26 = s_26_25
        if ex1:
            v26 = False
            x26_3()
        else:
            q1.append(q1_26_3)
    if v24:
        p24 = s_24_25
        if wx1:
            v24 = False
            x24_1()
        else:
            q1.append(q1_24_1)
def e_25_12():
    global v17
    global p17
    global v24
    global p24
    if v17:
        p17 = s_17_25
        if sy3:
            v17 = False
            x17_0()
        else:
            q1.append(q1_17_0)
    if v24:
        p24 = s_24_25
        if wx1:
            v24 = False
            x24_1()
        else:
            q1.append(q1_24_1)
def e_25_13():
    global v33
    global p33
    global v17
    global p17
    global v24
    global p24
    if v33:
        p33 = s_33_25
        if ny3:
            v33 = False
            x33_2()
        else:
            q1.append(q1_33_2)
    if v17:
        p17 = s_17_25
        if sy3:
            v17 = False
            x17_0()
        else:
            q1.append(q1_17_0)
    if v24:
        p24 = s_24_25
        if wx1:
            v24 = False
            x24_1()
        else:
            q1.append(q1_24_1)
def e_25_14():
    global v26
    global p26
    global v17
    global p17
    global v24
    global p24
    if v26:
        p26 = s_26_25
        if ex1:
            v26 = False
            x26_3()
        else:
            q1.append(q1_26_3)
    if v17:
        p17 = s_17_25
        if sy3:
            v17 = False
            x17_0()
        else:
            q1.append(q1_17_0)
    if v24:
        p24 = s_24_25
        if wx1:
            v24 = False
            x24_1()
        else:
            q1.append(q1_24_1)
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
        p33 = s_33_25
        if ny3:
            v33 = False
            x33_2()
        else:
            q1.append(q1_33_2)
    if v26:
        p26 = s_26_25
        if ex1:
            v26 = False
            x26_3()
        else:
            q1.append(q1_26_3)
    if v17:
        p17 = s_17_25
        if sy3:
            v17 = False
            x17_0()
        else:
            q1.append(q1_17_0)
    if v24:
        p24 = s_24_25
        if wx1:
            v24 = False
            x24_1()
        else:
            q1.append(q1_24_1)
def e_26_1():
    global v34
    global p34
    if v34:
        p34 = s_34_26
        if ny3:
            v34 = False
            x34_2()
        else:
            q1.append(q1_34_2)
def e_26_2():
    global v27
    global p27
    if v27:
        p27 = s_27_26
        if ex2:
            v27 = False
            x27_3()
        else:
            q1.append(q1_27_3)
def e_26_3():
    global v34
    global p34
    global v27
    global p27
    if v34:
        p34 = s_34_26
        if ny3:
            v34 = False
            x34_2()
        else:
            q1.append(q1_34_2)
    if v27:
        p27 = s_27_26
        if ex2:
            v27 = False
            x27_3()
        else:
            q1.append(q1_27_3)
def e_26_4():
    global v18
    global p18
    if v18:
        p18 = s_18_26
        if sy3:
            v18 = False
            x18_0()
        else:
            q1.append(q1_18_0)
def e_26_5():
    global v34
    global p34
    global v18
    global p18
    if v34:
        p34 = s_34_26
        if ny3:
            v34 = False
            x34_2()
        else:
            q1.append(q1_34_2)
    if v18:
        p18 = s_18_26
        if sy3:
            v18 = False
            x18_0()
        else:
            q1.append(q1_18_0)
def e_26_6():
    global v27
    global p27
    global v18
    global p18
    if v27:
        p27 = s_27_26
        if ex2:
            v27 = False
            x27_3()
        else:
            q1.append(q1_27_3)
    if v18:
        p18 = s_18_26
        if sy3:
            v18 = False
            x18_0()
        else:
            q1.append(q1_18_0)
def e_26_7():
    global v34
    global p34
    global v27
    global p27
    global v18
    global p18
    if v34:
        p34 = s_34_26
        if ny3:
            v34 = False
            x34_2()
        else:
            q1.append(q1_34_2)
    if v27:
        p27 = s_27_26
        if ex2:
            v27 = False
            x27_3()
        else:
            q1.append(q1_27_3)
    if v18:
        p18 = s_18_26
        if sy3:
            v18 = False
            x18_0()
        else:
            q1.append(q1_18_0)
def e_26_8():
    global v25
    global p25
    if v25:
        p25 = s_25_26
        if wx2:
            v25 = False
            x25_1()
        else:
            q1.append(q1_25_1)
def e_26_9():
    global v34
    global p34
    global v25
    global p25
    if v34:
        p34 = s_34_26
        if ny3:
            v34 = False
            x34_2()
        else:
            q1.append(q1_34_2)
    if v25:
        p25 = s_25_26
        if wx2:
            v25 = False
            x25_1()
        else:
            q1.append(q1_25_1)
def e_26_10():
    global v27
    global p27
    global v25
    global p25
    if v27:
        p27 = s_27_26
        if ex2:
            v27 = False
            x27_3()
        else:
            q1.append(q1_27_3)
    if v25:
        p25 = s_25_26
        if wx2:
            v25 = False
            x25_1()
        else:
            q1.append(q1_25_1)
def e_26_11():
    global v34
    global p34
    global v27
    global p27
    global v25
    global p25
    if v34:
        p34 = s_34_26
        if ny3:
            v34 = False
            x34_2()
        else:
            q1.append(q1_34_2)
    if v27:
        p27 = s_27_26
        if ex2:
            v27 = False
            x27_3()
        else:
            q1.append(q1_27_3)
    if v25:
        p25 = s_25_26
        if wx2:
            v25 = False
            x25_1()
        else:
            q1.append(q1_25_1)
def e_26_12():
    global v18
    global p18
    global v25
    global p25
    if v18:
        p18 = s_18_26
        if sy3:
            v18 = False
            x18_0()
        else:
            q1.append(q1_18_0)
    if v25:
        p25 = s_25_26
        if wx2:
            v25 = False
            x25_1()
        else:
            q1.append(q1_25_1)
def e_26_13():
    global v34
    global p34
    global v18
    global p18
    global v25
    global p25
    if v34:
        p34 = s_34_26
        if ny3:
            v34 = False
            x34_2()
        else:
            q1.append(q1_34_2)
    if v18:
        p18 = s_18_26
        if sy3:
            v18 = False
            x18_0()
        else:
            q1.append(q1_18_0)
    if v25:
        p25 = s_25_26
        if wx2:
            v25 = False
            x25_1()
        else:
            q1.append(q1_25_1)
def e_26_14():
    global v27
    global p27
    global v18
    global p18
    global v25
    global p25
    if v27:
        p27 = s_27_26
        if ex2:
            v27 = False
            x27_3()
        else:
            q1.append(q1_27_3)
    if v18:
        p18 = s_18_26
        if sy3:
            v18 = False
            x18_0()
        else:
            q1.append(q1_18_0)
    if v25:
        p25 = s_25_26
        if wx2:
            v25 = False
            x25_1()
        else:
            q1.append(q1_25_1)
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
        p34 = s_34_26
        if ny3:
            v34 = False
            x34_2()
        else:
            q1.append(q1_34_2)
    if v27:
        p27 = s_27_26
        if ex2:
            v27 = False
            x27_3()
        else:
            q1.append(q1_27_3)
    if v18:
        p18 = s_18_26
        if sy3:
            v18 = False
            x18_0()
        else:
            q1.append(q1_18_0)
    if v25:
        p25 = s_25_26
        if wx2:
            v25 = False
            x25_1()
        else:
            q1.append(q1_25_1)
def e_27_1():
    global v35
    global p35
    if v35:
        p35 = s_35_27
        if ny3:
            v35 = False
            x35_2()
        else:
            q1.append(q1_35_2)
def e_27_2():
    global v28
    global p28
    if v28:
        p28 = s_28_27
        if ex3:
            v28 = False
            x28_3()
        else:
            q1.append(q1_28_3)
def e_27_3():
    global v35
    global p35
    global v28
    global p28
    if v35:
        p35 = s_35_27
        if ny3:
            v35 = False
            x35_2()
        else:
            q1.append(q1_35_2)
    if v28:
        p28 = s_28_27
        if ex3:
            v28 = False
            x28_3()
        else:
            q1.append(q1_28_3)
def e_27_4():
    global v19
    global p19
    if v19:
        p19 = s_19_27
        if sy3:
            v19 = False
            x19_0()
        else:
            q1.append(q1_19_0)
def e_27_5():
    global v35
    global p35
    global v19
    global p19
    if v35:
        p35 = s_35_27
        if ny3:
            v35 = False
            x35_2()
        else:
            q1.append(q1_35_2)
    if v19:
        p19 = s_19_27
        if sy3:
            v19 = False
            x19_0()
        else:
            q1.append(q1_19_0)
def e_27_6():
    global v28
    global p28
    global v19
    global p19
    if v28:
        p28 = s_28_27
        if ex3:
            v28 = False
            x28_3()
        else:
            q1.append(q1_28_3)
    if v19:
        p19 = s_19_27
        if sy3:
            v19 = False
            x19_0()
        else:
            q1.append(q1_19_0)
def e_27_7():
    global v35
    global p35
    global v28
    global p28
    global v19
    global p19
    if v35:
        p35 = s_35_27
        if ny3:
            v35 = False
            x35_2()
        else:
            q1.append(q1_35_2)
    if v28:
        p28 = s_28_27
        if ex3:
            v28 = False
            x28_3()
        else:
            q1.append(q1_28_3)
    if v19:
        p19 = s_19_27
        if sy3:
            v19 = False
            x19_0()
        else:
            q1.append(q1_19_0)
def e_27_8():
    global v26
    global p26
    if v26:
        p26 = s_26_27
        if wx3:
            v26 = False
            x26_1()
        else:
            q1.append(q1_26_1)
def e_27_9():
    global v35
    global p35
    global v26
    global p26
    if v35:
        p35 = s_35_27
        if ny3:
            v35 = False
            x35_2()
        else:
            q1.append(q1_35_2)
    if v26:
        p26 = s_26_27
        if wx3:
            v26 = False
            x26_1()
        else:
            q1.append(q1_26_1)
def e_27_10():
    global v28
    global p28
    global v26
    global p26
    if v28:
        p28 = s_28_27
        if ex3:
            v28 = False
            x28_3()
        else:
            q1.append(q1_28_3)
    if v26:
        p26 = s_26_27
        if wx3:
            v26 = False
            x26_1()
        else:
            q1.append(q1_26_1)
def e_27_11():
    global v35
    global p35
    global v28
    global p28
    global v26
    global p26
    if v35:
        p35 = s_35_27
        if ny3:
            v35 = False
            x35_2()
        else:
            q1.append(q1_35_2)
    if v28:
        p28 = s_28_27
        if ex3:
            v28 = False
            x28_3()
        else:
            q1.append(q1_28_3)
    if v26:
        p26 = s_26_27
        if wx3:
            v26 = False
            x26_1()
        else:
            q1.append(q1_26_1)
def e_27_12():
    global v19
    global p19
    global v26
    global p26
    if v19:
        p19 = s_19_27
        if sy3:
            v19 = False
            x19_0()
        else:
            q1.append(q1_19_0)
    if v26:
        p26 = s_26_27
        if wx3:
            v26 = False
            x26_1()
        else:
            q1.append(q1_26_1)
def e_27_13():
    global v35
    global p35
    global v19
    global p19
    global v26
    global p26
    if v35:
        p35 = s_35_27
        if ny3:
            v35 = False
            x35_2()
        else:
            q1.append(q1_35_2)
    if v19:
        p19 = s_19_27
        if sy3:
            v19 = False
            x19_0()
        else:
            q1.append(q1_19_0)
    if v26:
        p26 = s_26_27
        if wx3:
            v26 = False
            x26_1()
        else:
            q1.append(q1_26_1)
def e_27_14():
    global v28
    global p28
    global v19
    global p19
    global v26
    global p26
    if v28:
        p28 = s_28_27
        if ex3:
            v28 = False
            x28_3()
        else:
            q1.append(q1_28_3)
    if v19:
        p19 = s_19_27
        if sy3:
            v19 = False
            x19_0()
        else:
            q1.append(q1_19_0)
    if v26:
        p26 = s_26_27
        if wx3:
            v26 = False
            x26_1()
        else:
            q1.append(q1_26_1)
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
        p35 = s_35_27
        if ny3:
            v35 = False
            x35_2()
        else:
            q1.append(q1_35_2)
    if v28:
        p28 = s_28_27
        if ex3:
            v28 = False
            x28_3()
        else:
            q1.append(q1_28_3)
    if v19:
        p19 = s_19_27
        if sy3:
            v19 = False
            x19_0()
        else:
            q1.append(q1_19_0)
    if v26:
        p26 = s_26_27
        if wx3:
            v26 = False
            x26_1()
        else:
            q1.append(q1_26_1)
def e_28_1():
    global v36
    global p36
    if v36:
        p36 = s_36_28
        if ny3:
            v36 = False
            x36_2()
        else:
            q1.append(q1_36_2)
def e_28_2():
    global v29
    global p29
    if v29:
        p29 = s_29_28
        if ex4:
            v29 = False
            x29_3()
        else:
            q1.append(q1_29_3)
def e_28_3():
    global v36
    global p36
    global v29
    global p29
    if v36:
        p36 = s_36_28
        if ny3:
            v36 = False
            x36_2()
        else:
            q1.append(q1_36_2)
    if v29:
        p29 = s_29_28
        if ex4:
            v29 = False
            x29_3()
        else:
            q1.append(q1_29_3)
def e_28_4():
    global v20
    global p20
    if v20:
        p20 = s_20_28
        if sy3:
            v20 = False
            x20_0()
        else:
            q1.append(q1_20_0)
def e_28_5():
    global v36
    global p36
    global v20
    global p20
    if v36:
        p36 = s_36_28
        if ny3:
            v36 = False
            x36_2()
        else:
            q1.append(q1_36_2)
    if v20:
        p20 = s_20_28
        if sy3:
            v20 = False
            x20_0()
        else:
            q1.append(q1_20_0)
def e_28_6():
    global v29
    global p29
    global v20
    global p20
    if v29:
        p29 = s_29_28
        if ex4:
            v29 = False
            x29_3()
        else:
            q1.append(q1_29_3)
    if v20:
        p20 = s_20_28
        if sy3:
            v20 = False
            x20_0()
        else:
            q1.append(q1_20_0)
def e_28_7():
    global v36
    global p36
    global v29
    global p29
    global v20
    global p20
    if v36:
        p36 = s_36_28
        if ny3:
            v36 = False
            x36_2()
        else:
            q1.append(q1_36_2)
    if v29:
        p29 = s_29_28
        if ex4:
            v29 = False
            x29_3()
        else:
            q1.append(q1_29_3)
    if v20:
        p20 = s_20_28
        if sy3:
            v20 = False
            x20_0()
        else:
            q1.append(q1_20_0)
def e_28_8():
    global v27
    global p27
    if v27:
        p27 = s_27_28
        if wx4:
            v27 = False
            x27_1()
        else:
            q1.append(q1_27_1)
def e_28_9():
    global v36
    global p36
    global v27
    global p27
    if v36:
        p36 = s_36_28
        if ny3:
            v36 = False
            x36_2()
        else:
            q1.append(q1_36_2)
    if v27:
        p27 = s_27_28
        if wx4:
            v27 = False
            x27_1()
        else:
            q1.append(q1_27_1)
def e_28_10():
    global v29
    global p29
    global v27
    global p27
    if v29:
        p29 = s_29_28
        if ex4:
            v29 = False
            x29_3()
        else:
            q1.append(q1_29_3)
    if v27:
        p27 = s_27_28
        if wx4:
            v27 = False
            x27_1()
        else:
            q1.append(q1_27_1)
def e_28_11():
    global v36
    global p36
    global v29
    global p29
    global v27
    global p27
    if v36:
        p36 = s_36_28
        if ny3:
            v36 = False
            x36_2()
        else:
            q1.append(q1_36_2)
    if v29:
        p29 = s_29_28
        if ex4:
            v29 = False
            x29_3()
        else:
            q1.append(q1_29_3)
    if v27:
        p27 = s_27_28
        if wx4:
            v27 = False
            x27_1()
        else:
            q1.append(q1_27_1)
def e_28_12():
    global v20
    global p20
    global v27
    global p27
    if v20:
        p20 = s_20_28
        if sy3:
            v20 = False
            x20_0()
        else:
            q1.append(q1_20_0)
    if v27:
        p27 = s_27_28
        if wx4:
            v27 = False
            x27_1()
        else:
            q1.append(q1_27_1)
def e_28_13():
    global v36
    global p36
    global v20
    global p20
    global v27
    global p27
    if v36:
        p36 = s_36_28
        if ny3:
            v36 = False
            x36_2()
        else:
            q1.append(q1_36_2)
    if v20:
        p20 = s_20_28
        if sy3:
            v20 = False
            x20_0()
        else:
            q1.append(q1_20_0)
    if v27:
        p27 = s_27_28
        if wx4:
            v27 = False
            x27_1()
        else:
            q1.append(q1_27_1)
def e_28_14():
    global v29
    global p29
    global v20
    global p20
    global v27
    global p27
    if v29:
        p29 = s_29_28
        if ex4:
            v29 = False
            x29_3()
        else:
            q1.append(q1_29_3)
    if v20:
        p20 = s_20_28
        if sy3:
            v20 = False
            x20_0()
        else:
            q1.append(q1_20_0)
    if v27:
        p27 = s_27_28
        if wx4:
            v27 = False
            x27_1()
        else:
            q1.append(q1_27_1)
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
        p36 = s_36_28
        if ny3:
            v36 = False
            x36_2()
        else:
            q1.append(q1_36_2)
    if v29:
        p29 = s_29_28
        if ex4:
            v29 = False
            x29_3()
        else:
            q1.append(q1_29_3)
    if v20:
        p20 = s_20_28
        if sy3:
            v20 = False
            x20_0()
        else:
            q1.append(q1_20_0)
    if v27:
        p27 = s_27_28
        if wx4:
            v27 = False
            x27_1()
        else:
            q1.append(q1_27_1)
def e_29_1():
    global v37
    global p37
    if v37:
        p37 = s_37_29
        if ny3:
            v37 = False
            x37_2()
        else:
            q1.append(q1_37_2)
def e_29_2():
    global v30
    global p30
    if v30:
        p30 = s_30_29
        if ex5:
            v30 = False
            x30_3()
        else:
            q1.append(q1_30_3)
def e_29_3():
    global v37
    global p37
    global v30
    global p30
    if v37:
        p37 = s_37_29
        if ny3:
            v37 = False
            x37_2()
        else:
            q1.append(q1_37_2)
    if v30:
        p30 = s_30_29
        if ex5:
            v30 = False
            x30_3()
        else:
            q1.append(q1_30_3)
def e_29_4():
    global v21
    global p21
    if v21:
        p21 = s_21_29
        if sy3:
            v21 = False
            x21_0()
        else:
            q1.append(q1_21_0)
def e_29_5():
    global v37
    global p37
    global v21
    global p21
    if v37:
        p37 = s_37_29
        if ny3:
            v37 = False
            x37_2()
        else:
            q1.append(q1_37_2)
    if v21:
        p21 = s_21_29
        if sy3:
            v21 = False
            x21_0()
        else:
            q1.append(q1_21_0)
def e_29_6():
    global v30
    global p30
    global v21
    global p21
    if v30:
        p30 = s_30_29
        if ex5:
            v30 = False
            x30_3()
        else:
            q1.append(q1_30_3)
    if v21:
        p21 = s_21_29
        if sy3:
            v21 = False
            x21_0()
        else:
            q1.append(q1_21_0)
def e_29_7():
    global v37
    global p37
    global v30
    global p30
    global v21
    global p21
    if v37:
        p37 = s_37_29
        if ny3:
            v37 = False
            x37_2()
        else:
            q1.append(q1_37_2)
    if v30:
        p30 = s_30_29
        if ex5:
            v30 = False
            x30_3()
        else:
            q1.append(q1_30_3)
    if v21:
        p21 = s_21_29
        if sy3:
            v21 = False
            x21_0()
        else:
            q1.append(q1_21_0)
def e_29_8():
    global v28
    global p28
    if v28:
        p28 = s_28_29
        if wx5:
            v28 = False
            x28_1()
        else:
            q1.append(q1_28_1)
def e_29_9():
    global v37
    global p37
    global v28
    global p28
    if v37:
        p37 = s_37_29
        if ny3:
            v37 = False
            x37_2()
        else:
            q1.append(q1_37_2)
    if v28:
        p28 = s_28_29
        if wx5:
            v28 = False
            x28_1()
        else:
            q1.append(q1_28_1)
def e_29_10():
    global v30
    global p30
    global v28
    global p28
    if v30:
        p30 = s_30_29
        if ex5:
            v30 = False
            x30_3()
        else:
            q1.append(q1_30_3)
    if v28:
        p28 = s_28_29
        if wx5:
            v28 = False
            x28_1()
        else:
            q1.append(q1_28_1)
def e_29_11():
    global v37
    global p37
    global v30
    global p30
    global v28
    global p28
    if v37:
        p37 = s_37_29
        if ny3:
            v37 = False
            x37_2()
        else:
            q1.append(q1_37_2)
    if v30:
        p30 = s_30_29
        if ex5:
            v30 = False
            x30_3()
        else:
            q1.append(q1_30_3)
    if v28:
        p28 = s_28_29
        if wx5:
            v28 = False
            x28_1()
        else:
            q1.append(q1_28_1)
def e_29_12():
    global v21
    global p21
    global v28
    global p28
    if v21:
        p21 = s_21_29
        if sy3:
            v21 = False
            x21_0()
        else:
            q1.append(q1_21_0)
    if v28:
        p28 = s_28_29
        if wx5:
            v28 = False
            x28_1()
        else:
            q1.append(q1_28_1)
def e_29_13():
    global v37
    global p37
    global v21
    global p21
    global v28
    global p28
    if v37:
        p37 = s_37_29
        if ny3:
            v37 = False
            x37_2()
        else:
            q1.append(q1_37_2)
    if v21:
        p21 = s_21_29
        if sy3:
            v21 = False
            x21_0()
        else:
            q1.append(q1_21_0)
    if v28:
        p28 = s_28_29
        if wx5:
            v28 = False
            x28_1()
        else:
            q1.append(q1_28_1)
def e_29_14():
    global v30
    global p30
    global v21
    global p21
    global v28
    global p28
    if v30:
        p30 = s_30_29
        if ex5:
            v30 = False
            x30_3()
        else:
            q1.append(q1_30_3)
    if v21:
        p21 = s_21_29
        if sy3:
            v21 = False
            x21_0()
        else:
            q1.append(q1_21_0)
    if v28:
        p28 = s_28_29
        if wx5:
            v28 = False
            x28_1()
        else:
            q1.append(q1_28_1)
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
        p37 = s_37_29
        if ny3:
            v37 = False
            x37_2()
        else:
            q1.append(q1_37_2)
    if v30:
        p30 = s_30_29
        if ex5:
            v30 = False
            x30_3()
        else:
            q1.append(q1_30_3)
    if v21:
        p21 = s_21_29
        if sy3:
            v21 = False
            x21_0()
        else:
            q1.append(q1_21_0)
    if v28:
        p28 = s_28_29
        if wx5:
            v28 = False
            x28_1()
        else:
            q1.append(q1_28_1)
def e_30_1():
    global v38
    global p38
    if v38:
        p38 = s_38_30
        if ny3:
            v38 = False
            x38_2()
        else:
            q1.append(q1_38_2)
def e_30_2():
    global v31
    global p31
    if v31:
        p31 = s_31_30
        if ex6:
            v31 = False
            x31_3()
        else:
            q1.append(q1_31_3)
def e_30_3():
    global v38
    global p38
    global v31
    global p31
    if v38:
        p38 = s_38_30
        if ny3:
            v38 = False
            x38_2()
        else:
            q1.append(q1_38_2)
    if v31:
        p31 = s_31_30
        if ex6:
            v31 = False
            x31_3()
        else:
            q1.append(q1_31_3)
def e_30_4():
    global v22
    global p22
    if v22:
        p22 = s_22_30
        if sy3:
            v22 = False
            x22_0()
        else:
            q1.append(q1_22_0)
def e_30_5():
    global v38
    global p38
    global v22
    global p22
    if v38:
        p38 = s_38_30
        if ny3:
            v38 = False
            x38_2()
        else:
            q1.append(q1_38_2)
    if v22:
        p22 = s_22_30
        if sy3:
            v22 = False
            x22_0()
        else:
            q1.append(q1_22_0)
def e_30_6():
    global v31
    global p31
    global v22
    global p22
    if v31:
        p31 = s_31_30
        if ex6:
            v31 = False
            x31_3()
        else:
            q1.append(q1_31_3)
    if v22:
        p22 = s_22_30
        if sy3:
            v22 = False
            x22_0()
        else:
            q1.append(q1_22_0)
def e_30_7():
    global v38
    global p38
    global v31
    global p31
    global v22
    global p22
    if v38:
        p38 = s_38_30
        if ny3:
            v38 = False
            x38_2()
        else:
            q1.append(q1_38_2)
    if v31:
        p31 = s_31_30
        if ex6:
            v31 = False
            x31_3()
        else:
            q1.append(q1_31_3)
    if v22:
        p22 = s_22_30
        if sy3:
            v22 = False
            x22_0()
        else:
            q1.append(q1_22_0)
def e_30_8():
    global v29
    global p29
    if v29:
        p29 = s_29_30
        if wx6:
            v29 = False
            x29_1()
        else:
            q1.append(q1_29_1)
def e_30_9():
    global v38
    global p38
    global v29
    global p29
    if v38:
        p38 = s_38_30
        if ny3:
            v38 = False
            x38_2()
        else:
            q1.append(q1_38_2)
    if v29:
        p29 = s_29_30
        if wx6:
            v29 = False
            x29_1()
        else:
            q1.append(q1_29_1)
def e_30_10():
    global v31
    global p31
    global v29
    global p29
    if v31:
        p31 = s_31_30
        if ex6:
            v31 = False
            x31_3()
        else:
            q1.append(q1_31_3)
    if v29:
        p29 = s_29_30
        if wx6:
            v29 = False
            x29_1()
        else:
            q1.append(q1_29_1)
def e_30_11():
    global v38
    global p38
    global v31
    global p31
    global v29
    global p29
    if v38:
        p38 = s_38_30
        if ny3:
            v38 = False
            x38_2()
        else:
            q1.append(q1_38_2)
    if v31:
        p31 = s_31_30
        if ex6:
            v31 = False
            x31_3()
        else:
            q1.append(q1_31_3)
    if v29:
        p29 = s_29_30
        if wx6:
            v29 = False
            x29_1()
        else:
            q1.append(q1_29_1)
def e_30_12():
    global v22
    global p22
    global v29
    global p29
    if v22:
        p22 = s_22_30
        if sy3:
            v22 = False
            x22_0()
        else:
            q1.append(q1_22_0)
    if v29:
        p29 = s_29_30
        if wx6:
            v29 = False
            x29_1()
        else:
            q1.append(q1_29_1)
def e_30_13():
    global v38
    global p38
    global v22
    global p22
    global v29
    global p29
    if v38:
        p38 = s_38_30
        if ny3:
            v38 = False
            x38_2()
        else:
            q1.append(q1_38_2)
    if v22:
        p22 = s_22_30
        if sy3:
            v22 = False
            x22_0()
        else:
            q1.append(q1_22_0)
    if v29:
        p29 = s_29_30
        if wx6:
            v29 = False
            x29_1()
        else:
            q1.append(q1_29_1)
def e_30_14():
    global v31
    global p31
    global v22
    global p22
    global v29
    global p29
    if v31:
        p31 = s_31_30
        if ex6:
            v31 = False
            x31_3()
        else:
            q1.append(q1_31_3)
    if v22:
        p22 = s_22_30
        if sy3:
            v22 = False
            x22_0()
        else:
            q1.append(q1_22_0)
    if v29:
        p29 = s_29_30
        if wx6:
            v29 = False
            x29_1()
        else:
            q1.append(q1_29_1)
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
        p38 = s_38_30
        if ny3:
            v38 = False
            x38_2()
        else:
            q1.append(q1_38_2)
    if v31:
        p31 = s_31_30
        if ex6:
            v31 = False
            x31_3()
        else:
            q1.append(q1_31_3)
    if v22:
        p22 = s_22_30
        if sy3:
            v22 = False
            x22_0()
        else:
            q1.append(q1_22_0)
    if v29:
        p29 = s_29_30
        if wx6:
            v29 = False
            x29_1()
        else:
            q1.append(q1_29_1)
def e_31_1():
    global v39
    global p39
    if v39:
        p39 = s_39_31
        if ny3:
            v39 = False
            x39_2()
        else:
            q1.append(q1_39_2)
def e_31_4():
    global v23
    global p23
    if v23:
        p23 = s_23_31
        if sy3:
            v23 = False
            x23_0()
        else:
            q1.append(q1_23_0)
def e_31_5():
    global v39
    global p39
    global v23
    global p23
    if v39:
        p39 = s_39_31
        if ny3:
            v39 = False
            x39_2()
        else:
            q1.append(q1_39_2)
    if v23:
        p23 = s_23_31
        if sy3:
            v23 = False
            x23_0()
        else:
            q1.append(q1_23_0)
def e_31_8():
    global v30
    global p30
    if v30:
        p30 = s_30_31
        if wx7:
            v30 = False
            x30_1()
        else:
            q1.append(q1_30_1)
def e_31_9():
    global v39
    global p39
    global v30
    global p30
    if v39:
        p39 = s_39_31
        if ny3:
            v39 = False
            x39_2()
        else:
            q1.append(q1_39_2)
    if v30:
        p30 = s_30_31
        if wx7:
            v30 = False
            x30_1()
        else:
            q1.append(q1_30_1)
def e_31_12():
    global v23
    global p23
    global v30
    global p30
    if v23:
        p23 = s_23_31
        if sy3:
            v23 = False
            x23_0()
        else:
            q1.append(q1_23_0)
    if v30:
        p30 = s_30_31
        if wx7:
            v30 = False
            x30_1()
        else:
            q1.append(q1_30_1)
def e_31_13():
    global v39
    global p39
    global v23
    global p23
    global v30
    global p30
    if v39:
        p39 = s_39_31
        if ny3:
            v39 = False
            x39_2()
        else:
            q1.append(q1_39_2)
    if v23:
        p23 = s_23_31
        if sy3:
            v23 = False
            x23_0()
        else:
            q1.append(q1_23_0)
    if v30:
        p30 = s_30_31
        if wx7:
            v30 = False
            x30_1()
        else:
            q1.append(q1_30_1)
def e_32_1():
    global v40
    global p40
    if v40:
        p40 = s_40_32
        if ny4:
            v40 = False
            x40_2()
        else:
            q1.append(q1_40_2)
def e_32_2():
    global v33
    global p33
    if v33:
        p33 = s_33_32
        if ex0:
            v33 = False
            x33_3()
        else:
            q1.append(q1_33_3)
def e_32_3():
    global v40
    global p40
    global v33
    global p33
    if v40:
        p40 = s_40_32
        if ny4:
            v40 = False
            x40_2()
        else:
            q1.append(q1_40_2)
    if v33:
        p33 = s_33_32
        if ex0:
            v33 = False
            x33_3()
        else:
            q1.append(q1_33_3)
def e_32_4():
    global v24
    global p24
    if v24:
        p24 = s_24_32
        if sy4:
            v24 = False
            x24_0()
        else:
            q1.append(q1_24_0)
def e_32_5():
    global v40
    global p40
    global v24
    global p24
    if v40:
        p40 = s_40_32
        if ny4:
            v40 = False
            x40_2()
        else:
            q1.append(q1_40_2)
    if v24:
        p24 = s_24_32
        if sy4:
            v24 = False
            x24_0()
        else:
            q1.append(q1_24_0)
def e_32_6():
    global v33
    global p33
    global v24
    global p24
    if v33:
        p33 = s_33_32
        if ex0:
            v33 = False
            x33_3()
        else:
            q1.append(q1_33_3)
    if v24:
        p24 = s_24_32
        if sy4:
            v24 = False
            x24_0()
        else:
            q1.append(q1_24_0)
def e_32_7():
    global v40
    global p40
    global v33
    global p33
    global v24
    global p24
    if v40:
        p40 = s_40_32
        if ny4:
            v40 = False
            x40_2()
        else:
            q1.append(q1_40_2)
    if v33:
        p33 = s_33_32
        if ex0:
            v33 = False
            x33_3()
        else:
            q1.append(q1_33_3)
    if v24:
        p24 = s_24_32
        if sy4:
            v24 = False
            x24_0()
        else:
            q1.append(q1_24_0)
def e_33_1():
    global v41
    global p41
    if v41:
        p41 = s_41_33
        if ny4:
            v41 = False
            x41_2()
        else:
            q1.append(q1_41_2)
def e_33_2():
    global v34
    global p34
    if v34:
        p34 = s_34_33
        if ex1:
            v34 = False
            x34_3()
        else:
            q1.append(q1_34_3)
def e_33_3():
    global v41
    global p41
    global v34
    global p34
    if v41:
        p41 = s_41_33
        if ny4:
            v41 = False
            x41_2()
        else:
            q1.append(q1_41_2)
    if v34:
        p34 = s_34_33
        if ex1:
            v34 = False
            x34_3()
        else:
            q1.append(q1_34_3)
def e_33_4():
    global v25
    global p25
    if v25:
        p25 = s_25_33
        if sy4:
            v25 = False
            x25_0()
        else:
            q1.append(q1_25_0)
def e_33_5():
    global v41
    global p41
    global v25
    global p25
    if v41:
        p41 = s_41_33
        if ny4:
            v41 = False
            x41_2()
        else:
            q1.append(q1_41_2)
    if v25:
        p25 = s_25_33
        if sy4:
            v25 = False
            x25_0()
        else:
            q1.append(q1_25_0)
def e_33_6():
    global v34
    global p34
    global v25
    global p25
    if v34:
        p34 = s_34_33
        if ex1:
            v34 = False
            x34_3()
        else:
            q1.append(q1_34_3)
    if v25:
        p25 = s_25_33
        if sy4:
            v25 = False
            x25_0()
        else:
            q1.append(q1_25_0)
def e_33_7():
    global v41
    global p41
    global v34
    global p34
    global v25
    global p25
    if v41:
        p41 = s_41_33
        if ny4:
            v41 = False
            x41_2()
        else:
            q1.append(q1_41_2)
    if v34:
        p34 = s_34_33
        if ex1:
            v34 = False
            x34_3()
        else:
            q1.append(q1_34_3)
    if v25:
        p25 = s_25_33
        if sy4:
            v25 = False
            x25_0()
        else:
            q1.append(q1_25_0)
def e_33_8():
    global v32
    global p32
    if v32:
        p32 = s_32_33
        if wx1:
            v32 = False
            x32_1()
        else:
            q1.append(q1_32_1)
def e_33_9():
    global v41
    global p41
    global v32
    global p32
    if v41:
        p41 = s_41_33
        if ny4:
            v41 = False
            x41_2()
        else:
            q1.append(q1_41_2)
    if v32:
        p32 = s_32_33
        if wx1:
            v32 = False
            x32_1()
        else:
            q1.append(q1_32_1)
def e_33_10():
    global v34
    global p34
    global v32
    global p32
    if v34:
        p34 = s_34_33
        if ex1:
            v34 = False
            x34_3()
        else:
            q1.append(q1_34_3)
    if v32:
        p32 = s_32_33
        if wx1:
            v32 = False
            x32_1()
        else:
            q1.append(q1_32_1)
def e_33_11():
    global v41
    global p41
    global v34
    global p34
    global v32
    global p32
    if v41:
        p41 = s_41_33
        if ny4:
            v41 = False
            x41_2()
        else:
            q1.append(q1_41_2)
    if v34:
        p34 = s_34_33
        if ex1:
            v34 = False
            x34_3()
        else:
            q1.append(q1_34_3)
    if v32:
        p32 = s_32_33
        if wx1:
            v32 = False
            x32_1()
        else:
            q1.append(q1_32_1)
def e_33_12():
    global v25
    global p25
    global v32
    global p32
    if v25:
        p25 = s_25_33
        if sy4:
            v25 = False
            x25_0()
        else:
            q1.append(q1_25_0)
    if v32:
        p32 = s_32_33
        if wx1:
            v32 = False
            x32_1()
        else:
            q1.append(q1_32_1)
def e_33_13():
    global v41
    global p41
    global v25
    global p25
    global v32
    global p32
    if v41:
        p41 = s_41_33
        if ny4:
            v41 = False
            x41_2()
        else:
            q1.append(q1_41_2)
    if v25:
        p25 = s_25_33
        if sy4:
            v25 = False
            x25_0()
        else:
            q1.append(q1_25_0)
    if v32:
        p32 = s_32_33
        if wx1:
            v32 = False
            x32_1()
        else:
            q1.append(q1_32_1)
def e_33_14():
    global v34
    global p34
    global v25
    global p25
    global v32
    global p32
    if v34:
        p34 = s_34_33
        if ex1:
            v34 = False
            x34_3()
        else:
            q1.append(q1_34_3)
    if v25:
        p25 = s_25_33
        if sy4:
            v25 = False
            x25_0()
        else:
            q1.append(q1_25_0)
    if v32:
        p32 = s_32_33
        if wx1:
            v32 = False
            x32_1()
        else:
            q1.append(q1_32_1)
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
        p41 = s_41_33
        if ny4:
            v41 = False
            x41_2()
        else:
            q1.append(q1_41_2)
    if v34:
        p34 = s_34_33
        if ex1:
            v34 = False
            x34_3()
        else:
            q1.append(q1_34_3)
    if v25:
        p25 = s_25_33
        if sy4:
            v25 = False
            x25_0()
        else:
            q1.append(q1_25_0)
    if v32:
        p32 = s_32_33
        if wx1:
            v32 = False
            x32_1()
        else:
            q1.append(q1_32_1)
def e_34_1():
    global v42
    global p42
    if v42:
        p42 = s_42_34
        if ny4:
            v42 = False
            x42_2()
        else:
            q1.append(q1_42_2)
def e_34_2():
    global v35
    global p35
    if v35:
        p35 = s_35_34
        if ex2:
            v35 = False
            x35_3()
        else:
            q1.append(q1_35_3)
def e_34_3():
    global v42
    global p42
    global v35
    global p35
    if v42:
        p42 = s_42_34
        if ny4:
            v42 = False
            x42_2()
        else:
            q1.append(q1_42_2)
    if v35:
        p35 = s_35_34
        if ex2:
            v35 = False
            x35_3()
        else:
            q1.append(q1_35_3)
def e_34_4():
    global v26
    global p26
    if v26:
        p26 = s_26_34
        if sy4:
            v26 = False
            x26_0()
        else:
            q1.append(q1_26_0)
def e_34_5():
    global v42
    global p42
    global v26
    global p26
    if v42:
        p42 = s_42_34
        if ny4:
            v42 = False
            x42_2()
        else:
            q1.append(q1_42_2)
    if v26:
        p26 = s_26_34
        if sy4:
            v26 = False
            x26_0()
        else:
            q1.append(q1_26_0)
def e_34_6():
    global v35
    global p35
    global v26
    global p26
    if v35:
        p35 = s_35_34
        if ex2:
            v35 = False
            x35_3()
        else:
            q1.append(q1_35_3)
    if v26:
        p26 = s_26_34
        if sy4:
            v26 = False
            x26_0()
        else:
            q1.append(q1_26_0)
def e_34_7():
    global v42
    global p42
    global v35
    global p35
    global v26
    global p26
    if v42:
        p42 = s_42_34
        if ny4:
            v42 = False
            x42_2()
        else:
            q1.append(q1_42_2)
    if v35:
        p35 = s_35_34
        if ex2:
            v35 = False
            x35_3()
        else:
            q1.append(q1_35_3)
    if v26:
        p26 = s_26_34
        if sy4:
            v26 = False
            x26_0()
        else:
            q1.append(q1_26_0)
def e_34_8():
    global v33
    global p33
    if v33:
        p33 = s_33_34
        if wx2:
            v33 = False
            x33_1()
        else:
            q1.append(q1_33_1)
def e_34_9():
    global v42
    global p42
    global v33
    global p33
    if v42:
        p42 = s_42_34
        if ny4:
            v42 = False
            x42_2()
        else:
            q1.append(q1_42_2)
    if v33:
        p33 = s_33_34
        if wx2:
            v33 = False
            x33_1()
        else:
            q1.append(q1_33_1)
def e_34_10():
    global v35
    global p35
    global v33
    global p33
    if v35:
        p35 = s_35_34
        if ex2:
            v35 = False
            x35_3()
        else:
            q1.append(q1_35_3)
    if v33:
        p33 = s_33_34
        if wx2:
            v33 = False
            x33_1()
        else:
            q1.append(q1_33_1)
def e_34_11():
    global v42
    global p42
    global v35
    global p35
    global v33
    global p33
    if v42:
        p42 = s_42_34
        if ny4:
            v42 = False
            x42_2()
        else:
            q1.append(q1_42_2)
    if v35:
        p35 = s_35_34
        if ex2:
            v35 = False
            x35_3()
        else:
            q1.append(q1_35_3)
    if v33:
        p33 = s_33_34
        if wx2:
            v33 = False
            x33_1()
        else:
            q1.append(q1_33_1)
def e_34_12():
    global v26
    global p26
    global v33
    global p33
    if v26:
        p26 = s_26_34
        if sy4:
            v26 = False
            x26_0()
        else:
            q1.append(q1_26_0)
    if v33:
        p33 = s_33_34
        if wx2:
            v33 = False
            x33_1()
        else:
            q1.append(q1_33_1)
def e_34_13():
    global v42
    global p42
    global v26
    global p26
    global v33
    global p33
    if v42:
        p42 = s_42_34
        if ny4:
            v42 = False
            x42_2()
        else:
            q1.append(q1_42_2)
    if v26:
        p26 = s_26_34
        if sy4:
            v26 = False
            x26_0()
        else:
            q1.append(q1_26_0)
    if v33:
        p33 = s_33_34
        if wx2:
            v33 = False
            x33_1()
        else:
            q1.append(q1_33_1)
def e_34_14():
    global v35
    global p35
    global v26
    global p26
    global v33
    global p33
    if v35:
        p35 = s_35_34
        if ex2:
            v35 = False
            x35_3()
        else:
            q1.append(q1_35_3)
    if v26:
        p26 = s_26_34
        if sy4:
            v26 = False
            x26_0()
        else:
            q1.append(q1_26_0)
    if v33:
        p33 = s_33_34
        if wx2:
            v33 = False
            x33_1()
        else:
            q1.append(q1_33_1)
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
        p42 = s_42_34
        if ny4:
            v42 = False
            x42_2()
        else:
            q1.append(q1_42_2)
    if v35:
        p35 = s_35_34
        if ex2:
            v35 = False
            x35_3()
        else:
            q1.append(q1_35_3)
    if v26:
        p26 = s_26_34
        if sy4:
            v26 = False
            x26_0()
        else:
            q1.append(q1_26_0)
    if v33:
        p33 = s_33_34
        if wx2:
            v33 = False
            x33_1()
        else:
            q1.append(q1_33_1)
def e_35_1():
    global v43
    global p43
    if v43:
        p43 = s_43_35
        if ny4:
            v43 = False
            x43_2()
        else:
            q1.append(q1_43_2)
def e_35_2():
    global v36
    global p36
    if v36:
        p36 = s_36_35
        if ex3:
            v36 = False
            x36_3()
        else:
            q1.append(q1_36_3)
def e_35_3():
    global v43
    global p43
    global v36
    global p36
    if v43:
        p43 = s_43_35
        if ny4:
            v43 = False
            x43_2()
        else:
            q1.append(q1_43_2)
    if v36:
        p36 = s_36_35
        if ex3:
            v36 = False
            x36_3()
        else:
            q1.append(q1_36_3)
def e_35_4():
    global v27
    global p27
    if v27:
        p27 = s_27_35
        if sy4:
            v27 = False
            x27_0()
        else:
            q1.append(q1_27_0)
def e_35_5():
    global v43
    global p43
    global v27
    global p27
    if v43:
        p43 = s_43_35
        if ny4:
            v43 = False
            x43_2()
        else:
            q1.append(q1_43_2)
    if v27:
        p27 = s_27_35
        if sy4:
            v27 = False
            x27_0()
        else:
            q1.append(q1_27_0)
def e_35_6():
    global v36
    global p36
    global v27
    global p27
    if v36:
        p36 = s_36_35
        if ex3:
            v36 = False
            x36_3()
        else:
            q1.append(q1_36_3)
    if v27:
        p27 = s_27_35
        if sy4:
            v27 = False
            x27_0()
        else:
            q1.append(q1_27_0)
def e_35_7():
    global v43
    global p43
    global v36
    global p36
    global v27
    global p27
    if v43:
        p43 = s_43_35
        if ny4:
            v43 = False
            x43_2()
        else:
            q1.append(q1_43_2)
    if v36:
        p36 = s_36_35
        if ex3:
            v36 = False
            x36_3()
        else:
            q1.append(q1_36_3)
    if v27:
        p27 = s_27_35
        if sy4:
            v27 = False
            x27_0()
        else:
            q1.append(q1_27_0)
def e_35_8():
    global v34
    global p34
    if v34:
        p34 = s_34_35
        if wx3:
            v34 = False
            x34_1()
        else:
            q1.append(q1_34_1)
def e_35_9():
    global v43
    global p43
    global v34
    global p34
    if v43:
        p43 = s_43_35
        if ny4:
            v43 = False
            x43_2()
        else:
            q1.append(q1_43_2)
    if v34:
        p34 = s_34_35
        if wx3:
            v34 = False
            x34_1()
        else:
            q1.append(q1_34_1)
def e_35_10():
    global v36
    global p36
    global v34
    global p34
    if v36:
        p36 = s_36_35
        if ex3:
            v36 = False
            x36_3()
        else:
            q1.append(q1_36_3)
    if v34:
        p34 = s_34_35
        if wx3:
            v34 = False
            x34_1()
        else:
            q1.append(q1_34_1)
def e_35_11():
    global v43
    global p43
    global v36
    global p36
    global v34
    global p34
    if v43:
        p43 = s_43_35
        if ny4:
            v43 = False
            x43_2()
        else:
            q1.append(q1_43_2)
    if v36:
        p36 = s_36_35
        if ex3:
            v36 = False
            x36_3()
        else:
            q1.append(q1_36_3)
    if v34:
        p34 = s_34_35
        if wx3:
            v34 = False
            x34_1()
        else:
            q1.append(q1_34_1)
def e_35_12():
    global v27
    global p27
    global v34
    global p34
    if v27:
        p27 = s_27_35
        if sy4:
            v27 = False
            x27_0()
        else:
            q1.append(q1_27_0)
    if v34:
        p34 = s_34_35
        if wx3:
            v34 = False
            x34_1()
        else:
            q1.append(q1_34_1)
def e_35_13():
    global v43
    global p43
    global v27
    global p27
    global v34
    global p34
    if v43:
        p43 = s_43_35
        if ny4:
            v43 = False
            x43_2()
        else:
            q1.append(q1_43_2)
    if v27:
        p27 = s_27_35
        if sy4:
            v27 = False
            x27_0()
        else:
            q1.append(q1_27_0)
    if v34:
        p34 = s_34_35
        if wx3:
            v34 = False
            x34_1()
        else:
            q1.append(q1_34_1)
def e_35_14():
    global v36
    global p36
    global v27
    global p27
    global v34
    global p34
    if v36:
        p36 = s_36_35
        if ex3:
            v36 = False
            x36_3()
        else:
            q1.append(q1_36_3)
    if v27:
        p27 = s_27_35
        if sy4:
            v27 = False
            x27_0()
        else:
            q1.append(q1_27_0)
    if v34:
        p34 = s_34_35
        if wx3:
            v34 = False
            x34_1()
        else:
            q1.append(q1_34_1)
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
        p43 = s_43_35
        if ny4:
            v43 = False
            x43_2()
        else:
            q1.append(q1_43_2)
    if v36:
        p36 = s_36_35
        if ex3:
            v36 = False
            x36_3()
        else:
            q1.append(q1_36_3)
    if v27:
        p27 = s_27_35
        if sy4:
            v27 = False
            x27_0()
        else:
            q1.append(q1_27_0)
    if v34:
        p34 = s_34_35
        if wx3:
            v34 = False
            x34_1()
        else:
            q1.append(q1_34_1)
def e_36_1():
    global v44
    global p44
    if v44:
        p44 = s_44_36
        if ny4:
            v44 = False
            x44_2()
        else:
            q1.append(q1_44_2)
def e_36_2():
    global v37
    global p37
    if v37:
        p37 = s_37_36
        if ex4:
            v37 = False
            x37_3()
        else:
            q1.append(q1_37_3)
def e_36_3():
    global v44
    global p44
    global v37
    global p37
    if v44:
        p44 = s_44_36
        if ny4:
            v44 = False
            x44_2()
        else:
            q1.append(q1_44_2)
    if v37:
        p37 = s_37_36
        if ex4:
            v37 = False
            x37_3()
        else:
            q1.append(q1_37_3)
def e_36_4():
    global v28
    global p28
    if v28:
        p28 = s_28_36
        if sy4:
            v28 = False
            x28_0()
        else:
            q1.append(q1_28_0)
def e_36_5():
    global v44
    global p44
    global v28
    global p28
    if v44:
        p44 = s_44_36
        if ny4:
            v44 = False
            x44_2()
        else:
            q1.append(q1_44_2)
    if v28:
        p28 = s_28_36
        if sy4:
            v28 = False
            x28_0()
        else:
            q1.append(q1_28_0)
def e_36_6():
    global v37
    global p37
    global v28
    global p28
    if v37:
        p37 = s_37_36
        if ex4:
            v37 = False
            x37_3()
        else:
            q1.append(q1_37_3)
    if v28:
        p28 = s_28_36
        if sy4:
            v28 = False
            x28_0()
        else:
            q1.append(q1_28_0)
def e_36_7():
    global v44
    global p44
    global v37
    global p37
    global v28
    global p28
    if v44:
        p44 = s_44_36
        if ny4:
            v44 = False
            x44_2()
        else:
            q1.append(q1_44_2)
    if v37:
        p37 = s_37_36
        if ex4:
            v37 = False
            x37_3()
        else:
            q1.append(q1_37_3)
    if v28:
        p28 = s_28_36
        if sy4:
            v28 = False
            x28_0()
        else:
            q1.append(q1_28_0)
def e_36_8():
    global v35
    global p35
    if v35:
        p35 = s_35_36
        if wx4:
            v35 = False
            x35_1()
        else:
            q1.append(q1_35_1)
def e_36_9():
    global v44
    global p44
    global v35
    global p35
    if v44:
        p44 = s_44_36
        if ny4:
            v44 = False
            x44_2()
        else:
            q1.append(q1_44_2)
    if v35:
        p35 = s_35_36
        if wx4:
            v35 = False
            x35_1()
        else:
            q1.append(q1_35_1)
def e_36_10():
    global v37
    global p37
    global v35
    global p35
    if v37:
        p37 = s_37_36
        if ex4:
            v37 = False
            x37_3()
        else:
            q1.append(q1_37_3)
    if v35:
        p35 = s_35_36
        if wx4:
            v35 = False
            x35_1()
        else:
            q1.append(q1_35_1)
def e_36_11():
    global v44
    global p44
    global v37
    global p37
    global v35
    global p35
    if v44:
        p44 = s_44_36
        if ny4:
            v44 = False
            x44_2()
        else:
            q1.append(q1_44_2)
    if v37:
        p37 = s_37_36
        if ex4:
            v37 = False
            x37_3()
        else:
            q1.append(q1_37_3)
    if v35:
        p35 = s_35_36
        if wx4:
            v35 = False
            x35_1()
        else:
            q1.append(q1_35_1)
def e_36_12():
    global v28
    global p28
    global v35
    global p35
    if v28:
        p28 = s_28_36
        if sy4:
            v28 = False
            x28_0()
        else:
            q1.append(q1_28_0)
    if v35:
        p35 = s_35_36
        if wx4:
            v35 = False
            x35_1()
        else:
            q1.append(q1_35_1)
def e_36_13():
    global v44
    global p44
    global v28
    global p28
    global v35
    global p35
    if v44:
        p44 = s_44_36
        if ny4:
            v44 = False
            x44_2()
        else:
            q1.append(q1_44_2)
    if v28:
        p28 = s_28_36
        if sy4:
            v28 = False
            x28_0()
        else:
            q1.append(q1_28_0)
    if v35:
        p35 = s_35_36
        if wx4:
            v35 = False
            x35_1()
        else:
            q1.append(q1_35_1)
def e_36_14():
    global v37
    global p37
    global v28
    global p28
    global v35
    global p35
    if v37:
        p37 = s_37_36
        if ex4:
            v37 = False
            x37_3()
        else:
            q1.append(q1_37_3)
    if v28:
        p28 = s_28_36
        if sy4:
            v28 = False
            x28_0()
        else:
            q1.append(q1_28_0)
    if v35:
        p35 = s_35_36
        if wx4:
            v35 = False
            x35_1()
        else:
            q1.append(q1_35_1)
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
        p44 = s_44_36
        if ny4:
            v44 = False
            x44_2()
        else:
            q1.append(q1_44_2)
    if v37:
        p37 = s_37_36
        if ex4:
            v37 = False
            x37_3()
        else:
            q1.append(q1_37_3)
    if v28:
        p28 = s_28_36
        if sy4:
            v28 = False
            x28_0()
        else:
            q1.append(q1_28_0)
    if v35:
        p35 = s_35_36
        if wx4:
            v35 = False
            x35_1()
        else:
            q1.append(q1_35_1)
def e_37_1():
    global v45
    global p45
    if v45:
        p45 = s_45_37
        if ny4:
            v45 = False
            x45_2()
        else:
            q1.append(q1_45_2)
def e_37_2():
    global v38
    global p38
    if v38:
        p38 = s_38_37
        if ex5:
            v38 = False
            x38_3()
        else:
            q1.append(q1_38_3)
def e_37_3():
    global v45
    global p45
    global v38
    global p38
    if v45:
        p45 = s_45_37
        if ny4:
            v45 = False
            x45_2()
        else:
            q1.append(q1_45_2)
    if v38:
        p38 = s_38_37
        if ex5:
            v38 = False
            x38_3()
        else:
            q1.append(q1_38_3)
def e_37_4():
    global v29
    global p29
    if v29:
        p29 = s_29_37
        if sy4:
            v29 = False
            x29_0()
        else:
            q1.append(q1_29_0)
def e_37_5():
    global v45
    global p45
    global v29
    global p29
    if v45:
        p45 = s_45_37
        if ny4:
            v45 = False
            x45_2()
        else:
            q1.append(q1_45_2)
    if v29:
        p29 = s_29_37
        if sy4:
            v29 = False
            x29_0()
        else:
            q1.append(q1_29_0)
def e_37_6():
    global v38
    global p38
    global v29
    global p29
    if v38:
        p38 = s_38_37
        if ex5:
            v38 = False
            x38_3()
        else:
            q1.append(q1_38_3)
    if v29:
        p29 = s_29_37
        if sy4:
            v29 = False
            x29_0()
        else:
            q1.append(q1_29_0)
def e_37_7():
    global v45
    global p45
    global v38
    global p38
    global v29
    global p29
    if v45:
        p45 = s_45_37
        if ny4:
            v45 = False
            x45_2()
        else:
            q1.append(q1_45_2)
    if v38:
        p38 = s_38_37
        if ex5:
            v38 = False
            x38_3()
        else:
            q1.append(q1_38_3)
    if v29:
        p29 = s_29_37
        if sy4:
            v29 = False
            x29_0()
        else:
            q1.append(q1_29_0)
def e_37_8():
    global v36
    global p36
    if v36:
        p36 = s_36_37
        if wx5:
            v36 = False
            x36_1()
        else:
            q1.append(q1_36_1)
def e_37_9():
    global v45
    global p45
    global v36
    global p36
    if v45:
        p45 = s_45_37
        if ny4:
            v45 = False
            x45_2()
        else:
            q1.append(q1_45_2)
    if v36:
        p36 = s_36_37
        if wx5:
            v36 = False
            x36_1()
        else:
            q1.append(q1_36_1)
def e_37_10():
    global v38
    global p38
    global v36
    global p36
    if v38:
        p38 = s_38_37
        if ex5:
            v38 = False
            x38_3()
        else:
            q1.append(q1_38_3)
    if v36:
        p36 = s_36_37
        if wx5:
            v36 = False
            x36_1()
        else:
            q1.append(q1_36_1)
def e_37_11():
    global v45
    global p45
    global v38
    global p38
    global v36
    global p36
    if v45:
        p45 = s_45_37
        if ny4:
            v45 = False
            x45_2()
        else:
            q1.append(q1_45_2)
    if v38:
        p38 = s_38_37
        if ex5:
            v38 = False
            x38_3()
        else:
            q1.append(q1_38_3)
    if v36:
        p36 = s_36_37
        if wx5:
            v36 = False
            x36_1()
        else:
            q1.append(q1_36_1)
def e_37_12():
    global v29
    global p29
    global v36
    global p36
    if v29:
        p29 = s_29_37
        if sy4:
            v29 = False
            x29_0()
        else:
            q1.append(q1_29_0)
    if v36:
        p36 = s_36_37
        if wx5:
            v36 = False
            x36_1()
        else:
            q1.append(q1_36_1)
def e_37_13():
    global v45
    global p45
    global v29
    global p29
    global v36
    global p36
    if v45:
        p45 = s_45_37
        if ny4:
            v45 = False
            x45_2()
        else:
            q1.append(q1_45_2)
    if v29:
        p29 = s_29_37
        if sy4:
            v29 = False
            x29_0()
        else:
            q1.append(q1_29_0)
    if v36:
        p36 = s_36_37
        if wx5:
            v36 = False
            x36_1()
        else:
            q1.append(q1_36_1)
def e_37_14():
    global v38
    global p38
    global v29
    global p29
    global v36
    global p36
    if v38:
        p38 = s_38_37
        if ex5:
            v38 = False
            x38_3()
        else:
            q1.append(q1_38_3)
    if v29:
        p29 = s_29_37
        if sy4:
            v29 = False
            x29_0()
        else:
            q1.append(q1_29_0)
    if v36:
        p36 = s_36_37
        if wx5:
            v36 = False
            x36_1()
        else:
            q1.append(q1_36_1)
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
        p45 = s_45_37
        if ny4:
            v45 = False
            x45_2()
        else:
            q1.append(q1_45_2)
    if v38:
        p38 = s_38_37
        if ex5:
            v38 = False
            x38_3()
        else:
            q1.append(q1_38_3)
    if v29:
        p29 = s_29_37
        if sy4:
            v29 = False
            x29_0()
        else:
            q1.append(q1_29_0)
    if v36:
        p36 = s_36_37
        if wx5:
            v36 = False
            x36_1()
        else:
            q1.append(q1_36_1)
def e_38_1():
    global v46
    global p46
    if v46:
        p46 = s_46_38
        if ny4:
            v46 = False
            x46_2()
        else:
            q1.append(q1_46_2)
def e_38_2():
    global v39
    global p39
    if v39:
        p39 = s_39_38
        if ex6:
            v39 = False
            x39_3()
        else:
            q1.append(q1_39_3)
def e_38_3():
    global v46
    global p46
    global v39
    global p39
    if v46:
        p46 = s_46_38
        if ny4:
            v46 = False
            x46_2()
        else:
            q1.append(q1_46_2)
    if v39:
        p39 = s_39_38
        if ex6:
            v39 = False
            x39_3()
        else:
            q1.append(q1_39_3)
def e_38_4():
    global v30
    global p30
    if v30:
        p30 = s_30_38
        if sy4:
            v30 = False
            x30_0()
        else:
            q1.append(q1_30_0)
def e_38_5():
    global v46
    global p46
    global v30
    global p30
    if v46:
        p46 = s_46_38
        if ny4:
            v46 = False
            x46_2()
        else:
            q1.append(q1_46_2)
    if v30:
        p30 = s_30_38
        if sy4:
            v30 = False
            x30_0()
        else:
            q1.append(q1_30_0)
def e_38_6():
    global v39
    global p39
    global v30
    global p30
    if v39:
        p39 = s_39_38
        if ex6:
            v39 = False
            x39_3()
        else:
            q1.append(q1_39_3)
    if v30:
        p30 = s_30_38
        if sy4:
            v30 = False
            x30_0()
        else:
            q1.append(q1_30_0)
def e_38_7():
    global v46
    global p46
    global v39
    global p39
    global v30
    global p30
    if v46:
        p46 = s_46_38
        if ny4:
            v46 = False
            x46_2()
        else:
            q1.append(q1_46_2)
    if v39:
        p39 = s_39_38
        if ex6:
            v39 = False
            x39_3()
        else:
            q1.append(q1_39_3)
    if v30:
        p30 = s_30_38
        if sy4:
            v30 = False
            x30_0()
        else:
            q1.append(q1_30_0)
def e_38_8():
    global v37
    global p37
    if v37:
        p37 = s_37_38
        if wx6:
            v37 = False
            x37_1()
        else:
            q1.append(q1_37_1)
def e_38_9():
    global v46
    global p46
    global v37
    global p37
    if v46:
        p46 = s_46_38
        if ny4:
            v46 = False
            x46_2()
        else:
            q1.append(q1_46_2)
    if v37:
        p37 = s_37_38
        if wx6:
            v37 = False
            x37_1()
        else:
            q1.append(q1_37_1)
def e_38_10():
    global v39
    global p39
    global v37
    global p37
    if v39:
        p39 = s_39_38
        if ex6:
            v39 = False
            x39_3()
        else:
            q1.append(q1_39_3)
    if v37:
        p37 = s_37_38
        if wx6:
            v37 = False
            x37_1()
        else:
            q1.append(q1_37_1)
def e_38_11():
    global v46
    global p46
    global v39
    global p39
    global v37
    global p37
    if v46:
        p46 = s_46_38
        if ny4:
            v46 = False
            x46_2()
        else:
            q1.append(q1_46_2)
    if v39:
        p39 = s_39_38
        if ex6:
            v39 = False
            x39_3()
        else:
            q1.append(q1_39_3)
    if v37:
        p37 = s_37_38
        if wx6:
            v37 = False
            x37_1()
        else:
            q1.append(q1_37_1)
def e_38_12():
    global v30
    global p30
    global v37
    global p37
    if v30:
        p30 = s_30_38
        if sy4:
            v30 = False
            x30_0()
        else:
            q1.append(q1_30_0)
    if v37:
        p37 = s_37_38
        if wx6:
            v37 = False
            x37_1()
        else:
            q1.append(q1_37_1)
def e_38_13():
    global v46
    global p46
    global v30
    global p30
    global v37
    global p37
    if v46:
        p46 = s_46_38
        if ny4:
            v46 = False
            x46_2()
        else:
            q1.append(q1_46_2)
    if v30:
        p30 = s_30_38
        if sy4:
            v30 = False
            x30_0()
        else:
            q1.append(q1_30_0)
    if v37:
        p37 = s_37_38
        if wx6:
            v37 = False
            x37_1()
        else:
            q1.append(q1_37_1)
def e_38_14():
    global v39
    global p39
    global v30
    global p30
    global v37
    global p37
    if v39:
        p39 = s_39_38
        if ex6:
            v39 = False
            x39_3()
        else:
            q1.append(q1_39_3)
    if v30:
        p30 = s_30_38
        if sy4:
            v30 = False
            x30_0()
        else:
            q1.append(q1_30_0)
    if v37:
        p37 = s_37_38
        if wx6:
            v37 = False
            x37_1()
        else:
            q1.append(q1_37_1)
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
        p46 = s_46_38
        if ny4:
            v46 = False
            x46_2()
        else:
            q1.append(q1_46_2)
    if v39:
        p39 = s_39_38
        if ex6:
            v39 = False
            x39_3()
        else:
            q1.append(q1_39_3)
    if v30:
        p30 = s_30_38
        if sy4:
            v30 = False
            x30_0()
        else:
            q1.append(q1_30_0)
    if v37:
        p37 = s_37_38
        if wx6:
            v37 = False
            x37_1()
        else:
            q1.append(q1_37_1)
def e_39_1():
    global v47
    global p47
    if v47:
        p47 = s_47_39
        if ny4:
            v47 = False
            x47_2()
        else:
            q1.append(q1_47_2)
def e_39_4():
    global v31
    global p31
    if v31:
        p31 = s_31_39
        if sy4:
            v31 = False
            x31_0()
        else:
            q1.append(q1_31_0)
def e_39_5():
    global v47
    global p47
    global v31
    global p31
    if v47:
        p47 = s_47_39
        if ny4:
            v47 = False
            x47_2()
        else:
            q1.append(q1_47_2)
    if v31:
        p31 = s_31_39
        if sy4:
            v31 = False
            x31_0()
        else:
            q1.append(q1_31_0)
def e_39_8():
    global v38
    global p38
    if v38:
        p38 = s_38_39
        if wx7:
            v38 = False
            x38_1()
        else:
            q1.append(q1_38_1)
def e_39_9():
    global v47
    global p47
    global v38
    global p38
    if v47:
        p47 = s_47_39
        if ny4:
            v47 = False
            x47_2()
        else:
            q1.append(q1_47_2)
    if v38:
        p38 = s_38_39
        if wx7:
            v38 = False
            x38_1()
        else:
            q1.append(q1_38_1)
def e_39_12():
    global v31
    global p31
    global v38
    global p38
    if v31:
        p31 = s_31_39
        if sy4:
            v31 = False
            x31_0()
        else:
            q1.append(q1_31_0)
    if v38:
        p38 = s_38_39
        if wx7:
            v38 = False
            x38_1()
        else:
            q1.append(q1_38_1)
def e_39_13():
    global v47
    global p47
    global v31
    global p31
    global v38
    global p38
    if v47:
        p47 = s_47_39
        if ny4:
            v47 = False
            x47_2()
        else:
            q1.append(q1_47_2)
    if v31:
        p31 = s_31_39
        if sy4:
            v31 = False
            x31_0()
        else:
            q1.append(q1_31_0)
    if v38:
        p38 = s_38_39
        if wx7:
            v38 = False
            x38_1()
        else:
            q1.append(q1_38_1)
def e_40_1():
    global v48
    global p48
    if v48:
        p48 = s_48_40
        if ny5:
            v48 = False
            x48_2()
        else:
            q1.append(q1_48_2)
def e_40_2():
    global v41
    global p41
    if v41:
        p41 = s_41_40
        if ex0:
            v41 = False
            x41_3()
        else:
            q1.append(q1_41_3)
def e_40_3():
    global v48
    global p48
    global v41
    global p41
    if v48:
        p48 = s_48_40
        if ny5:
            v48 = False
            x48_2()
        else:
            q1.append(q1_48_2)
    if v41:
        p41 = s_41_40
        if ex0:
            v41 = False
            x41_3()
        else:
            q1.append(q1_41_3)
def e_40_4():
    global v32
    global p32
    if v32:
        p32 = s_32_40
        if sy5:
            v32 = False
            x32_0()
        else:
            q1.append(q1_32_0)
def e_40_5():
    global v48
    global p48
    global v32
    global p32
    if v48:
        p48 = s_48_40
        if ny5:
            v48 = False
            x48_2()
        else:
            q1.append(q1_48_2)
    if v32:
        p32 = s_32_40
        if sy5:
            v32 = False
            x32_0()
        else:
            q1.append(q1_32_0)
def e_40_6():
    global v41
    global p41
    global v32
    global p32
    if v41:
        p41 = s_41_40
        if ex0:
            v41 = False
            x41_3()
        else:
            q1.append(q1_41_3)
    if v32:
        p32 = s_32_40
        if sy5:
            v32 = False
            x32_0()
        else:
            q1.append(q1_32_0)
def e_40_7():
    global v48
    global p48
    global v41
    global p41
    global v32
    global p32
    if v48:
        p48 = s_48_40
        if ny5:
            v48 = False
            x48_2()
        else:
            q1.append(q1_48_2)
    if v41:
        p41 = s_41_40
        if ex0:
            v41 = False
            x41_3()
        else:
            q1.append(q1_41_3)
    if v32:
        p32 = s_32_40
        if sy5:
            v32 = False
            x32_0()
        else:
            q1.append(q1_32_0)
def e_41_1():
    global v49
    global p49
    if v49:
        p49 = s_49_41
        if ny5:
            v49 = False
            x49_2()
        else:
            q1.append(q1_49_2)
def e_41_2():
    global v42
    global p42
    if v42:
        p42 = s_42_41
        if ex1:
            v42 = False
            x42_3()
        else:
            q1.append(q1_42_3)
def e_41_3():
    global v49
    global p49
    global v42
    global p42
    if v49:
        p49 = s_49_41
        if ny5:
            v49 = False
            x49_2()
        else:
            q1.append(q1_49_2)
    if v42:
        p42 = s_42_41
        if ex1:
            v42 = False
            x42_3()
        else:
            q1.append(q1_42_3)
def e_41_4():
    global v33
    global p33
    if v33:
        p33 = s_33_41
        if sy5:
            v33 = False
            x33_0()
        else:
            q1.append(q1_33_0)
def e_41_5():
    global v49
    global p49
    global v33
    global p33
    if v49:
        p49 = s_49_41
        if ny5:
            v49 = False
            x49_2()
        else:
            q1.append(q1_49_2)
    if v33:
        p33 = s_33_41
        if sy5:
            v33 = False
            x33_0()
        else:
            q1.append(q1_33_0)
def e_41_6():
    global v42
    global p42
    global v33
    global p33
    if v42:
        p42 = s_42_41
        if ex1:
            v42 = False
            x42_3()
        else:
            q1.append(q1_42_3)
    if v33:
        p33 = s_33_41
        if sy5:
            v33 = False
            x33_0()
        else:
            q1.append(q1_33_0)
def e_41_7():
    global v49
    global p49
    global v42
    global p42
    global v33
    global p33
    if v49:
        p49 = s_49_41
        if ny5:
            v49 = False
            x49_2()
        else:
            q1.append(q1_49_2)
    if v42:
        p42 = s_42_41
        if ex1:
            v42 = False
            x42_3()
        else:
            q1.append(q1_42_3)
    if v33:
        p33 = s_33_41
        if sy5:
            v33 = False
            x33_0()
        else:
            q1.append(q1_33_0)
def e_41_8():
    global v40
    global p40
    if v40:
        p40 = s_40_41
        if wx1:
            v40 = False
            x40_1()
        else:
            q1.append(q1_40_1)
def e_41_9():
    global v49
    global p49
    global v40
    global p40
    if v49:
        p49 = s_49_41
        if ny5:
            v49 = False
            x49_2()
        else:
            q1.append(q1_49_2)
    if v40:
        p40 = s_40_41
        if wx1:
            v40 = False
            x40_1()
        else:
            q1.append(q1_40_1)
def e_41_10():
    global v42
    global p42
    global v40
    global p40
    if v42:
        p42 = s_42_41
        if ex1:
            v42 = False
            x42_3()
        else:
            q1.append(q1_42_3)
    if v40:
        p40 = s_40_41
        if wx1:
            v40 = False
            x40_1()
        else:
            q1.append(q1_40_1)
def e_41_11():
    global v49
    global p49
    global v42
    global p42
    global v40
    global p40
    if v49:
        p49 = s_49_41
        if ny5:
            v49 = False
            x49_2()
        else:
            q1.append(q1_49_2)
    if v42:
        p42 = s_42_41
        if ex1:
            v42 = False
            x42_3()
        else:
            q1.append(q1_42_3)
    if v40:
        p40 = s_40_41
        if wx1:
            v40 = False
            x40_1()
        else:
            q1.append(q1_40_1)
def e_41_12():
    global v33
    global p33
    global v40
    global p40
    if v33:
        p33 = s_33_41
        if sy5:
            v33 = False
            x33_0()
        else:
            q1.append(q1_33_0)
    if v40:
        p40 = s_40_41
        if wx1:
            v40 = False
            x40_1()
        else:
            q1.append(q1_40_1)
def e_41_13():
    global v49
    global p49
    global v33
    global p33
    global v40
    global p40
    if v49:
        p49 = s_49_41
        if ny5:
            v49 = False
            x49_2()
        else:
            q1.append(q1_49_2)
    if v33:
        p33 = s_33_41
        if sy5:
            v33 = False
            x33_0()
        else:
            q1.append(q1_33_0)
    if v40:
        p40 = s_40_41
        if wx1:
            v40 = False
            x40_1()
        else:
            q1.append(q1_40_1)
def e_41_14():
    global v42
    global p42
    global v33
    global p33
    global v40
    global p40
    if v42:
        p42 = s_42_41
        if ex1:
            v42 = False
            x42_3()
        else:
            q1.append(q1_42_3)
    if v33:
        p33 = s_33_41
        if sy5:
            v33 = False
            x33_0()
        else:
            q1.append(q1_33_0)
    if v40:
        p40 = s_40_41
        if wx1:
            v40 = False
            x40_1()
        else:
            q1.append(q1_40_1)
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
        p49 = s_49_41
        if ny5:
            v49 = False
            x49_2()
        else:
            q1.append(q1_49_2)
    if v42:
        p42 = s_42_41
        if ex1:
            v42 = False
            x42_3()
        else:
            q1.append(q1_42_3)
    if v33:
        p33 = s_33_41
        if sy5:
            v33 = False
            x33_0()
        else:
            q1.append(q1_33_0)
    if v40:
        p40 = s_40_41
        if wx1:
            v40 = False
            x40_1()
        else:
            q1.append(q1_40_1)
def e_42_1():
    global v50
    global p50
    if v50:
        p50 = s_50_42
        if ny5:
            v50 = False
            x50_2()
        else:
            q1.append(q1_50_2)
def e_42_2():
    global v43
    global p43
    if v43:
        p43 = s_43_42
        if ex2:
            v43 = False
            x43_3()
        else:
            q1.append(q1_43_3)
def e_42_3():
    global v50
    global p50
    global v43
    global p43
    if v50:
        p50 = s_50_42
        if ny5:
            v50 = False
            x50_2()
        else:
            q1.append(q1_50_2)
    if v43:
        p43 = s_43_42
        if ex2:
            v43 = False
            x43_3()
        else:
            q1.append(q1_43_3)
def e_42_4():
    global v34
    global p34
    if v34:
        p34 = s_34_42
        if sy5:
            v34 = False
            x34_0()
        else:
            q1.append(q1_34_0)
def e_42_5():
    global v50
    global p50
    global v34
    global p34
    if v50:
        p50 = s_50_42
        if ny5:
            v50 = False
            x50_2()
        else:
            q1.append(q1_50_2)
    if v34:
        p34 = s_34_42
        if sy5:
            v34 = False
            x34_0()
        else:
            q1.append(q1_34_0)
def e_42_6():
    global v43
    global p43
    global v34
    global p34
    if v43:
        p43 = s_43_42
        if ex2:
            v43 = False
            x43_3()
        else:
            q1.append(q1_43_3)
    if v34:
        p34 = s_34_42
        if sy5:
            v34 = False
            x34_0()
        else:
            q1.append(q1_34_0)
def e_42_7():
    global v50
    global p50
    global v43
    global p43
    global v34
    global p34
    if v50:
        p50 = s_50_42
        if ny5:
            v50 = False
            x50_2()
        else:
            q1.append(q1_50_2)
    if v43:
        p43 = s_43_42
        if ex2:
            v43 = False
            x43_3()
        else:
            q1.append(q1_43_3)
    if v34:
        p34 = s_34_42
        if sy5:
            v34 = False
            x34_0()
        else:
            q1.append(q1_34_0)
def e_42_8():
    global v41
    global p41
    if v41:
        p41 = s_41_42
        if wx2:
            v41 = False
            x41_1()
        else:
            q1.append(q1_41_1)
def e_42_9():
    global v50
    global p50
    global v41
    global p41
    if v50:
        p50 = s_50_42
        if ny5:
            v50 = False
            x50_2()
        else:
            q1.append(q1_50_2)
    if v41:
        p41 = s_41_42
        if wx2:
            v41 = False
            x41_1()
        else:
            q1.append(q1_41_1)
def e_42_10():
    global v43
    global p43
    global v41
    global p41
    if v43:
        p43 = s_43_42
        if ex2:
            v43 = False
            x43_3()
        else:
            q1.append(q1_43_3)
    if v41:
        p41 = s_41_42
        if wx2:
            v41 = False
            x41_1()
        else:
            q1.append(q1_41_1)
def e_42_11():
    global v50
    global p50
    global v43
    global p43
    global v41
    global p41
    if v50:
        p50 = s_50_42
        if ny5:
            v50 = False
            x50_2()
        else:
            q1.append(q1_50_2)
    if v43:
        p43 = s_43_42
        if ex2:
            v43 = False
            x43_3()
        else:
            q1.append(q1_43_3)
    if v41:
        p41 = s_41_42
        if wx2:
            v41 = False
            x41_1()
        else:
            q1.append(q1_41_1)
def e_42_12():
    global v34
    global p34
    global v41
    global p41
    if v34:
        p34 = s_34_42
        if sy5:
            v34 = False
            x34_0()
        else:
            q1.append(q1_34_0)
    if v41:
        p41 = s_41_42
        if wx2:
            v41 = False
            x41_1()
        else:
            q1.append(q1_41_1)
def e_42_13():
    global v50
    global p50
    global v34
    global p34
    global v41
    global p41
    if v50:
        p50 = s_50_42
        if ny5:
            v50 = False
            x50_2()
        else:
            q1.append(q1_50_2)
    if v34:
        p34 = s_34_42
        if sy5:
            v34 = False
            x34_0()
        else:
            q1.append(q1_34_0)
    if v41:
        p41 = s_41_42
        if wx2:
            v41 = False
            x41_1()
        else:
            q1.append(q1_41_1)
def e_42_14():
    global v43
    global p43
    global v34
    global p34
    global v41
    global p41
    if v43:
        p43 = s_43_42
        if ex2:
            v43 = False
            x43_3()
        else:
            q1.append(q1_43_3)
    if v34:
        p34 = s_34_42
        if sy5:
            v34 = False
            x34_0()
        else:
            q1.append(q1_34_0)
    if v41:
        p41 = s_41_42
        if wx2:
            v41 = False
            x41_1()
        else:
            q1.append(q1_41_1)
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
        p50 = s_50_42
        if ny5:
            v50 = False
            x50_2()
        else:
            q1.append(q1_50_2)
    if v43:
        p43 = s_43_42
        if ex2:
            v43 = False
            x43_3()
        else:
            q1.append(q1_43_3)
    if v34:
        p34 = s_34_42
        if sy5:
            v34 = False
            x34_0()
        else:
            q1.append(q1_34_0)
    if v41:
        p41 = s_41_42
        if wx2:
            v41 = False
            x41_1()
        else:
            q1.append(q1_41_1)
def e_43_1():
    global v51
    global p51
    if v51:
        p51 = s_51_43
        if ny5:
            v51 = False
            x51_2()
        else:
            q1.append(q1_51_2)
def e_43_2():
    global v44
    global p44
    if v44:
        p44 = s_44_43
        if ex3:
            v44 = False
            x44_3()
        else:
            q1.append(q1_44_3)
def e_43_3():
    global v51
    global p51
    global v44
    global p44
    if v51:
        p51 = s_51_43
        if ny5:
            v51 = False
            x51_2()
        else:
            q1.append(q1_51_2)
    if v44:
        p44 = s_44_43
        if ex3:
            v44 = False
            x44_3()
        else:
            q1.append(q1_44_3)
def e_43_4():
    global v35
    global p35
    if v35:
        p35 = s_35_43
        if sy5:
            v35 = False
            x35_0()
        else:
            q1.append(q1_35_0)
def e_43_5():
    global v51
    global p51
    global v35
    global p35
    if v51:
        p51 = s_51_43
        if ny5:
            v51 = False
            x51_2()
        else:
            q1.append(q1_51_2)
    if v35:
        p35 = s_35_43
        if sy5:
            v35 = False
            x35_0()
        else:
            q1.append(q1_35_0)
def e_43_6():
    global v44
    global p44
    global v35
    global p35
    if v44:
        p44 = s_44_43
        if ex3:
            v44 = False
            x44_3()
        else:
            q1.append(q1_44_3)
    if v35:
        p35 = s_35_43
        if sy5:
            v35 = False
            x35_0()
        else:
            q1.append(q1_35_0)
def e_43_7():
    global v51
    global p51
    global v44
    global p44
    global v35
    global p35
    if v51:
        p51 = s_51_43
        if ny5:
            v51 = False
            x51_2()
        else:
            q1.append(q1_51_2)
    if v44:
        p44 = s_44_43
        if ex3:
            v44 = False
            x44_3()
        else:
            q1.append(q1_44_3)
    if v35:
        p35 = s_35_43
        if sy5:
            v35 = False
            x35_0()
        else:
            q1.append(q1_35_0)
def e_43_8():
    global v42
    global p42
    if v42:
        p42 = s_42_43
        if wx3:
            v42 = False
            x42_1()
        else:
            q1.append(q1_42_1)
def e_43_9():
    global v51
    global p51
    global v42
    global p42
    if v51:
        p51 = s_51_43
        if ny5:
            v51 = False
            x51_2()
        else:
            q1.append(q1_51_2)
    if v42:
        p42 = s_42_43
        if wx3:
            v42 = False
            x42_1()
        else:
            q1.append(q1_42_1)
def e_43_10():
    global v44
    global p44
    global v42
    global p42
    if v44:
        p44 = s_44_43
        if ex3:
            v44 = False
            x44_3()
        else:
            q1.append(q1_44_3)
    if v42:
        p42 = s_42_43
        if wx3:
            v42 = False
            x42_1()
        else:
            q1.append(q1_42_1)
def e_43_11():
    global v51
    global p51
    global v44
    global p44
    global v42
    global p42
    if v51:
        p51 = s_51_43
        if ny5:
            v51 = False
            x51_2()
        else:
            q1.append(q1_51_2)
    if v44:
        p44 = s_44_43
        if ex3:
            v44 = False
            x44_3()
        else:
            q1.append(q1_44_3)
    if v42:
        p42 = s_42_43
        if wx3:
            v42 = False
            x42_1()
        else:
            q1.append(q1_42_1)
def e_43_12():
    global v35
    global p35
    global v42
    global p42
    if v35:
        p35 = s_35_43
        if sy5:
            v35 = False
            x35_0()
        else:
            q1.append(q1_35_0)
    if v42:
        p42 = s_42_43
        if wx3:
            v42 = False
            x42_1()
        else:
            q1.append(q1_42_1)
def e_43_13():
    global v51
    global p51
    global v35
    global p35
    global v42
    global p42
    if v51:
        p51 = s_51_43
        if ny5:
            v51 = False
            x51_2()
        else:
            q1.append(q1_51_2)
    if v35:
        p35 = s_35_43
        if sy5:
            v35 = False
            x35_0()
        else:
            q1.append(q1_35_0)
    if v42:
        p42 = s_42_43
        if wx3:
            v42 = False
            x42_1()
        else:
            q1.append(q1_42_1)
def e_43_14():
    global v44
    global p44
    global v35
    global p35
    global v42
    global p42
    if v44:
        p44 = s_44_43
        if ex3:
            v44 = False
            x44_3()
        else:
            q1.append(q1_44_3)
    if v35:
        p35 = s_35_43
        if sy5:
            v35 = False
            x35_0()
        else:
            q1.append(q1_35_0)
    if v42:
        p42 = s_42_43
        if wx3:
            v42 = False
            x42_1()
        else:
            q1.append(q1_42_1)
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
        p51 = s_51_43
        if ny5:
            v51 = False
            x51_2()
        else:
            q1.append(q1_51_2)
    if v44:
        p44 = s_44_43
        if ex3:
            v44 = False
            x44_3()
        else:
            q1.append(q1_44_3)
    if v35:
        p35 = s_35_43
        if sy5:
            v35 = False
            x35_0()
        else:
            q1.append(q1_35_0)
    if v42:
        p42 = s_42_43
        if wx3:
            v42 = False
            x42_1()
        else:
            q1.append(q1_42_1)
def e_44_1():
    global v52
    global p52
    if v52:
        p52 = s_52_44
        if ny5:
            v52 = False
            x52_2()
        else:
            q1.append(q1_52_2)
def e_44_2():
    global v45
    global p45
    if v45:
        p45 = s_45_44
        if ex4:
            v45 = False
            x45_3()
        else:
            q1.append(q1_45_3)
def e_44_3():
    global v52
    global p52
    global v45
    global p45
    if v52:
        p52 = s_52_44
        if ny5:
            v52 = False
            x52_2()
        else:
            q1.append(q1_52_2)
    if v45:
        p45 = s_45_44
        if ex4:
            v45 = False
            x45_3()
        else:
            q1.append(q1_45_3)
def e_44_4():
    global v36
    global p36
    if v36:
        p36 = s_36_44
        if sy5:
            v36 = False
            x36_0()
        else:
            q1.append(q1_36_0)
def e_44_5():
    global v52
    global p52
    global v36
    global p36
    if v52:
        p52 = s_52_44
        if ny5:
            v52 = False
            x52_2()
        else:
            q1.append(q1_52_2)
    if v36:
        p36 = s_36_44
        if sy5:
            v36 = False
            x36_0()
        else:
            q1.append(q1_36_0)
def e_44_6():
    global v45
    global p45
    global v36
    global p36
    if v45:
        p45 = s_45_44
        if ex4:
            v45 = False
            x45_3()
        else:
            q1.append(q1_45_3)
    if v36:
        p36 = s_36_44
        if sy5:
            v36 = False
            x36_0()
        else:
            q1.append(q1_36_0)
def e_44_7():
    global v52
    global p52
    global v45
    global p45
    global v36
    global p36
    if v52:
        p52 = s_52_44
        if ny5:
            v52 = False
            x52_2()
        else:
            q1.append(q1_52_2)
    if v45:
        p45 = s_45_44
        if ex4:
            v45 = False
            x45_3()
        else:
            q1.append(q1_45_3)
    if v36:
        p36 = s_36_44
        if sy5:
            v36 = False
            x36_0()
        else:
            q1.append(q1_36_0)
def e_44_8():
    global v43
    global p43
    if v43:
        p43 = s_43_44
        if wx4:
            v43 = False
            x43_1()
        else:
            q1.append(q1_43_1)
def e_44_9():
    global v52
    global p52
    global v43
    global p43
    if v52:
        p52 = s_52_44
        if ny5:
            v52 = False
            x52_2()
        else:
            q1.append(q1_52_2)
    if v43:
        p43 = s_43_44
        if wx4:
            v43 = False
            x43_1()
        else:
            q1.append(q1_43_1)
def e_44_10():
    global v45
    global p45
    global v43
    global p43
    if v45:
        p45 = s_45_44
        if ex4:
            v45 = False
            x45_3()
        else:
            q1.append(q1_45_3)
    if v43:
        p43 = s_43_44
        if wx4:
            v43 = False
            x43_1()
        else:
            q1.append(q1_43_1)
def e_44_11():
    global v52
    global p52
    global v45
    global p45
    global v43
    global p43
    if v52:
        p52 = s_52_44
        if ny5:
            v52 = False
            x52_2()
        else:
            q1.append(q1_52_2)
    if v45:
        p45 = s_45_44
        if ex4:
            v45 = False
            x45_3()
        else:
            q1.append(q1_45_3)
    if v43:
        p43 = s_43_44
        if wx4:
            v43 = False
            x43_1()
        else:
            q1.append(q1_43_1)
def e_44_12():
    global v36
    global p36
    global v43
    global p43
    if v36:
        p36 = s_36_44
        if sy5:
            v36 = False
            x36_0()
        else:
            q1.append(q1_36_0)
    if v43:
        p43 = s_43_44
        if wx4:
            v43 = False
            x43_1()
        else:
            q1.append(q1_43_1)
def e_44_13():
    global v52
    global p52
    global v36
    global p36
    global v43
    global p43
    if v52:
        p52 = s_52_44
        if ny5:
            v52 = False
            x52_2()
        else:
            q1.append(q1_52_2)
    if v36:
        p36 = s_36_44
        if sy5:
            v36 = False
            x36_0()
        else:
            q1.append(q1_36_0)
    if v43:
        p43 = s_43_44
        if wx4:
            v43 = False
            x43_1()
        else:
            q1.append(q1_43_1)
def e_44_14():
    global v45
    global p45
    global v36
    global p36
    global v43
    global p43
    if v45:
        p45 = s_45_44
        if ex4:
            v45 = False
            x45_3()
        else:
            q1.append(q1_45_3)
    if v36:
        p36 = s_36_44
        if sy5:
            v36 = False
            x36_0()
        else:
            q1.append(q1_36_0)
    if v43:
        p43 = s_43_44
        if wx4:
            v43 = False
            x43_1()
        else:
            q1.append(q1_43_1)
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
        p52 = s_52_44
        if ny5:
            v52 = False
            x52_2()
        else:
            q1.append(q1_52_2)
    if v45:
        p45 = s_45_44
        if ex4:
            v45 = False
            x45_3()
        else:
            q1.append(q1_45_3)
    if v36:
        p36 = s_36_44
        if sy5:
            v36 = False
            x36_0()
        else:
            q1.append(q1_36_0)
    if v43:
        p43 = s_43_44
        if wx4:
            v43 = False
            x43_1()
        else:
            q1.append(q1_43_1)
def e_45_1():
    global v53
    global p53
    if v53:
        p53 = s_53_45
        if ny5:
            v53 = False
            x53_2()
        else:
            q1.append(q1_53_2)
def e_45_2():
    global v46
    global p46
    if v46:
        p46 = s_46_45
        if ex5:
            v46 = False
            x46_3()
        else:
            q1.append(q1_46_3)
def e_45_3():
    global v53
    global p53
    global v46
    global p46
    if v53:
        p53 = s_53_45
        if ny5:
            v53 = False
            x53_2()
        else:
            q1.append(q1_53_2)
    if v46:
        p46 = s_46_45
        if ex5:
            v46 = False
            x46_3()
        else:
            q1.append(q1_46_3)
def e_45_4():
    global v37
    global p37
    if v37:
        p37 = s_37_45
        if sy5:
            v37 = False
            x37_0()
        else:
            q1.append(q1_37_0)
def e_45_5():
    global v53
    global p53
    global v37
    global p37
    if v53:
        p53 = s_53_45
        if ny5:
            v53 = False
            x53_2()
        else:
            q1.append(q1_53_2)
    if v37:
        p37 = s_37_45
        if sy5:
            v37 = False
            x37_0()
        else:
            q1.append(q1_37_0)
def e_45_6():
    global v46
    global p46
    global v37
    global p37
    if v46:
        p46 = s_46_45
        if ex5:
            v46 = False
            x46_3()
        else:
            q1.append(q1_46_3)
    if v37:
        p37 = s_37_45
        if sy5:
            v37 = False
            x37_0()
        else:
            q1.append(q1_37_0)
def e_45_7():
    global v53
    global p53
    global v46
    global p46
    global v37
    global p37
    if v53:
        p53 = s_53_45
        if ny5:
            v53 = False
            x53_2()
        else:
            q1.append(q1_53_2)
    if v46:
        p46 = s_46_45
        if ex5:
            v46 = False
            x46_3()
        else:
            q1.append(q1_46_3)
    if v37:
        p37 = s_37_45
        if sy5:
            v37 = False
            x37_0()
        else:
            q1.append(q1_37_0)
def e_45_8():
    global v44
    global p44
    if v44:
        p44 = s_44_45
        if wx5:
            v44 = False
            x44_1()
        else:
            q1.append(q1_44_1)
def e_45_9():
    global v53
    global p53
    global v44
    global p44
    if v53:
        p53 = s_53_45
        if ny5:
            v53 = False
            x53_2()
        else:
            q1.append(q1_53_2)
    if v44:
        p44 = s_44_45
        if wx5:
            v44 = False
            x44_1()
        else:
            q1.append(q1_44_1)
def e_45_10():
    global v46
    global p46
    global v44
    global p44
    if v46:
        p46 = s_46_45
        if ex5:
            v46 = False
            x46_3()
        else:
            q1.append(q1_46_3)
    if v44:
        p44 = s_44_45
        if wx5:
            v44 = False
            x44_1()
        else:
            q1.append(q1_44_1)
def e_45_11():
    global v53
    global p53
    global v46
    global p46
    global v44
    global p44
    if v53:
        p53 = s_53_45
        if ny5:
            v53 = False
            x53_2()
        else:
            q1.append(q1_53_2)
    if v46:
        p46 = s_46_45
        if ex5:
            v46 = False
            x46_3()
        else:
            q1.append(q1_46_3)
    if v44:
        p44 = s_44_45
        if wx5:
            v44 = False
            x44_1()
        else:
            q1.append(q1_44_1)
def e_45_12():
    global v37
    global p37
    global v44
    global p44
    if v37:
        p37 = s_37_45
        if sy5:
            v37 = False
            x37_0()
        else:
            q1.append(q1_37_0)
    if v44:
        p44 = s_44_45
        if wx5:
            v44 = False
            x44_1()
        else:
            q1.append(q1_44_1)
def e_45_13():
    global v53
    global p53
    global v37
    global p37
    global v44
    global p44
    if v53:
        p53 = s_53_45
        if ny5:
            v53 = False
            x53_2()
        else:
            q1.append(q1_53_2)
    if v37:
        p37 = s_37_45
        if sy5:
            v37 = False
            x37_0()
        else:
            q1.append(q1_37_0)
    if v44:
        p44 = s_44_45
        if wx5:
            v44 = False
            x44_1()
        else:
            q1.append(q1_44_1)
def e_45_14():
    global v46
    global p46
    global v37
    global p37
    global v44
    global p44
    if v46:
        p46 = s_46_45
        if ex5:
            v46 = False
            x46_3()
        else:
            q1.append(q1_46_3)
    if v37:
        p37 = s_37_45
        if sy5:
            v37 = False
            x37_0()
        else:
            q1.append(q1_37_0)
    if v44:
        p44 = s_44_45
        if wx5:
            v44 = False
            x44_1()
        else:
            q1.append(q1_44_1)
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
        p53 = s_53_45
        if ny5:
            v53 = False
            x53_2()
        else:
            q1.append(q1_53_2)
    if v46:
        p46 = s_46_45
        if ex5:
            v46 = False
            x46_3()
        else:
            q1.append(q1_46_3)
    if v37:
        p37 = s_37_45
        if sy5:
            v37 = False
            x37_0()
        else:
            q1.append(q1_37_0)
    if v44:
        p44 = s_44_45
        if wx5:
            v44 = False
            x44_1()
        else:
            q1.append(q1_44_1)
def e_46_1():
    global v54
    global p54
    if v54:
        p54 = s_54_46
        if ny5:
            v54 = False
            x54_2()
        else:
            q1.append(q1_54_2)
def e_46_2():
    global v47
    global p47
    if v47:
        p47 = s_47_46
        if ex6:
            v47 = False
            x47_3()
        else:
            q1.append(q1_47_3)
def e_46_3():
    global v54
    global p54
    global v47
    global p47
    if v54:
        p54 = s_54_46
        if ny5:
            v54 = False
            x54_2()
        else:
            q1.append(q1_54_2)
    if v47:
        p47 = s_47_46
        if ex6:
            v47 = False
            x47_3()
        else:
            q1.append(q1_47_3)
def e_46_4():
    global v38
    global p38
    if v38:
        p38 = s_38_46
        if sy5:
            v38 = False
            x38_0()
        else:
            q1.append(q1_38_0)
def e_46_5():
    global v54
    global p54
    global v38
    global p38
    if v54:
        p54 = s_54_46
        if ny5:
            v54 = False
            x54_2()
        else:
            q1.append(q1_54_2)
    if v38:
        p38 = s_38_46
        if sy5:
            v38 = False
            x38_0()
        else:
            q1.append(q1_38_0)
def e_46_6():
    global v47
    global p47
    global v38
    global p38
    if v47:
        p47 = s_47_46
        if ex6:
            v47 = False
            x47_3()
        else:
            q1.append(q1_47_3)
    if v38:
        p38 = s_38_46
        if sy5:
            v38 = False
            x38_0()
        else:
            q1.append(q1_38_0)
def e_46_7():
    global v54
    global p54
    global v47
    global p47
    global v38
    global p38
    if v54:
        p54 = s_54_46
        if ny5:
            v54 = False
            x54_2()
        else:
            q1.append(q1_54_2)
    if v47:
        p47 = s_47_46
        if ex6:
            v47 = False
            x47_3()
        else:
            q1.append(q1_47_3)
    if v38:
        p38 = s_38_46
        if sy5:
            v38 = False
            x38_0()
        else:
            q1.append(q1_38_0)
def e_46_8():
    global v45
    global p45
    if v45:
        p45 = s_45_46
        if wx6:
            v45 = False
            x45_1()
        else:
            q1.append(q1_45_1)
def e_46_9():
    global v54
    global p54
    global v45
    global p45
    if v54:
        p54 = s_54_46
        if ny5:
            v54 = False
            x54_2()
        else:
            q1.append(q1_54_2)
    if v45:
        p45 = s_45_46
        if wx6:
            v45 = False
            x45_1()
        else:
            q1.append(q1_45_1)
def e_46_10():
    global v47
    global p47
    global v45
    global p45
    if v47:
        p47 = s_47_46
        if ex6:
            v47 = False
            x47_3()
        else:
            q1.append(q1_47_3)
    if v45:
        p45 = s_45_46
        if wx6:
            v45 = False
            x45_1()
        else:
            q1.append(q1_45_1)
def e_46_11():
    global v54
    global p54
    global v47
    global p47
    global v45
    global p45
    if v54:
        p54 = s_54_46
        if ny5:
            v54 = False
            x54_2()
        else:
            q1.append(q1_54_2)
    if v47:
        p47 = s_47_46
        if ex6:
            v47 = False
            x47_3()
        else:
            q1.append(q1_47_3)
    if v45:
        p45 = s_45_46
        if wx6:
            v45 = False
            x45_1()
        else:
            q1.append(q1_45_1)
def e_46_12():
    global v38
    global p38
    global v45
    global p45
    if v38:
        p38 = s_38_46
        if sy5:
            v38 = False
            x38_0()
        else:
            q1.append(q1_38_0)
    if v45:
        p45 = s_45_46
        if wx6:
            v45 = False
            x45_1()
        else:
            q1.append(q1_45_1)
def e_46_13():
    global v54
    global p54
    global v38
    global p38
    global v45
    global p45
    if v54:
        p54 = s_54_46
        if ny5:
            v54 = False
            x54_2()
        else:
            q1.append(q1_54_2)
    if v38:
        p38 = s_38_46
        if sy5:
            v38 = False
            x38_0()
        else:
            q1.append(q1_38_0)
    if v45:
        p45 = s_45_46
        if wx6:
            v45 = False
            x45_1()
        else:
            q1.append(q1_45_1)
def e_46_14():
    global v47
    global p47
    global v38
    global p38
    global v45
    global p45
    if v47:
        p47 = s_47_46
        if ex6:
            v47 = False
            x47_3()
        else:
            q1.append(q1_47_3)
    if v38:
        p38 = s_38_46
        if sy5:
            v38 = False
            x38_0()
        else:
            q1.append(q1_38_0)
    if v45:
        p45 = s_45_46
        if wx6:
            v45 = False
            x45_1()
        else:
            q1.append(q1_45_1)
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
        p54 = s_54_46
        if ny5:
            v54 = False
            x54_2()
        else:
            q1.append(q1_54_2)
    if v47:
        p47 = s_47_46
        if ex6:
            v47 = False
            x47_3()
        else:
            q1.append(q1_47_3)
    if v38:
        p38 = s_38_46
        if sy5:
            v38 = False
            x38_0()
        else:
            q1.append(q1_38_0)
    if v45:
        p45 = s_45_46
        if wx6:
            v45 = False
            x45_1()
        else:
            q1.append(q1_45_1)
def e_47_1():
    global v55
    global p55
    if v55:
        p55 = s_55_47
        if ny5:
            v55 = False
            x55_2()
        else:
            q1.append(q1_55_2)
def e_47_4():
    global v39
    global p39
    if v39:
        p39 = s_39_47
        if sy5:
            v39 = False
            x39_0()
        else:
            q1.append(q1_39_0)
def e_47_5():
    global v55
    global p55
    global v39
    global p39
    if v55:
        p55 = s_55_47
        if ny5:
            v55 = False
            x55_2()
        else:
            q1.append(q1_55_2)
    if v39:
        p39 = s_39_47
        if sy5:
            v39 = False
            x39_0()
        else:
            q1.append(q1_39_0)
def e_47_8():
    global v46
    global p46
    if v46:
        p46 = s_46_47
        if wx7:
            v46 = False
            x46_1()
        else:
            q1.append(q1_46_1)
def e_47_9():
    global v55
    global p55
    global v46
    global p46
    if v55:
        p55 = s_55_47
        if ny5:
            v55 = False
            x55_2()
        else:
            q1.append(q1_55_2)
    if v46:
        p46 = s_46_47
        if wx7:
            v46 = False
            x46_1()
        else:
            q1.append(q1_46_1)
def e_47_12():
    global v39
    global p39
    global v46
    global p46
    if v39:
        p39 = s_39_47
        if sy5:
            v39 = False
            x39_0()
        else:
            q1.append(q1_39_0)
    if v46:
        p46 = s_46_47
        if wx7:
            v46 = False
            x46_1()
        else:
            q1.append(q1_46_1)
def e_47_13():
    global v55
    global p55
    global v39
    global p39
    global v46
    global p46
    if v55:
        p55 = s_55_47
        if ny5:
            v55 = False
            x55_2()
        else:
            q1.append(q1_55_2)
    if v39:
        p39 = s_39_47
        if sy5:
            v39 = False
            x39_0()
        else:
            q1.append(q1_39_0)
    if v46:
        p46 = s_46_47
        if wx7:
            v46 = False
            x46_1()
        else:
            q1.append(q1_46_1)
def e_48_1():
    global v56
    global p56
    if v56:
        p56 = s_56_48
        if ny6:
            v56 = False
            x56_2()
        else:
            q1.append(q1_56_2)
def e_48_2():
    global v49
    global p49
    if v49:
        p49 = s_49_48
        if ex0:
            v49 = False
            x49_3()
        else:
            q1.append(q1_49_3)
def e_48_3():
    global v56
    global p56
    global v49
    global p49
    if v56:
        p56 = s_56_48
        if ny6:
            v56 = False
            x56_2()
        else:
            q1.append(q1_56_2)
    if v49:
        p49 = s_49_48
        if ex0:
            v49 = False
            x49_3()
        else:
            q1.append(q1_49_3)
def e_48_4():
    global v40
    global p40
    if v40:
        p40 = s_40_48
        if sy6:
            v40 = False
            x40_0()
        else:
            q1.append(q1_40_0)
def e_48_5():
    global v56
    global p56
    global v40
    global p40
    if v56:
        p56 = s_56_48
        if ny6:
            v56 = False
            x56_2()
        else:
            q1.append(q1_56_2)
    if v40:
        p40 = s_40_48
        if sy6:
            v40 = False
            x40_0()
        else:
            q1.append(q1_40_0)
def e_48_6():
    global v49
    global p49
    global v40
    global p40
    if v49:
        p49 = s_49_48
        if ex0:
            v49 = False
            x49_3()
        else:
            q1.append(q1_49_3)
    if v40:
        p40 = s_40_48
        if sy6:
            v40 = False
            x40_0()
        else:
            q1.append(q1_40_0)
def e_48_7():
    global v56
    global p56
    global v49
    global p49
    global v40
    global p40
    if v56:
        p56 = s_56_48
        if ny6:
            v56 = False
            x56_2()
        else:
            q1.append(q1_56_2)
    if v49:
        p49 = s_49_48
        if ex0:
            v49 = False
            x49_3()
        else:
            q1.append(q1_49_3)
    if v40:
        p40 = s_40_48
        if sy6:
            v40 = False
            x40_0()
        else:
            q1.append(q1_40_0)
def e_49_1():
    global v57
    global p57
    if v57:
        p57 = s_57_49
        if ny6:
            v57 = False
            x57_2()
        else:
            q1.append(q1_57_2)
def e_49_2():
    global v50
    global p50
    if v50:
        p50 = s_50_49
        if ex1:
            v50 = False
            x50_3()
        else:
            q1.append(q1_50_3)
def e_49_3():
    global v57
    global p57
    global v50
    global p50
    if v57:
        p57 = s_57_49
        if ny6:
            v57 = False
            x57_2()
        else:
            q1.append(q1_57_2)
    if v50:
        p50 = s_50_49
        if ex1:
            v50 = False
            x50_3()
        else:
            q1.append(q1_50_3)
def e_49_4():
    global v41
    global p41
    if v41:
        p41 = s_41_49
        if sy6:
            v41 = False
            x41_0()
        else:
            q1.append(q1_41_0)
def e_49_5():
    global v57
    global p57
    global v41
    global p41
    if v57:
        p57 = s_57_49
        if ny6:
            v57 = False
            x57_2()
        else:
            q1.append(q1_57_2)
    if v41:
        p41 = s_41_49
        if sy6:
            v41 = False
            x41_0()
        else:
            q1.append(q1_41_0)
def e_49_6():
    global v50
    global p50
    global v41
    global p41
    if v50:
        p50 = s_50_49
        if ex1:
            v50 = False
            x50_3()
        else:
            q1.append(q1_50_3)
    if v41:
        p41 = s_41_49
        if sy6:
            v41 = False
            x41_0()
        else:
            q1.append(q1_41_0)
def e_49_7():
    global v57
    global p57
    global v50
    global p50
    global v41
    global p41
    if v57:
        p57 = s_57_49
        if ny6:
            v57 = False
            x57_2()
        else:
            q1.append(q1_57_2)
    if v50:
        p50 = s_50_49
        if ex1:
            v50 = False
            x50_3()
        else:
            q1.append(q1_50_3)
    if v41:
        p41 = s_41_49
        if sy6:
            v41 = False
            x41_0()
        else:
            q1.append(q1_41_0)
def e_49_8():
    global v48
    global p48
    if v48:
        p48 = s_48_49
        if wx1:
            v48 = False
            x48_1()
        else:
            q1.append(q1_48_1)
def e_49_9():
    global v57
    global p57
    global v48
    global p48
    if v57:
        p57 = s_57_49
        if ny6:
            v57 = False
            x57_2()
        else:
            q1.append(q1_57_2)
    if v48:
        p48 = s_48_49
        if wx1:
            v48 = False
            x48_1()
        else:
            q1.append(q1_48_1)
def e_49_10():
    global v50
    global p50
    global v48
    global p48
    if v50:
        p50 = s_50_49
        if ex1:
            v50 = False
            x50_3()
        else:
            q1.append(q1_50_3)
    if v48:
        p48 = s_48_49
        if wx1:
            v48 = False
            x48_1()
        else:
            q1.append(q1_48_1)
def e_49_11():
    global v57
    global p57
    global v50
    global p50
    global v48
    global p48
    if v57:
        p57 = s_57_49
        if ny6:
            v57 = False
            x57_2()
        else:
            q1.append(q1_57_2)
    if v50:
        p50 = s_50_49
        if ex1:
            v50 = False
            x50_3()
        else:
            q1.append(q1_50_3)
    if v48:
        p48 = s_48_49
        if wx1:
            v48 = False
            x48_1()
        else:
            q1.append(q1_48_1)
def e_49_12():
    global v41
    global p41
    global v48
    global p48
    if v41:
        p41 = s_41_49
        if sy6:
            v41 = False
            x41_0()
        else:
            q1.append(q1_41_0)
    if v48:
        p48 = s_48_49
        if wx1:
            v48 = False
            x48_1()
        else:
            q1.append(q1_48_1)
def e_49_13():
    global v57
    global p57
    global v41
    global p41
    global v48
    global p48
    if v57:
        p57 = s_57_49
        if ny6:
            v57 = False
            x57_2()
        else:
            q1.append(q1_57_2)
    if v41:
        p41 = s_41_49
        if sy6:
            v41 = False
            x41_0()
        else:
            q1.append(q1_41_0)
    if v48:
        p48 = s_48_49
        if wx1:
            v48 = False
            x48_1()
        else:
            q1.append(q1_48_1)
def e_49_14():
    global v50
    global p50
    global v41
    global p41
    global v48
    global p48
    if v50:
        p50 = s_50_49
        if ex1:
            v50 = False
            x50_3()
        else:
            q1.append(q1_50_3)
    if v41:
        p41 = s_41_49
        if sy6:
            v41 = False
            x41_0()
        else:
            q1.append(q1_41_0)
    if v48:
        p48 = s_48_49
        if wx1:
            v48 = False
            x48_1()
        else:
            q1.append(q1_48_1)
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
        p57 = s_57_49
        if ny6:
            v57 = False
            x57_2()
        else:
            q1.append(q1_57_2)
    if v50:
        p50 = s_50_49
        if ex1:
            v50 = False
            x50_3()
        else:
            q1.append(q1_50_3)
    if v41:
        p41 = s_41_49
        if sy6:
            v41 = False
            x41_0()
        else:
            q1.append(q1_41_0)
    if v48:
        p48 = s_48_49
        if wx1:
            v48 = False
            x48_1()
        else:
            q1.append(q1_48_1)
def e_50_1():
    global v58
    global p58
    if v58:
        p58 = s_58_50
        if ny6:
            v58 = False
            x58_2()
        else:
            q1.append(q1_58_2)
def e_50_2():
    global v51
    global p51
    if v51:
        p51 = s_51_50
        if ex2:
            v51 = False
            x51_3()
        else:
            q1.append(q1_51_3)
def e_50_3():
    global v58
    global p58
    global v51
    global p51
    if v58:
        p58 = s_58_50
        if ny6:
            v58 = False
            x58_2()
        else:
            q1.append(q1_58_2)
    if v51:
        p51 = s_51_50
        if ex2:
            v51 = False
            x51_3()
        else:
            q1.append(q1_51_3)
def e_50_4():
    global v42
    global p42
    if v42:
        p42 = s_42_50
        if sy6:
            v42 = False
            x42_0()
        else:
            q1.append(q1_42_0)
def e_50_5():
    global v58
    global p58
    global v42
    global p42
    if v58:
        p58 = s_58_50
        if ny6:
            v58 = False
            x58_2()
        else:
            q1.append(q1_58_2)
    if v42:
        p42 = s_42_50
        if sy6:
            v42 = False
            x42_0()
        else:
            q1.append(q1_42_0)
def e_50_6():
    global v51
    global p51
    global v42
    global p42
    if v51:
        p51 = s_51_50
        if ex2:
            v51 = False
            x51_3()
        else:
            q1.append(q1_51_3)
    if v42:
        p42 = s_42_50
        if sy6:
            v42 = False
            x42_0()
        else:
            q1.append(q1_42_0)
def e_50_7():
    global v58
    global p58
    global v51
    global p51
    global v42
    global p42
    if v58:
        p58 = s_58_50
        if ny6:
            v58 = False
            x58_2()
        else:
            q1.append(q1_58_2)
    if v51:
        p51 = s_51_50
        if ex2:
            v51 = False
            x51_3()
        else:
            q1.append(q1_51_3)
    if v42:
        p42 = s_42_50
        if sy6:
            v42 = False
            x42_0()
        else:
            q1.append(q1_42_0)
def e_50_8():
    global v49
    global p49
    if v49:
        p49 = s_49_50
        if wx2:
            v49 = False
            x49_1()
        else:
            q1.append(q1_49_1)
def e_50_9():
    global v58
    global p58
    global v49
    global p49
    if v58:
        p58 = s_58_50
        if ny6:
            v58 = False
            x58_2()
        else:
            q1.append(q1_58_2)
    if v49:
        p49 = s_49_50
        if wx2:
            v49 = False
            x49_1()
        else:
            q1.append(q1_49_1)
def e_50_10():
    global v51
    global p51
    global v49
    global p49
    if v51:
        p51 = s_51_50
        if ex2:
            v51 = False
            x51_3()
        else:
            q1.append(q1_51_3)
    if v49:
        p49 = s_49_50
        if wx2:
            v49 = False
            x49_1()
        else:
            q1.append(q1_49_1)
def e_50_11():
    global v58
    global p58
    global v51
    global p51
    global v49
    global p49
    if v58:
        p58 = s_58_50
        if ny6:
            v58 = False
            x58_2()
        else:
            q1.append(q1_58_2)
    if v51:
        p51 = s_51_50
        if ex2:
            v51 = False
            x51_3()
        else:
            q1.append(q1_51_3)
    if v49:
        p49 = s_49_50
        if wx2:
            v49 = False
            x49_1()
        else:
            q1.append(q1_49_1)
def e_50_12():
    global v42
    global p42
    global v49
    global p49
    if v42:
        p42 = s_42_50
        if sy6:
            v42 = False
            x42_0()
        else:
            q1.append(q1_42_0)
    if v49:
        p49 = s_49_50
        if wx2:
            v49 = False
            x49_1()
        else:
            q1.append(q1_49_1)
def e_50_13():
    global v58
    global p58
    global v42
    global p42
    global v49
    global p49
    if v58:
        p58 = s_58_50
        if ny6:
            v58 = False
            x58_2()
        else:
            q1.append(q1_58_2)
    if v42:
        p42 = s_42_50
        if sy6:
            v42 = False
            x42_0()
        else:
            q1.append(q1_42_0)
    if v49:
        p49 = s_49_50
        if wx2:
            v49 = False
            x49_1()
        else:
            q1.append(q1_49_1)
def e_50_14():
    global v51
    global p51
    global v42
    global p42
    global v49
    global p49
    if v51:
        p51 = s_51_50
        if ex2:
            v51 = False
            x51_3()
        else:
            q1.append(q1_51_3)
    if v42:
        p42 = s_42_50
        if sy6:
            v42 = False
            x42_0()
        else:
            q1.append(q1_42_0)
    if v49:
        p49 = s_49_50
        if wx2:
            v49 = False
            x49_1()
        else:
            q1.append(q1_49_1)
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
        p58 = s_58_50
        if ny6:
            v58 = False
            x58_2()
        else:
            q1.append(q1_58_2)
    if v51:
        p51 = s_51_50
        if ex2:
            v51 = False
            x51_3()
        else:
            q1.append(q1_51_3)
    if v42:
        p42 = s_42_50
        if sy6:
            v42 = False
            x42_0()
        else:
            q1.append(q1_42_0)
    if v49:
        p49 = s_49_50
        if wx2:
            v49 = False
            x49_1()
        else:
            q1.append(q1_49_1)
def e_51_1():
    global v59
    global p59
    if v59:
        p59 = s_59_51
        if ny6:
            v59 = False
            x59_2()
        else:
            q1.append(q1_59_2)
def e_51_2():
    global v52
    global p52
    if v52:
        p52 = s_52_51
        if ex3:
            v52 = False
            x52_3()
        else:
            q1.append(q1_52_3)
def e_51_3():
    global v59
    global p59
    global v52
    global p52
    if v59:
        p59 = s_59_51
        if ny6:
            v59 = False
            x59_2()
        else:
            q1.append(q1_59_2)
    if v52:
        p52 = s_52_51
        if ex3:
            v52 = False
            x52_3()
        else:
            q1.append(q1_52_3)
def e_51_4():
    global v43
    global p43
    if v43:
        p43 = s_43_51
        if sy6:
            v43 = False
            x43_0()
        else:
            q1.append(q1_43_0)
def e_51_5():
    global v59
    global p59
    global v43
    global p43
    if v59:
        p59 = s_59_51
        if ny6:
            v59 = False
            x59_2()
        else:
            q1.append(q1_59_2)
    if v43:
        p43 = s_43_51
        if sy6:
            v43 = False
            x43_0()
        else:
            q1.append(q1_43_0)
def e_51_6():
    global v52
    global p52
    global v43
    global p43
    if v52:
        p52 = s_52_51
        if ex3:
            v52 = False
            x52_3()
        else:
            q1.append(q1_52_3)
    if v43:
        p43 = s_43_51
        if sy6:
            v43 = False
            x43_0()
        else:
            q1.append(q1_43_0)
def e_51_7():
    global v59
    global p59
    global v52
    global p52
    global v43
    global p43
    if v59:
        p59 = s_59_51
        if ny6:
            v59 = False
            x59_2()
        else:
            q1.append(q1_59_2)
    if v52:
        p52 = s_52_51
        if ex3:
            v52 = False
            x52_3()
        else:
            q1.append(q1_52_3)
    if v43:
        p43 = s_43_51
        if sy6:
            v43 = False
            x43_0()
        else:
            q1.append(q1_43_0)
def e_51_8():
    global v50
    global p50
    if v50:
        p50 = s_50_51
        if wx3:
            v50 = False
            x50_1()
        else:
            q1.append(q1_50_1)
def e_51_9():
    global v59
    global p59
    global v50
    global p50
    if v59:
        p59 = s_59_51
        if ny6:
            v59 = False
            x59_2()
        else:
            q1.append(q1_59_2)
    if v50:
        p50 = s_50_51
        if wx3:
            v50 = False
            x50_1()
        else:
            q1.append(q1_50_1)
def e_51_10():
    global v52
    global p52
    global v50
    global p50
    if v52:
        p52 = s_52_51
        if ex3:
            v52 = False
            x52_3()
        else:
            q1.append(q1_52_3)
    if v50:
        p50 = s_50_51
        if wx3:
            v50 = False
            x50_1()
        else:
            q1.append(q1_50_1)
def e_51_11():
    global v59
    global p59
    global v52
    global p52
    global v50
    global p50
    if v59:
        p59 = s_59_51
        if ny6:
            v59 = False
            x59_2()
        else:
            q1.append(q1_59_2)
    if v52:
        p52 = s_52_51
        if ex3:
            v52 = False
            x52_3()
        else:
            q1.append(q1_52_3)
    if v50:
        p50 = s_50_51
        if wx3:
            v50 = False
            x50_1()
        else:
            q1.append(q1_50_1)
def e_51_12():
    global v43
    global p43
    global v50
    global p50
    if v43:
        p43 = s_43_51
        if sy6:
            v43 = False
            x43_0()
        else:
            q1.append(q1_43_0)
    if v50:
        p50 = s_50_51
        if wx3:
            v50 = False
            x50_1()
        else:
            q1.append(q1_50_1)
def e_51_13():
    global v59
    global p59
    global v43
    global p43
    global v50
    global p50
    if v59:
        p59 = s_59_51
        if ny6:
            v59 = False
            x59_2()
        else:
            q1.append(q1_59_2)
    if v43:
        p43 = s_43_51
        if sy6:
            v43 = False
            x43_0()
        else:
            q1.append(q1_43_0)
    if v50:
        p50 = s_50_51
        if wx3:
            v50 = False
            x50_1()
        else:
            q1.append(q1_50_1)
def e_51_14():
    global v52
    global p52
    global v43
    global p43
    global v50
    global p50
    if v52:
        p52 = s_52_51
        if ex3:
            v52 = False
            x52_3()
        else:
            q1.append(q1_52_3)
    if v43:
        p43 = s_43_51
        if sy6:
            v43 = False
            x43_0()
        else:
            q1.append(q1_43_0)
    if v50:
        p50 = s_50_51
        if wx3:
            v50 = False
            x50_1()
        else:
            q1.append(q1_50_1)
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
        p59 = s_59_51
        if ny6:
            v59 = False
            x59_2()
        else:
            q1.append(q1_59_2)
    if v52:
        p52 = s_52_51
        if ex3:
            v52 = False
            x52_3()
        else:
            q1.append(q1_52_3)
    if v43:
        p43 = s_43_51
        if sy6:
            v43 = False
            x43_0()
        else:
            q1.append(q1_43_0)
    if v50:
        p50 = s_50_51
        if wx3:
            v50 = False
            x50_1()
        else:
            q1.append(q1_50_1)
def e_52_1():
    global v60
    global p60
    if v60:
        p60 = s_60_52
        if ny6:
            v60 = False
            x60_2()
        else:
            q1.append(q1_60_2)
def e_52_2():
    global v53
    global p53
    if v53:
        p53 = s_53_52
        if ex4:
            v53 = False
            x53_3()
        else:
            q1.append(q1_53_3)
def e_52_3():
    global v60
    global p60
    global v53
    global p53
    if v60:
        p60 = s_60_52
        if ny6:
            v60 = False
            x60_2()
        else:
            q1.append(q1_60_2)
    if v53:
        p53 = s_53_52
        if ex4:
            v53 = False
            x53_3()
        else:
            q1.append(q1_53_3)
def e_52_4():
    global v44
    global p44
    if v44:
        p44 = s_44_52
        if sy6:
            v44 = False
            x44_0()
        else:
            q1.append(q1_44_0)
def e_52_5():
    global v60
    global p60
    global v44
    global p44
    if v60:
        p60 = s_60_52
        if ny6:
            v60 = False
            x60_2()
        else:
            q1.append(q1_60_2)
    if v44:
        p44 = s_44_52
        if sy6:
            v44 = False
            x44_0()
        else:
            q1.append(q1_44_0)
def e_52_6():
    global v53
    global p53
    global v44
    global p44
    if v53:
        p53 = s_53_52
        if ex4:
            v53 = False
            x53_3()
        else:
            q1.append(q1_53_3)
    if v44:
        p44 = s_44_52
        if sy6:
            v44 = False
            x44_0()
        else:
            q1.append(q1_44_0)
def e_52_7():
    global v60
    global p60
    global v53
    global p53
    global v44
    global p44
    if v60:
        p60 = s_60_52
        if ny6:
            v60 = False
            x60_2()
        else:
            q1.append(q1_60_2)
    if v53:
        p53 = s_53_52
        if ex4:
            v53 = False
            x53_3()
        else:
            q1.append(q1_53_3)
    if v44:
        p44 = s_44_52
        if sy6:
            v44 = False
            x44_0()
        else:
            q1.append(q1_44_0)
def e_52_8():
    global v51
    global p51
    if v51:
        p51 = s_51_52
        if wx4:
            v51 = False
            x51_1()
        else:
            q1.append(q1_51_1)
def e_52_9():
    global v60
    global p60
    global v51
    global p51
    if v60:
        p60 = s_60_52
        if ny6:
            v60 = False
            x60_2()
        else:
            q1.append(q1_60_2)
    if v51:
        p51 = s_51_52
        if wx4:
            v51 = False
            x51_1()
        else:
            q1.append(q1_51_1)
def e_52_10():
    global v53
    global p53
    global v51
    global p51
    if v53:
        p53 = s_53_52
        if ex4:
            v53 = False
            x53_3()
        else:
            q1.append(q1_53_3)
    if v51:
        p51 = s_51_52
        if wx4:
            v51 = False
            x51_1()
        else:
            q1.append(q1_51_1)
def e_52_11():
    global v60
    global p60
    global v53
    global p53
    global v51
    global p51
    if v60:
        p60 = s_60_52
        if ny6:
            v60 = False
            x60_2()
        else:
            q1.append(q1_60_2)
    if v53:
        p53 = s_53_52
        if ex4:
            v53 = False
            x53_3()
        else:
            q1.append(q1_53_3)
    if v51:
        p51 = s_51_52
        if wx4:
            v51 = False
            x51_1()
        else:
            q1.append(q1_51_1)
def e_52_12():
    global v44
    global p44
    global v51
    global p51
    if v44:
        p44 = s_44_52
        if sy6:
            v44 = False
            x44_0()
        else:
            q1.append(q1_44_0)
    if v51:
        p51 = s_51_52
        if wx4:
            v51 = False
            x51_1()
        else:
            q1.append(q1_51_1)
def e_52_13():
    global v60
    global p60
    global v44
    global p44
    global v51
    global p51
    if v60:
        p60 = s_60_52
        if ny6:
            v60 = False
            x60_2()
        else:
            q1.append(q1_60_2)
    if v44:
        p44 = s_44_52
        if sy6:
            v44 = False
            x44_0()
        else:
            q1.append(q1_44_0)
    if v51:
        p51 = s_51_52
        if wx4:
            v51 = False
            x51_1()
        else:
            q1.append(q1_51_1)
def e_52_14():
    global v53
    global p53
    global v44
    global p44
    global v51
    global p51
    if v53:
        p53 = s_53_52
        if ex4:
            v53 = False
            x53_3()
        else:
            q1.append(q1_53_3)
    if v44:
        p44 = s_44_52
        if sy6:
            v44 = False
            x44_0()
        else:
            q1.append(q1_44_0)
    if v51:
        p51 = s_51_52
        if wx4:
            v51 = False
            x51_1()
        else:
            q1.append(q1_51_1)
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
        p60 = s_60_52
        if ny6:
            v60 = False
            x60_2()
        else:
            q1.append(q1_60_2)
    if v53:
        p53 = s_53_52
        if ex4:
            v53 = False
            x53_3()
        else:
            q1.append(q1_53_3)
    if v44:
        p44 = s_44_52
        if sy6:
            v44 = False
            x44_0()
        else:
            q1.append(q1_44_0)
    if v51:
        p51 = s_51_52
        if wx4:
            v51 = False
            x51_1()
        else:
            q1.append(q1_51_1)
def e_53_1():
    global v61
    global p61
    if v61:
        p61 = s_61_53
        if ny6:
            v61 = False
            x61_2()
        else:
            q1.append(q1_61_2)
def e_53_2():
    global v54
    global p54
    if v54:
        p54 = s_54_53
        if ex5:
            v54 = False
            x54_3()
        else:
            q1.append(q1_54_3)
def e_53_3():
    global v61
    global p61
    global v54
    global p54
    if v61:
        p61 = s_61_53
        if ny6:
            v61 = False
            x61_2()
        else:
            q1.append(q1_61_2)
    if v54:
        p54 = s_54_53
        if ex5:
            v54 = False
            x54_3()
        else:
            q1.append(q1_54_3)
def e_53_4():
    global v45
    global p45
    if v45:
        p45 = s_45_53
        if sy6:
            v45 = False
            x45_0()
        else:
            q1.append(q1_45_0)
def e_53_5():
    global v61
    global p61
    global v45
    global p45
    if v61:
        p61 = s_61_53
        if ny6:
            v61 = False
            x61_2()
        else:
            q1.append(q1_61_2)
    if v45:
        p45 = s_45_53
        if sy6:
            v45 = False
            x45_0()
        else:
            q1.append(q1_45_0)
def e_53_6():
    global v54
    global p54
    global v45
    global p45
    if v54:
        p54 = s_54_53
        if ex5:
            v54 = False
            x54_3()
        else:
            q1.append(q1_54_3)
    if v45:
        p45 = s_45_53
        if sy6:
            v45 = False
            x45_0()
        else:
            q1.append(q1_45_0)
def e_53_7():
    global v61
    global p61
    global v54
    global p54
    global v45
    global p45
    if v61:
        p61 = s_61_53
        if ny6:
            v61 = False
            x61_2()
        else:
            q1.append(q1_61_2)
    if v54:
        p54 = s_54_53
        if ex5:
            v54 = False
            x54_3()
        else:
            q1.append(q1_54_3)
    if v45:
        p45 = s_45_53
        if sy6:
            v45 = False
            x45_0()
        else:
            q1.append(q1_45_0)
def e_53_8():
    global v52
    global p52
    if v52:
        p52 = s_52_53
        if wx5:
            v52 = False
            x52_1()
        else:
            q1.append(q1_52_1)
def e_53_9():
    global v61
    global p61
    global v52
    global p52
    if v61:
        p61 = s_61_53
        if ny6:
            v61 = False
            x61_2()
        else:
            q1.append(q1_61_2)
    if v52:
        p52 = s_52_53
        if wx5:
            v52 = False
            x52_1()
        else:
            q1.append(q1_52_1)
def e_53_10():
    global v54
    global p54
    global v52
    global p52
    if v54:
        p54 = s_54_53
        if ex5:
            v54 = False
            x54_3()
        else:
            q1.append(q1_54_3)
    if v52:
        p52 = s_52_53
        if wx5:
            v52 = False
            x52_1()
        else:
            q1.append(q1_52_1)
def e_53_11():
    global v61
    global p61
    global v54
    global p54
    global v52
    global p52
    if v61:
        p61 = s_61_53
        if ny6:
            v61 = False
            x61_2()
        else:
            q1.append(q1_61_2)
    if v54:
        p54 = s_54_53
        if ex5:
            v54 = False
            x54_3()
        else:
            q1.append(q1_54_3)
    if v52:
        p52 = s_52_53
        if wx5:
            v52 = False
            x52_1()
        else:
            q1.append(q1_52_1)
def e_53_12():
    global v45
    global p45
    global v52
    global p52
    if v45:
        p45 = s_45_53
        if sy6:
            v45 = False
            x45_0()
        else:
            q1.append(q1_45_0)
    if v52:
        p52 = s_52_53
        if wx5:
            v52 = False
            x52_1()
        else:
            q1.append(q1_52_1)
def e_53_13():
    global v61
    global p61
    global v45
    global p45
    global v52
    global p52
    if v61:
        p61 = s_61_53
        if ny6:
            v61 = False
            x61_2()
        else:
            q1.append(q1_61_2)
    if v45:
        p45 = s_45_53
        if sy6:
            v45 = False
            x45_0()
        else:
            q1.append(q1_45_0)
    if v52:
        p52 = s_52_53
        if wx5:
            v52 = False
            x52_1()
        else:
            q1.append(q1_52_1)
def e_53_14():
    global v54
    global p54
    global v45
    global p45
    global v52
    global p52
    if v54:
        p54 = s_54_53
        if ex5:
            v54 = False
            x54_3()
        else:
            q1.append(q1_54_3)
    if v45:
        p45 = s_45_53
        if sy6:
            v45 = False
            x45_0()
        else:
            q1.append(q1_45_0)
    if v52:
        p52 = s_52_53
        if wx5:
            v52 = False
            x52_1()
        else:
            q1.append(q1_52_1)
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
        p61 = s_61_53
        if ny6:
            v61 = False
            x61_2()
        else:
            q1.append(q1_61_2)
    if v54:
        p54 = s_54_53
        if ex5:
            v54 = False
            x54_3()
        else:
            q1.append(q1_54_3)
    if v45:
        p45 = s_45_53
        if sy6:
            v45 = False
            x45_0()
        else:
            q1.append(q1_45_0)
    if v52:
        p52 = s_52_53
        if wx5:
            v52 = False
            x52_1()
        else:
            q1.append(q1_52_1)
def e_54_1():
    global v62
    global p62
    if v62:
        p62 = s_62_54
        if ny6:
            v62 = False
            x62_2()
        else:
            q1.append(q1_62_2)
def e_54_2():
    global v55
    global p55
    if v55:
        p55 = s_55_54
        if ex6:
            v55 = False
            x55_3()
        else:
            q1.append(q1_55_3)
def e_54_3():
    global v62
    global p62
    global v55
    global p55
    if v62:
        p62 = s_62_54
        if ny6:
            v62 = False
            x62_2()
        else:
            q1.append(q1_62_2)
    if v55:
        p55 = s_55_54
        if ex6:
            v55 = False
            x55_3()
        else:
            q1.append(q1_55_3)
def e_54_4():
    global v46
    global p46
    if v46:
        p46 = s_46_54
        if sy6:
            v46 = False
            x46_0()
        else:
            q1.append(q1_46_0)
def e_54_5():
    global v62
    global p62
    global v46
    global p46
    if v62:
        p62 = s_62_54
        if ny6:
            v62 = False
            x62_2()
        else:
            q1.append(q1_62_2)
    if v46:
        p46 = s_46_54
        if sy6:
            v46 = False
            x46_0()
        else:
            q1.append(q1_46_0)
def e_54_6():
    global v55
    global p55
    global v46
    global p46
    if v55:
        p55 = s_55_54
        if ex6:
            v55 = False
            x55_3()
        else:
            q1.append(q1_55_3)
    if v46:
        p46 = s_46_54
        if sy6:
            v46 = False
            x46_0()
        else:
            q1.append(q1_46_0)
def e_54_7():
    global v62
    global p62
    global v55
    global p55
    global v46
    global p46
    if v62:
        p62 = s_62_54
        if ny6:
            v62 = False
            x62_2()
        else:
            q1.append(q1_62_2)
    if v55:
        p55 = s_55_54
        if ex6:
            v55 = False
            x55_3()
        else:
            q1.append(q1_55_3)
    if v46:
        p46 = s_46_54
        if sy6:
            v46 = False
            x46_0()
        else:
            q1.append(q1_46_0)
def e_54_8():
    global v53
    global p53
    if v53:
        p53 = s_53_54
        if wx6:
            v53 = False
            x53_1()
        else:
            q1.append(q1_53_1)
def e_54_9():
    global v62
    global p62
    global v53
    global p53
    if v62:
        p62 = s_62_54
        if ny6:
            v62 = False
            x62_2()
        else:
            q1.append(q1_62_2)
    if v53:
        p53 = s_53_54
        if wx6:
            v53 = False
            x53_1()
        else:
            q1.append(q1_53_1)
def e_54_10():
    global v55
    global p55
    global v53
    global p53
    if v55:
        p55 = s_55_54
        if ex6:
            v55 = False
            x55_3()
        else:
            q1.append(q1_55_3)
    if v53:
        p53 = s_53_54
        if wx6:
            v53 = False
            x53_1()
        else:
            q1.append(q1_53_1)
def e_54_11():
    global v62
    global p62
    global v55
    global p55
    global v53
    global p53
    if v62:
        p62 = s_62_54
        if ny6:
            v62 = False
            x62_2()
        else:
            q1.append(q1_62_2)
    if v55:
        p55 = s_55_54
        if ex6:
            v55 = False
            x55_3()
        else:
            q1.append(q1_55_3)
    if v53:
        p53 = s_53_54
        if wx6:
            v53 = False
            x53_1()
        else:
            q1.append(q1_53_1)
def e_54_12():
    global v46
    global p46
    global v53
    global p53
    if v46:
        p46 = s_46_54
        if sy6:
            v46 = False
            x46_0()
        else:
            q1.append(q1_46_0)
    if v53:
        p53 = s_53_54
        if wx6:
            v53 = False
            x53_1()
        else:
            q1.append(q1_53_1)
def e_54_13():
    global v62
    global p62
    global v46
    global p46
    global v53
    global p53
    if v62:
        p62 = s_62_54
        if ny6:
            v62 = False
            x62_2()
        else:
            q1.append(q1_62_2)
    if v46:
        p46 = s_46_54
        if sy6:
            v46 = False
            x46_0()
        else:
            q1.append(q1_46_0)
    if v53:
        p53 = s_53_54
        if wx6:
            v53 = False
            x53_1()
        else:
            q1.append(q1_53_1)
def e_54_14():
    global v55
    global p55
    global v46
    global p46
    global v53
    global p53
    if v55:
        p55 = s_55_54
        if ex6:
            v55 = False
            x55_3()
        else:
            q1.append(q1_55_3)
    if v46:
        p46 = s_46_54
        if sy6:
            v46 = False
            x46_0()
        else:
            q1.append(q1_46_0)
    if v53:
        p53 = s_53_54
        if wx6:
            v53 = False
            x53_1()
        else:
            q1.append(q1_53_1)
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
        p62 = s_62_54
        if ny6:
            v62 = False
            x62_2()
        else:
            q1.append(q1_62_2)
    if v55:
        p55 = s_55_54
        if ex6:
            v55 = False
            x55_3()
        else:
            q1.append(q1_55_3)
    if v46:
        p46 = s_46_54
        if sy6:
            v46 = False
            x46_0()
        else:
            q1.append(q1_46_0)
    if v53:
        p53 = s_53_54
        if wx6:
            v53 = False
            x53_1()
        else:
            q1.append(q1_53_1)
def e_55_1():
    global v63
    global p63
    if v63:
        p63 = s_63_55
        if ny6:
            v63 = False
            x63_2()
        else:
            q1.append(q1_63_2)
def e_55_4():
    global v47
    global p47
    if v47:
        p47 = s_47_55
        if sy6:
            v47 = False
            x47_0()
        else:
            q1.append(q1_47_0)
def e_55_5():
    global v63
    global p63
    global v47
    global p47
    if v63:
        p63 = s_63_55
        if ny6:
            v63 = False
            x63_2()
        else:
            q1.append(q1_63_2)
    if v47:
        p47 = s_47_55
        if sy6:
            v47 = False
            x47_0()
        else:
            q1.append(q1_47_0)
def e_55_8():
    global v54
    global p54
    if v54:
        p54 = s_54_55
        if wx7:
            v54 = False
            x54_1()
        else:
            q1.append(q1_54_1)
def e_55_9():
    global v63
    global p63
    global v54
    global p54
    if v63:
        p63 = s_63_55
        if ny6:
            v63 = False
            x63_2()
        else:
            q1.append(q1_63_2)
    if v54:
        p54 = s_54_55
        if wx7:
            v54 = False
            x54_1()
        else:
            q1.append(q1_54_1)
def e_55_12():
    global v47
    global p47
    global v54
    global p54
    if v47:
        p47 = s_47_55
        if sy6:
            v47 = False
            x47_0()
        else:
            q1.append(q1_47_0)
    if v54:
        p54 = s_54_55
        if wx7:
            v54 = False
            x54_1()
        else:
            q1.append(q1_54_1)
def e_55_13():
    global v63
    global p63
    global v47
    global p47
    global v54
    global p54
    if v63:
        p63 = s_63_55
        if ny6:
            v63 = False
            x63_2()
        else:
            q1.append(q1_63_2)
    if v47:
        p47 = s_47_55
        if sy6:
            v47 = False
            x47_0()
        else:
            q1.append(q1_47_0)
    if v54:
        p54 = s_54_55
        if wx7:
            v54 = False
            x54_1()
        else:
            q1.append(q1_54_1)
def e_56_2():
    global v57
    global p57
    if v57:
        p57 = s_57_56
        if ex0:
            v57 = False
            x57_3()
        else:
            q1.append(q1_57_3)
def e_56_4():
    global v48
    global p48
    if v48:
        p48 = s_48_56
        if sy7:
            v48 = False
            x48_0()
        else:
            q1.append(q1_48_0)
def e_56_6():
    global v57
    global p57
    global v48
    global p48
    if v57:
        p57 = s_57_56
        if ex0:
            v57 = False
            x57_3()
        else:
            q1.append(q1_57_3)
    if v48:
        p48 = s_48_56
        if sy7:
            v48 = False
            x48_0()
        else:
            q1.append(q1_48_0)
def e_57_2():
    global v58
    global p58
    if v58:
        p58 = s_58_57
        if ex1:
            v58 = False
            x58_3()
        else:
            q1.append(q1_58_3)
def e_57_4():
    global v49
    global p49
    if v49:
        p49 = s_49_57
        if sy7:
            v49 = False
            x49_0()
        else:
            q1.append(q1_49_0)
def e_57_6():
    global v58
    global p58
    global v49
    global p49
    if v58:
        p58 = s_58_57
        if ex1:
            v58 = False
            x58_3()
        else:
            q1.append(q1_58_3)
    if v49:
        p49 = s_49_57
        if sy7:
            v49 = False
            x49_0()
        else:
            q1.append(q1_49_0)
def e_57_8():
    global v56
    global p56
    if v56:
        p56 = s_56_57
        if wx1:
            v56 = False
            x56_1()
        else:
            q1.append(q1_56_1)
def e_57_10():
    global v58
    global p58
    global v56
    global p56
    if v58:
        p58 = s_58_57
        if ex1:
            v58 = False
            x58_3()
        else:
            q1.append(q1_58_3)
    if v56:
        p56 = s_56_57
        if wx1:
            v56 = False
            x56_1()
        else:
            q1.append(q1_56_1)
def e_57_12():
    global v49
    global p49
    global v56
    global p56
    if v49:
        p49 = s_49_57
        if sy7:
            v49 = False
            x49_0()
        else:
            q1.append(q1_49_0)
    if v56:
        p56 = s_56_57
        if wx1:
            v56 = False
            x56_1()
        else:
            q1.append(q1_56_1)
def e_57_14():
    global v58
    global p58
    global v49
    global p49
    global v56
    global p56
    if v58:
        p58 = s_58_57
        if ex1:
            v58 = False
            x58_3()
        else:
            q1.append(q1_58_3)
    if v49:
        p49 = s_49_57
        if sy7:
            v49 = False
            x49_0()
        else:
            q1.append(q1_49_0)
    if v56:
        p56 = s_56_57
        if wx1:
            v56 = False
            x56_1()
        else:
            q1.append(q1_56_1)
def e_58_2():
    global v59
    global p59
    if v59:
        p59 = s_59_58
        if ex2:
            v59 = False
            x59_3()
        else:
            q1.append(q1_59_3)
def e_58_4():
    global v50
    global p50
    if v50:
        p50 = s_50_58
        if sy7:
            v50 = False
            x50_0()
        else:
            q1.append(q1_50_0)
def e_58_6():
    global v59
    global p59
    global v50
    global p50
    if v59:
        p59 = s_59_58
        if ex2:
            v59 = False
            x59_3()
        else:
            q1.append(q1_59_3)
    if v50:
        p50 = s_50_58
        if sy7:
            v50 = False
            x50_0()
        else:
            q1.append(q1_50_0)
def e_58_8():
    global v57
    global p57
    if v57:
        p57 = s_57_58
        if wx2:
            v57 = False
            x57_1()
        else:
            q1.append(q1_57_1)
def e_58_10():
    global v59
    global p59
    global v57
    global p57
    if v59:
        p59 = s_59_58
        if ex2:
            v59 = False
            x59_3()
        else:
            q1.append(q1_59_3)
    if v57:
        p57 = s_57_58
        if wx2:
            v57 = False
            x57_1()
        else:
            q1.append(q1_57_1)
def e_58_12():
    global v50
    global p50
    global v57
    global p57
    if v50:
        p50 = s_50_58
        if sy7:
            v50 = False
            x50_0()
        else:
            q1.append(q1_50_0)
    if v57:
        p57 = s_57_58
        if wx2:
            v57 = False
            x57_1()
        else:
            q1.append(q1_57_1)
def e_58_14():
    global v59
    global p59
    global v50
    global p50
    global v57
    global p57
    if v59:
        p59 = s_59_58
        if ex2:
            v59 = False
            x59_3()
        else:
            q1.append(q1_59_3)
    if v50:
        p50 = s_50_58
        if sy7:
            v50 = False
            x50_0()
        else:
            q1.append(q1_50_0)
    if v57:
        p57 = s_57_58
        if wx2:
            v57 = False
            x57_1()
        else:
            q1.append(q1_57_1)
def e_59_2():
    global v60
    global p60
    if v60:
        p60 = s_60_59
        if ex3:
            v60 = False
            x60_3()
        else:
            q1.append(q1_60_3)
def e_59_4():
    global v51
    global p51
    if v51:
        p51 = s_51_59
        if sy7:
            v51 = False
            x51_0()
        else:
            q1.append(q1_51_0)
def e_59_6():
    global v60
    global p60
    global v51
    global p51
    if v60:
        p60 = s_60_59
        if ex3:
            v60 = False
            x60_3()
        else:
            q1.append(q1_60_3)
    if v51:
        p51 = s_51_59
        if sy7:
            v51 = False
            x51_0()
        else:
            q1.append(q1_51_0)
def e_59_8():
    global v58
    global p58
    if v58:
        p58 = s_58_59
        if wx3:
            v58 = False
            x58_1()
        else:
            q1.append(q1_58_1)
def e_59_10():
    global v60
    global p60
    global v58
    global p58
    if v60:
        p60 = s_60_59
        if ex3:
            v60 = False
            x60_3()
        else:
            q1.append(q1_60_3)
    if v58:
        p58 = s_58_59
        if wx3:
            v58 = False
            x58_1()
        else:
            q1.append(q1_58_1)
def e_59_12():
    global v51
    global p51
    global v58
    global p58
    if v51:
        p51 = s_51_59
        if sy7:
            v51 = False
            x51_0()
        else:
            q1.append(q1_51_0)
    if v58:
        p58 = s_58_59
        if wx3:
            v58 = False
            x58_1()
        else:
            q1.append(q1_58_1)
def e_59_14():
    global v60
    global p60
    global v51
    global p51
    global v58
    global p58
    if v60:
        p60 = s_60_59
        if ex3:
            v60 = False
            x60_3()
        else:
            q1.append(q1_60_3)
    if v51:
        p51 = s_51_59
        if sy7:
            v51 = False
            x51_0()
        else:
            q1.append(q1_51_0)
    if v58:
        p58 = s_58_59
        if wx3:
            v58 = False
            x58_1()
        else:
            q1.append(q1_58_1)
def e_60_2():
    global v61
    global p61
    if v61:
        p61 = s_61_60
        if ex4:
            v61 = False
            x61_3()
        else:
            q1.append(q1_61_3)
def e_60_4():
    global v52
    global p52
    if v52:
        p52 = s_52_60
        if sy7:
            v52 = False
            x52_0()
        else:
            q1.append(q1_52_0)
def e_60_6():
    global v61
    global p61
    global v52
    global p52
    if v61:
        p61 = s_61_60
        if ex4:
            v61 = False
            x61_3()
        else:
            q1.append(q1_61_3)
    if v52:
        p52 = s_52_60
        if sy7:
            v52 = False
            x52_0()
        else:
            q1.append(q1_52_0)
def e_60_8():
    global v59
    global p59
    if v59:
        p59 = s_59_60
        if wx4:
            v59 = False
            x59_1()
        else:
            q1.append(q1_59_1)
def e_60_10():
    global v61
    global p61
    global v59
    global p59
    if v61:
        p61 = s_61_60
        if ex4:
            v61 = False
            x61_3()
        else:
            q1.append(q1_61_3)
    if v59:
        p59 = s_59_60
        if wx4:
            v59 = False
            x59_1()
        else:
            q1.append(q1_59_1)
def e_60_12():
    global v52
    global p52
    global v59
    global p59
    if v52:
        p52 = s_52_60
        if sy7:
            v52 = False
            x52_0()
        else:
            q1.append(q1_52_0)
    if v59:
        p59 = s_59_60
        if wx4:
            v59 = False
            x59_1()
        else:
            q1.append(q1_59_1)
def e_60_14():
    global v61
    global p61
    global v52
    global p52
    global v59
    global p59
    if v61:
        p61 = s_61_60
        if ex4:
            v61 = False
            x61_3()
        else:
            q1.append(q1_61_3)
    if v52:
        p52 = s_52_60
        if sy7:
            v52 = False
            x52_0()
        else:
            q1.append(q1_52_0)
    if v59:
        p59 = s_59_60
        if wx4:
            v59 = False
            x59_1()
        else:
            q1.append(q1_59_1)
def e_61_2():
    global v62
    global p62
    if v62:
        p62 = s_62_61
        if ex5:
            v62 = False
            x62_3()
        else:
            q1.append(q1_62_3)
def e_61_4():
    global v53
    global p53
    if v53:
        p53 = s_53_61
        if sy7:
            v53 = False
            x53_0()
        else:
            q1.append(q1_53_0)
def e_61_6():
    global v62
    global p62
    global v53
    global p53
    if v62:
        p62 = s_62_61
        if ex5:
            v62 = False
            x62_3()
        else:
            q1.append(q1_62_3)
    if v53:
        p53 = s_53_61
        if sy7:
            v53 = False
            x53_0()
        else:
            q1.append(q1_53_0)
def e_61_8():
    global v60
    global p60
    if v60:
        p60 = s_60_61
        if wx5:
            v60 = False
            x60_1()
        else:
            q1.append(q1_60_1)
def e_61_10():
    global v62
    global p62
    global v60
    global p60
    if v62:
        p62 = s_62_61
        if ex5:
            v62 = False
            x62_3()
        else:
            q1.append(q1_62_3)
    if v60:
        p60 = s_60_61
        if wx5:
            v60 = False
            x60_1()
        else:
            q1.append(q1_60_1)
def e_61_12():
    global v53
    global p53
    global v60
    global p60
    if v53:
        p53 = s_53_61
        if sy7:
            v53 = False
            x53_0()
        else:
            q1.append(q1_53_0)
    if v60:
        p60 = s_60_61
        if wx5:
            v60 = False
            x60_1()
        else:
            q1.append(q1_60_1)
def e_61_14():
    global v62
    global p62
    global v53
    global p53
    global v60
    global p60
    if v62:
        p62 = s_62_61
        if ex5:
            v62 = False
            x62_3()
        else:
            q1.append(q1_62_3)
    if v53:
        p53 = s_53_61
        if sy7:
            v53 = False
            x53_0()
        else:
            q1.append(q1_53_0)
    if v60:
        p60 = s_60_61
        if wx5:
            v60 = False
            x60_1()
        else:
            q1.append(q1_60_1)
def e_62_2():
    global v63
    global p63
    if v63:
        p63 = s_63_62
        if ex6:
            v63 = False
            x63_3()
        else:
            q1.append(q1_63_3)
def e_62_4():
    global v54
    global p54
    if v54:
        p54 = s_54_62
        if sy7:
            v54 = False
            x54_0()
        else:
            q1.append(q1_54_0)
def e_62_6():
    global v63
    global p63
    global v54
    global p54
    if v63:
        p63 = s_63_62
        if ex6:
            v63 = False
            x63_3()
        else:
            q1.append(q1_63_3)
    if v54:
        p54 = s_54_62
        if sy7:
            v54 = False
            x54_0()
        else:
            q1.append(q1_54_0)
def e_62_8():
    global v61
    global p61
    if v61:
        p61 = s_61_62
        if wx6:
            v61 = False
            x61_1()
        else:
            q1.append(q1_61_1)
def e_62_10():
    global v63
    global p63
    global v61
    global p61
    if v63:
        p63 = s_63_62
        if ex6:
            v63 = False
            x63_3()
        else:
            q1.append(q1_63_3)
    if v61:
        p61 = s_61_62
        if wx6:
            v61 = False
            x61_1()
        else:
            q1.append(q1_61_1)
def e_62_12():
    global v54
    global p54
    global v61
    global p61
    if v54:
        p54 = s_54_62
        if sy7:
            v54 = False
            x54_0()
        else:
            q1.append(q1_54_0)
    if v61:
        p61 = s_61_62
        if wx6:
            v61 = False
            x61_1()
        else:
            q1.append(q1_61_1)
def e_62_14():
    global v63
    global p63
    global v54
    global p54
    global v61
    global p61
    if v63:
        p63 = s_63_62
        if ex6:
            v63 = False
            x63_3()
        else:
            q1.append(q1_63_3)
    if v54:
        p54 = s_54_62
        if sy7:
            v54 = False
            x54_0()
        else:
            q1.append(q1_54_0)
    if v61:
        p61 = s_61_62
        if wx6:
            v61 = False
            x61_1()
        else:
            q1.append(q1_61_1)
def e_63_4():
    global v55
    global p55
    if v55:
        p55 = s_55_63
        if sy7:
            v55 = False
            x55_0()
        else:
            q1.append(q1_55_0)
def e_63_8():
    global v62
    global p62
    if v62:
        p62 = s_62_63
        if wx7:
            v62 = False
            x62_1()
        else:
            q1.append(q1_62_1)
def e_63_12():
    global v55
    global p55
    global v62
    global p62
    if v55:
        p55 = s_55_63
        if sy7:
            v55 = False
            x55_0()
        else:
            q1.append(q1_55_0)
    if v62:
        p62 = s_62_63
        if wx7:
            v62 = False
            x62_1()
        else:
            q1.append(q1_62_1)

def up_0_0():
    global x0
    global d0
    d0 = False
    def x0():
        return
def up_0_1():
    global x0
    global d0
    global x0_0
    d0 = False
    def x0():
        e_0_1()
    def x0_0():
        return
def up_0_2():
    global x0
    global d0
    global x0_1
    d0 = False
    def x0():
        e_0_2()
    def x0_1():
        return
def up_0_3():
    global x0
    global d0
    global x0_0
    global x0_1
    d0 = True
    def x0():
        e_0_3()
    def x0_0():
        e_0_2()
    def x0_1():
        e_0_1()
def up_1_0():
    global x1
    global d1
    d1 = False
    def x1():
        return
def up_1_1():
    global x1
    global d1
    global x1_0
    d1 = False
    def x1():
        e_1_1()
    def x1_0():
        return
def up_1_2():
    global x1
    global d1
    global x1_1
    d1 = False
    def x1():
        e_1_2()
    def x1_1():
        return
def up_1_3():
    global x1
    global d1
    global x1_0
    global x1_1
    d1 = True
    def x1():
        e_1_3()
    def x1_0():
        e_1_2()
    def x1_1():
        e_1_1()
def up_1_8():
    global x1
    global d1
    global x1_3
    d1 = False
    def x1():
        e_1_8()
    def x1_3():
        return
def up_1_9():
    global x1
    global d1
    global x1_0
    global x1_3
    d1 = True
    def x1():
        e_1_9()
    def x1_0():
        e_1_8()
    def x1_3():
        e_1_1()
def up_1_10():
    global x1
    global d1
    global x1_1
    global x1_3
    d1 = True
    def x1():
        e_1_10()
    def x1_1():
        e_1_8()
    def x1_3():
        e_1_2()
def up_1_11():
    global x1
    global d1
    global x1_0
    global x1_1
    global x1_3
    d1 = True
    def x1():
        e_1_11()
    def x1_0():
        e_1_10()
    def x1_1():
        e_1_9()
    def x1_3():
        e_1_3()
def up_2_0():
    global x2
    global d2
    d2 = False
    def x2():
        return
def up_2_1():
    global x2
    global d2
    global x2_0
    d2 = False
    def x2():
        e_2_1()
    def x2_0():
        return
def up_2_2():
    global x2
    global d2
    global x2_1
    d2 = False
    def x2():
        e_2_2()
    def x2_1():
        return
def up_2_3():
    global x2
    global d2
    global x2_0
    global x2_1
    d2 = True
    def x2():
        e_2_3()
    def x2_0():
        e_2_2()
    def x2_1():
        e_2_1()
def up_2_8():
    global x2
    global d2
    global x2_3
    d2 = False
    def x2():
        e_2_8()
    def x2_3():
        return
def up_2_9():
    global x2
    global d2
    global x2_0
    global x2_3
    d2 = True
    def x2():
        e_2_9()
    def x2_0():
        e_2_8()
    def x2_3():
        e_2_1()
def up_2_10():
    global x2
    global d2
    global x2_1
    global x2_3
    d2 = True
    def x2():
        e_2_10()
    def x2_1():
        e_2_8()
    def x2_3():
        e_2_2()
def up_2_11():
    global x2
    global d2
    global x2_0
    global x2_1
    global x2_3
    d2 = True
    def x2():
        e_2_11()
    def x2_0():
        e_2_10()
    def x2_1():
        e_2_9()
    def x2_3():
        e_2_3()
def up_3_0():
    global x3
    global d3
    d3 = False
    def x3():
        return
def up_3_1():
    global x3
    global d3
    global x3_0
    d3 = False
    def x3():
        e_3_1()
    def x3_0():
        return
def up_3_2():
    global x3
    global d3
    global x3_1
    d3 = False
    def x3():
        e_3_2()
    def x3_1():
        return
def up_3_3():
    global x3
    global d3
    global x3_0
    global x3_1
    d3 = True
    def x3():
        e_3_3()
    def x3_0():
        e_3_2()
    def x3_1():
        e_3_1()
def up_3_8():
    global x3
    global d3
    global x3_3
    d3 = False
    def x3():
        e_3_8()
    def x3_3():
        return
def up_3_9():
    global x3
    global d3
    global x3_0
    global x3_3
    d3 = True
    def x3():
        e_3_9()
    def x3_0():
        e_3_8()
    def x3_3():
        e_3_1()
def up_3_10():
    global x3
    global d3
    global x3_1
    global x3_3
    d3 = True
    def x3():
        e_3_10()
    def x3_1():
        e_3_8()
    def x3_3():
        e_3_2()
def up_3_11():
    global x3
    global d3
    global x3_0
    global x3_1
    global x3_3
    d3 = True
    def x3():
        e_3_11()
    def x3_0():
        e_3_10()
    def x3_1():
        e_3_9()
    def x3_3():
        e_3_3()
def up_4_0():
    global x4
    global d4
    d4 = False
    def x4():
        return
def up_4_1():
    global x4
    global d4
    global x4_0
    d4 = False
    def x4():
        e_4_1()
    def x4_0():
        return
def up_4_2():
    global x4
    global d4
    global x4_1
    d4 = False
    def x4():
        e_4_2()
    def x4_1():
        return
def up_4_3():
    global x4
    global d4
    global x4_0
    global x4_1
    d4 = True
    def x4():
        e_4_3()
    def x4_0():
        e_4_2()
    def x4_1():
        e_4_1()
def up_4_8():
    global x4
    global d4
    global x4_3
    d4 = False
    def x4():
        e_4_8()
    def x4_3():
        return
def up_4_9():
    global x4
    global d4
    global x4_0
    global x4_3
    d4 = True
    def x4():
        e_4_9()
    def x4_0():
        e_4_8()
    def x4_3():
        e_4_1()
def up_4_10():
    global x4
    global d4
    global x4_1
    global x4_3
    d4 = True
    def x4():
        e_4_10()
    def x4_1():
        e_4_8()
    def x4_3():
        e_4_2()
def up_4_11():
    global x4
    global d4
    global x4_0
    global x4_1
    global x4_3
    d4 = True
    def x4():
        e_4_11()
    def x4_0():
        e_4_10()
    def x4_1():
        e_4_9()
    def x4_3():
        e_4_3()
def up_5_0():
    global x5
    global d5
    d5 = False
    def x5():
        return
def up_5_1():
    global x5
    global d5
    global x5_0
    d5 = False
    def x5():
        e_5_1()
    def x5_0():
        return
def up_5_2():
    global x5
    global d5
    global x5_1
    d5 = False
    def x5():
        e_5_2()
    def x5_1():
        return
def up_5_3():
    global x5
    global d5
    global x5_0
    global x5_1
    d5 = True
    def x5():
        e_5_3()
    def x5_0():
        e_5_2()
    def x5_1():
        e_5_1()
def up_5_8():
    global x5
    global d5
    global x5_3
    d5 = False
    def x5():
        e_5_8()
    def x5_3():
        return
def up_5_9():
    global x5
    global d5
    global x5_0
    global x5_3
    d5 = True
    def x5():
        e_5_9()
    def x5_0():
        e_5_8()
    def x5_3():
        e_5_1()
def up_5_10():
    global x5
    global d5
    global x5_1
    global x5_3
    d5 = True
    def x5():
        e_5_10()
    def x5_1():
        e_5_8()
    def x5_3():
        e_5_2()
def up_5_11():
    global x5
    global d5
    global x5_0
    global x5_1
    global x5_3
    d5 = True
    def x5():
        e_5_11()
    def x5_0():
        e_5_10()
    def x5_1():
        e_5_9()
    def x5_3():
        e_5_3()
def up_6_0():
    global x6
    global d6
    d6 = False
    def x6():
        return
def up_6_1():
    global x6
    global d6
    global x6_0
    d6 = False
    def x6():
        e_6_1()
    def x6_0():
        return
def up_6_2():
    global x6
    global d6
    global x6_1
    d6 = False
    def x6():
        e_6_2()
    def x6_1():
        return
def up_6_3():
    global x6
    global d6
    global x6_0
    global x6_1
    d6 = True
    def x6():
        e_6_3()
    def x6_0():
        e_6_2()
    def x6_1():
        e_6_1()
def up_6_8():
    global x6
    global d6
    global x6_3
    d6 = False
    def x6():
        e_6_8()
    def x6_3():
        return
def up_6_9():
    global x6
    global d6
    global x6_0
    global x6_3
    d6 = True
    def x6():
        e_6_9()
    def x6_0():
        e_6_8()
    def x6_3():
        e_6_1()
def up_6_10():
    global x6
    global d6
    global x6_1
    global x6_3
    d6 = True
    def x6():
        e_6_10()
    def x6_1():
        e_6_8()
    def x6_3():
        e_6_2()
def up_6_11():
    global x6
    global d6
    global x6_0
    global x6_1
    global x6_3
    d6 = True
    def x6():
        e_6_11()
    def x6_0():
        e_6_10()
    def x6_1():
        e_6_9()
    def x6_3():
        e_6_3()
def up_7_0():
    global x7
    global d7
    d7 = False
    def x7():
        return
def up_7_1():
    global x7
    global d7
    global x7_0
    d7 = False
    def x7():
        e_7_1()
    def x7_0():
        return
def up_7_8():
    global x7
    global d7
    global x7_3
    d7 = False
    def x7():
        e_7_8()
    def x7_3():
        return
def up_7_9():
    global x7
    global d7
    global x7_0
    global x7_3
    d7 = True
    def x7():
        e_7_9()
    def x7_0():
        e_7_8()
    def x7_3():
        e_7_1()
def up_8_0():
    global x8
    global d8
    d8 = False
    def x8():
        return
def up_8_1():
    global x8
    global d8
    global x8_0
    d8 = False
    def x8():
        e_8_1()
    def x8_0():
        return
def up_8_2():
    global x8
    global d8
    global x8_1
    d8 = False
    def x8():
        e_8_2()
    def x8_1():
        return
def up_8_3():
    global x8
    global d8
    global x8_0
    global x8_1
    d8 = True
    def x8():
        e_8_3()
    def x8_0():
        e_8_2()
    def x8_1():
        e_8_1()
def up_8_4():
    global x8
    global d8
    global x8_2
    d8 = False
    def x8():
        e_8_4()
    def x8_2():
        return
def up_8_5():
    global x8
    global d8
    global x8_0
    global x8_2
    d8 = True
    def x8():
        e_8_5()
    def x8_0():
        e_8_4()
    def x8_2():
        e_8_1()
def up_8_6():
    global x8
    global d8
    global x8_1
    global x8_2
    d8 = True
    def x8():
        e_8_6()
    def x8_1():
        e_8_4()
    def x8_2():
        e_8_2()
def up_8_7():
    global x8
    global d8
    global x8_0
    global x8_1
    global x8_2
    d8 = True
    def x8():
        e_8_7()
    def x8_0():
        e_8_6()
    def x8_1():
        e_8_5()
    def x8_2():
        e_8_3()
def up_9_0():
    global x9
    global d9
    d9 = False
    def x9():
        return
def up_9_1():
    global x9
    global d9
    global x9_0
    d9 = False
    def x9():
        e_9_1()
    def x9_0():
        return
def up_9_2():
    global x9
    global d9
    global x9_1
    d9 = False
    def x9():
        e_9_2()
    def x9_1():
        return
def up_9_3():
    global x9
    global d9
    global x9_0
    global x9_1
    d9 = True
    def x9():
        e_9_3()
    def x9_0():
        e_9_2()
    def x9_1():
        e_9_1()
def up_9_4():
    global x9
    global d9
    global x9_2
    d9 = False
    def x9():
        e_9_4()
    def x9_2():
        return
def up_9_5():
    global x9
    global d9
    global x9_0
    global x9_2
    d9 = True
    def x9():
        e_9_5()
    def x9_0():
        e_9_4()
    def x9_2():
        e_9_1()
def up_9_6():
    global x9
    global d9
    global x9_1
    global x9_2
    d9 = True
    def x9():
        e_9_6()
    def x9_1():
        e_9_4()
    def x9_2():
        e_9_2()
def up_9_7():
    global x9
    global d9
    global x9_0
    global x9_1
    global x9_2
    d9 = True
    def x9():
        e_9_7()
    def x9_0():
        e_9_6()
    def x9_1():
        e_9_5()
    def x9_2():
        e_9_3()
def up_9_8():
    global x9
    global d9
    global x9_3
    d9 = False
    def x9():
        e_9_8()
    def x9_3():
        return
def up_9_9():
    global x9
    global d9
    global x9_0
    global x9_3
    d9 = True
    def x9():
        e_9_9()
    def x9_0():
        e_9_8()
    def x9_3():
        e_9_1()
def up_9_10():
    global x9
    global d9
    global x9_1
    global x9_3
    d9 = True
    def x9():
        e_9_10()
    def x9_1():
        e_9_8()
    def x9_3():
        e_9_2()
def up_9_11():
    global x9
    global d9
    global x9_0
    global x9_1
    global x9_3
    d9 = True
    def x9():
        e_9_11()
    def x9_0():
        e_9_10()
    def x9_1():
        e_9_9()
    def x9_3():
        e_9_3()
def up_9_12():
    global x9
    global d9
    global x9_2
    global x9_3
    d9 = True
    def x9():
        e_9_12()
    def x9_2():
        e_9_8()
    def x9_3():
        e_9_4()
def up_9_13():
    global x9
    global d9
    global x9_0
    global x9_2
    global x9_3
    d9 = True
    def x9():
        e_9_13()
    def x9_0():
        e_9_12()
    def x9_2():
        e_9_9()
    def x9_3():
        e_9_5()
def up_9_14():
    global x9
    global d9
    global x9_1
    global x9_2
    global x9_3
    d9 = True
    def x9():
        e_9_14()
    def x9_1():
        e_9_12()
    def x9_2():
        e_9_10()
    def x9_3():
        e_9_6()
def up_9_15():
    global x9
    global d9
    global x9_0
    global x9_1
    global x9_2
    global x9_3
    d9 = True
    def x9():
        e_9_15()
    def x9_0():
        e_9_14()
    def x9_1():
        e_9_13()
    def x9_2():
        e_9_11()
    def x9_3():
        e_9_7()
def up_10_0():
    global x10
    global d10
    d10 = False
    def x10():
        return
def up_10_1():
    global x10
    global d10
    global x10_0
    d10 = False
    def x10():
        e_10_1()
    def x10_0():
        return
def up_10_2():
    global x10
    global d10
    global x10_1
    d10 = False
    def x10():
        e_10_2()
    def x10_1():
        return
def up_10_3():
    global x10
    global d10
    global x10_0
    global x10_1
    d10 = True
    def x10():
        e_10_3()
    def x10_0():
        e_10_2()
    def x10_1():
        e_10_1()
def up_10_4():
    global x10
    global d10
    global x10_2
    d10 = False
    def x10():
        e_10_4()
    def x10_2():
        return
def up_10_5():
    global x10
    global d10
    global x10_0
    global x10_2
    d10 = True
    def x10():
        e_10_5()
    def x10_0():
        e_10_4()
    def x10_2():
        e_10_1()
def up_10_6():
    global x10
    global d10
    global x10_1
    global x10_2
    d10 = True
    def x10():
        e_10_6()
    def x10_1():
        e_10_4()
    def x10_2():
        e_10_2()
def up_10_7():
    global x10
    global d10
    global x10_0
    global x10_1
    global x10_2
    d10 = True
    def x10():
        e_10_7()
    def x10_0():
        e_10_6()
    def x10_1():
        e_10_5()
    def x10_2():
        e_10_3()
def up_10_8():
    global x10
    global d10
    global x10_3
    d10 = False
    def x10():
        e_10_8()
    def x10_3():
        return
def up_10_9():
    global x10
    global d10
    global x10_0
    global x10_3
    d10 = True
    def x10():
        e_10_9()
    def x10_0():
        e_10_8()
    def x10_3():
        e_10_1()
def up_10_10():
    global x10
    global d10
    global x10_1
    global x10_3
    d10 = True
    def x10():
        e_10_10()
    def x10_1():
        e_10_8()
    def x10_3():
        e_10_2()
def up_10_11():
    global x10
    global d10
    global x10_0
    global x10_1
    global x10_3
    d10 = True
    def x10():
        e_10_11()
    def x10_0():
        e_10_10()
    def x10_1():
        e_10_9()
    def x10_3():
        e_10_3()
def up_10_12():
    global x10
    global d10
    global x10_2
    global x10_3
    d10 = True
    def x10():
        e_10_12()
    def x10_2():
        e_10_8()
    def x10_3():
        e_10_4()
def up_10_13():
    global x10
    global d10
    global x10_0
    global x10_2
    global x10_3
    d10 = True
    def x10():
        e_10_13()
    def x10_0():
        e_10_12()
    def x10_2():
        e_10_9()
    def x10_3():
        e_10_5()
def up_10_14():
    global x10
    global d10
    global x10_1
    global x10_2
    global x10_3
    d10 = True
    def x10():
        e_10_14()
    def x10_1():
        e_10_12()
    def x10_2():
        e_10_10()
    def x10_3():
        e_10_6()
def up_10_15():
    global x10
    global d10
    global x10_0
    global x10_1
    global x10_2
    global x10_3
    d10 = True
    def x10():
        e_10_15()
    def x10_0():
        e_10_14()
    def x10_1():
        e_10_13()
    def x10_2():
        e_10_11()
    def x10_3():
        e_10_7()
def up_11_0():
    global x11
    global d11
    d11 = False
    def x11():
        return
def up_11_1():
    global x11
    global d11
    global x11_0
    d11 = False
    def x11():
        e_11_1()
    def x11_0():
        return
def up_11_2():
    global x11
    global d11
    global x11_1
    d11 = False
    def x11():
        e_11_2()
    def x11_1():
        return
def up_11_3():
    global x11
    global d11
    global x11_0
    global x11_1
    d11 = True
    def x11():
        e_11_3()
    def x11_0():
        e_11_2()
    def x11_1():
        e_11_1()
def up_11_4():
    global x11
    global d11
    global x11_2
    d11 = False
    def x11():
        e_11_4()
    def x11_2():
        return
def up_11_5():
    global x11
    global d11
    global x11_0
    global x11_2
    d11 = True
    def x11():
        e_11_5()
    def x11_0():
        e_11_4()
    def x11_2():
        e_11_1()
def up_11_6():
    global x11
    global d11
    global x11_1
    global x11_2
    d11 = True
    def x11():
        e_11_6()
    def x11_1():
        e_11_4()
    def x11_2():
        e_11_2()
def up_11_7():
    global x11
    global d11
    global x11_0
    global x11_1
    global x11_2
    d11 = True
    def x11():
        e_11_7()
    def x11_0():
        e_11_6()
    def x11_1():
        e_11_5()
    def x11_2():
        e_11_3()
def up_11_8():
    global x11
    global d11
    global x11_3
    d11 = False
    def x11():
        e_11_8()
    def x11_3():
        return
def up_11_9():
    global x11
    global d11
    global x11_0
    global x11_3
    d11 = True
    def x11():
        e_11_9()
    def x11_0():
        e_11_8()
    def x11_3():
        e_11_1()
def up_11_10():
    global x11
    global d11
    global x11_1
    global x11_3
    d11 = True
    def x11():
        e_11_10()
    def x11_1():
        e_11_8()
    def x11_3():
        e_11_2()
def up_11_11():
    global x11
    global d11
    global x11_0
    global x11_1
    global x11_3
    d11 = True
    def x11():
        e_11_11()
    def x11_0():
        e_11_10()
    def x11_1():
        e_11_9()
    def x11_3():
        e_11_3()
def up_11_12():
    global x11
    global d11
    global x11_2
    global x11_3
    d11 = True
    def x11():
        e_11_12()
    def x11_2():
        e_11_8()
    def x11_3():
        e_11_4()
def up_11_13():
    global x11
    global d11
    global x11_0
    global x11_2
    global x11_3
    d11 = True
    def x11():
        e_11_13()
    def x11_0():
        e_11_12()
    def x11_2():
        e_11_9()
    def x11_3():
        e_11_5()
def up_11_14():
    global x11
    global d11
    global x11_1
    global x11_2
    global x11_3
    d11 = True
    def x11():
        e_11_14()
    def x11_1():
        e_11_12()
    def x11_2():
        e_11_10()
    def x11_3():
        e_11_6()
def up_11_15():
    global x11
    global d11
    global x11_0
    global x11_1
    global x11_2
    global x11_3
    d11 = True
    def x11():
        e_11_15()
    def x11_0():
        e_11_14()
    def x11_1():
        e_11_13()
    def x11_2():
        e_11_11()
    def x11_3():
        e_11_7()
def up_12_0():
    global x12
    global d12
    d12 = False
    def x12():
        return
def up_12_1():
    global x12
    global d12
    global x12_0
    d12 = False
    def x12():
        e_12_1()
    def x12_0():
        return
def up_12_2():
    global x12
    global d12
    global x12_1
    d12 = False
    def x12():
        e_12_2()
    def x12_1():
        return
def up_12_3():
    global x12
    global d12
    global x12_0
    global x12_1
    d12 = True
    def x12():
        e_12_3()
    def x12_0():
        e_12_2()
    def x12_1():
        e_12_1()
def up_12_4():
    global x12
    global d12
    global x12_2
    d12 = False
    def x12():
        e_12_4()
    def x12_2():
        return
def up_12_5():
    global x12
    global d12
    global x12_0
    global x12_2
    d12 = True
    def x12():
        e_12_5()
    def x12_0():
        e_12_4()
    def x12_2():
        e_12_1()
def up_12_6():
    global x12
    global d12
    global x12_1
    global x12_2
    d12 = True
    def x12():
        e_12_6()
    def x12_1():
        e_12_4()
    def x12_2():
        e_12_2()
def up_12_7():
    global x12
    global d12
    global x12_0
    global x12_1
    global x12_2
    d12 = True
    def x12():
        e_12_7()
    def x12_0():
        e_12_6()
    def x12_1():
        e_12_5()
    def x12_2():
        e_12_3()
def up_12_8():
    global x12
    global d12
    global x12_3
    d12 = False
    def x12():
        e_12_8()
    def x12_3():
        return
def up_12_9():
    global x12
    global d12
    global x12_0
    global x12_3
    d12 = True
    def x12():
        e_12_9()
    def x12_0():
        e_12_8()
    def x12_3():
        e_12_1()
def up_12_10():
    global x12
    global d12
    global x12_1
    global x12_3
    d12 = True
    def x12():
        e_12_10()
    def x12_1():
        e_12_8()
    def x12_3():
        e_12_2()
def up_12_11():
    global x12
    global d12
    global x12_0
    global x12_1
    global x12_3
    d12 = True
    def x12():
        e_12_11()
    def x12_0():
        e_12_10()
    def x12_1():
        e_12_9()
    def x12_3():
        e_12_3()
def up_12_12():
    global x12
    global d12
    global x12_2
    global x12_3
    d12 = True
    def x12():
        e_12_12()
    def x12_2():
        e_12_8()
    def x12_3():
        e_12_4()
def up_12_13():
    global x12
    global d12
    global x12_0
    global x12_2
    global x12_3
    d12 = True
    def x12():
        e_12_13()
    def x12_0():
        e_12_12()
    def x12_2():
        e_12_9()
    def x12_3():
        e_12_5()
def up_12_14():
    global x12
    global d12
    global x12_1
    global x12_2
    global x12_3
    d12 = True
    def x12():
        e_12_14()
    def x12_1():
        e_12_12()
    def x12_2():
        e_12_10()
    def x12_3():
        e_12_6()
def up_12_15():
    global x12
    global d12
    global x12_0
    global x12_1
    global x12_2
    global x12_3
    d12 = True
    def x12():
        e_12_15()
    def x12_0():
        e_12_14()
    def x12_1():
        e_12_13()
    def x12_2():
        e_12_11()
    def x12_3():
        e_12_7()
def up_13_0():
    global x13
    global d13
    d13 = False
    def x13():
        return
def up_13_1():
    global x13
    global d13
    global x13_0
    d13 = False
    def x13():
        e_13_1()
    def x13_0():
        return
def up_13_2():
    global x13
    global d13
    global x13_1
    d13 = False
    def x13():
        e_13_2()
    def x13_1():
        return
def up_13_3():
    global x13
    global d13
    global x13_0
    global x13_1
    d13 = True
    def x13():
        e_13_3()
    def x13_0():
        e_13_2()
    def x13_1():
        e_13_1()
def up_13_4():
    global x13
    global d13
    global x13_2
    d13 = False
    def x13():
        e_13_4()
    def x13_2():
        return
def up_13_5():
    global x13
    global d13
    global x13_0
    global x13_2
    d13 = True
    def x13():
        e_13_5()
    def x13_0():
        e_13_4()
    def x13_2():
        e_13_1()
def up_13_6():
    global x13
    global d13
    global x13_1
    global x13_2
    d13 = True
    def x13():
        e_13_6()
    def x13_1():
        e_13_4()
    def x13_2():
        e_13_2()
def up_13_7():
    global x13
    global d13
    global x13_0
    global x13_1
    global x13_2
    d13 = True
    def x13():
        e_13_7()
    def x13_0():
        e_13_6()
    def x13_1():
        e_13_5()
    def x13_2():
        e_13_3()
def up_13_8():
    global x13
    global d13
    global x13_3
    d13 = False
    def x13():
        e_13_8()
    def x13_3():
        return
def up_13_9():
    global x13
    global d13
    global x13_0
    global x13_3
    d13 = True
    def x13():
        e_13_9()
    def x13_0():
        e_13_8()
    def x13_3():
        e_13_1()
def up_13_10():
    global x13
    global d13
    global x13_1
    global x13_3
    d13 = True
    def x13():
        e_13_10()
    def x13_1():
        e_13_8()
    def x13_3():
        e_13_2()
def up_13_11():
    global x13
    global d13
    global x13_0
    global x13_1
    global x13_3
    d13 = True
    def x13():
        e_13_11()
    def x13_0():
        e_13_10()
    def x13_1():
        e_13_9()
    def x13_3():
        e_13_3()
def up_13_12():
    global x13
    global d13
    global x13_2
    global x13_3
    d13 = True
    def x13():
        e_13_12()
    def x13_2():
        e_13_8()
    def x13_3():
        e_13_4()
def up_13_13():
    global x13
    global d13
    global x13_0
    global x13_2
    global x13_3
    d13 = True
    def x13():
        e_13_13()
    def x13_0():
        e_13_12()
    def x13_2():
        e_13_9()
    def x13_3():
        e_13_5()
def up_13_14():
    global x13
    global d13
    global x13_1
    global x13_2
    global x13_3
    d13 = True
    def x13():
        e_13_14()
    def x13_1():
        e_13_12()
    def x13_2():
        e_13_10()
    def x13_3():
        e_13_6()
def up_13_15():
    global x13
    global d13
    global x13_0
    global x13_1
    global x13_2
    global x13_3
    d13 = True
    def x13():
        e_13_15()
    def x13_0():
        e_13_14()
    def x13_1():
        e_13_13()
    def x13_2():
        e_13_11()
    def x13_3():
        e_13_7()
def up_14_0():
    global x14
    global d14
    d14 = False
    def x14():
        return
def up_14_1():
    global x14
    global d14
    global x14_0
    d14 = False
    def x14():
        e_14_1()
    def x14_0():
        return
def up_14_2():
    global x14
    global d14
    global x14_1
    d14 = False
    def x14():
        e_14_2()
    def x14_1():
        return
def up_14_3():
    global x14
    global d14
    global x14_0
    global x14_1
    d14 = True
    def x14():
        e_14_3()
    def x14_0():
        e_14_2()
    def x14_1():
        e_14_1()
def up_14_4():
    global x14
    global d14
    global x14_2
    d14 = False
    def x14():
        e_14_4()
    def x14_2():
        return
def up_14_5():
    global x14
    global d14
    global x14_0
    global x14_2
    d14 = True
    def x14():
        e_14_5()
    def x14_0():
        e_14_4()
    def x14_2():
        e_14_1()
def up_14_6():
    global x14
    global d14
    global x14_1
    global x14_2
    d14 = True
    def x14():
        e_14_6()
    def x14_1():
        e_14_4()
    def x14_2():
        e_14_2()
def up_14_7():
    global x14
    global d14
    global x14_0
    global x14_1
    global x14_2
    d14 = True
    def x14():
        e_14_7()
    def x14_0():
        e_14_6()
    def x14_1():
        e_14_5()
    def x14_2():
        e_14_3()
def up_14_8():
    global x14
    global d14
    global x14_3
    d14 = False
    def x14():
        e_14_8()
    def x14_3():
        return
def up_14_9():
    global x14
    global d14
    global x14_0
    global x14_3
    d14 = True
    def x14():
        e_14_9()
    def x14_0():
        e_14_8()
    def x14_3():
        e_14_1()
def up_14_10():
    global x14
    global d14
    global x14_1
    global x14_3
    d14 = True
    def x14():
        e_14_10()
    def x14_1():
        e_14_8()
    def x14_3():
        e_14_2()
def up_14_11():
    global x14
    global d14
    global x14_0
    global x14_1
    global x14_3
    d14 = True
    def x14():
        e_14_11()
    def x14_0():
        e_14_10()
    def x14_1():
        e_14_9()
    def x14_3():
        e_14_3()
def up_14_12():
    global x14
    global d14
    global x14_2
    global x14_3
    d14 = True
    def x14():
        e_14_12()
    def x14_2():
        e_14_8()
    def x14_3():
        e_14_4()
def up_14_13():
    global x14
    global d14
    global x14_0
    global x14_2
    global x14_3
    d14 = True
    def x14():
        e_14_13()
    def x14_0():
        e_14_12()
    def x14_2():
        e_14_9()
    def x14_3():
        e_14_5()
def up_14_14():
    global x14
    global d14
    global x14_1
    global x14_2
    global x14_3
    d14 = True
    def x14():
        e_14_14()
    def x14_1():
        e_14_12()
    def x14_2():
        e_14_10()
    def x14_3():
        e_14_6()
def up_14_15():
    global x14
    global d14
    global x14_0
    global x14_1
    global x14_2
    global x14_3
    d14 = True
    def x14():
        e_14_15()
    def x14_0():
        e_14_14()
    def x14_1():
        e_14_13()
    def x14_2():
        e_14_11()
    def x14_3():
        e_14_7()
def up_15_0():
    global x15
    global d15
    d15 = False
    def x15():
        return
def up_15_1():
    global x15
    global d15
    global x15_0
    d15 = False
    def x15():
        e_15_1()
    def x15_0():
        return
def up_15_4():
    global x15
    global d15
    global x15_2
    d15 = False
    def x15():
        e_15_4()
    def x15_2():
        return
def up_15_5():
    global x15
    global d15
    global x15_0
    global x15_2
    d15 = True
    def x15():
        e_15_5()
    def x15_0():
        e_15_4()
    def x15_2():
        e_15_1()
def up_15_8():
    global x15
    global d15
    global x15_3
    d15 = False
    def x15():
        e_15_8()
    def x15_3():
        return
def up_15_9():
    global x15
    global d15
    global x15_0
    global x15_3
    d15 = True
    def x15():
        e_15_9()
    def x15_0():
        e_15_8()
    def x15_3():
        e_15_1()
def up_15_12():
    global x15
    global d15
    global x15_2
    global x15_3
    d15 = True
    def x15():
        e_15_12()
    def x15_2():
        e_15_8()
    def x15_3():
        e_15_4()
def up_15_13():
    global x15
    global d15
    global x15_0
    global x15_2
    global x15_3
    d15 = True
    def x15():
        e_15_13()
    def x15_0():
        e_15_12()
    def x15_2():
        e_15_9()
    def x15_3():
        e_15_5()
def up_16_0():
    global x16
    global d16
    d16 = False
    def x16():
        return
def up_16_1():
    global x16
    global d16
    global x16_0
    d16 = False
    def x16():
        e_16_1()
    def x16_0():
        return
def up_16_2():
    global x16
    global d16
    global x16_1
    d16 = False
    def x16():
        e_16_2()
    def x16_1():
        return
def up_16_3():
    global x16
    global d16
    global x16_0
    global x16_1
    d16 = True
    def x16():
        e_16_3()
    def x16_0():
        e_16_2()
    def x16_1():
        e_16_1()
def up_16_4():
    global x16
    global d16
    global x16_2
    d16 = False
    def x16():
        e_16_4()
    def x16_2():
        return
def up_16_5():
    global x16
    global d16
    global x16_0
    global x16_2
    d16 = True
    def x16():
        e_16_5()
    def x16_0():
        e_16_4()
    def x16_2():
        e_16_1()
def up_16_6():
    global x16
    global d16
    global x16_1
    global x16_2
    d16 = True
    def x16():
        e_16_6()
    def x16_1():
        e_16_4()
    def x16_2():
        e_16_2()
def up_16_7():
    global x16
    global d16
    global x16_0
    global x16_1
    global x16_2
    d16 = True
    def x16():
        e_16_7()
    def x16_0():
        e_16_6()
    def x16_1():
        e_16_5()
    def x16_2():
        e_16_3()
def up_17_0():
    global x17
    global d17
    d17 = False
    def x17():
        return
def up_17_1():
    global x17
    global d17
    global x17_0
    d17 = False
    def x17():
        e_17_1()
    def x17_0():
        return
def up_17_2():
    global x17
    global d17
    global x17_1
    d17 = False
    def x17():
        e_17_2()
    def x17_1():
        return
def up_17_3():
    global x17
    global d17
    global x17_0
    global x17_1
    d17 = True
    def x17():
        e_17_3()
    def x17_0():
        e_17_2()
    def x17_1():
        e_17_1()
def up_17_4():
    global x17
    global d17
    global x17_2
    d17 = False
    def x17():
        e_17_4()
    def x17_2():
        return
def up_17_5():
    global x17
    global d17
    global x17_0
    global x17_2
    d17 = True
    def x17():
        e_17_5()
    def x17_0():
        e_17_4()
    def x17_2():
        e_17_1()
def up_17_6():
    global x17
    global d17
    global x17_1
    global x17_2
    d17 = True
    def x17():
        e_17_6()
    def x17_1():
        e_17_4()
    def x17_2():
        e_17_2()
def up_17_7():
    global x17
    global d17
    global x17_0
    global x17_1
    global x17_2
    d17 = True
    def x17():
        e_17_7()
    def x17_0():
        e_17_6()
    def x17_1():
        e_17_5()
    def x17_2():
        e_17_3()
def up_17_8():
    global x17
    global d17
    global x17_3
    d17 = False
    def x17():
        e_17_8()
    def x17_3():
        return
def up_17_9():
    global x17
    global d17
    global x17_0
    global x17_3
    d17 = True
    def x17():
        e_17_9()
    def x17_0():
        e_17_8()
    def x17_3():
        e_17_1()
def up_17_10():
    global x17
    global d17
    global x17_1
    global x17_3
    d17 = True
    def x17():
        e_17_10()
    def x17_1():
        e_17_8()
    def x17_3():
        e_17_2()
def up_17_11():
    global x17
    global d17
    global x17_0
    global x17_1
    global x17_3
    d17 = True
    def x17():
        e_17_11()
    def x17_0():
        e_17_10()
    def x17_1():
        e_17_9()
    def x17_3():
        e_17_3()
def up_17_12():
    global x17
    global d17
    global x17_2
    global x17_3
    d17 = True
    def x17():
        e_17_12()
    def x17_2():
        e_17_8()
    def x17_3():
        e_17_4()
def up_17_13():
    global x17
    global d17
    global x17_0
    global x17_2
    global x17_3
    d17 = True
    def x17():
        e_17_13()
    def x17_0():
        e_17_12()
    def x17_2():
        e_17_9()
    def x17_3():
        e_17_5()
def up_17_14():
    global x17
    global d17
    global x17_1
    global x17_2
    global x17_3
    d17 = True
    def x17():
        e_17_14()
    def x17_1():
        e_17_12()
    def x17_2():
        e_17_10()
    def x17_3():
        e_17_6()
def up_17_15():
    global x17
    global d17
    global x17_0
    global x17_1
    global x17_2
    global x17_3
    d17 = True
    def x17():
        e_17_15()
    def x17_0():
        e_17_14()
    def x17_1():
        e_17_13()
    def x17_2():
        e_17_11()
    def x17_3():
        e_17_7()
def up_18_0():
    global x18
    global d18
    d18 = False
    def x18():
        return
def up_18_1():
    global x18
    global d18
    global x18_0
    d18 = False
    def x18():
        e_18_1()
    def x18_0():
        return
def up_18_2():
    global x18
    global d18
    global x18_1
    d18 = False
    def x18():
        e_18_2()
    def x18_1():
        return
def up_18_3():
    global x18
    global d18
    global x18_0
    global x18_1
    d18 = True
    def x18():
        e_18_3()
    def x18_0():
        e_18_2()
    def x18_1():
        e_18_1()
def up_18_4():
    global x18
    global d18
    global x18_2
    d18 = False
    def x18():
        e_18_4()
    def x18_2():
        return
def up_18_5():
    global x18
    global d18
    global x18_0
    global x18_2
    d18 = True
    def x18():
        e_18_5()
    def x18_0():
        e_18_4()
    def x18_2():
        e_18_1()
def up_18_6():
    global x18
    global d18
    global x18_1
    global x18_2
    d18 = True
    def x18():
        e_18_6()
    def x18_1():
        e_18_4()
    def x18_2():
        e_18_2()
def up_18_7():
    global x18
    global d18
    global x18_0
    global x18_1
    global x18_2
    d18 = True
    def x18():
        e_18_7()
    def x18_0():
        e_18_6()
    def x18_1():
        e_18_5()
    def x18_2():
        e_18_3()
def up_18_8():
    global x18
    global d18
    global x18_3
    d18 = False
    def x18():
        e_18_8()
    def x18_3():
        return
def up_18_9():
    global x18
    global d18
    global x18_0
    global x18_3
    d18 = True
    def x18():
        e_18_9()
    def x18_0():
        e_18_8()
    def x18_3():
        e_18_1()
def up_18_10():
    global x18
    global d18
    global x18_1
    global x18_3
    d18 = True
    def x18():
        e_18_10()
    def x18_1():
        e_18_8()
    def x18_3():
        e_18_2()
def up_18_11():
    global x18
    global d18
    global x18_0
    global x18_1
    global x18_3
    d18 = True
    def x18():
        e_18_11()
    def x18_0():
        e_18_10()
    def x18_1():
        e_18_9()
    def x18_3():
        e_18_3()
def up_18_12():
    global x18
    global d18
    global x18_2
    global x18_3
    d18 = True
    def x18():
        e_18_12()
    def x18_2():
        e_18_8()
    def x18_3():
        e_18_4()
def up_18_13():
    global x18
    global d18
    global x18_0
    global x18_2
    global x18_3
    d18 = True
    def x18():
        e_18_13()
    def x18_0():
        e_18_12()
    def x18_2():
        e_18_9()
    def x18_3():
        e_18_5()
def up_18_14():
    global x18
    global d18
    global x18_1
    global x18_2
    global x18_3
    d18 = True
    def x18():
        e_18_14()
    def x18_1():
        e_18_12()
    def x18_2():
        e_18_10()
    def x18_3():
        e_18_6()
def up_18_15():
    global x18
    global d18
    global x18_0
    global x18_1
    global x18_2
    global x18_3
    d18 = True
    def x18():
        e_18_15()
    def x18_0():
        e_18_14()
    def x18_1():
        e_18_13()
    def x18_2():
        e_18_11()
    def x18_3():
        e_18_7()
def up_19_0():
    global x19
    global d19
    d19 = False
    def x19():
        return
def up_19_1():
    global x19
    global d19
    global x19_0
    d19 = False
    def x19():
        e_19_1()
    def x19_0():
        return
def up_19_2():
    global x19
    global d19
    global x19_1
    d19 = False
    def x19():
        e_19_2()
    def x19_1():
        return
def up_19_3():
    global x19
    global d19
    global x19_0
    global x19_1
    d19 = True
    def x19():
        e_19_3()
    def x19_0():
        e_19_2()
    def x19_1():
        e_19_1()
def up_19_4():
    global x19
    global d19
    global x19_2
    d19 = False
    def x19():
        e_19_4()
    def x19_2():
        return
def up_19_5():
    global x19
    global d19
    global x19_0
    global x19_2
    d19 = True
    def x19():
        e_19_5()
    def x19_0():
        e_19_4()
    def x19_2():
        e_19_1()
def up_19_6():
    global x19
    global d19
    global x19_1
    global x19_2
    d19 = True
    def x19():
        e_19_6()
    def x19_1():
        e_19_4()
    def x19_2():
        e_19_2()
def up_19_7():
    global x19
    global d19
    global x19_0
    global x19_1
    global x19_2
    d19 = True
    def x19():
        e_19_7()
    def x19_0():
        e_19_6()
    def x19_1():
        e_19_5()
    def x19_2():
        e_19_3()
def up_19_8():
    global x19
    global d19
    global x19_3
    d19 = False
    def x19():
        e_19_8()
    def x19_3():
        return
def up_19_9():
    global x19
    global d19
    global x19_0
    global x19_3
    d19 = True
    def x19():
        e_19_9()
    def x19_0():
        e_19_8()
    def x19_3():
        e_19_1()
def up_19_10():
    global x19
    global d19
    global x19_1
    global x19_3
    d19 = True
    def x19():
        e_19_10()
    def x19_1():
        e_19_8()
    def x19_3():
        e_19_2()
def up_19_11():
    global x19
    global d19
    global x19_0
    global x19_1
    global x19_3
    d19 = True
    def x19():
        e_19_11()
    def x19_0():
        e_19_10()
    def x19_1():
        e_19_9()
    def x19_3():
        e_19_3()
def up_19_12():
    global x19
    global d19
    global x19_2
    global x19_3
    d19 = True
    def x19():
        e_19_12()
    def x19_2():
        e_19_8()
    def x19_3():
        e_19_4()
def up_19_13():
    global x19
    global d19
    global x19_0
    global x19_2
    global x19_3
    d19 = True
    def x19():
        e_19_13()
    def x19_0():
        e_19_12()
    def x19_2():
        e_19_9()
    def x19_3():
        e_19_5()
def up_19_14():
    global x19
    global d19
    global x19_1
    global x19_2
    global x19_3
    d19 = True
    def x19():
        e_19_14()
    def x19_1():
        e_19_12()
    def x19_2():
        e_19_10()
    def x19_3():
        e_19_6()
def up_19_15():
    global x19
    global d19
    global x19_0
    global x19_1
    global x19_2
    global x19_3
    d19 = True
    def x19():
        e_19_15()
    def x19_0():
        e_19_14()
    def x19_1():
        e_19_13()
    def x19_2():
        e_19_11()
    def x19_3():
        e_19_7()
def up_20_0():
    global x20
    global d20
    d20 = False
    def x20():
        return
def up_20_1():
    global x20
    global d20
    global x20_0
    d20 = False
    def x20():
        e_20_1()
    def x20_0():
        return
def up_20_2():
    global x20
    global d20
    global x20_1
    d20 = False
    def x20():
        e_20_2()
    def x20_1():
        return
def up_20_3():
    global x20
    global d20
    global x20_0
    global x20_1
    d20 = True
    def x20():
        e_20_3()
    def x20_0():
        e_20_2()
    def x20_1():
        e_20_1()
def up_20_4():
    global x20
    global d20
    global x20_2
    d20 = False
    def x20():
        e_20_4()
    def x20_2():
        return
def up_20_5():
    global x20
    global d20
    global x20_0
    global x20_2
    d20 = True
    def x20():
        e_20_5()
    def x20_0():
        e_20_4()
    def x20_2():
        e_20_1()
def up_20_6():
    global x20
    global d20
    global x20_1
    global x20_2
    d20 = True
    def x20():
        e_20_6()
    def x20_1():
        e_20_4()
    def x20_2():
        e_20_2()
def up_20_7():
    global x20
    global d20
    global x20_0
    global x20_1
    global x20_2
    d20 = True
    def x20():
        e_20_7()
    def x20_0():
        e_20_6()
    def x20_1():
        e_20_5()
    def x20_2():
        e_20_3()
def up_20_8():
    global x20
    global d20
    global x20_3
    d20 = False
    def x20():
        e_20_8()
    def x20_3():
        return
def up_20_9():
    global x20
    global d20
    global x20_0
    global x20_3
    d20 = True
    def x20():
        e_20_9()
    def x20_0():
        e_20_8()
    def x20_3():
        e_20_1()
def up_20_10():
    global x20
    global d20
    global x20_1
    global x20_3
    d20 = True
    def x20():
        e_20_10()
    def x20_1():
        e_20_8()
    def x20_3():
        e_20_2()
def up_20_11():
    global x20
    global d20
    global x20_0
    global x20_1
    global x20_3
    d20 = True
    def x20():
        e_20_11()
    def x20_0():
        e_20_10()
    def x20_1():
        e_20_9()
    def x20_3():
        e_20_3()
def up_20_12():
    global x20
    global d20
    global x20_2
    global x20_3
    d20 = True
    def x20():
        e_20_12()
    def x20_2():
        e_20_8()
    def x20_3():
        e_20_4()
def up_20_13():
    global x20
    global d20
    global x20_0
    global x20_2
    global x20_3
    d20 = True
    def x20():
        e_20_13()
    def x20_0():
        e_20_12()
    def x20_2():
        e_20_9()
    def x20_3():
        e_20_5()
def up_20_14():
    global x20
    global d20
    global x20_1
    global x20_2
    global x20_3
    d20 = True
    def x20():
        e_20_14()
    def x20_1():
        e_20_12()
    def x20_2():
        e_20_10()
    def x20_3():
        e_20_6()
def up_20_15():
    global x20
    global d20
    global x20_0
    global x20_1
    global x20_2
    global x20_3
    d20 = True
    def x20():
        e_20_15()
    def x20_0():
        e_20_14()
    def x20_1():
        e_20_13()
    def x20_2():
        e_20_11()
    def x20_3():
        e_20_7()
def up_21_0():
    global x21
    global d21
    d21 = False
    def x21():
        return
def up_21_1():
    global x21
    global d21
    global x21_0
    d21 = False
    def x21():
        e_21_1()
    def x21_0():
        return
def up_21_2():
    global x21
    global d21
    global x21_1
    d21 = False
    def x21():
        e_21_2()
    def x21_1():
        return
def up_21_3():
    global x21
    global d21
    global x21_0
    global x21_1
    d21 = True
    def x21():
        e_21_3()
    def x21_0():
        e_21_2()
    def x21_1():
        e_21_1()
def up_21_4():
    global x21
    global d21
    global x21_2
    d21 = False
    def x21():
        e_21_4()
    def x21_2():
        return
def up_21_5():
    global x21
    global d21
    global x21_0
    global x21_2
    d21 = True
    def x21():
        e_21_5()
    def x21_0():
        e_21_4()
    def x21_2():
        e_21_1()
def up_21_6():
    global x21
    global d21
    global x21_1
    global x21_2
    d21 = True
    def x21():
        e_21_6()
    def x21_1():
        e_21_4()
    def x21_2():
        e_21_2()
def up_21_7():
    global x21
    global d21
    global x21_0
    global x21_1
    global x21_2
    d21 = True
    def x21():
        e_21_7()
    def x21_0():
        e_21_6()
    def x21_1():
        e_21_5()
    def x21_2():
        e_21_3()
def up_21_8():
    global x21
    global d21
    global x21_3
    d21 = False
    def x21():
        e_21_8()
    def x21_3():
        return
def up_21_9():
    global x21
    global d21
    global x21_0
    global x21_3
    d21 = True
    def x21():
        e_21_9()
    def x21_0():
        e_21_8()
    def x21_3():
        e_21_1()
def up_21_10():
    global x21
    global d21
    global x21_1
    global x21_3
    d21 = True
    def x21():
        e_21_10()
    def x21_1():
        e_21_8()
    def x21_3():
        e_21_2()
def up_21_11():
    global x21
    global d21
    global x21_0
    global x21_1
    global x21_3
    d21 = True
    def x21():
        e_21_11()
    def x21_0():
        e_21_10()
    def x21_1():
        e_21_9()
    def x21_3():
        e_21_3()
def up_21_12():
    global x21
    global d21
    global x21_2
    global x21_3
    d21 = True
    def x21():
        e_21_12()
    def x21_2():
        e_21_8()
    def x21_3():
        e_21_4()
def up_21_13():
    global x21
    global d21
    global x21_0
    global x21_2
    global x21_3
    d21 = True
    def x21():
        e_21_13()
    def x21_0():
        e_21_12()
    def x21_2():
        e_21_9()
    def x21_3():
        e_21_5()
def up_21_14():
    global x21
    global d21
    global x21_1
    global x21_2
    global x21_3
    d21 = True
    def x21():
        e_21_14()
    def x21_1():
        e_21_12()
    def x21_2():
        e_21_10()
    def x21_3():
        e_21_6()
def up_21_15():
    global x21
    global d21
    global x21_0
    global x21_1
    global x21_2
    global x21_3
    d21 = True
    def x21():
        e_21_15()
    def x21_0():
        e_21_14()
    def x21_1():
        e_21_13()
    def x21_2():
        e_21_11()
    def x21_3():
        e_21_7()
def up_22_0():
    global x22
    global d22
    d22 = False
    def x22():
        return
def up_22_1():
    global x22
    global d22
    global x22_0
    d22 = False
    def x22():
        e_22_1()
    def x22_0():
        return
def up_22_2():
    global x22
    global d22
    global x22_1
    d22 = False
    def x22():
        e_22_2()
    def x22_1():
        return
def up_22_3():
    global x22
    global d22
    global x22_0
    global x22_1
    d22 = True
    def x22():
        e_22_3()
    def x22_0():
        e_22_2()
    def x22_1():
        e_22_1()
def up_22_4():
    global x22
    global d22
    global x22_2
    d22 = False
    def x22():
        e_22_4()
    def x22_2():
        return
def up_22_5():
    global x22
    global d22
    global x22_0
    global x22_2
    d22 = True
    def x22():
        e_22_5()
    def x22_0():
        e_22_4()
    def x22_2():
        e_22_1()
def up_22_6():
    global x22
    global d22
    global x22_1
    global x22_2
    d22 = True
    def x22():
        e_22_6()
    def x22_1():
        e_22_4()
    def x22_2():
        e_22_2()
def up_22_7():
    global x22
    global d22
    global x22_0
    global x22_1
    global x22_2
    d22 = True
    def x22():
        e_22_7()
    def x22_0():
        e_22_6()
    def x22_1():
        e_22_5()
    def x22_2():
        e_22_3()
def up_22_8():
    global x22
    global d22
    global x22_3
    d22 = False
    def x22():
        e_22_8()
    def x22_3():
        return
def up_22_9():
    global x22
    global d22
    global x22_0
    global x22_3
    d22 = True
    def x22():
        e_22_9()
    def x22_0():
        e_22_8()
    def x22_3():
        e_22_1()
def up_22_10():
    global x22
    global d22
    global x22_1
    global x22_3
    d22 = True
    def x22():
        e_22_10()
    def x22_1():
        e_22_8()
    def x22_3():
        e_22_2()
def up_22_11():
    global x22
    global d22
    global x22_0
    global x22_1
    global x22_3
    d22 = True
    def x22():
        e_22_11()
    def x22_0():
        e_22_10()
    def x22_1():
        e_22_9()
    def x22_3():
        e_22_3()
def up_22_12():
    global x22
    global d22
    global x22_2
    global x22_3
    d22 = True
    def x22():
        e_22_12()
    def x22_2():
        e_22_8()
    def x22_3():
        e_22_4()
def up_22_13():
    global x22
    global d22
    global x22_0
    global x22_2
    global x22_3
    d22 = True
    def x22():
        e_22_13()
    def x22_0():
        e_22_12()
    def x22_2():
        e_22_9()
    def x22_3():
        e_22_5()
def up_22_14():
    global x22
    global d22
    global x22_1
    global x22_2
    global x22_3
    d22 = True
    def x22():
        e_22_14()
    def x22_1():
        e_22_12()
    def x22_2():
        e_22_10()
    def x22_3():
        e_22_6()
def up_22_15():
    global x22
    global d22
    global x22_0
    global x22_1
    global x22_2
    global x22_3
    d22 = True
    def x22():
        e_22_15()
    def x22_0():
        e_22_14()
    def x22_1():
        e_22_13()
    def x22_2():
        e_22_11()
    def x22_3():
        e_22_7()
def up_23_0():
    global x23
    global d23
    d23 = False
    def x23():
        return
def up_23_1():
    global x23
    global d23
    global x23_0
    d23 = False
    def x23():
        e_23_1()
    def x23_0():
        return
def up_23_4():
    global x23
    global d23
    global x23_2
    d23 = False
    def x23():
        e_23_4()
    def x23_2():
        return
def up_23_5():
    global x23
    global d23
    global x23_0
    global x23_2
    d23 = True
    def x23():
        e_23_5()
    def x23_0():
        e_23_4()
    def x23_2():
        e_23_1()
def up_23_8():
    global x23
    global d23
    global x23_3
    d23 = False
    def x23():
        e_23_8()
    def x23_3():
        return
def up_23_9():
    global x23
    global d23
    global x23_0
    global x23_3
    d23 = True
    def x23():
        e_23_9()
    def x23_0():
        e_23_8()
    def x23_3():
        e_23_1()
def up_23_12():
    global x23
    global d23
    global x23_2
    global x23_3
    d23 = True
    def x23():
        e_23_12()
    def x23_2():
        e_23_8()
    def x23_3():
        e_23_4()
def up_23_13():
    global x23
    global d23
    global x23_0
    global x23_2
    global x23_3
    d23 = True
    def x23():
        e_23_13()
    def x23_0():
        e_23_12()
    def x23_2():
        e_23_9()
    def x23_3():
        e_23_5()
def up_24_0():
    global x24
    global d24
    d24 = False
    def x24():
        return
def up_24_1():
    global x24
    global d24
    global x24_0
    d24 = False
    def x24():
        e_24_1()
    def x24_0():
        return
def up_24_2():
    global x24
    global d24
    global x24_1
    d24 = False
    def x24():
        e_24_2()
    def x24_1():
        return
def up_24_3():
    global x24
    global d24
    global x24_0
    global x24_1
    d24 = True
    def x24():
        e_24_3()
    def x24_0():
        e_24_2()
    def x24_1():
        e_24_1()
def up_24_4():
    global x24
    global d24
    global x24_2
    d24 = False
    def x24():
        e_24_4()
    def x24_2():
        return
def up_24_5():
    global x24
    global d24
    global x24_0
    global x24_2
    d24 = True
    def x24():
        e_24_5()
    def x24_0():
        e_24_4()
    def x24_2():
        e_24_1()
def up_24_6():
    global x24
    global d24
    global x24_1
    global x24_2
    d24 = True
    def x24():
        e_24_6()
    def x24_1():
        e_24_4()
    def x24_2():
        e_24_2()
def up_24_7():
    global x24
    global d24
    global x24_0
    global x24_1
    global x24_2
    d24 = True
    def x24():
        e_24_7()
    def x24_0():
        e_24_6()
    def x24_1():
        e_24_5()
    def x24_2():
        e_24_3()
def up_25_0():
    global x25
    global d25
    d25 = False
    def x25():
        return
def up_25_1():
    global x25
    global d25
    global x25_0
    d25 = False
    def x25():
        e_25_1()
    def x25_0():
        return
def up_25_2():
    global x25
    global d25
    global x25_1
    d25 = False
    def x25():
        e_25_2()
    def x25_1():
        return
def up_25_3():
    global x25
    global d25
    global x25_0
    global x25_1
    d25 = True
    def x25():
        e_25_3()
    def x25_0():
        e_25_2()
    def x25_1():
        e_25_1()
def up_25_4():
    global x25
    global d25
    global x25_2
    d25 = False
    def x25():
        e_25_4()
    def x25_2():
        return
def up_25_5():
    global x25
    global d25
    global x25_0
    global x25_2
    d25 = True
    def x25():
        e_25_5()
    def x25_0():
        e_25_4()
    def x25_2():
        e_25_1()
def up_25_6():
    global x25
    global d25
    global x25_1
    global x25_2
    d25 = True
    def x25():
        e_25_6()
    def x25_1():
        e_25_4()
    def x25_2():
        e_25_2()
def up_25_7():
    global x25
    global d25
    global x25_0
    global x25_1
    global x25_2
    d25 = True
    def x25():
        e_25_7()
    def x25_0():
        e_25_6()
    def x25_1():
        e_25_5()
    def x25_2():
        e_25_3()
def up_25_8():
    global x25
    global d25
    global x25_3
    d25 = False
    def x25():
        e_25_8()
    def x25_3():
        return
def up_25_9():
    global x25
    global d25
    global x25_0
    global x25_3
    d25 = True
    def x25():
        e_25_9()
    def x25_0():
        e_25_8()
    def x25_3():
        e_25_1()
def up_25_10():
    global x25
    global d25
    global x25_1
    global x25_3
    d25 = True
    def x25():
        e_25_10()
    def x25_1():
        e_25_8()
    def x25_3():
        e_25_2()
def up_25_11():
    global x25
    global d25
    global x25_0
    global x25_1
    global x25_3
    d25 = True
    def x25():
        e_25_11()
    def x25_0():
        e_25_10()
    def x25_1():
        e_25_9()
    def x25_3():
        e_25_3()
def up_25_12():
    global x25
    global d25
    global x25_2
    global x25_3
    d25 = True
    def x25():
        e_25_12()
    def x25_2():
        e_25_8()
    def x25_3():
        e_25_4()
def up_25_13():
    global x25
    global d25
    global x25_0
    global x25_2
    global x25_3
    d25 = True
    def x25():
        e_25_13()
    def x25_0():
        e_25_12()
    def x25_2():
        e_25_9()
    def x25_3():
        e_25_5()
def up_25_14():
    global x25
    global d25
    global x25_1
    global x25_2
    global x25_3
    d25 = True
    def x25():
        e_25_14()
    def x25_1():
        e_25_12()
    def x25_2():
        e_25_10()
    def x25_3():
        e_25_6()
def up_25_15():
    global x25
    global d25
    global x25_0
    global x25_1
    global x25_2
    global x25_3
    d25 = True
    def x25():
        e_25_15()
    def x25_0():
        e_25_14()
    def x25_1():
        e_25_13()
    def x25_2():
        e_25_11()
    def x25_3():
        e_25_7()
def up_26_0():
    global x26
    global d26
    d26 = False
    def x26():
        return
def up_26_1():
    global x26
    global d26
    global x26_0
    d26 = False
    def x26():
        e_26_1()
    def x26_0():
        return
def up_26_2():
    global x26
    global d26
    global x26_1
    d26 = False
    def x26():
        e_26_2()
    def x26_1():
        return
def up_26_3():
    global x26
    global d26
    global x26_0
    global x26_1
    d26 = True
    def x26():
        e_26_3()
    def x26_0():
        e_26_2()
    def x26_1():
        e_26_1()
def up_26_4():
    global x26
    global d26
    global x26_2
    d26 = False
    def x26():
        e_26_4()
    def x26_2():
        return
def up_26_5():
    global x26
    global d26
    global x26_0
    global x26_2
    d26 = True
    def x26():
        e_26_5()
    def x26_0():
        e_26_4()
    def x26_2():
        e_26_1()
def up_26_6():
    global x26
    global d26
    global x26_1
    global x26_2
    d26 = True
    def x26():
        e_26_6()
    def x26_1():
        e_26_4()
    def x26_2():
        e_26_2()
def up_26_7():
    global x26
    global d26
    global x26_0
    global x26_1
    global x26_2
    d26 = True
    def x26():
        e_26_7()
    def x26_0():
        e_26_6()
    def x26_1():
        e_26_5()
    def x26_2():
        e_26_3()
def up_26_8():
    global x26
    global d26
    global x26_3
    d26 = False
    def x26():
        e_26_8()
    def x26_3():
        return
def up_26_9():
    global x26
    global d26
    global x26_0
    global x26_3
    d26 = True
    def x26():
        e_26_9()
    def x26_0():
        e_26_8()
    def x26_3():
        e_26_1()
def up_26_10():
    global x26
    global d26
    global x26_1
    global x26_3
    d26 = True
    def x26():
        e_26_10()
    def x26_1():
        e_26_8()
    def x26_3():
        e_26_2()
def up_26_11():
    global x26
    global d26
    global x26_0
    global x26_1
    global x26_3
    d26 = True
    def x26():
        e_26_11()
    def x26_0():
        e_26_10()
    def x26_1():
        e_26_9()
    def x26_3():
        e_26_3()
def up_26_12():
    global x26
    global d26
    global x26_2
    global x26_3
    d26 = True
    def x26():
        e_26_12()
    def x26_2():
        e_26_8()
    def x26_3():
        e_26_4()
def up_26_13():
    global x26
    global d26
    global x26_0
    global x26_2
    global x26_3
    d26 = True
    def x26():
        e_26_13()
    def x26_0():
        e_26_12()
    def x26_2():
        e_26_9()
    def x26_3():
        e_26_5()
def up_26_14():
    global x26
    global d26
    global x26_1
    global x26_2
    global x26_3
    d26 = True
    def x26():
        e_26_14()
    def x26_1():
        e_26_12()
    def x26_2():
        e_26_10()
    def x26_3():
        e_26_6()
def up_26_15():
    global x26
    global d26
    global x26_0
    global x26_1
    global x26_2
    global x26_3
    d26 = True
    def x26():
        e_26_15()
    def x26_0():
        e_26_14()
    def x26_1():
        e_26_13()
    def x26_2():
        e_26_11()
    def x26_3():
        e_26_7()
def up_27_0():
    global x27
    global d27
    d27 = False
    def x27():
        return
def up_27_1():
    global x27
    global d27
    global x27_0
    d27 = False
    def x27():
        e_27_1()
    def x27_0():
        return
def up_27_2():
    global x27
    global d27
    global x27_1
    d27 = False
    def x27():
        e_27_2()
    def x27_1():
        return
def up_27_3():
    global x27
    global d27
    global x27_0
    global x27_1
    d27 = True
    def x27():
        e_27_3()
    def x27_0():
        e_27_2()
    def x27_1():
        e_27_1()
def up_27_4():
    global x27
    global d27
    global x27_2
    d27 = False
    def x27():
        e_27_4()
    def x27_2():
        return
def up_27_5():
    global x27
    global d27
    global x27_0
    global x27_2
    d27 = True
    def x27():
        e_27_5()
    def x27_0():
        e_27_4()
    def x27_2():
        e_27_1()
def up_27_6():
    global x27
    global d27
    global x27_1
    global x27_2
    d27 = True
    def x27():
        e_27_6()
    def x27_1():
        e_27_4()
    def x27_2():
        e_27_2()
def up_27_7():
    global x27
    global d27
    global x27_0
    global x27_1
    global x27_2
    d27 = True
    def x27():
        e_27_7()
    def x27_0():
        e_27_6()
    def x27_1():
        e_27_5()
    def x27_2():
        e_27_3()
def up_27_8():
    global x27
    global d27
    global x27_3
    d27 = False
    def x27():
        e_27_8()
    def x27_3():
        return
def up_27_9():
    global x27
    global d27
    global x27_0
    global x27_3
    d27 = True
    def x27():
        e_27_9()
    def x27_0():
        e_27_8()
    def x27_3():
        e_27_1()
def up_27_10():
    global x27
    global d27
    global x27_1
    global x27_3
    d27 = True
    def x27():
        e_27_10()
    def x27_1():
        e_27_8()
    def x27_3():
        e_27_2()
def up_27_11():
    global x27
    global d27
    global x27_0
    global x27_1
    global x27_3
    d27 = True
    def x27():
        e_27_11()
    def x27_0():
        e_27_10()
    def x27_1():
        e_27_9()
    def x27_3():
        e_27_3()
def up_27_12():
    global x27
    global d27
    global x27_2
    global x27_3
    d27 = True
    def x27():
        e_27_12()
    def x27_2():
        e_27_8()
    def x27_3():
        e_27_4()
def up_27_13():
    global x27
    global d27
    global x27_0
    global x27_2
    global x27_3
    d27 = True
    def x27():
        e_27_13()
    def x27_0():
        e_27_12()
    def x27_2():
        e_27_9()
    def x27_3():
        e_27_5()
def up_27_14():
    global x27
    global d27
    global x27_1
    global x27_2
    global x27_3
    d27 = True
    def x27():
        e_27_14()
    def x27_1():
        e_27_12()
    def x27_2():
        e_27_10()
    def x27_3():
        e_27_6()
def up_27_15():
    global x27
    global d27
    global x27_0
    global x27_1
    global x27_2
    global x27_3
    d27 = True
    def x27():
        e_27_15()
    def x27_0():
        e_27_14()
    def x27_1():
        e_27_13()
    def x27_2():
        e_27_11()
    def x27_3():
        e_27_7()
def up_28_0():
    global x28
    global d28
    d28 = False
    def x28():
        return
def up_28_1():
    global x28
    global d28
    global x28_0
    d28 = False
    def x28():
        e_28_1()
    def x28_0():
        return
def up_28_2():
    global x28
    global d28
    global x28_1
    d28 = False
    def x28():
        e_28_2()
    def x28_1():
        return
def up_28_3():
    global x28
    global d28
    global x28_0
    global x28_1
    d28 = True
    def x28():
        e_28_3()
    def x28_0():
        e_28_2()
    def x28_1():
        e_28_1()
def up_28_4():
    global x28
    global d28
    global x28_2
    d28 = False
    def x28():
        e_28_4()
    def x28_2():
        return
def up_28_5():
    global x28
    global d28
    global x28_0
    global x28_2
    d28 = True
    def x28():
        e_28_5()
    def x28_0():
        e_28_4()
    def x28_2():
        e_28_1()
def up_28_6():
    global x28
    global d28
    global x28_1
    global x28_2
    d28 = True
    def x28():
        e_28_6()
    def x28_1():
        e_28_4()
    def x28_2():
        e_28_2()
def up_28_7():
    global x28
    global d28
    global x28_0
    global x28_1
    global x28_2
    d28 = True
    def x28():
        e_28_7()
    def x28_0():
        e_28_6()
    def x28_1():
        e_28_5()
    def x28_2():
        e_28_3()
def up_28_8():
    global x28
    global d28
    global x28_3
    d28 = False
    def x28():
        e_28_8()
    def x28_3():
        return
def up_28_9():
    global x28
    global d28
    global x28_0
    global x28_3
    d28 = True
    def x28():
        e_28_9()
    def x28_0():
        e_28_8()
    def x28_3():
        e_28_1()
def up_28_10():
    global x28
    global d28
    global x28_1
    global x28_3
    d28 = True
    def x28():
        e_28_10()
    def x28_1():
        e_28_8()
    def x28_3():
        e_28_2()
def up_28_11():
    global x28
    global d28
    global x28_0
    global x28_1
    global x28_3
    d28 = True
    def x28():
        e_28_11()
    def x28_0():
        e_28_10()
    def x28_1():
        e_28_9()
    def x28_3():
        e_28_3()
def up_28_12():
    global x28
    global d28
    global x28_2
    global x28_3
    d28 = True
    def x28():
        e_28_12()
    def x28_2():
        e_28_8()
    def x28_3():
        e_28_4()
def up_28_13():
    global x28
    global d28
    global x28_0
    global x28_2
    global x28_3
    d28 = True
    def x28():
        e_28_13()
    def x28_0():
        e_28_12()
    def x28_2():
        e_28_9()
    def x28_3():
        e_28_5()
def up_28_14():
    global x28
    global d28
    global x28_1
    global x28_2
    global x28_3
    d28 = True
    def x28():
        e_28_14()
    def x28_1():
        e_28_12()
    def x28_2():
        e_28_10()
    def x28_3():
        e_28_6()
def up_28_15():
    global x28
    global d28
    global x28_0
    global x28_1
    global x28_2
    global x28_3
    d28 = True
    def x28():
        e_28_15()
    def x28_0():
        e_28_14()
    def x28_1():
        e_28_13()
    def x28_2():
        e_28_11()
    def x28_3():
        e_28_7()
def up_29_0():
    global x29
    global d29
    d29 = False
    def x29():
        return
def up_29_1():
    global x29
    global d29
    global x29_0
    d29 = False
    def x29():
        e_29_1()
    def x29_0():
        return
def up_29_2():
    global x29
    global d29
    global x29_1
    d29 = False
    def x29():
        e_29_2()
    def x29_1():
        return
def up_29_3():
    global x29
    global d29
    global x29_0
    global x29_1
    d29 = True
    def x29():
        e_29_3()
    def x29_0():
        e_29_2()
    def x29_1():
        e_29_1()
def up_29_4():
    global x29
    global d29
    global x29_2
    d29 = False
    def x29():
        e_29_4()
    def x29_2():
        return
def up_29_5():
    global x29
    global d29
    global x29_0
    global x29_2
    d29 = True
    def x29():
        e_29_5()
    def x29_0():
        e_29_4()
    def x29_2():
        e_29_1()
def up_29_6():
    global x29
    global d29
    global x29_1
    global x29_2
    d29 = True
    def x29():
        e_29_6()
    def x29_1():
        e_29_4()
    def x29_2():
        e_29_2()
def up_29_7():
    global x29
    global d29
    global x29_0
    global x29_1
    global x29_2
    d29 = True
    def x29():
        e_29_7()
    def x29_0():
        e_29_6()
    def x29_1():
        e_29_5()
    def x29_2():
        e_29_3()
def up_29_8():
    global x29
    global d29
    global x29_3
    d29 = False
    def x29():
        e_29_8()
    def x29_3():
        return
def up_29_9():
    global x29
    global d29
    global x29_0
    global x29_3
    d29 = True
    def x29():
        e_29_9()
    def x29_0():
        e_29_8()
    def x29_3():
        e_29_1()
def up_29_10():
    global x29
    global d29
    global x29_1
    global x29_3
    d29 = True
    def x29():
        e_29_10()
    def x29_1():
        e_29_8()
    def x29_3():
        e_29_2()
def up_29_11():
    global x29
    global d29
    global x29_0
    global x29_1
    global x29_3
    d29 = True
    def x29():
        e_29_11()
    def x29_0():
        e_29_10()
    def x29_1():
        e_29_9()
    def x29_3():
        e_29_3()
def up_29_12():
    global x29
    global d29
    global x29_2
    global x29_3
    d29 = True
    def x29():
        e_29_12()
    def x29_2():
        e_29_8()
    def x29_3():
        e_29_4()
def up_29_13():
    global x29
    global d29
    global x29_0
    global x29_2
    global x29_3
    d29 = True
    def x29():
        e_29_13()
    def x29_0():
        e_29_12()
    def x29_2():
        e_29_9()
    def x29_3():
        e_29_5()
def up_29_14():
    global x29
    global d29
    global x29_1
    global x29_2
    global x29_3
    d29 = True
    def x29():
        e_29_14()
    def x29_1():
        e_29_12()
    def x29_2():
        e_29_10()
    def x29_3():
        e_29_6()
def up_29_15():
    global x29
    global d29
    global x29_0
    global x29_1
    global x29_2
    global x29_3
    d29 = True
    def x29():
        e_29_15()
    def x29_0():
        e_29_14()
    def x29_1():
        e_29_13()
    def x29_2():
        e_29_11()
    def x29_3():
        e_29_7()
def up_30_0():
    global x30
    global d30
    d30 = False
    def x30():
        return
def up_30_1():
    global x30
    global d30
    global x30_0
    d30 = False
    def x30():
        e_30_1()
    def x30_0():
        return
def up_30_2():
    global x30
    global d30
    global x30_1
    d30 = False
    def x30():
        e_30_2()
    def x30_1():
        return
def up_30_3():
    global x30
    global d30
    global x30_0
    global x30_1
    d30 = True
    def x30():
        e_30_3()
    def x30_0():
        e_30_2()
    def x30_1():
        e_30_1()
def up_30_4():
    global x30
    global d30
    global x30_2
    d30 = False
    def x30():
        e_30_4()
    def x30_2():
        return
def up_30_5():
    global x30
    global d30
    global x30_0
    global x30_2
    d30 = True
    def x30():
        e_30_5()
    def x30_0():
        e_30_4()
    def x30_2():
        e_30_1()
def up_30_6():
    global x30
    global d30
    global x30_1
    global x30_2
    d30 = True
    def x30():
        e_30_6()
    def x30_1():
        e_30_4()
    def x30_2():
        e_30_2()
def up_30_7():
    global x30
    global d30
    global x30_0
    global x30_1
    global x30_2
    d30 = True
    def x30():
        e_30_7()
    def x30_0():
        e_30_6()
    def x30_1():
        e_30_5()
    def x30_2():
        e_30_3()
def up_30_8():
    global x30
    global d30
    global x30_3
    d30 = False
    def x30():
        e_30_8()
    def x30_3():
        return
def up_30_9():
    global x30
    global d30
    global x30_0
    global x30_3
    d30 = True
    def x30():
        e_30_9()
    def x30_0():
        e_30_8()
    def x30_3():
        e_30_1()
def up_30_10():
    global x30
    global d30
    global x30_1
    global x30_3
    d30 = True
    def x30():
        e_30_10()
    def x30_1():
        e_30_8()
    def x30_3():
        e_30_2()
def up_30_11():
    global x30
    global d30
    global x30_0
    global x30_1
    global x30_3
    d30 = True
    def x30():
        e_30_11()
    def x30_0():
        e_30_10()
    def x30_1():
        e_30_9()
    def x30_3():
        e_30_3()
def up_30_12():
    global x30
    global d30
    global x30_2
    global x30_3
    d30 = True
    def x30():
        e_30_12()
    def x30_2():
        e_30_8()
    def x30_3():
        e_30_4()
def up_30_13():
    global x30
    global d30
    global x30_0
    global x30_2
    global x30_3
    d30 = True
    def x30():
        e_30_13()
    def x30_0():
        e_30_12()
    def x30_2():
        e_30_9()
    def x30_3():
        e_30_5()
def up_30_14():
    global x30
    global d30
    global x30_1
    global x30_2
    global x30_3
    d30 = True
    def x30():
        e_30_14()
    def x30_1():
        e_30_12()
    def x30_2():
        e_30_10()
    def x30_3():
        e_30_6()
def up_30_15():
    global x30
    global d30
    global x30_0
    global x30_1
    global x30_2
    global x30_3
    d30 = True
    def x30():
        e_30_15()
    def x30_0():
        e_30_14()
    def x30_1():
        e_30_13()
    def x30_2():
        e_30_11()
    def x30_3():
        e_30_7()
def up_31_0():
    global x31
    global d31
    d31 = False
    def x31():
        return
def up_31_1():
    global x31
    global d31
    global x31_0
    d31 = False
    def x31():
        e_31_1()
    def x31_0():
        return
def up_31_4():
    global x31
    global d31
    global x31_2
    d31 = False
    def x31():
        e_31_4()
    def x31_2():
        return
def up_31_5():
    global x31
    global d31
    global x31_0
    global x31_2
    d31 = True
    def x31():
        e_31_5()
    def x31_0():
        e_31_4()
    def x31_2():
        e_31_1()
def up_31_8():
    global x31
    global d31
    global x31_3
    d31 = False
    def x31():
        e_31_8()
    def x31_3():
        return
def up_31_9():
    global x31
    global d31
    global x31_0
    global x31_3
    d31 = True
    def x31():
        e_31_9()
    def x31_0():
        e_31_8()
    def x31_3():
        e_31_1()
def up_31_12():
    global x31
    global d31
    global x31_2
    global x31_3
    d31 = True
    def x31():
        e_31_12()
    def x31_2():
        e_31_8()
    def x31_3():
        e_31_4()
def up_31_13():
    global x31
    global d31
    global x31_0
    global x31_2
    global x31_3
    d31 = True
    def x31():
        e_31_13()
    def x31_0():
        e_31_12()
    def x31_2():
        e_31_9()
    def x31_3():
        e_31_5()
def up_32_0():
    global x32
    global d32
    d32 = False
    def x32():
        return
def up_32_1():
    global x32
    global d32
    global x32_0
    d32 = False
    def x32():
        e_32_1()
    def x32_0():
        return
def up_32_2():
    global x32
    global d32
    global x32_1
    d32 = False
    def x32():
        e_32_2()
    def x32_1():
        return
def up_32_3():
    global x32
    global d32
    global x32_0
    global x32_1
    d32 = True
    def x32():
        e_32_3()
    def x32_0():
        e_32_2()
    def x32_1():
        e_32_1()
def up_32_4():
    global x32
    global d32
    global x32_2
    d32 = False
    def x32():
        e_32_4()
    def x32_2():
        return
def up_32_5():
    global x32
    global d32
    global x32_0
    global x32_2
    d32 = True
    def x32():
        e_32_5()
    def x32_0():
        e_32_4()
    def x32_2():
        e_32_1()
def up_32_6():
    global x32
    global d32
    global x32_1
    global x32_2
    d32 = True
    def x32():
        e_32_6()
    def x32_1():
        e_32_4()
    def x32_2():
        e_32_2()
def up_32_7():
    global x32
    global d32
    global x32_0
    global x32_1
    global x32_2
    d32 = True
    def x32():
        e_32_7()
    def x32_0():
        e_32_6()
    def x32_1():
        e_32_5()
    def x32_2():
        e_32_3()
def up_33_0():
    global x33
    global d33
    d33 = False
    def x33():
        return
def up_33_1():
    global x33
    global d33
    global x33_0
    d33 = False
    def x33():
        e_33_1()
    def x33_0():
        return
def up_33_2():
    global x33
    global d33
    global x33_1
    d33 = False
    def x33():
        e_33_2()
    def x33_1():
        return
def up_33_3():
    global x33
    global d33
    global x33_0
    global x33_1
    d33 = True
    def x33():
        e_33_3()
    def x33_0():
        e_33_2()
    def x33_1():
        e_33_1()
def up_33_4():
    global x33
    global d33
    global x33_2
    d33 = False
    def x33():
        e_33_4()
    def x33_2():
        return
def up_33_5():
    global x33
    global d33
    global x33_0
    global x33_2
    d33 = True
    def x33():
        e_33_5()
    def x33_0():
        e_33_4()
    def x33_2():
        e_33_1()
def up_33_6():
    global x33
    global d33
    global x33_1
    global x33_2
    d33 = True
    def x33():
        e_33_6()
    def x33_1():
        e_33_4()
    def x33_2():
        e_33_2()
def up_33_7():
    global x33
    global d33
    global x33_0
    global x33_1
    global x33_2
    d33 = True
    def x33():
        e_33_7()
    def x33_0():
        e_33_6()
    def x33_1():
        e_33_5()
    def x33_2():
        e_33_3()
def up_33_8():
    global x33
    global d33
    global x33_3
    d33 = False
    def x33():
        e_33_8()
    def x33_3():
        return
def up_33_9():
    global x33
    global d33
    global x33_0
    global x33_3
    d33 = True
    def x33():
        e_33_9()
    def x33_0():
        e_33_8()
    def x33_3():
        e_33_1()
def up_33_10():
    global x33
    global d33
    global x33_1
    global x33_3
    d33 = True
    def x33():
        e_33_10()
    def x33_1():
        e_33_8()
    def x33_3():
        e_33_2()
def up_33_11():
    global x33
    global d33
    global x33_0
    global x33_1
    global x33_3
    d33 = True
    def x33():
        e_33_11()
    def x33_0():
        e_33_10()
    def x33_1():
        e_33_9()
    def x33_3():
        e_33_3()
def up_33_12():
    global x33
    global d33
    global x33_2
    global x33_3
    d33 = True
    def x33():
        e_33_12()
    def x33_2():
        e_33_8()
    def x33_3():
        e_33_4()
def up_33_13():
    global x33
    global d33
    global x33_0
    global x33_2
    global x33_3
    d33 = True
    def x33():
        e_33_13()
    def x33_0():
        e_33_12()
    def x33_2():
        e_33_9()
    def x33_3():
        e_33_5()
def up_33_14():
    global x33
    global d33
    global x33_1
    global x33_2
    global x33_3
    d33 = True
    def x33():
        e_33_14()
    def x33_1():
        e_33_12()
    def x33_2():
        e_33_10()
    def x33_3():
        e_33_6()
def up_33_15():
    global x33
    global d33
    global x33_0
    global x33_1
    global x33_2
    global x33_3
    d33 = True
    def x33():
        e_33_15()
    def x33_0():
        e_33_14()
    def x33_1():
        e_33_13()
    def x33_2():
        e_33_11()
    def x33_3():
        e_33_7()
def up_34_0():
    global x34
    global d34
    d34 = False
    def x34():
        return
def up_34_1():
    global x34
    global d34
    global x34_0
    d34 = False
    def x34():
        e_34_1()
    def x34_0():
        return
def up_34_2():
    global x34
    global d34
    global x34_1
    d34 = False
    def x34():
        e_34_2()
    def x34_1():
        return
def up_34_3():
    global x34
    global d34
    global x34_0
    global x34_1
    d34 = True
    def x34():
        e_34_3()
    def x34_0():
        e_34_2()
    def x34_1():
        e_34_1()
def up_34_4():
    global x34
    global d34
    global x34_2
    d34 = False
    def x34():
        e_34_4()
    def x34_2():
        return
def up_34_5():
    global x34
    global d34
    global x34_0
    global x34_2
    d34 = True
    def x34():
        e_34_5()
    def x34_0():
        e_34_4()
    def x34_2():
        e_34_1()
def up_34_6():
    global x34
    global d34
    global x34_1
    global x34_2
    d34 = True
    def x34():
        e_34_6()
    def x34_1():
        e_34_4()
    def x34_2():
        e_34_2()
def up_34_7():
    global x34
    global d34
    global x34_0
    global x34_1
    global x34_2
    d34 = True
    def x34():
        e_34_7()
    def x34_0():
        e_34_6()
    def x34_1():
        e_34_5()
    def x34_2():
        e_34_3()
def up_34_8():
    global x34
    global d34
    global x34_3
    d34 = False
    def x34():
        e_34_8()
    def x34_3():
        return
def up_34_9():
    global x34
    global d34
    global x34_0
    global x34_3
    d34 = True
    def x34():
        e_34_9()
    def x34_0():
        e_34_8()
    def x34_3():
        e_34_1()
def up_34_10():
    global x34
    global d34
    global x34_1
    global x34_3
    d34 = True
    def x34():
        e_34_10()
    def x34_1():
        e_34_8()
    def x34_3():
        e_34_2()
def up_34_11():
    global x34
    global d34
    global x34_0
    global x34_1
    global x34_3
    d34 = True
    def x34():
        e_34_11()
    def x34_0():
        e_34_10()
    def x34_1():
        e_34_9()
    def x34_3():
        e_34_3()
def up_34_12():
    global x34
    global d34
    global x34_2
    global x34_3
    d34 = True
    def x34():
        e_34_12()
    def x34_2():
        e_34_8()
    def x34_3():
        e_34_4()
def up_34_13():
    global x34
    global d34
    global x34_0
    global x34_2
    global x34_3
    d34 = True
    def x34():
        e_34_13()
    def x34_0():
        e_34_12()
    def x34_2():
        e_34_9()
    def x34_3():
        e_34_5()
def up_34_14():
    global x34
    global d34
    global x34_1
    global x34_2
    global x34_3
    d34 = True
    def x34():
        e_34_14()
    def x34_1():
        e_34_12()
    def x34_2():
        e_34_10()
    def x34_3():
        e_34_6()
def up_34_15():
    global x34
    global d34
    global x34_0
    global x34_1
    global x34_2
    global x34_3
    d34 = True
    def x34():
        e_34_15()
    def x34_0():
        e_34_14()
    def x34_1():
        e_34_13()
    def x34_2():
        e_34_11()
    def x34_3():
        e_34_7()
def up_35_0():
    global x35
    global d35
    d35 = False
    def x35():
        return
def up_35_1():
    global x35
    global d35
    global x35_0
    d35 = False
    def x35():
        e_35_1()
    def x35_0():
        return
def up_35_2():
    global x35
    global d35
    global x35_1
    d35 = False
    def x35():
        e_35_2()
    def x35_1():
        return
def up_35_3():
    global x35
    global d35
    global x35_0
    global x35_1
    d35 = True
    def x35():
        e_35_3()
    def x35_0():
        e_35_2()
    def x35_1():
        e_35_1()
def up_35_4():
    global x35
    global d35
    global x35_2
    d35 = False
    def x35():
        e_35_4()
    def x35_2():
        return
def up_35_5():
    global x35
    global d35
    global x35_0
    global x35_2
    d35 = True
    def x35():
        e_35_5()
    def x35_0():
        e_35_4()
    def x35_2():
        e_35_1()
def up_35_6():
    global x35
    global d35
    global x35_1
    global x35_2
    d35 = True
    def x35():
        e_35_6()
    def x35_1():
        e_35_4()
    def x35_2():
        e_35_2()
def up_35_7():
    global x35
    global d35
    global x35_0
    global x35_1
    global x35_2
    d35 = True
    def x35():
        e_35_7()
    def x35_0():
        e_35_6()
    def x35_1():
        e_35_5()
    def x35_2():
        e_35_3()
def up_35_8():
    global x35
    global d35
    global x35_3
    d35 = False
    def x35():
        e_35_8()
    def x35_3():
        return
def up_35_9():
    global x35
    global d35
    global x35_0
    global x35_3
    d35 = True
    def x35():
        e_35_9()
    def x35_0():
        e_35_8()
    def x35_3():
        e_35_1()
def up_35_10():
    global x35
    global d35
    global x35_1
    global x35_3
    d35 = True
    def x35():
        e_35_10()
    def x35_1():
        e_35_8()
    def x35_3():
        e_35_2()
def up_35_11():
    global x35
    global d35
    global x35_0
    global x35_1
    global x35_3
    d35 = True
    def x35():
        e_35_11()
    def x35_0():
        e_35_10()
    def x35_1():
        e_35_9()
    def x35_3():
        e_35_3()
def up_35_12():
    global x35
    global d35
    global x35_2
    global x35_3
    d35 = True
    def x35():
        e_35_12()
    def x35_2():
        e_35_8()
    def x35_3():
        e_35_4()
def up_35_13():
    global x35
    global d35
    global x35_0
    global x35_2
    global x35_3
    d35 = True
    def x35():
        e_35_13()
    def x35_0():
        e_35_12()
    def x35_2():
        e_35_9()
    def x35_3():
        e_35_5()
def up_35_14():
    global x35
    global d35
    global x35_1
    global x35_2
    global x35_3
    d35 = True
    def x35():
        e_35_14()
    def x35_1():
        e_35_12()
    def x35_2():
        e_35_10()
    def x35_3():
        e_35_6()
def up_35_15():
    global x35
    global d35
    global x35_0
    global x35_1
    global x35_2
    global x35_3
    d35 = True
    def x35():
        e_35_15()
    def x35_0():
        e_35_14()
    def x35_1():
        e_35_13()
    def x35_2():
        e_35_11()
    def x35_3():
        e_35_7()
def up_36_0():
    global x36
    global d36
    d36 = False
    def x36():
        return
def up_36_1():
    global x36
    global d36
    global x36_0
    d36 = False
    def x36():
        e_36_1()
    def x36_0():
        return
def up_36_2():
    global x36
    global d36
    global x36_1
    d36 = False
    def x36():
        e_36_2()
    def x36_1():
        return
def up_36_3():
    global x36
    global d36
    global x36_0
    global x36_1
    d36 = True
    def x36():
        e_36_3()
    def x36_0():
        e_36_2()
    def x36_1():
        e_36_1()
def up_36_4():
    global x36
    global d36
    global x36_2
    d36 = False
    def x36():
        e_36_4()
    def x36_2():
        return
def up_36_5():
    global x36
    global d36
    global x36_0
    global x36_2
    d36 = True
    def x36():
        e_36_5()
    def x36_0():
        e_36_4()
    def x36_2():
        e_36_1()
def up_36_6():
    global x36
    global d36
    global x36_1
    global x36_2
    d36 = True
    def x36():
        e_36_6()
    def x36_1():
        e_36_4()
    def x36_2():
        e_36_2()
def up_36_7():
    global x36
    global d36
    global x36_0
    global x36_1
    global x36_2
    d36 = True
    def x36():
        e_36_7()
    def x36_0():
        e_36_6()
    def x36_1():
        e_36_5()
    def x36_2():
        e_36_3()
def up_36_8():
    global x36
    global d36
    global x36_3
    d36 = False
    def x36():
        e_36_8()
    def x36_3():
        return
def up_36_9():
    global x36
    global d36
    global x36_0
    global x36_3
    d36 = True
    def x36():
        e_36_9()
    def x36_0():
        e_36_8()
    def x36_3():
        e_36_1()
def up_36_10():
    global x36
    global d36
    global x36_1
    global x36_3
    d36 = True
    def x36():
        e_36_10()
    def x36_1():
        e_36_8()
    def x36_3():
        e_36_2()
def up_36_11():
    global x36
    global d36
    global x36_0
    global x36_1
    global x36_3
    d36 = True
    def x36():
        e_36_11()
    def x36_0():
        e_36_10()
    def x36_1():
        e_36_9()
    def x36_3():
        e_36_3()
def up_36_12():
    global x36
    global d36
    global x36_2
    global x36_3
    d36 = True
    def x36():
        e_36_12()
    def x36_2():
        e_36_8()
    def x36_3():
        e_36_4()
def up_36_13():
    global x36
    global d36
    global x36_0
    global x36_2
    global x36_3
    d36 = True
    def x36():
        e_36_13()
    def x36_0():
        e_36_12()
    def x36_2():
        e_36_9()
    def x36_3():
        e_36_5()
def up_36_14():
    global x36
    global d36
    global x36_1
    global x36_2
    global x36_3
    d36 = True
    def x36():
        e_36_14()
    def x36_1():
        e_36_12()
    def x36_2():
        e_36_10()
    def x36_3():
        e_36_6()
def up_36_15():
    global x36
    global d36
    global x36_0
    global x36_1
    global x36_2
    global x36_3
    d36 = True
    def x36():
        e_36_15()
    def x36_0():
        e_36_14()
    def x36_1():
        e_36_13()
    def x36_2():
        e_36_11()
    def x36_3():
        e_36_7()
def up_37_0():
    global x37
    global d37
    d37 = False
    def x37():
        return
def up_37_1():
    global x37
    global d37
    global x37_0
    d37 = False
    def x37():
        e_37_1()
    def x37_0():
        return
def up_37_2():
    global x37
    global d37
    global x37_1
    d37 = False
    def x37():
        e_37_2()
    def x37_1():
        return
def up_37_3():
    global x37
    global d37
    global x37_0
    global x37_1
    d37 = True
    def x37():
        e_37_3()
    def x37_0():
        e_37_2()
    def x37_1():
        e_37_1()
def up_37_4():
    global x37
    global d37
    global x37_2
    d37 = False
    def x37():
        e_37_4()
    def x37_2():
        return
def up_37_5():
    global x37
    global d37
    global x37_0
    global x37_2
    d37 = True
    def x37():
        e_37_5()
    def x37_0():
        e_37_4()
    def x37_2():
        e_37_1()
def up_37_6():
    global x37
    global d37
    global x37_1
    global x37_2
    d37 = True
    def x37():
        e_37_6()
    def x37_1():
        e_37_4()
    def x37_2():
        e_37_2()
def up_37_7():
    global x37
    global d37
    global x37_0
    global x37_1
    global x37_2
    d37 = True
    def x37():
        e_37_7()
    def x37_0():
        e_37_6()
    def x37_1():
        e_37_5()
    def x37_2():
        e_37_3()
def up_37_8():
    global x37
    global d37
    global x37_3
    d37 = False
    def x37():
        e_37_8()
    def x37_3():
        return
def up_37_9():
    global x37
    global d37
    global x37_0
    global x37_3
    d37 = True
    def x37():
        e_37_9()
    def x37_0():
        e_37_8()
    def x37_3():
        e_37_1()
def up_37_10():
    global x37
    global d37
    global x37_1
    global x37_3
    d37 = True
    def x37():
        e_37_10()
    def x37_1():
        e_37_8()
    def x37_3():
        e_37_2()
def up_37_11():
    global x37
    global d37
    global x37_0
    global x37_1
    global x37_3
    d37 = True
    def x37():
        e_37_11()
    def x37_0():
        e_37_10()
    def x37_1():
        e_37_9()
    def x37_3():
        e_37_3()
def up_37_12():
    global x37
    global d37
    global x37_2
    global x37_3
    d37 = True
    def x37():
        e_37_12()
    def x37_2():
        e_37_8()
    def x37_3():
        e_37_4()
def up_37_13():
    global x37
    global d37
    global x37_0
    global x37_2
    global x37_3
    d37 = True
    def x37():
        e_37_13()
    def x37_0():
        e_37_12()
    def x37_2():
        e_37_9()
    def x37_3():
        e_37_5()
def up_37_14():
    global x37
    global d37
    global x37_1
    global x37_2
    global x37_3
    d37 = True
    def x37():
        e_37_14()
    def x37_1():
        e_37_12()
    def x37_2():
        e_37_10()
    def x37_3():
        e_37_6()
def up_37_15():
    global x37
    global d37
    global x37_0
    global x37_1
    global x37_2
    global x37_3
    d37 = True
    def x37():
        e_37_15()
    def x37_0():
        e_37_14()
    def x37_1():
        e_37_13()
    def x37_2():
        e_37_11()
    def x37_3():
        e_37_7()
def up_38_0():
    global x38
    global d38
    d38 = False
    def x38():
        return
def up_38_1():
    global x38
    global d38
    global x38_0
    d38 = False
    def x38():
        e_38_1()
    def x38_0():
        return
def up_38_2():
    global x38
    global d38
    global x38_1
    d38 = False
    def x38():
        e_38_2()
    def x38_1():
        return
def up_38_3():
    global x38
    global d38
    global x38_0
    global x38_1
    d38 = True
    def x38():
        e_38_3()
    def x38_0():
        e_38_2()
    def x38_1():
        e_38_1()
def up_38_4():
    global x38
    global d38
    global x38_2
    d38 = False
    def x38():
        e_38_4()
    def x38_2():
        return
def up_38_5():
    global x38
    global d38
    global x38_0
    global x38_2
    d38 = True
    def x38():
        e_38_5()
    def x38_0():
        e_38_4()
    def x38_2():
        e_38_1()
def up_38_6():
    global x38
    global d38
    global x38_1
    global x38_2
    d38 = True
    def x38():
        e_38_6()
    def x38_1():
        e_38_4()
    def x38_2():
        e_38_2()
def up_38_7():
    global x38
    global d38
    global x38_0
    global x38_1
    global x38_2
    d38 = True
    def x38():
        e_38_7()
    def x38_0():
        e_38_6()
    def x38_1():
        e_38_5()
    def x38_2():
        e_38_3()
def up_38_8():
    global x38
    global d38
    global x38_3
    d38 = False
    def x38():
        e_38_8()
    def x38_3():
        return
def up_38_9():
    global x38
    global d38
    global x38_0
    global x38_3
    d38 = True
    def x38():
        e_38_9()
    def x38_0():
        e_38_8()
    def x38_3():
        e_38_1()
def up_38_10():
    global x38
    global d38
    global x38_1
    global x38_3
    d38 = True
    def x38():
        e_38_10()
    def x38_1():
        e_38_8()
    def x38_3():
        e_38_2()
def up_38_11():
    global x38
    global d38
    global x38_0
    global x38_1
    global x38_3
    d38 = True
    def x38():
        e_38_11()
    def x38_0():
        e_38_10()
    def x38_1():
        e_38_9()
    def x38_3():
        e_38_3()
def up_38_12():
    global x38
    global d38
    global x38_2
    global x38_3
    d38 = True
    def x38():
        e_38_12()
    def x38_2():
        e_38_8()
    def x38_3():
        e_38_4()
def up_38_13():
    global x38
    global d38
    global x38_0
    global x38_2
    global x38_3
    d38 = True
    def x38():
        e_38_13()
    def x38_0():
        e_38_12()
    def x38_2():
        e_38_9()
    def x38_3():
        e_38_5()
def up_38_14():
    global x38
    global d38
    global x38_1
    global x38_2
    global x38_3
    d38 = True
    def x38():
        e_38_14()
    def x38_1():
        e_38_12()
    def x38_2():
        e_38_10()
    def x38_3():
        e_38_6()
def up_38_15():
    global x38
    global d38
    global x38_0
    global x38_1
    global x38_2
    global x38_3
    d38 = True
    def x38():
        e_38_15()
    def x38_0():
        e_38_14()
    def x38_1():
        e_38_13()
    def x38_2():
        e_38_11()
    def x38_3():
        e_38_7()
def up_39_0():
    global x39
    global d39
    d39 = False
    def x39():
        return
def up_39_1():
    global x39
    global d39
    global x39_0
    d39 = False
    def x39():
        e_39_1()
    def x39_0():
        return
def up_39_4():
    global x39
    global d39
    global x39_2
    d39 = False
    def x39():
        e_39_4()
    def x39_2():
        return
def up_39_5():
    global x39
    global d39
    global x39_0
    global x39_2
    d39 = True
    def x39():
        e_39_5()
    def x39_0():
        e_39_4()
    def x39_2():
        e_39_1()
def up_39_8():
    global x39
    global d39
    global x39_3
    d39 = False
    def x39():
        e_39_8()
    def x39_3():
        return
def up_39_9():
    global x39
    global d39
    global x39_0
    global x39_3
    d39 = True
    def x39():
        e_39_9()
    def x39_0():
        e_39_8()
    def x39_3():
        e_39_1()
def up_39_12():
    global x39
    global d39
    global x39_2
    global x39_3
    d39 = True
    def x39():
        e_39_12()
    def x39_2():
        e_39_8()
    def x39_3():
        e_39_4()
def up_39_13():
    global x39
    global d39
    global x39_0
    global x39_2
    global x39_3
    d39 = True
    def x39():
        e_39_13()
    def x39_0():
        e_39_12()
    def x39_2():
        e_39_9()
    def x39_3():
        e_39_5()
def up_40_0():
    global x40
    global d40
    d40 = False
    def x40():
        return
def up_40_1():
    global x40
    global d40
    global x40_0
    d40 = False
    def x40():
        e_40_1()
    def x40_0():
        return
def up_40_2():
    global x40
    global d40
    global x40_1
    d40 = False
    def x40():
        e_40_2()
    def x40_1():
        return
def up_40_3():
    global x40
    global d40
    global x40_0
    global x40_1
    d40 = True
    def x40():
        e_40_3()
    def x40_0():
        e_40_2()
    def x40_1():
        e_40_1()
def up_40_4():
    global x40
    global d40
    global x40_2
    d40 = False
    def x40():
        e_40_4()
    def x40_2():
        return
def up_40_5():
    global x40
    global d40
    global x40_0
    global x40_2
    d40 = True
    def x40():
        e_40_5()
    def x40_0():
        e_40_4()
    def x40_2():
        e_40_1()
def up_40_6():
    global x40
    global d40
    global x40_1
    global x40_2
    d40 = True
    def x40():
        e_40_6()
    def x40_1():
        e_40_4()
    def x40_2():
        e_40_2()
def up_40_7():
    global x40
    global d40
    global x40_0
    global x40_1
    global x40_2
    d40 = True
    def x40():
        e_40_7()
    def x40_0():
        e_40_6()
    def x40_1():
        e_40_5()
    def x40_2():
        e_40_3()
def up_41_0():
    global x41
    global d41
    d41 = False
    def x41():
        return
def up_41_1():
    global x41
    global d41
    global x41_0
    d41 = False
    def x41():
        e_41_1()
    def x41_0():
        return
def up_41_2():
    global x41
    global d41
    global x41_1
    d41 = False
    def x41():
        e_41_2()
    def x41_1():
        return
def up_41_3():
    global x41
    global d41
    global x41_0
    global x41_1
    d41 = True
    def x41():
        e_41_3()
    def x41_0():
        e_41_2()
    def x41_1():
        e_41_1()
def up_41_4():
    global x41
    global d41
    global x41_2
    d41 = False
    def x41():
        e_41_4()
    def x41_2():
        return
def up_41_5():
    global x41
    global d41
    global x41_0
    global x41_2
    d41 = True
    def x41():
        e_41_5()
    def x41_0():
        e_41_4()
    def x41_2():
        e_41_1()
def up_41_6():
    global x41
    global d41
    global x41_1
    global x41_2
    d41 = True
    def x41():
        e_41_6()
    def x41_1():
        e_41_4()
    def x41_2():
        e_41_2()
def up_41_7():
    global x41
    global d41
    global x41_0
    global x41_1
    global x41_2
    d41 = True
    def x41():
        e_41_7()
    def x41_0():
        e_41_6()
    def x41_1():
        e_41_5()
    def x41_2():
        e_41_3()
def up_41_8():
    global x41
    global d41
    global x41_3
    d41 = False
    def x41():
        e_41_8()
    def x41_3():
        return
def up_41_9():
    global x41
    global d41
    global x41_0
    global x41_3
    d41 = True
    def x41():
        e_41_9()
    def x41_0():
        e_41_8()
    def x41_3():
        e_41_1()
def up_41_10():
    global x41
    global d41
    global x41_1
    global x41_3
    d41 = True
    def x41():
        e_41_10()
    def x41_1():
        e_41_8()
    def x41_3():
        e_41_2()
def up_41_11():
    global x41
    global d41
    global x41_0
    global x41_1
    global x41_3
    d41 = True
    def x41():
        e_41_11()
    def x41_0():
        e_41_10()
    def x41_1():
        e_41_9()
    def x41_3():
        e_41_3()
def up_41_12():
    global x41
    global d41
    global x41_2
    global x41_3
    d41 = True
    def x41():
        e_41_12()
    def x41_2():
        e_41_8()
    def x41_3():
        e_41_4()
def up_41_13():
    global x41
    global d41
    global x41_0
    global x41_2
    global x41_3
    d41 = True
    def x41():
        e_41_13()
    def x41_0():
        e_41_12()
    def x41_2():
        e_41_9()
    def x41_3():
        e_41_5()
def up_41_14():
    global x41
    global d41
    global x41_1
    global x41_2
    global x41_3
    d41 = True
    def x41():
        e_41_14()
    def x41_1():
        e_41_12()
    def x41_2():
        e_41_10()
    def x41_3():
        e_41_6()
def up_41_15():
    global x41
    global d41
    global x41_0
    global x41_1
    global x41_2
    global x41_3
    d41 = True
    def x41():
        e_41_15()
    def x41_0():
        e_41_14()
    def x41_1():
        e_41_13()
    def x41_2():
        e_41_11()
    def x41_3():
        e_41_7()
def up_42_0():
    global x42
    global d42
    d42 = False
    def x42():
        return
def up_42_1():
    global x42
    global d42
    global x42_0
    d42 = False
    def x42():
        e_42_1()
    def x42_0():
        return
def up_42_2():
    global x42
    global d42
    global x42_1
    d42 = False
    def x42():
        e_42_2()
    def x42_1():
        return
def up_42_3():
    global x42
    global d42
    global x42_0
    global x42_1
    d42 = True
    def x42():
        e_42_3()
    def x42_0():
        e_42_2()
    def x42_1():
        e_42_1()
def up_42_4():
    global x42
    global d42
    global x42_2
    d42 = False
    def x42():
        e_42_4()
    def x42_2():
        return
def up_42_5():
    global x42
    global d42
    global x42_0
    global x42_2
    d42 = True
    def x42():
        e_42_5()
    def x42_0():
        e_42_4()
    def x42_2():
        e_42_1()
def up_42_6():
    global x42
    global d42
    global x42_1
    global x42_2
    d42 = True
    def x42():
        e_42_6()
    def x42_1():
        e_42_4()
    def x42_2():
        e_42_2()
def up_42_7():
    global x42
    global d42
    global x42_0
    global x42_1
    global x42_2
    d42 = True
    def x42():
        e_42_7()
    def x42_0():
        e_42_6()
    def x42_1():
        e_42_5()
    def x42_2():
        e_42_3()
def up_42_8():
    global x42
    global d42
    global x42_3
    d42 = False
    def x42():
        e_42_8()
    def x42_3():
        return
def up_42_9():
    global x42
    global d42
    global x42_0
    global x42_3
    d42 = True
    def x42():
        e_42_9()
    def x42_0():
        e_42_8()
    def x42_3():
        e_42_1()
def up_42_10():
    global x42
    global d42
    global x42_1
    global x42_3
    d42 = True
    def x42():
        e_42_10()
    def x42_1():
        e_42_8()
    def x42_3():
        e_42_2()
def up_42_11():
    global x42
    global d42
    global x42_0
    global x42_1
    global x42_3
    d42 = True
    def x42():
        e_42_11()
    def x42_0():
        e_42_10()
    def x42_1():
        e_42_9()
    def x42_3():
        e_42_3()
def up_42_12():
    global x42
    global d42
    global x42_2
    global x42_3
    d42 = True
    def x42():
        e_42_12()
    def x42_2():
        e_42_8()
    def x42_3():
        e_42_4()
def up_42_13():
    global x42
    global d42
    global x42_0
    global x42_2
    global x42_3
    d42 = True
    def x42():
        e_42_13()
    def x42_0():
        e_42_12()
    def x42_2():
        e_42_9()
    def x42_3():
        e_42_5()
def up_42_14():
    global x42
    global d42
    global x42_1
    global x42_2
    global x42_3
    d42 = True
    def x42():
        e_42_14()
    def x42_1():
        e_42_12()
    def x42_2():
        e_42_10()
    def x42_3():
        e_42_6()
def up_42_15():
    global x42
    global d42
    global x42_0
    global x42_1
    global x42_2
    global x42_3
    d42 = True
    def x42():
        e_42_15()
    def x42_0():
        e_42_14()
    def x42_1():
        e_42_13()
    def x42_2():
        e_42_11()
    def x42_3():
        e_42_7()
def up_43_0():
    global x43
    global d43
    d43 = False
    def x43():
        return
def up_43_1():
    global x43
    global d43
    global x43_0
    d43 = False
    def x43():
        e_43_1()
    def x43_0():
        return
def up_43_2():
    global x43
    global d43
    global x43_1
    d43 = False
    def x43():
        e_43_2()
    def x43_1():
        return
def up_43_3():
    global x43
    global d43
    global x43_0
    global x43_1
    d43 = True
    def x43():
        e_43_3()
    def x43_0():
        e_43_2()
    def x43_1():
        e_43_1()
def up_43_4():
    global x43
    global d43
    global x43_2
    d43 = False
    def x43():
        e_43_4()
    def x43_2():
        return
def up_43_5():
    global x43
    global d43
    global x43_0
    global x43_2
    d43 = True
    def x43():
        e_43_5()
    def x43_0():
        e_43_4()
    def x43_2():
        e_43_1()
def up_43_6():
    global x43
    global d43
    global x43_1
    global x43_2
    d43 = True
    def x43():
        e_43_6()
    def x43_1():
        e_43_4()
    def x43_2():
        e_43_2()
def up_43_7():
    global x43
    global d43
    global x43_0
    global x43_1
    global x43_2
    d43 = True
    def x43():
        e_43_7()
    def x43_0():
        e_43_6()
    def x43_1():
        e_43_5()
    def x43_2():
        e_43_3()
def up_43_8():
    global x43
    global d43
    global x43_3
    d43 = False
    def x43():
        e_43_8()
    def x43_3():
        return
def up_43_9():
    global x43
    global d43
    global x43_0
    global x43_3
    d43 = True
    def x43():
        e_43_9()
    def x43_0():
        e_43_8()
    def x43_3():
        e_43_1()
def up_43_10():
    global x43
    global d43
    global x43_1
    global x43_3
    d43 = True
    def x43():
        e_43_10()
    def x43_1():
        e_43_8()
    def x43_3():
        e_43_2()
def up_43_11():
    global x43
    global d43
    global x43_0
    global x43_1
    global x43_3
    d43 = True
    def x43():
        e_43_11()
    def x43_0():
        e_43_10()
    def x43_1():
        e_43_9()
    def x43_3():
        e_43_3()
def up_43_12():
    global x43
    global d43
    global x43_2
    global x43_3
    d43 = True
    def x43():
        e_43_12()
    def x43_2():
        e_43_8()
    def x43_3():
        e_43_4()
def up_43_13():
    global x43
    global d43
    global x43_0
    global x43_2
    global x43_3
    d43 = True
    def x43():
        e_43_13()
    def x43_0():
        e_43_12()
    def x43_2():
        e_43_9()
    def x43_3():
        e_43_5()
def up_43_14():
    global x43
    global d43
    global x43_1
    global x43_2
    global x43_3
    d43 = True
    def x43():
        e_43_14()
    def x43_1():
        e_43_12()
    def x43_2():
        e_43_10()
    def x43_3():
        e_43_6()
def up_43_15():
    global x43
    global d43
    global x43_0
    global x43_1
    global x43_2
    global x43_3
    d43 = True
    def x43():
        e_43_15()
    def x43_0():
        e_43_14()
    def x43_1():
        e_43_13()
    def x43_2():
        e_43_11()
    def x43_3():
        e_43_7()
def up_44_0():
    global x44
    global d44
    d44 = False
    def x44():
        return
def up_44_1():
    global x44
    global d44
    global x44_0
    d44 = False
    def x44():
        e_44_1()
    def x44_0():
        return
def up_44_2():
    global x44
    global d44
    global x44_1
    d44 = False
    def x44():
        e_44_2()
    def x44_1():
        return
def up_44_3():
    global x44
    global d44
    global x44_0
    global x44_1
    d44 = True
    def x44():
        e_44_3()
    def x44_0():
        e_44_2()
    def x44_1():
        e_44_1()
def up_44_4():
    global x44
    global d44
    global x44_2
    d44 = False
    def x44():
        e_44_4()
    def x44_2():
        return
def up_44_5():
    global x44
    global d44
    global x44_0
    global x44_2
    d44 = True
    def x44():
        e_44_5()
    def x44_0():
        e_44_4()
    def x44_2():
        e_44_1()
def up_44_6():
    global x44
    global d44
    global x44_1
    global x44_2
    d44 = True
    def x44():
        e_44_6()
    def x44_1():
        e_44_4()
    def x44_2():
        e_44_2()
def up_44_7():
    global x44
    global d44
    global x44_0
    global x44_1
    global x44_2
    d44 = True
    def x44():
        e_44_7()
    def x44_0():
        e_44_6()
    def x44_1():
        e_44_5()
    def x44_2():
        e_44_3()
def up_44_8():
    global x44
    global d44
    global x44_3
    d44 = False
    def x44():
        e_44_8()
    def x44_3():
        return
def up_44_9():
    global x44
    global d44
    global x44_0
    global x44_3
    d44 = True
    def x44():
        e_44_9()
    def x44_0():
        e_44_8()
    def x44_3():
        e_44_1()
def up_44_10():
    global x44
    global d44
    global x44_1
    global x44_3
    d44 = True
    def x44():
        e_44_10()
    def x44_1():
        e_44_8()
    def x44_3():
        e_44_2()
def up_44_11():
    global x44
    global d44
    global x44_0
    global x44_1
    global x44_3
    d44 = True
    def x44():
        e_44_11()
    def x44_0():
        e_44_10()
    def x44_1():
        e_44_9()
    def x44_3():
        e_44_3()
def up_44_12():
    global x44
    global d44
    global x44_2
    global x44_3
    d44 = True
    def x44():
        e_44_12()
    def x44_2():
        e_44_8()
    def x44_3():
        e_44_4()
def up_44_13():
    global x44
    global d44
    global x44_0
    global x44_2
    global x44_3
    d44 = True
    def x44():
        e_44_13()
    def x44_0():
        e_44_12()
    def x44_2():
        e_44_9()
    def x44_3():
        e_44_5()
def up_44_14():
    global x44
    global d44
    global x44_1
    global x44_2
    global x44_3
    d44 = True
    def x44():
        e_44_14()
    def x44_1():
        e_44_12()
    def x44_2():
        e_44_10()
    def x44_3():
        e_44_6()
def up_44_15():
    global x44
    global d44
    global x44_0
    global x44_1
    global x44_2
    global x44_3
    d44 = True
    def x44():
        e_44_15()
    def x44_0():
        e_44_14()
    def x44_1():
        e_44_13()
    def x44_2():
        e_44_11()
    def x44_3():
        e_44_7()
def up_45_0():
    global x45
    global d45
    d45 = False
    def x45():
        return
def up_45_1():
    global x45
    global d45
    global x45_0
    d45 = False
    def x45():
        e_45_1()
    def x45_0():
        return
def up_45_2():
    global x45
    global d45
    global x45_1
    d45 = False
    def x45():
        e_45_2()
    def x45_1():
        return
def up_45_3():
    global x45
    global d45
    global x45_0
    global x45_1
    d45 = True
    def x45():
        e_45_3()
    def x45_0():
        e_45_2()
    def x45_1():
        e_45_1()
def up_45_4():
    global x45
    global d45
    global x45_2
    d45 = False
    def x45():
        e_45_4()
    def x45_2():
        return
def up_45_5():
    global x45
    global d45
    global x45_0
    global x45_2
    d45 = True
    def x45():
        e_45_5()
    def x45_0():
        e_45_4()
    def x45_2():
        e_45_1()
def up_45_6():
    global x45
    global d45
    global x45_1
    global x45_2
    d45 = True
    def x45():
        e_45_6()
    def x45_1():
        e_45_4()
    def x45_2():
        e_45_2()
def up_45_7():
    global x45
    global d45
    global x45_0
    global x45_1
    global x45_2
    d45 = True
    def x45():
        e_45_7()
    def x45_0():
        e_45_6()
    def x45_1():
        e_45_5()
    def x45_2():
        e_45_3()
def up_45_8():
    global x45
    global d45
    global x45_3
    d45 = False
    def x45():
        e_45_8()
    def x45_3():
        return
def up_45_9():
    global x45
    global d45
    global x45_0
    global x45_3
    d45 = True
    def x45():
        e_45_9()
    def x45_0():
        e_45_8()
    def x45_3():
        e_45_1()
def up_45_10():
    global x45
    global d45
    global x45_1
    global x45_3
    d45 = True
    def x45():
        e_45_10()
    def x45_1():
        e_45_8()
    def x45_3():
        e_45_2()
def up_45_11():
    global x45
    global d45
    global x45_0
    global x45_1
    global x45_3
    d45 = True
    def x45():
        e_45_11()
    def x45_0():
        e_45_10()
    def x45_1():
        e_45_9()
    def x45_3():
        e_45_3()
def up_45_12():
    global x45
    global d45
    global x45_2
    global x45_3
    d45 = True
    def x45():
        e_45_12()
    def x45_2():
        e_45_8()
    def x45_3():
        e_45_4()
def up_45_13():
    global x45
    global d45
    global x45_0
    global x45_2
    global x45_3
    d45 = True
    def x45():
        e_45_13()
    def x45_0():
        e_45_12()
    def x45_2():
        e_45_9()
    def x45_3():
        e_45_5()
def up_45_14():
    global x45
    global d45
    global x45_1
    global x45_2
    global x45_3
    d45 = True
    def x45():
        e_45_14()
    def x45_1():
        e_45_12()
    def x45_2():
        e_45_10()
    def x45_3():
        e_45_6()
def up_45_15():
    global x45
    global d45
    global x45_0
    global x45_1
    global x45_2
    global x45_3
    d45 = True
    def x45():
        e_45_15()
    def x45_0():
        e_45_14()
    def x45_1():
        e_45_13()
    def x45_2():
        e_45_11()
    def x45_3():
        e_45_7()
def up_46_0():
    global x46
    global d46
    d46 = False
    def x46():
        return
def up_46_1():
    global x46
    global d46
    global x46_0
    d46 = False
    def x46():
        e_46_1()
    def x46_0():
        return
def up_46_2():
    global x46
    global d46
    global x46_1
    d46 = False
    def x46():
        e_46_2()
    def x46_1():
        return
def up_46_3():
    global x46
    global d46
    global x46_0
    global x46_1
    d46 = True
    def x46():
        e_46_3()
    def x46_0():
        e_46_2()
    def x46_1():
        e_46_1()
def up_46_4():
    global x46
    global d46
    global x46_2
    d46 = False
    def x46():
        e_46_4()
    def x46_2():
        return
def up_46_5():
    global x46
    global d46
    global x46_0
    global x46_2
    d46 = True
    def x46():
        e_46_5()
    def x46_0():
        e_46_4()
    def x46_2():
        e_46_1()
def up_46_6():
    global x46
    global d46
    global x46_1
    global x46_2
    d46 = True
    def x46():
        e_46_6()
    def x46_1():
        e_46_4()
    def x46_2():
        e_46_2()
def up_46_7():
    global x46
    global d46
    global x46_0
    global x46_1
    global x46_2
    d46 = True
    def x46():
        e_46_7()
    def x46_0():
        e_46_6()
    def x46_1():
        e_46_5()
    def x46_2():
        e_46_3()
def up_46_8():
    global x46
    global d46
    global x46_3
    d46 = False
    def x46():
        e_46_8()
    def x46_3():
        return
def up_46_9():
    global x46
    global d46
    global x46_0
    global x46_3
    d46 = True
    def x46():
        e_46_9()
    def x46_0():
        e_46_8()
    def x46_3():
        e_46_1()
def up_46_10():
    global x46
    global d46
    global x46_1
    global x46_3
    d46 = True
    def x46():
        e_46_10()
    def x46_1():
        e_46_8()
    def x46_3():
        e_46_2()
def up_46_11():
    global x46
    global d46
    global x46_0
    global x46_1
    global x46_3
    d46 = True
    def x46():
        e_46_11()
    def x46_0():
        e_46_10()
    def x46_1():
        e_46_9()
    def x46_3():
        e_46_3()
def up_46_12():
    global x46
    global d46
    global x46_2
    global x46_3
    d46 = True
    def x46():
        e_46_12()
    def x46_2():
        e_46_8()
    def x46_3():
        e_46_4()
def up_46_13():
    global x46
    global d46
    global x46_0
    global x46_2
    global x46_3
    d46 = True
    def x46():
        e_46_13()
    def x46_0():
        e_46_12()
    def x46_2():
        e_46_9()
    def x46_3():
        e_46_5()
def up_46_14():
    global x46
    global d46
    global x46_1
    global x46_2
    global x46_3
    d46 = True
    def x46():
        e_46_14()
    def x46_1():
        e_46_12()
    def x46_2():
        e_46_10()
    def x46_3():
        e_46_6()
def up_46_15():
    global x46
    global d46
    global x46_0
    global x46_1
    global x46_2
    global x46_3
    d46 = True
    def x46():
        e_46_15()
    def x46_0():
        e_46_14()
    def x46_1():
        e_46_13()
    def x46_2():
        e_46_11()
    def x46_3():
        e_46_7()
def up_47_0():
    global x47
    global d47
    d47 = False
    def x47():
        return
def up_47_1():
    global x47
    global d47
    global x47_0
    d47 = False
    def x47():
        e_47_1()
    def x47_0():
        return
def up_47_4():
    global x47
    global d47
    global x47_2
    d47 = False
    def x47():
        e_47_4()
    def x47_2():
        return
def up_47_5():
    global x47
    global d47
    global x47_0
    global x47_2
    d47 = True
    def x47():
        e_47_5()
    def x47_0():
        e_47_4()
    def x47_2():
        e_47_1()
def up_47_8():
    global x47
    global d47
    global x47_3
    d47 = False
    def x47():
        e_47_8()
    def x47_3():
        return
def up_47_9():
    global x47
    global d47
    global x47_0
    global x47_3
    d47 = True
    def x47():
        e_47_9()
    def x47_0():
        e_47_8()
    def x47_3():
        e_47_1()
def up_47_12():
    global x47
    global d47
    global x47_2
    global x47_3
    d47 = True
    def x47():
        e_47_12()
    def x47_2():
        e_47_8()
    def x47_3():
        e_47_4()
def up_47_13():
    global x47
    global d47
    global x47_0
    global x47_2
    global x47_3
    d47 = True
    def x47():
        e_47_13()
    def x47_0():
        e_47_12()
    def x47_2():
        e_47_9()
    def x47_3():
        e_47_5()
def up_48_0():
    global x48
    global d48
    d48 = False
    def x48():
        return
def up_48_1():
    global x48
    global d48
    global x48_0
    d48 = False
    def x48():
        e_48_1()
    def x48_0():
        return
def up_48_2():
    global x48
    global d48
    global x48_1
    d48 = False
    def x48():
        e_48_2()
    def x48_1():
        return
def up_48_3():
    global x48
    global d48
    global x48_0
    global x48_1
    d48 = True
    def x48():
        e_48_3()
    def x48_0():
        e_48_2()
    def x48_1():
        e_48_1()
def up_48_4():
    global x48
    global d48
    global x48_2
    d48 = False
    def x48():
        e_48_4()
    def x48_2():
        return
def up_48_5():
    global x48
    global d48
    global x48_0
    global x48_2
    d48 = True
    def x48():
        e_48_5()
    def x48_0():
        e_48_4()
    def x48_2():
        e_48_1()
def up_48_6():
    global x48
    global d48
    global x48_1
    global x48_2
    d48 = True
    def x48():
        e_48_6()
    def x48_1():
        e_48_4()
    def x48_2():
        e_48_2()
def up_48_7():
    global x48
    global d48
    global x48_0
    global x48_1
    global x48_2
    d48 = True
    def x48():
        e_48_7()
    def x48_0():
        e_48_6()
    def x48_1():
        e_48_5()
    def x48_2():
        e_48_3()
def up_49_0():
    global x49
    global d49
    d49 = False
    def x49():
        return
def up_49_1():
    global x49
    global d49
    global x49_0
    d49 = False
    def x49():
        e_49_1()
    def x49_0():
        return
def up_49_2():
    global x49
    global d49
    global x49_1
    d49 = False
    def x49():
        e_49_2()
    def x49_1():
        return
def up_49_3():
    global x49
    global d49
    global x49_0
    global x49_1
    d49 = True
    def x49():
        e_49_3()
    def x49_0():
        e_49_2()
    def x49_1():
        e_49_1()
def up_49_4():
    global x49
    global d49
    global x49_2
    d49 = False
    def x49():
        e_49_4()
    def x49_2():
        return
def up_49_5():
    global x49
    global d49
    global x49_0
    global x49_2
    d49 = True
    def x49():
        e_49_5()
    def x49_0():
        e_49_4()
    def x49_2():
        e_49_1()
def up_49_6():
    global x49
    global d49
    global x49_1
    global x49_2
    d49 = True
    def x49():
        e_49_6()
    def x49_1():
        e_49_4()
    def x49_2():
        e_49_2()
def up_49_7():
    global x49
    global d49
    global x49_0
    global x49_1
    global x49_2
    d49 = True
    def x49():
        e_49_7()
    def x49_0():
        e_49_6()
    def x49_1():
        e_49_5()
    def x49_2():
        e_49_3()
def up_49_8():
    global x49
    global d49
    global x49_3
    d49 = False
    def x49():
        e_49_8()
    def x49_3():
        return
def up_49_9():
    global x49
    global d49
    global x49_0
    global x49_3
    d49 = True
    def x49():
        e_49_9()
    def x49_0():
        e_49_8()
    def x49_3():
        e_49_1()
def up_49_10():
    global x49
    global d49
    global x49_1
    global x49_3
    d49 = True
    def x49():
        e_49_10()
    def x49_1():
        e_49_8()
    def x49_3():
        e_49_2()
def up_49_11():
    global x49
    global d49
    global x49_0
    global x49_1
    global x49_3
    d49 = True
    def x49():
        e_49_11()
    def x49_0():
        e_49_10()
    def x49_1():
        e_49_9()
    def x49_3():
        e_49_3()
def up_49_12():
    global x49
    global d49
    global x49_2
    global x49_3
    d49 = True
    def x49():
        e_49_12()
    def x49_2():
        e_49_8()
    def x49_3():
        e_49_4()
def up_49_13():
    global x49
    global d49
    global x49_0
    global x49_2
    global x49_3
    d49 = True
    def x49():
        e_49_13()
    def x49_0():
        e_49_12()
    def x49_2():
        e_49_9()
    def x49_3():
        e_49_5()
def up_49_14():
    global x49
    global d49
    global x49_1
    global x49_2
    global x49_3
    d49 = True
    def x49():
        e_49_14()
    def x49_1():
        e_49_12()
    def x49_2():
        e_49_10()
    def x49_3():
        e_49_6()
def up_49_15():
    global x49
    global d49
    global x49_0
    global x49_1
    global x49_2
    global x49_3
    d49 = True
    def x49():
        e_49_15()
    def x49_0():
        e_49_14()
    def x49_1():
        e_49_13()
    def x49_2():
        e_49_11()
    def x49_3():
        e_49_7()
def up_50_0():
    global x50
    global d50
    d50 = False
    def x50():
        return
def up_50_1():
    global x50
    global d50
    global x50_0
    d50 = False
    def x50():
        e_50_1()
    def x50_0():
        return
def up_50_2():
    global x50
    global d50
    global x50_1
    d50 = False
    def x50():
        e_50_2()
    def x50_1():
        return
def up_50_3():
    global x50
    global d50
    global x50_0
    global x50_1
    d50 = True
    def x50():
        e_50_3()
    def x50_0():
        e_50_2()
    def x50_1():
        e_50_1()
def up_50_4():
    global x50
    global d50
    global x50_2
    d50 = False
    def x50():
        e_50_4()
    def x50_2():
        return
def up_50_5():
    global x50
    global d50
    global x50_0
    global x50_2
    d50 = True
    def x50():
        e_50_5()
    def x50_0():
        e_50_4()
    def x50_2():
        e_50_1()
def up_50_6():
    global x50
    global d50
    global x50_1
    global x50_2
    d50 = True
    def x50():
        e_50_6()
    def x50_1():
        e_50_4()
    def x50_2():
        e_50_2()
def up_50_7():
    global x50
    global d50
    global x50_0
    global x50_1
    global x50_2
    d50 = True
    def x50():
        e_50_7()
    def x50_0():
        e_50_6()
    def x50_1():
        e_50_5()
    def x50_2():
        e_50_3()
def up_50_8():
    global x50
    global d50
    global x50_3
    d50 = False
    def x50():
        e_50_8()
    def x50_3():
        return
def up_50_9():
    global x50
    global d50
    global x50_0
    global x50_3
    d50 = True
    def x50():
        e_50_9()
    def x50_0():
        e_50_8()
    def x50_3():
        e_50_1()
def up_50_10():
    global x50
    global d50
    global x50_1
    global x50_3
    d50 = True
    def x50():
        e_50_10()
    def x50_1():
        e_50_8()
    def x50_3():
        e_50_2()
def up_50_11():
    global x50
    global d50
    global x50_0
    global x50_1
    global x50_3
    d50 = True
    def x50():
        e_50_11()
    def x50_0():
        e_50_10()
    def x50_1():
        e_50_9()
    def x50_3():
        e_50_3()
def up_50_12():
    global x50
    global d50
    global x50_2
    global x50_3
    d50 = True
    def x50():
        e_50_12()
    def x50_2():
        e_50_8()
    def x50_3():
        e_50_4()
def up_50_13():
    global x50
    global d50
    global x50_0
    global x50_2
    global x50_3
    d50 = True
    def x50():
        e_50_13()
    def x50_0():
        e_50_12()
    def x50_2():
        e_50_9()
    def x50_3():
        e_50_5()
def up_50_14():
    global x50
    global d50
    global x50_1
    global x50_2
    global x50_3
    d50 = True
    def x50():
        e_50_14()
    def x50_1():
        e_50_12()
    def x50_2():
        e_50_10()
    def x50_3():
        e_50_6()
def up_50_15():
    global x50
    global d50
    global x50_0
    global x50_1
    global x50_2
    global x50_3
    d50 = True
    def x50():
        e_50_15()
    def x50_0():
        e_50_14()
    def x50_1():
        e_50_13()
    def x50_2():
        e_50_11()
    def x50_3():
        e_50_7()
def up_51_0():
    global x51
    global d51
    d51 = False
    def x51():
        return
def up_51_1():
    global x51
    global d51
    global x51_0
    d51 = False
    def x51():
        e_51_1()
    def x51_0():
        return
def up_51_2():
    global x51
    global d51
    global x51_1
    d51 = False
    def x51():
        e_51_2()
    def x51_1():
        return
def up_51_3():
    global x51
    global d51
    global x51_0
    global x51_1
    d51 = True
    def x51():
        e_51_3()
    def x51_0():
        e_51_2()
    def x51_1():
        e_51_1()
def up_51_4():
    global x51
    global d51
    global x51_2
    d51 = False
    def x51():
        e_51_4()
    def x51_2():
        return
def up_51_5():
    global x51
    global d51
    global x51_0
    global x51_2
    d51 = True
    def x51():
        e_51_5()
    def x51_0():
        e_51_4()
    def x51_2():
        e_51_1()
def up_51_6():
    global x51
    global d51
    global x51_1
    global x51_2
    d51 = True
    def x51():
        e_51_6()
    def x51_1():
        e_51_4()
    def x51_2():
        e_51_2()
def up_51_7():
    global x51
    global d51
    global x51_0
    global x51_1
    global x51_2
    d51 = True
    def x51():
        e_51_7()
    def x51_0():
        e_51_6()
    def x51_1():
        e_51_5()
    def x51_2():
        e_51_3()
def up_51_8():
    global x51
    global d51
    global x51_3
    d51 = False
    def x51():
        e_51_8()
    def x51_3():
        return
def up_51_9():
    global x51
    global d51
    global x51_0
    global x51_3
    d51 = True
    def x51():
        e_51_9()
    def x51_0():
        e_51_8()
    def x51_3():
        e_51_1()
def up_51_10():
    global x51
    global d51
    global x51_1
    global x51_3
    d51 = True
    def x51():
        e_51_10()
    def x51_1():
        e_51_8()
    def x51_3():
        e_51_2()
def up_51_11():
    global x51
    global d51
    global x51_0
    global x51_1
    global x51_3
    d51 = True
    def x51():
        e_51_11()
    def x51_0():
        e_51_10()
    def x51_1():
        e_51_9()
    def x51_3():
        e_51_3()
def up_51_12():
    global x51
    global d51
    global x51_2
    global x51_3
    d51 = True
    def x51():
        e_51_12()
    def x51_2():
        e_51_8()
    def x51_3():
        e_51_4()
def up_51_13():
    global x51
    global d51
    global x51_0
    global x51_2
    global x51_3
    d51 = True
    def x51():
        e_51_13()
    def x51_0():
        e_51_12()
    def x51_2():
        e_51_9()
    def x51_3():
        e_51_5()
def up_51_14():
    global x51
    global d51
    global x51_1
    global x51_2
    global x51_3
    d51 = True
    def x51():
        e_51_14()
    def x51_1():
        e_51_12()
    def x51_2():
        e_51_10()
    def x51_3():
        e_51_6()
def up_51_15():
    global x51
    global d51
    global x51_0
    global x51_1
    global x51_2
    global x51_3
    d51 = True
    def x51():
        e_51_15()
    def x51_0():
        e_51_14()
    def x51_1():
        e_51_13()
    def x51_2():
        e_51_11()
    def x51_3():
        e_51_7()
def up_52_0():
    global x52
    global d52
    d52 = False
    def x52():
        return
def up_52_1():
    global x52
    global d52
    global x52_0
    d52 = False
    def x52():
        e_52_1()
    def x52_0():
        return
def up_52_2():
    global x52
    global d52
    global x52_1
    d52 = False
    def x52():
        e_52_2()
    def x52_1():
        return
def up_52_3():
    global x52
    global d52
    global x52_0
    global x52_1
    d52 = True
    def x52():
        e_52_3()
    def x52_0():
        e_52_2()
    def x52_1():
        e_52_1()
def up_52_4():
    global x52
    global d52
    global x52_2
    d52 = False
    def x52():
        e_52_4()
    def x52_2():
        return
def up_52_5():
    global x52
    global d52
    global x52_0
    global x52_2
    d52 = True
    def x52():
        e_52_5()
    def x52_0():
        e_52_4()
    def x52_2():
        e_52_1()
def up_52_6():
    global x52
    global d52
    global x52_1
    global x52_2
    d52 = True
    def x52():
        e_52_6()
    def x52_1():
        e_52_4()
    def x52_2():
        e_52_2()
def up_52_7():
    global x52
    global d52
    global x52_0
    global x52_1
    global x52_2
    d52 = True
    def x52():
        e_52_7()
    def x52_0():
        e_52_6()
    def x52_1():
        e_52_5()
    def x52_2():
        e_52_3()
def up_52_8():
    global x52
    global d52
    global x52_3
    d52 = False
    def x52():
        e_52_8()
    def x52_3():
        return
def up_52_9():
    global x52
    global d52
    global x52_0
    global x52_3
    d52 = True
    def x52():
        e_52_9()
    def x52_0():
        e_52_8()
    def x52_3():
        e_52_1()
def up_52_10():
    global x52
    global d52
    global x52_1
    global x52_3
    d52 = True
    def x52():
        e_52_10()
    def x52_1():
        e_52_8()
    def x52_3():
        e_52_2()
def up_52_11():
    global x52
    global d52
    global x52_0
    global x52_1
    global x52_3
    d52 = True
    def x52():
        e_52_11()
    def x52_0():
        e_52_10()
    def x52_1():
        e_52_9()
    def x52_3():
        e_52_3()
def up_52_12():
    global x52
    global d52
    global x52_2
    global x52_3
    d52 = True
    def x52():
        e_52_12()
    def x52_2():
        e_52_8()
    def x52_3():
        e_52_4()
def up_52_13():
    global x52
    global d52
    global x52_0
    global x52_2
    global x52_3
    d52 = True
    def x52():
        e_52_13()
    def x52_0():
        e_52_12()
    def x52_2():
        e_52_9()
    def x52_3():
        e_52_5()
def up_52_14():
    global x52
    global d52
    global x52_1
    global x52_2
    global x52_3
    d52 = True
    def x52():
        e_52_14()
    def x52_1():
        e_52_12()
    def x52_2():
        e_52_10()
    def x52_3():
        e_52_6()
def up_52_15():
    global x52
    global d52
    global x52_0
    global x52_1
    global x52_2
    global x52_3
    d52 = True
    def x52():
        e_52_15()
    def x52_0():
        e_52_14()
    def x52_1():
        e_52_13()
    def x52_2():
        e_52_11()
    def x52_3():
        e_52_7()
def up_53_0():
    global x53
    global d53
    d53 = False
    def x53():
        return
def up_53_1():
    global x53
    global d53
    global x53_0
    d53 = False
    def x53():
        e_53_1()
    def x53_0():
        return
def up_53_2():
    global x53
    global d53
    global x53_1
    d53 = False
    def x53():
        e_53_2()
    def x53_1():
        return
def up_53_3():
    global x53
    global d53
    global x53_0
    global x53_1
    d53 = True
    def x53():
        e_53_3()
    def x53_0():
        e_53_2()
    def x53_1():
        e_53_1()
def up_53_4():
    global x53
    global d53
    global x53_2
    d53 = False
    def x53():
        e_53_4()
    def x53_2():
        return
def up_53_5():
    global x53
    global d53
    global x53_0
    global x53_2
    d53 = True
    def x53():
        e_53_5()
    def x53_0():
        e_53_4()
    def x53_2():
        e_53_1()
def up_53_6():
    global x53
    global d53
    global x53_1
    global x53_2
    d53 = True
    def x53():
        e_53_6()
    def x53_1():
        e_53_4()
    def x53_2():
        e_53_2()
def up_53_7():
    global x53
    global d53
    global x53_0
    global x53_1
    global x53_2
    d53 = True
    def x53():
        e_53_7()
    def x53_0():
        e_53_6()
    def x53_1():
        e_53_5()
    def x53_2():
        e_53_3()
def up_53_8():
    global x53
    global d53
    global x53_3
    d53 = False
    def x53():
        e_53_8()
    def x53_3():
        return
def up_53_9():
    global x53
    global d53
    global x53_0
    global x53_3
    d53 = True
    def x53():
        e_53_9()
    def x53_0():
        e_53_8()
    def x53_3():
        e_53_1()
def up_53_10():
    global x53
    global d53
    global x53_1
    global x53_3
    d53 = True
    def x53():
        e_53_10()
    def x53_1():
        e_53_8()
    def x53_3():
        e_53_2()
def up_53_11():
    global x53
    global d53
    global x53_0
    global x53_1
    global x53_3
    d53 = True
    def x53():
        e_53_11()
    def x53_0():
        e_53_10()
    def x53_1():
        e_53_9()
    def x53_3():
        e_53_3()
def up_53_12():
    global x53
    global d53
    global x53_2
    global x53_3
    d53 = True
    def x53():
        e_53_12()
    def x53_2():
        e_53_8()
    def x53_3():
        e_53_4()
def up_53_13():
    global x53
    global d53
    global x53_0
    global x53_2
    global x53_3
    d53 = True
    def x53():
        e_53_13()
    def x53_0():
        e_53_12()
    def x53_2():
        e_53_9()
    def x53_3():
        e_53_5()
def up_53_14():
    global x53
    global d53
    global x53_1
    global x53_2
    global x53_3
    d53 = True
    def x53():
        e_53_14()
    def x53_1():
        e_53_12()
    def x53_2():
        e_53_10()
    def x53_3():
        e_53_6()
def up_53_15():
    global x53
    global d53
    global x53_0
    global x53_1
    global x53_2
    global x53_3
    d53 = True
    def x53():
        e_53_15()
    def x53_0():
        e_53_14()
    def x53_1():
        e_53_13()
    def x53_2():
        e_53_11()
    def x53_3():
        e_53_7()
def up_54_0():
    global x54
    global d54
    d54 = False
    def x54():
        return
def up_54_1():
    global x54
    global d54
    global x54_0
    d54 = False
    def x54():
        e_54_1()
    def x54_0():
        return
def up_54_2():
    global x54
    global d54
    global x54_1
    d54 = False
    def x54():
        e_54_2()
    def x54_1():
        return
def up_54_3():
    global x54
    global d54
    global x54_0
    global x54_1
    d54 = True
    def x54():
        e_54_3()
    def x54_0():
        e_54_2()
    def x54_1():
        e_54_1()
def up_54_4():
    global x54
    global d54
    global x54_2
    d54 = False
    def x54():
        e_54_4()
    def x54_2():
        return
def up_54_5():
    global x54
    global d54
    global x54_0
    global x54_2
    d54 = True
    def x54():
        e_54_5()
    def x54_0():
        e_54_4()
    def x54_2():
        e_54_1()
def up_54_6():
    global x54
    global d54
    global x54_1
    global x54_2
    d54 = True
    def x54():
        e_54_6()
    def x54_1():
        e_54_4()
    def x54_2():
        e_54_2()
def up_54_7():
    global x54
    global d54
    global x54_0
    global x54_1
    global x54_2
    d54 = True
    def x54():
        e_54_7()
    def x54_0():
        e_54_6()
    def x54_1():
        e_54_5()
    def x54_2():
        e_54_3()
def up_54_8():
    global x54
    global d54
    global x54_3
    d54 = False
    def x54():
        e_54_8()
    def x54_3():
        return
def up_54_9():
    global x54
    global d54
    global x54_0
    global x54_3
    d54 = True
    def x54():
        e_54_9()
    def x54_0():
        e_54_8()
    def x54_3():
        e_54_1()
def up_54_10():
    global x54
    global d54
    global x54_1
    global x54_3
    d54 = True
    def x54():
        e_54_10()
    def x54_1():
        e_54_8()
    def x54_3():
        e_54_2()
def up_54_11():
    global x54
    global d54
    global x54_0
    global x54_1
    global x54_3
    d54 = True
    def x54():
        e_54_11()
    def x54_0():
        e_54_10()
    def x54_1():
        e_54_9()
    def x54_3():
        e_54_3()
def up_54_12():
    global x54
    global d54
    global x54_2
    global x54_3
    d54 = True
    def x54():
        e_54_12()
    def x54_2():
        e_54_8()
    def x54_3():
        e_54_4()
def up_54_13():
    global x54
    global d54
    global x54_0
    global x54_2
    global x54_3
    d54 = True
    def x54():
        e_54_13()
    def x54_0():
        e_54_12()
    def x54_2():
        e_54_9()
    def x54_3():
        e_54_5()
def up_54_14():
    global x54
    global d54
    global x54_1
    global x54_2
    global x54_3
    d54 = True
    def x54():
        e_54_14()
    def x54_1():
        e_54_12()
    def x54_2():
        e_54_10()
    def x54_3():
        e_54_6()
def up_54_15():
    global x54
    global d54
    global x54_0
    global x54_1
    global x54_2
    global x54_3
    d54 = True
    def x54():
        e_54_15()
    def x54_0():
        e_54_14()
    def x54_1():
        e_54_13()
    def x54_2():
        e_54_11()
    def x54_3():
        e_54_7()
def up_55_0():
    global x55
    global d55
    d55 = False
    def x55():
        return
def up_55_1():
    global x55
    global d55
    global x55_0
    d55 = False
    def x55():
        e_55_1()
    def x55_0():
        return
def up_55_4():
    global x55
    global d55
    global x55_2
    d55 = False
    def x55():
        e_55_4()
    def x55_2():
        return
def up_55_5():
    global x55
    global d55
    global x55_0
    global x55_2
    d55 = True
    def x55():
        e_55_5()
    def x55_0():
        e_55_4()
    def x55_2():
        e_55_1()
def up_55_8():
    global x55
    global d55
    global x55_3
    d55 = False
    def x55():
        e_55_8()
    def x55_3():
        return
def up_55_9():
    global x55
    global d55
    global x55_0
    global x55_3
    d55 = True
    def x55():
        e_55_9()
    def x55_0():
        e_55_8()
    def x55_3():
        e_55_1()
def up_55_12():
    global x55
    global d55
    global x55_2
    global x55_3
    d55 = True
    def x55():
        e_55_12()
    def x55_2():
        e_55_8()
    def x55_3():
        e_55_4()
def up_55_13():
    global x55
    global d55
    global x55_0
    global x55_2
    global x55_3
    d55 = True
    def x55():
        e_55_13()
    def x55_0():
        e_55_12()
    def x55_2():
        e_55_9()
    def x55_3():
        e_55_5()
def up_56_0():
    global x56
    global d56
    d56 = False
    def x56():
        return
def up_56_2():
    global x56
    global d56
    global x56_1
    d56 = False
    def x56():
        e_56_2()
    def x56_1():
        return
def up_56_4():
    global x56
    global d56
    global x56_2
    d56 = False
    def x56():
        e_56_4()
    def x56_2():
        return
def up_56_6():
    global x56
    global d56
    global x56_1
    global x56_2
    d56 = True
    def x56():
        e_56_6()
    def x56_1():
        e_56_4()
    def x56_2():
        e_56_2()
def up_57_0():
    global x57
    global d57
    d57 = False
    def x57():
        return
def up_57_2():
    global x57
    global d57
    global x57_1
    d57 = False
    def x57():
        e_57_2()
    def x57_1():
        return
def up_57_4():
    global x57
    global d57
    global x57_2
    d57 = False
    def x57():
        e_57_4()
    def x57_2():
        return
def up_57_6():
    global x57
    global d57
    global x57_1
    global x57_2
    d57 = True
    def x57():
        e_57_6()
    def x57_1():
        e_57_4()
    def x57_2():
        e_57_2()
def up_57_8():
    global x57
    global d57
    global x57_3
    d57 = False
    def x57():
        e_57_8()
    def x57_3():
        return
def up_57_10():
    global x57
    global d57
    global x57_1
    global x57_3
    d57 = True
    def x57():
        e_57_10()
    def x57_1():
        e_57_8()
    def x57_3():
        e_57_2()
def up_57_12():
    global x57
    global d57
    global x57_2
    global x57_3
    d57 = True
    def x57():
        e_57_12()
    def x57_2():
        e_57_8()
    def x57_3():
        e_57_4()
def up_57_14():
    global x57
    global d57
    global x57_1
    global x57_2
    global x57_3
    d57 = True
    def x57():
        e_57_14()
    def x57_1():
        e_57_12()
    def x57_2():
        e_57_10()
    def x57_3():
        e_57_6()
def up_58_0():
    global x58
    global d58
    d58 = False
    def x58():
        return
def up_58_2():
    global x58
    global d58
    global x58_1
    d58 = False
    def x58():
        e_58_2()
    def x58_1():
        return
def up_58_4():
    global x58
    global d58
    global x58_2
    d58 = False
    def x58():
        e_58_4()
    def x58_2():
        return
def up_58_6():
    global x58
    global d58
    global x58_1
    global x58_2
    d58 = True
    def x58():
        e_58_6()
    def x58_1():
        e_58_4()
    def x58_2():
        e_58_2()
def up_58_8():
    global x58
    global d58
    global x58_3
    d58 = False
    def x58():
        e_58_8()
    def x58_3():
        return
def up_58_10():
    global x58
    global d58
    global x58_1
    global x58_3
    d58 = True
    def x58():
        e_58_10()
    def x58_1():
        e_58_8()
    def x58_3():
        e_58_2()
def up_58_12():
    global x58
    global d58
    global x58_2
    global x58_3
    d58 = True
    def x58():
        e_58_12()
    def x58_2():
        e_58_8()
    def x58_3():
        e_58_4()
def up_58_14():
    global x58
    global d58
    global x58_1
    global x58_2
    global x58_3
    d58 = True
    def x58():
        e_58_14()
    def x58_1():
        e_58_12()
    def x58_2():
        e_58_10()
    def x58_3():
        e_58_6()
def up_59_0():
    global x59
    global d59
    d59 = False
    def x59():
        return
def up_59_2():
    global x59
    global d59
    global x59_1
    d59 = False
    def x59():
        e_59_2()
    def x59_1():
        return
def up_59_4():
    global x59
    global d59
    global x59_2
    d59 = False
    def x59():
        e_59_4()
    def x59_2():
        return
def up_59_6():
    global x59
    global d59
    global x59_1
    global x59_2
    d59 = True
    def x59():
        e_59_6()
    def x59_1():
        e_59_4()
    def x59_2():
        e_59_2()
def up_59_8():
    global x59
    global d59
    global x59_3
    d59 = False
    def x59():
        e_59_8()
    def x59_3():
        return
def up_59_10():
    global x59
    global d59
    global x59_1
    global x59_3
    d59 = True
    def x59():
        e_59_10()
    def x59_1():
        e_59_8()
    def x59_3():
        e_59_2()
def up_59_12():
    global x59
    global d59
    global x59_2
    global x59_3
    d59 = True
    def x59():
        e_59_12()
    def x59_2():
        e_59_8()
    def x59_3():
        e_59_4()
def up_59_14():
    global x59
    global d59
    global x59_1
    global x59_2
    global x59_3
    d59 = True
    def x59():
        e_59_14()
    def x59_1():
        e_59_12()
    def x59_2():
        e_59_10()
    def x59_3():
        e_59_6()
def up_60_0():
    global x60
    global d60
    d60 = False
    def x60():
        return
def up_60_2():
    global x60
    global d60
    global x60_1
    d60 = False
    def x60():
        e_60_2()
    def x60_1():
        return
def up_60_4():
    global x60
    global d60
    global x60_2
    d60 = False
    def x60():
        e_60_4()
    def x60_2():
        return
def up_60_6():
    global x60
    global d60
    global x60_1
    global x60_2
    d60 = True
    def x60():
        e_60_6()
    def x60_1():
        e_60_4()
    def x60_2():
        e_60_2()
def up_60_8():
    global x60
    global d60
    global x60_3
    d60 = False
    def x60():
        e_60_8()
    def x60_3():
        return
def up_60_10():
    global x60
    global d60
    global x60_1
    global x60_3
    d60 = True
    def x60():
        e_60_10()
    def x60_1():
        e_60_8()
    def x60_3():
        e_60_2()
def up_60_12():
    global x60
    global d60
    global x60_2
    global x60_3
    d60 = True
    def x60():
        e_60_12()
    def x60_2():
        e_60_8()
    def x60_3():
        e_60_4()
def up_60_14():
    global x60
    global d60
    global x60_1
    global x60_2
    global x60_3
    d60 = True
    def x60():
        e_60_14()
    def x60_1():
        e_60_12()
    def x60_2():
        e_60_10()
    def x60_3():
        e_60_6()
def up_61_0():
    global x61
    global d61
    d61 = False
    def x61():
        return
def up_61_2():
    global x61
    global d61
    global x61_1
    d61 = False
    def x61():
        e_61_2()
    def x61_1():
        return
def up_61_4():
    global x61
    global d61
    global x61_2
    d61 = False
    def x61():
        e_61_4()
    def x61_2():
        return
def up_61_6():
    global x61
    global d61
    global x61_1
    global x61_2
    d61 = True
    def x61():
        e_61_6()
    def x61_1():
        e_61_4()
    def x61_2():
        e_61_2()
def up_61_8():
    global x61
    global d61
    global x61_3
    d61 = False
    def x61():
        e_61_8()
    def x61_3():
        return
def up_61_10():
    global x61
    global d61
    global x61_1
    global x61_3
    d61 = True
    def x61():
        e_61_10()
    def x61_1():
        e_61_8()
    def x61_3():
        e_61_2()
def up_61_12():
    global x61
    global d61
    global x61_2
    global x61_3
    d61 = True
    def x61():
        e_61_12()
    def x61_2():
        e_61_8()
    def x61_3():
        e_61_4()
def up_61_14():
    global x61
    global d61
    global x61_1
    global x61_2
    global x61_3
    d61 = True
    def x61():
        e_61_14()
    def x61_1():
        e_61_12()
    def x61_2():
        e_61_10()
    def x61_3():
        e_61_6()
def up_62_0():
    global x62
    global d62
    d62 = False
    def x62():
        return
def up_62_2():
    global x62
    global d62
    global x62_1
    d62 = False
    def x62():
        e_62_2()
    def x62_1():
        return
def up_62_4():
    global x62
    global d62
    global x62_2
    d62 = False
    def x62():
        e_62_4()
    def x62_2():
        return
def up_62_6():
    global x62
    global d62
    global x62_1
    global x62_2
    d62 = True
    def x62():
        e_62_6()
    def x62_1():
        e_62_4()
    def x62_2():
        e_62_2()
def up_62_8():
    global x62
    global d62
    global x62_3
    d62 = False
    def x62():
        e_62_8()
    def x62_3():
        return
def up_62_10():
    global x62
    global d62
    global x62_1
    global x62_3
    d62 = True
    def x62():
        e_62_10()
    def x62_1():
        e_62_8()
    def x62_3():
        e_62_2()
def up_62_12():
    global x62
    global d62
    global x62_2
    global x62_3
    d62 = True
    def x62():
        e_62_12()
    def x62_2():
        e_62_8()
    def x62_3():
        e_62_4()
def up_62_14():
    global x62
    global d62
    global x62_1
    global x62_2
    global x62_3
    d62 = True
    def x62():
        e_62_14()
    def x62_1():
        e_62_12()
    def x62_2():
        e_62_10()
    def x62_3():
        e_62_6()
def up_63_0():
    global x63
    global d63
    d63 = False
    def x63():
        return
def up_63_4():
    global x63
    global d63
    global x63_2
    d63 = False
    def x63():
        e_63_4()
    def x63_2():
        return
def up_63_8():
    global x63
    global d63
    global x63_3
    d63 = False
    def x63():
        e_63_8()
    def x63_3():
        return
def up_63_12():
    global x63
    global d63
    global x63_2
    global x63_3
    d63 = True
    def x63():
        e_63_12()
    def x63_2():
        e_63_8()
    def x63_3():
        e_63_4()
UPD_U = (
    (up_0_0, up_0_1, up_0_2, up_0_3),
    (up_1_0, up_1_1, up_1_2, up_1_3, None, None, None, None, up_1_8, up_1_9, up_1_10, up_1_11),
    (up_2_0, up_2_1, up_2_2, up_2_3, None, None, None, None, up_2_8, up_2_9, up_2_10, up_2_11),
    (up_3_0, up_3_1, up_3_2, up_3_3, None, None, None, None, up_3_8, up_3_9, up_3_10, up_3_11),
    (up_4_0, up_4_1, up_4_2, up_4_3, None, None, None, None, up_4_8, up_4_9, up_4_10, up_4_11),
    (up_5_0, up_5_1, up_5_2, up_5_3, None, None, None, None, up_5_8, up_5_9, up_5_10, up_5_11),
    (up_6_0, up_6_1, up_6_2, up_6_3, None, None, None, None, up_6_8, up_6_9, up_6_10, up_6_11),
    (up_7_0, up_7_1, None, None, None, None, None, None, up_7_8, up_7_9),
    (up_8_0, up_8_1, up_8_2, up_8_3, up_8_4, up_8_5, up_8_6, up_8_7),
    (up_9_0, up_9_1, up_9_2, up_9_3, up_9_4, up_9_5, up_9_6, up_9_7, up_9_8, up_9_9, up_9_10, up_9_11, up_9_12, up_9_13, up_9_14, up_9_15),
    (up_10_0, up_10_1, up_10_2, up_10_3, up_10_4, up_10_5, up_10_6, up_10_7, up_10_8, up_10_9, up_10_10, up_10_11, up_10_12, up_10_13, up_10_14, up_10_15),
    (up_11_0, up_11_1, up_11_2, up_11_3, up_11_4, up_11_5, up_11_6, up_11_7, up_11_8, up_11_9, up_11_10, up_11_11, up_11_12, up_11_13, up_11_14, up_11_15),
    (up_12_0, up_12_1, up_12_2, up_12_3, up_12_4, up_12_5, up_12_6, up_12_7, up_12_8, up_12_9, up_12_10, up_12_11, up_12_12, up_12_13, up_12_14, up_12_15),
    (up_13_0, up_13_1, up_13_2, up_13_3, up_13_4, up_13_5, up_13_6, up_13_7, up_13_8, up_13_9, up_13_10, up_13_11, up_13_12, up_13_13, up_13_14, up_13_15),
    (up_14_0, up_14_1, up_14_2, up_14_3, up_14_4, up_14_5, up_14_6, up_14_7, up_14_8, up_14_9, up_14_10, up_14_11, up_14_12, up_14_13, up_14_14, up_14_15),
    (up_15_0, up_15_1, None, None, up_15_4, up_15_5, None, None, up_15_8, up_15_9, None, None, up_15_12, up_15_13),
    (up_16_0, up_16_1, up_16_2, up_16_3, up_16_4, up_16_5, up_16_6, up_16_7),
    (up_17_0, up_17_1, up_17_2, up_17_3, up_17_4, up_17_5, up_17_6, up_17_7, up_17_8, up_17_9, up_17_10, up_17_11, up_17_12, up_17_13, up_17_14, up_17_15),
    (up_18_0, up_18_1, up_18_2, up_18_3, up_18_4, up_18_5, up_18_6, up_18_7, up_18_8, up_18_9, up_18_10, up_18_11, up_18_12, up_18_13, up_18_14, up_18_15),
    (up_19_0, up_19_1, up_19_2, up_19_3, up_19_4, up_19_5, up_19_6, up_19_7, up_19_8, up_19_9, up_19_10, up_19_11, up_19_12, up_19_13, up_19_14, up_19_15),
    (up_20_0, up_20_1, up_20_2, up_20_3, up_20_4, up_20_5, up_20_6, up_20_7, up_20_8, up_20_9, up_20_10, up_20_11, up_20_12, up_20_13, up_20_14, up_20_15),
    (up_21_0, up_21_1, up_21_2, up_21_3, up_21_4, up_21_5, up_21_6, up_21_7, up_21_8, up_21_9, up_21_10, up_21_11, up_21_12, up_21_13, up_21_14, up_21_15),
    (up_22_0, up_22_1, up_22_2, up_22_3, up_22_4, up_22_5, up_22_6, up_22_7, up_22_8, up_22_9, up_22_10, up_22_11, up_22_12, up_22_13, up_22_14, up_22_15),
    (up_23_0, up_23_1, None, None, up_23_4, up_23_5, None, None, up_23_8, up_23_9, None, None, up_23_12, up_23_13),
    (up_24_0, up_24_1, up_24_2, up_24_3, up_24_4, up_24_5, up_24_6, up_24_7),
    (up_25_0, up_25_1, up_25_2, up_25_3, up_25_4, up_25_5, up_25_6, up_25_7, up_25_8, up_25_9, up_25_10, up_25_11, up_25_12, up_25_13, up_25_14, up_25_15),
    (up_26_0, up_26_1, up_26_2, up_26_3, up_26_4, up_26_5, up_26_6, up_26_7, up_26_8, up_26_9, up_26_10, up_26_11, up_26_12, up_26_13, up_26_14, up_26_15),
    (up_27_0, up_27_1, up_27_2, up_27_3, up_27_4, up_27_5, up_27_6, up_27_7, up_27_8, up_27_9, up_27_10, up_27_11, up_27_12, up_27_13, up_27_14, up_27_15),
    (up_28_0, up_28_1, up_28_2, up_28_3, up_28_4, up_28_5, up_28_6, up_28_7, up_28_8, up_28_9, up_28_10, up_28_11, up_28_12, up_28_13, up_28_14, up_28_15),
    (up_29_0, up_29_1, up_29_2, up_29_3, up_29_4, up_29_5, up_29_6, up_29_7, up_29_8, up_29_9, up_29_10, up_29_11, up_29_12, up_29_13, up_29_14, up_29_15),
    (up_30_0, up_30_1, up_30_2, up_30_3, up_30_4, up_30_5, up_30_6, up_30_7, up_30_8, up_30_9, up_30_10, up_30_11, up_30_12, up_30_13, up_30_14, up_30_15),
    (up_31_0, up_31_1, None, None, up_31_4, up_31_5, None, None, up_31_8, up_31_9, None, None, up_31_12, up_31_13),
    (up_32_0, up_32_1, up_32_2, up_32_3, up_32_4, up_32_5, up_32_6, up_32_7),
    (up_33_0, up_33_1, up_33_2, up_33_3, up_33_4, up_33_5, up_33_6, up_33_7, up_33_8, up_33_9, up_33_10, up_33_11, up_33_12, up_33_13, up_33_14, up_33_15),
    (up_34_0, up_34_1, up_34_2, up_34_3, up_34_4, up_34_5, up_34_6, up_34_7, up_34_8, up_34_9, up_34_10, up_34_11, up_34_12, up_34_13, up_34_14, up_34_15),
    (up_35_0, up_35_1, up_35_2, up_35_3, up_35_4, up_35_5, up_35_6, up_35_7, up_35_8, up_35_9, up_35_10, up_35_11, up_35_12, up_35_13, up_35_14, up_35_15),
    (up_36_0, up_36_1, up_36_2, up_36_3, up_36_4, up_36_5, up_36_6, up_36_7, up_36_8, up_36_9, up_36_10, up_36_11, up_36_12, up_36_13, up_36_14, up_36_15),
    (up_37_0, up_37_1, up_37_2, up_37_3, up_37_4, up_37_5, up_37_6, up_37_7, up_37_8, up_37_9, up_37_10, up_37_11, up_37_12, up_37_13, up_37_14, up_37_15),
    (up_38_0, up_38_1, up_38_2, up_38_3, up_38_4, up_38_5, up_38_6, up_38_7, up_38_8, up_38_9, up_38_10, up_38_11, up_38_12, up_38_13, up_38_14, up_38_15),
    (up_39_0, up_39_1, None, None, up_39_4, up_39_5, None, None, up_39_8, up_39_9, None, None, up_39_12, up_39_13),
    (up_40_0, up_40_1, up_40_2, up_40_3, up_40_4, up_40_5, up_40_6, up_40_7),
    (up_41_0, up_41_1, up_41_2, up_41_3, up_41_4, up_41_5, up_41_6, up_41_7, up_41_8, up_41_9, up_41_10, up_41_11, up_41_12, up_41_13, up_41_14, up_41_15),
    (up_42_0, up_42_1, up_42_2, up_42_3, up_42_4, up_42_5, up_42_6, up_42_7, up_42_8, up_42_9, up_42_10, up_42_11, up_42_12, up_42_13, up_42_14, up_42_15),
    (up_43_0, up_43_1, up_43_2, up_43_3, up_43_4, up_43_5, up_43_6, up_43_7, up_43_8, up_43_9, up_43_10, up_43_11, up_43_12, up_43_13, up_43_14, up_43_15),
    (up_44_0, up_44_1, up_44_2, up_44_3, up_44_4, up_44_5, up_44_6, up_44_7, up_44_8, up_44_9, up_44_10, up_44_11, up_44_12, up_44_13, up_44_14, up_44_15),
    (up_45_0, up_45_1, up_45_2, up_45_3, up_45_4, up_45_5, up_45_6, up_45_7, up_45_8, up_45_9, up_45_10, up_45_11, up_45_12, up_45_13, up_45_14, up_45_15),
    (up_46_0, up_46_1, up_46_2, up_46_3, up_46_4, up_46_5, up_46_6, up_46_7, up_46_8, up_46_9, up_46_10, up_46_11, up_46_12, up_46_13, up_46_14, up_46_15),
    (up_47_0, up_47_1, None, None, up_47_4, up_47_5, None, None, up_47_8, up_47_9, None, None, up_47_12, up_47_13),
    (up_48_0, up_48_1, up_48_2, up_48_3, up_48_4, up_48_5, up_48_6, up_48_7),
    (up_49_0, up_49_1, up_49_2, up_49_3, up_49_4, up_49_5, up_49_6, up_49_7, up_49_8, up_49_9, up_49_10, up_49_11, up_49_12, up_49_13, up_49_14, up_49_15),
    (up_50_0, up_50_1, up_50_2, up_50_3, up_50_4, up_50_5, up_50_6, up_50_7, up_50_8, up_50_9, up_50_10, up_50_11, up_50_12, up_50_13, up_50_14, up_50_15),
    (up_51_0, up_51_1, up_51_2, up_51_3, up_51_4, up_51_5, up_51_6, up_51_7, up_51_8, up_51_9, up_51_10, up_51_11, up_51_12, up_51_13, up_51_14, up_51_15),
    (up_52_0, up_52_1, up_52_2, up_52_3, up_52_4, up_52_5, up_52_6, up_52_7, up_52_8, up_52_9, up_52_10, up_52_11, up_52_12, up_52_13, up_52_14, up_52_15),
    (up_53_0, up_53_1, up_53_2, up_53_3, up_53_4, up_53_5, up_53_6, up_53_7, up_53_8, up_53_9, up_53_10, up_53_11, up_53_12, up_53_13, up_53_14, up_53_15),
    (up_54_0, up_54_1, up_54_2, up_54_3, up_54_4, up_54_5, up_54_6, up_54_7, up_54_8, up_54_9, up_54_10, up_54_11, up_54_12, up_54_13, up_54_14, up_54_15),
    (up_55_0, up_55_1, None, None, up_55_4, up_55_5, None, None, up_55_8, up_55_9, None, None, up_55_12, up_55_13),
    (up_56_0, None, up_56_2, None, up_56_4, None, up_56_6),
    (up_57_0, None, up_57_2, None, up_57_4, None, up_57_6, None, up_57_8, None, up_57_10, None, up_57_12, None, up_57_14),
    (up_58_0, None, up_58_2, None, up_58_4, None, up_58_6, None, up_58_8, None, up_58_10, None, up_58_12, None, up_58_14),
    (up_59_0, None, up_59_2, None, up_59_4, None, up_59_6, None, up_59_8, None, up_59_10, None, up_59_12, None, up_59_14),
    (up_60_0, None, up_60_2, None, up_60_4, None, up_60_6, None, up_60_8, None, up_60_10, None, up_60_12, None, up_60_14),
    (up_61_0, None, up_61_2, None, up_61_4, None, up_61_6, None, up_61_8, None, up_61_10, None, up_61_12, None, up_61_14),
    (up_62_0, None, up_62_2, None, up_62_4, None, up_62_6, None, up_62_8, None, up_62_10, None, up_62_12, None, up_62_14),
    (up_63_0, None, None, None, up_63_4, None, None, None, up_63_8, None, None, None, up_63_12),
)

def sd_0():
    global v0
    global p0
    v0 = False
    p0 = hit_goal
    x0()
def sd_1():
    global v1
    global p1
    v1 = False
    p1 = hit_goal
    x1()
def sd_2():
    global v2
    global p2
    v2 = False
    p2 = hit_goal
    x2()
def sd_3():
    global v3
    global p3
    v3 = False
    p3 = hit_goal
    x3()
def sd_4():
    global v4
    global p4
    v4 = False
    p4 = hit_goal
    x4()
def sd_5():
    global v5
    global p5
    v5 = False
    p5 = hit_goal
    x5()
def sd_6():
    global v6
    global p6
    v6 = False
    p6 = hit_goal
    x6()
def sd_7():
    global v7
    global p7
    v7 = False
    p7 = hit_goal
    x7()
def sd_8():
    global v8
    global p8
    v8 = False
    p8 = hit_goal
    x8()
def sd_9():
    global v9
    global p9
    v9 = False
    p9 = hit_goal
    x9()
def sd_10():
    global v10
    global p10
    v10 = False
    p10 = hit_goal
    x10()
def sd_11():
    global v11
    global p11
    v11 = False
    p11 = hit_goal
    x11()
def sd_12():
    global v12
    global p12
    v12 = False
    p12 = hit_goal
    x12()
def sd_13():
    global v13
    global p13
    v13 = False
    p13 = hit_goal
    x13()
def sd_14():
    global v14
    global p14
    v14 = False
    p14 = hit_goal
    x14()
def sd_15():
    global v15
    global p15
    v15 = False
    p15 = hit_goal
    x15()
def sd_16():
    global v16
    global p16
    v16 = False
    p16 = hit_goal
    x16()
def sd_17():
    global v17
    global p17
    v17 = False
    p17 = hit_goal
    x17()
def sd_18():
    global v18
    global p18
    v18 = False
    p18 = hit_goal
    x18()
def sd_19():
    global v19
    global p19
    v19 = False
    p19 = hit_goal
    x19()
def sd_20():
    global v20
    global p20
    v20 = False
    p20 = hit_goal
    x20()
def sd_21():
    global v21
    global p21
    v21 = False
    p21 = hit_goal
    x21()
def sd_22():
    global v22
    global p22
    v22 = False
    p22 = hit_goal
    x22()
def sd_23():
    global v23
    global p23
    v23 = False
    p23 = hit_goal
    x23()
def sd_24():
    global v24
    global p24
    v24 = False
    p24 = hit_goal
    x24()
def sd_25():
    global v25
    global p25
    v25 = False
    p25 = hit_goal
    x25()
def sd_26():
    global v26
    global p26
    v26 = False
    p26 = hit_goal
    x26()
def sd_27():
    global v27
    global p27
    v27 = False
    p27 = hit_goal
    x27()
def sd_28():
    global v28
    global p28
    v28 = False
    p28 = hit_goal
    x28()
def sd_29():
    global v29
    global p29
    v29 = False
    p29 = hit_goal
    x29()
def sd_30():
    global v30
    global p30
    v30 = False
    p30 = hit_goal
    x30()
def sd_31():
    global v31
    global p31
    v31 = False
    p31 = hit_goal
    x31()
def sd_32():
    global v32
    global p32
    v32 = False
    p32 = hit_goal
    x32()
def sd_33():
    global v33
    global p33
    v33 = False
    p33 = hit_goal
    x33()
def sd_34():
    global v34
    global p34
    v34 = False
    p34 = hit_goal
    x34()
def sd_35():
    global v35
    global p35
    v35 = False
    p35 = hit_goal
    x35()
def sd_36():
    global v36
    global p36
    v36 = False
    p36 = hit_goal
    x36()
def sd_37():
    global v37
    global p37
    v37 = False
    p37 = hit_goal
    x37()
def sd_38():
    global v38
    global p38
    v38 = False
    p38 = hit_goal
    x38()
def sd_39():
    global v39
    global p39
    v39 = False
    p39 = hit_goal
    x39()
def sd_40():
    global v40
    global p40
    v40 = False
    p40 = hit_goal
    x40()
def sd_41():
    global v41
    global p41
    v41 = False
    p41 = hit_goal
    x41()
def sd_42():
    global v42
    global p42
    v42 = False
    p42 = hit_goal
    x42()
def sd_43():
    global v43
    global p43
    v43 = False
    p43 = hit_goal
    x43()
def sd_44():
    global v44
    global p44
    v44 = False
    p44 = hit_goal
    x44()
def sd_45():
    global v45
    global p45
    v45 = False
    p45 = hit_goal
    x45()
def sd_46():
    global v46
    global p46
    v46 = False
    p46 = hit_goal
    x46()
def sd_47():
    global v47
    global p47
    v47 = False
    p47 = hit_goal
    x47()
def sd_48():
    global v48
    global p48
    v48 = False
    p48 = hit_goal
    x48()
def sd_49():
    global v49
    global p49
    v49 = False
    p49 = hit_goal
    x49()
def sd_50():
    global v50
    global p50
    v50 = False
    p50 = hit_goal
    x50()
def sd_51():
    global v51
    global p51
    v51 = False
    p51 = hit_goal
    x51()
def sd_52():
    global v52
    global p52
    v52 = False
    p52 = hit_goal
    x52()
def sd_53():
    global v53
    global p53
    v53 = False
    p53 = hit_goal
    x53()
def sd_54():
    global v54
    global p54
    v54 = False
    p54 = hit_goal
    x54()
def sd_55():
    global v55
    global p55
    v55 = False
    p55 = hit_goal
    x55()
def sd_56():
    global v56
    global p56
    v56 = False
    p56 = hit_goal
    x56()
def sd_57():
    global v57
    global p57
    v57 = False
    p57 = hit_goal
    x57()
def sd_58():
    global v58
    global p58
    v58 = False
    p58 = hit_goal
    x58()
def sd_59():
    global v59
    global p59
    v59 = False
    p59 = hit_goal
    x59()
def sd_60():
    global v60
    global p60
    v60 = False
    p60 = hit_goal
    x60()
def sd_61():
    global v61
    global p61
    v61 = False
    p61 = hit_goal
    x61()
def sd_62():
    global v62
    global p62
    v62 = False
    p62 = hit_goal
    x62()
def sd_63():
    global v63
    global p63
    v63 = False
    p63 = hit_goal
    x63()
START_DST = (sd_0, sd_1, sd_2, sd_3, sd_4, sd_5, sd_6, sd_7, sd_8, sd_9, sd_10, sd_11, sd_12, sd_13, sd_14, sd_15, sd_16, sd_17, sd_18, sd_19, sd_20, sd_21, sd_22, sd_23, sd_24, sd_25, sd_26, sd_27, sd_28, sd_29, sd_30, sd_31, sd_32, sd_33, sd_34, sd_35, sd_36, sd_37, sd_38, sd_39, sd_40, sd_41, sd_42, sd_43, sd_44, sd_45, sd_46, sd_47, sd_48, sd_49, sd_50, sd_51, sd_52, sd_53, sd_54, sd_55, sd_56, sd_57, sd_58, sd_59, sd_60, sd_61, sd_62, sd_63)
def ab_0():
    global v0
    global x0_0
    global x0_1
    v0 = True
    def x0_0():
        stop_bfs()
    def x0_1():
        stop_bfs()
    bxy_0()
def ab_1():
    global v1
    global x1_0
    global x1_1
    global x1_3
    v1 = True
    def x1_0():
        stop_bfs()
    def x1_1():
        stop_bfs()
    def x1_3():
        stop_bfs()
    bxy_1()
def ab_2():
    global v2
    global x2_0
    global x2_1
    global x2_3
    v2 = True
    def x2_0():
        stop_bfs()
    def x2_1():
        stop_bfs()
    def x2_3():
        stop_bfs()
    bxy_2()
def ab_3():
    global v3
    global x3_0
    global x3_1
    global x3_3
    v3 = True
    def x3_0():
        stop_bfs()
    def x3_1():
        stop_bfs()
    def x3_3():
        stop_bfs()
    bxy_3()
def ab_4():
    global v4
    global x4_0
    global x4_1
    global x4_3
    v4 = True
    def x4_0():
        stop_bfs()
    def x4_1():
        stop_bfs()
    def x4_3():
        stop_bfs()
    bxy_4()
def ab_5():
    global v5
    global x5_0
    global x5_1
    global x5_3
    v5 = True
    def x5_0():
        stop_bfs()
    def x5_1():
        stop_bfs()
    def x5_3():
        stop_bfs()
    bxy_5()
def ab_6():
    global v6
    global x6_0
    global x6_1
    global x6_3
    v6 = True
    def x6_0():
        stop_bfs()
    def x6_1():
        stop_bfs()
    def x6_3():
        stop_bfs()
    bxy_6()
def ab_7():
    global v7
    global x7_0
    global x7_3
    v7 = True
    def x7_0():
        stop_bfs()
    def x7_3():
        stop_bfs()
    bxy_7()
def ab_8():
    global v8
    global x8_0
    global x8_1
    global x8_2
    v8 = True
    def x8_0():
        stop_bfs()
    def x8_1():
        stop_bfs()
    def x8_2():
        stop_bfs()
    bxy_8()
def ab_9():
    global v9
    global x9_0
    global x9_1
    global x9_2
    global x9_3
    v9 = True
    def x9_0():
        stop_bfs()
    def x9_1():
        stop_bfs()
    def x9_2():
        stop_bfs()
    def x9_3():
        stop_bfs()
    bxy_9()
def ab_10():
    global v10
    global x10_0
    global x10_1
    global x10_2
    global x10_3
    v10 = True
    def x10_0():
        stop_bfs()
    def x10_1():
        stop_bfs()
    def x10_2():
        stop_bfs()
    def x10_3():
        stop_bfs()
    bxy_10()
def ab_11():
    global v11
    global x11_0
    global x11_1
    global x11_2
    global x11_3
    v11 = True
    def x11_0():
        stop_bfs()
    def x11_1():
        stop_bfs()
    def x11_2():
        stop_bfs()
    def x11_3():
        stop_bfs()
    bxy_11()
def ab_12():
    global v12
    global x12_0
    global x12_1
    global x12_2
    global x12_3
    v12 = True
    def x12_0():
        stop_bfs()
    def x12_1():
        stop_bfs()
    def x12_2():
        stop_bfs()
    def x12_3():
        stop_bfs()
    bxy_12()
def ab_13():
    global v13
    global x13_0
    global x13_1
    global x13_2
    global x13_3
    v13 = True
    def x13_0():
        stop_bfs()
    def x13_1():
        stop_bfs()
    def x13_2():
        stop_bfs()
    def x13_3():
        stop_bfs()
    bxy_13()
def ab_14():
    global v14
    global x14_0
    global x14_1
    global x14_2
    global x14_3
    v14 = True
    def x14_0():
        stop_bfs()
    def x14_1():
        stop_bfs()
    def x14_2():
        stop_bfs()
    def x14_3():
        stop_bfs()
    bxy_14()
def ab_15():
    global v15
    global x15_0
    global x15_2
    global x15_3
    v15 = True
    def x15_0():
        stop_bfs()
    def x15_2():
        stop_bfs()
    def x15_3():
        stop_bfs()
    bxy_15()
def ab_16():
    global v16
    global x16_0
    global x16_1
    global x16_2
    v16 = True
    def x16_0():
        stop_bfs()
    def x16_1():
        stop_bfs()
    def x16_2():
        stop_bfs()
    bxy_16()
def ab_17():
    global v17
    global x17_0
    global x17_1
    global x17_2
    global x17_3
    v17 = True
    def x17_0():
        stop_bfs()
    def x17_1():
        stop_bfs()
    def x17_2():
        stop_bfs()
    def x17_3():
        stop_bfs()
    bxy_17()
def ab_18():
    global v18
    global x18_0
    global x18_1
    global x18_2
    global x18_3
    v18 = True
    def x18_0():
        stop_bfs()
    def x18_1():
        stop_bfs()
    def x18_2():
        stop_bfs()
    def x18_3():
        stop_bfs()
    bxy_18()
def ab_19():
    global v19
    global x19_0
    global x19_1
    global x19_2
    global x19_3
    v19 = True
    def x19_0():
        stop_bfs()
    def x19_1():
        stop_bfs()
    def x19_2():
        stop_bfs()
    def x19_3():
        stop_bfs()
    bxy_19()
def ab_20():
    global v20
    global x20_0
    global x20_1
    global x20_2
    global x20_3
    v20 = True
    def x20_0():
        stop_bfs()
    def x20_1():
        stop_bfs()
    def x20_2():
        stop_bfs()
    def x20_3():
        stop_bfs()
    bxy_20()
def ab_21():
    global v21
    global x21_0
    global x21_1
    global x21_2
    global x21_3
    v21 = True
    def x21_0():
        stop_bfs()
    def x21_1():
        stop_bfs()
    def x21_2():
        stop_bfs()
    def x21_3():
        stop_bfs()
    bxy_21()
def ab_22():
    global v22
    global x22_0
    global x22_1
    global x22_2
    global x22_3
    v22 = True
    def x22_0():
        stop_bfs()
    def x22_1():
        stop_bfs()
    def x22_2():
        stop_bfs()
    def x22_3():
        stop_bfs()
    bxy_22()
def ab_23():
    global v23
    global x23_0
    global x23_2
    global x23_3
    v23 = True
    def x23_0():
        stop_bfs()
    def x23_2():
        stop_bfs()
    def x23_3():
        stop_bfs()
    bxy_23()
def ab_24():
    global v24
    global x24_0
    global x24_1
    global x24_2
    v24 = True
    def x24_0():
        stop_bfs()
    def x24_1():
        stop_bfs()
    def x24_2():
        stop_bfs()
    bxy_24()
def ab_25():
    global v25
    global x25_0
    global x25_1
    global x25_2
    global x25_3
    v25 = True
    def x25_0():
        stop_bfs()
    def x25_1():
        stop_bfs()
    def x25_2():
        stop_bfs()
    def x25_3():
        stop_bfs()
    bxy_25()
def ab_26():
    global v26
    global x26_0
    global x26_1
    global x26_2
    global x26_3
    v26 = True
    def x26_0():
        stop_bfs()
    def x26_1():
        stop_bfs()
    def x26_2():
        stop_bfs()
    def x26_3():
        stop_bfs()
    bxy_26()
def ab_27():
    global v27
    global x27_0
    global x27_1
    global x27_2
    global x27_3
    v27 = True
    def x27_0():
        stop_bfs()
    def x27_1():
        stop_bfs()
    def x27_2():
        stop_bfs()
    def x27_3():
        stop_bfs()
    bxy_27()
def ab_28():
    global v28
    global x28_0
    global x28_1
    global x28_2
    global x28_3
    v28 = True
    def x28_0():
        stop_bfs()
    def x28_1():
        stop_bfs()
    def x28_2():
        stop_bfs()
    def x28_3():
        stop_bfs()
    bxy_28()
def ab_29():
    global v29
    global x29_0
    global x29_1
    global x29_2
    global x29_3
    v29 = True
    def x29_0():
        stop_bfs()
    def x29_1():
        stop_bfs()
    def x29_2():
        stop_bfs()
    def x29_3():
        stop_bfs()
    bxy_29()
def ab_30():
    global v30
    global x30_0
    global x30_1
    global x30_2
    global x30_3
    v30 = True
    def x30_0():
        stop_bfs()
    def x30_1():
        stop_bfs()
    def x30_2():
        stop_bfs()
    def x30_3():
        stop_bfs()
    bxy_30()
def ab_31():
    global v31
    global x31_0
    global x31_2
    global x31_3
    v31 = True
    def x31_0():
        stop_bfs()
    def x31_2():
        stop_bfs()
    def x31_3():
        stop_bfs()
    bxy_31()
def ab_32():
    global v32
    global x32_0
    global x32_1
    global x32_2
    v32 = True
    def x32_0():
        stop_bfs()
    def x32_1():
        stop_bfs()
    def x32_2():
        stop_bfs()
    bxy_32()
def ab_33():
    global v33
    global x33_0
    global x33_1
    global x33_2
    global x33_3
    v33 = True
    def x33_0():
        stop_bfs()
    def x33_1():
        stop_bfs()
    def x33_2():
        stop_bfs()
    def x33_3():
        stop_bfs()
    bxy_33()
def ab_34():
    global v34
    global x34_0
    global x34_1
    global x34_2
    global x34_3
    v34 = True
    def x34_0():
        stop_bfs()
    def x34_1():
        stop_bfs()
    def x34_2():
        stop_bfs()
    def x34_3():
        stop_bfs()
    bxy_34()
def ab_35():
    global v35
    global x35_0
    global x35_1
    global x35_2
    global x35_3
    v35 = True
    def x35_0():
        stop_bfs()
    def x35_1():
        stop_bfs()
    def x35_2():
        stop_bfs()
    def x35_3():
        stop_bfs()
    bxy_35()
def ab_36():
    global v36
    global x36_0
    global x36_1
    global x36_2
    global x36_3
    v36 = True
    def x36_0():
        stop_bfs()
    def x36_1():
        stop_bfs()
    def x36_2():
        stop_bfs()
    def x36_3():
        stop_bfs()
    bxy_36()
def ab_37():
    global v37
    global x37_0
    global x37_1
    global x37_2
    global x37_3
    v37 = True
    def x37_0():
        stop_bfs()
    def x37_1():
        stop_bfs()
    def x37_2():
        stop_bfs()
    def x37_3():
        stop_bfs()
    bxy_37()
def ab_38():
    global v38
    global x38_0
    global x38_1
    global x38_2
    global x38_3
    v38 = True
    def x38_0():
        stop_bfs()
    def x38_1():
        stop_bfs()
    def x38_2():
        stop_bfs()
    def x38_3():
        stop_bfs()
    bxy_38()
def ab_39():
    global v39
    global x39_0
    global x39_2
    global x39_3
    v39 = True
    def x39_0():
        stop_bfs()
    def x39_2():
        stop_bfs()
    def x39_3():
        stop_bfs()
    bxy_39()
def ab_40():
    global v40
    global x40_0
    global x40_1
    global x40_2
    v40 = True
    def x40_0():
        stop_bfs()
    def x40_1():
        stop_bfs()
    def x40_2():
        stop_bfs()
    bxy_40()
def ab_41():
    global v41
    global x41_0
    global x41_1
    global x41_2
    global x41_3
    v41 = True
    def x41_0():
        stop_bfs()
    def x41_1():
        stop_bfs()
    def x41_2():
        stop_bfs()
    def x41_3():
        stop_bfs()
    bxy_41()
def ab_42():
    global v42
    global x42_0
    global x42_1
    global x42_2
    global x42_3
    v42 = True
    def x42_0():
        stop_bfs()
    def x42_1():
        stop_bfs()
    def x42_2():
        stop_bfs()
    def x42_3():
        stop_bfs()
    bxy_42()
def ab_43():
    global v43
    global x43_0
    global x43_1
    global x43_2
    global x43_3
    v43 = True
    def x43_0():
        stop_bfs()
    def x43_1():
        stop_bfs()
    def x43_2():
        stop_bfs()
    def x43_3():
        stop_bfs()
    bxy_43()
def ab_44():
    global v44
    global x44_0
    global x44_1
    global x44_2
    global x44_3
    v44 = True
    def x44_0():
        stop_bfs()
    def x44_1():
        stop_bfs()
    def x44_2():
        stop_bfs()
    def x44_3():
        stop_bfs()
    bxy_44()
def ab_45():
    global v45
    global x45_0
    global x45_1
    global x45_2
    global x45_3
    v45 = True
    def x45_0():
        stop_bfs()
    def x45_1():
        stop_bfs()
    def x45_2():
        stop_bfs()
    def x45_3():
        stop_bfs()
    bxy_45()
def ab_46():
    global v46
    global x46_0
    global x46_1
    global x46_2
    global x46_3
    v46 = True
    def x46_0():
        stop_bfs()
    def x46_1():
        stop_bfs()
    def x46_2():
        stop_bfs()
    def x46_3():
        stop_bfs()
    bxy_46()
def ab_47():
    global v47
    global x47_0
    global x47_2
    global x47_3
    v47 = True
    def x47_0():
        stop_bfs()
    def x47_2():
        stop_bfs()
    def x47_3():
        stop_bfs()
    bxy_47()
def ab_48():
    global v48
    global x48_0
    global x48_1
    global x48_2
    v48 = True
    def x48_0():
        stop_bfs()
    def x48_1():
        stop_bfs()
    def x48_2():
        stop_bfs()
    bxy_48()
def ab_49():
    global v49
    global x49_0
    global x49_1
    global x49_2
    global x49_3
    v49 = True
    def x49_0():
        stop_bfs()
    def x49_1():
        stop_bfs()
    def x49_2():
        stop_bfs()
    def x49_3():
        stop_bfs()
    bxy_49()
def ab_50():
    global v50
    global x50_0
    global x50_1
    global x50_2
    global x50_3
    v50 = True
    def x50_0():
        stop_bfs()
    def x50_1():
        stop_bfs()
    def x50_2():
        stop_bfs()
    def x50_3():
        stop_bfs()
    bxy_50()
def ab_51():
    global v51
    global x51_0
    global x51_1
    global x51_2
    global x51_3
    v51 = True
    def x51_0():
        stop_bfs()
    def x51_1():
        stop_bfs()
    def x51_2():
        stop_bfs()
    def x51_3():
        stop_bfs()
    bxy_51()
def ab_52():
    global v52
    global x52_0
    global x52_1
    global x52_2
    global x52_3
    v52 = True
    def x52_0():
        stop_bfs()
    def x52_1():
        stop_bfs()
    def x52_2():
        stop_bfs()
    def x52_3():
        stop_bfs()
    bxy_52()
def ab_53():
    global v53
    global x53_0
    global x53_1
    global x53_2
    global x53_3
    v53 = True
    def x53_0():
        stop_bfs()
    def x53_1():
        stop_bfs()
    def x53_2():
        stop_bfs()
    def x53_3():
        stop_bfs()
    bxy_53()
def ab_54():
    global v54
    global x54_0
    global x54_1
    global x54_2
    global x54_3
    v54 = True
    def x54_0():
        stop_bfs()
    def x54_1():
        stop_bfs()
    def x54_2():
        stop_bfs()
    def x54_3():
        stop_bfs()
    bxy_54()
def ab_55():
    global v55
    global x55_0
    global x55_2
    global x55_3
    v55 = True
    def x55_0():
        stop_bfs()
    def x55_2():
        stop_bfs()
    def x55_3():
        stop_bfs()
    bxy_55()
def ab_56():
    global v56
    global x56_1
    global x56_2
    v56 = True
    def x56_1():
        stop_bfs()
    def x56_2():
        stop_bfs()
    bxy_56()
def ab_57():
    global v57
    global x57_1
    global x57_2
    global x57_3
    v57 = True
    def x57_1():
        stop_bfs()
    def x57_2():
        stop_bfs()
    def x57_3():
        stop_bfs()
    bxy_57()
def ab_58():
    global v58
    global x58_1
    global x58_2
    global x58_3
    v58 = True
    def x58_1():
        stop_bfs()
    def x58_2():
        stop_bfs()
    def x58_3():
        stop_bfs()
    bxy_58()
def ab_59():
    global v59
    global x59_1
    global x59_2
    global x59_3
    v59 = True
    def x59_1():
        stop_bfs()
    def x59_2():
        stop_bfs()
    def x59_3():
        stop_bfs()
    bxy_59()
def ab_60():
    global v60
    global x60_1
    global x60_2
    global x60_3
    v60 = True
    def x60_1():
        stop_bfs()
    def x60_2():
        stop_bfs()
    def x60_3():
        stop_bfs()
    bxy_60()
def ab_61():
    global v61
    global x61_1
    global x61_2
    global x61_3
    v61 = True
    def x61_1():
        stop_bfs()
    def x61_2():
        stop_bfs()
    def x61_3():
        stop_bfs()
    bxy_61()
def ab_62():
    global v62
    global x62_1
    global x62_2
    global x62_3
    v62 = True
    def x62_1():
        stop_bfs()
    def x62_2():
        stop_bfs()
    def x62_3():
        stop_bfs()
    bxy_62()
def ab_63():
    global v63
    global x63_2
    global x63_3
    v63 = True
    def x63_2():
        stop_bfs()
    def x63_3():
        stop_bfs()
    bxy_63()
AB_SRC = (ab_0, ab_1, ab_2, ab_3, ab_4, ab_5, ab_6, ab_7, ab_8, ab_9, ab_10, ab_11, ab_12, ab_13, ab_14, ab_15, ab_16, ab_17, ab_18, ab_19, ab_20, ab_21, ab_22, ab_23, ab_24, ab_25, ab_26, ab_27, ab_28, ab_29, ab_30, ab_31, ab_32, ab_33, ab_34, ab_35, ab_36, ab_37, ab_38, ab_39, ab_40, ab_41, ab_42, ab_43, ab_44, ab_45, ab_46, ab_47, ab_48, ab_49, ab_50, ab_51, ab_52, ab_53, ab_54, ab_55, ab_56, ab_57, ab_58, ab_59, ab_60, ab_61, ab_62, ab_63)
def af_0():
    global v0
    global x0_0
    global x0_1
    v0 = True
    def x0_0():
        global found
        global target
        found = True
        target = 0
        kill_v()
    def x0_1():
        global found
        global target
        found = True
        target = 0
        kill_v()
def af_1():
    global v1
    global x1_0
    global x1_1
    global x1_3
    v1 = True
    def x1_0():
        global found
        global target
        found = True
        target = 1
        kill_v()
    def x1_1():
        global found
        global target
        found = True
        target = 1
        kill_v()
    def x1_3():
        global found
        global target
        found = True
        target = 1
        kill_v()
def af_2():
    global v2
    global x2_0
    global x2_1
    global x2_3
    v2 = True
    def x2_0():
        global found
        global target
        found = True
        target = 2
        kill_v()
    def x2_1():
        global found
        global target
        found = True
        target = 2
        kill_v()
    def x2_3():
        global found
        global target
        found = True
        target = 2
        kill_v()
def af_3():
    global v3
    global x3_0
    global x3_1
    global x3_3
    v3 = True
    def x3_0():
        global found
        global target
        found = True
        target = 3
        kill_v()
    def x3_1():
        global found
        global target
        found = True
        target = 3
        kill_v()
    def x3_3():
        global found
        global target
        found = True
        target = 3
        kill_v()
def af_4():
    global v4
    global x4_0
    global x4_1
    global x4_3
    v4 = True
    def x4_0():
        global found
        global target
        found = True
        target = 4
        kill_v()
    def x4_1():
        global found
        global target
        found = True
        target = 4
        kill_v()
    def x4_3():
        global found
        global target
        found = True
        target = 4
        kill_v()
def af_5():
    global v5
    global x5_0
    global x5_1
    global x5_3
    v5 = True
    def x5_0():
        global found
        global target
        found = True
        target = 5
        kill_v()
    def x5_1():
        global found
        global target
        found = True
        target = 5
        kill_v()
    def x5_3():
        global found
        global target
        found = True
        target = 5
        kill_v()
def af_6():
    global v6
    global x6_0
    global x6_1
    global x6_3
    v6 = True
    def x6_0():
        global found
        global target
        found = True
        target = 6
        kill_v()
    def x6_1():
        global found
        global target
        found = True
        target = 6
        kill_v()
    def x6_3():
        global found
        global target
        found = True
        target = 6
        kill_v()
def af_7():
    global v7
    global x7_0
    global x7_3
    v7 = True
    def x7_0():
        global found
        global target
        found = True
        target = 7
        kill_v()
    def x7_3():
        global found
        global target
        found = True
        target = 7
        kill_v()
def af_8():
    global v8
    global x8_0
    global x8_1
    global x8_2
    v8 = True
    def x8_0():
        global found
        global target
        found = True
        target = 8
        kill_v()
    def x8_1():
        global found
        global target
        found = True
        target = 8
        kill_v()
    def x8_2():
        global found
        global target
        found = True
        target = 8
        kill_v()
def af_9():
    global v9
    global x9_0
    global x9_1
    global x9_2
    global x9_3
    v9 = True
    def x9_0():
        global found
        global target
        found = True
        target = 9
        kill_v()
    def x9_1():
        global found
        global target
        found = True
        target = 9
        kill_v()
    def x9_2():
        global found
        global target
        found = True
        target = 9
        kill_v()
    def x9_3():
        global found
        global target
        found = True
        target = 9
        kill_v()
def af_10():
    global v10
    global x10_0
    global x10_1
    global x10_2
    global x10_3
    v10 = True
    def x10_0():
        global found
        global target
        found = True
        target = 10
        kill_v()
    def x10_1():
        global found
        global target
        found = True
        target = 10
        kill_v()
    def x10_2():
        global found
        global target
        found = True
        target = 10
        kill_v()
    def x10_3():
        global found
        global target
        found = True
        target = 10
        kill_v()
def af_11():
    global v11
    global x11_0
    global x11_1
    global x11_2
    global x11_3
    v11 = True
    def x11_0():
        global found
        global target
        found = True
        target = 11
        kill_v()
    def x11_1():
        global found
        global target
        found = True
        target = 11
        kill_v()
    def x11_2():
        global found
        global target
        found = True
        target = 11
        kill_v()
    def x11_3():
        global found
        global target
        found = True
        target = 11
        kill_v()
def af_12():
    global v12
    global x12_0
    global x12_1
    global x12_2
    global x12_3
    v12 = True
    def x12_0():
        global found
        global target
        found = True
        target = 12
        kill_v()
    def x12_1():
        global found
        global target
        found = True
        target = 12
        kill_v()
    def x12_2():
        global found
        global target
        found = True
        target = 12
        kill_v()
    def x12_3():
        global found
        global target
        found = True
        target = 12
        kill_v()
def af_13():
    global v13
    global x13_0
    global x13_1
    global x13_2
    global x13_3
    v13 = True
    def x13_0():
        global found
        global target
        found = True
        target = 13
        kill_v()
    def x13_1():
        global found
        global target
        found = True
        target = 13
        kill_v()
    def x13_2():
        global found
        global target
        found = True
        target = 13
        kill_v()
    def x13_3():
        global found
        global target
        found = True
        target = 13
        kill_v()
def af_14():
    global v14
    global x14_0
    global x14_1
    global x14_2
    global x14_3
    v14 = True
    def x14_0():
        global found
        global target
        found = True
        target = 14
        kill_v()
    def x14_1():
        global found
        global target
        found = True
        target = 14
        kill_v()
    def x14_2():
        global found
        global target
        found = True
        target = 14
        kill_v()
    def x14_3():
        global found
        global target
        found = True
        target = 14
        kill_v()
def af_15():
    global v15
    global x15_0
    global x15_2
    global x15_3
    v15 = True
    def x15_0():
        global found
        global target
        found = True
        target = 15
        kill_v()
    def x15_2():
        global found
        global target
        found = True
        target = 15
        kill_v()
    def x15_3():
        global found
        global target
        found = True
        target = 15
        kill_v()
def af_16():
    global v16
    global x16_0
    global x16_1
    global x16_2
    v16 = True
    def x16_0():
        global found
        global target
        found = True
        target = 16
        kill_v()
    def x16_1():
        global found
        global target
        found = True
        target = 16
        kill_v()
    def x16_2():
        global found
        global target
        found = True
        target = 16
        kill_v()
def af_17():
    global v17
    global x17_0
    global x17_1
    global x17_2
    global x17_3
    v17 = True
    def x17_0():
        global found
        global target
        found = True
        target = 17
        kill_v()
    def x17_1():
        global found
        global target
        found = True
        target = 17
        kill_v()
    def x17_2():
        global found
        global target
        found = True
        target = 17
        kill_v()
    def x17_3():
        global found
        global target
        found = True
        target = 17
        kill_v()
def af_18():
    global v18
    global x18_0
    global x18_1
    global x18_2
    global x18_3
    v18 = True
    def x18_0():
        global found
        global target
        found = True
        target = 18
        kill_v()
    def x18_1():
        global found
        global target
        found = True
        target = 18
        kill_v()
    def x18_2():
        global found
        global target
        found = True
        target = 18
        kill_v()
    def x18_3():
        global found
        global target
        found = True
        target = 18
        kill_v()
def af_19():
    global v19
    global x19_0
    global x19_1
    global x19_2
    global x19_3
    v19 = True
    def x19_0():
        global found
        global target
        found = True
        target = 19
        kill_v()
    def x19_1():
        global found
        global target
        found = True
        target = 19
        kill_v()
    def x19_2():
        global found
        global target
        found = True
        target = 19
        kill_v()
    def x19_3():
        global found
        global target
        found = True
        target = 19
        kill_v()
def af_20():
    global v20
    global x20_0
    global x20_1
    global x20_2
    global x20_3
    v20 = True
    def x20_0():
        global found
        global target
        found = True
        target = 20
        kill_v()
    def x20_1():
        global found
        global target
        found = True
        target = 20
        kill_v()
    def x20_2():
        global found
        global target
        found = True
        target = 20
        kill_v()
    def x20_3():
        global found
        global target
        found = True
        target = 20
        kill_v()
def af_21():
    global v21
    global x21_0
    global x21_1
    global x21_2
    global x21_3
    v21 = True
    def x21_0():
        global found
        global target
        found = True
        target = 21
        kill_v()
    def x21_1():
        global found
        global target
        found = True
        target = 21
        kill_v()
    def x21_2():
        global found
        global target
        found = True
        target = 21
        kill_v()
    def x21_3():
        global found
        global target
        found = True
        target = 21
        kill_v()
def af_22():
    global v22
    global x22_0
    global x22_1
    global x22_2
    global x22_3
    v22 = True
    def x22_0():
        global found
        global target
        found = True
        target = 22
        kill_v()
    def x22_1():
        global found
        global target
        found = True
        target = 22
        kill_v()
    def x22_2():
        global found
        global target
        found = True
        target = 22
        kill_v()
    def x22_3():
        global found
        global target
        found = True
        target = 22
        kill_v()
def af_23():
    global v23
    global x23_0
    global x23_2
    global x23_3
    v23 = True
    def x23_0():
        global found
        global target
        found = True
        target = 23
        kill_v()
    def x23_2():
        global found
        global target
        found = True
        target = 23
        kill_v()
    def x23_3():
        global found
        global target
        found = True
        target = 23
        kill_v()
def af_24():
    global v24
    global x24_0
    global x24_1
    global x24_2
    v24 = True
    def x24_0():
        global found
        global target
        found = True
        target = 24
        kill_v()
    def x24_1():
        global found
        global target
        found = True
        target = 24
        kill_v()
    def x24_2():
        global found
        global target
        found = True
        target = 24
        kill_v()
def af_25():
    global v25
    global x25_0
    global x25_1
    global x25_2
    global x25_3
    v25 = True
    def x25_0():
        global found
        global target
        found = True
        target = 25
        kill_v()
    def x25_1():
        global found
        global target
        found = True
        target = 25
        kill_v()
    def x25_2():
        global found
        global target
        found = True
        target = 25
        kill_v()
    def x25_3():
        global found
        global target
        found = True
        target = 25
        kill_v()
def af_26():
    global v26
    global x26_0
    global x26_1
    global x26_2
    global x26_3
    v26 = True
    def x26_0():
        global found
        global target
        found = True
        target = 26
        kill_v()
    def x26_1():
        global found
        global target
        found = True
        target = 26
        kill_v()
    def x26_2():
        global found
        global target
        found = True
        target = 26
        kill_v()
    def x26_3():
        global found
        global target
        found = True
        target = 26
        kill_v()
def af_27():
    global v27
    global x27_0
    global x27_1
    global x27_2
    global x27_3
    v27 = True
    def x27_0():
        global found
        global target
        found = True
        target = 27
        kill_v()
    def x27_1():
        global found
        global target
        found = True
        target = 27
        kill_v()
    def x27_2():
        global found
        global target
        found = True
        target = 27
        kill_v()
    def x27_3():
        global found
        global target
        found = True
        target = 27
        kill_v()
def af_28():
    global v28
    global x28_0
    global x28_1
    global x28_2
    global x28_3
    v28 = True
    def x28_0():
        global found
        global target
        found = True
        target = 28
        kill_v()
    def x28_1():
        global found
        global target
        found = True
        target = 28
        kill_v()
    def x28_2():
        global found
        global target
        found = True
        target = 28
        kill_v()
    def x28_3():
        global found
        global target
        found = True
        target = 28
        kill_v()
def af_29():
    global v29
    global x29_0
    global x29_1
    global x29_2
    global x29_3
    v29 = True
    def x29_0():
        global found
        global target
        found = True
        target = 29
        kill_v()
    def x29_1():
        global found
        global target
        found = True
        target = 29
        kill_v()
    def x29_2():
        global found
        global target
        found = True
        target = 29
        kill_v()
    def x29_3():
        global found
        global target
        found = True
        target = 29
        kill_v()
def af_30():
    global v30
    global x30_0
    global x30_1
    global x30_2
    global x30_3
    v30 = True
    def x30_0():
        global found
        global target
        found = True
        target = 30
        kill_v()
    def x30_1():
        global found
        global target
        found = True
        target = 30
        kill_v()
    def x30_2():
        global found
        global target
        found = True
        target = 30
        kill_v()
    def x30_3():
        global found
        global target
        found = True
        target = 30
        kill_v()
def af_31():
    global v31
    global x31_0
    global x31_2
    global x31_3
    v31 = True
    def x31_0():
        global found
        global target
        found = True
        target = 31
        kill_v()
    def x31_2():
        global found
        global target
        found = True
        target = 31
        kill_v()
    def x31_3():
        global found
        global target
        found = True
        target = 31
        kill_v()
def af_32():
    global v32
    global x32_0
    global x32_1
    global x32_2
    v32 = True
    def x32_0():
        global found
        global target
        found = True
        target = 32
        kill_v()
    def x32_1():
        global found
        global target
        found = True
        target = 32
        kill_v()
    def x32_2():
        global found
        global target
        found = True
        target = 32
        kill_v()
def af_33():
    global v33
    global x33_0
    global x33_1
    global x33_2
    global x33_3
    v33 = True
    def x33_0():
        global found
        global target
        found = True
        target = 33
        kill_v()
    def x33_1():
        global found
        global target
        found = True
        target = 33
        kill_v()
    def x33_2():
        global found
        global target
        found = True
        target = 33
        kill_v()
    def x33_3():
        global found
        global target
        found = True
        target = 33
        kill_v()
def af_34():
    global v34
    global x34_0
    global x34_1
    global x34_2
    global x34_3
    v34 = True
    def x34_0():
        global found
        global target
        found = True
        target = 34
        kill_v()
    def x34_1():
        global found
        global target
        found = True
        target = 34
        kill_v()
    def x34_2():
        global found
        global target
        found = True
        target = 34
        kill_v()
    def x34_3():
        global found
        global target
        found = True
        target = 34
        kill_v()
def af_35():
    global v35
    global x35_0
    global x35_1
    global x35_2
    global x35_3
    v35 = True
    def x35_0():
        global found
        global target
        found = True
        target = 35
        kill_v()
    def x35_1():
        global found
        global target
        found = True
        target = 35
        kill_v()
    def x35_2():
        global found
        global target
        found = True
        target = 35
        kill_v()
    def x35_3():
        global found
        global target
        found = True
        target = 35
        kill_v()
def af_36():
    global v36
    global x36_0
    global x36_1
    global x36_2
    global x36_3
    v36 = True
    def x36_0():
        global found
        global target
        found = True
        target = 36
        kill_v()
    def x36_1():
        global found
        global target
        found = True
        target = 36
        kill_v()
    def x36_2():
        global found
        global target
        found = True
        target = 36
        kill_v()
    def x36_3():
        global found
        global target
        found = True
        target = 36
        kill_v()
def af_37():
    global v37
    global x37_0
    global x37_1
    global x37_2
    global x37_3
    v37 = True
    def x37_0():
        global found
        global target
        found = True
        target = 37
        kill_v()
    def x37_1():
        global found
        global target
        found = True
        target = 37
        kill_v()
    def x37_2():
        global found
        global target
        found = True
        target = 37
        kill_v()
    def x37_3():
        global found
        global target
        found = True
        target = 37
        kill_v()
def af_38():
    global v38
    global x38_0
    global x38_1
    global x38_2
    global x38_3
    v38 = True
    def x38_0():
        global found
        global target
        found = True
        target = 38
        kill_v()
    def x38_1():
        global found
        global target
        found = True
        target = 38
        kill_v()
    def x38_2():
        global found
        global target
        found = True
        target = 38
        kill_v()
    def x38_3():
        global found
        global target
        found = True
        target = 38
        kill_v()
def af_39():
    global v39
    global x39_0
    global x39_2
    global x39_3
    v39 = True
    def x39_0():
        global found
        global target
        found = True
        target = 39
        kill_v()
    def x39_2():
        global found
        global target
        found = True
        target = 39
        kill_v()
    def x39_3():
        global found
        global target
        found = True
        target = 39
        kill_v()
def af_40():
    global v40
    global x40_0
    global x40_1
    global x40_2
    v40 = True
    def x40_0():
        global found
        global target
        found = True
        target = 40
        kill_v()
    def x40_1():
        global found
        global target
        found = True
        target = 40
        kill_v()
    def x40_2():
        global found
        global target
        found = True
        target = 40
        kill_v()
def af_41():
    global v41
    global x41_0
    global x41_1
    global x41_2
    global x41_3
    v41 = True
    def x41_0():
        global found
        global target
        found = True
        target = 41
        kill_v()
    def x41_1():
        global found
        global target
        found = True
        target = 41
        kill_v()
    def x41_2():
        global found
        global target
        found = True
        target = 41
        kill_v()
    def x41_3():
        global found
        global target
        found = True
        target = 41
        kill_v()
def af_42():
    global v42
    global x42_0
    global x42_1
    global x42_2
    global x42_3
    v42 = True
    def x42_0():
        global found
        global target
        found = True
        target = 42
        kill_v()
    def x42_1():
        global found
        global target
        found = True
        target = 42
        kill_v()
    def x42_2():
        global found
        global target
        found = True
        target = 42
        kill_v()
    def x42_3():
        global found
        global target
        found = True
        target = 42
        kill_v()
def af_43():
    global v43
    global x43_0
    global x43_1
    global x43_2
    global x43_3
    v43 = True
    def x43_0():
        global found
        global target
        found = True
        target = 43
        kill_v()
    def x43_1():
        global found
        global target
        found = True
        target = 43
        kill_v()
    def x43_2():
        global found
        global target
        found = True
        target = 43
        kill_v()
    def x43_3():
        global found
        global target
        found = True
        target = 43
        kill_v()
def af_44():
    global v44
    global x44_0
    global x44_1
    global x44_2
    global x44_3
    v44 = True
    def x44_0():
        global found
        global target
        found = True
        target = 44
        kill_v()
    def x44_1():
        global found
        global target
        found = True
        target = 44
        kill_v()
    def x44_2():
        global found
        global target
        found = True
        target = 44
        kill_v()
    def x44_3():
        global found
        global target
        found = True
        target = 44
        kill_v()
def af_45():
    global v45
    global x45_0
    global x45_1
    global x45_2
    global x45_3
    v45 = True
    def x45_0():
        global found
        global target
        found = True
        target = 45
        kill_v()
    def x45_1():
        global found
        global target
        found = True
        target = 45
        kill_v()
    def x45_2():
        global found
        global target
        found = True
        target = 45
        kill_v()
    def x45_3():
        global found
        global target
        found = True
        target = 45
        kill_v()
def af_46():
    global v46
    global x46_0
    global x46_1
    global x46_2
    global x46_3
    v46 = True
    def x46_0():
        global found
        global target
        found = True
        target = 46
        kill_v()
    def x46_1():
        global found
        global target
        found = True
        target = 46
        kill_v()
    def x46_2():
        global found
        global target
        found = True
        target = 46
        kill_v()
    def x46_3():
        global found
        global target
        found = True
        target = 46
        kill_v()
def af_47():
    global v47
    global x47_0
    global x47_2
    global x47_3
    v47 = True
    def x47_0():
        global found
        global target
        found = True
        target = 47
        kill_v()
    def x47_2():
        global found
        global target
        found = True
        target = 47
        kill_v()
    def x47_3():
        global found
        global target
        found = True
        target = 47
        kill_v()
def af_48():
    global v48
    global x48_0
    global x48_1
    global x48_2
    v48 = True
    def x48_0():
        global found
        global target
        found = True
        target = 48
        kill_v()
    def x48_1():
        global found
        global target
        found = True
        target = 48
        kill_v()
    def x48_2():
        global found
        global target
        found = True
        target = 48
        kill_v()
def af_49():
    global v49
    global x49_0
    global x49_1
    global x49_2
    global x49_3
    v49 = True
    def x49_0():
        global found
        global target
        found = True
        target = 49
        kill_v()
    def x49_1():
        global found
        global target
        found = True
        target = 49
        kill_v()
    def x49_2():
        global found
        global target
        found = True
        target = 49
        kill_v()
    def x49_3():
        global found
        global target
        found = True
        target = 49
        kill_v()
def af_50():
    global v50
    global x50_0
    global x50_1
    global x50_2
    global x50_3
    v50 = True
    def x50_0():
        global found
        global target
        found = True
        target = 50
        kill_v()
    def x50_1():
        global found
        global target
        found = True
        target = 50
        kill_v()
    def x50_2():
        global found
        global target
        found = True
        target = 50
        kill_v()
    def x50_3():
        global found
        global target
        found = True
        target = 50
        kill_v()
def af_51():
    global v51
    global x51_0
    global x51_1
    global x51_2
    global x51_3
    v51 = True
    def x51_0():
        global found
        global target
        found = True
        target = 51
        kill_v()
    def x51_1():
        global found
        global target
        found = True
        target = 51
        kill_v()
    def x51_2():
        global found
        global target
        found = True
        target = 51
        kill_v()
    def x51_3():
        global found
        global target
        found = True
        target = 51
        kill_v()
def af_52():
    global v52
    global x52_0
    global x52_1
    global x52_2
    global x52_3
    v52 = True
    def x52_0():
        global found
        global target
        found = True
        target = 52
        kill_v()
    def x52_1():
        global found
        global target
        found = True
        target = 52
        kill_v()
    def x52_2():
        global found
        global target
        found = True
        target = 52
        kill_v()
    def x52_3():
        global found
        global target
        found = True
        target = 52
        kill_v()
def af_53():
    global v53
    global x53_0
    global x53_1
    global x53_2
    global x53_3
    v53 = True
    def x53_0():
        global found
        global target
        found = True
        target = 53
        kill_v()
    def x53_1():
        global found
        global target
        found = True
        target = 53
        kill_v()
    def x53_2():
        global found
        global target
        found = True
        target = 53
        kill_v()
    def x53_3():
        global found
        global target
        found = True
        target = 53
        kill_v()
def af_54():
    global v54
    global x54_0
    global x54_1
    global x54_2
    global x54_3
    v54 = True
    def x54_0():
        global found
        global target
        found = True
        target = 54
        kill_v()
    def x54_1():
        global found
        global target
        found = True
        target = 54
        kill_v()
    def x54_2():
        global found
        global target
        found = True
        target = 54
        kill_v()
    def x54_3():
        global found
        global target
        found = True
        target = 54
        kill_v()
def af_55():
    global v55
    global x55_0
    global x55_2
    global x55_3
    v55 = True
    def x55_0():
        global found
        global target
        found = True
        target = 55
        kill_v()
    def x55_2():
        global found
        global target
        found = True
        target = 55
        kill_v()
    def x55_3():
        global found
        global target
        found = True
        target = 55
        kill_v()
def af_56():
    global v56
    global x56_1
    global x56_2
    v56 = True
    def x56_1():
        global found
        global target
        found = True
        target = 56
        kill_v()
    def x56_2():
        global found
        global target
        found = True
        target = 56
        kill_v()
def af_57():
    global v57
    global x57_1
    global x57_2
    global x57_3
    v57 = True
    def x57_1():
        global found
        global target
        found = True
        target = 57
        kill_v()
    def x57_2():
        global found
        global target
        found = True
        target = 57
        kill_v()
    def x57_3():
        global found
        global target
        found = True
        target = 57
        kill_v()
def af_58():
    global v58
    global x58_1
    global x58_2
    global x58_3
    v58 = True
    def x58_1():
        global found
        global target
        found = True
        target = 58
        kill_v()
    def x58_2():
        global found
        global target
        found = True
        target = 58
        kill_v()
    def x58_3():
        global found
        global target
        found = True
        target = 58
        kill_v()
def af_59():
    global v59
    global x59_1
    global x59_2
    global x59_3
    v59 = True
    def x59_1():
        global found
        global target
        found = True
        target = 59
        kill_v()
    def x59_2():
        global found
        global target
        found = True
        target = 59
        kill_v()
    def x59_3():
        global found
        global target
        found = True
        target = 59
        kill_v()
def af_60():
    global v60
    global x60_1
    global x60_2
    global x60_3
    v60 = True
    def x60_1():
        global found
        global target
        found = True
        target = 60
        kill_v()
    def x60_2():
        global found
        global target
        found = True
        target = 60
        kill_v()
    def x60_3():
        global found
        global target
        found = True
        target = 60
        kill_v()
def af_61():
    global v61
    global x61_1
    global x61_2
    global x61_3
    v61 = True
    def x61_1():
        global found
        global target
        found = True
        target = 61
        kill_v()
    def x61_2():
        global found
        global target
        found = True
        target = 61
        kill_v()
    def x61_3():
        global found
        global target
        found = True
        target = 61
        kill_v()
def af_62():
    global v62
    global x62_1
    global x62_2
    global x62_3
    v62 = True
    def x62_1():
        global found
        global target
        found = True
        target = 62
        kill_v()
    def x62_2():
        global found
        global target
        found = True
        target = 62
        kill_v()
    def x62_3():
        global found
        global target
        found = True
        target = 62
        kill_v()
def af_63():
    global v63
    global x63_2
    global x63_3
    v63 = True
    def x63_2():
        global found
        global target
        found = True
        target = 63
        kill_v()
    def x63_3():
        global found
        global target
        found = True
        target = 63
        kill_v()
ARM_FR = (af_0, af_1, af_2, af_3, af_4, af_5, af_6, af_7, af_8, af_9, af_10, af_11, af_12, af_13, af_14, af_15, af_16, af_17, af_18, af_19, af_20, af_21, af_22, af_23, af_24, af_25, af_26, af_27, af_28, af_29, af_30, af_31, af_32, af_33, af_34, af_35, af_36, af_37, af_38, af_39, af_40, af_41, af_42, af_43, af_44, af_45, af_46, af_47, af_48, af_49, af_50, af_51, af_52, af_53, af_54, af_55, af_56, af_57, af_58, af_59, af_60, af_61, af_62, af_63)
def sp_0(fn):
    global p0
    p0 = fn
def sp_1(fn):
    global p1
    p1 = fn
def sp_2(fn):
    global p2
    p2 = fn
def sp_3(fn):
    global p3
    p3 = fn
def sp_4(fn):
    global p4
    p4 = fn
def sp_5(fn):
    global p5
    p5 = fn
def sp_6(fn):
    global p6
    p6 = fn
def sp_7(fn):
    global p7
    p7 = fn
def sp_8(fn):
    global p8
    p8 = fn
def sp_9(fn):
    global p9
    p9 = fn
def sp_10(fn):
    global p10
    p10 = fn
def sp_11(fn):
    global p11
    p11 = fn
def sp_12(fn):
    global p12
    p12 = fn
def sp_13(fn):
    global p13
    p13 = fn
def sp_14(fn):
    global p14
    p14 = fn
def sp_15(fn):
    global p15
    p15 = fn
def sp_16(fn):
    global p16
    p16 = fn
def sp_17(fn):
    global p17
    p17 = fn
def sp_18(fn):
    global p18
    p18 = fn
def sp_19(fn):
    global p19
    p19 = fn
def sp_20(fn):
    global p20
    p20 = fn
def sp_21(fn):
    global p21
    p21 = fn
def sp_22(fn):
    global p22
    p22 = fn
def sp_23(fn):
    global p23
    p23 = fn
def sp_24(fn):
    global p24
    p24 = fn
def sp_25(fn):
    global p25
    p25 = fn
def sp_26(fn):
    global p26
    p26 = fn
def sp_27(fn):
    global p27
    p27 = fn
def sp_28(fn):
    global p28
    p28 = fn
def sp_29(fn):
    global p29
    p29 = fn
def sp_30(fn):
    global p30
    p30 = fn
def sp_31(fn):
    global p31
    p31 = fn
def sp_32(fn):
    global p32
    p32 = fn
def sp_33(fn):
    global p33
    p33 = fn
def sp_34(fn):
    global p34
    p34 = fn
def sp_35(fn):
    global p35
    p35 = fn
def sp_36(fn):
    global p36
    p36 = fn
def sp_37(fn):
    global p37
    p37 = fn
def sp_38(fn):
    global p38
    p38 = fn
def sp_39(fn):
    global p39
    p39 = fn
def sp_40(fn):
    global p40
    p40 = fn
def sp_41(fn):
    global p41
    p41 = fn
def sp_42(fn):
    global p42
    p42 = fn
def sp_43(fn):
    global p43
    p43 = fn
def sp_44(fn):
    global p44
    p44 = fn
def sp_45(fn):
    global p45
    p45 = fn
def sp_46(fn):
    global p46
    p46 = fn
def sp_47(fn):
    global p47
    p47 = fn
def sp_48(fn):
    global p48
    p48 = fn
def sp_49(fn):
    global p49
    p49 = fn
def sp_50(fn):
    global p50
    p50 = fn
def sp_51(fn):
    global p51
    p51 = fn
def sp_52(fn):
    global p52
    p52 = fn
def sp_53(fn):
    global p53
    p53 = fn
def sp_54(fn):
    global p54
    p54 = fn
def sp_55(fn):
    global p55
    p55 = fn
def sp_56(fn):
    global p56
    p56 = fn
def sp_57(fn):
    global p57
    p57 = fn
def sp_58(fn):
    global p58
    p58 = fn
def sp_59(fn):
    global p59
    p59 = fn
def sp_60(fn):
    global p60
    p60 = fn
def sp_61(fn):
    global p61
    p61 = fn
def sp_62(fn):
    global p62
    p62 = fn
def sp_63(fn):
    global p63
    p63 = fn
SET_P = (sp_0, sp_1, sp_2, sp_3, sp_4, sp_5, sp_6, sp_7, sp_8, sp_9, sp_10, sp_11, sp_12, sp_13, sp_14, sp_15, sp_16, sp_17, sp_18, sp_19, sp_20, sp_21, sp_22, sp_23, sp_24, sp_25, sp_26, sp_27, sp_28, sp_29, sp_30, sp_31, sp_32, sp_33, sp_34, sp_35, sp_36, sp_37, sp_38, sp_39, sp_40, sp_41, sp_42, sp_43, sp_44, sp_45, sp_46, sp_47, sp_48, sp_49, sp_50, sp_51, sp_52, sp_53, sp_54, sp_55, sp_56, sp_57, sp_58, sp_59, sp_60, sp_61, sp_62, sp_63)
def sn_0(val):
    global ns0
    ns0 = val
    next_scan[0] = val
def sn_1(val):
    global ns1
    ns1 = val
    next_scan[1] = val
def sn_2(val):
    global ns2
    ns2 = val
    next_scan[2] = val
def sn_3(val):
    global ns3
    ns3 = val
    next_scan[3] = val
def sn_4(val):
    global ns4
    ns4 = val
    next_scan[4] = val
def sn_5(val):
    global ns5
    ns5 = val
    next_scan[5] = val
def sn_6(val):
    global ns6
    ns6 = val
    next_scan[6] = val
def sn_7(val):
    global ns7
    ns7 = val
    next_scan[7] = val
def sn_8(val):
    global ns8
    ns8 = val
    next_scan[8] = val
def sn_9(val):
    global ns9
    ns9 = val
    next_scan[9] = val
def sn_10(val):
    global ns10
    ns10 = val
    next_scan[10] = val
def sn_11(val):
    global ns11
    ns11 = val
    next_scan[11] = val
def sn_12(val):
    global ns12
    ns12 = val
    next_scan[12] = val
def sn_13(val):
    global ns13
    ns13 = val
    next_scan[13] = val
def sn_14(val):
    global ns14
    ns14 = val
    next_scan[14] = val
def sn_15(val):
    global ns15
    ns15 = val
    next_scan[15] = val
def sn_16(val):
    global ns16
    ns16 = val
    next_scan[16] = val
def sn_17(val):
    global ns17
    ns17 = val
    next_scan[17] = val
def sn_18(val):
    global ns18
    ns18 = val
    next_scan[18] = val
def sn_19(val):
    global ns19
    ns19 = val
    next_scan[19] = val
def sn_20(val):
    global ns20
    ns20 = val
    next_scan[20] = val
def sn_21(val):
    global ns21
    ns21 = val
    next_scan[21] = val
def sn_22(val):
    global ns22
    ns22 = val
    next_scan[22] = val
def sn_23(val):
    global ns23
    ns23 = val
    next_scan[23] = val
def sn_24(val):
    global ns24
    ns24 = val
    next_scan[24] = val
def sn_25(val):
    global ns25
    ns25 = val
    next_scan[25] = val
def sn_26(val):
    global ns26
    ns26 = val
    next_scan[26] = val
def sn_27(val):
    global ns27
    ns27 = val
    next_scan[27] = val
def sn_28(val):
    global ns28
    ns28 = val
    next_scan[28] = val
def sn_29(val):
    global ns29
    ns29 = val
    next_scan[29] = val
def sn_30(val):
    global ns30
    ns30 = val
    next_scan[30] = val
def sn_31(val):
    global ns31
    ns31 = val
    next_scan[31] = val
def sn_32(val):
    global ns32
    ns32 = val
    next_scan[32] = val
def sn_33(val):
    global ns33
    ns33 = val
    next_scan[33] = val
def sn_34(val):
    global ns34
    ns34 = val
    next_scan[34] = val
def sn_35(val):
    global ns35
    ns35 = val
    next_scan[35] = val
def sn_36(val):
    global ns36
    ns36 = val
    next_scan[36] = val
def sn_37(val):
    global ns37
    ns37 = val
    next_scan[37] = val
def sn_38(val):
    global ns38
    ns38 = val
    next_scan[38] = val
def sn_39(val):
    global ns39
    ns39 = val
    next_scan[39] = val
def sn_40(val):
    global ns40
    ns40 = val
    next_scan[40] = val
def sn_41(val):
    global ns41
    ns41 = val
    next_scan[41] = val
def sn_42(val):
    global ns42
    ns42 = val
    next_scan[42] = val
def sn_43(val):
    global ns43
    ns43 = val
    next_scan[43] = val
def sn_44(val):
    global ns44
    ns44 = val
    next_scan[44] = val
def sn_45(val):
    global ns45
    ns45 = val
    next_scan[45] = val
def sn_46(val):
    global ns46
    ns46 = val
    next_scan[46] = val
def sn_47(val):
    global ns47
    ns47 = val
    next_scan[47] = val
def sn_48(val):
    global ns48
    ns48 = val
    next_scan[48] = val
def sn_49(val):
    global ns49
    ns49 = val
    next_scan[49] = val
def sn_50(val):
    global ns50
    ns50 = val
    next_scan[50] = val
def sn_51(val):
    global ns51
    ns51 = val
    next_scan[51] = val
def sn_52(val):
    global ns52
    ns52 = val
    next_scan[52] = val
def sn_53(val):
    global ns53
    ns53 = val
    next_scan[53] = val
def sn_54(val):
    global ns54
    ns54 = val
    next_scan[54] = val
def sn_55(val):
    global ns55
    ns55 = val
    next_scan[55] = val
def sn_56(val):
    global ns56
    ns56 = val
    next_scan[56] = val
def sn_57(val):
    global ns57
    ns57 = val
    next_scan[57] = val
def sn_58(val):
    global ns58
    ns58 = val
    next_scan[58] = val
def sn_59(val):
    global ns59
    ns59 = val
    next_scan[59] = val
def sn_60(val):
    global ns60
    ns60 = val
    next_scan[60] = val
def sn_61(val):
    global ns61
    ns61 = val
    next_scan[61] = val
def sn_62(val):
    global ns62
    ns62 = val
    next_scan[62] = val
def sn_63(val):
    global ns63
    ns63 = val
    next_scan[63] = val
SET_NS = (sn_0, sn_1, sn_2, sn_3, sn_4, sn_5, sn_6, sn_7, sn_8, sn_9, sn_10, sn_11, sn_12, sn_13, sn_14, sn_15, sn_16, sn_17, sn_18, sn_19, sn_20, sn_21, sn_22, sn_23, sn_24, sn_25, sn_26, sn_27, sn_28, sn_29, sn_30, sn_31, sn_32, sn_33, sn_34, sn_35, sn_36, sn_37, sn_38, sn_39, sn_40, sn_41, sn_42, sn_43, sn_44, sn_45, sn_46, sn_47, sn_48, sn_49, sn_50, sn_51, sn_52, sn_53, sn_54, sn_55, sn_56, sn_57, sn_58, sn_59, sn_60, sn_61, sn_62, sn_63)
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
WALK_FROM = (wf_0, wf_1, wf_2, wf_3, wf_4, wf_5, wf_6, wf_7, wf_8, wf_9, wf_10, wf_11, wf_12, wf_13, wf_14, wf_15, wf_16, wf_17, wf_18, wf_19, wf_20, wf_21, wf_22, wf_23, wf_24, wf_25, wf_26, wf_27, wf_28, wf_29, wf_30, wf_31, wf_32, wf_33, wf_34, wf_35, wf_36, wf_37, wf_38, wf_39, wf_40, wf_41, wf_42, wf_43, wf_44, wf_45, wf_46, wf_47, wf_48, wf_49, wf_50, wf_51, wf_52, wf_53, wf_54, wf_55, wf_56, wf_57, wf_58, wf_59, wf_60, wf_61, wf_62, wf_63)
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
GET_P = (gp_0, gp_1, gp_2, gp_3, gp_4, gp_5, gp_6, gp_7, gp_8, gp_9, gp_10, gp_11, gp_12, gp_13, gp_14, gp_15, gp_16, gp_17, gp_18, gp_19, gp_20, gp_21, gp_22, gp_23, gp_24, gp_25, gp_26, gp_27, gp_28, gp_29, gp_30, gp_31, gp_32, gp_33, gp_34, gp_35, gp_36, gp_37, gp_38, gp_39, gp_40, gp_41, gp_42, gp_43, gp_44, gp_45, gp_46, gp_47, gp_48, gp_49, gp_50, gp_51, gp_52, gp_53, gp_54, gp_55, gp_56, gp_57, gp_58, gp_59, gp_60, gp_61, gp_62, gp_63)

def set_scan_off():
    global scan_step
    global scan_active
    scan_active = False
    def scan_step(nb, ns):
        return

def set_scan_on_expl():
    global scan_step
    global scan_active
    scan_active = True
    def scan_step(nb, ns):
        if reloc >= ns:
            if not sensed[nb]:
                sense_cell(nb)
                global pos
                pos = nb
                SET_P[nb](noop_exp)
                return
            SET_NS[nb](next_reloc)
            for dr in walls_dir[nb]:
                if can_move(dr):
                    open_found(nb, dr)
                    global pos
                    pos = nb
                    SET_P[nb](noop_exp)
                    return

def set_scan_on_post():
    global scan_step
    global scan_active
    scan_active = True
    def scan_step(nb, ns):
        if reloc >= ns:
            SET_NS[nb](next_reloc)
            for dr in walls_dir[nb]:
                if can_move(dr):
                    open_found_post(nb, dr)
                    global pos
                    pos = nb
                    SET_P[nb](noop_exp)
                    return

def open_edge(u, d, q, b):
    global known_cnt
    linked[u][d] = True
    linked[q][b] = True
    mu = masks[u] + WEIGHTS[d]
    masks[u] = mu
    uu = UPD_U[u][mu]
    cur_upd[u] = uu
    uu()
    mq = masks[q] + WEIGHTS[b]
    masks[q] = mq
    uq = UPD_U[q][mq]
    cur_upd[q] = uq
    uq()
    if not known[q]:
        known[q] = True
        known_cnt += 1
    if not sensed[q]:
        if not in_fr[q]:
            frontier.append(q)
            in_fr[q] = True

def open_edge_post(u, d, q, b):
    mu = masks[u] + WEIGHTS[d]
    masks[u] = mu
    uu = UPD_U[u][mu]
    cur_upd[u] = uu
    uu()
    mq = masks[q] + WEIGHTS[b]
    masks[q] = mq
    uq = UPD_U[q][mq]
    cur_upd[q] = uq
    uq()

def sense_cell(u):
    global sensed_cnt
    sensed[u] = True
    sensed_cnt += 1
    in_fr[u] = False
    row = GRID[u]
    lnku = linked[u]
    wu = walls_dir[u]
    for d in range(4):
        q = row[d]
        if q == -1:
            continue
        if lnku[d]:
            continue
        dr = DIRS[d]
        b = BACK[d]
        if can_move(dr):
            if sensed[q]:
                wu.remove(dr)
                wq = walls_dir[q]
                wq.remove(DIRS[b])
                if not wq:
                    SET_NS[q](999)
            open_edge(u, d, q, b)
        else:
            if not sensed[q]:
                wu.append(dr)
                walls_dir[q].append(DIRS[b])
    if wu:
        ns = next_reloc
        if ns < 8:
            ns = 8
        SET_NS[u](ns)
    else:
        SET_NS[u](999)
    if sensed_cnt == 64:
        if scan_active:
            set_scan_on_post()

def open_found(u, first_dr):
    wu = walls_dir[u]
    opened = [first_dr]
    for dr in wu:
        if dr != first_dr:
            if can_move(dr):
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
            SET_NS[q](999)
        open_edge(u, d, q, b)
    if not wu:
        SET_NS[u](999)

def open_found_post(u, first_dr):
    wu = walls_dir[u]
    opened = [first_dr]
    for dr in wu:
        if dr != first_dr:
            if can_move(dr):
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
            SET_NS[q](999)
        open_edge_post(u, d, q, b)
    if not wu:
        SET_NS[u](999)

def scan_pos_post(u):
    SET_NS[u](next_reloc)
    for dr in walls_dir[u]:
        if can_move(dr):
            open_found_post(u, dr)
            return

def run_astar(src, dst):
    global q1
    global found
    reset_v()
    q1 = []
    found = False
    AB_SRC[src]()
    START_DST[dst]()
    if found:
        cur_upd[src]()
        return
    while True:
        q0 = q1
        q1 = []
        for fn in q0:
            fn()
            if found:
                cur_upd[src]()
                return

def solve_zt_astar(cost):
    global pos
    global goal
    global reloc
    global next_reloc
    global found
    global target
    global q1
    global known_cnt
    global sensed_cnt
    global frontier
    global walls_dir
    global linked
    pos = 0
    known_cnt = 1
    sensed_cnt = 0
    set_scan_on_expl()
    frontier = []
    walls_dir = []
    linked = []
    for i in range(64):
        masks[i] = 0
        known[i] = False
        sensed[i] = False
        in_fr[i] = False
        SET_NS[i](-1)
        walls_dir.append([])
        linked.append([False, False, False, False])
        ui = UPD_U[i][0]
        cur_upd[i] = ui
        ui()
    known[0] = True
    reloc = 0
    next_reloc = SCAN_GAP
    sense_cell(0)
    substance = Items.Weird_Substance
    scan_ctr = 0
    # Phase 1: exploration until all 64 cells sensed
    while reloc <= REUSE_LIMIT:
        if sensed_cnt == 64:
            break
        next_reloc = reloc + SCAN_GAP
        gx, gy = measure()
        goal = gy * 8 + gx
        while pos != goal:
            if not sensed[pos]:
                sense_cell(pos)
            if known[goal]:
                if reloc < EP_UNTIL:
                    if reloc >= next_scan[pos]:
                        SET_NS[pos](next_reloc)
                        for dr in walls_dir[pos]:
                            if can_move(dr):
                                open_found(pos, dr)
                                break
                run_astar(pos, goal)
                WALK_FROM[pos]()
            else:
                nf = []
                for f in frontier:
                    if not sensed[f]:
                        nf.append(f)
                frontier = nf
                reset_v()
                for f in frontier:
                    ARM_FR[f]()
                q1 = []
                found = False
                target = -1
                BIND_XY[goal]()
                START_DST[pos]()
                while not found:
                    q0 = q1
                    q1 = []
                    for fn in q0:
                        fn()
                        if found:
                            break
                for f in frontier:
                    cur_upd[f]()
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
        if reloc < REUSE_LIMIT:
            use_item(substance, cost)
        else:
            harvest()
        reloc += 1
    # Phase 2: all 64 sensed, periodic scanning (reloc < MOD2_UNTIL)
    while reloc < MOD2_UNTIL:
        next_reloc = reloc + SCAN_GAP
        gx, gy = measure()
        goal = gy * 8 + gx
        if pos != goal:
            if reloc >= next_scan[pos]:
                scan_pos_post(pos)
            if scan_ctr:
                set_scan_off()
                scan_ctr = 0
            else:
                set_scan_on_post()
                scan_ctr = 1
            while pos != goal:
                run_astar(pos, goal)
                WALK_FROM[pos]()
        use_item(substance, cost)
        reloc += 1
    # Phase 3: reloc >= MOD2_UNTIL, scan_step OFF (0t!)
    set_scan_off()
    while reloc < EP_UNTIL:
        next_reloc = reloc + SCAN_GAP
        gx, gy = measure()
        goal = gy * 8 + gx
        if pos != goal:
            if reloc >= next_scan[pos]:
                scan_pos_post(pos)
            run_astar(pos, goal)
            WALK_FROM[pos]()
        use_item(substance, cost)
        reloc += 1
    # Phase 4: reloc >= EP_UNTIL, ZERO scanning at all!
    while reloc < REUSE_LIMIT:
        gx, gy = measure()
        goal = gy * 8 + gx
        if pos != goal:
            run_astar(pos, goal)
            WALK_FROM[pos]()
        use_item(substance, cost)
        reloc += 1
    if reloc == REUSE_LIMIT:
        gx, gy = measure()
        goal = gy * 8 + gx
        if pos != goal:
            run_astar(pos, goal)
            WALK_FROM[pos]()
        harvest()

if __name__ == "__main__":
    lb_maze_single()
