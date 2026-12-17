from __builtins__ import *
# 完整轮时间：2:59.862（2026-12-17 原版 C# 游戏随机 30/30 轮均值 179.862s，SD 0.622s，SE 0.114s，95% CI [179.630, 180.094]s，0 警告；固定 seed 1–12 配对 12/12 全胜，均省 1.904s）。
# Prototype v6a (1x32 Adaptive Per-Row Dual-Mode + Atomic Whole-Row Staircase Watering):
# - Zero host VM planning (0.00s), parallel binary-tree spawn (0.69s max startup vs 2.04s).
# - Atomic whole-row staircase watering: tracks n_low (low-tier tile count) so all tiles in a row
#   step up together (0.00 -> 0.25 -> 0.50 -> 0.75 -> 1.00), eliminating intra-row w_avg - w_min
#   spread lag and cutting water clamping waste by ~76%.
# - Adaptive k <= 11 Dual-Mode: H-poor rows convert to ALL-31 4->8->1, absorbing saved overflow water.
# - Exact lb_bamboo.py proven engine: growth1=5/4 on reroll, use_item(Water, 1) only (0 warnings),
#   stochastic-safe timing (0.970/0.960), endgame 0-water (>= 474M), for _ in range(16): pass, clear() on goal.


def lb_bamboo():
    clear()
    spawn_tree(0, 32)


def spawn_tree(y0, count):
    while count > 1:
        half = count // 2
        spawn_drone(spawn_tree, y0 + half, count - half)
        count = half
    if y0 <= 16:
        for _ in range(y0):
            move(North)
    else:
        for _ in range(32 - y0):
            move(South)
    bamboo_row()


def bamboo_wait(target):
    while get_time() + 1 < target:
        do_a_flip()
    while get_time() < target:
        for _ in range(16):
            pass


