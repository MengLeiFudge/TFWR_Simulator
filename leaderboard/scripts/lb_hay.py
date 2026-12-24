from __builtins__ import *
# 完整轮时间：1:46.737（2026-12-24 v12 cand_flat_opt1 Rust 无偏随机 68/68 轮均值 106.737s，SD 0.401s，95% CI [106.640, 106.834]s，0 警告；Rust 40 种子配对均省 -0.296s，28/40 胜；C# 4 种子 -0.214s；AST 34,473）。
# 生成自：leaderboard/research/lb_hay/hay_multi_gen.py + leaderboard/research/lb_hay/lb_hay.policy.json
# 生成配置：leaderboard/research/lb_hay/lb_hay.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


def lb_hay():
    global plans
    plans = prepare_plans()
    launch_0()


def hay_produce(x, y):
    global plan
    global h_dir
    global h_back
    global v_dir
    global v_back
    h_dir = East
    h_back = West
    v_dir = North
    v_back = South
    warm_pair(x, y)
    build_decode(x, y)
    harvest()
    plan = plans[0]
    for _ in range(649):
        harvest_one()
    while True:
        for _ in range(4):
            harvest_one()
        if num_items(Items.Hay) >= 2000000000:
            clear()
            return


def first_bucket():
    if get_water() == 0:
        if num_items(Items.Water) >= 12:
            use_item(Items.Water, 1)


def warm_pair(x, y):
    # 缺水时只轮收下面两格，上面两格临时作灌木。
    here = (x, y)
    other = ((x + 1) % 32, y)
    harvest()
    first_bucket()
    warm_roll(here)
    move(West)
    harvest()
    first_bucket()
    warm_roll(other)
    move(East)
    for _ in range(25):
        harvest_full()
        first_bucket()
        warm_roll(here)
        move(West)
        harvest_full()
        first_bucket()
        warm_roll(other)
        move(East)
    harvest_full()
    move(North)
    harvest()
    first_bucket()
    move(West)
    harvest()
    first_bucket()
    move(South)


def warm_roll(other):
    while True:
        kind, position = get_companion()
        if kind == Entities.Bush:
            if position != other:
                return
        harvest()


def harvest_one():
    while plan[decode[get_companion()]]():
        continue


def harvest_full():
    if not can_harvest():
        if get_water() < 0.88:
            fill_water()
        while not can_harvest():
            continue
    harvest()


def fill_water():
    amount = 4 - (get_water() * 4) // 1
    if amount > 0:
        stock = num_items(Items.Water)
        if stock >= 72:
            use_item(Items.Water, amount)
        elif stock >= 32:
            use_item(Items.Water, min(2, amount))
        elif stock >= 12:
            use_item(Items.Water, 1)


def build_decode(x, y):
    global decode
    global decode_h
    global decode_v
    global decode_both
    x_0 = (x + -3) % 32
    x_1 = (x + -2) % 32
    x_2 = (x + -1) % 32
    x_3 = (x + 0) % 32
    x_4 = (x + 1) % 32
    x_5 = (x + 2) % 32
    x_6 = (x + 3) % 32
    x_7 = (x + 4) % 32
    y_0 = (y + -3) % 32
    y_1 = (y + -2) % 32
    y_2 = (y + -1) % 32
    y_3 = (y + 0) % 32
    y_4 = (y + 1) % 32
    y_5 = (y + 2) % 32
    y_6 = (y + 3) % 32
    y_7 = (y + 4) % 32
    p_0_3 = (x_0, y_3)
    p_0_4 = (x_0, y_4)
    p_1_2 = (x_1, y_2)
    p_1_3 = (x_1, y_3)
    p_1_4 = (x_1, y_4)
    p_1_5 = (x_1, y_5)
    p_2_1 = (x_2, y_1)
    p_2_2 = (x_2, y_2)
    p_2_3 = (x_2, y_3)
    p_2_4 = (x_2, y_4)
    p_2_5 = (x_2, y_5)
    p_2_6 = (x_2, y_6)
    p_3_0 = (x_3, y_0)
    p_3_1 = (x_3, y_1)
    p_3_2 = (x_3, y_2)
    p_3_3 = (x_3, y_3)
    p_3_4 = (x_3, y_4)
    p_3_5 = (x_3, y_5)
    p_3_6 = (x_3, y_6)
    p_3_7 = (x_3, y_7)
    p_4_0 = (x_4, y_0)
    p_4_1 = (x_4, y_1)
    p_4_2 = (x_4, y_2)
    p_4_3 = (x_4, y_3)
    p_4_4 = (x_4, y_4)
    p_4_5 = (x_4, y_5)
    p_4_6 = (x_4, y_6)
    p_4_7 = (x_4, y_7)
    p_5_1 = (x_5, y_1)
    p_5_2 = (x_5, y_2)
    p_5_3 = (x_5, y_3)
    p_5_4 = (x_5, y_4)
    p_5_5 = (x_5, y_5)
    p_5_6 = (x_5, y_6)
    p_6_2 = (x_6, y_2)
    p_6_3 = (x_6, y_3)
    p_6_4 = (x_6, y_4)
    p_6_5 = (x_6, y_5)
    p_7_3 = (x_7, y_3)
    p_7_4 = (x_7, y_4)
    k_0_p_0_3 = (Entities.Bush, p_0_3)
    k_0_p_0_4 = (Entities.Bush, p_0_4)
    k_0_p_1_2 = (Entities.Bush, p_1_2)
    k_0_p_1_3 = (Entities.Bush, p_1_3)
    k_0_p_1_4 = (Entities.Bush, p_1_4)
    k_0_p_1_5 = (Entities.Bush, p_1_5)
    k_0_p_2_1 = (Entities.Bush, p_2_1)
    k_0_p_2_2 = (Entities.Bush, p_2_2)
    k_0_p_2_3 = (Entities.Bush, p_2_3)
    k_0_p_2_4 = (Entities.Bush, p_2_4)
    k_0_p_2_5 = (Entities.Bush, p_2_5)
    k_0_p_2_6 = (Entities.Bush, p_2_6)
    k_0_p_3_0 = (Entities.Bush, p_3_0)
    k_0_p_3_1 = (Entities.Bush, p_3_1)
    k_0_p_3_2 = (Entities.Bush, p_3_2)
    k_0_p_3_3 = (Entities.Bush, p_3_3)
    k_0_p_3_4 = (Entities.Bush, p_3_4)
    k_0_p_3_5 = (Entities.Bush, p_3_5)
    k_0_p_3_6 = (Entities.Bush, p_3_6)
    k_0_p_3_7 = (Entities.Bush, p_3_7)
    k_0_p_4_0 = (Entities.Bush, p_4_0)
    k_0_p_4_1 = (Entities.Bush, p_4_1)
    k_0_p_4_2 = (Entities.Bush, p_4_2)
    k_0_p_4_3 = (Entities.Bush, p_4_3)
    k_0_p_4_4 = (Entities.Bush, p_4_4)
    k_0_p_4_5 = (Entities.Bush, p_4_5)
    k_0_p_4_6 = (Entities.Bush, p_4_6)
    k_0_p_4_7 = (Entities.Bush, p_4_7)
    k_0_p_5_1 = (Entities.Bush, p_5_1)
    k_0_p_5_2 = (Entities.Bush, p_5_2)
    k_0_p_5_3 = (Entities.Bush, p_5_3)
    k_0_p_5_4 = (Entities.Bush, p_5_4)
    k_0_p_5_5 = (Entities.Bush, p_5_5)
    k_0_p_5_6 = (Entities.Bush, p_5_6)
    k_0_p_6_2 = (Entities.Bush, p_6_2)
    k_0_p_6_3 = (Entities.Bush, p_6_3)
    k_0_p_6_4 = (Entities.Bush, p_6_4)
    k_0_p_6_5 = (Entities.Bush, p_6_5)
    k_0_p_7_3 = (Entities.Bush, p_7_3)
    k_0_p_7_4 = (Entities.Bush, p_7_4)
    k_1_p_0_3 = (Entities.Tree, p_0_3)
    k_1_p_0_4 = (Entities.Tree, p_0_4)
    k_1_p_1_2 = (Entities.Tree, p_1_2)
    k_1_p_1_3 = (Entities.Tree, p_1_3)
    k_1_p_1_4 = (Entities.Tree, p_1_4)
    k_1_p_1_5 = (Entities.Tree, p_1_5)
    k_1_p_2_1 = (Entities.Tree, p_2_1)
    k_1_p_2_2 = (Entities.Tree, p_2_2)
    k_1_p_2_3 = (Entities.Tree, p_2_3)
    k_1_p_2_4 = (Entities.Tree, p_2_4)
    k_1_p_2_5 = (Entities.Tree, p_2_5)
    k_1_p_2_6 = (Entities.Tree, p_2_6)
    k_1_p_3_0 = (Entities.Tree, p_3_0)
    k_1_p_3_1 = (Entities.Tree, p_3_1)
    k_1_p_3_2 = (Entities.Tree, p_3_2)
    k_1_p_3_3 = (Entities.Tree, p_3_3)
    k_1_p_3_4 = (Entities.Tree, p_3_4)
    k_1_p_3_5 = (Entities.Tree, p_3_5)
    k_1_p_3_6 = (Entities.Tree, p_3_6)
    k_1_p_3_7 = (Entities.Tree, p_3_7)
    k_1_p_4_0 = (Entities.Tree, p_4_0)
    k_1_p_4_1 = (Entities.Tree, p_4_1)
    k_1_p_4_2 = (Entities.Tree, p_4_2)
    k_1_p_4_3 = (Entities.Tree, p_4_3)
    k_1_p_4_4 = (Entities.Tree, p_4_4)
    k_1_p_4_5 = (Entities.Tree, p_4_5)
    k_1_p_4_6 = (Entities.Tree, p_4_6)
    k_1_p_4_7 = (Entities.Tree, p_4_7)
    k_1_p_5_1 = (Entities.Tree, p_5_1)
    k_1_p_5_2 = (Entities.Tree, p_5_2)
    k_1_p_5_3 = (Entities.Tree, p_5_3)
    k_1_p_5_4 = (Entities.Tree, p_5_4)
    k_1_p_5_5 = (Entities.Tree, p_5_5)
    k_1_p_5_6 = (Entities.Tree, p_5_6)
    k_1_p_6_2 = (Entities.Tree, p_6_2)
    k_1_p_6_3 = (Entities.Tree, p_6_3)
    k_1_p_6_4 = (Entities.Tree, p_6_4)
    k_1_p_6_5 = (Entities.Tree, p_6_5)
    k_1_p_7_3 = (Entities.Tree, p_7_3)
    k_1_p_7_4 = (Entities.Tree, p_7_4)
    k_2_p_0_3 = (Entities.Carrot, p_0_3)
    k_2_p_0_4 = (Entities.Carrot, p_0_4)
    k_2_p_1_2 = (Entities.Carrot, p_1_2)
    k_2_p_1_3 = (Entities.Carrot, p_1_3)
    k_2_p_1_4 = (Entities.Carrot, p_1_4)
    k_2_p_1_5 = (Entities.Carrot, p_1_5)
    k_2_p_2_1 = (Entities.Carrot, p_2_1)
    k_2_p_2_2 = (Entities.Carrot, p_2_2)
    k_2_p_2_3 = (Entities.Carrot, p_2_3)
    k_2_p_2_4 = (Entities.Carrot, p_2_4)
    k_2_p_2_5 = (Entities.Carrot, p_2_5)
    k_2_p_2_6 = (Entities.Carrot, p_2_6)
    k_2_p_3_0 = (Entities.Carrot, p_3_0)
    k_2_p_3_1 = (Entities.Carrot, p_3_1)
    k_2_p_3_2 = (Entities.Carrot, p_3_2)
    k_2_p_3_3 = (Entities.Carrot, p_3_3)
    k_2_p_3_4 = (Entities.Carrot, p_3_4)
    k_2_p_3_5 = (Entities.Carrot, p_3_5)
    k_2_p_3_6 = (Entities.Carrot, p_3_6)
    k_2_p_3_7 = (Entities.Carrot, p_3_7)
    k_2_p_4_0 = (Entities.Carrot, p_4_0)
    k_2_p_4_1 = (Entities.Carrot, p_4_1)
    k_2_p_4_2 = (Entities.Carrot, p_4_2)
    k_2_p_4_3 = (Entities.Carrot, p_4_3)
    k_2_p_4_4 = (Entities.Carrot, p_4_4)
    k_2_p_4_5 = (Entities.Carrot, p_4_5)
    k_2_p_4_6 = (Entities.Carrot, p_4_6)
    k_2_p_4_7 = (Entities.Carrot, p_4_7)
    k_2_p_5_1 = (Entities.Carrot, p_5_1)
    k_2_p_5_2 = (Entities.Carrot, p_5_2)
    k_2_p_5_3 = (Entities.Carrot, p_5_3)
    k_2_p_5_4 = (Entities.Carrot, p_5_4)
    k_2_p_5_5 = (Entities.Carrot, p_5_5)
    k_2_p_5_6 = (Entities.Carrot, p_5_6)
    k_2_p_6_2 = (Entities.Carrot, p_6_2)
    k_2_p_6_3 = (Entities.Carrot, p_6_3)
    k_2_p_6_4 = (Entities.Carrot, p_6_4)
    k_2_p_6_5 = (Entities.Carrot, p_6_5)
    k_2_p_7_3 = (Entities.Carrot, p_7_3)
    k_2_p_7_4 = (Entities.Carrot, p_7_4)
    decode = {k_0_p_0_3: 0, k_1_p_0_3: 1, k_2_p_0_3: 1, k_0_p_1_2: 0, k_1_p_1_2: 1, k_2_p_1_2: 1, k_0_p_1_3: 0, k_1_p_1_3: 1, k_2_p_1_3: 1, k_0_p_1_4: 0, k_1_p_1_4: 1, k_2_p_1_4: 1, k_0_p_2_1: 0, k_1_p_2_1: 1, k_2_p_2_1: 1, k_0_p_2_2: 0, k_1_p_2_2: 1, k_2_p_2_2: 1, k_0_p_2_3: 0, k_1_p_2_3: 1, k_2_p_2_3: 1, k_0_p_2_4: 0, k_1_p_2_4: 1, k_2_p_2_4: 1, k_0_p_2_5: 0, k_1_p_2_5: 1, k_2_p_2_5: 1, k_0_p_3_0: 0, k_1_p_3_0: 1, k_2_p_3_0: 1, k_0_p_3_1: 0, k_1_p_3_1: 1, k_2_p_3_1: 1, k_0_p_3_2: 0, k_1_p_3_2: 1, k_2_p_3_2: 1, k_0_p_3_4: 4, k_1_p_3_4: 5, k_2_p_3_4: 1, k_0_p_3_5: 0, k_1_p_3_5: 1, k_2_p_3_5: 1, k_0_p_3_6: 0, k_1_p_3_6: 1, k_2_p_3_6: 1, k_0_p_4_1: 0, k_1_p_4_1: 1, k_2_p_4_1: 1, k_0_p_4_2: 0, k_1_p_4_2: 1, k_2_p_4_2: 1, k_0_p_4_3: 2, k_1_p_4_3: 3, k_2_p_4_3: 1, k_0_p_4_4: 6, k_1_p_4_4: 7, k_2_p_4_4: 1, k_0_p_4_5: 0, k_1_p_4_5: 1, k_2_p_4_5: 1, k_0_p_5_2: 0, k_1_p_5_2: 1, k_2_p_5_2: 1, k_0_p_5_3: 0, k_1_p_5_3: 1, k_2_p_5_3: 1, k_0_p_5_4: 0, k_1_p_5_4: 1, k_2_p_5_4: 1, k_0_p_6_3: 0, k_1_p_6_3: 1, k_2_p_6_3: 1}
    decode_h = {k_0_p_1_3: 0, k_1_p_1_3: 1, k_2_p_1_3: 1, k_0_p_2_2: 0, k_1_p_2_2: 1, k_2_p_2_2: 1, k_0_p_2_3: 0, k_1_p_2_3: 1, k_2_p_2_3: 1, k_0_p_2_4: 0, k_1_p_2_4: 1, k_2_p_2_4: 1, k_0_p_3_1: 0, k_1_p_3_1: 1, k_2_p_3_1: 1, k_0_p_3_2: 0, k_1_p_3_2: 1, k_2_p_3_2: 1, k_0_p_3_3: 2, k_1_p_3_3: 3, k_2_p_3_3: 1, k_0_p_3_4: 6, k_1_p_3_4: 7, k_2_p_3_4: 1, k_0_p_3_5: 0, k_1_p_3_5: 1, k_2_p_3_5: 1, k_0_p_4_0: 0, k_1_p_4_0: 1, k_2_p_4_0: 1, k_0_p_4_1: 0, k_1_p_4_1: 1, k_2_p_4_1: 1, k_0_p_4_2: 0, k_1_p_4_2: 1, k_2_p_4_2: 1, k_0_p_4_4: 4, k_1_p_4_4: 5, k_2_p_4_4: 1, k_0_p_4_5: 0, k_1_p_4_5: 1, k_2_p_4_5: 1, k_0_p_4_6: 0, k_1_p_4_6: 1, k_2_p_4_6: 1, k_0_p_5_1: 0, k_1_p_5_1: 1, k_2_p_5_1: 1, k_0_p_5_2: 0, k_1_p_5_2: 1, k_2_p_5_2: 1, k_0_p_5_3: 0, k_1_p_5_3: 1, k_2_p_5_3: 1, k_0_p_5_4: 0, k_1_p_5_4: 1, k_2_p_5_4: 1, k_0_p_5_5: 0, k_1_p_5_5: 1, k_2_p_5_5: 1, k_0_p_6_2: 0, k_1_p_6_2: 1, k_2_p_6_2: 1, k_0_p_6_3: 0, k_1_p_6_3: 1, k_2_p_6_3: 1, k_0_p_6_4: 0, k_1_p_6_4: 1, k_2_p_6_4: 1, k_0_p_7_3: 0, k_1_p_7_3: 1, k_2_p_7_3: 1}
    decode_v = {k_0_p_0_4: 0, k_1_p_0_4: 1, k_2_p_0_4: 1, k_0_p_1_3: 0, k_1_p_1_3: 1, k_2_p_1_3: 1, k_0_p_1_4: 0, k_1_p_1_4: 1, k_2_p_1_4: 1, k_0_p_1_5: 0, k_1_p_1_5: 1, k_2_p_1_5: 1, k_0_p_2_2: 0, k_1_p_2_2: 1, k_2_p_2_2: 1, k_0_p_2_3: 0, k_1_p_2_3: 1, k_2_p_2_3: 1, k_0_p_2_4: 0, k_1_p_2_4: 1, k_2_p_2_4: 1, k_0_p_2_5: 0, k_1_p_2_5: 1, k_2_p_2_5: 1, k_0_p_2_6: 0, k_1_p_2_6: 1, k_2_p_2_6: 1, k_0_p_3_1: 0, k_1_p_3_1: 1, k_2_p_3_1: 1, k_0_p_3_2: 0, k_1_p_3_2: 1, k_2_p_3_2: 1, k_0_p_3_3: 4, k_1_p_3_3: 5, k_2_p_3_3: 1, k_0_p_3_5: 0, k_1_p_3_5: 1, k_2_p_3_5: 1, k_0_p_3_6: 0, k_1_p_3_6: 1, k_2_p_3_6: 1, k_0_p_3_7: 0, k_1_p_3_7: 1, k_2_p_3_7: 1, k_0_p_4_2: 0, k_1_p_4_2: 1, k_2_p_4_2: 1, k_0_p_4_3: 6, k_1_p_4_3: 7, k_2_p_4_3: 1, k_0_p_4_4: 2, k_1_p_4_4: 3, k_2_p_4_4: 1, k_0_p_4_5: 0, k_1_p_4_5: 1, k_2_p_4_5: 1, k_0_p_4_6: 0, k_1_p_4_6: 1, k_2_p_4_6: 1, k_0_p_5_3: 0, k_1_p_5_3: 1, k_2_p_5_3: 1, k_0_p_5_4: 0, k_1_p_5_4: 1, k_2_p_5_4: 1, k_0_p_5_5: 0, k_1_p_5_5: 1, k_2_p_5_5: 1, k_0_p_6_4: 0, k_1_p_6_4: 1, k_2_p_6_4: 1}
    decode_both = {k_0_p_1_4: 0, k_1_p_1_4: 1, k_2_p_1_4: 1, k_0_p_2_3: 0, k_1_p_2_3: 1, k_2_p_2_3: 1, k_0_p_2_4: 0, k_1_p_2_4: 1, k_2_p_2_4: 1, k_0_p_2_5: 0, k_1_p_2_5: 1, k_2_p_2_5: 1, k_0_p_3_2: 0, k_1_p_3_2: 1, k_2_p_3_2: 1, k_0_p_3_3: 6, k_1_p_3_3: 7, k_2_p_3_3: 1, k_0_p_3_4: 2, k_1_p_3_4: 3, k_2_p_3_4: 1, k_0_p_3_5: 0, k_1_p_3_5: 1, k_2_p_3_5: 1, k_0_p_3_6: 0, k_1_p_3_6: 1, k_2_p_3_6: 1, k_0_p_4_1: 0, k_1_p_4_1: 1, k_2_p_4_1: 1, k_0_p_4_2: 0, k_1_p_4_2: 1, k_2_p_4_2: 1, k_0_p_4_3: 4, k_1_p_4_3: 5, k_2_p_4_3: 1, k_0_p_4_5: 0, k_1_p_4_5: 1, k_2_p_4_5: 1, k_0_p_4_6: 0, k_1_p_4_6: 1, k_2_p_4_6: 1, k_0_p_4_7: 0, k_1_p_4_7: 1, k_2_p_4_7: 1, k_0_p_5_2: 0, k_1_p_5_2: 1, k_2_p_5_2: 1, k_0_p_5_3: 0, k_1_p_5_3: 1, k_2_p_5_3: 1, k_0_p_5_4: 0, k_1_p_5_4: 1, k_2_p_5_4: 1, k_0_p_5_5: 0, k_1_p_5_5: 1, k_2_p_5_5: 1, k_0_p_5_6: 0, k_1_p_5_6: 1, k_2_p_5_6: 1, k_0_p_6_3: 0, k_1_p_6_3: 1, k_2_p_6_3: 1, k_0_p_6_4: 0, k_1_p_6_4: 1, k_2_p_6_4: 1, k_0_p_6_5: 0, k_1_p_6_5: 1, k_2_p_6_5: 1, k_0_p_7_4: 0, k_1_p_7_4: 1, k_2_p_7_4: 1}


