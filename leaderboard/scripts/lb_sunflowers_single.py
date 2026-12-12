from __builtins__ import *
# 完整轮时间：4:07.113（原版 C# 游戏随机，30 轮，2026-12-12）。
# 生成自：leaderboard/research/lb_sunflowers_single/sunflower_single_gen.py + leaderboard/research/lb_sunflowers_single/lb_sunflowers_single.py
# 生成配置：leaderboard/research/lb_sunflowers_single/lb_sunflowers_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


def lb_sunflowers_single():
    clear()
    buckets = [[], [], [], [], [], [], [], [], [], [], [], [], [], [], [], []]
    ranks = []
    ready = []
    for _ in range(64):
        ranks.append(0)
        ready.append(0)
    current = 0
    count = 0
    top = 7

    for pos in SUN_SWEEP:
        SUN_BOOT_ROUTE[SUN_SLOT[pos] - SUN_SLOT[current] + 119]()
        current = pos
        till()
        plant(Entities.Sunflower)
        rank = measure()
        ranks[pos] = rank
        buckets[rank].append(pos)
        count += 1
        top = max(top, rank)
        water = 0
        if rank >= 10:
            water = get_water()
        if rank >= 10 and water < 0.75:
            amount = min(4, num_items(Items.Water))
            if amount > 0:
                use_item(Items.Water, amount)
                water = min(1, water + amount * 0.25)
        if rank >= 10:
            ready[pos] = get_time() + 7.5 / (1 + 4 * water)
        # 首轮边翻土边维持供电，先从已种地块中收一株最高瓣。
        if count >= 10 and num_items(Items.Power) < 1.5 and num_items(Items.Fertilizer) >= 1:
            positions = buckets[top]
            offset = 119 - SUN_SLOT[current]
            best = 0
            cost = 9
            index = 0
            for target in positions:
                travel = SUN_BOOT_DIST[SUN_SLOT[target] + offset]
                if travel < cost:
                    best = index
                    cost = travel
                index += 1
            target = positions[best]
            SUN_BOOT_ROUTE[SUN_SLOT[target] + offset]()
            if not can_harvest():
                while get_water() < 0.85 and num_items(Items.Water) >= 1:
                    use_item(Items.Water)
                use_item(Items.Fertilizer)
                while not can_harvest():
                    pass
            harvest()
            positions[best] = positions[-1]
            positions.pop()
            ranks[target] = 0
            count -= 1
            while top > 7 and not buckets[top]:
                top -= 1
            SUN_BOOT_ROUTE[119 - SUN_SLOT[target] + SUN_SLOT[current]]()

    routes, distances, sweeps = sunflower_tables()

    finish = False
    while True:
        for level in SUN_HIGH:
            positions = buckets[level]
            while positions and count >= 10:
                best = -1
                if len(positions) > 1:
                    dist = distances[current]
                    now = get_time()
                    cost = 12
                    index = -1
                    for pos in positions:
                        index += 1
                        travel = dist[pos]
                        if travel < cost:
                            # 成熟预估用于选点，实际收割前仍确认成熟。
                            if ready[pos] > now:
                                travel += 3
                            if travel < cost:
                                best = index
                                cost = travel
                                if travel <= 1:
                                    break
                pos = positions[best]
                positions[best] = positions[-1]
                positions.pop()
                ranks[pos] = 0
                routes[current][pos]()
                current = pos
                if not can_harvest():
                    if get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        pass
                harvest()
                count -= 1
                if finish and num_items(Items.Power) >= 10000:
                    return

                if count > 20:
                    remaining = level
                    while remaining >= 12 and not buckets[remaining]:
                        remaining -= 1
                    if remaining >= 13 or remaining == 12 and num_items(Items.Fertilizer) >= 1:
                        plant(Entities.Sunflower)
                        rank = measure()
                        # 重抽时新苗是全场最高瓣，且田里至少有十株。
                        while rank >= remaining:
                            if num_items(Items.Fertilizer) >= 1:
                                sunflower_fertilize()
                            harvest()
                            plant(Entities.Sunflower)
                            rank = measure()
                        ranks[pos] = rank
                        buckets[rank].append(pos)
                        count += 1
                        if rank >= 10:
                            water = get_water()
                            if water < SUN_WATER[rank]:
                                use_item(Items.Water, 4)
                                water = 1
                            ready[pos] = get_time() + 7.5 / (1 + 4 * water)

        for level in SUN_LOW:
            positions = buckets[level]
            while positions and count >= 10:
                dist = distances[current]
                cost = 12
                if level >= 10:
                    now = get_time()
                    for pos in positions:
                        travel = dist[pos]
                        if travel < cost:
                            if ready[pos] > now:
                                travel += 3
                            if travel < cost:
                                best = pos
                                cost = travel
                                if travel <= 1:
                                    break
                else:
                    for pos in positions:
                        travel = dist[pos]
                        if travel < cost:
                            best = pos
                            cost = travel
                            if travel <= 1:
                                break
                positions.remove(best)
                ranks[best] = 0
                routes[current][best]()
                current = best
                # 末轮补种很少，低瓣也可能在到场时还没成熟。
                if not can_harvest():
                    if get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        pass
                harvest()
                count -= 1
                if finish and num_items(Items.Power) >= 10000:
                    return

        power = num_items(Items.Power)
        if power >= 10000:
            return
        finish = power >= 9400
        cap = min(64, 12 + (10010 - power) // 8)
        # 从最后收割的格子开始巡田，保留场上剩余花株。
        for pos in sweeps[current]:
            if ranks[pos]:
                continue
            routes[current][pos]()
            current = pos
            plant(Entities.Sunflower)
            rank = measure()
            while count >= 48 and rank == 15:
                if num_items(Items.Fertilizer) >= 1:
                    sunflower_fertilize()
                harvest()
                plant(Entities.Sunflower)
                rank = measure()
            ranks[pos] = rank
            buckets[rank].append(pos)
            count += 1
            if rank >= 10:
                water = get_water()
                if water < SUN_WATER[rank]:
                    use_item(Items.Water, 4)
                    water = 1
                ready[pos] = get_time() + 7.5 / (1 + 4 * water)
            if count >= cap:
                break


def sunflower_fertilize():
    # 0.85 水位下的最长生长时间小于一份肥料推进的两秒。
    if get_water() < 0.85:
        use_item(Items.Water, 4)
    use_item(Items.Fertilizer)


SUN_WATER = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.15, 0.25, 0.35, 0.55, 0.55, 0.55]
SUN_HIGH = [15, 14, 13, 12]
SUN_LOW = [11, 10, 9, 8, 7]

