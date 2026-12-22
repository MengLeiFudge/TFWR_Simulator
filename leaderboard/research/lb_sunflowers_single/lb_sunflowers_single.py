from __builtins__ import *
# 完整轮时间：尚无该生成版本的完整实机成绩（2026-12-22 原版 C# 游戏随机 40 轮均值 3:56.654，95% 区间 [236.043, 237.265] 秒；C# seed 1–24 配对均省 5.988s，Rust seed 1–40 / 1001–1040 配对均省 5.797s / 5.624s）。


def boot_move(a, b):
    dx = (b % 16 - a % 16) % 8
    dy = (b // 16 - a // 16) % 8
    if dx <= 4:
        for _ in range(dx):
            move(East)
    else:
        for _ in range(8 - dx):
            move(West)
    if dy <= 4:
        for _ in range(dy):
            move(North)
    else:
        for _ in range(8 - dy):
            move(South)


def boot_dist(a, b):
    dx = (b % 16 - a % 16) % 8
    if dx > 4:
        dx = 8 - dx
    dy = (b // 16 - a // 16) % 8
    if dy > 4:
        dy = 8 - dy
    return dx + dy


def lb_sunflowers_single():
    buckets = [set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set(), set()]
    ranks = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    ready = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    current = 0
    count = 0
    top = 7
    powered = False
    jumped = False

    # 紧凑 3×4 前 10 格冷启：缩短首电前无电折返，补电阈值 1.0，补收后直跳下一未翻格。
    idx_b = 0
    for pos in SUN_BOOT_SWEEP:
        if idx_b > 0:
            if jumped:
                boot_move(current, pos)
                jumped = False
            else:
                move(SUN_BOOT_DIRS[idx_b - 1])
        idx_b += 1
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
        if count >= 10 and num_items(Items.Power) < 1.0 and num_items(Items.Fertilizer) >= 1:
            positions = buckets[top]
            target = -1
            cost = 9
            for cand in positions:
                travel = boot_dist(current, cand)
                if travel < cost:
                    target = cand
                    cost = travel
            boot_move(current, target)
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
            current = target
            jumped = True

    route1d, dist1d, next_pos, step_dir, go_near, go_near_ripe = sunflower_tables()

    # 正常波主循环（power < 9250）：消除收尾/计数死分支，使用 1D 偏移与静态内联近邻分派。
    power = num_items(Items.Power)
    while power < 9250:
        # 15..13 瓣档：必滚动补种 + 0.66 施肥水阈。
        for level in SUN_HIGH_ALWAYS:
            positions = buckets[level]
            while positions:
                now = get_time()
                plen = len(positions)
                if plen >= 4:
                    best = go_near_ripe[current](positions, ready, now)
                    if best < 0:
                        off = 119 - current
                        cost = 12
                        for pos in positions:
                            travel = dist1d[pos + off]
                            if travel < cost:
                                if ready[pos] > now:
                                    travel += 3
                                if travel < cost:
                                    best = pos
                                    cost = travel
                        route1d[best + off]()
                elif plen == 1:
                    for best in positions:
                        break
                    route1d[best - current + 119]()
                else:
                    off = 119 - current
                    cost = 12
                    for pos in positions:
                        travel = dist1d[pos + off]
                        if travel < cost:
                            if ready[pos] > now:
                                travel += 3
                            if travel < cost:
                                best = pos
                                cost = travel
                    route1d[best + off]()
                positions.remove(best)
                ranks[best] = 0
                current = best
                if not can_harvest():
                    if ready[best] - get_time() > 0.25 and num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.66:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    elif get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()
                if positions:
                    plant(Entities.Sunflower)
                    rank = measure()
                    while rank >= level:
                        if num_items(Items.Fertilizer) >= 1:
                            if get_water() < 0.66:
                                use_item(Items.Water, 4)
                            use_item(Items.Fertilizer)
                        harvest()
                        plant(Entities.Sunflower)
                        rank = measure()
                    ranks[best] = rank
                    buckets[rank].add(best)
                    if rank >= 10:
                        water = get_water()
                        if water < SUN_WATER_ROLL[rank]:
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
                                if get_water() < 0.66:
                                    use_item(Items.Water, 4)
                                use_item(Items.Fertilizer)
                            harvest()
                            plant(Entities.Sunflower)
                            rank = measure()
                        ranks[best] = rank
                        buckets[rank].add(best)
                        if rank >= 10:
                            water = get_water()
                            if water < SUN_WATER_ROLL[rank]:
                                use_item(Items.Water, 4)
                                ready[best] = get_time() + 1.48
                            else:
                                ready[best] = get_time() + 7.4 / (1 + 4 * water)
                    else:
                        count -= 1

        # 12 瓣档：有肥时滚动补种。
        positions = buckets[12]
        while positions:
            now = get_time()
            plen = len(positions)
            if plen >= 4:
                best = go_near_ripe[current](positions, ready, now)
                if best < 0:
                    off = 119 - current
                    cost = 12
                    for pos in positions:
                        travel = dist1d[pos + off]
                        if travel < cost:
                            if ready[pos] > now:
                                travel += 3
                            if travel < cost:
                                best = pos
                                cost = travel
                    route1d[best + off]()
            elif plen == 1:
                for best in positions:
                    break
                route1d[best - current + 119]()
            else:
                off = 119 - current
                cost = 12
                for pos in positions:
                    travel = dist1d[pos + off]
                    if travel < cost:
                        if ready[pos] > now:
                            travel += 3
                        if travel < cost:
                            best = pos
                            cost = travel
                route1d[best + off]()
            positions.remove(best)
            ranks[best] = 0
            current = best
            if not can_harvest():
                if ready[best] - get_time() > 0.25 and num_items(Items.Fertilizer) >= 1:
                    if get_water() < 0.66:
                        use_item(Items.Water, 4)
                    use_item(Items.Fertilizer)
                elif get_water() < 0.85:
                    use_item(Items.Water, 4)
                while not can_harvest():
                    continue
            harvest()
            if positions and num_items(Items.Fertilizer) >= 1:
                plant(Entities.Sunflower)
                rank = measure()
                while rank >= 12:
                    if num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.66:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    harvest()
                    plant(Entities.Sunflower)
                    rank = measure()
                ranks[best] = rank
                buckets[rank].add(best)
                if rank >= 10:
                    water = get_water()
                    if water < SUN_WATER_ROLL[rank]:
                        use_item(Items.Water, 4)
                        ready[best] = get_time() + 1.48
                    else:
                        ready[best] = get_time() + 7.4 / (1 + 4 * water)
            else:
                count -= 1

        # 11 瓣档：余肥 >= 3 时原地滚动补种，压缩下段补种路程并加密 10..7 瓣桶。
        positions = buckets[11]
        while positions:
            now = get_time()
            plen = len(positions)
            if plen >= 4:
                best = go_near_ripe[current](positions, ready, now)
                if best < 0:
                    off = 119 - current
                    cost = 12
                    for pos in positions:
                        travel = dist1d[pos + off]
                        if travel < cost:
                            if ready[pos] > now:
                                travel += 3
                            if travel < cost:
                                best = pos
                                cost = travel
                    route1d[best + off]()
            elif plen == 1:
                for best in positions:
                    break
                route1d[best - current + 119]()
            else:
                off = 119 - current
                cost = 12
                for pos in positions:
                    travel = dist1d[pos + off]
                    if travel < cost:
                        if ready[pos] > now:
                            travel += 3
                        if travel < cost:
                            best = pos
                            cost = travel
                route1d[best + off]()
            positions.remove(best)
            ranks[best] = 0
            current = best
            if not can_harvest():
                if get_water() < 0.85:
                    use_item(Items.Water, 4)
                while not can_harvest():
                    continue
            harvest()
            if positions and num_items(Items.Fertilizer) >= 3:
                plant(Entities.Sunflower)
                rank = measure()
                while rank >= 11:
                    if num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.66:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    harvest()
                    plant(Entities.Sunflower)
                    rank = measure()
                ranks[best] = rank
                buckets[rank].add(best)
                if rank >= 9:
                    water = get_water()
                    if water < SUN_WATER_ROLL[rank]:
                        use_item(Items.Water, 4)
                        ready[best] = get_time() + 1.48
                    elif rank == 10:
                        ready[best] = get_time() + 7.4 / (1 + 4 * water)
            else:
                count -= 1

        # 10 瓣档：带成熟检查的静态近邻收割。
        positions = buckets[10]
        while positions:
            now = get_time()
            plen = len(positions)
            if plen >= 4:
                best = go_near_ripe[current](positions, ready, now)
                if best < 0:
                    off = 119 - current
                    cost = 12
                    for pos in positions:
                        travel = dist1d[pos + off]
                        if travel < cost:
                            if ready[pos] > now:
                                travel += 3
                            if travel < cost:
                                best = pos
                                cost = travel
                    route1d[best + off]()
            elif plen == 1:
                for best in positions:
                    break
                route1d[best - current + 119]()
            else:
                off = 119 - current
                cost = 12
                for pos in positions:
                    travel = dist1d[pos + off]
                    if travel < cost:
                        if ready[pos] > now:
                            travel += 3
                        if travel < cost:
                            best = pos
                            cost = travel
                route1d[best + off]()
            positions.remove(best)
            ranks[best] = 0
            current = best
            if not can_harvest():
                if get_water() < 0.85:
                    use_item(Items.Water, 4)
                while not can_harvest():
                    continue
            harvest()
            count -= 1

        # 9 瓣档：保留成熟兜底以防 11 瓣滚种新苗未熟。
        positions = buckets[9]
        while positions:
            plen = len(positions)
            if plen >= 4:
                best = go_near[current](positions)
                if best < 0:
                    off = 119 - current
                    cost = 12
                    for pos in positions:
                        travel = dist1d[pos + off]
                        if travel < cost:
                            best = pos
                            cost = travel
                    route1d[best + off]()
            elif plen == 1:
                for best in positions:
                    break
                route1d[best - current + 119]()
            else:
                off = 119 - current
                cost = 12
                for pos in positions:
                    travel = dist1d[pos + off]
                    if travel < cost:
                        best = pos
                        cost = travel
                route1d[best + off]()
            positions.remove(best)
            ranks[best] = 0
            current = best
            if not can_harvest():
                if get_water() < 0.85:
                    use_item(Items.Water, 4)
                while not can_harvest():
                    continue
            harvest()
            count -= 1

        # 8 瓣与 7 瓣档：经 100 种子压测证实正常波零未熟，直接收割至余 9 株。
        positions = buckets[8]
        while positions:
            plen = len(positions)
            if plen >= 4:
                best = go_near[current](positions)
                if best < 0:
                    off = 119 - current
                    cost = 12
                    for pos in positions:
                        travel = dist1d[pos + off]
                        if travel < cost:
                            best = pos
                            cost = travel
                    route1d[best + off]()
            elif plen == 1:
                for best in positions:
                    break
                route1d[best - current + 119]()
            else:
                off = 119 - current
                cost = 12
                for pos in positions:
                    travel = dist1d[pos + off]
                    if travel < cost:
                        best = pos
                        cost = travel
                route1d[best + off]()
            positions.remove(best)
            ranks[best] = 0
            current = best
            harvest()
            count -= 1

        positions = buckets[7]
        while count >= 10:
            plen = len(positions)
            if plen >= 4:
                best = go_near[current](positions)
                if best < 0:
                    off = 119 - current
                    cost = 12
                    for pos in positions:
                        travel = dist1d[pos + off]
                        if travel < cost:
                            best = pos
                            cost = travel
                    route1d[best + off]()
            elif plen == 1:
                for best in positions:
                    break
                route1d[best - current + 119]()
            else:
                off = 119 - current
                cost = 12
                for pos in positions:
                    travel = dist1d[pos + off]
                    if travel < cost:
                        best = pos
                        cost = travel
                route1d[best + off]()
            positions.remove(best)
            ranks[best] = 0
            current = best
            harvest()
            count -= 1

        power = num_items(Items.Power)
        if power >= 9250:
            break

        # 正常波三段直连单步补种（尾窗 5 格重抽 15 瓣，省去大量无谓重抽与分支判断）。
        if not ranks[current]:
            plant(Entities.Sunflower)
            rank = measure()
            ranks[current] = rank
            buckets[rank].add(current)
            count += 1
            if rank >= 12:
                water = get_water()
                if water < SUN_WATER_EARLY[rank]:
                    use_item(Items.Water, 4)
                    ready[current] = get_time() + 1.48
                else:
                    ready[current] = get_time() + 7.4 / (1 + 4 * water)
            elif rank >= 10:
                ready[current] = 0
        while count < 36:
            nxt = next_pos[current]
            if not ranks[nxt]:
                move(step_dir[current])
                current = nxt
            else:
                pos = next_pos[nxt]
                while ranks[pos]:
                    pos = next_pos[pos]
                route1d[pos - current + 119]()
                current = pos
            pos = current
            plant(Entities.Sunflower)
            rank = measure()
            ranks[pos] = rank
            buckets[rank].add(pos)
            count += 1
            if rank >= 12:
                water = get_water()
                if water < SUN_WATER_EARLY[rank]:
                    use_item(Items.Water, 4)
                    ready[pos] = get_time() + 1.48
                else:
                    ready[pos] = get_time() + 7.4 / (1 + 4 * water)
            elif rank >= 10:
                ready[pos] = 0
        while count < 59:
            nxt = next_pos[current]
            if not ranks[nxt]:
                move(step_dir[current])
                current = nxt
            else:
                pos = next_pos[nxt]
                while ranks[pos]:
                    pos = next_pos[pos]
                route1d[pos - current + 119]()
                current = pos
            pos = current
            plant(Entities.Sunflower)
            rank = measure()
            ranks[pos] = rank
            buckets[rank].add(pos)
            count += 1
            if rank >= 11:
                water = get_water()
                if water < SUN_WATER[rank]:
                    use_item(Items.Water, 4)
                    ready[pos] = get_time() + 1.48
                else:
                    ready[pos] = get_time() + 7.4 / (1 + 4 * water)
            elif rank == 10:
                ready[pos] = 0
        while count < 64:
            nxt = next_pos[current]
            if not ranks[nxt]:
                move(step_dir[current])
                current = nxt
            else:
                pos = next_pos[nxt]
                while ranks[pos]:
                    pos = next_pos[pos]
                route1d[pos - current + 119]()
                current = pos
            pos = current
            plant(Entities.Sunflower)
            rank = measure()
            while rank == 15:
                if num_items(Items.Fertilizer) >= 1:
                    if get_water() < 0.66:
                        use_item(Items.Water, 4)
                    use_item(Items.Fertilizer)
                harvest()
                plant(Entities.Sunflower)
                rank = measure()
            ranks[pos] = rank
            buckets[rank].add(pos)
            count += 1
            if rank >= 10:
                water = get_water()
                if water < SUN_WATER[rank]:
                    use_item(Items.Water, 4)
                    ready[pos] = get_time() + 1.48
                else:
                    ready[pos] = get_time() + 7.4 / (1 + 4 * water)

    # 收尾循环（power >= 9250）：精确封顶并在场内产量已足时停滚，避免末波超播。
    while True:
        power = num_items(Items.Power)
        if power >= 10000:
            return
        cap = min(64, 11 + (10018 - power) // 8)
        reroll_from = cap - 5
        upcoming = current
        for turn in range(64):
            pos = upcoming
            upcoming = next_pos[pos]
            if ranks[pos]:
                continue
            route1d[pos - current + 119]()
            current = pos
            plant(Entities.Sunflower)
            rank = measure()
            if count >= reroll_from:
                while rank == 15:
                    if num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.66:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    harvest()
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
            if count >= cap:
                break

        for level in SUN_HIGH:
            positions = buckets[level]
            is_hi13 = level >= 13
            while positions and count >= 10:
                now = get_time()
                plen = len(positions)
                if plen >= 4:
                    best = go_near_ripe[current](positions, ready, now)
                    if best < 0:
                        off = 119 - current
                        cost = 12
                        for pos in positions:
                            travel = dist1d[pos + off]
                            if travel < cost:
                                if ready[pos] > now:
                                    travel += 3
                                if travel < cost:
                                    best = pos
                                    cost = travel
                        route1d[best + off]()
                elif plen == 1:
                    for best in positions:
                        break
                    route1d[best - current + 119]()
                else:
                    off = 119 - current
                    cost = 12
                    for pos in positions:
                        travel = dist1d[pos + off]
                        if travel < cost:
                            if ready[pos] > now:
                                travel += 3
                            if travel < cost:
                                best = pos
                                cost = travel
                    route1d[best + off]()
                positions.remove(best)
                ranks[best] = 0
                current = best
                if not can_harvest():
                    if ready[best] - get_time() > 0.25 and num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.66:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    elif get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()
                count -= 1
                if num_items(Items.Power) >= 10000:
                    return
                if count > 20 and num_items(Items.Power) + (count - 10) * 8 < 10020:
                    if positions:
                        if is_hi13 or num_items(Items.Fertilizer) >= 1:
                            plant(Entities.Sunflower)
                            rank = measure()
                            while rank >= level:
                                if num_items(Items.Fertilizer) >= 1:
                                    if get_water() < 0.66:
                                        use_item(Items.Water, 4)
                                    use_item(Items.Fertilizer)
                                harvest()
                                if num_items(Items.Power) >= 10000:
                                    return
                                plant(Entities.Sunflower)
                                rank = measure()
                            ranks[best] = rank
                            buckets[rank].add(best)
                            count += 1
                            if rank >= 10:
                                water = get_water()
                                if water < SUN_WATER_ROLL[rank]:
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
                                    if get_water() < 0.66:
                                        use_item(Items.Water, 4)
                                    use_item(Items.Fertilizer)
                                harvest()
                                if num_items(Items.Power) >= 10000:
                                    return
                                plant(Entities.Sunflower)
                                rank = measure()
                            ranks[best] = rank
                            buckets[rank].add(best)
                            count += 1
                            if rank >= 10:
                                water = get_water()
                                if water < SUN_WATER_ROLL[rank]:
                                    use_item(Items.Water, 4)
                                    ready[best] = get_time() + 1.48
                                else:
                                    ready[best] = get_time() + 7.4 / (1 + 4 * water)

        for level in SUN_LOW_RIPE:
            positions = buckets[level]
            while positions and count >= 10:
                now = get_time()
                plen = len(positions)
                if plen >= 4:
                    best = go_near_ripe[current](positions, ready, now)
                    if best < 0:
                        off = 119 - current
                        cost = 12
                        for pos in positions:
                            travel = dist1d[pos + off]
                            if travel < cost:
                                if ready[pos] > now:
                                    travel += 3
                                if travel < cost:
                                    best = pos
                                    cost = travel
                        route1d[best + off]()
                elif plen == 1:
                    for best in positions:
                        break
                    route1d[best - current + 119]()
                else:
                    off = 119 - current
                    cost = 12
                    for pos in positions:
                        travel = dist1d[pos + off]
                        if travel < cost:
                            if ready[pos] > now:
                                travel += 3
                            if travel < cost:
                                best = pos
                                cost = travel
                    route1d[best + off]()
                positions.remove(best)
                ranks[best] = 0
                current = best
                if not can_harvest():
                    if get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()
                count -= 1
                if num_items(Items.Power) >= 10000:
                    return
                if level == 11 and positions and count > 20 and num_items(Items.Power) + (count - 10) * 8 < 10020 and num_items(Items.Fertilizer) >= 3:
                    plant(Entities.Sunflower)
                    rank = measure()
                    while rank >= 11:
                        if num_items(Items.Fertilizer) >= 1:
                            if get_water() < 0.66:
                                use_item(Items.Water, 4)
                            use_item(Items.Fertilizer)
                        harvest()
                        if num_items(Items.Power) >= 10000:
                            return
                        plant(Entities.Sunflower)
                        rank = measure()
                    ranks[best] = rank
                    buckets[rank].add(best)
                    count += 1
                    if rank >= 9:
                        water = get_water()
                        if water < SUN_WATER_ROLL[rank]:
                            use_item(Items.Water, 4)
                            ready[best] = get_time() + 1.48
                        elif rank == 10:
                            ready[best] = get_time() + 7.4 / (1 + 4 * water)

        for level in SUN_LOW_FAST:
            positions = buckets[level]
            while positions and count >= 10:
                plen = len(positions)
                if plen >= 4:
                    best = go_near[current](positions)
                    if best < 0:
                        off = 119 - current
                        cost = 12
                        for pos in positions:
                            travel = dist1d[pos + off]
                            if travel < cost:
                                best = pos
                                cost = travel
                        route1d[best + off]()
                elif plen == 1:
                    for best in positions:
                        break
                    route1d[best - current + 119]()
                else:
                    off = 119 - current
                    cost = 12
                    for pos in positions:
                        travel = dist1d[pos + off]
                        if travel < cost:
                            best = pos
                            cost = travel
                    route1d[best + off]()
                positions.remove(best)
                ranks[best] = 0
                current = best
                if not can_harvest():
                    if get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()
                count -= 1
                if num_items(Items.Power) >= 10000:
                    return


SUN_WATER = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.0, 0.12, 0.36, 0.60, 0.66, 0.72]
SUN_WATER_EARLY = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.0, 0.0, 0.15, 0.35, 0.46, 0.52]
SUN_WATER_ROLL = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0.35, 0.45, 0.55, 0.62, 0.66, 0.70, 0.72]
SUN_HIGH = [15, 14, 13, 12]
SUN_HIGH_ALWAYS = [15, 14, 13]
SUN_LOW_RIPE = [11, 10]
SUN_LOW_FAST = [9, 8, 7]

#@sun_route_tables


if __name__ == "__main__":
    lb_sunflowers_single()