def horizontal():
    global h_dir
    global h_back
    global decode
    global decode_h
    global decode_v
    global decode_both
    move(h_dir)
    previous = h_dir
    h_dir = h_back
    h_back = previous
    previous = decode
    decode = decode_h
    decode_h = previous
    previous = decode_v
    decode_v = decode_both
    decode_both = previous


def vertical():
    global v_dir
    global v_back
    global decode
    global decode_v
    global decode_h
    global decode_both
    move(v_dir)
    previous = v_dir
    v_dir = v_back
    v_back = previous
    previous = decode
    decode = decode_v
    decode_v = previous
    previous = decode_h
    decode_h = decode_both
    decode_both = previous


def step_0(target):
    global plan
    horizontal()
    harvest()
    plan = plans[target]
    return True


def step_1(target):
    global plan
    horizontal()
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_2(target):
    global plan
    horizontal()
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_3(target):
    global plan
    vertical()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_4(target):
    global plan
    vertical()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_5(target):
    global plan
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_6(target):
    global plan
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_7(target):
    global plan
    vertical()
    plant(Entities.Bush)
    horizontal()
    harvest()
    plan = plans[target]
    return True


def step_8(target):
    global plan
    vertical()
    plant(Entities.Bush)
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_9(target):
    global plan
    vertical()
    plant(Entities.Bush)
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_10(target):
    global plan
    vertical()
    plant(Entities.Tree)
    horizontal()
    harvest()
    plan = plans[target]
    return True


def step_11(target):
    global plan
    vertical()
    plant(Entities.Tree)
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_12(target):
    global plan
    vertical()
    plant(Entities.Tree)
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_13(target):
    global plan
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_14(target):
    global plan
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_15(target):
    global plan
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_16(target):
    global plan
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_17(target):
    global plan
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_18(target):
    global plan
    horizontal()
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_19(target):
    global plan
    horizontal()
    plant(Entities.Bush)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_20(target):
    global plan
    horizontal()
    plant(Entities.Tree)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_21(target):
    global plan
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_22(target):
    global plan
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_23(target):
    global plan
    horizontal()
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_24(target):
    global plan
    plant(Entities.Bush)
    horizontal()
    harvest()
    plan = plans[target]
    return True


def step_25(target):
    global plan
    plant(Entities.Bush)
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_26(target):
    global plan
    plant(Entities.Bush)
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_27(target):
    global plan
    plant(Entities.Tree)
    horizontal()
    harvest()
    plan = plans[target]
    return True


def step_28(target):
    global plan
    plant(Entities.Tree)
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_29(target):
    global plan
    plant(Entities.Tree)
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_30(target):
    global plan
    vertical()
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_31(target):
    global plan
    vertical()
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_32(target):
    global plan
    vertical()
    plant(Entities.Bush)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_33(target):
    global plan
    vertical()
    plant(Entities.Tree)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_34(target):
    global plan
    plant(Entities.Tree)
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_35(target):
    global plan
    plant(Entities.Tree)
    vertical()
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_36(target):
    global plan
    plant(Entities.Tree)
    vertical()
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_37(target):
    global plan
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_38(target):
    global plan
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_39(target):
    global plan
    plant(Entities.Bush)
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_40(target):
    global plan
    plant(Entities.Bush)
    vertical()
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_41(target):
    global plan
    plant(Entities.Bush)
    vertical()
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_42(target):
    global plan
    plant(Entities.Bush)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_43(target):
    global plan
    horizontal()
    vertical()
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_44(target):
    global plan
    plant(Entities.Tree)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_45(target):
    global plan
    horizontal()
    vertical()
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_46(target):
    global plan
    horizontal()
    vertical()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_47(target):
    global plan
    horizontal()
    vertical()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_48(target):
    global plan
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_0_to_1():
    global plan
    horizontal()
    harvest()
    plan = row_1
    return True


def step_5_to_1():
    global plan
    horizontal()
    harvest_full()
    plan = row_1
    return False


def step_13_to_2():
    global plan
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = row_2
    return False


def step_14_to_3():
    global plan
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = row_3
    return False


def step_5_to_6():
    global plan
    horizontal()
    harvest_full()
    plan = row_6
    return False


def step_5_to_7():
    global plan
    horizontal()
    harvest_full()
    plan = row_7
    return False


def step_5_to_8():
    global plan
    horizontal()
    harvest_full()
    plan = row_8
    return False


def step_5_to_9():
    global plan
    horizontal()
    harvest_full()
    plan = row_9
    return False


def step_3_to_10():
    global plan
    vertical()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = row_10
    return False


def step_5_to_10():
    global plan
    horizontal()
    harvest_full()
    plan = row_10
    return False


def step_4_to_11():
    global plan
    vertical()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = row_11
    return False


def step_5_to_11():
    global plan
    horizontal()
    harvest_full()
    plan = row_11
    return False


def step_6_to_12():
    global plan
    vertical()
    harvest()
    plan = row_12
    return True


def step_15_to_12():
    global plan
    vertical()
    harvest_full()
    plan = row_12
    return False


def step_6_to_19():
    global plan
    vertical()
    harvest()
    plan = row_19
    return True


def step_15_to_19():
    global plan
    vertical()
    harvest_full()
    plan = row_19
    return False


def step_0_to_26():
    global plan
    horizontal()
    harvest()
    plan = row_26
    return True


def step_5_to_26():
    global plan
    horizontal()
    harvest_full()
    plan = row_26
    return False


def step_0_to_31():
    global plan
    horizontal()
    harvest()
    plan = row_31
    return True


def step_5_to_31():
    global plan
    horizontal()
    harvest_full()
    plan = row_31
    return False


def step_6_to_36():
    global plan
    vertical()
    harvest()
    plan = row_36
    return True


def step_6_to_37():
    global plan
    vertical()
    harvest()
    plan = row_37
    return True


def step_5_to_39():
    global plan
    horizontal()
    harvest_full()
    plan = row_39
    return False


def step_21_to_39():
    global plan
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = row_39
    return False


def step_5_to_40():
    global plan
    horizontal()
    harvest_full()
    plan = row_40
    return False


def step_22_to_40():
    global plan
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = row_40
    return False


def step_6_to_41():
    global plan
    vertical()
    harvest()
    plan = row_41
    return True


def step_6_to_42():
    global plan
    vertical()
    harvest()
    plan = row_42
    return True


def step_5_to_44():
    global plan
    horizontal()
    harvest_full()
    plan = row_44
    return False


def step_21_to_44():
    global plan
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = row_44
    return False


def step_5_to_45():
    global plan
    horizontal()
    harvest_full()
    plan = row_45
    return False


def step_22_to_45():
    global plan
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = row_45
    return False


def step_15_to_60():
    global plan
    vertical()
    harvest_full()
    plan = row_60
    return False


def step_15_to_61():
    global plan
    vertical()
    harvest_full()
    plan = row_61
    return False


def step_15_to_62():
    global plan
    vertical()
    harvest_full()
    plan = row_62
    return False


def step_5_to_68():
    global plan
    horizontal()
    harvest_full()
    plan = row_68
    return False


def step_15_to_87():
    global plan
    vertical()
    harvest_full()
    plan = row_87
    return False


def step_15_to_88():
    global plan
    vertical()
    harvest_full()
    plan = row_88
    return False


def step_15_to_89():
    global plan
    vertical()
    harvest_full()
    plan = row_89
    return False


def step_5_to_93():
    global plan
    horizontal()
    harvest_full()
    plan = row_93
    return False


def step_0_to_110():
    global plan
    horizontal()
    harvest()
    plan = row_110
    return True


def step_5_to_110():
    global plan
    horizontal()
    harvest_full()
    plan = row_110
    return False


def step_21_to_110():
    global plan
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = row_110
    return False


def step_0_to_111():
    global plan
    horizontal()
    harvest()
    plan = row_111
    return True


def step_5_to_111():
    global plan
    horizontal()
    harvest_full()
    plan = row_111
    return False


def step_22_to_111():
    global plan
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = row_111
    return False


def step_5_to_112():
    global plan
    horizontal()
    harvest_full()
    plan = row_112
    return False


def step_5_to_113():
    global plan
    horizontal()
    harvest_full()
    plan = row_113
    return False


def step_15_to_114():
    global plan
    vertical()
    harvest_full()
    plan = row_114
    return False


def step_5_to_121():
    global plan
    horizontal()
    harvest_full()
    plan = row_121
    return False


def step_5_to_123():
    global plan
    horizontal()
    harvest_full()
    plan = row_123
    return False


def step_0_to_125():
    global plan
    horizontal()
    harvest()
    plan = row_125
    return True


def step_5_to_125():
    global plan
    horizontal()
    harvest_full()
    plan = row_125
    return False


def step_21_to_125():
    global plan
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = row_125
    return False


def step_0_to_126():
    global plan
    horizontal()
    harvest()
    plan = row_126
    return True


def step_5_to_126():
    global plan
    horizontal()
    harvest_full()
    plan = row_126
    return False


def step_22_to_126():
    global plan
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = row_126
    return False


def step_15_to_127():
    global plan
    vertical()
    harvest_full()
    plan = row_127
    return False


def step_5_to_134():
    global plan
    horizontal()
    harvest_full()
    plan = row_134
    return False


def step_5_to_135():
    global plan
    horizontal()
    harvest_full()
    plan = row_135
    return False


def step_5_to_136():
    global plan
    horizontal()
    harvest_full()
    plan = row_136
    return False


def step_5_to_138():
    global plan
    horizontal()
    harvest_full()
    plan = row_138
    return False


def step_15_to_140():
    global plan
    vertical()
    harvest_full()
    plan = row_140
    return False


def step_15_to_147():
    global plan
    vertical()
    harvest_full()
    plan = row_147
    return False


def step_5_to_160():
    global plan
    horizontal()
    harvest_full()
    plan = row_160
    return False


def step_5_to_161():
    global plan
    horizontal()
    harvest_full()
    plan = row_161
    return False


def step_5_to_163():
    global plan
    horizontal()
    harvest_full()
    plan = row_163
    return False


def step_5_to_164():
    global plan
    horizontal()
    harvest_full()
    plan = row_164
    return False


def step_15_to_166():
    global plan
    vertical()
    harvest_full()
    plan = row_166
    return False


def step_15_to_173():
    global plan
    vertical()
    harvest_full()
    plan = row_173
    return False


def step_5_to_186():
    global plan
    horizontal()
    harvest_full()
    plan = row_186
    return False


def step_5_to_187():
    global plan
    horizontal()
    harvest_full()
    plan = row_187
    return False


def step_5_to_189():
    global plan
    horizontal()
    harvest_full()
    plan = row_189
    return False


def step_5_to_190():
    global plan
    horizontal()
    harvest_full()
    plan = row_190
    return False


def step_5_to_236():
    global plan
    horizontal()
    harvest_full()
    plan = row_236
    return False


def step_5_to_312():
    global plan
    horizontal()
    harvest_full()
    plan = row_312
    return False


def step_6_to_352():
    global plan
    vertical()
    harvest()
    plan = row_352
    return True


def step_6_to_353():
    global plan
    vertical()
    harvest()
    plan = row_353
    return True


def step_15_to_354():
    global plan
    vertical()
    harvest_full()
    plan = row_354
    return False


def step_6_to_376():
    global plan
    vertical()
    harvest()
    plan = row_376
    return True


def step_6_to_382():
    global plan
    vertical()
    harvest()
    plan = row_382
    return True


def step_6_to_388():
    global plan
    vertical()
    harvest()
    plan = row_388
    return True


def step_6_to_389():
    global plan
    vertical()
    harvest()
    plan = row_389
    return True


def step_15_to_390():
    global plan
    vertical()
    harvest_full()
    plan = row_390
    return False


def step_6_to_412():
    global plan
    vertical()
    harvest()
    plan = row_412
    return True


def step_6_to_418():
    global plan
    vertical()
    harvest()
    plan = row_418
    return True


def step_13_to_424():
    global plan
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = row_424
    return False


def step_14_to_432():
    global plan
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = row_432
    return False


def step_13_to_456():
    global plan
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = row_456
    return False