def sun_move_0():
    pass


def sun_move_1():
    move(North)


def sun_move_2():
    move(North)
    move(North)


def sun_move_3():
    move(North)
    move(North)
    move(North)


def sun_move_4():
    move(North)
    move(North)
    move(North)
    move(North)


def sun_move_5():
    move(South)
    move(South)
    move(South)


def sun_move_6():
    move(South)
    move(South)


def sun_move_7():
    move(South)


def sun_move_8():
    move(East)


def sun_move_9():
    move(East)
    move(North)


def sun_move_10():
    move(East)
    move(North)
    move(North)


def sun_move_11():
    move(East)
    move(North)
    move(North)
    move(North)


def sun_move_12():
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)


def sun_move_13():
    move(East)
    move(South)
    move(South)
    move(South)


def sun_move_14():
    move(East)
    move(South)
    move(South)


def sun_move_15():
    move(East)
    move(South)


def sun_move_16():
    move(East)
    move(East)


def sun_move_17():
    move(East)
    move(East)
    move(North)


def sun_move_18():
    move(East)
    move(East)
    move(North)
    move(North)


def sun_move_19():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)


def sun_move_20():
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)


def sun_move_21():
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)


def sun_move_22():
    move(East)
    move(East)
    move(South)
    move(South)


def sun_move_23():
    move(East)
    move(East)
    move(South)


def sun_move_24():
    move(East)
    move(East)
    move(East)


def sun_move_25():
    move(East)
    move(East)
    move(East)
    move(North)


def sun_move_26():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)


def sun_move_27():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)


def sun_move_28():
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)


def sun_move_29():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)


def sun_move_30():
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)


def sun_move_31():
    move(East)
    move(East)
    move(East)
    move(South)


def sun_move_32():
    move(East)
    move(East)
    move(East)
    move(East)


def sun_move_33():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)


def sun_move_34():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)


def sun_move_35():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)


def sun_move_36():
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)


def sun_move_37():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)


def sun_move_38():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    move(South)


def sun_move_39():
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)


def sun_move_40():
    move(West)
    move(West)
    move(West)


def sun_move_41():
    move(West)
    move(West)
    move(West)
    move(North)


def sun_move_42():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)


def sun_move_43():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)


def sun_move_44():
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)


def sun_move_45():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)


def sun_move_46():
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)


def sun_move_47():
    move(West)
    move(West)
    move(West)
    move(South)