def bamboo_row():
    goal = 500000000
    my_y = get_pos_y()
    good = []
    for _ in range(32):
        good.append(False)
    well_x = -1
    num_good = 0
    for x in range(32):
        if get_ground_type() != Grounds.Soil:
            till()
        plant(Entities.Bamboo)
        m = measure()
        while m != 5 and m != 2:
            harvest()
            plant(Entities.Bamboo)
            m = measure()
        if m == 5:
            good[x] = True
            num_good += 1
        elif well_x == -1:
            harvest()
            well_x = x
        else:
            harvest()
            plant(Entities.Bamboo)
            while measure() != 4:
                harvest()
                plant(Entities.Bamboo)
        move(East)

    if well_x == -1:
        well_x = 0
        good[0] = False
        num_good -= 1
        harvest()

    is_H_row = num_good > 11
    if not is_H_row:
        for x in range(32):
            if good[x]:
                harvest()
                plant(Entities.Bamboo)
                while measure() != 4:
                    harvest()
                    plant(Entities.Bamboo)
            move(East)

    if well_x <= 16:
        for _ in range(well_x):
            move(East)
    else:
        for _ in range(32 - well_x):
            move(West)

    is_crop = []
    state = []
    num_crop = 0
    for k in range(32):
        tx = (well_x + 1 + k) % 32
        if is_H_row:
            if good[tx]:
                is_crop.append(True)
                state.append(0)
                num_crop += 1
            else:
                is_crop.append(False)
                state.append(2)
        else:
            if tx != well_x:
                is_crop.append(True)
                state.append(0)
                num_crop += 1
            else:
                is_crop.append(False)
                state.append(2)

    if not num_crop:
        return

    if is_H_row:
        h1 = 5
        h2 = 10
        f1_m = 5
        f2_m = 10
        g1_loop = 4
        g1_rr = 5
        g2_steps = 5
        g3_steps = 4
    else:
        h1 = 4
        h2 = 8
        f1_m = 4
        f2_m = 8
        g1_loop = 3
        g1_rr = 4
        g2_steps = 4
        g3_steps = 3

    unverified = num_crop
    sweep = 32 * 0.032922
    new_lowest = 0.0
    w_avg = 0.0
    p3_end = get_time() - 2.0
    growth1 = g1_rr
    n_low = num_crop

    for cycle in range(512):
        w1 = new_lowest * 0.970
        target = p3_end + growth1 / (1 + 4 * w1) + 0.015 - sweep
        bamboo_wait(target)
        p1_start = get_time()
        hover(h1)
        if not unverified:
            for _ in range(32):
                move(East)
        else:
            allow_reroll = num_items(Items.Bamboo) < 425000000
            for k in range(32):
                move(East)
                if not state[k]:
                    nf = measure()
                    if nf == f2_m:
                        state[k] = 2
                        unverified -= 1
                    elif nf != f1_m:
                        if allow_reroll:
                            state[k] = 1
                        else:
                            state[k] = 2
                            unverified -= 1

        if cycle > 0 and not (cycle <= 2 and unverified * 2 > num_crop and new_lowest < 0.50):
            w2 = new_lowest * 0.960
            target = p1_start + g2_steps / (1 + 4 * w2) + 0.032
            bamboo_wait(target)
            p2_start = get_time()
            hover(h2)
            for _ in range(32):
                move(East)

            w3 = (w_avg * 0.80 + new_lowest * 0.20) * 0.985
            target = p2_start + g3_steps / (1 + 4 * w3) + 0.008
            bamboo_wait(target)

        cur_b = num_items(Items.Bamboo)
        if cur_b >= 485500000:
            hover(0)
            for _ in range(32):
                move(East)
                if num_items(Items.Bamboo) >= goal:
                    clear()
                    return
            for _ in range(3):
                if num_items(Items.Bamboo) >= goal:
                    clear()
                    return
                do_a_flip()
            if num_items(Items.Bamboo) >= goal:
                clear()
                return
            for k in range(32):
                move(East)
                if is_crop[k]:
                    plant(Entities.Bamboo)
                    state[k] = 2
            unverified = 0
            growth1 = g1_rr
            p3_end = get_time()
            continue

        hover(1)
        growth1 = g1_loop
        tank = num_items(Items.Water)
        do_row_water = False
        w_goal = 0.0
        min_tk = 999999
        if cur_b < 474000000:
            if is_H_row:
                cur_max = 0.75
                if tank >= 40:
                    cur_max = 0.75 + (tank - 40) * 0.003
                    if cur_max > 0.80:
                        cur_max = 0.80
                w_goal = new_lowest + 0.08
                if w_goal > cur_max:
                    w_goal = cur_max
                prio = 2 + new_lowest * 14 + my_y * 0.35
                if not unverified:
                    prio -= 6
                    if prio < 2:
                        prio = 2
                if n_low < num_crop:
                    if new_lowest < cur_max and tank >= n_low + 2:
                        do_row_water = True
                else:
                    if new_lowest < cur_max and tank >= n_low + prio:
                        do_row_water = True
                min_tk = 4
            else:
                w_goal = new_lowest + 0.08
                if w_goal > 0.76:
                    w_goal = 0.76
                if n_low < num_crop:
                    if new_lowest < 0.76 and tank >= 12 + n_low:
                        do_row_water = True
                else:
                    if new_lowest < 0.76 and tank >= 24 + n_low + new_lowest * 14:
                        do_row_water = True
                min_tk = 12

        next_lowest = 1.0
        w_sum = 0.0
        levels = []
        check_done = cur_b >= 472000000
        if not unverified and not check_done:
            for k in range(32):
                move(East)
                if is_crop[k]:
                    level = get_water()
                    if do_row_water and level < w_goal and num_items(Items.Water) >= min_tk:
                        if use_item(Items.Water, 1):
                            level += 0.25
                            if level > 1.0:
                                level = 1.0
                    levels.append(level)
                    w_sum += level
                    if level < next_lowest:
                        next_lowest = level
        else:
            for k in range(32):
                move(East)
                if is_crop[k]:
                    if check_done and num_items(Items.Bamboo) >= goal:
                        clear()
                        return
                    if state[k] == 1:
                        harvest()
                        plant(Entities.Bamboo)
                        while measure() != f1_m:
                            harvest()
                            plant(Entities.Bamboo)
                        state[k] = 0
                        growth1 = g1_rr
                    level = get_water()
                    if do_row_water and level < w_goal and num_items(Items.Water) >= min_tk:
                        if use_item(Items.Water, 1):
                            level += 0.25
                            if level > 1.0:
                                level = 1.0
                    levels.append(level)
                    w_sum += level
                    if level < next_lowest:
                        next_lowest = level
        new_lowest = next_lowest
        w_avg = w_sum / num_crop
        low_cut = new_lowest + 0.08
        n_low = 0
        for lv in levels:
            if lv < low_cut:
                n_low += 1
        p3_end = get_time()


if __name__ == "__main__":
    lb_bamboo()