def step_14_to_463():
    global plan
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = row_463
    return False


def step_5_to_589():
    global plan
    horizontal()
    harvest_full()
    plan = row_589
    return False


def step_5_to_590():
    global plan
    horizontal()
    harvest_full()
    plan = row_590
    return False


def step_0_to_595():
    global plan
    horizontal()
    harvest()
    plan = row_595
    return True


def step_5_to_595():
    global plan
    horizontal()
    harvest_full()
    plan = row_595
    return False


def step_0_to_610():
    global plan
    horizontal()
    harvest()
    plan = row_610
    return True


def step_5_to_610():
    global plan
    horizontal()
    harvest_full()
    plan = row_610
    return False


def prepare_plans():
    global row_1
    row_1 = (step_5_to_1, harvest, step_5_to_8, step_5_to_9, step_3_to_10, step_4_to_11, step_5_to_6, step_5_to_7)
    global row_2
    row_2 = (step_6_to_12, harvest, (13).step_6, (14).step_6, (15).step_3, (16).step_4, (17).step_6, (18).step_6)
    global row_3
    row_3 = (step_6_to_19, harvest, (20).step_6, (21).step_6, (22).step_3, (23).step_4, (24).step_6, (25).step_6)
    global row_6
    row_6 = (step_3_to_10, harvest, (36).step_7, (37).step_7, step_3_to_10, (38).step_4, (39).step_8, (40).step_9)
    global row_7
    row_7 = (step_4_to_11, harvest, (41).step_10, (42).step_10, (43).step_3, step_4_to_11, (44).step_11, (45).step_12)
    global row_8
    row_8 = ((46).step_6, step_13_to_2, step_13_to_2, step_13_to_2, (47).step_3, (48).step_4, (49).step_6, (50).step_6)
    global row_9
    row_9 = ((51).step_6, step_14_to_3, step_14_to_3, step_14_to_3, (52).step_3, (53).step_4, (54).step_6, (55).step_6)
    global row_10
    row_10 = (step_5_to_26, harvest, (56).step_5, (57).step_5, (27).step_5, (28).step_5, (29).step_5, (30).step_5)
    global row_11
    row_11 = (step_5_to_31, harvest, (58).step_5, (59).step_5, (32).step_5, (33).step_5, (34).step_5, (35).step_5)
    global row_12
    row_12 = (step_15_to_60, harvest, (61).step_1, (62).step_2, (63).step_15, (64).step_15, step_15_to_60, (65).step_15)
    global row_19
    row_19 = (step_15_to_87, harvest, (88).step_1, (89).step_2, (90).step_15, (91).step_15, (92).step_15, step_15_to_87)
    global row_26
    row_26 = (step_5_to_10, harvest, (47).step_5, (52).step_5, (110).step_3, (111).step_4, step_5_to_10, (43).step_5)
    global row_31
    row_31 = (step_5_to_11, harvest, (48).step_5, (53).step_5, (125).step_3, (126).step_4, (38).step_5, step_5_to_11)
    global row_36
    row_36 = (step_15_to_140, harvest, (141).step_15, (142).step_15, (143).step_15, (144).step_15, (145).step_15, (146).step_15)
    global row_37
    row_37 = (step_15_to_147, harvest, (148).step_15, (149).step_15, (150).step_15, (151).step_15, (152).step_15, (153).step_15)
    global row_39
    row_39 = (step_5_to_110, harvest, step_5_to_160, step_5_to_161, step_5_to_112, (162).step_5, step_5_to_39, step_5_to_123)
    global row_40
    row_40 = (step_5_to_125, harvest, step_5_to_163, step_5_to_164, (165).step_5, step_5_to_134, step_5_to_44, step_5_to_138)
    global row_41
    row_41 = (step_15_to_166, harvest, (167).step_15, (168).step_15, (169).step_15, (170).step_15, (171).step_15, (172).step_15)
    global row_42
    row_42 = (step_15_to_173, harvest, (174).step_15, (175).step_15, (176).step_15, (177).step_15, (178).step_15, (179).step_15)
    global row_44
    row_44 = (step_5_to_111, harvest, step_5_to_186, step_5_to_187, step_5_to_113, (188).step_5, step_5_to_121, step_5_to_40)
    global row_45
    row_45 = (step_5_to_126, harvest, step_5_to_189, step_5_to_190, (191).step_5, step_5_to_135, step_5_to_136, step_5_to_45)
    global row_60
    row_60 = (step_15_to_12, harvest, (13).step_15, (14).step_15, (76).step_15, (75).step_15, (17).step_15, (18).step_15)
    global row_61
    row_61 = (step_15_to_61, harvest, (66).step_15, (214).step_0, (215).step_15, (216).step_15, (77).step_15, (83).step_15)
    global row_62
    row_62 = (step_15_to_88, harvest, (217).step_0, (100).step_15, (218).step_15, (219).step_15, (104).step_15, (108).step_15)
    global row_68
    row_68 = (step_5_to_236, harvest, (142).step_5, (149).step_5, step_5_to_236, (237).step_6, (238).step_6, (239).step_6)
    global row_87
    row_87 = (step_15_to_19, harvest, (20).step_15, (21).step_15, (103).step_15, (102).step_15, (24).step_15, (25).step_15)
    global row_88
    row_88 = (step_15_to_62, harvest, (67).step_15, (298).step_0, (262).step_15, (260).step_15, (78).step_15, (82).step_15)
    global row_89
    row_89 = (step_15_to_89, harvest, (299).step_0, (101).step_15, (300).step_15, (301).step_15, (105).step_15, (107).step_15)
    global row_93
    row_93 = (step_5_to_312, harvest, (167).step_5, (174).step_5, (313).step_6, step_5_to_312, (314).step_6, (315).step_6)
    global row_110
    row_110 = (step_5_to_110, harvest, step_5_to_160, step_5_to_161, step_5_to_112, step_6_to_352, step_5_to_39, step_5_to_123)
    global row_111
    row_111 = (step_5_to_125, harvest, step_5_to_163, step_5_to_164, step_6_to_353, step_5_to_134, step_5_to_44, step_5_to_138)
    global row_112
    row_112 = (step_5_to_110, harvest, step_5_to_160, step_5_to_161, step_5_to_112, (117).step_6, step_5_to_39, step_5_to_123)
    global row_113
    row_113 = (step_5_to_125, harvest, step_5_to_163, step_5_to_164, (130).step_6, step_5_to_134, step_5_to_44, step_5_to_138)
    global row_114
    row_114 = (step_15_to_354, harvest, step_15_to_354, (237).step_0, (272).step_15, (277).step_15, (355).step_0, (356).step_0)
    global row_121
    row_121 = (step_6_to_376, harvest, (377).step_6, (378).step_6, (379).step_6, (121).step_18, (137).step_6, (380).step_6)
    global row_123
    row_123 = (step_6_to_382, harvest, (383).step_6, (384).step_6, (123).step_18, (385).step_6, (122).step_6, (386).step_6)
    global row_125
    row_125 = (step_5_to_111, harvest, step_5_to_186, step_5_to_187, step_5_to_113, step_6_to_388, step_5_to_121, step_5_to_40)
    global row_126
    row_126 = (step_5_to_126, harvest, step_5_to_189, step_5_to_190, step_6_to_389, step_5_to_135, step_5_to_136, step_5_to_45)
    global row_127
    row_127 = (step_15_to_390, harvest, (313).step_0, step_15_to_390, (288).step_15, (293).step_15, (391).step_0, (392).step_0)
    global row_134
    row_134 = (step_5_to_111, harvest, step_5_to_186, step_5_to_187, step_5_to_113, (118).step_6, step_5_to_121, step_5_to_40)
    global row_135
    row_135 = (step_5_to_126, harvest, step_5_to_189, step_5_to_190, (131).step_6, step_5_to_135, step_5_to_136, step_5_to_45)
    global row_136
    row_136 = (step_6_to_412, harvest, (413).step_6, (414).step_6, (415).step_6, (136).step_18, (416).step_6, (139).step_6)
    global row_138
    row_138 = (step_6_to_418, harvest, (419).step_6, (420).step_6, (138).step_18, (421).step_6, (422).step_6, (124).step_6)
    global row_140
    row_140 = ((36).step_15, step_13_to_424, step_13_to_424, step_13_to_424, (425).step_15, (426).step_15, (36).step_15, (202).step_15)
    global row_147
    row_147 = ((37).step_15, step_14_to_432, step_14_to_432, step_14_to_432, (433).step_15, (434).step_15, (37).step_15, (213).step_15)
    global row_160
    row_160 = (step_6_to_36, (448).step_13, (448).step_13, (448).step_13, (160).step_18, (426).step_6, step_6_to_36, (448).step_13)
    global row_161
    row_161 = (step_6_to_37, (449).step_14, (449).step_14, (449).step_14, (161).step_18, (434).step_6, step_6_to_37, (449).step_14)
    global row_163
    row_163 = (step_6_to_41, (451).step_13, (451).step_13, (451).step_13, (163).step_18, (452).step_6, (451).step_13, step_6_to_41)
    global row_164
    row_164 = (step_6_to_42, (453).step_14, (453).step_14, (453).step_14, (164).step_18, (454).step_6, (453).step_14, step_6_to_42)
    global row_166
    row_166 = ((41).step_15, step_13_to_456, step_13_to_456, step_13_to_456, (457).step_15, (452).step_15, (201).step_15, (41).step_15)
    global row_173
    row_173 = ((42).step_15, step_14_to_463, step_14_to_463, step_14_to_463, (464).step_15, (454).step_15, (212).step_15, (42).step_15)
    global row_186
    row_186 = (step_6_to_36, (478).step_13, (478).step_13, (478).step_13, (425).step_6, (186).step_18, step_6_to_36, (478).step_13)
    global row_187
    row_187 = (step_6_to_37, (479).step_14, (479).step_14, (479).step_14, (433).step_6, (187).step_18, step_6_to_37, (479).step_14)
    global row_189
    row_189 = (step_6_to_41, (481).step_13, (481).step_13, (481).step_13, (457).step_6, (189).step_18, (481).step_13, step_6_to_41)
    global row_190
    row_190 = (step_6_to_42, (482).step_14, (482).step_14, (482).step_14, (464).step_6, (190).step_18, (482).step_14, step_6_to_42)
    global row_236
    row_236 = (step_5_to_68, harvest, (526).step_5, (527).step_5, (71).step_5, (72).step_5, (73).step_5, (74).step_5)
    global row_312
    row_312 = (step_5_to_93, harvest, (566).step_5, (554).step_5, (96).step_5, (97).step_5, (98).step_5, (99).step_5)
    global row_352
    row_352 = ((587).step_0, step_22_to_111, (352).step_18, (246).step_0, step_22_to_111, step_22_to_111, step_22_to_111, step_22_to_111)
    global row_353
    row_353 = ((588).step_0, step_21_to_110, (353).step_18, (240).step_0, step_21_to_110, step_21_to_110, step_21_to_110, step_21_to_110)
    global row_354
    row_354 = (step_15_to_114, harvest, (115).step_15, (116).step_15, (480).step_15, (450).step_15, (119).step_15, (120).step_15)
    global row_376
    row_376 = ((417).step_15, step_21_to_39, (417).step_15, (238).step_0, (273).step_15, (278).step_15, step_21_to_39, step_21_to_39)
    global row_382
    row_382 = ((381).step_15, step_22_to_40, (381).step_15, (239).step_0, (274).step_15, (279).step_15, step_22_to_40, step_22_to_40)
    global row_388
    row_388 = ((587).step_0, step_22_to_126, (322).step_0, (388).step_18, step_22_to_126, step_22_to_126, step_22_to_126, step_22_to_126)
    global row_389
    row_389 = ((588).step_0, step_21_to_125, (316).step_0, (389).step_18, step_21_to_125, step_21_to_125, step_21_to_125, step_21_to_125)
    global row_390
    row_390 = (step_15_to_127, harvest, (128).step_15, (129).step_15, (483).step_15, (455).step_15, (132).step_15, (133).step_15)
    global row_412
    row_412 = ((423).step_15, step_21_to_44, (314).step_0, (423).step_15, (290).step_15, (295).step_15, step_21_to_44, step_21_to_44)
    global row_418
    row_418 = ((387).step_15, step_22_to_45, (315).step_0, (387).step_15, (291).step_15, (296).step_15, step_22_to_45, step_22_to_45)
    global row_424
    row_424 = (step_0_to_595, harvest, (596).step_6, (236).step_6, (597).step_0, (354).step_0, (417).step_0, (381).step_0)
    global row_432
    row_432 = (step_0_to_595, harvest, (312).step_6, (599).step_6, (597).step_0, (354).step_0, (417).step_0, (381).step_0)
    global row_456
    row_456 = (step_0_to_610, harvest, (596).step_6, (236).step_6, (390).step_0, (600).step_0, (423).step_0, (387).step_0)
    global row_463
    row_463 = (step_0_to_610, harvest, (312).step_6, (599).step_6, (390).step_0, (600).step_0, (423).step_0, (387).step_0)
    global row_589
    row_589 = (step_5_to_595, harvest, (140).step_5, (147).step_5, (597).step_5, (354).step_5, (417).step_5, (381).step_5)
    global row_590
    row_590 = (step_5_to_610, harvest, (166).step_5, (173).step_5, (390).step_5, (600).step_5, (423).step_5, (387).step_5)
    global row_595
    row_595 = (step_5_to_589, harvest, (217).step_5, (214).step_5, (353).step_15, (352).step_15, step_5_to_589, (667).step_5)
    global row_610
    row_610 = (step_5_to_590, harvest, (299).step_5, (298).step_5, (389).step_15, (388).step_15, (672).step_5, step_5_to_590)
    return (
        (step_0_to_1, harvest, (2).step_1, (3).step_2, (4).step_3, (5).step_4, (6).step_0, (7).step_0),
        row_1,
        row_2,
        row_3,
        (step_0_to_26, harvest, (15).step_1, (22).step_2, (27).step_0, (28).step_0, (29).step_0, (30).step_0),
        (step_0_to_31, harvest, (16).step_1, (23).step_2, (32).step_0, (33).step_0, (34).step_0, (35).step_0),
        row_6,
        row_7,
        row_8,
        row_9,
        row_10,
        row_11,
        row_12,
        (step_15_to_60, harvest, (66).step_1, (67).step_2, (63).step_15, (64).step_15, step_15_to_60, (65).step_15),
        ((68).step_0, harvest, (69).step_16, (70).step_17, (71).step_0, (72).step_0, (73).step_0, (74).step_0),
        (step_0_to_26, harvest, (13).step_6, (57).step_0, (27).step_0, (75).step_6, (29).step_0, (30).step_0),
        (step_0_to_31, harvest, (13).step_6, (59).step_0, (76).step_6, (33).step_0, (34).step_0, (35).step_0),
        ((77).step_1, harvest, (77).step_1, (78).step_2, (79).step_16, (80).step_16, (77).step_1, (81).step_16),
        ((82).step_2, harvest, (83).step_1, (82).step_2, (84).step_17, (85).step_17, (82).step_2, (86).step_17),
        row_19,
        ((93).step_0, harvest, (94).step_16, (95).step_17, (96).step_0, (97).step_0, (98).step_0, (99).step_0),
        (step_15_to_87, harvest, (100).step_1, (101).step_2, (90).step_15, (91).step_15, (92).step_15, step_15_to_87),
        (step_0_to_26, harvest, (56).step_0, (21).step_6, (27).step_0, (102).step_6, (29).step_0, (30).step_0),
        (step_0_to_31, harvest, (58).step_0, (21).step_6, (103).step_6, (33).step_0, (34).step_0, (35).step_0),
        ((104).step_1, harvest, (104).step_1, (105).step_2, (79).step_16, (80).step_16, (106).step_16, (104).step_1),
        ((107).step_2, harvest, (108).step_1, (107).step_2, (84).step_17, (85).step_17, (109).step_17, (107).step_2),
        row_26,
        (step_5_to_10, harvest, (47).step_5, (52).step_5, (112).step_3, (113).step_4, step_5_to_10, (43).step_5),
        ((114).step_6, harvest, (115).step_6, (116).step_6, (117).step_7, (118).step_10, (119).step_6, (120).step_6),
        ((39).step_3, harvest, (36).step_7, (37).step_7, (39).step_3, (121).step_4, (39).step_3, (122).step_7),
        ((40).step_4, harvest, (41).step_10, (42).step_10, (123).step_3, (40).step_4, (40).step_4, (124).step_10),
        row_31,
        ((127).step_6, harvest, (128).step_6, (129).step_6, (130).step_7, (131).step_10, (132).step_6, (133).step_6),
        (step_5_to_11, harvest, (48).step_5, (53).step_5, (134).step_3, (135).step_4, (38).step_5, step_5_to_11),
        ((44).step_3, harvest, (36).step_7, (37).step_7, (44).step_3, (136).step_4, (137).step_7, (44).step_3),
        ((45).step_4, harvest, (41).step_10, (42).step_10, (138).step_3, (45).step_4, (139).step_10, (45).step_4),
        row_36,
        row_37,
        ((154).step_6, harvest, (155).step_6, (156).step_6, (157).step_6, (38).step_18, (158).step_6, (159).step_6),
        row_39,
        row_40,
        row_41,
        row_42,
        ((180).step_6, harvest, (181).step_6, (182).step_6, (43).step_18, (183).step_6, (184).step_6, (185).step_6),
        row_44,
        row_45,
        ((192).step_15, harvest, (36).step_1, (41).step_2, (193).step_15, (194).step_15, (195).step_15, (196).step_15),
        ((46).step_6, (197).step_13, (197).step_13, (197).step_13, (47).step_18, (198).step_6, (49).step_6, (50).step_6),
        ((46).step_6, (199).step_13, (199).step_13, (199).step_13, (200).step_6, (48).step_18, (49).step_6, (50).step_6),
        ((36).step_1, harvest, (36).step_1, (201).step_2, (143).step_19, harvest, (145).step_19, (146).step_19),
        ((41).step_2, harvest, (202).step_1, (41).step_2, (169).step_20, harvest, (171).step_20, (172).step_20),
        ((203).step_15, harvest, (37).step_1, (42).step_2, (204).step_15, (205).step_15, (206).step_15, (207).step_15),
        ((51).step_6, (208).step_14, (208).step_14, (208).step_14, (52).step_18, (209).step_6, (54).step_6, (55).step_6),
        ((51).step_6, (210).step_14, (210).step_14, (210).step_14, (211).step_6, (53).step_18, (54).step_6, (55).step_6),
        ((37).step_1, harvest, (37).step_1, (212).step_2, harvest, (151).step_19, (152).step_19, (153).step_19),
        ((42).step_2, harvest, (213).step_1, (42).step_2, harvest, (177).step_20, (178).step_20, (179).step_20),
        (step_6_to_36, (15).step_13, (15).step_13, (15).step_13, (160).step_3, (186).step_4, step_6_to_36, (202).step_6),
        (step_6_to_37, (22).step_14, (22).step_14, (22).step_14, (161).step_3, (187).step_4, step_6_to_37, (213).step_6),
        (step_6_to_41, (16).step_13, (16).step_13, (16).step_13, (163).step_3, (189).step_4, (201).step_6, step_6_to_41),
        (step_6_to_42, (23).step_14, (23).step_14, (23).step_14, (164).step_3, (190).step_4, (212).step_6, step_6_to_42),
        row_60,
        row_61,
        row_62,
        ((220).step_0, (221).step_21, (63).step_18, (222).step_0, (221).step_21, (221).step_21, (223).step_0, (224).step_0),
        ((225).step_0, (226).step_22, (64).step_18, (227).step_0, (226).step_22, (226).step_22, (228).step_0, (229).step_0),
        ((230).step_0, harvest, (65).step_18, (231).step_0, (232).step_0, (233).step_0, (234).step_0, (235).step_0),
        (step_15_to_61, harvest, (66).step_15, (69).step_0, (215).step_15, (216).step_15, (77).step_15, (83).step_15),
        (step_15_to_88, harvest, (94).step_0, (100).step_15, (218).step_15, (219).step_15, (104).step_15, (108).step_15),
        row_68,
        ((69).step_18, (67).step_14, (67).step_14, (67).step_14, (69).step_18, (67).step_14, (67).step_14, (67).step_14),
        ((70).step_18, (101).step_14, (101).step_14, (101).step_14, (101).step_14, (70).step_18, (101).step_14, (101).step_14),
        ((240).step_6, harvest, (241).step_6, (242).step_6, (71).step_18, (243).step_6, (244).step_6, (245).step_6),
        ((246).step_6, harvest, (247).step_6, (248).step_6, (72).step_18, (249).step_6, (250).step_6, (251).step_6),
        (step_5_to_236, harvest, (142).step_5, (149).step_5, step_5_to_236, (252).step_5, (253).step_5, (254).step_5),
        ((255).step_6, harvest, (256).step_6, (257).step_6, (74).step_18, (237).step_6, (258).step_6, (259).step_6),
        ((80).step_0, (16).step_22, (216).step_1, (260).step_2, (16).step_22, (16).step_22, (80).step_0, (261).step_0),
        ((79).step_0, (15).step_21, (215).step_1, (262).step_2, (15).step_21, (15).step_21, (79).step_0, (263).step_0),
        (step_15_to_61, harvest, (66).step_15, (264).step_15, (215).step_15, (216).step_15, (77).step_15, (83).step_15),
        ((265).step_0, harvest, (266).step_0, (78).step_18, (267).step_0, (268).step_0, (106).step_0, (269).step_0),
        ((270).step_5, harvest, (143).step_5, (150).step_5, (271).step_5, (272).step_5, (273).step_5, (274).step_5),
        ((275).step_5, harvest, (144).step_5, (151).step_5, (276).step_5, (277).step_5, (278).step_5, (279).step_5),
        ((280).step_5, (82).step_14, (146).step_5, (153).step_5, (280).step_5, (82).step_14, (82).step_14, (82).step_14),
        (step_15_to_88, harvest, (281).step_15, (100).step_15, (218).step_15, (219).step_15, (104).step_15, (108).step_15),
        ((282).step_0, harvest, (83).step_18, (283).step_0, (284).step_0, (285).step_0, (81).step_0, (286).step_0),
        ((287).step_5, harvest, (169).step_5, (176).step_5, (288).step_5, (289).step_5, (290).step_5, (291).step_5),
        ((292).step_5, harvest, (170).step_5, (177).step_5, (293).step_5, (294).step_5, (295).step_5, (296).step_5),
        ((297).step_5, (107).step_14, (172).step_5, (179).step_5, (107).step_14, (297).step_5, (107).step_14, (107).step_14),
        row_87,
        row_88,
        row_89,
        ((220).step_0, (302).step_21, (303).step_0, (90).step_18, (302).step_21, (302).step_21, (223).step_0, (224).step_0),
        ((225).step_0, (304).step_22, (305).step_0, (91).step_18, (304).step_22, (304).step_22, (228).step_0, (229).step_0),
        ((306).step_0, harvest, (307).step_0, (92).step_18, (308).step_0, (309).step_0, (310).step_0, (311).step_0),
        row_93,
        ((94).step_18, (66).step_13, (66).step_13, (66).step_13, (94).step_18, (66).step_13, (66).step_13, (66).step_13),
        ((95).step_18, (100).step_13, (100).step_13, (100).step_13, (100).step_13, (95).step_18, (100).step_13, (100).step_13),
        ((316).step_6, harvest, (317).step_6, (318).step_6, (319).step_6, (96).step_18, (320).step_6, (321).step_6),
        ((322).step_6, harvest, (323).step_6, (324).step_6, (325).step_6, (97).step_18, (326).step_6, (327).step_6),
        ((328).step_6, harvest, (329).step_6, (330).step_6, (313).step_6, (98).step_18, (331).step_6, (332).step_6),
        (step_5_to_312, harvest, (167).step_5, (174).step_5, (333).step_5, step_5_to_312, (334).step_5, (335).step_5),
        (step_15_to_62, harvest, (67).step_15, (70).step_0, (262).step_15, (260).step_15, (78).step_15, (82).step_15),
        (step_15_to_89, harvest, (95).step_0, (101).step_15, (300).step_15, (301).step_15, (105).step_15, (107).step_15),
        ((85).step_0, (23).step_22, (219).step_1, (301).step_2, (23).step_22, (23).step_22, (336).step_0, (85).step_0),
        ((84).step_0, (22).step_21, (218).step_1, (300).step_2, (22).step_21, (22).step_21, (337).step_0, (84).step_0),
        (step_15_to_62, harvest, (67).step_15, (338).step_15, (262).step_15, (260).step_15, (78).step_15, (82).step_15),
        ((339).step_0, harvest, (340).step_0, (105).step_18, (341).step_0, (342).step_0, (343).step_0, (109).step_0),
        ((344).step_5, (77).step_13, (145).step_5, (152).step_5, (344).step_5, (77).step_13, (77).step_13, (77).step_13),
        (step_15_to_89, harvest, (345).step_15, (101).step_15, (300).step_15, (301).step_15, (105).step_15, (107).step_15),
        ((346).step_0, harvest, (108).step_18, (347).step_0, (348).step_0, (349).step_0, (350).step_0, (86).step_0),
        ((351).step_5, (104).step_13, (171).step_5, (178).step_5, (104).step_13, (351).step_5, (104).step_13, (104).step_13),
        row_110,
        row_111,
        row_112,
        row_113,
        row_114,
        ((357).step_0, harvest, (115).step_18, (358).step_0, (359).step_0, (360).step_0, (361).step_0, (362).step_0),
        ((363).step_0, harvest, (116).step_18, (364).step_0, (365).step_0, (366).step_0, (367).step_0, (368).step_0),
        ((117).step_18, (113).step_22, (117).step_18, (113).step_22, (113).step_22, (113).step_22, (113).step_22, (113).step_22),
        ((118).step_18, (135).step_22, (135).step_22, (118).step_18, (135).step_22, (135).step_22, (135).step_22, (135).step_22),
        (step_15_to_354, harvest, step_15_to_354, (252).step_15, (272).step_15, (277).step_15, (369).step_15, (370).step_15),
        ((371).step_0, harvest, (120).step_18, (237).step_0, (372).step_0, (373).step_0, (374).step_0, (375).step_0),
        row_121,
        ((381).step_15, step_22_to_40, (381).step_15, step_22_to_40, (274).step_15, (279).step_15, step_22_to_40, step_22_to_40),
        row_123,
        ((387).step_15, step_22_to_45, step_22_to_45, (387).step_15, (291).step_15, (296).step_15, step_22_to_45, step_22_to_45),
        row_125,
        row_126,
        row_127,
        ((393).step_0, harvest, (394).step_0, (128).step_18, (395).step_0, (396).step_0, (397).step_0, (398).step_0),
        ((399).step_0, harvest, (400).step_0, (129).step_18, (401).step_0, (402).step_0, (403).step_0, (404).step_0),
        ((130).step_18, (112).step_21, (130).step_18, (112).step_21, (112).step_21, (112).step_21, (112).step_21, (112).step_21),
        ((131).step_18, (134).step_21, (134).step_21, (131).step_18, (134).step_21, (134).step_21, (134).step_21, (134).step_21),
        ((405).step_0, harvest, (313).step_0, (132).step_18, (406).step_0, (407).step_0, (408).step_0, (409).step_0),
        (step_15_to_390, harvest, (333).step_15, step_15_to_390, (288).step_15, (293).step_15, (410).step_15, (411).step_15),
        row_134,
        row_135,
        row_136,
        ((417).step_15, step_21_to_39, (417).step_15, step_21_to_39, (273).step_15, (278).step_15, step_21_to_39, step_21_to_39),
        row_138,
        ((423).step_15, step_21_to_44, step_21_to_44, (423).step_15, (290).step_15, (295).step_15, step_21_to_44, step_21_to_44),
        row_140,
        ((36).step_15, (427).step_13, (427).step_13, (427).step_13, (425).step_15, (426).step_15, (36).step_15, (202).step_15),
        ((142).step_18, (428).step_13, (428).step_13, (428).step_13, (428).step_13, (428).step_13, (142).step_18, (256).step_23),
        ((143).step_18, (427).step_21, (427).step_21, (427).step_21, (427).step_21, (427).step_21, (143).step_18, (427).step_21),
        ((144).step_18, (429).step_13, (429).step_13, (429).step_13, (429).step_13, (429).step_13, (144).step_18, (429).step_13),
        ((145).step_18, (430).step_13, (77).step_1, (430).step_13, (430).step_13, (430).step_13, (145).step_18, (430).step_13),
        ((146).step_18, (431).step_13, (431).step_13, (82).step_2, (431).step_13, (431).step_13, (146).step_18, (431).step_13),
        row_147,
        ((37).step_15, (435).step_14, (435).step_14, (435).step_14, (433).step_15, (434).step_15, (37).step_15, (213).step_15),
        ((149).step_18, (436).step_14, (436).step_14, (436).step_14, (436).step_14, (436).step_14, (149).step_18, (257).step_23),
        ((150).step_18, (428).step_21, (428).step_21, (428).step_21, (428).step_21, (428).step_21, (150).step_18, (428).step_21),
        ((151).step_18, (437).step_14, (437).step_14, (437).step_14, (437).step_14, (437).step_14, (151).step_18, (437).step_14),
        ((152).step_18, (438).step_14, (77).step_1, (438).step_14, (438).step_14, (438).step_14, (152).step_18, (438).step_14),
        ((153).step_18, (439).step_14, (439).step_14, (82).step_2, (439).step_14, (439).step_14, (153).step_18, (439).step_14),
        ((440).step_15, (10).step_21, (376).step_1, (412).step_2, (441).step_15, (442).step_15, (10).step_21, (10).step_21),
        ((443).step_0, (36).step_24, (377).step_1, (413).step_2, (36).step_24, (36).step_24, (444).step_0, (36).step_24),
        ((445).step_0, (37).step_24, (378).step_1, (414).step_2, (37).step_24, (37).step_24, (37).step_24, (446).step_0),
        ((447).step_0, (10).step_21, (379).step_1, (415).step_2, (10).step_21, (10).step_21, (10).step_21, (10).step_21),
        ((137).step_1, (39).step_25, (137).step_1, (416).step_2, (39).step_25, (39).step_25, (39).step_25, (39).step_25),
        ((139).step_2, (40).step_26, (380).step_1, (139).step_2, (40).step_26, (40).step_26, (40).step_26, (40).step_26),
        row_160,
        row_161,
        ((114).step_6, harvest, (115).step_6, (116).step_6, (117).step_23, (450).step_6, (119).step_6, (120).step_6),
        row_163,
        row_164,
        ((127).step_6, harvest, (128).step_6, (129).step_6, (130).step_23, (455).step_6, (132).step_6, (133).step_6),
        row_166,
        ((167).step_18, (458).step_13, (458).step_13, (458).step_13, (458).step_13, (458).step_13, (329).step_23, (167).step_18),
        ((41).step_15, (459).step_13, (459).step_13, (459).step_13, (457).step_15, (452).step_15, (201).step_15, (41).step_15),
        ((169).step_18, (435).step_21, (435).step_21, (435).step_21, (435).step_21, (435).step_21, (435).step_21, (169).step_18),
        ((170).step_18, (460).step_13, (460).step_13, (460).step_13, (460).step_13, (460).step_13, (460).step_13, (170).step_18),
        ((171).step_18, (461).step_13, (104).step_1, (461).step_13, (461).step_13, (461).step_13, (461).step_13, (171).step_18),
        ((172).step_18, (462).step_13, (462).step_13, (107).step_2, (462).step_13, (462).step_13, (462).step_13, (172).step_18),
        row_173,
        ((174).step_18, (465).step_14, (465).step_14, (465).step_14, (465).step_14, (465).step_14, (330).step_23, (174).step_18),
        ((42).step_15, (466).step_14, (466).step_14, (466).step_14, (464).step_15, (454).step_15, (212).step_15, (42).step_15),
        ((176).step_18, (436).step_21, (436).step_21, (436).step_21, (436).step_21, (436).step_21, (436).step_21, (176).step_18),
        ((177).step_18, (467).step_14, (467).step_14, (467).step_14, (467).step_14, (467).step_14, (467).step_14, (177).step_18),
        ((178).step_18, (468).step_14, (104).step_1, (468).step_14, (468).step_14, (468).step_14, (468).step_14, (178).step_18),
        ((179).step_18, (469).step_14, (469).step_14, (107).step_2, (469).step_14, (469).step_14, (469).step_14, (179).step_18),
        ((470).step_15, (11).step_22, (382).step_1, (418).step_2, (471).step_15, (472).step_15, (11).step_22, (11).step_22),
        ((473).step_0, (41).step_27, (383).step_1, (419).step_2, (41).step_27, (41).step_27, (474).step_0, (41).step_27),
        ((475).step_0, (42).step_27, (384).step_1, (420).step_2, (42).step_27, (42).step_27, (42).step_27, (476).step_0),
        ((477).step_0, (11).step_22, (385).step_1, (421).step_2, (11).step_22, (11).step_22, (11).step_22, (11).step_22),
        ((122).step_1, (44).step_28, (122).step_1, (422).step_2, (44).step_28, (44).step_28, (44).step_28, (44).step_28),
        ((124).step_2, (45).step_29, (386).step_1, (124).step_2, (45).step_29, (45).step_29, (45).step_29, (45).step_29),
        row_186,
        row_187,
        ((114).step_6, harvest, (115).step_6, (116).step_6, (480).step_6, (118).step_23, (119).step_6, (120).step_6),
        row_189,
        row_190,
        ((127).step_6, harvest, (128).step_6, (129).step_6, (483).step_6, (131).step_23, (132).step_6, (133).step_6),
        ((46).step_15, (484).step_13, (484).step_13, (484).step_13, (200).step_15, (198).step_15, (49).step_15, (50).step_15),
        ((193).step_18, (485).step_13, (485).step_13, (485).step_13, (485).step_13, (485).step_13, (485).step_13, (485).step_13),
        ((194).step_18, (486).step_13, (486).step_13, (486).step_13, (486).step_13, (486).step_13, (486).step_13, (486).step_13),
        ((195).step_18, (487).step_13, (60).step_1, (487).step_13, (487).step_13, (487).step_13, (487).step_13, (487).step_13),
        ((196).step_18, (488).step_13, (488).step_13, (87).step_2, (488).step_13, (488).step_13, (488).step_13, (488).step_13),
        ((61).step_6, harvest, (66).step_6, (52).step_0, (448).step_3, (451).step_4, (77).step_6, (83).step_6),
        ((489).step_0, (48).step_22, (426).step_1, (452).step_2, (485).step_30, (48).step_22, (48).step_22, (48).step_22),
        ((62).step_6, harvest, (67).step_6, (53).step_0, (478).step_3, (481).step_4, (78).step_6, (82).step_6),
        ((490).step_0, (47).step_21, (425).step_1, (457).step_2, (485).step_30, (47).step_21, (47).step_21, (47).step_21),
        ((491).step_0, harvest, (329).step_0, (201).step_18, (435).step_3, harvest, (492).step_0, (493).step_0),
        ((494).step_0, harvest, (202).step_18, (256).step_0, (427).step_3, harvest, (495).step_0, (496).step_0),
        ((51).step_15, (497).step_14, (497).step_14, (497).step_14, (211).step_15, (209).step_15, (54).step_15, (55).step_15),
        ((204).step_18, (498).step_21, (498).step_21, (498).step_21, (498).step_21, (498).step_21, (498).step_21, (498).step_21),
        ((205).step_18, (499).step_14, (499).step_14, (499).step_14, (499).step_14, (499).step_14, (499).step_14, (499).step_14),
        ((206).step_18, (500).step_14, (60).step_1, (500).step_14, (500).step_14, (500).step_14, (500).step_14, (500).step_14),
        ((207).step_18, (501).step_14, (501).step_14, (87).step_2, (501).step_14, (501).step_14, (501).step_14, (501).step_14),
        ((88).step_6, harvest, (47).step_0, (100).step_6, (449).step_3, (453).step_4, (104).step_6, (108).step_6),
        ((502).step_0, (53).step_22, (434).step_1, (454).step_2, (53).step_22, (499).step_31, (53).step_22, (53).step_22),
        ((89).step_6, harvest, (48).step_0, (101).step_6, (479).step_3, (482).step_4, (105).step_6, (107).step_6),
        ((503).step_0, (52).step_21, (433).step_1, (464).step_2, (52).step_21, (499).step_31, (52).step_21, (52).step_21),
        ((504).step_0, harvest, (330).step_0, (212).step_18, harvest, (467).step_31, (505).step_0, (506).step_0),
        ((507).step_0, harvest, (213).step_18, (257).step_0, harvest, (437).step_31, (508).step_0, (509).step_0),
        ((510).step_6, (62).step_14, (62).step_14, (62).step_14, (214).step_18, (363).step_6, (62).step_14, (62).step_14),
        ((79).step_0, (448).step_21, (215).step_18, (511).step_0, (448).step_21, (448).step_21, (79).step_0, (448).step_21),
        ((80).step_0, (451).step_22, (216).step_18, (512).step_0, (451).step_22, (451).step_22, (80).step_0, (451).step_22),
        ((513).step_6, (61).step_13, (61).step_13, (61).step_13, (217).step_18, (357).step_6, (61).step_13, (61).step_13),
        ((84).step_0, (449).step_21, (218).step_18, (514).step_0, (449).step_21, (449).step_21, (449).step_21, (84).step_0),
        ((85).step_0, (453).step_22, (219).step_18, (515).step_0, (453).step_22, (453).step_22, (453).step_22, (85).step_0),
        ((516).step_5, harvest, (193).step_5, (204).step_5, (79).step_3, (84).step_4, (441).step_5, (471).step_5),
        (step_0_to_110, harvest, (448).step_1, (449).step_2, (112).step_0, (64).step_6, (39).step_0, (123).step_0),
        ((517).step_6, (90).step_14, (485).step_1, (90).step_14, (511).step_3, (514).step_4, (90).step_14, (90).step_14),
        ((79).step_3, harvest, (143).step_32, harvest, (79).step_3, (337).step_4, (273).step_32, (274).step_32),
        ((84).step_4, harvest, (169).step_33, harvest, (263).step_3, (84).step_4, (290).step_33, (291).step_33),
        ((518).step_5, harvest, (194).step_5, (205).step_5, (80).step_3, (85).step_4, (442).step_5, (472).step_5),
        (step_0_to_125, harvest, (451).step_1, (453).step_2, (63).step_6, (134).step_0, (44).step_0, (138).step_0),
        ((519).step_6, (91).step_14, (91).step_14, (499).step_2, (512).step_3, (515).step_4, (91).step_14, (91).step_14),
        ((80).step_3, harvest, harvest, (151).step_32, (80).step_3, (336).step_4, (278).step_32, (279).step_32),
        ((85).step_4, harvest, harvest, (177).step_33, (261).step_3, (85).step_4, (295).step_33, (296).step_33),
        ((520).step_5, (87).step_14, (196).step_5, (207).step_5, (282).step_3, (346).step_4, (87).step_14, (87).step_14),
        ((521).step_6, (87).step_14, (87).step_14, (87).step_14, (283).step_3, (347).step_4, (87).step_14, (87).step_14),
        ((522).step_6, (84).step_34, (84).step_34, (84).step_34, (284).step_3, (348).step_4, (523).step_6, (84).step_34),
        ((524).step_6, (85).step_34, (85).step_34, (85).step_34, (285).step_3, (349).step_4, (85).step_34, (525).step_6),
        ((81).step_3, (104).step_35, (104).step_35, (104).step_35, (81).step_3, (350).step_4, (104).step_35, (104).step_35),
        ((86).step_4, (107).step_36, (107).step_36, (107).step_36, (286).step_3, (86).step_4, (107).step_36, (107).step_36),
        row_236,
        ((237).step_18, (528).step_14, (528).step_14, (528).step_14, (528).step_14, (528).step_14, (528).step_14, (528).step_14),
        ((238).step_18, (412).step_14, (529).step_1, (412).step_14, (412).step_14, (412).step_14, (412).step_14, (412).step_14),
        ((239).step_18, (418).step_14, (418).step_14, (530).step_2, (418).step_14, (418).step_14, (418).step_14, (418).step_14),
        ((517).step_15, (389).step_14, (531).step_1, (389).step_14, (401).step_15, (365).step_15, (389).step_14, (389).step_14),
        ((241).step_18, (457).step_14, (94).step_37, (457).step_14, (457).step_14, (457).step_14, (266).step_37, (457).step_14),
        ((242).step_18, (464).step_14, (69).step_37, (464).step_14, (464).step_14, (464).step_14, (464).step_14, (283).step_37),
        ((243).step_18, (131).step_14, (131).step_14, (131).step_14, (131).step_14, (131).step_14, (131).step_14, (131).step_14),
        ((244).step_18, (415).step_14, (531).step_1, (415).step_14, (415).step_14, (415).step_14, (415).step_14, (415).step_14),
        ((245).step_18, (532).step_14, (532).step_14, (133).step_2, (532).step_14, (532).step_14, (532).step_14, (532).step_14),
        ((519).step_15, (388).step_14, (388).step_14, (528).step_2, (402).step_15, (366).step_15, (388).step_14, (388).step_14),
        ((247).step_18, (452).step_14, (452).step_14, (95).step_38, (452).step_14, (452).step_14, (340).step_38, (452).step_14),
        ((248).step_18, (454).step_14, (454).step_14, (70).step_38, (454).step_14, (454).step_14, (454).step_14, (347).step_38),
        ((249).step_18, (118).step_14, (118).step_14, (118).step_14, (118).step_14, (118).step_14, (118).step_14, (118).step_14),
        ((250).step_18, (533).step_14, (119).step_1, (533).step_14, (533).step_14, (533).step_14, (533).step_14, (533).step_14),
        ((251).step_18, (421).step_14, (421).step_14, (528).step_2, (421).step_14, (421).step_14, (421).step_14, (421).step_14),
        ((237).step_23, harvest, (358).step_23, (364).step_23, (243).step_23, (249).step_23, (252).step_18, (237).step_23),
        ((238).step_23, harvest, (534).step_23, (535).step_23, (244).step_23, (250).step_23, (39).step_3, (258).step_23),
        ((239).step_23, harvest, (536).step_23, (537).step_23, (245).step_23, (251).step_23, (40).step_4, (259).step_23),
        ((521).step_15, (530).step_14, (530).step_14, (530).step_14, (404).step_15, (368).step_15, (530).step_14, (530).step_14),
        ((256).step_18, (41).step_14, (41).step_14, (41).step_14, (41).step_14, (41).step_14, (41).step_14, (41).step_14),
        ((257).step_18, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (42).step_14),
        ((258).step_18, (139).step_14, (139).step_14, (139).step_14, (139).step_14, (139).step_14, (139).step_14, (139).step_14),
        ((259).step_18, (124).step_14, (124).step_14, (124).step_14, (124).step_14, (124).step_14, (124).step_14, (124).step_14),
        ((80).step_0, (481).step_22, (538).step_0, (260).step_18, (481).step_22, (481).step_22, (80).step_0, (481).step_22),
        ((539).step_6, harvest, harvest, (437).step_2, (261).step_18, (373).step_6, (540).step_6, (541).step_6),
        ((79).step_0, (478).step_21, (542).step_0, (262).step_18, (478).step_21, (478).step_21, (79).step_0, (478).step_21),
        ((543).step_6, harvest, (427).step_37, harvest, (263).step_18, (372).step_6, (544).step_6, (545).step_6),
        ((68).step_0, harvest, (69).step_23, (527).step_0, (71).step_0, (72).step_0, (73).step_0, (74).step_0),
        ((344).step_5, (77).step_13, (145).step_5, (152).step_5, (344).step_5, (355).step_6, (77).step_13, (77).step_13),
        ((546).step_6, (77).step_13, (77).step_13, (77).step_13, (266).step_18, (361).step_6, (77).step_13, (77).step_13),
        ((547).step_6, (79).step_39, (79).step_39, (79).step_39, (267).step_18, (548).step_6, (523).step_6, (79).step_39),
        ((549).step_6, (80).step_39, (80).step_39, (80).step_39, (268).step_18, (550).step_6, (80).step_39, (525).step_6),
        ((551).step_6, (81).step_39, (81).step_39, (81).step_39, (269).step_18, (374).step_6, (81).step_39, (81).step_39),
        ((79).step_5, (424).step_21, (542).step_5, (511).step_5, (424).step_21, (424).step_21, (79).step_5, (263).step_5),
        ((79).step_5, (552).step_13, (542).step_5, (511).step_5, (552).step_13, (552).step_13, (79).step_5, (263).step_5),
        ((272).step_18, (429).step_21, (429).step_21, (429).step_21, (429).step_21, (429).step_21, (272).step_18, (372).step_23),
        ((273).step_18, (430).step_21, (430).step_21, (430).step_21, (39).step_3, (430).step_21, (273).step_18, (430).step_21),
        ((274).step_18, (431).step_21, (431).step_21, (431).step_21, (431).step_21, (40).step_4, (274).step_18, (431).step_21),
        ((80).step_5, (456).step_22, (538).step_5, (512).step_5, (456).step_22, (456).step_22, (80).step_5, (261).step_5),
        ((80).step_5, (437).step_14, (538).step_5, (512).step_5, (437).step_14, (437).step_14, (80).step_5, (261).step_5),
        ((277).step_18, (460).step_22, (460).step_22, (460).step_22, (460).step_22, (460).step_22, (277).step_18, (373).step_23),
        ((278).step_18, (461).step_22, (461).step_22, (461).step_22, (39).step_3, (461).step_22, (278).step_18, (461).step_22),
        ((279).step_18, (462).step_22, (462).step_22, (462).step_22, (462).step_22, (40).step_4, (279).step_18, (462).step_22),
        ((282).step_5, harvest, (553).step_5, (283).step_5, (284).step_5, (285).step_5, (81).step_5, (286).step_5),
        ((93).step_0, harvest, (94).step_23, (554).step_0, (96).step_0, (97).step_0, (98).step_0, (99).step_0),
        ((280).step_5, (82).step_14, (146).step_5, (153).step_5, (280).step_5, (356).step_6, (82).step_14, (82).step_14),
        ((521).step_6, (82).step_14, (82).step_14, (82).step_14, (283).step_18, (368).step_6, (82).step_14, (82).step_14),
        ((522).step_6, (84).step_34, (84).step_34, (84).step_34, (284).step_18, (555).step_6, (523).step_6, (84).step_34),
        ((524).step_6, (85).step_34, (85).step_34, (85).step_34, (285).step_18, (556).step_6, (85).step_34, (525).step_6),
        ((557).step_6, (86).step_34, (86).step_34, (86).step_34, (286).step_18, (375).step_6, (86).step_34, (86).step_34),
        ((84).step_5, (432).step_21, (558).step_5, (514).step_5, (432).step_21, (432).step_21, (337).step_5, (84).step_5),
        ((288).step_18, (559).step_21, (559).step_21, (559).step_21, (559).step_21, (559).step_21, (406).step_23, (288).step_18),
        ((84).step_5, (437).step_21, (558).step_5, (514).step_5, (437).step_21, (437).step_21, (337).step_5, (84).step_5),
        ((290).step_18, (438).step_21, (438).step_21, (438).step_21, (44).step_3, (438).step_21, (438).step_21, (290).step_18),
        ((291).step_18, (439).step_21, (439).step_21, (439).step_21, (439).step_21, (45).step_4, (439).step_21, (291).step_18),
        ((85).step_5, (463).step_22, (560).step_5, (515).step_5, (463).step_22, (463).step_22, (336).step_5, (85).step_5),
        ((293).step_18, (561).step_22, (561).step_22, (561).step_22, (561).step_22, (561).step_22, (407).step_23, (293).step_18),
        ((85).step_5, (467).step_14, (560).step_5, (515).step_5, (467).step_14, (467).step_14, (336).step_5, (85).step_5),
        ((295).step_18, (468).step_22, (468).step_22, (468).step_22, (44).step_3, (468).step_22, (468).step_22, (295).step_18),
        ((296).step_18, (469).step_22, (469).step_22, (469).step_22, (469).step_22, (45).step_4, (469).step_22, (296).step_18),
        ((346).step_5, harvest, (562).step_5, (347).step_5, (348).step_5, (349).step_5, (350).step_5, (86).step_5),
        ((510).step_6, (89).step_14, (89).step_14, (89).step_14, (399).step_6, (298).step_18, (89).step_14, (89).step_14),
        ((513).step_6, (88).step_13, (88).step_13, (88).step_13, (393).step_6, (299).step_18, (88).step_13, (88).step_13),
        ((84).step_0, (479).step_21, (558).step_0, (300).step_18, (479).step_21, (479).step_21, (479).step_21, (84).step_0),
        ((85).step_0, (482).step_22, (560).step_0, (301).step_18, (482).step_22, (482).step_22, (482).step_22, (85).step_0),
        (step_0_to_111, harvest, (478).step_1, (479).step_2, (113).step_0, (91).step_6, (121).step_0, (40).step_0),
        ((563).step_6, (63).step_13, (485).step_1, (63).step_13, (542).step_3, (558).step_4, (63).step_13, (63).step_13),
        (step_0_to_126, harvest, (481).step_1, (482).step_2, (90).step_6, (135).step_0, (136).step_0, (45).step_0),
        ((564).step_6, (64).step_13, (64).step_13, (499).step_2, (538).step_3, (560).step_4, (64).step_13, (64).step_13),
        ((565).step_5, (60).step_13, (195).step_5, (206).step_5, (265).step_3, (339).step_4, (60).step_13, (60).step_13),
        ((546).step_6, (60).step_13, (60).step_13, (60).step_13, (266).step_3, (340).step_4, (60).step_13, (60).step_13),
        ((547).step_6, (79).step_39, (79).step_39, (79).step_39, (267).step_3, (341).step_4, (523).step_6, (79).step_39),
        ((549).step_6, (80).step_39, (80).step_39, (80).step_39, (268).step_3, (342).step_4, (80).step_39, (525).step_6),
        ((106).step_3, (77).step_40, (77).step_40, (77).step_40, (106).step_3, (343).step_4, (77).step_40, (77).step_40),
        ((109).step_4, (82).step_41, (82).step_41, (82).step_41, (269).step_3, (109).step_4, (82).step_41, (82).step_41),
        row_312,
        ((313).step_18, (531).step_13, (531).step_13, (531).step_13, (531).step_13, (531).step_13, (531).step_13, (531).step_13),
        ((314).step_18, (376).step_13, (529).step_1, (376).step_13, (376).step_13, (376).step_13, (376).step_13, (376).step_13),
        ((315).step_18, (382).step_13, (382).step_13, (530).step_2, (382).step_13, (382).step_13, (382).step_13, (382).step_13),
        ((563).step_15, (353).step_13, (531).step_1, (353).step_13, (395).step_15, (359).step_15, (353).step_13, (353).step_13),
        ((317).step_18, (425).step_13, (94).step_37, (425).step_13, (425).step_13, (425).step_13, (266).step_37, (425).step_13),
        ((318).step_18, (433).step_13, (69).step_37, (433).step_13, (433).step_13, (433).step_13, (433).step_13, (283).step_37),
        ((319).step_18, (130).step_13, (130).step_13, (130).step_13, (130).step_13, (130).step_13, (130).step_13, (130).step_13),
        ((320).step_18, (379).step_13, (531).step_1, (379).step_13, (379).step_13, (379).step_13, (379).step_13, (379).step_13),
        ((321).step_18, (567).step_13, (567).step_13, (133).step_2, (567).step_13, (567).step_13, (567).step_13, (567).step_13),
        ((564).step_15, (352).step_13, (352).step_13, (528).step_2, (396).step_15, (360).step_15, (352).step_13, (352).step_13),
        ((323).step_18, (426).step_13, (426).step_13, (95).step_38, (426).step_13, (426).step_13, (340).step_38, (426).step_13),
        ((324).step_18, (434).step_13, (434).step_13, (70).step_38, (434).step_13, (434).step_13, (434).step_13, (347).step_38),
        ((325).step_18, (117).step_13, (117).step_13, (117).step_13, (117).step_13, (117).step_13, (117).step_13, (117).step_13),
        ((326).step_18, (568).step_13, (119).step_1, (568).step_13, (568).step_13, (568).step_13, (568).step_13, (568).step_13),
        ((327).step_18, (385).step_13, (385).step_13, (528).step_2, (385).step_13, (385).step_13, (385).step_13, (385).step_13),
        ((546).step_15, (529).step_13, (529).step_13, (529).step_13, (397).step_15, (361).step_15, (529).step_13, (529).step_13),
        ((329).step_18, (36).step_13, (36).step_13, (36).step_13, (36).step_13, (36).step_13, (36).step_13, (36).step_13),
        ((330).step_18, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (37).step_13),
        ((331).step_18, (137).step_13, (137).step_13, (137).step_13, (137).step_13, (137).step_13, (137).step_13, (137).step_13),
        ((332).step_18, (122).step_13, (122).step_13, (122).step_13, (122).step_13, (122).step_13, (122).step_13, (122).step_13),
        ((313).step_23, harvest, (394).step_23, (400).step_23, (319).step_23, (325).step_23, (313).step_23, (333).step_18),
        ((314).step_23, harvest, (569).step_23, (570).step_23, (320).step_23, (326).step_23, (331).step_23, (44).step_3),
        ((315).step_23, harvest, (571).step_23, (572).step_23, (321).step_23, (327).step_23, (332).step_23, (45).step_4),
        ((573).step_6, harvest, harvest, (467).step_2, (407).step_6, (336).step_18, (574).step_6, (575).step_6),
        ((576).step_6, harvest, (435).step_37, harvest, (406).step_6, (337).step_18, (577).step_6, (578).step_6),
        ((68).step_0, harvest, (526).step_0, (70).step_23, (71).step_0, (72).step_0, (73).step_0, (74).step_0),
        ((351).step_5, (104).step_13, (171).step_5, (178).step_5, (391).step_6, (351).step_5, (104).step_13, (104).step_13),
        ((546).step_6, (104).step_13, (104).step_13, (104).step_13, (397).step_6, (340).step_18, (104).step_13, (104).step_13),
        ((547).step_6, (79).step_39, (79).step_39, (79).step_39, (579).step_6, (341).step_18, (523).step_6, (79).step_39),
        ((549).step_6, (80).step_39, (80).step_39, (80).step_39, (580).step_6, (342).step_18, (80).step_39, (525).step_6),
        ((581).step_6, (106).step_39, (106).step_39, (106).step_39, (408).step_6, (343).step_18, (106).step_39, (106).step_39),
        ((265).step_5, harvest, (266).step_5, (582).step_5, (267).step_5, (268).step_5, (106).step_5, (269).step_5),
        ((93).step_0, harvest, (566).step_0, (95).step_23, (96).step_0, (97).step_0, (98).step_0, (99).step_0),
        ((297).step_5, (107).step_14, (172).step_5, (179).step_5, (392).step_6, (297).step_5, (107).step_14, (107).step_14),
        ((521).step_6, (107).step_14, (107).step_14, (107).step_14, (404).step_6, (347).step_18, (107).step_14, (107).step_14),
        ((522).step_6, (84).step_34, (84).step_34, (84).step_34, (583).step_6, (348).step_18, (523).step_6, (84).step_34),
        ((524).step_6, (85).step_34, (85).step_34, (85).step_34, (584).step_6, (349).step_18, (85).step_34, (525).step_6),
        ((585).step_6, (109).step_34, (109).step_34, (109).step_34, (409).step_6, (350).step_18, (109).step_34, (109).step_34),
        ((339).step_5, harvest, (340).step_5, (586).step_5, (341).step_5, (342).step_5, (343).step_5, (109).step_5),
        row_352,
        row_353,
        row_354,
        ((355).step_18, (339).step_22, (339).step_22, (339).step_22, (589).step_3, (339).step_22, (339).step_22, (339).step_22),
        ((356).step_18, (346).step_22, (346).step_22, (346).step_22, (346).step_22, (590).step_4, (346).step_22, (346).step_22),
        ((489).step_5, (299).step_22, (323).step_5, (247).step_5, (531).step_30, (299).step_22, (299).step_22, (299).step_22),
        ((358).step_18, (95).step_22, (95).step_22, (95).step_22, (95).step_22, (95).step_22, (95).step_22, (95).step_22),
        ((359).step_18, (558).step_22, (558).step_22, (558).step_22, (130).step_30, (558).step_22, (379).step_30, (558).step_22),
        ((360).step_18, (560).step_22, (560).step_22, (560).step_22, (117).step_30, (560).step_22, (560).step_22, (385).step_30),
        ((361).step_18, (340).step_22, (340).step_22, (340).step_22, (531).step_30, (340).step_22, (340).step_22, (340).step_22),
        ((362).step_18, (562).step_22, (562).step_22, (562).step_22, (562).step_22, (99).step_4, (562).step_22, (562).step_22),
        ((502).step_5, (298).step_22, (324).step_5, (248).step_5, (298).step_22, (528).step_31, (298).step_22, (298).step_22),
        ((364).step_18, (70).step_22, (70).step_22, (70).step_22, (70).step_22, (70).step_22, (70).step_22, (70).step_22),
        ((365).step_18, (514).step_22, (514).step_22, (514).step_22, (514).step_22, (131).step_31, (415).step_31, (514).step_22),
        ((366).step_18, (515).step_22, (515).step_22, (515).step_22, (515).step_22, (118).step_31, (515).step_22, (421).step_31),
        ((367).step_18, (586).step_22, (586).step_22, (586).step_22, (73).step_3, (586).step_22, (586).step_22, (586).step_22),
        ((368).step_18, (347).step_22, (347).step_22, (347).step_22, (347).step_22, (528).step_31, (347).step_22, (347).step_22),
        ((355).step_23, harvest, (361).step_23, (367).step_23, (548).step_23, (550).step_23, (77).step_1, (374).step_23),
        ((356).step_23, harvest, (362).step_23, (368).step_23, (555).step_23, (556).step_23, (82).step_2, (375).step_23),
        ((477).step_5, (590).step_22, (327).step_5, (251).step_5, (590).step_22, (590).step_22, (590).step_22, (590).step_22),
        ((372).step_18, (84).step_22, (84).step_22, (84).step_22, (84).step_22, (84).step_22, (84).step_22, (84).step_22),
        ((373).step_18, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (85).step_22),
        ((374).step_18, (109).step_22, (109).step_22, (109).step_22, (109).step_22, (109).step_22, (109).step_22, (109).step_22),
        ((375).step_18, (86).step_22, (86).step_22, (86).step_22, (86).step_22, (86).step_22, (86).step_22, (86).step_22),
        row_376,
        ((443).step_0, (36).step_24, (377).step_18, (534).step_0, (36).step_24, (36).step_24, (444).step_0, (36).step_24),
        ((445).step_0, (37).step_24, (378).step_18, (535).step_0, (37).step_24, (37).step_24, (37).step_24, (446).step_0),
        ((447).step_0, step_21_to_39, (379).step_18, (244).step_0, step_21_to_39, step_21_to_39, step_21_to_39, step_21_to_39),
        ((591).step_0, (122).step_24, (380).step_18, (258).step_0, (122).step_24, (122).step_24, (122).step_24, (122).step_24),
        ((382).step_15, harvest, (383).step_15, (384).step_15, (567).step_15, (385).step_15, (122).step_15, (386).step_15),
        row_382,
        ((473).step_0, (41).step_27, (383).step_18, (536).step_0, (41).step_27, (41).step_27, (474).step_0, (41).step_27),
        ((475).step_0, (42).step_27, (384).step_18, (537).step_0, (42).step_27, (42).step_27, (42).step_27, (476).step_0),
        ((477).step_0, step_22_to_40, (385).step_18, (251).step_0, step_22_to_40, step_22_to_40, step_22_to_40, step_22_to_40),
        ((592).step_0, (124).step_27, (386).step_18, (259).step_0, (124).step_27, (124).step_27, (124).step_27, (124).step_27),
        ((418).step_15, harvest, (419).step_15, (420).step_15, (532).step_15, (421).step_15, (422).step_15, (124).step_15),
        row_388,
        row_389,
        row_390,
        ((391).step_18, (265).step_21, (265).step_21, (265).step_21, (589).step_3, (265).step_21, (265).step_21, (265).step_21),
        ((392).step_18, (282).step_21, (282).step_21, (282).step_21, (282).step_21, (590).step_4, (282).step_21, (282).step_21),
        ((490).step_5, (217).step_21, (317).step_5, (241).step_5, (531).step_30, (217).step_21, (217).step_21, (217).step_21),
        ((394).step_18, (94).step_21, (94).step_21, (94).step_21, (94).step_21, (94).step_21, (94).step_21, (94).step_21),
        ((395).step_18, (542).step_21, (542).step_21, (542).step_21, (130).step_30, (542).step_21, (379).step_30, (542).step_21),
        ((396).step_18, (538).step_21, (538).step_21, (538).step_21, (117).step_30, (538).step_21, (538).step_21, (385).step_30),
        ((397).step_18, (266).step_21, (266).step_21, (266).step_21, (531).step_30, (266).step_21, (266).step_21, (266).step_21),
        ((398).step_18, (553).step_21, (553).step_21, (553).step_21, (553).step_21, (99).step_4, (553).step_21, (553).step_21),
        ((503).step_5, (214).step_21, (318).step_5, (242).step_5, (214).step_21, (528).step_31, (214).step_21, (214).step_21),
        ((400).step_18, (69).step_21, (69).step_21, (69).step_21, (69).step_21, (69).step_21, (69).step_21, (69).step_21),
        ((401).step_18, (511).step_21, (511).step_21, (511).step_21, (511).step_21, (131).step_31, (415).step_31, (511).step_21),
        ((402).step_18, (512).step_21, (512).step_21, (512).step_21, (512).step_21, (118).step_31, (512).step_21, (421).step_31),
        ((403).step_18, (582).step_21, (582).step_21, (582).step_21, (73).step_3, (582).step_21, (582).step_21, (582).step_21),
        ((404).step_18, (283).step_21, (283).step_21, (283).step_21, (283).step_21, (528).step_31, (283).step_21, (283).step_21),
        ((447).step_5, (589).step_21, (320).step_5, (244).step_5, (589).step_21, (589).step_21, (589).step_21, (589).step_21),
        ((406).step_18, (79).step_21, (79).step_21, (79).step_21, (79).step_21, (79).step_21, (79).step_21, (79).step_21),
        ((407).step_18, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (80).step_21),
        ((408).step_18, (106).step_21, (106).step_21, (106).step_21, (106).step_21, (106).step_21, (106).step_21, (106).step_21),
        ((409).step_18, (81).step_21, (81).step_21, (81).step_21, (81).step_21, (81).step_21, (81).step_21, (81).step_21),
        ((391).step_23, harvest, (397).step_23, (403).step_23, (579).step_23, (580).step_23, (408).step_23, (104).step_1),
        ((392).step_23, harvest, (398).step_23, (404).step_23, (583).step_23, (584).step_23, (409).step_23, (107).step_2),
        row_412,
        ((443).step_0, (36).step_24, (569).step_0, (413).step_18, (36).step_24, (36).step_24, (444).step_0, (36).step_24),
        ((445).step_0, (37).step_24, (570).step_0, (414).step_18, (37).step_24, (37).step_24, (37).step_24, (446).step_0),
        ((447).step_0, step_21_to_44, (320).step_0, (415).step_18, step_21_to_44, step_21_to_44, step_21_to_44, step_21_to_44),
        ((593).step_0, (137).step_24, (331).step_0, (416).step_18, (137).step_24, (137).step_24, (137).step_24, (137).step_24),
        ((376).step_15, harvest, (377).step_15, (378).step_15, (379).step_15, (568).step_15, (137).step_15, (380).step_15),
        row_418,
        ((473).step_0, (41).step_27, (571).step_0, (419).step_18, (41).step_27, (41).step_27, (474).step_0, (41).step_27),
        ((475).step_0, (42).step_27, (572).step_0, (420).step_18, (42).step_27, (42).step_27, (42).step_27, (476).step_0),
        ((477).step_0, step_22_to_45, (327).step_0, (421).step_18, step_22_to_45, step_22_to_45, step_22_to_45, step_22_to_45),
        ((594).step_0, (139).step_27, (332).step_0, (422).step_18, (139).step_27, (139).step_27, (139).step_27, (139).step_27),
        ((412).step_15, harvest, (413).step_15, (414).step_15, (415).step_15, (533).step_15, (416).step_15, (139).step_15),
        row_424,
        ((490).step_0, (160).step_21, (425).step_18, (241).step_0, (427).step_3, (160).step_21, (160).step_21, (160).step_21),
        ((489).step_0, (186).step_22, (426).step_18, (247).step_0, (427).step_3, (186).step_22, (186).step_22, (186).step_22),
        ((596).step_0, harvest, (427).step_18, (148).step_0, (598).step_0, (354).step_0, (417).step_0, (381).step_0),
        ((236).step_0, harvest, (148).step_6, (149).step_0, (236).step_0, (151).step_6, (152).step_6, (153).step_6),
        ((354).step_6, harvest, (354).step_6, (151).step_0, (276).step_0, (277).step_0, (278).step_0, (279).step_0),
        ((344).step_0, (77).step_24, (417).step_6, (152).step_0, (344).step_0, (278).step_6, (77).step_24, (77).step_24),
        ((280).step_0, (82).step_27, (381).step_6, (153).step_0, (280).step_0, (279).step_6, (82).step_27, (82).step_27),
        row_432,
        ((503).step_0, (161).step_21, (433).step_18, (242).step_0, (161).step_21, (437).step_31, (161).step_21, (161).step_21),
        ((502).step_0, (187).step_22, (434).step_18, (248).step_0, (187).step_22, (437).step_31, (187).step_22, (187).step_22),
        ((596).step_0, harvest, (141).step_0, (435).step_18, (598).step_0, (354).step_0, (417).step_0, (381).step_0),
        ((236).step_0, harvest, (142).step_0, (175).step_6, (236).step_0, (177).step_6, (178).step_6, (179).step_6),
        ((600).step_6, harvest, (312).step_6, (601).step_6, (437).step_18, (294).step_6, (351).step_6, (297).step_6),
        ((344).step_0, (77).step_24, (145).step_0, (423).step_6, (344).step_0, (295).step_6, (77).step_24, (77).step_24),
        ((280).step_0, (82).step_27, (146).step_0, (387).step_6, (280).step_0, (296).step_6, (82).step_27, (82).step_27),
        ((154).step_15, harvest, (155).step_15, (156).step_15, (157).step_15, (602).step_15, (158).step_15, (159).step_15),
        ((441).step_18, (603).step_21, (603).step_21, (603).step_21, step_3_to_10, (603).step_21, (603).step_21, (603).step_21),
        ((442).step_18, (604).step_22, (604).step_22, (604).step_22, step_3_to_10, (604).step_22, (604).step_22, (604).step_22),
        ((491).step_5, harvest, (329).step_5, (605).step_5, (531).step_30, harvest, (492).step_5, (493).step_5),
        ((529).step_30, harvest, (36).step_1, (37).step_30, (531).step_30, (119).step_30, (137).step_30, (122).step_30),
        ((504).step_5, harvest, (330).step_5, (606).step_5, harvest, (528).step_31, (505).step_5, (506).step_5),
        ((530).step_31, harvest, (37).step_1, (42).step_31, (133).step_31, (528).step_31, (139).step_31, (124).step_31),
        ((405).step_5, harvest, (313).step_5, (607).step_5, (406).step_5, (407).step_5, (408).step_5, (409).step_5),
        (step_0_to_110, harvest, (66).step_6, (161).step_0, (112).step_0, (216).step_6, (39).step_0, (123).step_0),
        (step_0_to_110, harvest, (160).step_0, (100).step_6, (112).step_0, (219).step_6, (39).step_0, (123).step_0),
        ((608).step_0, (118).step_27, (450).step_18, (249).step_0, (118).step_27, (118).step_27, (550).step_0, (556).step_0),
        (step_0_to_125, harvest, (66).step_6, (164).step_0, (215).step_6, (134).step_0, (44).step_0, (138).step_0),
        ((489).step_0, (189).step_22, (323).step_0, (452).step_18, (435).step_3, (189).step_22, (189).step_22, (189).step_22),
        (step_0_to_125, harvest, (163).step_0, (100).step_6, (218).step_6, (134).step_0, (44).step_0, (138).step_0),
        ((502).step_0, (190).step_22, (324).step_0, (454).step_18, (190).step_22, (467).step_31, (190).step_22, (190).step_22),
        ((609).step_0, (131).step_27, (325).step_0, (455).step_18, (131).step_27, (131).step_27, (580).step_0, (584).step_0),
        row_456,
        ((490).step_0, (163).step_21, (317).step_0, (457).step_18, (435).step_3, (163).step_21, (163).step_21, (163).step_21),
        ((312).step_0, harvest, (141).step_6, (174).step_0, (143).step_6, (312).step_0, (145).step_6, (146).step_6),
        ((599).step_0, harvest, (459).step_18, (175).step_0, (390).step_0, (601).step_0, (423).step_0, (387).step_0),
        ((354).step_6, harvest, (354).step_6, (177).step_0, (293).step_0, (294).step_0, (295).step_0, (296).step_0),
        ((351).step_0, (104).step_24, (417).step_6, (178).step_0, (273).step_6, (351).step_0, (104).step_24, (104).step_24),
        ((297).step_0, (107).step_27, (381).step_6, (179).step_0, (274).step_6, (297).step_0, (107).step_27, (107).step_27),
        row_463,
        ((503).step_0, (164).step_21, (318).step_0, (464).step_18, (164).step_21, (467).step_31, (164).step_21, (164).step_21),
        ((312).step_0, harvest, (167).step_0, (168).step_6, (169).step_6, (312).step_0, (171).step_6, (172).step_6),
        ((599).step_0, harvest, (168).step_0, (466).step_18, (390).step_0, (601).step_0, (423).step_0, (387).step_0),
        ((600).step_6, harvest, (312).step_6, (601).step_6, (289).step_6, (467).step_18, (351).step_6, (297).step_6),
        ((351).step_0, (104).step_24, (171).step_0, (423).step_6, (290).step_6, (351).step_0, (104).step_24, (104).step_24),
        ((297).step_0, (107).step_27, (172).step_0, (387).step_6, (291).step_6, (297).step_0, (107).step_27, (107).step_27),
        ((180).step_15, harvest, (181).step_15, (182).step_15, (611).step_15, (183).step_15, (184).step_15, (185).step_15),
        ((471).step_18, (612).step_21, (612).step_21, (612).step_21, (612).step_21, step_4_to_11, (612).step_21, (612).step_21),
        ((472).step_18, (613).step_22, (613).step_22, (613).step_22, (613).step_22, step_4_to_11, (613).step_22, (613).step_22),
        ((494).step_5, harvest, (614).step_5, (256).step_5, (531).step_30, harvest, (495).step_5, (496).step_5),
        ((529).step_30, harvest, (36).step_30, (41).step_2, (531).step_30, (119).step_30, (137).step_30, (122).step_30),
        ((507).step_5, harvest, (615).step_5, (257).step_5, harvest, (528).step_31, (508).step_5, (509).step_5),
        ((530).step_31, harvest, (41).step_31, (42).step_2, (133).step_31, (528).step_31, (139).step_31, (124).step_31),
        ((371).step_5, harvest, (616).step_5, (237).step_5, (372).step_5, (373).step_5, (374).step_5, (375).step_5),
        (step_0_to_111, harvest, (67).step_6, (187).step_0, (113).step_0, (260).step_6, (121).step_0, (40).step_0),
        (step_0_to_111, harvest, (186).step_0, (101).step_6, (113).step_0, (301).step_6, (121).step_0, (40).step_0),
        ((617).step_0, (117).step_24, (480).step_18, (243).step_0, (117).step_24, (117).step_24, (548).step_0, (555).step_0),
        (step_0_to_126, harvest, (67).step_6, (190).step_0, (262).step_6, (135).step_0, (136).step_0, (45).step_0),
        (step_0_to_126, harvest, (189).step_0, (101).step_6, (300).step_6, (135).step_0, (136).step_0, (45).step_0),
        ((618).step_0, (130).step_24, (319).step_0, (483).step_18, (130).step_24, (130).step_24, (579).step_0, (583).step_0),
        ((595).step_6, harvest, (596).step_6, (236).step_6, (424).step_3, (456).step_4, (344).step_6, (280).step_6),
        ((597).step_6, harvest, (598).step_6, (236).step_6, (552).step_30, (437).step_31, (344).step_6, (280).step_6),
        ((354).step_6, harvest, (354).step_6, (205).step_0, (429).step_3, (460).step_4, (442).step_0, (472).step_0),
        ((417).step_6, (39).step_39, (417).step_6, (206).step_0, (430).step_3, (461).step_4, (39).step_39, (39).step_39),
        ((381).step_6, (40).step_34, (381).step_6, (207).step_0, (431).step_3, (462).step_4, (40).step_34, (40).step_34),
        ((357).step_5, harvest, (619).step_5, (358).step_5, (359).step_5, (360).step_5, (361).step_5, (362).step_5),
        ((393).step_5, harvest, (394).step_5, (620).step_5, (395).step_5, (396).step_5, (397).step_5, (398).step_5),
        ((443).step_5, (36).step_13, (569).step_5, (534).step_5, (36).step_13, (36).step_13, (444).step_5, (36).step_13),
        ((106).step_3, (145).step_42, (145).step_42, (145).step_42, (106).step_3, (343).step_4, (137).step_43, (145).step_42),
        ((109).step_4, (146).step_42, (146).step_42, (146).step_42, (269).step_3, (109).step_4, (122).step_43, (146).step_42),
        ((473).step_5, (41).step_14, (571).step_5, (536).step_5, (41).step_14, (41).step_14, (474).step_5, (41).step_14),
        ((81).step_3, (171).step_44, (171).step_44, (171).step_44, (81).step_3, (350).step_4, (137).step_43, (171).step_44),
        ((86).step_4, (172).step_44, (172).step_44, (172).step_44, (286).step_3, (86).step_4, (122).step_43, (172).step_44),
        ((610).step_6, harvest, (312).step_6, (599).step_6, (432).step_3, (463).step_4, (351).step_6, (297).step_6),
        ((236).step_0, harvest, (428).step_1, (436).step_2, (236).step_0, (205).step_6, (206).step_6, (207).step_6),
        ((600).step_6, harvest, (312).step_6, (601).step_6, (437).step_3, (467).step_31, (351).step_6, (297).step_6),
        ((423).step_6, (44).step_39, (195).step_0, (423).step_6, (438).step_3, (468).step_4, (44).step_39, (44).step_39),
        ((387).step_6, (45).step_34, (196).step_0, (387).step_6, (439).step_3, (469).step_4, (45).step_34, (45).step_34),
        ((363).step_5, harvest, (621).step_5, (364).step_5, (365).step_5, (366).step_5, (367).step_5, (368).step_5),
        ((399).step_5, harvest, (400).step_5, (622).step_5, (401).step_5, (402).step_5, (403).step_5, (404).step_5),
        ((445).step_5, (37).step_13, (570).step_5, (535).step_5, (37).step_13, (37).step_13, (37).step_13, (446).step_5),
        ((106).step_3, (152).step_42, (152).step_42, (152).step_42, (106).step_3, (343).step_4, (152).step_42, (139).step_45),
        ((109).step_4, (153).step_42, (153).step_42, (153).step_42, (269).step_3, (109).step_4, (153).step_42, (124).step_45),
        ((475).step_5, (42).step_14, (572).step_5, (537).step_5, (42).step_14, (42).step_14, (42).step_14, (476).step_5),
        ((81).step_3, (178).step_44, (178).step_44, (178).step_44, (81).step_3, (350).step_4, (178).step_44, (139).step_45),
        ((86).step_4, (179).step_44, (179).step_44, (179).step_44, (286).step_3, (86).step_4, (179).step_44, (124).step_45),
        ((623).step_15, harvest, (624).step_5, (625).step_5, (626).step_15, (237).step_15, (238).step_15, (239).step_15),
        ((517).step_6, (262).step_14, (427).step_37, (262).step_14, (511).step_18, (365).step_6, (262).step_14, (262).step_14),
        ((519).step_6, (260).step_14, (260).step_14, (437).step_2, (512).step_18, (366).step_6, (260).step_14, (260).step_14),
        ((627).step_15, harvest, (628).step_5, (629).step_5, (313).step_15, (630).step_15, (314).step_15, (315).step_15),
        ((517).step_6, (300).step_14, (435).step_37, (300).step_14, (401).step_6, (514).step_18, (300).step_14, (300).step_14),
        ((519).step_6, (301).step_14, (301).step_14, (467).step_2, (402).step_6, (515).step_18, (301).step_14, (301).step_14),
        ((220).step_5, (631).step_21, (303).step_5, (222).step_5, (631).step_21, (631).step_21, (223).step_5, (224).step_5),
        ((240).step_15, harvest, (241).step_15, (242).step_15, (632).step_15, (243).step_15, (244).step_15, (245).step_15),
        ((225).step_5, (633).step_22, (305).step_5, (227).step_5, (633).step_22, (633).step_22, (228).step_5, (229).step_5),
        ((246).step_15, harvest, (247).step_15, (248).step_15, (634).step_15, (249).step_15, (250).step_15, (251).step_15),
        ((230).step_5, harvest, (635).step_5, (231).step_5, (232).step_5, (233).step_5, (234).step_5, (235).step_5),
        ((255).step_15, harvest, (256).step_15, (257).step_15, (636).step_15, (237).step_15, (258).step_15, (259).step_15),
        ((543).step_15, harvest, (531).step_1, harvest, (637).step_15, (372).step_15, (544).step_15, (545).step_15),
        ((589).step_37, harvest, (531).step_1, (73).step_37, (79).step_37, (80).step_37, (106).step_37, (81).step_37),
        ((539).step_15, harvest, harvest, (528).step_2, (638).step_15, (373).step_15, (540).step_15, (541).step_15),
        ((590).step_38, harvest, (99).step_38, (528).step_2, (84).step_38, (85).step_38, (109).step_38, (86).step_38),
        ((639).step_6, (69).step_39, (69).step_39, (69).step_39, (526).step_18, (358).step_6, (534).step_6, (536).step_6),
        ((640).step_6, (70).step_34, (70).step_34, (70).step_34, (527).step_18, (364).step_6, (535).step_6, (537).step_6),
        ((600).step_15, harvest, (312).step_15, (601).step_15, (289).step_15, (294).step_15, (351).step_15, (297).step_15),
        ((595).step_15, harvest, (596).step_15, (236).step_15, (270).step_15, (275).step_15, (344).step_15, (280).step_15),
        ((610).step_15, harvest, (312).step_15, (599).step_15, (287).step_15, (292).step_15, (351).step_15, (297).step_15),
        ((597).step_15, harvest, (598).step_15, (236).step_15, (271).step_15, (276).step_15, (344).step_15, (280).step_15),
        ((641).step_0, (138).step_21, (321).step_0, (532).step_18, (138).step_21, (138).step_21, (138).step_21, (138).step_21),
        ((642).step_0, (136).step_22, (326).step_0, (533).step_18, (136).step_22, (136).step_22, (136).step_22, (136).step_22),
        ((534).step_18, (413).step_14, (36).step_1, (413).step_14, (69).step_3, (413).step_14, (413).step_14, (413).step_14),
        ((535).step_18, (414).step_14, (37).step_1, (414).step_14, (414).step_14, (70).step_4, (414).step_14, (414).step_14),
        ((536).step_18, (419).step_14, (419).step_14, (41).step_2, (69).step_3, (419).step_14, (419).step_14, (419).step_14),
        ((537).step_18, (420).step_14, (420).step_14, (42).step_2, (420).step_14, (70).step_4, (420).step_14, (420).step_14),
        ((564).step_6, (216).step_13, (216).step_13, (437).step_2, (538).step_18, (360).step_6, (216).step_13, (216).step_13),
        ((524).step_15, (85).step_22, (85).step_22, (85).step_22, (584).step_15, (556).step_15, (85).step_22, (525).step_15),
        ((122).step_1, (295).step_44, (122).step_1, (422).step_2, (295).step_44, (295).step_44, (295).step_44, (109).step_46),
        ((124).step_2, (296).step_44, (386).step_1, (124).step_2, (296).step_44, (296).step_44, (296).step_44, (86).step_46),
        ((563).step_6, (215).step_13, (427).step_37, (215).step_13, (542).step_18, (359).step_6, (215).step_13, (215).step_13),
        ((522).step_15, (84).step_22, (84).step_22, (84).step_22, (583).step_15, (555).step_15, (523).step_15, (84).step_22),
        ((122).step_1, (290).step_44, (122).step_1, (422).step_2, (290).step_44, (290).step_44, (106).step_47, (290).step_44),
        ((124).step_2, (291).step_44, (386).step_1, (124).step_2, (291).step_44, (291).step_44, (81).step_47, (291).step_44),
        ((328).step_15, harvest, (329).step_15, (330).step_15, (313).step_15, (643).step_15, (331).step_15, (332).step_15),
        ((576).step_15, harvest, (531).step_1, harvest, (406).step_15, (644).step_15, (577).step_15, (578).step_15),
        ((548).step_18, (341).step_22, (117).step_1, (341).step_22, (79).step_3, (341).step_22, (341).step_22, (341).step_22),
        ((573).step_15, harvest, harvest, (528).step_2, (407).step_15, (645).step_15, (574).step_15, (575).step_15),
        ((550).step_18, (342).step_22, (342).step_22, (118).step_2, (80).step_3, (342).step_22, (342).step_22, (342).step_22),
        ((585).step_15, (109).step_22, (109).step_22, (109).step_22, (409).step_15, (646).step_15, (109).step_22, (109).step_22),
        ((597).step_6, harvest, (598).step_6, (236).step_6, (552).step_18, (276).step_6, (344).step_6, (280).step_6),
        ((647).step_6, (83).step_13, (83).step_13, (83).step_13, (553).step_18, (362).step_6, (83).step_13, (83).step_13),
        ((648).step_6, (95).step_34, (95).step_34, (95).step_34, (400).step_6, (554).step_18, (570).step_6, (572).step_6),
        ((555).step_18, (348).step_22, (117).step_1, (348).step_22, (348).step_22, (84).step_4, (348).step_22, (348).step_22),
        ((556).step_18, (349).step_22, (349).step_22, (118).step_2, (349).step_22, (85).step_4, (349).step_22, (349).step_22),
        ((557).step_15, (86).step_22, (86).step_22, (86).step_22, (649).step_15, (375).step_15, (86).step_22, (86).step_22),
        ((563).step_6, (218).step_13, (435).step_37, (218).step_13, (395).step_6, (558).step_18, (218).step_13, (218).step_13),
        ((390).step_6, harvest, (143).step_0, (390).step_6, (271).step_0, (272).step_0, (273).step_0, (274).step_0),
        ((564).step_6, (219).step_13, (219).step_13, (467).step_2, (396).step_6, (560).step_18, (219).step_13, (219).step_13),
        ((390).step_6, harvest, (169).step_0, (390).step_6, (288).step_0, (289).step_0, (290).step_0, (291).step_0),
        ((647).step_6, (108).step_13, (108).step_13, (108).step_13, (398).step_6, (562).step_18, (108).step_13, (108).step_13),
        ((316).step_15, harvest, (317).step_15, (318).step_15, (319).step_15, (650).step_15, (320).step_15, (321).step_15),
        ((322).step_15, harvest, (323).step_15, (324).step_15, (325).step_15, (651).step_15, (326).step_15, (327).step_15),
        ((306).step_5, harvest, (307).step_5, (652).step_5, (308).step_5, (309).step_5, (310).step_5, (311).step_5),
        ((653).step_6, (94).step_39, (94).step_39, (94).step_39, (394).step_6, (566).step_18, (569).step_6, (571).step_6),
        ((641).step_0, (123).step_21, (567).step_18, (245).step_0, (123).step_21, (123).step_21, (123).step_21, (123).step_21),
        ((642).step_0, (121).step_22, (568).step_18, (250).step_0, (121).step_22, (121).step_22, (121).step_22, (121).step_22),
        ((569).step_18, (377).step_13, (36).step_1, (377).step_13, (94).step_3, (377).step_13, (377).step_13, (377).step_13),
        ((570).step_18, (378).step_13, (37).step_1, (378).step_13, (378).step_13, (95).step_4, (378).step_13, (378).step_13),
        ((571).step_18, (383).step_13, (383).step_13, (41).step_2, (94).step_3, (383).step_13, (383).step_13, (383).step_13),
        ((572).step_18, (384).step_13, (384).step_13, (42).step_2, (384).step_13, (95).step_4, (384).step_13, (384).step_13),
        ((549).step_15, (80).step_21, (80).step_21, (80).step_21, (580).step_15, (550).step_15, (80).step_21, (525).step_15),
        ((137).step_1, (278).step_42, (137).step_1, (416).step_2, (278).step_42, (278).step_42, (278).step_42, (109).step_46),
        ((139).step_2, (279).step_42, (380).step_1, (139).step_2, (279).step_42, (279).step_42, (279).step_42, (86).step_46),
        ((547).step_15, (79).step_21, (79).step_21, (79).step_21, (579).step_15, (548).step_15, (523).step_15, (79).step_21),
        ((137).step_1, (273).step_42, (137).step_1, (416).step_2, (273).step_42, (273).step_42, (106).step_47, (273).step_42),
        ((139).step_2, (274).step_42, (380).step_1, (139).step_2, (274).step_42, (274).step_42, (81).step_47, (274).step_42),
        ((579).step_18, (267).step_21, (130).step_1, (267).step_21, (79).step_3, (267).step_21, (267).step_21, (267).step_21),
        ((580).step_18, (268).step_21, (268).step_21, (131).step_2, (80).step_3, (268).step_21, (268).step_21, (268).step_21),
        ((581).step_15, (106).step_21, (106).step_21, (106).step_21, (408).step_15, (654).step_15, (106).step_21, (106).step_21),
        ((655).step_6, (78).step_14, (78).step_14, (78).step_14, (582).step_18, (367).step_6, (78).step_14, (78).step_14),
        ((583).step_18, (284).step_21, (130).step_1, (284).step_21, (284).step_21, (84).step_4, (284).step_21, (284).step_21),
        ((584).step_18, (285).step_21, (285).step_21, (131).step_2, (285).step_21, (85).step_4, (285).step_21, (285).step_21),
        ((551).step_15, (81).step_21, (81).step_21, (81).step_21, (656).step_15, (374).step_15, (81).step_21, (81).step_21),
        ((655).step_6, (105).step_14, (105).step_14, (105).step_14, (403).step_6, (586).step_18, (105).step_14, (105).step_14),
        ((657).step_5, harvest, (630).step_5, (237).step_5, (658).step_5, (659).step_5, (355).step_5, (356).step_5),
        ((660).step_5, harvest, (313).step_5, (626).step_5, (661).step_5, (662).step_5, (391).step_5, (392).step_5),
        row_589,
        row_590,
        ((594).step_5, (139).step_14, (332).step_5, (663).step_5, (139).step_14, (139).step_14, (139).step_14, (139).step_14),
        ((592).step_5, (124).step_14, (664).step_5, (259).step_5, (124).step_14, (124).step_14, (124).step_14, (124).step_14),
        ((593).step_5, (137).step_13, (331).step_5, (665).step_5, (137).step_13, (137).step_13, (137).step_13, (137).step_13),
        ((591).step_5, (122).step_13, (666).step_5, (258).step_5, (122).step_13, (122).step_13, (122).step_13, (122).step_13),
        row_595,
        ((529).step_15, harvest, (94).step_5, (69).step_5, (353).step_15, (352).step_15, (529).step_15, (668).step_15),
        (step_5_to_589, harvest, (217).step_5, (214).step_5, (130).step_15, (117).step_15, step_5_to_589, (667).step_5),
        ((669).step_5, harvest, (94).step_5, (69).step_5, (130).step_15, (117).step_15, (669).step_5, (670).step_5),
        ((530).step_15, harvest, (95).step_5, (70).step_5, (389).step_15, (388).step_15, (671).step_15, (530).step_15),
        (step_5_to_590, harvest, (299).step_5, (298).step_5, (131).step_15, (118).step_15, (672).step_5, step_5_to_590),
        ((673).step_5, harvest, (95).step_5, (70).step_5, (131).step_15, (118).step_15, (674).step_5, (673).step_5),
        ((642).step_0, (38).step_22, (568).step_1, (533).step_2, (38).step_22, (38).step_22, (38).step_22, (38).step_22),
        ((344).step_0, (77).step_24, (430).step_1, (438).step_2, (344).step_0, (442).step_6, (77).step_24, (77).step_24),
        ((351).step_0, (104).step_24, (461).step_1, (468).step_2, (441).step_6, (351).step_0, (104).step_24, (104).step_24),
        ((605).step_18, (201).step_14, (201).step_14, (201).step_14, (201).step_14, (201).step_14, (37).step_43, (201).step_14),
        ((606).step_18, (212).step_14, (212).step_14, (212).step_14, (212).step_14, (212).step_14, (212).step_14, (42).step_45),
        ((607).step_18, (73).step_21, (73).step_21, (73).step_21, (73).step_21, (73).step_21, (73).step_21, (73).step_21),
        ((608).step_5, (118).step_14, (651).step_5, (249).step_5, (118).step_14, (118).step_14, (550).step_5, (556).step_5),
        ((617).step_5, (117).step_13, (650).step_5, (243).step_5, (117).step_13, (117).step_13, (548).step_5, (555).step_5),
        row_610,
        ((641).step_0, (43).step_21, (567).step_1, (532).step_2, (43).step_21, (43).step_21, (43).step_21, (43).step_21),
        ((280).step_0, (82).step_27, (431).step_1, (439).step_2, (280).step_0, (472).step_6, (82).step_27, (82).step_27),
        ((297).step_0, (107).step_27, (462).step_1, (469).step_2, (471).step_6, (297).step_0, (107).step_27, (107).step_27),
        ((614).step_18, (202).step_13, (202).step_13, (202).step_13, (202).step_13, (202).step_13, (36).step_43, (202).step_13),
        ((615).step_18, (213).step_13, (213).step_13, (213).step_13, (213).step_13, (213).step_13, (213).step_13, (41).step_45),
        ((616).step_18, (99).step_22, (99).step_22, (99).step_22, (99).step_22, (99).step_22, (99).step_22, (99).step_22),
        ((609).step_5, (131).step_14, (325).step_5, (634).step_5, (131).step_14, (131).step_14, (580).step_5, (584).step_5),
        ((618).step_5, (130).step_13, (319).step_5, (632).step_5, (130).step_13, (130).step_13, (579).step_5, (583).step_5),
        ((619).step_18, (115).step_13, (115).step_13, (115).step_13, (94).step_3, (115).step_13, (115).step_13, (115).step_13),
        ((620).step_18, (128).step_14, (128).step_14, (128).step_14, (69).step_3, (128).step_14, (128).step_14, (128).step_14),
        ((621).step_18, (116).step_13, (116).step_13, (116).step_13, (116).step_13, (95).step_4, (116).step_13, (116).step_13),
        ((622).step_18, (129).step_14, (129).step_14, (129).step_14, (129).step_14, (70).step_4, (129).step_14, (129).step_14),
        ((510).step_15, (530).step_14, (530).step_14, (530).step_14, (399).step_15, (363).step_15, (445).step_15, (475).step_15),
        ((624).step_18, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (256).step_48),
        ((625).step_18, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (257).step_48),
        ((626).step_18, (68).step_21, (68).step_21, (68).step_21, (68).step_21, (68).step_21, (68).step_21, (68).step_21),
        ((513).step_15, (529).step_13, (529).step_13, (529).step_13, (393).step_15, (357).step_15, (443).step_15, (473).step_15),
        ((628).step_18, (36).step_13, (36).step_13, (36).step_13, (36).step_13, (36).step_13, (329).step_48, (36).step_13),
        ((629).step_18, (41).step_14, (41).step_14, (41).step_14, (41).step_14, (41).step_14, (330).step_48, (41).step_14),
        ((630).step_18, (114).step_13, (114).step_13, (114).step_13, (114).step_13, (114).step_13, (114).step_13, (114).step_13),
        (step_0_to_595, harvest, (424).step_1, (432).step_2, (597).step_0, (354).step_0, (417).step_0, (381).step_0),
        ((632).step_18, (71).step_21, (130).step_1, (71).step_21, (71).step_21, (71).step_21, (71).step_21, (71).step_21),
        (step_0_to_610, harvest, (456).step_1, (463).step_2, (390).step_0, (600).step_0, (423).step_0, (387).step_0),
        ((634).step_18, (72).step_21, (72).step_21, (131).step_2, (72).step_21, (72).step_21, (72).step_21, (72).step_21),
        ((647).step_6, (65).step_13, (65).step_13, (65).step_13, (553).step_3, (562).step_4, (65).step_13, (65).step_13),
        ((636).step_18, (133).step_14, (133).step_14, (133).step_14, (133).step_14, (133).step_14, (133).step_14, (133).step_14),
        ((637).step_18, (263).step_21, (263).step_21, (263).step_21, (263).step_21, (263).step_21, (79).step_47, (263).step_21),
        ((638).step_18, (261).step_21, (261).step_21, (261).step_21, (261).step_21, (261).step_21, (261).step_21, (84).step_46),
        ((648).step_15, (95).step_22, (95).step_22, (95).step_22, (400).step_15, (621).step_15, (570).step_15, (572).step_15),
        ((640).step_15, (70).step_22, (70).step_22, (70).step_22, (622).step_15, (364).step_15, (535).step_15, (537).step_15),
        ((675).step_5, harvest, (676).step_5, (636).step_5, (637).step_5, (638).step_5, (656).step_5, (649).step_5),
        ((677).step_5, harvest, (643).step_5, (678).step_5, (644).step_5, (645).step_5, (654).step_5, (646).step_5),
        ((643).step_18, (119).step_13, (119).step_13, (119).step_13, (119).step_13, (119).step_13, (119).step_13, (119).step_13),
        ((644).step_18, (337).step_22, (337).step_22, (337).step_22, (337).step_22, (337).step_22, (80).step_47, (337).step_22),
        ((645).step_18, (336).step_22, (336).step_22, (336).step_22, (336).step_22, (336).step_22, (336).step_22, (85).step_46),
        ((646).step_18, (350).step_22, (350).step_22, (350).step_22, (350).step_22, (109).step_4, (350).step_22, (350).step_22),
        ((679).step_15, harvest, (614).step_15, (615).step_15, (676).step_15, (616).step_15, (666).step_15, (664).step_15),
        ((639).step_15, (69).step_21, (69).step_21, (69).step_21, (620).step_15, (358).step_15, (534).step_15, (536).step_15),
        ((649).step_18, (286).step_21, (286).step_21, (286).step_21, (286).step_21, (86).step_4, (286).step_21, (286).step_21),
        ((650).step_18, (96).step_22, (117).step_1, (96).step_22, (96).step_22, (96).step_22, (96).step_22, (96).step_22),
        ((651).step_18, (97).step_22, (97).step_22, (118).step_2, (97).step_22, (97).step_22, (97).step_22, (97).step_22),
        ((655).step_6, (92).step_14, (92).step_14, (92).step_14, (582).step_3, (586).step_4, (92).step_14, (92).step_14),
        ((653).step_15, (94).step_21, (94).step_21, (94).step_21, (394).step_15, (619).step_15, (569).step_15, (571).step_15),
        ((654).step_18, (343).step_22, (343).step_22, (343).step_22, (106).step_3, (343).step_22, (343).step_22, (343).step_22),
        ((680).step_15, harvest, (605).step_15, (606).step_15, (607).step_15, (678).step_15, (665).step_15, (663).step_15),
        ((656).step_18, (269).step_21, (269).step_21, (269).step_21, (81).step_3, (269).step_21, (269).step_21, (269).step_21),
        ((587).step_5, (590).step_22, (322).step_5, (246).step_5, (590).step_22, (590).step_22, (549).step_5, (524).step_5),
        ((658).step_18, (84).step_22, (84).step_22, (84).step_22, (84).step_22, (84).step_22, (407).step_48, (84).step_22),
        ((659).step_18, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (373).step_48),
        ((588).step_5, (589).step_21, (316).step_5, (240).step_5, (589).step_21, (589).step_21, (547).step_5, (522).step_5),
        ((661).step_18, (79).step_21, (79).step_21, (79).step_21, (79).step_21, (79).step_21, (406).step_48, (79).step_21),
        ((662).step_18, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (372).step_48),
        ((663).step_18, (422).step_14, (422).step_14, (139).step_2, (422).step_14, (422).step_14, (422).step_14, (422).step_14),
        ((664).step_18, (386).step_13, (386).step_13, (124).step_2, (386).step_13, (386).step_13, (386).step_13, (386).step_13),
        ((665).step_18, (416).step_14, (137).step_1, (416).step_14, (416).step_14, (416).step_14, (416).step_14, (416).step_14),
        ((666).step_18, (380).step_13, (122).step_1, (380).step_13, (380).step_13, (380).step_13, (380).step_13, (380).step_13),
        ((681).step_6, harvest, (494).step_6, (507).step_6, (667).step_18, (371).step_6, (591).step_6, (592).step_6),
        ((681).step_0, harvest, (668).step_18, (255).step_0, (543).step_0, (539).step_0, (551).step_0, (557).step_0),
        ((596).step_5, harvest, (141).step_5, (148).step_5, (598).step_5, (354).step_5, (417).step_5, (381).step_5),
        ((668).step_48, harvest, (202).step_48, (213).step_48, (670).step_18, (120).step_48, (380).step_48, (386).step_48),
        ((682).step_0, harvest, (328).step_0, (671).step_18, (576).step_0, (573).step_0, (581).step_0, (585).step_0),
        ((682).step_6, harvest, (491).step_6, (504).step_6, (405).step_6, (672).step_18, (593).step_6, (594).step_6),
        ((599).step_5, harvest, (168).step_5, (175).step_5, (390).step_5, (601).step_5, (423).step_5, (387).step_5),
        ((671).step_48, harvest, (201).step_48, (212).step_48, (132).step_48, (674).step_18, (416).step_48, (422).step_48),
        ((641).step_5, (133).step_14, (321).step_5, (245).step_5, (133).step_14, (133).step_14, (133).step_14, (133).step_14),
        ((676).step_18, (683).step_13, (683).step_13, (683).step_13, (683).step_13, (683).step_13, (683).step_13, (683).step_13),
        ((642).step_5, (119).step_13, (326).step_5, (250).step_5, (119).step_13, (119).step_13, (119).step_13, (119).step_13),
        ((678).step_18, (684).step_14, (684).step_14, (684).step_14, (684).step_14, (684).step_14, (684).step_14, (684).step_14),
        ((647).step_15, (99).step_22, (99).step_22, (99).step_22, (398).step_15, (362).step_15, (99).step_22, (99).step_22),
        ((655).step_15, (73).step_21, (73).step_21, (73).step_21, (403).step_15, (367).step_15, (73).step_21, (73).step_21),
        ((685).step_5, (530).step_14, (315).step_5, (239).step_5, (392).step_15, (356).step_15, (530).step_14, (530).step_14),
        ((686).step_5, (529).step_13, (314).step_5, (238).step_5, (391).step_15, (355).step_15, (529).step_13, (529).step_13),
        ((667).step_48, harvest, (683).step_18, (74).step_48, (263).step_48, (261).step_48, (269).step_48, (286).step_48),
        ((672).step_48, harvest, (98).step_48, (684).step_18, (337).step_48, (336).step_48, (343).step_48, (350).step_48),
        ((681).step_5, harvest, (679).step_5, (255).step_5, (543).step_5, (539).step_5, (551).step_5, (557).step_5),
        ((682).step_5, harvest, (328).step_5, (680).step_5, (576).step_5, (573).step_5, (581).step_5, (585).step_5),
    )