def sun_move_48():
    move(West)
    move(West)


def sun_move_49():
    move(West)
    move(West)
    move(North)


def sun_move_50():
    move(West)
    move(West)
    move(North)
    move(North)


def sun_move_51():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)


def sun_move_52():
    move(West)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)


def sun_move_53():
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)


def sun_move_54():
    move(West)
    move(West)
    move(South)
    move(South)


def sun_move_55():
    move(West)
    move(West)
    move(South)


def sun_move_56():
    move(West)


def sun_move_57():
    move(West)
    move(North)


def sun_move_58():
    move(West)
    move(North)
    move(North)


def sun_move_59():
    move(West)
    move(North)
    move(North)
    move(North)


def sun_move_60():
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)


def sun_move_61():
    move(West)
    move(South)
    move(South)
    move(South)


def sun_move_62():
    move(West)
    move(South)
    move(South)


def sun_move_63():
    move(West)
    move(South)


SUN_SWEEP = [0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7]
SUN_SLOT = [0, 1, 2, 3, 4, 5, 6, 7, 16, 17, 18, 19, 20, 21, 22, 23, 32, 33, 34, 35, 36, 37, 38, 39, 48, 49, 50, 51, 52, 53, 54, 55, 64, 65, 66, 67, 68, 69, 70, 71, 80, 81, 82, 83, 84, 85, 86, 87, 96, 97, 98, 99, 100, 101, 102, 103, 112, 113, 114, 115, 116, 117, 118, 119]
SUN_BOOT_ROUTE = [sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63]
SUN_BOOT_DIST = [2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2]


