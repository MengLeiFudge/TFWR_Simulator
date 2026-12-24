from __builtins__ import *
# 完整轮时间：11:25.549（原版 C# 游戏随机 30 轮均值，SD 9.977 秒，95% 区间 11:21.823–11:29.274，0 警告，2026-12-16；较上版 12:03.880 提速 38.331 秒，超越公开 #1 11:35.626 共 10.077 秒）。


def lb_pyramids_single():
    set_world_size(5)
    Dirt = Grounds.Dirt
    Sand = Grounds.Sand
    Limestone = Grounds.Limestone
    Sunflower = Entities.Sunflower
    Power = Items.Power
    E = East
    W = West
    N = North
    S = South

    while num_items(Power) < 30000:
        # 5格零移动浅层重掷（利用5x5环面get_ground_type(W/S)覆盖(4,0)/(0,4)，命中率31/32=96.875%）
        clear()
        while get_ground_type() != Dirt and get_ground_type(E) != Dirt and get_ground_type(N) != Dirt and get_ground_type(W) != Dirt and get_ground_type(S) != Dirt:
            clear()

        # (0,0) 挖至 -2；若缺沙则挖至 -3 验 Limestone 并补底
        dig()
        dig()
        pe = False
        skip = False
        if get_ground_type() != Sand:
            dig()
            if get_ground_type() != Limestone:
                continue
            place(Sand)
            pe = True
            skip = True

        eroded_mid = []
        need2 = []
        cen_state = 0
        done = False

        # (1,0) 窥视 N=(1,1)
        move(E)
        if skip:
            if get_ground_type() != Sand:
                dig()
                place(Sand)
            elif get_pos_z(E) == 0:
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
            eroded_mid.append((1, 1))

        # (2,0) 窥视 N=(2,1)
        move(E)
        if skip:
            if get_ground_type() != Sand:
                dig()
                place(Sand)
            elif get_pos_z(E) == 0:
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
            eroded_mid.append((2, 1))

        # (3,0) 窥视 N=(3,1) -> 角点内联抄近路（跳过 (4,0)，可选双切 (3,1)->(3,2)->(4,2)）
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
                while get_pos_z() > -3:
                    dig()
                place(Sand)
                if get_ground_type(E) == Sand and get_ground_type(N) != Sand:
                    need2.append((3, 1))
                    move(N)
                    while get_pos_z() > -3:
                        dig()
                    place(Sand)
                    if get_ground_type(W) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2
                    if cen_state == 1 and get_ground_type(E) == Sand and get_ground_type(N) == Sand:
                        place(Sand)
                        if get_pos_z() != -1:
                            need2.append((3, 2))
                    else:
                        need2.append((3, 2))
                    skip = True
                    c1_mode = 2
                else:
                    if get_ground_type(E) == Sand and get_ground_type(N) == Sand and get_ground_type(W) == Sand:
                        place(Sand)
                        if get_pos_z() != -1:
                            need2.append((3, 1))
                    else:
                        need2.append((3, 1))
                    skip = True
                    c1_mode = 1
            else:
                eroded_mid.append((3, 1))
                skip = True
        else:
            if dug_m3:
                skip = True
            elif skip:
                if get_pos_z(E) == 0:
                    dig()
                    place(Sand)
                else:
                    skip = False

        # (4,0)
        if c1_mode == 0:
            move(E)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif get_pos_z(N) == 0:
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
            if c1_mode == 1:
                move(E)
            else:
                move(N)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif get_pos_z(N) == 0:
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

        # (4,2) 窥视 W=(3,2)
        if c1_mode == 2:
            move(E)
        else:
            move(N)
        if skip:
            if get_ground_type() != Sand:
                dig()
                place(Sand)
            elif get_pos_z(N) == 0:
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
        if c1_mode != 2 and get_ground_type(W) != Sand:
            eroded_mid.append((3, 2))

        # (4,3) 窥视 W=(3,3) -> 角点内联抄近路（跳过 (4,4)，可选双切 (3,3)->(2,3)->(2,4)）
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
                while get_pos_z() > -3:
                    dig()
                place(Sand)
                if get_ground_type(N) == Sand and get_ground_type(W) != Sand:
                    need2.append((3, 3))
                    move(W)
                    while get_pos_z() > -3:
                        dig()
                    place(Sand)
                    if cen_state == 0:
                        if get_ground_type(S) == Sand:
                            cen_state = 1
                        else:
                            cen_state = 2
                    if cen_state == 1 and get_ground_type(N) == Sand and get_ground_type(W) == Sand:
                        place(Sand)
                        if get_pos_z() != -1:
                            need2.append((2, 3))
                    else:
                        need2.append((2, 3))
                    skip = True
                    c2_mode = 2
                else:
                    if get_ground_type(N) == Sand and get_ground_type(W) == Sand and get_ground_type(S) == Sand:
                        place(Sand)
                        if get_pos_z() != -1:
                            need2.append((3, 3))
                    else:
                        need2.append((3, 3))
                    skip = True
                    c2_mode = 1
            else:
                eroded_mid.append((3, 3))
                skip = True
        else:
            if dug_m3:
                skip = True
            elif skip:
                if get_pos_z(N) == 0:
                    dig()
                    place(Sand)
                else:
                    skip = False

        # (4,4)
        if c2_mode == 0:
            move(N)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif get_pos_z(W) == 0:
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

        # (3,4) — (3,3) 已于 (4,3) 精确窥视，无需重复查
        if c2_mode != 2:
            if c2_mode == 1:
                move(N)
            else:
                move(W)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif get_pos_z(W) == 0:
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

        # (2,4) 窥视 S=(2,3)
        if c2_mode == 2:
            move(N)
        else:
            move(W)
        if skip:
            if get_ground_type() != Sand:
                dig()
                place(Sand)
            elif get_pos_z(W) == 0:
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
        if c2_mode != 2 and get_ground_type(S) != Sand:
            eroded_mid.append((2, 3))

        # (1,4) 窥视 S=(1,3) -> 角点内联抄近路（跳过 (0,4)，可选双切 (1,3)->(1,2)->(0,2)）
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
                while get_pos_z() > -3:
                    dig()
                place(Sand)
                if get_ground_type(W) == Sand and get_ground_type(S) != Sand:
                    need2.append((1, 3))
                    move(S)
                    while get_pos_z() > -3:
                        dig()
                    place(Sand)
                    if get_pos_z() == -3:
                        move(E)
                        harvest()
                        continue
                    if cen_state == 0:
                        if get_ground_type(E) == Sand:
                            cen_state = 1
                        else:
                            cen_state = 2
                    if cen_state == 1 and get_ground_type(W) == Sand and get_ground_type(S) == Sand:
                        place(Sand)
                        if get_pos_z() == -3:
                            move(E)
                            harvest()
                            continue
                        if get_pos_z() != -1:
                            need2.append((1, 2))
                    else:
                        need2.append((1, 2))
                    skip = True
                    c3_mode = 2
                else:
                    if get_ground_type(W) == Sand and get_ground_type(S) == Sand and get_ground_type(E) == Sand:
                        place(Sand)
                        if get_pos_z() == -3:
                            move(E)
                            move(S)
                            harvest()
                            continue
                        if get_pos_z() != -1:
                            need2.append((1, 3))
                    else:
                        need2.append((1, 3))
                    skip = True
                    c3_mode = 1
            else:
                eroded_mid.append((1, 3))
                skip = True
        else:
            if dug_m3:
                skip = True
            elif skip:
                if get_pos_z(W) == 0:
                    dig()
                    place(Sand)
                else:
                    skip = False

        # (0,4)
        if c3_mode == 0:
            move(W)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif get_pos_z(S) == 0:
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
            if c3_mode == 1:
                move(W)
            else:
                move(S)
            if skip:
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                elif get_pos_z(S) == 0:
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

        # (0,2) 终点收尾：窥视 E=(1,2)，择优下挖 (0,2)->-3 顺带坍塌 (0,1) 与 (1,2) 或步入 (0,1)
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
        if c3_mode != 2 and get_ground_type(E) != Sand:
            eroded_mid.append((1, 2))
            p12_er = True

        cx = 0
        cy = 2
        if pe:
            if get_ground_type() != Sand:
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    harvest()
                    continue
            if get_ground_type(S) != Sand:
                move(S)
                cy = 1
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    move(N)
                    harvest()
                    continue
        elif get_ground_type() != Sand:
            dig()
            place(Sand)
            if get_pos_z() == -3:
                move(E)
                move(E)
                harvest()
                continue
            if get_ground_type(S) != Sand:
                move(S)
                cy = 1
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    move(N)
                    harvest()
                    continue
        elif len(eroded_mid) == 0 and len(need2) == 0:
            dig()
            place(Sand)
            if get_pos_z() == -3:
                move(E)
                move(E)
                harvest()
                continue
            if get_ground_type(S) != Sand:
                move(S)
                cy = 1
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    move(N)
                    harvest()
                    continue
        else:
            # (0,2) 为 Sand，(0,1) 必在 -1：若 (1,2) 缺沙则原地 -3 兼省 (1,2) 一挖；否则仅在存在更近底行缺柱时步入 (0,1)
            go_01 = False
            if not p12_er:
                for ex, ey in eroded_mid:
                    if ey == 1:
                        go_01 = True
                        break
            if go_01:
                move(S)
                cy = 1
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
                    cy = 1
                    dig()
                    place(Sand)
                    if get_pos_z() == -3:
                        move(E)
                        move(E)
                        move(N)
                        harvest()
                        continue

        # 若无中环缺柱且无二层待补，直接赴中心收割/补中心
        if len(eroded_mid) == 0 and len(need2) == 0:
            move(E)
            move(E)
            if cy == 1:
                move(N)
            if get_entity_type() != Sunflower:
                while get_ground_type() != Limestone:
                    dig()
                place(Sand)
                place(Sand)
                place(Sand)
            harvest()
            continue

        # 阶段二：中环缺柱底层修复 + 孤立格当场二层补沙 + 2格精确最优顺序 + 提前修中心
        while len(eroded_mid) > 0:
            n_rem = len(eroded_mid)
            if n_rem == 1:
                best_i = 0
            elif n_rem == 2:
                a0 = eroded_mid[0]
                b0 = eroded_mid[1]
                ax = a0[0]
                ay = a0[1]
                bx = b0[0]
                by = b0[1]
                da = pyramid_dist_5(cx, cy, ax, ay)
                db = pyramid_dist_5(cx, cy, bx, by)
                dab = pyramid_dist_5(ax, ay, bx, by)
                adx = ax - bx
                if adx < 0:
                    adx = -adx
                ady = ay - by
                if ady < 0:
                    ady = -ady
                if adx <= 1 and ady <= 1:
                    # 相邻双格：先访者需回填二层，故应先访离 (2,2) 更近者（边中点）
                    c_ab = da + dab + dab + pyramid_dist_5(ax, ay, 2, 2)
                    c_ba = db + dab + dab + pyramid_dist_5(bx, by, 2, 2)
                else:
                    c_ab = da + dab + pyramid_dist_5(bx, by, 2, 2)
                    c_ba = db + dab + pyramid_dist_5(ax, ay, 2, 2)
                if c_ab <= c_ba:
                    best_i = 0
                else:
                    best_i = 1
            else:
                best_i = 0
                best_sc = 999
                for k in range(n_rem):
                    tx, ty = eroded_mid[k]
                    sc = pyramid_dist_5(cx, cy, tx, ty) * 4
                    if cen_state == 0 and (tx == 2 or ty == 2):
                        sc -= 1
                    iso = True
                    for j in range(n_rem):
                        if j != k:
                            ox, oy = eroded_mid[j]
                            dx0 = tx - ox
                            if dx0 < 0:
                                dx0 = -dx0
                            dy0 = ty - oy
                            if dy0 < 0:
                                dy0 = -dy0
                            if dx0 <= 1 and dy0 <= 1:
                                iso = False
                                break
                    if iso:
                        sc -= 1
                    if sc < best_sc:
                        best_sc = sc
                        best_i = k

            mx, my = eroded_mid.pop(best_i)
            pyramid_move_5(cx, cy, mx, my)
            cx = mx
            cy = my
            if get_pos_z() == -3:
                done = True
                break
            while get_pos_z() > -3:
                dig()
            place(Sand)
            if get_pos_z() == -3:
                done = True
                break

            # 边中点零耗时窥视中心 (2,2)
            if cen_state == 0:
                if mx == 2 and my == 1:
                    if get_ground_type(N) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2
                elif mx == 2 and my == 3:
                    if get_ground_type(S) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2
                elif mx == 1 and my == 2:
                    if get_ground_type(E) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2
                elif mx == 3 and my == 2:
                    if get_ground_type(W) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2

            # 若无相邻未修缺柱且中心未确诊缺沙，当场补二层省回程
            has_adj = False
            for ox, oy in eroded_mid:
                dx0 = mx - ox
                if dx0 < 0:
                    dx0 = -dx0
                dy0 = my - oy
                if dy0 < 0:
                    dy0 = -dy0
                if dx0 <= 1 and dy0 <= 1:
                    has_adj = True
                    break
            if not has_adj and cen_state != 2:
                place(Sand)
                z = get_pos_z()
                if z == -3:
                    done = True
                    break
                if z == -1:
                    if cen_state == 0:
                        cen_state = 1
                else:
                    cen_state = 2
                    need2.append((mx, my))
            else:
                need2.append((mx, my))

            # 若已确诊中心缺沙且当前紧邻中心且尚有未修缺柱，先花1步补中心底层解锁后续当场二层
            if cen_state == 2 and len(eroded_mid) > 0 and (mx == 2 or my == 2):
                pyramid_move_5(cx, cy, 2, 2)
                cx = 2
                cy = 2
                while get_ground_type() != Limestone:
                    dig()
                place(Sand)
                cen_state = 3

        if done:
            pyramid_move_5(cx, cy, 2, 2)
            harvest()
            continue

        # 阶段三：回填二层（need2）+ 必要时先补中心底层
        if len(need2) > 0:
            last = need2[len(need2) - 1]
            if cen_state == 0 and last[0] == cx and last[1] == cy:
                place(Sand)
                z = get_pos_z()
                if z == -3:
                    done = True
                elif z == -1:
                    need2.pop()
                    cen_state = 1
                else:
                    cen_state = 2
            if not done:
                if cen_state == 2:
                    pyramid_move_5(cx, cy, 2, 2)
                    cx = 2
                    cy = 2
                    while get_ground_type() != Limestone:
                        dig()
                    place(Sand)
                    cen_state = 3
                while len(need2) > 0 and not done:
                    n2 = len(need2)
                    if n2 == 1:
                        best_i = 0
                    elif n2 == 2:
                        a0 = need2[0]
                        b0 = need2[1]
                        c_ab = pyramid_dist_5(cx, cy, a0[0], a0[1]) + pyramid_dist_5(a0[0], a0[1], b0[0], b0[1]) + pyramid_dist_5(b0[0], b0[1], 2, 2)
                        c_ba = pyramid_dist_5(cx, cy, b0[0], b0[1]) + pyramid_dist_5(b0[0], b0[1], a0[0], a0[1]) + pyramid_dist_5(a0[0], a0[1], 2, 2)
                        if c_ab <= c_ba:
                            best_i = 0
                        else:
                            best_i = 1
                    else:
                        best_i = 0
                        best_d = 99
                        for k in range(n2):
                            tx, ty = need2[k]
                            d = pyramid_dist_5(cx, cy, tx, ty)
                            if d < best_d:
                                best_d = d
                                best_i = k
                    mx, my = need2.pop(best_i)
                    pyramid_move_5(cx, cy, mx, my)
                    cx = mx
                    cy = my
                    if get_pos_z() == -3:
                        done = True
                        break
                    place(Sand)
                    z = get_pos_z()
                    if z == -3:
                        done = True
                        break
                    if z == -2:
                        # 仅可能因中心缺沙被阻挡：立即补中心底层并重放此格
                        pyramid_move_5(cx, cy, 2, 2)
                        cx = 2
                        cy = 2
                        while get_ground_type() != Limestone:
                            dig()
                        place(Sand)
                        cen_state = 3
                        need2.append((mx, my))

        pyramid_move_5(cx, cy, 2, 2)
        if not done and get_entity_type() != Sunflower:
            if get_ground_type() != Sand and get_ground_type() != Limestone:
                while get_ground_type() != Limestone:
                    dig()
            for _ in range(3):
                if get_entity_type() == Sunflower:
                    break
                place(Sand)
        harvest()


def pyramid_dist_5(cx, cy, tx, ty):
    dx = (tx - cx) % 5
    if dx > 2:
        dx = 5 - dx
    dy = (ty - cy) % 5
    if dy > 2:
        dy = 5 - dy
    return dx + dy


def pyramid_move_5(cx, cy, tx, ty):
    dx = (tx - cx) % 5
    if dx == 1:
        move(East)
    elif dx == 2:
        move(East)
        move(East)
    elif dx == 3:
        move(West)
        move(West)
    elif dx == 4:
        move(West)
    dy = (ty - cy) % 5
    if dy == 1:
        move(North)
    elif dy == 2:
        move(North)
        move(North)
    elif dy == 3:
        move(South)
        move(South)
    elif dy == 4:
        move(South)


if __name__ == "__main__":
    lb_pyramids_single()