def launch_0():
    spawn_drone(launch_1)
    spawn_drone(launch_2)
    spawn_drone(launch_3)
    spawn_drone(launch_4)
    spawn_drone(launch_5)
    spawn_drone(launch_6)
    spawn_drone(launch_20)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    hay_produce(0, 0)


def launch_1():
    spawn_drone(launch_7)
    spawn_drone(launch_9)
    spawn_drone(launch_13)
    spawn_drone(launch_21)
    spawn_drone(launch_23)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(East)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    hay_produce(0, 6)


def launch_2():
    spawn_drone(launch_8)
    spawn_drone(launch_10)
    spawn_drone(launch_14)
    spawn_drone(launch_22)
    spawn_drone(launch_24)
    move(South)
    move(South)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(East)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    hay_produce(0, 26)


def launch_3():
    spawn_drone(launch_11)
    spawn_drone(launch_15)
    move(East)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    hay_produce(3, 3)


def launch_4():
    spawn_drone(launch_12)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(East)
    hay_produce(3, 29)


def launch_5():
    spawn_drone(launch_16)
    spawn_drone(launch_17)
    move(East)
    move(East)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    hay_produce(6, 0)


def launch_6():
    spawn_drone(launch_18)
    spawn_drone(launch_19)
    move(West)
    move(West)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    move(North)
    hay_produce(26, 0)


