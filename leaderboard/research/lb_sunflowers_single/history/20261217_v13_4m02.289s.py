from __builtins__ import *
# 完整轮时间：4:02.289（原版 C# 游戏随机，40 轮，SE 0.333s，24 种子配对 -4.922s 23/24 胜，2026-12-17）。
# 生成自：leaderboard/research/lb_sunflowers_single/sunflower_single_gen.py + leaderboard/research/lb_sunflowers_single/lb_sunflowers_single.py
# 生成配置：leaderboard/research/lb_sunflowers_single/lb_sunflowers_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


def lb_sunflowers_single():
    buckets = [set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set()]
    ranks = []
    ready = []
    for _ in range(64):
        ranks.append(0)
        ready.append(0)
    current = 0
    count = 0
    top = 7
    powered = False

    # 快速冷启：省去 clear()，首电前前 10 株不浇水以最快提速至 2x，首收后原地补种。
    for pos in SUN_SWEEP:
        SUN_BOOT_ROUTE[SUN_SLOT[pos] - SUN_SLOT[current] + 119]()
        current = pos
        till()
        plant(Entities.Sunflower)
        rank = measure()
        ranks[pos] = rank
        buckets[rank].add(pos)
        count += 1
        if rank > top:
            top = rank
        if powered:
            if rank >= 10:
                water = get_water()
                if count < 36:
                    req = SUN_WATER_EARLY[rank]
                else:
                    req = SUN_WATER[rank]
                if water < req:
                    amount = min(4, num_items(Items.Water))
                    if amount > 0:
                        use_item(Items.Water, amount)
                        water = min(1, water + amount * 0.25)
                ready[pos] = get_time() + 7.4 / (1 + 4 * water)
        if count >= 10 and num_items(Items.Power) < 1.5 and num_items(Items.Fertilizer) >= 1:
            positions = buckets[top]
            offset = 119 - SUN_SLOT[current]
            target = -1
            cost = 9
            for cand in positions:
                travel = SUN_BOOT_DIST[SUN_SLOT[cand] + offset]
                if travel < cost:
                    target = cand
                    cost = travel
            SUN_BOOT_ROUTE[SUN_SLOT[target] + offset]()
            if not can_harvest():
                if get_water() < 0.85:
                    amount = min(4, num_items(Items.Water))
                    if amount > 0:
                        use_item(Items.Water, amount)
                use_item(Items.Fertilizer)
                while not can_harvest():
                    continue
            harvest()
            positions.remove(target)
            ranks[target] = 0
            count -= 1
            while top > 7 and not buckets[top]:
                top -= 1
            powered = True
            plant(Entities.Sunflower)
            rk2 = measure()
            ranks[target] = rk2
            buckets[rk2].add(target)
            count += 1
            if rk2 > top:
                top = rk2
            if rk2 >= 10:
                water = get_water()
                if water < 0.60:
                    amount = min(4, num_items(Items.Water))
                    if amount > 0:
                        use_item(Items.Water, amount)
                        water = min(1, water + amount * 0.25)
                ready[target] = get_time() + 7.4 / (1 + 4 * water)
            SUN_BOOT_ROUTE[119 - SUN_SLOT[target] + SUN_SLOT[current]]()

    routes, distances, next_pos, near = sunflower_tables()

    finish = False
    while True:
        # 高瓣档（15..12）：原地滚动补种 + 长等待即时施肥。
        for level in SUN_HIGH:
            positions = buckets[level]
            is_hi13 = level >= 13
            while positions:
                if count < 10:
                    break
                best = -1
                now = get_time()
                plen = len(positions)
                if plen == 1:
                    for best in positions:
                        break
                else:
                    dist = distances[current]
                    cost = 12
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
                positions.remove(best)
                ranks[best] = 0
                routes[current][best]()
                current = best
                if not can_harvest():
                    if ready[best] - get_time() > 0.20 and num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.80:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    elif get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()
                count -= 1
                if finish:
                    if num_items(Items.Power) >= 10000:
                        return

                if count > 20:
                    if positions:
                        if is_hi13 or num_items(Items.Fertilizer) >= 1:
                            plant(Entities.Sunflower)
                            rank = measure()
                            while rank >= level:
                                if num_items(Items.Fertilizer) >= 1:
                                    if get_water() < 0.80:
                                        use_item(Items.Water, 4)
                                    use_item(Items.Fertilizer)
                                harvest()
                                if finish:
                                    if num_items(Items.Power) >= 10000:
                                        return
                                plant(Entities.Sunflower)
                                rank = measure()
                            ranks[best] = rank
                            buckets[rank].add(best)
                            count += 1
                            if rank >= 10:
                                water = get_water()
                                if water < SUN_WATER[rank]:
                                    use_item(Items.Water, 4)
                                    ready[best] = get_time() + 1.48
                                else:
                                    ready[best] = get_time() + 7.4 / (1 + 4 * water)
                    else:
                        remaining = level - 1
                        while remaining >= 12 and not buckets[remaining]:
                            remaining -= 1
                        if remaining >= 13 or (remaining == 12 and num_items(Items.Fertilizer) >= 1):
                            plant(Entities.Sunflower)
                            rank = measure()
                            while rank >= remaining:
                                if num_items(Items.Fertilizer) >= 1:
                                    if get_water() < 0.80:
                                        use_item(Items.Water, 4)
                                    use_item(Items.Fertilizer)
                                harvest()
                                if finish:
                                    if num_items(Items.Power) >= 10000:
                                        return
                                plant(Entities.Sunflower)
                                rank = measure()
                            ranks[best] = rank
                            buckets[rank].add(best)
                            count += 1
                            if rank >= 10:
                                water = get_water()
                                if water < SUN_WATER[rank]:
                                    use_item(Items.Water, 4)
                                    ready[best] = get_time() + 1.48
                                else:
                                    ready[best] = get_time() + 7.4 / (1 + 4 * water)

        # 中瓣档（11, 10）：需校验成熟时间，高密度走按距排序近邻表。
        for level in SUN_LOW_RIPE:
            positions = buckets[level]
            while positions:
                if count < 10:
                    break
                best = -1
                now = get_time()
                if len(positions) >= 7:
                    for cand in near[current]:
                        if cand in positions:
                            if ready[cand] <= now:
                                best = cand
                                break
                if best < 0:
                    dist = distances[current]
                    cost = 12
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
                positions.remove(best)
                ranks[best] = 0
                routes[current][best]()
                current = best
                if not can_harvest():
                    if get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()
                count -= 1
                if finish:
                    if num_items(Items.Power) >= 10000:
                        return

        # 低瓣档（9, 8, 7）：默认已熟，按距近邻表快速命中。
        for level in SUN_LOW_FAST:
            positions = buckets[level]
            while positions and count >= 10:
                best = -1
                if len(positions) >= 6:
                    for cand in near[current]:
                        if cand in positions:
                            best = cand
                            break
                if best < 0:
                    dist = distances[current]
                    cost = 12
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
                if not can_harvest():
                    if get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()
                count -= 1
                if finish:
                    if num_items(Items.Power) >= 10000:
                        return

        power = num_items(Items.Power)
        if power >= 10000:
            return
        finish = power >= 9400
        cap = min(64, 12 + (10010 - power) // 8)
        reroll_from = cap - 15
        upcoming = current
        for turn in range(64):
            pos = upcoming
            upcoming = next_pos[pos]
            if ranks[pos]:
                continue
            routes[current][pos]()
            current = pos
            plant(Entities.Sunflower)
            rank = measure()
            if count >= reroll_from:
                while rank == 15:
                    if num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.80:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    harvest()
                    if finish:
                        if num_items(Items.Power) >= 10000:
                            return
                    plant(Entities.Sunflower)
                    rank = measure()
            ranks[pos] = rank
            buckets[rank].add(pos)
            count += 1
            if rank >= 10:
                water = get_water()
                if count < 36:
                    req = SUN_WATER_EARLY[rank]
                else:
                    req = SUN_WATER[rank]
                if water < req:
                    use_item(Items.Water, 4)
                    ready[pos] = get_time() + 1.48
                else:
                    ready[pos] = get_time() + 7.4 / (1 + 4 * water)
            if finish:
                if count >= cap:
                    break


SUN_WATER = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.10, 0.20, 0.38, 0.62, 0.68, 0.72]
SUN_WATER_EARLY = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.08, 0.20, 0.38, 0.48, 0.52]
SUN_HIGH = [15, 14, 13, 12]
SUN_LOW_RIPE = [11, 10]
SUN_LOW_FAST = [9, 8, 7]

