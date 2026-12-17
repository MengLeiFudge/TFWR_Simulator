from __builtins__ import *
# 完整轮时间：4:02.289（原版 C# 游戏随机，40 轮，SE 0.333s，24 种子配对 -4.922s 23/24 胜，2026-12-17）。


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

#@sun_route_tables


if __name__ == "__main__":
    lb_sunflowers_single()