def sunflower_tables():
    routes = [
        [sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63],
        [sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55],
        [sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47],
        [sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39],
        [sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31],
        [sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23],
        [sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15],
        [sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7],
        [sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62],
        [sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54],
        [sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46],
        [sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38],
        [sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30],
        [sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22],
        [sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14],
        [sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6],
        [sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61],
        [sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53],
        [sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45],
        [sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37],
        [sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29],
        [sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21],
        [sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13],
        [sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5],
        [sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60],
        [sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52],
        [sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44],
        [sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36],
        [sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28],
        [sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20],
        [sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12],
        [sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4],
        [sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59],
        [sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51],
        [sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43],
        [sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35],
        [sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27],
        [sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19],
        [sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11],
        [sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3],
        [sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58],
        [sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50],
        [sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42],
        [sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34],
        [sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26],
        [sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18],
        [sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10],
        [sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2],
        [sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57],
        [sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49],
        [sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41],
        [sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33],
        [sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25],
        [sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17],
        [sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9],
        [sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1],
        [sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56],
        [sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48],
        [sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40],
        [sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32],
        [sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24],
        [sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16],
        [sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8],
        [sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0],
    ]

    distances = [
        [0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2],
        [1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3],
        [2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4],
        [3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5],
        [4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4],
        [3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3],
        [2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2],
        [1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3],
        [2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4],
        [3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5],
        [4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6],
        [5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5],
        [4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4],
        [3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3],
        [2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2],
        [2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4],
        [3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5],
        [4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6],
        [5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7],
        [6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6],
        [5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5],
        [4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4],
        [3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3],
        [3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5],
        [4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6],
        [5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7],
        [6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8],
        [7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7],
        [6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6],
        [5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5],
        [4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4],
        [4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4],
        [5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5],
        [6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6],
        [7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7],
        [8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6],
        [7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5],
        [6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4],
        [5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3],
        [3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3],
        [4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4],
        [5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5],
        [6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6],
        [7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5],
        [6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4],
        [5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3],
        [4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2],
        [2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1, 1, 2, 3, 4, 5, 4, 3, 2],
        [3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2, 2, 1, 2, 3, 4, 5, 4, 3],
        [4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3, 3, 2, 1, 2, 3, 4, 5, 4],
        [5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4, 4, 3, 2, 1, 2, 3, 4, 5],
        [6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3, 5, 4, 3, 2, 1, 2, 3, 4],
        [5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2, 4, 5, 4, 3, 2, 1, 2, 3],
        [4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1, 3, 4, 5, 4, 3, 2, 1, 2],
        [3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5, 4, 3, 2, 2, 3, 4, 5, 6, 5, 4, 3, 3, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6, 7, 8, 7, 6, 5, 3, 4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 6, 5, 4, 3, 1, 2, 3, 4, 5, 4, 3, 2, 0, 1, 2, 3, 4, 3, 2, 1],
        [2, 1, 2, 3, 4, 5, 4, 3, 3, 2, 3, 4, 5, 6, 5, 4, 4, 3, 4, 5, 6, 7, 6, 5, 5, 4, 5, 6, 7, 8, 7, 6, 4, 3, 4, 5, 6, 7, 6, 5, 3, 2, 3, 4, 5, 6, 5, 4, 2, 1, 2, 3, 4, 5, 4, 3, 1, 0, 1, 2, 3, 4, 3, 2],
        [3, 2, 1, 2, 3, 4, 5, 4, 4, 3, 2, 3, 4, 5, 6, 5, 5, 4, 3, 4, 5, 6, 7, 6, 6, 5, 4, 5, 6, 7, 8, 7, 5, 4, 3, 4, 5, 6, 7, 6, 4, 3, 2, 3, 4, 5, 6, 5, 3, 2, 1, 2, 3, 4, 5, 4, 2, 1, 0, 1, 2, 3, 4, 3],
        [4, 3, 2, 1, 2, 3, 4, 5, 5, 4, 3, 2, 3, 4, 5, 6, 6, 5, 4, 3, 4, 5, 6, 7, 7, 6, 5, 4, 5, 6, 7, 8, 6, 5, 4, 3, 4, 5, 6, 7, 5, 4, 3, 2, 3, 4, 5, 6, 4, 3, 2, 1, 2, 3, 4, 5, 3, 2, 1, 0, 1, 2, 3, 4],
        [5, 4, 3, 2, 1, 2, 3, 4, 6, 5, 4, 3, 2, 3, 4, 5, 7, 6, 5, 4, 3, 4, 5, 6, 8, 7, 6, 5, 4, 5, 6, 7, 7, 6, 5, 4, 3, 4, 5, 6, 6, 5, 4, 3, 2, 3, 4, 5, 5, 4, 3, 2, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2, 3],
        [4, 5, 4, 3, 2, 1, 2, 3, 5, 6, 5, 4, 3, 2, 3, 4, 6, 7, 6, 5, 4, 3, 4, 5, 7, 8, 7, 6, 5, 4, 5, 6, 6, 7, 6, 5, 4, 3, 4, 5, 5, 6, 5, 4, 3, 2, 3, 4, 4, 5, 4, 3, 2, 1, 2, 3, 3, 4, 3, 2, 1, 0, 1, 2],
        [3, 4, 5, 4, 3, 2, 1, 2, 4, 5, 6, 5, 4, 3, 2, 3, 5, 6, 7, 6, 5, 4, 3, 4, 6, 7, 8, 7, 6, 5, 4, 5, 5, 6, 7, 6, 5, 4, 3, 4, 4, 5, 6, 5, 4, 3, 2, 3, 3, 4, 5, 4, 3, 2, 1, 2, 2, 3, 4, 3, 2, 1, 0, 1],
        [2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0],
    ]

    sweeps = [
        [0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7],
        [1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9],
        [2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1],
        [3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11],
        [4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3],
        [5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13],
        [6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5],
        [7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15],
        [8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0],
        [9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17],
        [10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2],
        [11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19],
        [12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4],
        [13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21],
        [14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6],
        [15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23],
        [16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8],
        [17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25],
        [18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10],
        [19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27],
        [20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12],
        [21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29],
        [22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14],
        [23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31],
        [24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16],
        [25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33],
        [26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18],
        [27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35],
        [28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20],
        [29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37],
        [30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22],
        [31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39],
        [32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24],
        [33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41],
        [34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26],
        [35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43],
        [36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28],
        [37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45],
        [38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30],
        [39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47],
        [40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32],
        [41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49],
        [42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34],
        [43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51],
        [44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36],
        [45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53],
        [46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38],
        [47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55],
        [48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40],
        [49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57],
        [50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42],
        [51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59],
        [52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44],
        [53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61],
        [54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46],
        [55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63],
        [56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48],
        [57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56],
        [58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50],
        [59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58],
        [60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52],
        [61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60],
        [62, 63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54],
        [63, 55, 47, 39, 31, 23, 15, 7, 0, 8, 16, 24, 32, 40, 48, 56, 57, 49, 41, 33, 25, 17, 9, 1, 2, 10, 18, 26, 34, 42, 50, 58, 59, 51, 43, 35, 27, 19, 11, 3, 4, 12, 20, 28, 36, 44, 52, 60, 61, 53, 45, 37, 29, 21, 13, 5, 6, 14, 22, 30, 38, 46, 54, 62],
    ]
    return routes, distances, sweeps


if __name__ == "__main__":
    lb_sunflowers_single()