def launch_7():
    move(West)
    move(North)
    plant(Entities.Bush)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    hay_produce(29, 3)


def launch_8():
    move(West)
    plant(Entities.Bush)
    move(West)
    move(West)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    hay_produce(29, 29)


def launch_9():
    spawn_drone(launch_31)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(West)
    move(South)
    hay_produce(0, 12)


def launch_10():
    spawn_drone(launch_30)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    hay_produce(0, 20)


def launch_11():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(East)
    hay_produce(3, 9)


def launch_12():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(South)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(West)
    hay_produce(3, 23)


def launch_13():
    spawn_drone(launch_25)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(East)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    move(South)
    hay_produce(6, 6)


def launch_14():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(South)
    hay_produce(6, 26)


def launch_15():
    spawn_drone(launch_26)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    hay_produce(9, 3)


def launch_16():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    hay_produce(9, 29)


def launch_17():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    move(South)
    hay_produce(12, 0)


def launch_18():
    spawn_drone(launch_27)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    hay_produce(20, 0)


def launch_19():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(South)
    hay_produce(23, 3)


def launch_20():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    hay_produce(23, 29)


def launch_21():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    hay_produce(26, 6)


def launch_22():
    spawn_drone(launch_28)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(South)
    hay_produce(26, 26)


def launch_23():
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(West)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(North)
    hay_produce(29, 9)


def launch_24():
    spawn_drone(launch_29)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    hay_produce(29, 23)


def launch_25():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    move(West)
    hay_produce(12, 6)


def launch_26():
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(West)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    hay_produce(15, 3)


def launch_27():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    hay_produce(17, 29)


def launch_28():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(West)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(West)
    hay_produce(20, 26)


def launch_29():
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(West)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(North)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(North)
    hay_produce(23, 23)


def launch_30():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    hay_produce(26, 20)


def launch_31():
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    move(South)
    plant(Entities.Bush)
    move(East)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    move(South)
    plant(Entities.Bush)
    move(South)
    hay_produce(29, 17)



if __name__ == "__main__":
    lb_hay()