def sun_move_0():
    return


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

    next_pos = [8, 2, 10, 4, 12, 6, 14, 0, 16, 1, 18, 3, 20, 5, 22, 7, 24, 9, 26, 11, 28, 13, 30, 15, 32, 17, 34, 19, 36, 21, 38, 23, 40, 25, 42, 27, 44, 29, 46, 31, 48, 33, 50, 35, 52, 37, 54, 39, 56, 41, 58, 43, 60, 45, 62, 47, 57, 49, 59, 51, 61, 53, 63, 55]

    near = [
        [8, 56, 1, 7, 16, 48, 57, 9, 2, 6, 63, 15, 24, 40, 49, 17, 10, 58, 3, 5, 14, 62, 55, 23],
        [0, 57, 9, 2, 8, 56, 49, 17, 10, 58, 3, 7, 16, 48, 41, 25, 18, 50, 59, 11, 4, 6, 63, 15],
        [1, 10, 58, 3, 0, 57, 9, 18, 50, 59, 11, 4, 8, 56, 49, 17, 26, 42, 51, 19, 12, 60, 5, 7],
        [2, 59, 11, 4, 1, 10, 58, 51, 19, 12, 60, 5, 0, 57, 9, 18, 50, 43, 27, 20, 52, 61, 13, 6],
        [3, 12, 60, 5, 2, 59, 11, 20, 52, 61, 13, 6, 1, 10, 58, 51, 19, 28, 44, 53, 21, 14, 62, 7],
        [4, 61, 13, 6, 3, 12, 60, 53, 21, 14, 62, 7, 0, 2, 59, 11, 20, 52, 45, 29, 22, 54, 63, 15],
        [5, 14, 62, 7, 0, 4, 61, 13, 22, 54, 63, 15, 8, 56, 1, 3, 12, 60, 53, 21, 30, 46, 55, 23],
        [0, 6, 63, 15, 8, 56, 1, 5, 14, 62, 55, 23, 16, 48, 57, 9, 2, 4, 61, 13, 22, 54, 47, 31],
        [0, 16, 9, 15, 24, 56, 17, 1, 10, 14, 23, 7, 32, 48, 57, 25, 2, 18, 11, 13, 6, 22, 63, 31],
        [8, 17, 1, 10, 0, 16, 57, 25, 2, 18, 11, 15, 24, 56, 49, 33, 26, 58, 19, 3, 12, 14, 23, 7],
        [9, 2, 18, 11, 8, 17, 1, 26, 58, 19, 3, 12, 0, 16, 57, 25, 34, 50, 59, 27, 4, 20, 13, 15],
        [10, 19, 3, 12, 9, 2, 18, 59, 27, 4, 20, 13, 8, 17, 1, 26, 58, 51, 35, 28, 60, 21, 5, 14],
        [11, 4, 20, 13, 10, 19, 3, 28, 60, 21, 5, 14, 9, 2, 18, 59, 27, 36, 52, 61, 29, 6, 22, 15],
        [12, 21, 5, 14, 11, 4, 20, 61, 29, 6, 22, 15, 8, 10, 19, 3, 28, 60, 53, 37, 30, 62, 23, 7],
        [13, 6, 22, 15, 8, 12, 21, 5, 30, 62, 23, 7, 0, 16, 9, 11, 4, 20, 61, 29, 38, 54, 63, 31],
        [8, 14, 23, 7, 0, 16, 9, 13, 6, 22, 63, 31, 24, 56, 17, 1, 10, 12, 21, 5, 30, 62, 55, 39],
        [8, 24, 17, 23, 0, 32, 25, 9, 18, 22, 31, 15, 40, 56, 33, 1, 10, 26, 19, 21, 14, 30, 39, 7],
        [16, 25, 9, 18, 8, 24, 33, 1, 10, 26, 19, 23, 0, 32, 57, 41, 2, 34, 27, 11, 20, 22, 31, 15],
        [17, 10, 26, 19, 16, 25, 9, 2, 34, 27, 11, 20, 8, 24, 33, 1, 42, 58, 35, 3, 12, 28, 21, 23],
        [18, 27, 11, 20, 17, 10, 26, 35, 3, 12, 28, 21, 16, 25, 9, 2, 34, 59, 43, 4, 36, 29, 13, 22],
        [19, 12, 28, 21, 18, 27, 11, 4, 36, 29, 13, 22, 17, 10, 26, 35, 3, 44, 60, 37, 5, 14, 30, 23],
        [20, 29, 13, 22, 19, 12, 28, 37, 5, 14, 30, 23, 16, 18, 27, 11, 4, 36, 61, 45, 6, 38, 31, 15],
        [21, 14, 30, 23, 16, 20, 29, 13, 6, 38, 31, 15, 8, 24, 17, 19, 12, 28, 37, 5, 46, 62, 39, 7],
        [16, 22, 31, 15, 8, 24, 17, 21, 14, 30, 39, 7, 0, 32, 25, 9, 18, 20, 29, 13, 6, 38, 63, 47],
        [16, 32, 25, 31, 8, 40, 33, 17, 26, 30, 39, 23, 0, 48, 41, 9, 18, 34, 27, 29, 22, 38, 47, 15],
        [24, 33, 17, 26, 16, 32, 41, 9, 18, 34, 27, 31, 8, 40, 49, 1, 10, 42, 35, 19, 28, 30, 39, 23],
        [25, 18, 34, 27, 24, 33, 17, 10, 42, 35, 19, 28, 16, 32, 41, 9, 2, 50, 43, 11, 20, 36, 29, 31],
        [26, 35, 19, 28, 25, 18, 34, 43, 11, 20, 36, 29, 24, 33, 17, 10, 42, 51, 3, 12, 44, 37, 21, 30],
        [27, 20, 36, 29, 26, 35, 19, 12, 44, 37, 21, 30, 25, 18, 34, 43, 11, 4, 52, 45, 13, 22, 38, 31],
        [28, 37, 21, 30, 27, 20, 36, 45, 13, 22, 38, 31, 24, 26, 35, 19, 12, 44, 53, 5, 14, 46, 39, 23],
        [29, 22, 38, 31, 24, 28, 37, 21, 14, 46, 39, 23, 16, 32, 25, 27, 20, 36, 45, 13, 6, 54, 47, 15],
        [24, 30, 39, 23, 16, 32, 25, 29, 22, 38, 47, 15, 8, 40, 33, 17, 26, 28, 37, 21, 14, 46, 55, 7],
        [24, 40, 33, 39, 16, 48, 41, 25, 34, 38, 47, 31, 8, 56, 49, 17, 26, 42, 35, 37, 30, 46, 55, 23],
        [32, 41, 25, 34, 24, 40, 49, 17, 26, 42, 35, 39, 16, 48, 57, 9, 18, 50, 43, 27, 36, 38, 47, 31],
        [33, 26, 42, 35, 32, 41, 25, 18, 50, 43, 27, 36, 24, 40, 49, 17, 10, 58, 51, 19, 28, 44, 37, 39],
        [34, 43, 27, 36, 33, 26, 42, 51, 19, 28, 44, 37, 32, 41, 25, 18, 50, 59, 11, 20, 52, 45, 29, 38],
        [35, 28, 44, 37, 34, 43, 27, 20, 52, 45, 29, 38, 33, 26, 42, 51, 19, 12, 60, 53, 21, 30, 46, 39],
        [36, 45, 29, 38, 35, 28, 44, 53, 21, 30, 46, 39, 32, 34, 43, 27, 20, 52, 61, 13, 22, 54, 47, 31],
        [37, 30, 46, 39, 32, 36, 45, 29, 22, 54, 47, 31, 24, 40, 33, 35, 28, 44, 53, 21, 14, 62, 55, 23],
        [32, 38, 47, 31, 24, 40, 33, 37, 30, 46, 55, 23, 16, 48, 41, 25, 34, 36, 45, 29, 22, 54, 63, 15],
        [32, 48, 41, 47, 24, 56, 49, 33, 42, 46, 55, 39, 0, 16, 57, 25, 34, 50, 43, 45, 38, 54, 63, 31],
        [40, 49, 33, 42, 32, 48, 57, 25, 34, 50, 43, 47, 24, 56, 17, 1, 26, 58, 51, 35, 44, 46, 55, 39],
        [41, 34, 50, 43, 40, 49, 33, 26, 58, 51, 35, 44, 32, 48, 57, 25, 2, 18, 59, 27, 36, 52, 45, 47],
        [42, 51, 35, 44, 41, 34, 50, 59, 27, 36, 52, 45, 40, 49, 33, 26, 58, 19, 3, 28, 60, 53, 37, 46],
        [43, 36, 52, 45, 42, 51, 35, 28, 60, 53, 37, 46, 41, 34, 50, 59, 27, 4, 20, 61, 29, 38, 54, 47],
        [44, 53, 37, 46, 43, 36, 52, 61, 29, 38, 54, 47, 40, 42, 51, 35, 28, 60, 21, 5, 30, 62, 55, 39],
        [45, 38, 54, 47, 40, 44, 53, 37, 30, 62, 55, 39, 32, 48, 41, 43, 36, 52, 61, 29, 6, 22, 63, 31],
        [40, 46, 55, 39, 32, 48, 41, 45, 38, 54, 63, 31, 24, 56, 49, 33, 42, 44, 53, 37, 30, 62, 23, 7],
        [40, 56, 49, 55, 0, 32, 57, 41, 50, 54, 63, 47, 8, 24, 33, 1, 42, 58, 51, 53, 46, 62, 39, 7],
        [48, 57, 41, 50, 40, 56, 33, 1, 42, 58, 51, 55, 0, 32, 25, 9, 2, 34, 59, 43, 52, 54, 63, 47],
        [49, 42, 58, 51, 48, 57, 41, 2, 34, 59, 43, 52, 40, 56, 33, 1, 10, 26, 35, 3, 44, 60, 53, 55],
        [50, 59, 43, 52, 49, 42, 58, 35, 3, 44, 60, 53, 48, 57, 41, 2, 34, 27, 11, 4, 36, 61, 45, 54],
        [51, 44, 60, 53, 50, 59, 43, 4, 36, 61, 45, 54, 49, 42, 58, 35, 3, 12, 28, 37, 5, 46, 62, 55],
        [52, 61, 45, 54, 51, 44, 60, 37, 5, 46, 62, 55, 48, 50, 59, 43, 4, 36, 29, 13, 6, 38, 63, 47],
        [53, 46, 62, 55, 48, 52, 61, 45, 6, 38, 63, 47, 40, 56, 49, 51, 44, 60, 37, 5, 14, 30, 39, 7],
        [48, 54, 63, 47, 40, 56, 49, 53, 46, 62, 39, 7, 0, 32, 57, 41, 50, 52, 61, 45, 6, 38, 31, 15],
        [0, 48, 57, 63, 8, 40, 49, 1, 58, 62, 55, 7, 16, 32, 41, 9, 2, 50, 59, 61, 6, 54, 47, 15],
        [56, 49, 1, 58, 0, 48, 41, 9, 2, 50, 59, 63, 8, 40, 33, 17, 10, 42, 51, 3, 60, 62, 55, 7],
        [57, 2, 50, 59, 56, 49, 1, 10, 42, 51, 3, 60, 0, 48, 41, 9, 18, 34, 43, 11, 4, 52, 61, 63],
        [58, 51, 3, 60, 57, 2, 50, 43, 11, 4, 52, 61, 56, 49, 1, 10, 42, 35, 19, 12, 44, 53, 5, 62],
        [59, 4, 52, 61, 58, 51, 3, 12, 44, 53, 5, 62, 57, 2, 50, 43, 11, 20, 36, 45, 13, 6, 54, 63],
        [60, 53, 5, 62, 59, 4, 52, 45, 13, 6, 54, 63, 56, 58, 51, 3, 12, 44, 37, 21, 14, 46, 55, 7],
        [61, 6, 54, 63, 56, 60, 53, 5, 14, 46, 55, 7, 0, 48, 57, 59, 4, 52, 45, 13, 22, 38, 47, 15],
        [56, 62, 55, 7, 0, 48, 57, 61, 6, 54, 47, 15, 8, 40, 49, 1, 58, 60, 53, 5, 14, 46, 39, 23],
    ]
    return routes, distances, next_pos, near


if __name__ == "__main__":
    lb_sunflowers_single()
