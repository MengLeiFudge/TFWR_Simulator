from __builtins__ import *
# 完整轮时间：4:07.113（原版 C# 游戏随机，30 轮，2026-12-12）。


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

#@sun_route_tables


if __name__ == "__main__":
    lb_sunflowers_single()
