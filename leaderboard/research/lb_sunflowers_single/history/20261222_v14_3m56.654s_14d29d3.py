from __builtins__ import *
# 完整轮时间：尚无该生成版本的完整实机成绩（2026-12-22 原版 C# 游戏随机 40 轮均值 3:56.654，95% 区间 [236.043, 237.265] 秒；C# seed 1–24 配对均省 5.988s，Rust seed 1–40 / 1001–1040 配对均省 5.797s / 5.624s）。
# 生成自：leaderboard/research/lb_sunflowers_single/sunflower_single_gen.py + leaderboard/research/lb_sunflowers_single/lb_sunflowers_single.py
# 生成配置：leaderboard/research/lb_sunflowers_single/lb_sunflowers_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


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


def gn_0(positions):
    if 16 in positions:
        move(North)
        return 16
    if 112 in positions:
        move(South)
        return 112
    if 1 in positions:
        move(East)
        return 1
    if 7 in positions:
        move(West)
        return 7
    if 32 in positions:
        move(North)
        move(North)
        return 32
    if 96 in positions:
        move(South)
        move(South)
        return 96
    if 113 in positions:
        move(East)
        move(South)
        return 113
    if 17 in positions:
        move(East)
        move(North)
        return 17
    if 2 in positions:
        move(East)
        move(East)
        return 2
    if 6 in positions:
        move(West)
        move(West)
        return 6
    if 119 in positions:
        move(West)
        move(South)
        return 119
    if 23 in positions:
        move(West)
        move(North)
        return 23
    if 48 in positions:
        move(North)
        move(North)
        move(North)
        return 48
    if 80 in positions:
        move(South)
        move(South)
        move(South)
        return 80
    if 97 in positions:
        move(East)
        move(South)
        move(South)
        return 97
    if 33 in positions:
        move(East)
        move(North)
        move(North)
        return 33
    if 18 in positions:
        move(East)
        move(East)
        move(North)
        return 18
    if 114 in positions:
        move(East)
        move(East)
        move(South)
        return 114
    if 3 in positions:
        move(East)
        move(East)
        move(East)
        return 3
    if 5 in positions:
        move(West)
        move(West)
        move(West)
        return 5
    if 22 in positions:
        move(West)
        move(West)
        move(North)
        return 22
    if 118 in positions:
        move(West)
        move(West)
        move(South)
        return 118
    if 103 in positions:
        move(West)
        move(South)
        move(South)
        return 103
    if 39 in positions:
        move(West)
        move(North)
        move(North)
        return 39
    return -1

def gnr_0(positions, ready, now):
    if 16 in positions:
        if ready[16] <= now:
            move(North)
            return 16
    if 112 in positions:
        if ready[112] <= now:
            move(South)
            return 112
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            return 1
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            return 7
    if 32 in positions:
        if ready[32] <= now:
            move(North)
            move(North)
            return 32
    if 96 in positions:
        if ready[96] <= now:
            move(South)
            move(South)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(South)
            return 113
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(North)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(East)
            move(East)
            return 2
    if 6 in positions:
        if ready[6] <= now:
            move(West)
            move(West)
            return 6
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(South)
            return 119
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(North)
            return 23
    if 48 in positions:
        if ready[48] <= now:
            move(North)
            move(North)
            move(North)
            return 48
    if 80 in positions:
        if ready[80] <= now:
            move(South)
            move(South)
            move(South)
            return 80
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(South)
            move(South)
            return 97
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(North)
            move(North)
            return 33
    if 18 in positions:
        if ready[18] <= now:
            move(East)
            move(East)
            move(North)
            return 18
    if 114 in positions:
        if ready[114] <= now:
            move(East)
            move(East)
            move(South)
            return 114
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(East)
            move(East)
            return 3
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(West)
            move(West)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(West)
            move(West)
            move(North)
            return 22
    if 118 in positions:
        if ready[118] <= now:
            move(West)
            move(West)
            move(South)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(South)
            move(South)
            return 103
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(North)
            move(North)
            return 39
    return -1

def gn_1(positions):
    if 0 in positions:
        move(West)
        return 0
    if 113 in positions:
        move(South)
        return 113
    if 17 in positions:
        move(North)
        return 17
    if 2 in positions:
        move(East)
        return 2
    if 16 in positions:
        move(West)
        move(North)
        return 16
    if 112 in positions:
        move(West)
        move(South)
        return 112
    if 97 in positions:
        move(South)
        move(South)
        return 97
    if 33 in positions:
        move(North)
        move(North)
        return 33
    if 18 in positions:
        move(East)
        move(North)
        return 18
    if 114 in positions:
        move(East)
        move(South)
        return 114
    if 3 in positions:
        move(East)
        move(East)
        return 3
    if 7 in positions:
        move(West)
        move(West)
        return 7
    if 32 in positions:
        move(West)
        move(North)
        move(North)
        return 32
    if 96 in positions:
        move(West)
        move(South)
        move(South)
        return 96
    if 81 in positions:
        move(South)
        move(South)
        move(South)
        return 81
    if 49 in positions:
        move(North)
        move(North)
        move(North)
        return 49
    if 34 in positions:
        move(East)
        move(North)
        move(North)
        return 34
    if 98 in positions:
        move(East)
        move(South)
        move(South)
        return 98
    if 115 in positions:
        move(East)
        move(East)
        move(South)
        return 115
    if 19 in positions:
        move(East)
        move(East)
        move(North)
        return 19
    if 4 in positions:
        move(East)
        move(East)
        move(East)
        return 4
    if 6 in positions:
        move(West)
        move(West)
        move(West)
        return 6
    if 119 in positions:
        move(West)
        move(West)
        move(South)
        return 119
    if 23 in positions:
        move(West)
        move(West)
        move(North)
        return 23
    return -1

def gnr_1(positions, ready, now):
    if 0 in positions:
        if ready[0] <= now:
            move(West)
            return 0
    if 113 in positions:
        if ready[113] <= now:
            move(South)
            return 113
    if 17 in positions:
        if ready[17] <= now:
            move(North)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(East)
            return 2
    if 16 in positions:
        if ready[16] <= now:
            move(West)
            move(North)
            return 16
    if 112 in positions:
        if ready[112] <= now:
            move(West)
            move(South)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(South)
            move(South)
            return 97
    if 33 in positions:
        if ready[33] <= now:
            move(North)
            move(North)
            return 33
    if 18 in positions:
        if ready[18] <= now:
            move(East)
            move(North)
            return 18
    if 114 in positions:
        if ready[114] <= now:
            move(East)
            move(South)
            return 114
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(East)
            return 3
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(West)
            return 7
    if 32 in positions:
        if ready[32] <= now:
            move(West)
            move(North)
            move(North)
            return 32
    if 96 in positions:
        if ready[96] <= now:
            move(West)
            move(South)
            move(South)
            return 96
    if 81 in positions:
        if ready[81] <= now:
            move(South)
            move(South)
            move(South)
            return 81
    if 49 in positions:
        if ready[49] <= now:
            move(North)
            move(North)
            move(North)
            return 49
    if 34 in positions:
        if ready[34] <= now:
            move(East)
            move(North)
            move(North)
            return 34
    if 98 in positions:
        if ready[98] <= now:
            move(East)
            move(South)
            move(South)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(East)
            move(South)
            return 115
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(East)
            move(North)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(East)
            move(East)
            move(East)
            return 4
    if 6 in positions:
        if ready[6] <= now:
            move(West)
            move(West)
            move(West)
            return 6
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(West)
            move(South)
            return 119
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(West)
            move(North)
            return 23
    return -1

def gn_2(positions):
    if 1 in positions:
        move(West)
        return 1
    if 18 in positions:
        move(North)
        return 18
    if 114 in positions:
        move(South)
        return 114
    if 3 in positions:
        move(East)
        return 3
    if 0 in positions:
        move(West)
        move(West)
        return 0
    if 113 in positions:
        move(West)
        move(South)
        return 113
    if 17 in positions:
        move(West)
        move(North)
        return 17
    if 34 in positions:
        move(North)
        move(North)
        return 34
    if 98 in positions:
        move(South)
        move(South)
        return 98
    if 115 in positions:
        move(East)
        move(South)
        return 115
    if 19 in positions:
        move(East)
        move(North)
        return 19
    if 4 in positions:
        move(East)
        move(East)
        return 4
    if 16 in positions:
        move(West)
        move(West)
        move(North)
        return 16
    if 112 in positions:
        move(West)
        move(West)
        move(South)
        return 112
    if 97 in positions:
        move(West)
        move(South)
        move(South)
        return 97
    if 33 in positions:
        move(West)
        move(North)
        move(North)
        return 33
    if 50 in positions:
        move(North)
        move(North)
        move(North)
        return 50
    if 82 in positions:
        move(South)
        move(South)
        move(South)
        return 82
    if 99 in positions:
        move(East)
        move(South)
        move(South)
        return 99
    if 35 in positions:
        move(East)
        move(North)
        move(North)
        return 35
    if 20 in positions:
        move(East)
        move(East)
        move(North)
        return 20
    if 116 in positions:
        move(East)
        move(East)
        move(South)
        return 116
    if 5 in positions:
        move(East)
        move(East)
        move(East)
        return 5
    if 7 in positions:
        move(West)
        move(West)
        move(West)
        return 7
    return -1

def gnr_2(positions, ready, now):
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(North)
            return 18
    if 114 in positions:
        if ready[114] <= now:
            move(South)
            return 114
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            return 3
    if 0 in positions:
        if ready[0] <= now:
            move(West)
            move(West)
            return 0
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(South)
            return 113
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(North)
            return 17
    if 34 in positions:
        if ready[34] <= now:
            move(North)
            move(North)
            return 34
    if 98 in positions:
        if ready[98] <= now:
            move(South)
            move(South)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(South)
            return 115
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(North)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(East)
            move(East)
            return 4
    if 16 in positions:
        if ready[16] <= now:
            move(West)
            move(West)
            move(North)
            return 16
    if 112 in positions:
        if ready[112] <= now:
            move(West)
            move(West)
            move(South)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(South)
            move(South)
            return 97
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(North)
            move(North)
            return 33
    if 50 in positions:
        if ready[50] <= now:
            move(North)
            move(North)
            move(North)
            return 50
    if 82 in positions:
        if ready[82] <= now:
            move(South)
            move(South)
            move(South)
            return 82
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(South)
            move(South)
            return 99
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(North)
            move(North)
            return 35
    if 20 in positions:
        if ready[20] <= now:
            move(East)
            move(East)
            move(North)
            return 20
    if 116 in positions:
        if ready[116] <= now:
            move(East)
            move(East)
            move(South)
            return 116
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(East)
            move(East)
            return 5
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(West)
            move(West)
            return 7
    return -1

def gn_3(positions):
    if 2 in positions:
        move(West)
        return 2
    if 115 in positions:
        move(South)
        return 115
    if 19 in positions:
        move(North)
        return 19
    if 4 in positions:
        move(East)
        return 4
    if 1 in positions:
        move(West)
        move(West)
        return 1
    if 18 in positions:
        move(West)
        move(North)
        return 18
    if 114 in positions:
        move(West)
        move(South)
        return 114
    if 99 in positions:
        move(South)
        move(South)
        return 99
    if 35 in positions:
        move(North)
        move(North)
        return 35
    if 20 in positions:
        move(East)
        move(North)
        return 20
    if 116 in positions:
        move(East)
        move(South)
        return 116
    if 5 in positions:
        move(East)
        move(East)
        return 5
    if 0 in positions:
        move(West)
        move(West)
        move(West)
        return 0
    if 113 in positions:
        move(West)
        move(West)
        move(South)
        return 113
    if 17 in positions:
        move(West)
        move(West)
        move(North)
        return 17
    if 34 in positions:
        move(West)
        move(North)
        move(North)
        return 34
    if 98 in positions:
        move(West)
        move(South)
        move(South)
        return 98
    if 83 in positions:
        move(South)
        move(South)
        move(South)
        return 83
    if 51 in positions:
        move(North)
        move(North)
        move(North)
        return 51
    if 36 in positions:
        move(East)
        move(North)
        move(North)
        return 36
    if 100 in positions:
        move(East)
        move(South)
        move(South)
        return 100
    if 117 in positions:
        move(East)
        move(East)
        move(South)
        return 117
    if 21 in positions:
        move(East)
        move(East)
        move(North)
        return 21
    if 6 in positions:
        move(East)
        move(East)
        move(East)
        return 6
    return -1

def gnr_3(positions, ready, now):
    if 2 in positions:
        if ready[2] <= now:
            move(West)
            return 2
    if 115 in positions:
        if ready[115] <= now:
            move(South)
            return 115
    if 19 in positions:
        if ready[19] <= now:
            move(North)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(East)
            return 4
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(West)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(West)
            move(North)
            return 18
    if 114 in positions:
        if ready[114] <= now:
            move(West)
            move(South)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(South)
            move(South)
            return 99
    if 35 in positions:
        if ready[35] <= now:
            move(North)
            move(North)
            return 35
    if 20 in positions:
        if ready[20] <= now:
            move(East)
            move(North)
            return 20
    if 116 in positions:
        if ready[116] <= now:
            move(East)
            move(South)
            return 116
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(East)
            return 5
    if 0 in positions:
        if ready[0] <= now:
            move(West)
            move(West)
            move(West)
            return 0
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(West)
            move(South)
            return 113
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(West)
            move(North)
            return 17
    if 34 in positions:
        if ready[34] <= now:
            move(West)
            move(North)
            move(North)
            return 34
    if 98 in positions:
        if ready[98] <= now:
            move(West)
            move(South)
            move(South)
            return 98
    if 83 in positions:
        if ready[83] <= now:
            move(South)
            move(South)
            move(South)
            return 83
    if 51 in positions:
        if ready[51] <= now:
            move(North)
            move(North)
            move(North)
            return 51
    if 36 in positions:
        if ready[36] <= now:
            move(East)
            move(North)
            move(North)
            return 36
    if 100 in positions:
        if ready[100] <= now:
            move(East)
            move(South)
            move(South)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(East)
            move(South)
            return 117
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(East)
            move(North)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(East)
            move(East)
            move(East)
            return 6
    return -1

def gn_4(positions):
    if 3 in positions:
        move(West)
        return 3
    if 20 in positions:
        move(North)
        return 20
    if 116 in positions:
        move(South)
        return 116
    if 5 in positions:
        move(East)
        return 5
    if 2 in positions:
        move(West)
        move(West)
        return 2
    if 115 in positions:
        move(West)
        move(South)
        return 115
    if 19 in positions:
        move(West)
        move(North)
        return 19
    if 36 in positions:
        move(North)
        move(North)
        return 36
    if 100 in positions:
        move(South)
        move(South)
        return 100
    if 117 in positions:
        move(East)
        move(South)
        return 117
    if 21 in positions:
        move(East)
        move(North)
        return 21
    if 6 in positions:
        move(East)
        move(East)
        return 6
    if 1 in positions:
        move(West)
        move(West)
        move(West)
        return 1
    if 18 in positions:
        move(West)
        move(West)
        move(North)
        return 18
    if 114 in positions:
        move(West)
        move(West)
        move(South)
        return 114
    if 99 in positions:
        move(West)
        move(South)
        move(South)
        return 99
    if 35 in positions:
        move(West)
        move(North)
        move(North)
        return 35
    if 52 in positions:
        move(North)
        move(North)
        move(North)
        return 52
    if 84 in positions:
        move(South)
        move(South)
        move(South)
        return 84
    if 101 in positions:
        move(East)
        move(South)
        move(South)
        return 101
    if 37 in positions:
        move(East)
        move(North)
        move(North)
        return 37
    if 22 in positions:
        move(East)
        move(East)
        move(North)
        return 22
    if 118 in positions:
        move(East)
        move(East)
        move(South)
        return 118
    if 7 in positions:
        move(East)
        move(East)
        move(East)
        return 7
    return -1

def gnr_4(positions, ready, now):
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(North)
            return 20
    if 116 in positions:
        if ready[116] <= now:
            move(South)
            return 116
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            return 5
    if 2 in positions:
        if ready[2] <= now:
            move(West)
            move(West)
            return 2
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(South)
            return 115
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(North)
            return 19
    if 36 in positions:
        if ready[36] <= now:
            move(North)
            move(North)
            return 36
    if 100 in positions:
        if ready[100] <= now:
            move(South)
            move(South)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(South)
            return 117
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(North)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(East)
            move(East)
            return 6
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(West)
            move(West)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(West)
            move(West)
            move(North)
            return 18
    if 114 in positions:
        if ready[114] <= now:
            move(West)
            move(West)
            move(South)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(South)
            move(South)
            return 99
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(North)
            move(North)
            return 35
    if 52 in positions:
        if ready[52] <= now:
            move(North)
            move(North)
            move(North)
            return 52
    if 84 in positions:
        if ready[84] <= now:
            move(South)
            move(South)
            move(South)
            return 84
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(South)
            move(South)
            return 101
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(North)
            move(North)
            return 37
    if 22 in positions:
        if ready[22] <= now:
            move(East)
            move(East)
            move(North)
            return 22
    if 118 in positions:
        if ready[118] <= now:
            move(East)
            move(East)
            move(South)
            return 118
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(East)
            move(East)
            return 7
    return -1

def gn_5(positions):
    if 4 in positions:
        move(West)
        return 4
    if 117 in positions:
        move(South)
        return 117
    if 21 in positions:
        move(North)
        return 21
    if 6 in positions:
        move(East)
        return 6
    if 3 in positions:
        move(West)
        move(West)
        return 3
    if 20 in positions:
        move(West)
        move(North)
        return 20
    if 116 in positions:
        move(West)
        move(South)
        return 116
    if 101 in positions:
        move(South)
        move(South)
        return 101
    if 37 in positions:
        move(North)
        move(North)
        return 37
    if 22 in positions:
        move(East)
        move(North)
        return 22
    if 118 in positions:
        move(East)
        move(South)
        return 118
    if 7 in positions:
        move(East)
        move(East)
        return 7
    if 0 in positions:
        move(East)
        move(East)
        move(East)
        return 0
    if 2 in positions:
        move(West)
        move(West)
        move(West)
        return 2
    if 115 in positions:
        move(West)
        move(West)
        move(South)
        return 115
    if 19 in positions:
        move(West)
        move(West)
        move(North)
        return 19
    if 36 in positions:
        move(West)
        move(North)
        move(North)
        return 36
    if 100 in positions:
        move(West)
        move(South)
        move(South)
        return 100
    if 85 in positions:
        move(South)
        move(South)
        move(South)
        return 85
    if 53 in positions:
        move(North)
        move(North)
        move(North)
        return 53
    if 38 in positions:
        move(East)
        move(North)
        move(North)
        return 38
    if 102 in positions:
        move(East)
        move(South)
        move(South)
        return 102
    if 119 in positions:
        move(East)
        move(East)
        move(South)
        return 119
    if 23 in positions:
        move(East)
        move(East)
        move(North)
        return 23
    return -1

def gnr_5(positions, ready, now):
    if 4 in positions:
        if ready[4] <= now:
            move(West)
            return 4
    if 117 in positions:
        if ready[117] <= now:
            move(South)
            return 117
    if 21 in positions:
        if ready[21] <= now:
            move(North)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(East)
            return 6
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(West)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(West)
            move(North)
            return 20
    if 116 in positions:
        if ready[116] <= now:
            move(West)
            move(South)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(South)
            move(South)
            return 101
    if 37 in positions:
        if ready[37] <= now:
            move(North)
            move(North)
            return 37
    if 22 in positions:
        if ready[22] <= now:
            move(East)
            move(North)
            return 22
    if 118 in positions:
        if ready[118] <= now:
            move(East)
            move(South)
            return 118
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(East)
            return 7
    if 0 in positions:
        if ready[0] <= now:
            move(East)
            move(East)
            move(East)
            return 0
    if 2 in positions:
        if ready[2] <= now:
            move(West)
            move(West)
            move(West)
            return 2
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(West)
            move(South)
            return 115
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(West)
            move(North)
            return 19
    if 36 in positions:
        if ready[36] <= now:
            move(West)
            move(North)
            move(North)
            return 36
    if 100 in positions:
        if ready[100] <= now:
            move(West)
            move(South)
            move(South)
            return 100
    if 85 in positions:
        if ready[85] <= now:
            move(South)
            move(South)
            move(South)
            return 85
    if 53 in positions:
        if ready[53] <= now:
            move(North)
            move(North)
            move(North)
            return 53
    if 38 in positions:
        if ready[38] <= now:
            move(East)
            move(North)
            move(North)
            return 38
    if 102 in positions:
        if ready[102] <= now:
            move(East)
            move(South)
            move(South)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(East)
            move(South)
            return 119
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(East)
            move(North)
            return 23
    return -1

def gn_6(positions):
    if 5 in positions:
        move(West)
        return 5
    if 22 in positions:
        move(North)
        return 22
    if 118 in positions:
        move(South)
        return 118
    if 7 in positions:
        move(East)
        return 7
    if 0 in positions:
        move(East)
        move(East)
        return 0
    if 4 in positions:
        move(West)
        move(West)
        return 4
    if 117 in positions:
        move(West)
        move(South)
        return 117
    if 21 in positions:
        move(West)
        move(North)
        return 21
    if 38 in positions:
        move(North)
        move(North)
        return 38
    if 102 in positions:
        move(South)
        move(South)
        return 102
    if 119 in positions:
        move(East)
        move(South)
        return 119
    if 23 in positions:
        move(East)
        move(North)
        return 23
    if 16 in positions:
        move(East)
        move(East)
        move(North)
        return 16
    if 112 in positions:
        move(East)
        move(East)
        move(South)
        return 112
    if 1 in positions:
        move(East)
        move(East)
        move(East)
        return 1
    if 3 in positions:
        move(West)
        move(West)
        move(West)
        return 3
    if 20 in positions:
        move(West)
        move(West)
        move(North)
        return 20
    if 116 in positions:
        move(West)
        move(West)
        move(South)
        return 116
    if 101 in positions:
        move(West)
        move(South)
        move(South)
        return 101
    if 37 in positions:
        move(West)
        move(North)
        move(North)
        return 37
    if 54 in positions:
        move(North)
        move(North)
        move(North)
        return 54
    if 86 in positions:
        move(South)
        move(South)
        move(South)
        return 86
    if 103 in positions:
        move(East)
        move(South)
        move(South)
        return 103
    if 39 in positions:
        move(East)
        move(North)
        move(North)
        return 39
    return -1

def gnr_6(positions, ready, now):
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(North)
            return 22
    if 118 in positions:
        if ready[118] <= now:
            move(South)
            return 118
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            return 7
    if 0 in positions:
        if ready[0] <= now:
            move(East)
            move(East)
            return 0
    if 4 in positions:
        if ready[4] <= now:
            move(West)
            move(West)
            return 4
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(South)
            return 117
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(North)
            return 21
    if 38 in positions:
        if ready[38] <= now:
            move(North)
            move(North)
            return 38
    if 102 in positions:
        if ready[102] <= now:
            move(South)
            move(South)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(South)
            return 119
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(North)
            return 23
    if 16 in positions:
        if ready[16] <= now:
            move(East)
            move(East)
            move(North)
            return 16
    if 112 in positions:
        if ready[112] <= now:
            move(East)
            move(East)
            move(South)
            return 112
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(East)
            move(East)
            return 1
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(West)
            move(West)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(West)
            move(West)
            move(North)
            return 20
    if 116 in positions:
        if ready[116] <= now:
            move(West)
            move(West)
            move(South)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(South)
            move(South)
            return 101
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(North)
            move(North)
            return 37
    if 54 in positions:
        if ready[54] <= now:
            move(North)
            move(North)
            move(North)
            return 54
    if 86 in positions:
        if ready[86] <= now:
            move(South)
            move(South)
            move(South)
            return 86
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(South)
            move(South)
            return 103
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(North)
            move(North)
            return 39
    return -1

def gn_7(positions):
    if 0 in positions:
        move(East)
        return 0
    if 6 in positions:
        move(West)
        return 6
    if 119 in positions:
        move(South)
        return 119
    if 23 in positions:
        move(North)
        return 23
    if 16 in positions:
        move(East)
        move(North)
        return 16
    if 112 in positions:
        move(East)
        move(South)
        return 112
    if 1 in positions:
        move(East)
        move(East)
        return 1
    if 5 in positions:
        move(West)
        move(West)
        return 5
    if 22 in positions:
        move(West)
        move(North)
        return 22
    if 118 in positions:
        move(West)
        move(South)
        return 118
    if 103 in positions:
        move(South)
        move(South)
        return 103
    if 39 in positions:
        move(North)
        move(North)
        return 39
    if 32 in positions:
        move(East)
        move(North)
        move(North)
        return 32
    if 96 in positions:
        move(East)
        move(South)
        move(South)
        return 96
    if 113 in positions:
        move(East)
        move(East)
        move(South)
        return 113
    if 17 in positions:
        move(East)
        move(East)
        move(North)
        return 17
    if 2 in positions:
        move(East)
        move(East)
        move(East)
        return 2
    if 4 in positions:
        move(West)
        move(West)
        move(West)
        return 4
    if 117 in positions:
        move(West)
        move(West)
        move(South)
        return 117
    if 21 in positions:
        move(West)
        move(West)
        move(North)
        return 21
    if 38 in positions:
        move(West)
        move(North)
        move(North)
        return 38
    if 102 in positions:
        move(West)
        move(South)
        move(South)
        return 102
    if 87 in positions:
        move(South)
        move(South)
        move(South)
        return 87
    if 55 in positions:
        move(North)
        move(North)
        move(North)
        return 55
    return -1

def gnr_7(positions, ready, now):
    if 0 in positions:
        if ready[0] <= now:
            move(East)
            return 0
    if 6 in positions:
        if ready[6] <= now:
            move(West)
            return 6
    if 119 in positions:
        if ready[119] <= now:
            move(South)
            return 119
    if 23 in positions:
        if ready[23] <= now:
            move(North)
            return 23
    if 16 in positions:
        if ready[16] <= now:
            move(East)
            move(North)
            return 16
    if 112 in positions:
        if ready[112] <= now:
            move(East)
            move(South)
            return 112
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(East)
            return 1
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(West)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(West)
            move(North)
            return 22
    if 118 in positions:
        if ready[118] <= now:
            move(West)
            move(South)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(South)
            move(South)
            return 103
    if 39 in positions:
        if ready[39] <= now:
            move(North)
            move(North)
            return 39
    if 32 in positions:
        if ready[32] <= now:
            move(East)
            move(North)
            move(North)
            return 32
    if 96 in positions:
        if ready[96] <= now:
            move(East)
            move(South)
            move(South)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(East)
            move(South)
            return 113
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(East)
            move(North)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(East)
            move(East)
            move(East)
            return 2
    if 4 in positions:
        if ready[4] <= now:
            move(West)
            move(West)
            move(West)
            return 4
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(West)
            move(South)
            return 117
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(West)
            move(North)
            return 21
    if 38 in positions:
        if ready[38] <= now:
            move(West)
            move(North)
            move(North)
            return 38
    if 102 in positions:
        if ready[102] <= now:
            move(West)
            move(South)
            move(South)
            return 102
    if 87 in positions:
        if ready[87] <= now:
            move(South)
            move(South)
            move(South)
            return 87
    if 55 in positions:
        if ready[55] <= now:
            move(North)
            move(North)
            move(North)
            return 55
    return -1

def gn_16(positions):
    if 0 in positions:
        move(South)
        return 0
    if 32 in positions:
        move(North)
        return 32
    if 17 in positions:
        move(East)
        return 17
    if 23 in positions:
        move(West)
        return 23
    if 48 in positions:
        move(North)
        move(North)
        return 48
    if 112 in positions:
        move(South)
        move(South)
        return 112
    if 33 in positions:
        move(East)
        move(North)
        return 33
    if 1 in positions:
        move(East)
        move(South)
        return 1
    if 18 in positions:
        move(East)
        move(East)
        return 18
    if 22 in positions:
        move(West)
        move(West)
        return 22
    if 39 in positions:
        move(West)
        move(North)
        return 39
    if 7 in positions:
        move(West)
        move(South)
        return 7
    if 64 in positions:
        move(North)
        move(North)
        move(North)
        return 64
    if 96 in positions:
        move(South)
        move(South)
        move(South)
        return 96
    if 113 in positions:
        move(East)
        move(South)
        move(South)
        return 113
    if 49 in positions:
        move(East)
        move(North)
        move(North)
        return 49
    if 2 in positions:
        move(East)
        move(East)
        move(South)
        return 2
    if 34 in positions:
        move(East)
        move(East)
        move(North)
        return 34
    if 19 in positions:
        move(East)
        move(East)
        move(East)
        return 19
    if 21 in positions:
        move(West)
        move(West)
        move(West)
        return 21
    if 6 in positions:
        move(West)
        move(West)
        move(South)
        return 6
    if 38 in positions:
        move(West)
        move(West)
        move(North)
        return 38
    if 119 in positions:
        move(West)
        move(South)
        move(South)
        return 119
    if 55 in positions:
        move(West)
        move(North)
        move(North)
        return 55
    return -1

def gnr_16(positions, ready, now):
    if 0 in positions:
        if ready[0] <= now:
            move(South)
            return 0
    if 32 in positions:
        if ready[32] <= now:
            move(North)
            return 32
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            return 17
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            return 23
    if 48 in positions:
        if ready[48] <= now:
            move(North)
            move(North)
            return 48
    if 112 in positions:
        if ready[112] <= now:
            move(South)
            move(South)
            return 112
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(North)
            return 33
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(South)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(East)
            move(East)
            return 18
    if 22 in positions:
        if ready[22] <= now:
            move(West)
            move(West)
            return 22
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(North)
            return 39
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(South)
            return 7
    if 64 in positions:
        if ready[64] <= now:
            move(North)
            move(North)
            move(North)
            return 64
    if 96 in positions:
        if ready[96] <= now:
            move(South)
            move(South)
            move(South)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(South)
            move(South)
            return 113
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(North)
            move(North)
            return 49
    if 2 in positions:
        if ready[2] <= now:
            move(East)
            move(East)
            move(South)
            return 2
    if 34 in positions:
        if ready[34] <= now:
            move(East)
            move(East)
            move(North)
            return 34
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(East)
            move(East)
            return 19
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(West)
            move(West)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(West)
            move(West)
            move(South)
            return 6
    if 38 in positions:
        if ready[38] <= now:
            move(West)
            move(West)
            move(North)
            return 38
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(South)
            move(South)
            return 119
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(North)
            move(North)
            return 55
    return -1

def gn_17(positions):
    if 16 in positions:
        move(West)
        return 16
    if 33 in positions:
        move(North)
        return 33
    if 1 in positions:
        move(South)
        return 1
    if 18 in positions:
        move(East)
        return 18
    if 0 in positions:
        move(West)
        move(South)
        return 0
    if 32 in positions:
        move(West)
        move(North)
        return 32
    if 113 in positions:
        move(South)
        move(South)
        return 113
    if 49 in positions:
        move(North)
        move(North)
        return 49
    if 2 in positions:
        move(East)
        move(South)
        return 2
    if 34 in positions:
        move(East)
        move(North)
        return 34
    if 19 in positions:
        move(East)
        move(East)
        return 19
    if 23 in positions:
        move(West)
        move(West)
        return 23
    if 48 in positions:
        move(West)
        move(North)
        move(North)
        return 48
    if 112 in positions:
        move(West)
        move(South)
        move(South)
        return 112
    if 97 in positions:
        move(South)
        move(South)
        move(South)
        return 97
    if 65 in positions:
        move(North)
        move(North)
        move(North)
        return 65
    if 50 in positions:
        move(East)
        move(North)
        move(North)
        return 50
    if 114 in positions:
        move(East)
        move(South)
        move(South)
        return 114
    if 35 in positions:
        move(East)
        move(East)
        move(North)
        return 35
    if 3 in positions:
        move(East)
        move(East)
        move(South)
        return 3
    if 20 in positions:
        move(East)
        move(East)
        move(East)
        return 20
    if 22 in positions:
        move(West)
        move(West)
        move(West)
        return 22
    if 39 in positions:
        move(West)
        move(West)
        move(North)
        return 39
    if 7 in positions:
        move(West)
        move(West)
        move(South)
        return 7
    return -1

def gnr_17(positions, ready, now):
    if 16 in positions:
        if ready[16] <= now:
            move(West)
            return 16
    if 33 in positions:
        if ready[33] <= now:
            move(North)
            return 33
    if 1 in positions:
        if ready[1] <= now:
            move(South)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(East)
            return 18
    if 0 in positions:
        if ready[0] <= now:
            move(West)
            move(South)
            return 0
    if 32 in positions:
        if ready[32] <= now:
            move(West)
            move(North)
            return 32
    if 113 in positions:
        if ready[113] <= now:
            move(South)
            move(South)
            return 113
    if 49 in positions:
        if ready[49] <= now:
            move(North)
            move(North)
            return 49
    if 2 in positions:
        if ready[2] <= now:
            move(East)
            move(South)
            return 2
    if 34 in positions:
        if ready[34] <= now:
            move(East)
            move(North)
            return 34
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(East)
            return 19
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(West)
            return 23
    if 48 in positions:
        if ready[48] <= now:
            move(West)
            move(North)
            move(North)
            return 48
    if 112 in positions:
        if ready[112] <= now:
            move(West)
            move(South)
            move(South)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(South)
            move(South)
            move(South)
            return 97
    if 65 in positions:
        if ready[65] <= now:
            move(North)
            move(North)
            move(North)
            return 65
    if 50 in positions:
        if ready[50] <= now:
            move(East)
            move(North)
            move(North)
            return 50
    if 114 in positions:
        if ready[114] <= now:
            move(East)
            move(South)
            move(South)
            return 114
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(East)
            move(North)
            return 35
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(East)
            move(South)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(East)
            move(East)
            move(East)
            return 20
    if 22 in positions:
        if ready[22] <= now:
            move(West)
            move(West)
            move(West)
            return 22
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(West)
            move(North)
            return 39
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(West)
            move(South)
            return 7
    return -1

def gn_18(positions):
    if 17 in positions:
        move(West)
        return 17
    if 2 in positions:
        move(South)
        return 2
    if 34 in positions:
        move(North)
        return 34
    if 19 in positions:
        move(East)
        return 19
    if 16 in positions:
        move(West)
        move(West)
        return 16
    if 33 in positions:
        move(West)
        move(North)
        return 33
    if 1 in positions:
        move(West)
        move(South)
        return 1
    if 50 in positions:
        move(North)
        move(North)
        return 50
    if 114 in positions:
        move(South)
        move(South)
        return 114
    if 35 in positions:
        move(East)
        move(North)
        return 35
    if 3 in positions:
        move(East)
        move(South)
        return 3
    if 20 in positions:
        move(East)
        move(East)
        return 20
    if 0 in positions:
        move(West)
        move(West)
        move(South)
        return 0
    if 32 in positions:
        move(West)
        move(West)
        move(North)
        return 32
    if 113 in positions:
        move(West)
        move(South)
        move(South)
        return 113
    if 49 in positions:
        move(West)
        move(North)
        move(North)
        return 49
    if 66 in positions:
        move(North)
        move(North)
        move(North)
        return 66
    if 98 in positions:
        move(South)
        move(South)
        move(South)
        return 98
    if 115 in positions:
        move(East)
        move(South)
        move(South)
        return 115
    if 51 in positions:
        move(East)
        move(North)
        move(North)
        return 51
    if 4 in positions:
        move(East)
        move(East)
        move(South)
        return 4
    if 36 in positions:
        move(East)
        move(East)
        move(North)
        return 36
    if 21 in positions:
        move(East)
        move(East)
        move(East)
        return 21
    if 23 in positions:
        move(West)
        move(West)
        move(West)
        return 23
    return -1

def gnr_18(positions, ready, now):
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(South)
            return 2
    if 34 in positions:
        if ready[34] <= now:
            move(North)
            return 34
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            return 19
    if 16 in positions:
        if ready[16] <= now:
            move(West)
            move(West)
            return 16
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(North)
            return 33
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(South)
            return 1
    if 50 in positions:
        if ready[50] <= now:
            move(North)
            move(North)
            return 50
    if 114 in positions:
        if ready[114] <= now:
            move(South)
            move(South)
            return 114
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(North)
            return 35
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(South)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(East)
            move(East)
            return 20
    if 0 in positions:
        if ready[0] <= now:
            move(West)
            move(West)
            move(South)
            return 0
    if 32 in positions:
        if ready[32] <= now:
            move(West)
            move(West)
            move(North)
            return 32
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(South)
            move(South)
            return 113
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(North)
            move(North)
            return 49
    if 66 in positions:
        if ready[66] <= now:
            move(North)
            move(North)
            move(North)
            return 66
    if 98 in positions:
        if ready[98] <= now:
            move(South)
            move(South)
            move(South)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(South)
            move(South)
            return 115
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(North)
            move(North)
            return 51
    if 4 in positions:
        if ready[4] <= now:
            move(East)
            move(East)
            move(South)
            return 4
    if 36 in positions:
        if ready[36] <= now:
            move(East)
            move(East)
            move(North)
            return 36
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(East)
            move(East)
            return 21
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(West)
            move(West)
            return 23
    return -1

def gn_19(positions):
    if 18 in positions:
        move(West)
        return 18
    if 35 in positions:
        move(North)
        return 35
    if 3 in positions:
        move(South)
        return 3
    if 20 in positions:
        move(East)
        return 20
    if 17 in positions:
        move(West)
        move(West)
        return 17
    if 2 in positions:
        move(West)
        move(South)
        return 2
    if 34 in positions:
        move(West)
        move(North)
        return 34
    if 115 in positions:
        move(South)
        move(South)
        return 115
    if 51 in positions:
        move(North)
        move(North)
        return 51
    if 4 in positions:
        move(East)
        move(South)
        return 4
    if 36 in positions:
        move(East)
        move(North)
        return 36
    if 21 in positions:
        move(East)
        move(East)
        return 21
    if 16 in positions:
        move(West)
        move(West)
        move(West)
        return 16
    if 33 in positions:
        move(West)
        move(West)
        move(North)
        return 33
    if 1 in positions:
        move(West)
        move(West)
        move(South)
        return 1
    if 50 in positions:
        move(West)
        move(North)
        move(North)
        return 50
    if 114 in positions:
        move(West)
        move(South)
        move(South)
        return 114
    if 99 in positions:
        move(South)
        move(South)
        move(South)
        return 99
    if 67 in positions:
        move(North)
        move(North)
        move(North)
        return 67
    if 52 in positions:
        move(East)
        move(North)
        move(North)
        return 52
    if 116 in positions:
        move(East)
        move(South)
        move(South)
        return 116
    if 37 in positions:
        move(East)
        move(East)
        move(North)
        return 37
    if 5 in positions:
        move(East)
        move(East)
        move(South)
        return 5
    if 22 in positions:
        move(East)
        move(East)
        move(East)
        return 22
    return -1

def gnr_19(positions, ready, now):
    if 18 in positions:
        if ready[18] <= now:
            move(West)
            return 18
    if 35 in positions:
        if ready[35] <= now:
            move(North)
            return 35
    if 3 in positions:
        if ready[3] <= now:
            move(South)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(East)
            return 20
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(West)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(West)
            move(South)
            return 2
    if 34 in positions:
        if ready[34] <= now:
            move(West)
            move(North)
            return 34
    if 115 in positions:
        if ready[115] <= now:
            move(South)
            move(South)
            return 115
    if 51 in positions:
        if ready[51] <= now:
            move(North)
            move(North)
            return 51
    if 4 in positions:
        if ready[4] <= now:
            move(East)
            move(South)
            return 4
    if 36 in positions:
        if ready[36] <= now:
            move(East)
            move(North)
            return 36
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(East)
            return 21
    if 16 in positions:
        if ready[16] <= now:
            move(West)
            move(West)
            move(West)
            return 16
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(West)
            move(North)
            return 33
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(West)
            move(South)
            return 1
    if 50 in positions:
        if ready[50] <= now:
            move(West)
            move(North)
            move(North)
            return 50
    if 114 in positions:
        if ready[114] <= now:
            move(West)
            move(South)
            move(South)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(South)
            move(South)
            move(South)
            return 99
    if 67 in positions:
        if ready[67] <= now:
            move(North)
            move(North)
            move(North)
            return 67
    if 52 in positions:
        if ready[52] <= now:
            move(East)
            move(North)
            move(North)
            return 52
    if 116 in positions:
        if ready[116] <= now:
            move(East)
            move(South)
            move(South)
            return 116
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(East)
            move(North)
            return 37
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(East)
            move(South)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(East)
            move(East)
            move(East)
            return 22
    return -1

def gn_20(positions):
    if 19 in positions:
        move(West)
        return 19
    if 4 in positions:
        move(South)
        return 4
    if 36 in positions:
        move(North)
        return 36
    if 21 in positions:
        move(East)
        return 21
    if 18 in positions:
        move(West)
        move(West)
        return 18
    if 35 in positions:
        move(West)
        move(North)
        return 35
    if 3 in positions:
        move(West)
        move(South)
        return 3
    if 52 in positions:
        move(North)
        move(North)
        return 52
    if 116 in positions:
        move(South)
        move(South)
        return 116
    if 37 in positions:
        move(East)
        move(North)
        return 37
    if 5 in positions:
        move(East)
        move(South)
        return 5
    if 22 in positions:
        move(East)
        move(East)
        return 22
    if 17 in positions:
        move(West)
        move(West)
        move(West)
        return 17
    if 2 in positions:
        move(West)
        move(West)
        move(South)
        return 2
    if 34 in positions:
        move(West)
        move(West)
        move(North)
        return 34
    if 115 in positions:
        move(West)
        move(South)
        move(South)
        return 115
    if 51 in positions:
        move(West)
        move(North)
        move(North)
        return 51
    if 68 in positions:
        move(North)
        move(North)
        move(North)
        return 68
    if 100 in positions:
        move(South)
        move(South)
        move(South)
        return 100
    if 117 in positions:
        move(East)
        move(South)
        move(South)
        return 117
    if 53 in positions:
        move(East)
        move(North)
        move(North)
        return 53
    if 6 in positions:
        move(East)
        move(East)
        move(South)
        return 6
    if 38 in positions:
        move(East)
        move(East)
        move(North)
        return 38
    if 23 in positions:
        move(East)
        move(East)
        move(East)
        return 23
    return -1

def gnr_20(positions, ready, now):
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(South)
            return 4
    if 36 in positions:
        if ready[36] <= now:
            move(North)
            return 36
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            return 21
    if 18 in positions:
        if ready[18] <= now:
            move(West)
            move(West)
            return 18
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(North)
            return 35
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(South)
            return 3
    if 52 in positions:
        if ready[52] <= now:
            move(North)
            move(North)
            return 52
    if 116 in positions:
        if ready[116] <= now:
            move(South)
            move(South)
            return 116
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(North)
            return 37
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(South)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(East)
            move(East)
            return 22
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(West)
            move(West)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(West)
            move(West)
            move(South)
            return 2
    if 34 in positions:
        if ready[34] <= now:
            move(West)
            move(West)
            move(North)
            return 34
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(South)
            move(South)
            return 115
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(North)
            move(North)
            return 51
    if 68 in positions:
        if ready[68] <= now:
            move(North)
            move(North)
            move(North)
            return 68
    if 100 in positions:
        if ready[100] <= now:
            move(South)
            move(South)
            move(South)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(South)
            move(South)
            return 117
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(North)
            move(North)
            return 53
    if 6 in positions:
        if ready[6] <= now:
            move(East)
            move(East)
            move(South)
            return 6
    if 38 in positions:
        if ready[38] <= now:
            move(East)
            move(East)
            move(North)
            return 38
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(East)
            move(East)
            return 23
    return -1

def gn_21(positions):
    if 20 in positions:
        move(West)
        return 20
    if 37 in positions:
        move(North)
        return 37
    if 5 in positions:
        move(South)
        return 5
    if 22 in positions:
        move(East)
        return 22
    if 19 in positions:
        move(West)
        move(West)
        return 19
    if 4 in positions:
        move(West)
        move(South)
        return 4
    if 36 in positions:
        move(West)
        move(North)
        return 36
    if 117 in positions:
        move(South)
        move(South)
        return 117
    if 53 in positions:
        move(North)
        move(North)
        return 53
    if 6 in positions:
        move(East)
        move(South)
        return 6
    if 38 in positions:
        move(East)
        move(North)
        return 38
    if 23 in positions:
        move(East)
        move(East)
        return 23
    if 16 in positions:
        move(East)
        move(East)
        move(East)
        return 16
    if 18 in positions:
        move(West)
        move(West)
        move(West)
        return 18
    if 35 in positions:
        move(West)
        move(West)
        move(North)
        return 35
    if 3 in positions:
        move(West)
        move(West)
        move(South)
        return 3
    if 52 in positions:
        move(West)
        move(North)
        move(North)
        return 52
    if 116 in positions:
        move(West)
        move(South)
        move(South)
        return 116
    if 101 in positions:
        move(South)
        move(South)
        move(South)
        return 101
    if 69 in positions:
        move(North)
        move(North)
        move(North)
        return 69
    if 54 in positions:
        move(East)
        move(North)
        move(North)
        return 54
    if 118 in positions:
        move(East)
        move(South)
        move(South)
        return 118
    if 39 in positions:
        move(East)
        move(East)
        move(North)
        return 39
    if 7 in positions:
        move(East)
        move(East)
        move(South)
        return 7
    return -1

def gnr_21(positions, ready, now):
    if 20 in positions:
        if ready[20] <= now:
            move(West)
            return 20
    if 37 in positions:
        if ready[37] <= now:
            move(North)
            return 37
    if 5 in positions:
        if ready[5] <= now:
            move(South)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(East)
            return 22
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(West)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(West)
            move(South)
            return 4
    if 36 in positions:
        if ready[36] <= now:
            move(West)
            move(North)
            return 36
    if 117 in positions:
        if ready[117] <= now:
            move(South)
            move(South)
            return 117
    if 53 in positions:
        if ready[53] <= now:
            move(North)
            move(North)
            return 53
    if 6 in positions:
        if ready[6] <= now:
            move(East)
            move(South)
            return 6
    if 38 in positions:
        if ready[38] <= now:
            move(East)
            move(North)
            return 38
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(East)
            return 23
    if 16 in positions:
        if ready[16] <= now:
            move(East)
            move(East)
            move(East)
            return 16
    if 18 in positions:
        if ready[18] <= now:
            move(West)
            move(West)
            move(West)
            return 18
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(West)
            move(North)
            return 35
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(West)
            move(South)
            return 3
    if 52 in positions:
        if ready[52] <= now:
            move(West)
            move(North)
            move(North)
            return 52
    if 116 in positions:
        if ready[116] <= now:
            move(West)
            move(South)
            move(South)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(South)
            move(South)
            move(South)
            return 101
    if 69 in positions:
        if ready[69] <= now:
            move(North)
            move(North)
            move(North)
            return 69
    if 54 in positions:
        if ready[54] <= now:
            move(East)
            move(North)
            move(North)
            return 54
    if 118 in positions:
        if ready[118] <= now:
            move(East)
            move(South)
            move(South)
            return 118
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(East)
            move(North)
            return 39
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(East)
            move(South)
            return 7
    return -1

def gn_22(positions):
    if 21 in positions:
        move(West)
        return 21
    if 6 in positions:
        move(South)
        return 6
    if 38 in positions:
        move(North)
        return 38
    if 23 in positions:
        move(East)
        return 23
    if 16 in positions:
        move(East)
        move(East)
        return 16
    if 20 in positions:
        move(West)
        move(West)
        return 20
    if 37 in positions:
        move(West)
        move(North)
        return 37
    if 5 in positions:
        move(West)
        move(South)
        return 5
    if 54 in positions:
        move(North)
        move(North)
        return 54
    if 118 in positions:
        move(South)
        move(South)
        return 118
    if 39 in positions:
        move(East)
        move(North)
        return 39
    if 7 in positions:
        move(East)
        move(South)
        return 7
    if 0 in positions:
        move(East)
        move(East)
        move(South)
        return 0
    if 32 in positions:
        move(East)
        move(East)
        move(North)
        return 32
    if 17 in positions:
        move(East)
        move(East)
        move(East)
        return 17
    if 19 in positions:
        move(West)
        move(West)
        move(West)
        return 19
    if 4 in positions:
        move(West)
        move(West)
        move(South)
        return 4
    if 36 in positions:
        move(West)
        move(West)
        move(North)
        return 36
    if 117 in positions:
        move(West)
        move(South)
        move(South)
        return 117
    if 53 in positions:
        move(West)
        move(North)
        move(North)
        return 53
    if 70 in positions:
        move(North)
        move(North)
        move(North)
        return 70
    if 102 in positions:
        move(South)
        move(South)
        move(South)
        return 102
    if 119 in positions:
        move(East)
        move(South)
        move(South)
        return 119
    if 55 in positions:
        move(East)
        move(North)
        move(North)
        return 55
    return -1

def gnr_22(positions, ready, now):
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(South)
            return 6
    if 38 in positions:
        if ready[38] <= now:
            move(North)
            return 38
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            return 23
    if 16 in positions:
        if ready[16] <= now:
            move(East)
            move(East)
            return 16
    if 20 in positions:
        if ready[20] <= now:
            move(West)
            move(West)
            return 20
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(North)
            return 37
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(South)
            return 5
    if 54 in positions:
        if ready[54] <= now:
            move(North)
            move(North)
            return 54
    if 118 in positions:
        if ready[118] <= now:
            move(South)
            move(South)
            return 118
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(North)
            return 39
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(South)
            return 7
    if 0 in positions:
        if ready[0] <= now:
            move(East)
            move(East)
            move(South)
            return 0
    if 32 in positions:
        if ready[32] <= now:
            move(East)
            move(East)
            move(North)
            return 32
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(East)
            move(East)
            return 17
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(West)
            move(West)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(West)
            move(West)
            move(South)
            return 4
    if 36 in positions:
        if ready[36] <= now:
            move(West)
            move(West)
            move(North)
            return 36
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(South)
            move(South)
            return 117
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(North)
            move(North)
            return 53
    if 70 in positions:
        if ready[70] <= now:
            move(North)
            move(North)
            move(North)
            return 70
    if 102 in positions:
        if ready[102] <= now:
            move(South)
            move(South)
            move(South)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(South)
            move(South)
            return 119
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(North)
            move(North)
            return 55
    return -1

def gn_23(positions):
    if 16 in positions:
        move(East)
        return 16
    if 22 in positions:
        move(West)
        return 22
    if 39 in positions:
        move(North)
        return 39
    if 7 in positions:
        move(South)
        return 7
    if 0 in positions:
        move(East)
        move(South)
        return 0
    if 32 in positions:
        move(East)
        move(North)
        return 32
    if 17 in positions:
        move(East)
        move(East)
        return 17
    if 21 in positions:
        move(West)
        move(West)
        return 21
    if 6 in positions:
        move(West)
        move(South)
        return 6
    if 38 in positions:
        move(West)
        move(North)
        return 38
    if 119 in positions:
        move(South)
        move(South)
        return 119
    if 55 in positions:
        move(North)
        move(North)
        return 55
    if 48 in positions:
        move(East)
        move(North)
        move(North)
        return 48
    if 112 in positions:
        move(East)
        move(South)
        move(South)
        return 112
    if 33 in positions:
        move(East)
        move(East)
        move(North)
        return 33
    if 1 in positions:
        move(East)
        move(East)
        move(South)
        return 1
    if 18 in positions:
        move(East)
        move(East)
        move(East)
        return 18
    if 20 in positions:
        move(West)
        move(West)
        move(West)
        return 20
    if 37 in positions:
        move(West)
        move(West)
        move(North)
        return 37
    if 5 in positions:
        move(West)
        move(West)
        move(South)
        return 5
    if 54 in positions:
        move(West)
        move(North)
        move(North)
        return 54
    if 118 in positions:
        move(West)
        move(South)
        move(South)
        return 118
    if 103 in positions:
        move(South)
        move(South)
        move(South)
        return 103
    if 71 in positions:
        move(North)
        move(North)
        move(North)
        return 71
    return -1

def gnr_23(positions, ready, now):
    if 16 in positions:
        if ready[16] <= now:
            move(East)
            return 16
    if 22 in positions:
        if ready[22] <= now:
            move(West)
            return 22
    if 39 in positions:
        if ready[39] <= now:
            move(North)
            return 39
    if 7 in positions:
        if ready[7] <= now:
            move(South)
            return 7
    if 0 in positions:
        if ready[0] <= now:
            move(East)
            move(South)
            return 0
    if 32 in positions:
        if ready[32] <= now:
            move(East)
            move(North)
            return 32
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(East)
            return 17
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(West)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(West)
            move(South)
            return 6
    if 38 in positions:
        if ready[38] <= now:
            move(West)
            move(North)
            return 38
    if 119 in positions:
        if ready[119] <= now:
            move(South)
            move(South)
            return 119
    if 55 in positions:
        if ready[55] <= now:
            move(North)
            move(North)
            return 55
    if 48 in positions:
        if ready[48] <= now:
            move(East)
            move(North)
            move(North)
            return 48
    if 112 in positions:
        if ready[112] <= now:
            move(East)
            move(South)
            move(South)
            return 112
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(East)
            move(North)
            return 33
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(East)
            move(South)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(East)
            move(East)
            move(East)
            return 18
    if 20 in positions:
        if ready[20] <= now:
            move(West)
            move(West)
            move(West)
            return 20
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(West)
            move(North)
            return 37
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(West)
            move(South)
            return 5
    if 54 in positions:
        if ready[54] <= now:
            move(West)
            move(North)
            move(North)
            return 54
    if 118 in positions:
        if ready[118] <= now:
            move(West)
            move(South)
            move(South)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(South)
            move(South)
            move(South)
            return 103
    if 71 in positions:
        if ready[71] <= now:
            move(North)
            move(North)
            move(North)
            return 71
    return -1

def gn_32(positions):
    if 16 in positions:
        move(South)
        return 16
    if 48 in positions:
        move(North)
        return 48
    if 33 in positions:
        move(East)
        return 33
    if 39 in positions:
        move(West)
        return 39
    if 0 in positions:
        move(South)
        move(South)
        return 0
    if 64 in positions:
        move(North)
        move(North)
        return 64
    if 49 in positions:
        move(East)
        move(North)
        return 49
    if 17 in positions:
        move(East)
        move(South)
        return 17
    if 34 in positions:
        move(East)
        move(East)
        return 34
    if 38 in positions:
        move(West)
        move(West)
        return 38
    if 55 in positions:
        move(West)
        move(North)
        return 55
    if 23 in positions:
        move(West)
        move(South)
        return 23
    if 80 in positions:
        move(North)
        move(North)
        move(North)
        return 80
    if 112 in positions:
        move(South)
        move(South)
        move(South)
        return 112
    if 65 in positions:
        move(East)
        move(North)
        move(North)
        return 65
    if 1 in positions:
        move(East)
        move(South)
        move(South)
        return 1
    if 18 in positions:
        move(East)
        move(East)
        move(South)
        return 18
    if 50 in positions:
        move(East)
        move(East)
        move(North)
        return 50
    if 35 in positions:
        move(East)
        move(East)
        move(East)
        return 35
    if 37 in positions:
        move(West)
        move(West)
        move(West)
        return 37
    if 22 in positions:
        move(West)
        move(West)
        move(South)
        return 22
    if 54 in positions:
        move(West)
        move(West)
        move(North)
        return 54
    if 71 in positions:
        move(West)
        move(North)
        move(North)
        return 71
    if 7 in positions:
        move(West)
        move(South)
        move(South)
        return 7
    return -1

def gnr_32(positions, ready, now):
    if 16 in positions:
        if ready[16] <= now:
            move(South)
            return 16
    if 48 in positions:
        if ready[48] <= now:
            move(North)
            return 48
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            return 33
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            return 39
    if 0 in positions:
        if ready[0] <= now:
            move(South)
            move(South)
            return 0
    if 64 in positions:
        if ready[64] <= now:
            move(North)
            move(North)
            return 64
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(North)
            return 49
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(South)
            return 17
    if 34 in positions:
        if ready[34] <= now:
            move(East)
            move(East)
            return 34
    if 38 in positions:
        if ready[38] <= now:
            move(West)
            move(West)
            return 38
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(North)
            return 55
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(South)
            return 23
    if 80 in positions:
        if ready[80] <= now:
            move(North)
            move(North)
            move(North)
            return 80
    if 112 in positions:
        if ready[112] <= now:
            move(South)
            move(South)
            move(South)
            return 112
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(North)
            move(North)
            return 65
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(South)
            move(South)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(East)
            move(East)
            move(South)
            return 18
    if 50 in positions:
        if ready[50] <= now:
            move(East)
            move(East)
            move(North)
            return 50
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(East)
            move(East)
            return 35
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(West)
            move(West)
            return 37
    if 22 in positions:
        if ready[22] <= now:
            move(West)
            move(West)
            move(South)
            return 22
    if 54 in positions:
        if ready[54] <= now:
            move(West)
            move(West)
            move(North)
            return 54
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(North)
            move(North)
            return 71
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(South)
            move(South)
            return 7
    return -1

def gn_33(positions):
    if 32 in positions:
        move(West)
        return 32
    if 49 in positions:
        move(North)
        return 49
    if 17 in positions:
        move(South)
        return 17
    if 34 in positions:
        move(East)
        return 34
    if 16 in positions:
        move(West)
        move(South)
        return 16
    if 48 in positions:
        move(West)
        move(North)
        return 48
    if 65 in positions:
        move(North)
        move(North)
        return 65
    if 1 in positions:
        move(South)
        move(South)
        return 1
    if 18 in positions:
        move(East)
        move(South)
        return 18
    if 50 in positions:
        move(East)
        move(North)
        return 50
    if 35 in positions:
        move(East)
        move(East)
        return 35
    if 39 in positions:
        move(West)
        move(West)
        return 39
    if 0 in positions:
        move(West)
        move(South)
        move(South)
        return 0
    if 64 in positions:
        move(West)
        move(North)
        move(North)
        return 64
    if 113 in positions:
        move(South)
        move(South)
        move(South)
        return 113
    if 81 in positions:
        move(North)
        move(North)
        move(North)
        return 81
    if 2 in positions:
        move(East)
        move(South)
        move(South)
        return 2
    if 66 in positions:
        move(East)
        move(North)
        move(North)
        return 66
    if 51 in positions:
        move(East)
        move(East)
        move(North)
        return 51
    if 19 in positions:
        move(East)
        move(East)
        move(South)
        return 19
    if 36 in positions:
        move(East)
        move(East)
        move(East)
        return 36
    if 38 in positions:
        move(West)
        move(West)
        move(West)
        return 38
    if 55 in positions:
        move(West)
        move(West)
        move(North)
        return 55
    if 23 in positions:
        move(West)
        move(West)
        move(South)
        return 23
    return -1

def gnr_33(positions, ready, now):
    if 32 in positions:
        if ready[32] <= now:
            move(West)
            return 32
    if 49 in positions:
        if ready[49] <= now:
            move(North)
            return 49
    if 17 in positions:
        if ready[17] <= now:
            move(South)
            return 17
    if 34 in positions:
        if ready[34] <= now:
            move(East)
            return 34
    if 16 in positions:
        if ready[16] <= now:
            move(West)
            move(South)
            return 16
    if 48 in positions:
        if ready[48] <= now:
            move(West)
            move(North)
            return 48
    if 65 in positions:
        if ready[65] <= now:
            move(North)
            move(North)
            return 65
    if 1 in positions:
        if ready[1] <= now:
            move(South)
            move(South)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(East)
            move(South)
            return 18
    if 50 in positions:
        if ready[50] <= now:
            move(East)
            move(North)
            return 50
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(East)
            return 35
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(West)
            return 39
    if 0 in positions:
        if ready[0] <= now:
            move(West)
            move(South)
            move(South)
            return 0
    if 64 in positions:
        if ready[64] <= now:
            move(West)
            move(North)
            move(North)
            return 64
    if 113 in positions:
        if ready[113] <= now:
            move(South)
            move(South)
            move(South)
            return 113
    if 81 in positions:
        if ready[81] <= now:
            move(North)
            move(North)
            move(North)
            return 81
    if 2 in positions:
        if ready[2] <= now:
            move(East)
            move(South)
            move(South)
            return 2
    if 66 in positions:
        if ready[66] <= now:
            move(East)
            move(North)
            move(North)
            return 66
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(East)
            move(North)
            return 51
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(East)
            move(South)
            return 19
    if 36 in positions:
        if ready[36] <= now:
            move(East)
            move(East)
            move(East)
            return 36
    if 38 in positions:
        if ready[38] <= now:
            move(West)
            move(West)
            move(West)
            return 38
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(West)
            move(North)
            return 55
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(West)
            move(South)
            return 23
    return -1

def gn_34(positions):
    if 33 in positions:
        move(West)
        return 33
    if 18 in positions:
        move(South)
        return 18
    if 50 in positions:
        move(North)
        return 50
    if 35 in positions:
        move(East)
        return 35
    if 32 in positions:
        move(West)
        move(West)
        return 32
    if 49 in positions:
        move(West)
        move(North)
        return 49
    if 17 in positions:
        move(West)
        move(South)
        return 17
    if 2 in positions:
        move(South)
        move(South)
        return 2
    if 66 in positions:
        move(North)
        move(North)
        return 66
    if 51 in positions:
        move(East)
        move(North)
        return 51
    if 19 in positions:
        move(East)
        move(South)
        return 19
    if 36 in positions:
        move(East)
        move(East)
        return 36
    if 16 in positions:
        move(West)
        move(West)
        move(South)
        return 16
    if 48 in positions:
        move(West)
        move(West)
        move(North)
        return 48
    if 65 in positions:
        move(West)
        move(North)
        move(North)
        return 65
    if 1 in positions:
        move(West)
        move(South)
        move(South)
        return 1
    if 82 in positions:
        move(North)
        move(North)
        move(North)
        return 82
    if 114 in positions:
        move(South)
        move(South)
        move(South)
        return 114
    if 67 in positions:
        move(East)
        move(North)
        move(North)
        return 67
    if 3 in positions:
        move(East)
        move(South)
        move(South)
        return 3
    if 20 in positions:
        move(East)
        move(East)
        move(South)
        return 20
    if 52 in positions:
        move(East)
        move(East)
        move(North)
        return 52
    if 37 in positions:
        move(East)
        move(East)
        move(East)
        return 37
    if 39 in positions:
        move(West)
        move(West)
        move(West)
        return 39
    return -1

def gnr_34(positions, ready, now):
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            return 33
    if 18 in positions:
        if ready[18] <= now:
            move(South)
            return 18
    if 50 in positions:
        if ready[50] <= now:
            move(North)
            return 50
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            return 35
    if 32 in positions:
        if ready[32] <= now:
            move(West)
            move(West)
            return 32
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(North)
            return 49
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(South)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(South)
            move(South)
            return 2
    if 66 in positions:
        if ready[66] <= now:
            move(North)
            move(North)
            return 66
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(North)
            return 51
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(South)
            return 19
    if 36 in positions:
        if ready[36] <= now:
            move(East)
            move(East)
            return 36
    if 16 in positions:
        if ready[16] <= now:
            move(West)
            move(West)
            move(South)
            return 16
    if 48 in positions:
        if ready[48] <= now:
            move(West)
            move(West)
            move(North)
            return 48
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(North)
            move(North)
            return 65
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(South)
            move(South)
            return 1
    if 82 in positions:
        if ready[82] <= now:
            move(North)
            move(North)
            move(North)
            return 82
    if 114 in positions:
        if ready[114] <= now:
            move(South)
            move(South)
            move(South)
            return 114
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(North)
            move(North)
            return 67
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(South)
            move(South)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(East)
            move(East)
            move(South)
            return 20
    if 52 in positions:
        if ready[52] <= now:
            move(East)
            move(East)
            move(North)
            return 52
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(East)
            move(East)
            return 37
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(West)
            move(West)
            return 39
    return -1

def gn_35(positions):
    if 34 in positions:
        move(West)
        return 34
    if 51 in positions:
        move(North)
        return 51
    if 19 in positions:
        move(South)
        return 19
    if 36 in positions:
        move(East)
        return 36
    if 33 in positions:
        move(West)
        move(West)
        return 33
    if 18 in positions:
        move(West)
        move(South)
        return 18
    if 50 in positions:
        move(West)
        move(North)
        return 50
    if 67 in positions:
        move(North)
        move(North)
        return 67
    if 3 in positions:
        move(South)
        move(South)
        return 3
    if 20 in positions:
        move(East)
        move(South)
        return 20
    if 52 in positions:
        move(East)
        move(North)
        return 52
    if 37 in positions:
        move(East)
        move(East)
        return 37
    if 32 in positions:
        move(West)
        move(West)
        move(West)
        return 32
    if 49 in positions:
        move(West)
        move(West)
        move(North)
        return 49
    if 17 in positions:
        move(West)
        move(West)
        move(South)
        return 17
    if 2 in positions:
        move(West)
        move(South)
        move(South)
        return 2
    if 66 in positions:
        move(West)
        move(North)
        move(North)
        return 66
    if 115 in positions:
        move(South)
        move(South)
        move(South)
        return 115
    if 83 in positions:
        move(North)
        move(North)
        move(North)
        return 83
    if 4 in positions:
        move(East)
        move(South)
        move(South)
        return 4
    if 68 in positions:
        move(East)
        move(North)
        move(North)
        return 68
    if 53 in positions:
        move(East)
        move(East)
        move(North)
        return 53
    if 21 in positions:
        move(East)
        move(East)
        move(South)
        return 21
    if 38 in positions:
        move(East)
        move(East)
        move(East)
        return 38
    return -1

def gnr_35(positions, ready, now):
    if 34 in positions:
        if ready[34] <= now:
            move(West)
            return 34
    if 51 in positions:
        if ready[51] <= now:
            move(North)
            return 51
    if 19 in positions:
        if ready[19] <= now:
            move(South)
            return 19
    if 36 in positions:
        if ready[36] <= now:
            move(East)
            return 36
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(West)
            return 33
    if 18 in positions:
        if ready[18] <= now:
            move(West)
            move(South)
            return 18
    if 50 in positions:
        if ready[50] <= now:
            move(West)
            move(North)
            return 50
    if 67 in positions:
        if ready[67] <= now:
            move(North)
            move(North)
            return 67
    if 3 in positions:
        if ready[3] <= now:
            move(South)
            move(South)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(East)
            move(South)
            return 20
    if 52 in positions:
        if ready[52] <= now:
            move(East)
            move(North)
            return 52
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(East)
            return 37
    if 32 in positions:
        if ready[32] <= now:
            move(West)
            move(West)
            move(West)
            return 32
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(West)
            move(North)
            return 49
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(West)
            move(South)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(West)
            move(South)
            move(South)
            return 2
    if 66 in positions:
        if ready[66] <= now:
            move(West)
            move(North)
            move(North)
            return 66
    if 115 in positions:
        if ready[115] <= now:
            move(South)
            move(South)
            move(South)
            return 115
    if 83 in positions:
        if ready[83] <= now:
            move(North)
            move(North)
            move(North)
            return 83
    if 4 in positions:
        if ready[4] <= now:
            move(East)
            move(South)
            move(South)
            return 4
    if 68 in positions:
        if ready[68] <= now:
            move(East)
            move(North)
            move(North)
            return 68
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(East)
            move(North)
            return 53
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(East)
            move(South)
            return 21
    if 38 in positions:
        if ready[38] <= now:
            move(East)
            move(East)
            move(East)
            return 38
    return -1

def gn_36(positions):
    if 35 in positions:
        move(West)
        return 35
    if 20 in positions:
        move(South)
        return 20
    if 52 in positions:
        move(North)
        return 52
    if 37 in positions:
        move(East)
        return 37
    if 34 in positions:
        move(West)
        move(West)
        return 34
    if 51 in positions:
        move(West)
        move(North)
        return 51
    if 19 in positions:
        move(West)
        move(South)
        return 19
    if 4 in positions:
        move(South)
        move(South)
        return 4
    if 68 in positions:
        move(North)
        move(North)
        return 68
    if 53 in positions:
        move(East)
        move(North)
        return 53
    if 21 in positions:
        move(East)
        move(South)
        return 21
    if 38 in positions:
        move(East)
        move(East)
        return 38
    if 33 in positions:
        move(West)
        move(West)
        move(West)
        return 33
    if 18 in positions:
        move(West)
        move(West)
        move(South)
        return 18
    if 50 in positions:
        move(West)
        move(West)
        move(North)
        return 50
    if 67 in positions:
        move(West)
        move(North)
        move(North)
        return 67
    if 3 in positions:
        move(West)
        move(South)
        move(South)
        return 3
    if 84 in positions:
        move(North)
        move(North)
        move(North)
        return 84
    if 116 in positions:
        move(South)
        move(South)
        move(South)
        return 116
    if 69 in positions:
        move(East)
        move(North)
        move(North)
        return 69
    if 5 in positions:
        move(East)
        move(South)
        move(South)
        return 5
    if 22 in positions:
        move(East)
        move(East)
        move(South)
        return 22
    if 54 in positions:
        move(East)
        move(East)
        move(North)
        return 54
    if 39 in positions:
        move(East)
        move(East)
        move(East)
        return 39
    return -1

def gnr_36(positions, ready, now):
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            return 35
    if 20 in positions:
        if ready[20] <= now:
            move(South)
            return 20
    if 52 in positions:
        if ready[52] <= now:
            move(North)
            return 52
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            return 37
    if 34 in positions:
        if ready[34] <= now:
            move(West)
            move(West)
            return 34
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(North)
            return 51
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(South)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(South)
            move(South)
            return 4
    if 68 in positions:
        if ready[68] <= now:
            move(North)
            move(North)
            return 68
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(North)
            return 53
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(South)
            return 21
    if 38 in positions:
        if ready[38] <= now:
            move(East)
            move(East)
            return 38
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(West)
            move(West)
            return 33
    if 18 in positions:
        if ready[18] <= now:
            move(West)
            move(West)
            move(South)
            return 18
    if 50 in positions:
        if ready[50] <= now:
            move(West)
            move(West)
            move(North)
            return 50
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(North)
            move(North)
            return 67
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(South)
            move(South)
            return 3
    if 84 in positions:
        if ready[84] <= now:
            move(North)
            move(North)
            move(North)
            return 84
    if 116 in positions:
        if ready[116] <= now:
            move(South)
            move(South)
            move(South)
            return 116
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(North)
            move(North)
            return 69
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(South)
            move(South)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(East)
            move(East)
            move(South)
            return 22
    if 54 in positions:
        if ready[54] <= now:
            move(East)
            move(East)
            move(North)
            return 54
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(East)
            move(East)
            return 39
    return -1

def gn_37(positions):
    if 36 in positions:
        move(West)
        return 36
    if 53 in positions:
        move(North)
        return 53
    if 21 in positions:
        move(South)
        return 21
    if 38 in positions:
        move(East)
        return 38
    if 35 in positions:
        move(West)
        move(West)
        return 35
    if 20 in positions:
        move(West)
        move(South)
        return 20
    if 52 in positions:
        move(West)
        move(North)
        return 52
    if 69 in positions:
        move(North)
        move(North)
        return 69
    if 5 in positions:
        move(South)
        move(South)
        return 5
    if 22 in positions:
        move(East)
        move(South)
        return 22
    if 54 in positions:
        move(East)
        move(North)
        return 54
    if 39 in positions:
        move(East)
        move(East)
        return 39
    if 32 in positions:
        move(East)
        move(East)
        move(East)
        return 32
    if 34 in positions:
        move(West)
        move(West)
        move(West)
        return 34
    if 51 in positions:
        move(West)
        move(West)
        move(North)
        return 51
    if 19 in positions:
        move(West)
        move(West)
        move(South)
        return 19
    if 4 in positions:
        move(West)
        move(South)
        move(South)
        return 4
    if 68 in positions:
        move(West)
        move(North)
        move(North)
        return 68
    if 117 in positions:
        move(South)
        move(South)
        move(South)
        return 117
    if 85 in positions:
        move(North)
        move(North)
        move(North)
        return 85
    if 6 in positions:
        move(East)
        move(South)
        move(South)
        return 6
    if 70 in positions:
        move(East)
        move(North)
        move(North)
        return 70
    if 55 in positions:
        move(East)
        move(East)
        move(North)
        return 55
    if 23 in positions:
        move(East)
        move(East)
        move(South)
        return 23
    return -1

def gnr_37(positions, ready, now):
    if 36 in positions:
        if ready[36] <= now:
            move(West)
            return 36
    if 53 in positions:
        if ready[53] <= now:
            move(North)
            return 53
    if 21 in positions:
        if ready[21] <= now:
            move(South)
            return 21
    if 38 in positions:
        if ready[38] <= now:
            move(East)
            return 38
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(West)
            return 35
    if 20 in positions:
        if ready[20] <= now:
            move(West)
            move(South)
            return 20
    if 52 in positions:
        if ready[52] <= now:
            move(West)
            move(North)
            return 52
    if 69 in positions:
        if ready[69] <= now:
            move(North)
            move(North)
            return 69
    if 5 in positions:
        if ready[5] <= now:
            move(South)
            move(South)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(East)
            move(South)
            return 22
    if 54 in positions:
        if ready[54] <= now:
            move(East)
            move(North)
            return 54
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(East)
            return 39
    if 32 in positions:
        if ready[32] <= now:
            move(East)
            move(East)
            move(East)
            return 32
    if 34 in positions:
        if ready[34] <= now:
            move(West)
            move(West)
            move(West)
            return 34
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(West)
            move(North)
            return 51
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(West)
            move(South)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(West)
            move(South)
            move(South)
            return 4
    if 68 in positions:
        if ready[68] <= now:
            move(West)
            move(North)
            move(North)
            return 68
    if 117 in positions:
        if ready[117] <= now:
            move(South)
            move(South)
            move(South)
            return 117
    if 85 in positions:
        if ready[85] <= now:
            move(North)
            move(North)
            move(North)
            return 85
    if 6 in positions:
        if ready[6] <= now:
            move(East)
            move(South)
            move(South)
            return 6
    if 70 in positions:
        if ready[70] <= now:
            move(East)
            move(North)
            move(North)
            return 70
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(East)
            move(North)
            return 55
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(East)
            move(South)
            return 23
    return -1

def gn_38(positions):
    if 37 in positions:
        move(West)
        return 37
    if 22 in positions:
        move(South)
        return 22
    if 54 in positions:
        move(North)
        return 54
    if 39 in positions:
        move(East)
        return 39
    if 32 in positions:
        move(East)
        move(East)
        return 32
    if 36 in positions:
        move(West)
        move(West)
        return 36
    if 53 in positions:
        move(West)
        move(North)
        return 53
    if 21 in positions:
        move(West)
        move(South)
        return 21
    if 6 in positions:
        move(South)
        move(South)
        return 6
    if 70 in positions:
        move(North)
        move(North)
        return 70
    if 55 in positions:
        move(East)
        move(North)
        return 55
    if 23 in positions:
        move(East)
        move(South)
        return 23
    if 16 in positions:
        move(East)
        move(East)
        move(South)
        return 16
    if 48 in positions:
        move(East)
        move(East)
        move(North)
        return 48
    if 33 in positions:
        move(East)
        move(East)
        move(East)
        return 33
    if 35 in positions:
        move(West)
        move(West)
        move(West)
        return 35
    if 20 in positions:
        move(West)
        move(West)
        move(South)
        return 20
    if 52 in positions:
        move(West)
        move(West)
        move(North)
        return 52
    if 69 in positions:
        move(West)
        move(North)
        move(North)
        return 69
    if 5 in positions:
        move(West)
        move(South)
        move(South)
        return 5
    if 86 in positions:
        move(North)
        move(North)
        move(North)
        return 86
    if 118 in positions:
        move(South)
        move(South)
        move(South)
        return 118
    if 71 in positions:
        move(East)
        move(North)
        move(North)
        return 71
    if 7 in positions:
        move(East)
        move(South)
        move(South)
        return 7
    return -1

def gnr_38(positions, ready, now):
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            return 37
    if 22 in positions:
        if ready[22] <= now:
            move(South)
            return 22
    if 54 in positions:
        if ready[54] <= now:
            move(North)
            return 54
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            return 39
    if 32 in positions:
        if ready[32] <= now:
            move(East)
            move(East)
            return 32
    if 36 in positions:
        if ready[36] <= now:
            move(West)
            move(West)
            return 36
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(North)
            return 53
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(South)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(South)
            move(South)
            return 6
    if 70 in positions:
        if ready[70] <= now:
            move(North)
            move(North)
            return 70
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(North)
            return 55
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(South)
            return 23
    if 16 in positions:
        if ready[16] <= now:
            move(East)
            move(East)
            move(South)
            return 16
    if 48 in positions:
        if ready[48] <= now:
            move(East)
            move(East)
            move(North)
            return 48
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(East)
            move(East)
            return 33
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(West)
            move(West)
            return 35
    if 20 in positions:
        if ready[20] <= now:
            move(West)
            move(West)
            move(South)
            return 20
    if 52 in positions:
        if ready[52] <= now:
            move(West)
            move(West)
            move(North)
            return 52
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(North)
            move(North)
            return 69
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(South)
            move(South)
            return 5
    if 86 in positions:
        if ready[86] <= now:
            move(North)
            move(North)
            move(North)
            return 86
    if 118 in positions:
        if ready[118] <= now:
            move(South)
            move(South)
            move(South)
            return 118
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(North)
            move(North)
            return 71
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(South)
            move(South)
            return 7
    return -1

def gn_39(positions):
    if 32 in positions:
        move(East)
        return 32
    if 38 in positions:
        move(West)
        return 38
    if 55 in positions:
        move(North)
        return 55
    if 23 in positions:
        move(South)
        return 23
    if 16 in positions:
        move(East)
        move(South)
        return 16
    if 48 in positions:
        move(East)
        move(North)
        return 48
    if 33 in positions:
        move(East)
        move(East)
        return 33
    if 37 in positions:
        move(West)
        move(West)
        return 37
    if 22 in positions:
        move(West)
        move(South)
        return 22
    if 54 in positions:
        move(West)
        move(North)
        return 54
    if 71 in positions:
        move(North)
        move(North)
        return 71
    if 7 in positions:
        move(South)
        move(South)
        return 7
    if 0 in positions:
        move(East)
        move(South)
        move(South)
        return 0
    if 64 in positions:
        move(East)
        move(North)
        move(North)
        return 64
    if 49 in positions:
        move(East)
        move(East)
        move(North)
        return 49
    if 17 in positions:
        move(East)
        move(East)
        move(South)
        return 17
    if 34 in positions:
        move(East)
        move(East)
        move(East)
        return 34
    if 36 in positions:
        move(West)
        move(West)
        move(West)
        return 36
    if 53 in positions:
        move(West)
        move(West)
        move(North)
        return 53
    if 21 in positions:
        move(West)
        move(West)
        move(South)
        return 21
    if 6 in positions:
        move(West)
        move(South)
        move(South)
        return 6
    if 70 in positions:
        move(West)
        move(North)
        move(North)
        return 70
    if 119 in positions:
        move(South)
        move(South)
        move(South)
        return 119
    if 87 in positions:
        move(North)
        move(North)
        move(North)
        return 87
    return -1

def gnr_39(positions, ready, now):
    if 32 in positions:
        if ready[32] <= now:
            move(East)
            return 32
    if 38 in positions:
        if ready[38] <= now:
            move(West)
            return 38
    if 55 in positions:
        if ready[55] <= now:
            move(North)
            return 55
    if 23 in positions:
        if ready[23] <= now:
            move(South)
            return 23
    if 16 in positions:
        if ready[16] <= now:
            move(East)
            move(South)
            return 16
    if 48 in positions:
        if ready[48] <= now:
            move(East)
            move(North)
            return 48
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(East)
            return 33
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(West)
            return 37
    if 22 in positions:
        if ready[22] <= now:
            move(West)
            move(South)
            return 22
    if 54 in positions:
        if ready[54] <= now:
            move(West)
            move(North)
            return 54
    if 71 in positions:
        if ready[71] <= now:
            move(North)
            move(North)
            return 71
    if 7 in positions:
        if ready[7] <= now:
            move(South)
            move(South)
            return 7
    if 0 in positions:
        if ready[0] <= now:
            move(East)
            move(South)
            move(South)
            return 0
    if 64 in positions:
        if ready[64] <= now:
            move(East)
            move(North)
            move(North)
            return 64
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(East)
            move(North)
            return 49
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(East)
            move(South)
            return 17
    if 34 in positions:
        if ready[34] <= now:
            move(East)
            move(East)
            move(East)
            return 34
    if 36 in positions:
        if ready[36] <= now:
            move(West)
            move(West)
            move(West)
            return 36
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(West)
            move(North)
            return 53
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(West)
            move(South)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(West)
            move(South)
            move(South)
            return 6
    if 70 in positions:
        if ready[70] <= now:
            move(West)
            move(North)
            move(North)
            return 70
    if 119 in positions:
        if ready[119] <= now:
            move(South)
            move(South)
            move(South)
            return 119
    if 87 in positions:
        if ready[87] <= now:
            move(North)
            move(North)
            move(North)
            return 87
    return -1

def gn_48(positions):
    if 32 in positions:
        move(South)
        return 32
    if 64 in positions:
        move(North)
        return 64
    if 49 in positions:
        move(East)
        return 49
    if 55 in positions:
        move(West)
        return 55
    if 16 in positions:
        move(South)
        move(South)
        return 16
    if 80 in positions:
        move(North)
        move(North)
        return 80
    if 65 in positions:
        move(East)
        move(North)
        return 65
    if 33 in positions:
        move(East)
        move(South)
        return 33
    if 50 in positions:
        move(East)
        move(East)
        return 50
    if 54 in positions:
        move(West)
        move(West)
        return 54
    if 71 in positions:
        move(West)
        move(North)
        return 71
    if 39 in positions:
        move(West)
        move(South)
        return 39
    if 0 in positions:
        move(South)
        move(South)
        move(South)
        return 0
    if 96 in positions:
        move(North)
        move(North)
        move(North)
        return 96
    if 81 in positions:
        move(East)
        move(North)
        move(North)
        return 81
    if 17 in positions:
        move(East)
        move(South)
        move(South)
        return 17
    if 34 in positions:
        move(East)
        move(East)
        move(South)
        return 34
    if 66 in positions:
        move(East)
        move(East)
        move(North)
        return 66
    if 51 in positions:
        move(East)
        move(East)
        move(East)
        return 51
    if 53 in positions:
        move(West)
        move(West)
        move(West)
        return 53
    if 38 in positions:
        move(West)
        move(West)
        move(South)
        return 38
    if 70 in positions:
        move(West)
        move(West)
        move(North)
        return 70
    if 87 in positions:
        move(West)
        move(North)
        move(North)
        return 87
    if 23 in positions:
        move(West)
        move(South)
        move(South)
        return 23
    return -1

def gnr_48(positions, ready, now):
    if 32 in positions:
        if ready[32] <= now:
            move(South)
            return 32
    if 64 in positions:
        if ready[64] <= now:
            move(North)
            return 64
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            return 49
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            return 55
    if 16 in positions:
        if ready[16] <= now:
            move(South)
            move(South)
            return 16
    if 80 in positions:
        if ready[80] <= now:
            move(North)
            move(North)
            return 80
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(North)
            return 65
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(South)
            return 33
    if 50 in positions:
        if ready[50] <= now:
            move(East)
            move(East)
            return 50
    if 54 in positions:
        if ready[54] <= now:
            move(West)
            move(West)
            return 54
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(North)
            return 71
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(South)
            return 39
    if 0 in positions:
        if ready[0] <= now:
            move(South)
            move(South)
            move(South)
            return 0
    if 96 in positions:
        if ready[96] <= now:
            move(North)
            move(North)
            move(North)
            return 96
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(North)
            move(North)
            return 81
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(South)
            move(South)
            return 17
    if 34 in positions:
        if ready[34] <= now:
            move(East)
            move(East)
            move(South)
            return 34
    if 66 in positions:
        if ready[66] <= now:
            move(East)
            move(East)
            move(North)
            return 66
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(East)
            move(East)
            return 51
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(West)
            move(West)
            return 53
    if 38 in positions:
        if ready[38] <= now:
            move(West)
            move(West)
            move(South)
            return 38
    if 70 in positions:
        if ready[70] <= now:
            move(West)
            move(West)
            move(North)
            return 70
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(North)
            move(North)
            return 87
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(South)
            move(South)
            return 23
    return -1

def gn_49(positions):
    if 48 in positions:
        move(West)
        return 48
    if 65 in positions:
        move(North)
        return 65
    if 33 in positions:
        move(South)
        return 33
    if 50 in positions:
        move(East)
        return 50
    if 32 in positions:
        move(West)
        move(South)
        return 32
    if 64 in positions:
        move(West)
        move(North)
        return 64
    if 81 in positions:
        move(North)
        move(North)
        return 81
    if 17 in positions:
        move(South)
        move(South)
        return 17
    if 34 in positions:
        move(East)
        move(South)
        return 34
    if 66 in positions:
        move(East)
        move(North)
        return 66
    if 51 in positions:
        move(East)
        move(East)
        return 51
    if 55 in positions:
        move(West)
        move(West)
        return 55
    if 16 in positions:
        move(West)
        move(South)
        move(South)
        return 16
    if 80 in positions:
        move(West)
        move(North)
        move(North)
        return 80
    if 97 in positions:
        move(North)
        move(North)
        move(North)
        return 97
    if 1 in positions:
        move(South)
        move(South)
        move(South)
        return 1
    if 18 in positions:
        move(East)
        move(South)
        move(South)
        return 18
    if 82 in positions:
        move(East)
        move(North)
        move(North)
        return 82
    if 67 in positions:
        move(East)
        move(East)
        move(North)
        return 67
    if 35 in positions:
        move(East)
        move(East)
        move(South)
        return 35
    if 52 in positions:
        move(East)
        move(East)
        move(East)
        return 52
    if 54 in positions:
        move(West)
        move(West)
        move(West)
        return 54
    if 71 in positions:
        move(West)
        move(West)
        move(North)
        return 71
    if 39 in positions:
        move(West)
        move(West)
        move(South)
        return 39
    return -1

def gnr_49(positions, ready, now):
    if 48 in positions:
        if ready[48] <= now:
            move(West)
            return 48
    if 65 in positions:
        if ready[65] <= now:
            move(North)
            return 65
    if 33 in positions:
        if ready[33] <= now:
            move(South)
            return 33
    if 50 in positions:
        if ready[50] <= now:
            move(East)
            return 50
    if 32 in positions:
        if ready[32] <= now:
            move(West)
            move(South)
            return 32
    if 64 in positions:
        if ready[64] <= now:
            move(West)
            move(North)
            return 64
    if 81 in positions:
        if ready[81] <= now:
            move(North)
            move(North)
            return 81
    if 17 in positions:
        if ready[17] <= now:
            move(South)
            move(South)
            return 17
    if 34 in positions:
        if ready[34] <= now:
            move(East)
            move(South)
            return 34
    if 66 in positions:
        if ready[66] <= now:
            move(East)
            move(North)
            return 66
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(East)
            return 51
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(West)
            return 55
    if 16 in positions:
        if ready[16] <= now:
            move(West)
            move(South)
            move(South)
            return 16
    if 80 in positions:
        if ready[80] <= now:
            move(West)
            move(North)
            move(North)
            return 80
    if 97 in positions:
        if ready[97] <= now:
            move(North)
            move(North)
            move(North)
            return 97
    if 1 in positions:
        if ready[1] <= now:
            move(South)
            move(South)
            move(South)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(East)
            move(South)
            move(South)
            return 18
    if 82 in positions:
        if ready[82] <= now:
            move(East)
            move(North)
            move(North)
            return 82
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(East)
            move(North)
            return 67
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(East)
            move(South)
            return 35
    if 52 in positions:
        if ready[52] <= now:
            move(East)
            move(East)
            move(East)
            return 52
    if 54 in positions:
        if ready[54] <= now:
            move(West)
            move(West)
            move(West)
            return 54
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(West)
            move(North)
            return 71
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(West)
            move(South)
            return 39
    return -1

def gn_50(positions):
    if 49 in positions:
        move(West)
        return 49
    if 34 in positions:
        move(South)
        return 34
    if 66 in positions:
        move(North)
        return 66
    if 51 in positions:
        move(East)
        return 51
    if 48 in positions:
        move(West)
        move(West)
        return 48
    if 65 in positions:
        move(West)
        move(North)
        return 65
    if 33 in positions:
        move(West)
        move(South)
        return 33
    if 18 in positions:
        move(South)
        move(South)
        return 18
    if 82 in positions:
        move(North)
        move(North)
        return 82
    if 67 in positions:
        move(East)
        move(North)
        return 67
    if 35 in positions:
        move(East)
        move(South)
        return 35
    if 52 in positions:
        move(East)
        move(East)
        return 52
    if 32 in positions:
        move(West)
        move(West)
        move(South)
        return 32
    if 64 in positions:
        move(West)
        move(West)
        move(North)
        return 64
    if 81 in positions:
        move(West)
        move(North)
        move(North)
        return 81
    if 17 in positions:
        move(West)
        move(South)
        move(South)
        return 17
    if 2 in positions:
        move(South)
        move(South)
        move(South)
        return 2
    if 98 in positions:
        move(North)
        move(North)
        move(North)
        return 98
    if 83 in positions:
        move(East)
        move(North)
        move(North)
        return 83
    if 19 in positions:
        move(East)
        move(South)
        move(South)
        return 19
    if 36 in positions:
        move(East)
        move(East)
        move(South)
        return 36
    if 68 in positions:
        move(East)
        move(East)
        move(North)
        return 68
    if 53 in positions:
        move(East)
        move(East)
        move(East)
        return 53
    if 55 in positions:
        move(West)
        move(West)
        move(West)
        return 55
    return -1

def gnr_50(positions, ready, now):
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            return 49
    if 34 in positions:
        if ready[34] <= now:
            move(South)
            return 34
    if 66 in positions:
        if ready[66] <= now:
            move(North)
            return 66
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            return 51
    if 48 in positions:
        if ready[48] <= now:
            move(West)
            move(West)
            return 48
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(North)
            return 65
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(South)
            return 33
    if 18 in positions:
        if ready[18] <= now:
            move(South)
            move(South)
            return 18
    if 82 in positions:
        if ready[82] <= now:
            move(North)
            move(North)
            return 82
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(North)
            return 67
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(South)
            return 35
    if 52 in positions:
        if ready[52] <= now:
            move(East)
            move(East)
            return 52
    if 32 in positions:
        if ready[32] <= now:
            move(West)
            move(West)
            move(South)
            return 32
    if 64 in positions:
        if ready[64] <= now:
            move(West)
            move(West)
            move(North)
            return 64
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(North)
            move(North)
            return 81
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(South)
            move(South)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(South)
            move(South)
            move(South)
            return 2
    if 98 in positions:
        if ready[98] <= now:
            move(North)
            move(North)
            move(North)
            return 98
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(North)
            move(North)
            return 83
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(South)
            move(South)
            return 19
    if 36 in positions:
        if ready[36] <= now:
            move(East)
            move(East)
            move(South)
            return 36
    if 68 in positions:
        if ready[68] <= now:
            move(East)
            move(East)
            move(North)
            return 68
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(East)
            move(East)
            return 53
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(West)
            move(West)
            return 55
    return -1

def gn_51(positions):
    if 50 in positions:
        move(West)
        return 50
    if 67 in positions:
        move(North)
        return 67
    if 35 in positions:
        move(South)
        return 35
    if 52 in positions:
        move(East)
        return 52
    if 49 in positions:
        move(West)
        move(West)
        return 49
    if 34 in positions:
        move(West)
        move(South)
        return 34
    if 66 in positions:
        move(West)
        move(North)
        return 66
    if 83 in positions:
        move(North)
        move(North)
        return 83
    if 19 in positions:
        move(South)
        move(South)
        return 19
    if 36 in positions:
        move(East)
        move(South)
        return 36
    if 68 in positions:
        move(East)
        move(North)
        return 68
    if 53 in positions:
        move(East)
        move(East)
        return 53
    if 48 in positions:
        move(West)
        move(West)
        move(West)
        return 48
    if 65 in positions:
        move(West)
        move(West)
        move(North)
        return 65
    if 33 in positions:
        move(West)
        move(West)
        move(South)
        return 33
    if 18 in positions:
        move(West)
        move(South)
        move(South)
        return 18
    if 82 in positions:
        move(West)
        move(North)
        move(North)
        return 82
    if 99 in positions:
        move(North)
        move(North)
        move(North)
        return 99
    if 3 in positions:
        move(South)
        move(South)
        move(South)
        return 3
    if 20 in positions:
        move(East)
        move(South)
        move(South)
        return 20
    if 84 in positions:
        move(East)
        move(North)
        move(North)
        return 84
    if 69 in positions:
        move(East)
        move(East)
        move(North)
        return 69
    if 37 in positions:
        move(East)
        move(East)
        move(South)
        return 37
    if 54 in positions:
        move(East)
        move(East)
        move(East)
        return 54
    return -1

def gnr_51(positions, ready, now):
    if 50 in positions:
        if ready[50] <= now:
            move(West)
            return 50
    if 67 in positions:
        if ready[67] <= now:
            move(North)
            return 67
    if 35 in positions:
        if ready[35] <= now:
            move(South)
            return 35
    if 52 in positions:
        if ready[52] <= now:
            move(East)
            return 52
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(West)
            return 49
    if 34 in positions:
        if ready[34] <= now:
            move(West)
            move(South)
            return 34
    if 66 in positions:
        if ready[66] <= now:
            move(West)
            move(North)
            return 66
    if 83 in positions:
        if ready[83] <= now:
            move(North)
            move(North)
            return 83
    if 19 in positions:
        if ready[19] <= now:
            move(South)
            move(South)
            return 19
    if 36 in positions:
        if ready[36] <= now:
            move(East)
            move(South)
            return 36
    if 68 in positions:
        if ready[68] <= now:
            move(East)
            move(North)
            return 68
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(East)
            return 53
    if 48 in positions:
        if ready[48] <= now:
            move(West)
            move(West)
            move(West)
            return 48
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(West)
            move(North)
            return 65
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(West)
            move(South)
            return 33
    if 18 in positions:
        if ready[18] <= now:
            move(West)
            move(South)
            move(South)
            return 18
    if 82 in positions:
        if ready[82] <= now:
            move(West)
            move(North)
            move(North)
            return 82
    if 99 in positions:
        if ready[99] <= now:
            move(North)
            move(North)
            move(North)
            return 99
    if 3 in positions:
        if ready[3] <= now:
            move(South)
            move(South)
            move(South)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(East)
            move(South)
            move(South)
            return 20
    if 84 in positions:
        if ready[84] <= now:
            move(East)
            move(North)
            move(North)
            return 84
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(East)
            move(North)
            return 69
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(East)
            move(South)
            return 37
    if 54 in positions:
        if ready[54] <= now:
            move(East)
            move(East)
            move(East)
            return 54
    return -1

def gn_52(positions):
    if 51 in positions:
        move(West)
        return 51
    if 36 in positions:
        move(South)
        return 36
    if 68 in positions:
        move(North)
        return 68
    if 53 in positions:
        move(East)
        return 53
    if 50 in positions:
        move(West)
        move(West)
        return 50
    if 67 in positions:
        move(West)
        move(North)
        return 67
    if 35 in positions:
        move(West)
        move(South)
        return 35
    if 20 in positions:
        move(South)
        move(South)
        return 20
    if 84 in positions:
        move(North)
        move(North)
        return 84
    if 69 in positions:
        move(East)
        move(North)
        return 69
    if 37 in positions:
        move(East)
        move(South)
        return 37
    if 54 in positions:
        move(East)
        move(East)
        return 54
    if 49 in positions:
        move(West)
        move(West)
        move(West)
        return 49
    if 34 in positions:
        move(West)
        move(West)
        move(South)
        return 34
    if 66 in positions:
        move(West)
        move(West)
        move(North)
        return 66
    if 83 in positions:
        move(West)
        move(North)
        move(North)
        return 83
    if 19 in positions:
        move(West)
        move(South)
        move(South)
        return 19
    if 4 in positions:
        move(South)
        move(South)
        move(South)
        return 4
    if 100 in positions:
        move(North)
        move(North)
        move(North)
        return 100
    if 85 in positions:
        move(East)
        move(North)
        move(North)
        return 85
    if 21 in positions:
        move(East)
        move(South)
        move(South)
        return 21
    if 38 in positions:
        move(East)
        move(East)
        move(South)
        return 38
    if 70 in positions:
        move(East)
        move(East)
        move(North)
        return 70
    if 55 in positions:
        move(East)
        move(East)
        move(East)
        return 55
    return -1

def gnr_52(positions, ready, now):
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            return 51
    if 36 in positions:
        if ready[36] <= now:
            move(South)
            return 36
    if 68 in positions:
        if ready[68] <= now:
            move(North)
            return 68
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            return 53
    if 50 in positions:
        if ready[50] <= now:
            move(West)
            move(West)
            return 50
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(North)
            return 67
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(South)
            return 35
    if 20 in positions:
        if ready[20] <= now:
            move(South)
            move(South)
            return 20
    if 84 in positions:
        if ready[84] <= now:
            move(North)
            move(North)
            return 84
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(North)
            return 69
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(South)
            return 37
    if 54 in positions:
        if ready[54] <= now:
            move(East)
            move(East)
            return 54
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(West)
            move(West)
            return 49
    if 34 in positions:
        if ready[34] <= now:
            move(West)
            move(West)
            move(South)
            return 34
    if 66 in positions:
        if ready[66] <= now:
            move(West)
            move(West)
            move(North)
            return 66
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(North)
            move(North)
            return 83
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(South)
            move(South)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(South)
            move(South)
            move(South)
            return 4
    if 100 in positions:
        if ready[100] <= now:
            move(North)
            move(North)
            move(North)
            return 100
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(North)
            move(North)
            return 85
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(South)
            move(South)
            return 21
    if 38 in positions:
        if ready[38] <= now:
            move(East)
            move(East)
            move(South)
            return 38
    if 70 in positions:
        if ready[70] <= now:
            move(East)
            move(East)
            move(North)
            return 70
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(East)
            move(East)
            return 55
    return -1

def gn_53(positions):
    if 52 in positions:
        move(West)
        return 52
    if 69 in positions:
        move(North)
        return 69
    if 37 in positions:
        move(South)
        return 37
    if 54 in positions:
        move(East)
        return 54
    if 51 in positions:
        move(West)
        move(West)
        return 51
    if 36 in positions:
        move(West)
        move(South)
        return 36
    if 68 in positions:
        move(West)
        move(North)
        return 68
    if 85 in positions:
        move(North)
        move(North)
        return 85
    if 21 in positions:
        move(South)
        move(South)
        return 21
    if 38 in positions:
        move(East)
        move(South)
        return 38
    if 70 in positions:
        move(East)
        move(North)
        return 70
    if 55 in positions:
        move(East)
        move(East)
        return 55
    if 48 in positions:
        move(East)
        move(East)
        move(East)
        return 48
    if 50 in positions:
        move(West)
        move(West)
        move(West)
        return 50
    if 67 in positions:
        move(West)
        move(West)
        move(North)
        return 67
    if 35 in positions:
        move(West)
        move(West)
        move(South)
        return 35
    if 20 in positions:
        move(West)
        move(South)
        move(South)
        return 20
    if 84 in positions:
        move(West)
        move(North)
        move(North)
        return 84
    if 101 in positions:
        move(North)
        move(North)
        move(North)
        return 101
    if 5 in positions:
        move(South)
        move(South)
        move(South)
        return 5
    if 22 in positions:
        move(East)
        move(South)
        move(South)
        return 22
    if 86 in positions:
        move(East)
        move(North)
        move(North)
        return 86
    if 71 in positions:
        move(East)
        move(East)
        move(North)
        return 71
    if 39 in positions:
        move(East)
        move(East)
        move(South)
        return 39
    return -1

def gnr_53(positions, ready, now):
    if 52 in positions:
        if ready[52] <= now:
            move(West)
            return 52
    if 69 in positions:
        if ready[69] <= now:
            move(North)
            return 69
    if 37 in positions:
        if ready[37] <= now:
            move(South)
            return 37
    if 54 in positions:
        if ready[54] <= now:
            move(East)
            return 54
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(West)
            return 51
    if 36 in positions:
        if ready[36] <= now:
            move(West)
            move(South)
            return 36
    if 68 in positions:
        if ready[68] <= now:
            move(West)
            move(North)
            return 68
    if 85 in positions:
        if ready[85] <= now:
            move(North)
            move(North)
            return 85
    if 21 in positions:
        if ready[21] <= now:
            move(South)
            move(South)
            return 21
    if 38 in positions:
        if ready[38] <= now:
            move(East)
            move(South)
            return 38
    if 70 in positions:
        if ready[70] <= now:
            move(East)
            move(North)
            return 70
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(East)
            return 55
    if 48 in positions:
        if ready[48] <= now:
            move(East)
            move(East)
            move(East)
            return 48
    if 50 in positions:
        if ready[50] <= now:
            move(West)
            move(West)
            move(West)
            return 50
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(West)
            move(North)
            return 67
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(West)
            move(South)
            return 35
    if 20 in positions:
        if ready[20] <= now:
            move(West)
            move(South)
            move(South)
            return 20
    if 84 in positions:
        if ready[84] <= now:
            move(West)
            move(North)
            move(North)
            return 84
    if 101 in positions:
        if ready[101] <= now:
            move(North)
            move(North)
            move(North)
            return 101
    if 5 in positions:
        if ready[5] <= now:
            move(South)
            move(South)
            move(South)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(East)
            move(South)
            move(South)
            return 22
    if 86 in positions:
        if ready[86] <= now:
            move(East)
            move(North)
            move(North)
            return 86
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(East)
            move(North)
            return 71
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(East)
            move(South)
            return 39
    return -1

def gn_54(positions):
    if 53 in positions:
        move(West)
        return 53
    if 38 in positions:
        move(South)
        return 38
    if 70 in positions:
        move(North)
        return 70
    if 55 in positions:
        move(East)
        return 55
    if 48 in positions:
        move(East)
        move(East)
        return 48
    if 52 in positions:
        move(West)
        move(West)
        return 52
    if 69 in positions:
        move(West)
        move(North)
        return 69
    if 37 in positions:
        move(West)
        move(South)
        return 37
    if 22 in positions:
        move(South)
        move(South)
        return 22
    if 86 in positions:
        move(North)
        move(North)
        return 86
    if 71 in positions:
        move(East)
        move(North)
        return 71
    if 39 in positions:
        move(East)
        move(South)
        return 39
    if 32 in positions:
        move(East)
        move(East)
        move(South)
        return 32
    if 64 in positions:
        move(East)
        move(East)
        move(North)
        return 64
    if 49 in positions:
        move(East)
        move(East)
        move(East)
        return 49
    if 51 in positions:
        move(West)
        move(West)
        move(West)
        return 51
    if 36 in positions:
        move(West)
        move(West)
        move(South)
        return 36
    if 68 in positions:
        move(West)
        move(West)
        move(North)
        return 68
    if 85 in positions:
        move(West)
        move(North)
        move(North)
        return 85
    if 21 in positions:
        move(West)
        move(South)
        move(South)
        return 21
    if 6 in positions:
        move(South)
        move(South)
        move(South)
        return 6
    if 102 in positions:
        move(North)
        move(North)
        move(North)
        return 102
    if 87 in positions:
        move(East)
        move(North)
        move(North)
        return 87
    if 23 in positions:
        move(East)
        move(South)
        move(South)
        return 23
    return -1

def gnr_54(positions, ready, now):
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            return 53
    if 38 in positions:
        if ready[38] <= now:
            move(South)
            return 38
    if 70 in positions:
        if ready[70] <= now:
            move(North)
            return 70
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            return 55
    if 48 in positions:
        if ready[48] <= now:
            move(East)
            move(East)
            return 48
    if 52 in positions:
        if ready[52] <= now:
            move(West)
            move(West)
            return 52
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(North)
            return 69
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(South)
            return 37
    if 22 in positions:
        if ready[22] <= now:
            move(South)
            move(South)
            return 22
    if 86 in positions:
        if ready[86] <= now:
            move(North)
            move(North)
            return 86
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(North)
            return 71
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(South)
            return 39
    if 32 in positions:
        if ready[32] <= now:
            move(East)
            move(East)
            move(South)
            return 32
    if 64 in positions:
        if ready[64] <= now:
            move(East)
            move(East)
            move(North)
            return 64
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(East)
            move(East)
            return 49
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(West)
            move(West)
            return 51
    if 36 in positions:
        if ready[36] <= now:
            move(West)
            move(West)
            move(South)
            return 36
    if 68 in positions:
        if ready[68] <= now:
            move(West)
            move(West)
            move(North)
            return 68
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(North)
            move(North)
            return 85
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(South)
            move(South)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(South)
            move(South)
            move(South)
            return 6
    if 102 in positions:
        if ready[102] <= now:
            move(North)
            move(North)
            move(North)
            return 102
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(North)
            move(North)
            return 87
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(South)
            move(South)
            return 23
    return -1

def gn_55(positions):
    if 48 in positions:
        move(East)
        return 48
    if 54 in positions:
        move(West)
        return 54
    if 71 in positions:
        move(North)
        return 71
    if 39 in positions:
        move(South)
        return 39
    if 32 in positions:
        move(East)
        move(South)
        return 32
    if 64 in positions:
        move(East)
        move(North)
        return 64
    if 49 in positions:
        move(East)
        move(East)
        return 49
    if 53 in positions:
        move(West)
        move(West)
        return 53
    if 38 in positions:
        move(West)
        move(South)
        return 38
    if 70 in positions:
        move(West)
        move(North)
        return 70
    if 87 in positions:
        move(North)
        move(North)
        return 87
    if 23 in positions:
        move(South)
        move(South)
        return 23
    if 16 in positions:
        move(East)
        move(South)
        move(South)
        return 16
    if 80 in positions:
        move(East)
        move(North)
        move(North)
        return 80
    if 65 in positions:
        move(East)
        move(East)
        move(North)
        return 65
    if 33 in positions:
        move(East)
        move(East)
        move(South)
        return 33
    if 50 in positions:
        move(East)
        move(East)
        move(East)
        return 50
    if 52 in positions:
        move(West)
        move(West)
        move(West)
        return 52
    if 69 in positions:
        move(West)
        move(West)
        move(North)
        return 69
    if 37 in positions:
        move(West)
        move(West)
        move(South)
        return 37
    if 22 in positions:
        move(West)
        move(South)
        move(South)
        return 22
    if 86 in positions:
        move(West)
        move(North)
        move(North)
        return 86
    if 103 in positions:
        move(North)
        move(North)
        move(North)
        return 103
    if 7 in positions:
        move(South)
        move(South)
        move(South)
        return 7
    return -1

def gnr_55(positions, ready, now):
    if 48 in positions:
        if ready[48] <= now:
            move(East)
            return 48
    if 54 in positions:
        if ready[54] <= now:
            move(West)
            return 54
    if 71 in positions:
        if ready[71] <= now:
            move(North)
            return 71
    if 39 in positions:
        if ready[39] <= now:
            move(South)
            return 39
    if 32 in positions:
        if ready[32] <= now:
            move(East)
            move(South)
            return 32
    if 64 in positions:
        if ready[64] <= now:
            move(East)
            move(North)
            return 64
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(East)
            return 49
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(West)
            return 53
    if 38 in positions:
        if ready[38] <= now:
            move(West)
            move(South)
            return 38
    if 70 in positions:
        if ready[70] <= now:
            move(West)
            move(North)
            return 70
    if 87 in positions:
        if ready[87] <= now:
            move(North)
            move(North)
            return 87
    if 23 in positions:
        if ready[23] <= now:
            move(South)
            move(South)
            return 23
    if 16 in positions:
        if ready[16] <= now:
            move(East)
            move(South)
            move(South)
            return 16
    if 80 in positions:
        if ready[80] <= now:
            move(East)
            move(North)
            move(North)
            return 80
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(East)
            move(North)
            return 65
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(East)
            move(South)
            return 33
    if 50 in positions:
        if ready[50] <= now:
            move(East)
            move(East)
            move(East)
            return 50
    if 52 in positions:
        if ready[52] <= now:
            move(West)
            move(West)
            move(West)
            return 52
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(West)
            move(North)
            return 69
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(West)
            move(South)
            return 37
    if 22 in positions:
        if ready[22] <= now:
            move(West)
            move(South)
            move(South)
            return 22
    if 86 in positions:
        if ready[86] <= now:
            move(West)
            move(North)
            move(North)
            return 86
    if 103 in positions:
        if ready[103] <= now:
            move(North)
            move(North)
            move(North)
            return 103
    if 7 in positions:
        if ready[7] <= now:
            move(South)
            move(South)
            move(South)
            return 7
    return -1

def gn_64(positions):
    if 48 in positions:
        move(South)
        return 48
    if 80 in positions:
        move(North)
        return 80
    if 65 in positions:
        move(East)
        return 65
    if 71 in positions:
        move(West)
        return 71
    if 32 in positions:
        move(South)
        move(South)
        return 32
    if 96 in positions:
        move(North)
        move(North)
        return 96
    if 81 in positions:
        move(East)
        move(North)
        return 81
    if 49 in positions:
        move(East)
        move(South)
        return 49
    if 66 in positions:
        move(East)
        move(East)
        return 66
    if 70 in positions:
        move(West)
        move(West)
        return 70
    if 87 in positions:
        move(West)
        move(North)
        return 87
    if 55 in positions:
        move(West)
        move(South)
        return 55
    if 16 in positions:
        move(South)
        move(South)
        move(South)
        return 16
    if 112 in positions:
        move(North)
        move(North)
        move(North)
        return 112
    if 97 in positions:
        move(East)
        move(North)
        move(North)
        return 97
    if 33 in positions:
        move(East)
        move(South)
        move(South)
        return 33
    if 50 in positions:
        move(East)
        move(East)
        move(South)
        return 50
    if 82 in positions:
        move(East)
        move(East)
        move(North)
        return 82
    if 67 in positions:
        move(East)
        move(East)
        move(East)
        return 67
    if 69 in positions:
        move(West)
        move(West)
        move(West)
        return 69
    if 54 in positions:
        move(West)
        move(West)
        move(South)
        return 54
    if 86 in positions:
        move(West)
        move(West)
        move(North)
        return 86
    if 103 in positions:
        move(West)
        move(North)
        move(North)
        return 103
    if 39 in positions:
        move(West)
        move(South)
        move(South)
        return 39
    return -1

def gnr_64(positions, ready, now):
    if 48 in positions:
        if ready[48] <= now:
            move(South)
            return 48
    if 80 in positions:
        if ready[80] <= now:
            move(North)
            return 80
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            return 65
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            return 71
    if 32 in positions:
        if ready[32] <= now:
            move(South)
            move(South)
            return 32
    if 96 in positions:
        if ready[96] <= now:
            move(North)
            move(North)
            return 96
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(North)
            return 81
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(South)
            return 49
    if 66 in positions:
        if ready[66] <= now:
            move(East)
            move(East)
            return 66
    if 70 in positions:
        if ready[70] <= now:
            move(West)
            move(West)
            return 70
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(North)
            return 87
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(South)
            return 55
    if 16 in positions:
        if ready[16] <= now:
            move(South)
            move(South)
            move(South)
            return 16
    if 112 in positions:
        if ready[112] <= now:
            move(North)
            move(North)
            move(North)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(North)
            move(North)
            return 97
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(South)
            move(South)
            return 33
    if 50 in positions:
        if ready[50] <= now:
            move(East)
            move(East)
            move(South)
            return 50
    if 82 in positions:
        if ready[82] <= now:
            move(East)
            move(East)
            move(North)
            return 82
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(East)
            move(East)
            return 67
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(West)
            move(West)
            return 69
    if 54 in positions:
        if ready[54] <= now:
            move(West)
            move(West)
            move(South)
            return 54
    if 86 in positions:
        if ready[86] <= now:
            move(West)
            move(West)
            move(North)
            return 86
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(North)
            move(North)
            return 103
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(South)
            move(South)
            return 39
    return -1

def gn_65(positions):
    if 64 in positions:
        move(West)
        return 64
    if 81 in positions:
        move(North)
        return 81
    if 49 in positions:
        move(South)
        return 49
    if 66 in positions:
        move(East)
        return 66
    if 48 in positions:
        move(West)
        move(South)
        return 48
    if 80 in positions:
        move(West)
        move(North)
        return 80
    if 97 in positions:
        move(North)
        move(North)
        return 97
    if 33 in positions:
        move(South)
        move(South)
        return 33
    if 50 in positions:
        move(East)
        move(South)
        return 50
    if 82 in positions:
        move(East)
        move(North)
        return 82
    if 67 in positions:
        move(East)
        move(East)
        return 67
    if 71 in positions:
        move(West)
        move(West)
        return 71
    if 32 in positions:
        move(West)
        move(South)
        move(South)
        return 32
    if 96 in positions:
        move(West)
        move(North)
        move(North)
        return 96
    if 113 in positions:
        move(North)
        move(North)
        move(North)
        return 113
    if 17 in positions:
        move(South)
        move(South)
        move(South)
        return 17
    if 34 in positions:
        move(East)
        move(South)
        move(South)
        return 34
    if 98 in positions:
        move(East)
        move(North)
        move(North)
        return 98
    if 83 in positions:
        move(East)
        move(East)
        move(North)
        return 83
    if 51 in positions:
        move(East)
        move(East)
        move(South)
        return 51
    if 68 in positions:
        move(East)
        move(East)
        move(East)
        return 68
    if 70 in positions:
        move(West)
        move(West)
        move(West)
        return 70
    if 87 in positions:
        move(West)
        move(West)
        move(North)
        return 87
    if 55 in positions:
        move(West)
        move(West)
        move(South)
        return 55
    return -1

def gnr_65(positions, ready, now):
    if 64 in positions:
        if ready[64] <= now:
            move(West)
            return 64
    if 81 in positions:
        if ready[81] <= now:
            move(North)
            return 81
    if 49 in positions:
        if ready[49] <= now:
            move(South)
            return 49
    if 66 in positions:
        if ready[66] <= now:
            move(East)
            return 66
    if 48 in positions:
        if ready[48] <= now:
            move(West)
            move(South)
            return 48
    if 80 in positions:
        if ready[80] <= now:
            move(West)
            move(North)
            return 80
    if 97 in positions:
        if ready[97] <= now:
            move(North)
            move(North)
            return 97
    if 33 in positions:
        if ready[33] <= now:
            move(South)
            move(South)
            return 33
    if 50 in positions:
        if ready[50] <= now:
            move(East)
            move(South)
            return 50
    if 82 in positions:
        if ready[82] <= now:
            move(East)
            move(North)
            return 82
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(East)
            return 67
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(West)
            return 71
    if 32 in positions:
        if ready[32] <= now:
            move(West)
            move(South)
            move(South)
            return 32
    if 96 in positions:
        if ready[96] <= now:
            move(West)
            move(North)
            move(North)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(North)
            move(North)
            move(North)
            return 113
    if 17 in positions:
        if ready[17] <= now:
            move(South)
            move(South)
            move(South)
            return 17
    if 34 in positions:
        if ready[34] <= now:
            move(East)
            move(South)
            move(South)
            return 34
    if 98 in positions:
        if ready[98] <= now:
            move(East)
            move(North)
            move(North)
            return 98
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(East)
            move(North)
            return 83
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(East)
            move(South)
            return 51
    if 68 in positions:
        if ready[68] <= now:
            move(East)
            move(East)
            move(East)
            return 68
    if 70 in positions:
        if ready[70] <= now:
            move(West)
            move(West)
            move(West)
            return 70
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(West)
            move(North)
            return 87
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(West)
            move(South)
            return 55
    return -1

def gn_66(positions):
    if 65 in positions:
        move(West)
        return 65
    if 50 in positions:
        move(South)
        return 50
    if 82 in positions:
        move(North)
        return 82
    if 67 in positions:
        move(East)
        return 67
    if 64 in positions:
        move(West)
        move(West)
        return 64
    if 81 in positions:
        move(West)
        move(North)
        return 81
    if 49 in positions:
        move(West)
        move(South)
        return 49
    if 34 in positions:
        move(South)
        move(South)
        return 34
    if 98 in positions:
        move(North)
        move(North)
        return 98
    if 83 in positions:
        move(East)
        move(North)
        return 83
    if 51 in positions:
        move(East)
        move(South)
        return 51
    if 68 in positions:
        move(East)
        move(East)
        return 68
    if 48 in positions:
        move(West)
        move(West)
        move(South)
        return 48
    if 80 in positions:
        move(West)
        move(West)
        move(North)
        return 80
    if 97 in positions:
        move(West)
        move(North)
        move(North)
        return 97
    if 33 in positions:
        move(West)
        move(South)
        move(South)
        return 33
    if 18 in positions:
        move(South)
        move(South)
        move(South)
        return 18
    if 114 in positions:
        move(North)
        move(North)
        move(North)
        return 114
    if 99 in positions:
        move(East)
        move(North)
        move(North)
        return 99
    if 35 in positions:
        move(East)
        move(South)
        move(South)
        return 35
    if 52 in positions:
        move(East)
        move(East)
        move(South)
        return 52
    if 84 in positions:
        move(East)
        move(East)
        move(North)
        return 84
    if 69 in positions:
        move(East)
        move(East)
        move(East)
        return 69
    if 71 in positions:
        move(West)
        move(West)
        move(West)
        return 71
    return -1

def gnr_66(positions, ready, now):
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            return 65
    if 50 in positions:
        if ready[50] <= now:
            move(South)
            return 50
    if 82 in positions:
        if ready[82] <= now:
            move(North)
            return 82
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            return 67
    if 64 in positions:
        if ready[64] <= now:
            move(West)
            move(West)
            return 64
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(North)
            return 81
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(South)
            return 49
    if 34 in positions:
        if ready[34] <= now:
            move(South)
            move(South)
            return 34
    if 98 in positions:
        if ready[98] <= now:
            move(North)
            move(North)
            return 98
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(North)
            return 83
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(South)
            return 51
    if 68 in positions:
        if ready[68] <= now:
            move(East)
            move(East)
            return 68
    if 48 in positions:
        if ready[48] <= now:
            move(West)
            move(West)
            move(South)
            return 48
    if 80 in positions:
        if ready[80] <= now:
            move(West)
            move(West)
            move(North)
            return 80
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(North)
            move(North)
            return 97
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(South)
            move(South)
            return 33
    if 18 in positions:
        if ready[18] <= now:
            move(South)
            move(South)
            move(South)
            return 18
    if 114 in positions:
        if ready[114] <= now:
            move(North)
            move(North)
            move(North)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(North)
            move(North)
            return 99
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(South)
            move(South)
            return 35
    if 52 in positions:
        if ready[52] <= now:
            move(East)
            move(East)
            move(South)
            return 52
    if 84 in positions:
        if ready[84] <= now:
            move(East)
            move(East)
            move(North)
            return 84
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(East)
            move(East)
            return 69
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(West)
            move(West)
            return 71
    return -1

def gn_67(positions):
    if 66 in positions:
        move(West)
        return 66
    if 83 in positions:
        move(North)
        return 83
    if 51 in positions:
        move(South)
        return 51
    if 68 in positions:
        move(East)
        return 68
    if 65 in positions:
        move(West)
        move(West)
        return 65
    if 50 in positions:
        move(West)
        move(South)
        return 50
    if 82 in positions:
        move(West)
        move(North)
        return 82
    if 99 in positions:
        move(North)
        move(North)
        return 99
    if 35 in positions:
        move(South)
        move(South)
        return 35
    if 52 in positions:
        move(East)
        move(South)
        return 52
    if 84 in positions:
        move(East)
        move(North)
        return 84
    if 69 in positions:
        move(East)
        move(East)
        return 69
    if 64 in positions:
        move(West)
        move(West)
        move(West)
        return 64
    if 81 in positions:
        move(West)
        move(West)
        move(North)
        return 81
    if 49 in positions:
        move(West)
        move(West)
        move(South)
        return 49
    if 34 in positions:
        move(West)
        move(South)
        move(South)
        return 34
    if 98 in positions:
        move(West)
        move(North)
        move(North)
        return 98
    if 115 in positions:
        move(North)
        move(North)
        move(North)
        return 115
    if 19 in positions:
        move(South)
        move(South)
        move(South)
        return 19
    if 36 in positions:
        move(East)
        move(South)
        move(South)
        return 36
    if 100 in positions:
        move(East)
        move(North)
        move(North)
        return 100
    if 85 in positions:
        move(East)
        move(East)
        move(North)
        return 85
    if 53 in positions:
        move(East)
        move(East)
        move(South)
        return 53
    if 70 in positions:
        move(East)
        move(East)
        move(East)
        return 70
    return -1

def gnr_67(positions, ready, now):
    if 66 in positions:
        if ready[66] <= now:
            move(West)
            return 66
    if 83 in positions:
        if ready[83] <= now:
            move(North)
            return 83
    if 51 in positions:
        if ready[51] <= now:
            move(South)
            return 51
    if 68 in positions:
        if ready[68] <= now:
            move(East)
            return 68
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(West)
            return 65
    if 50 in positions:
        if ready[50] <= now:
            move(West)
            move(South)
            return 50
    if 82 in positions:
        if ready[82] <= now:
            move(West)
            move(North)
            return 82
    if 99 in positions:
        if ready[99] <= now:
            move(North)
            move(North)
            return 99
    if 35 in positions:
        if ready[35] <= now:
            move(South)
            move(South)
            return 35
    if 52 in positions:
        if ready[52] <= now:
            move(East)
            move(South)
            return 52
    if 84 in positions:
        if ready[84] <= now:
            move(East)
            move(North)
            return 84
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(East)
            return 69
    if 64 in positions:
        if ready[64] <= now:
            move(West)
            move(West)
            move(West)
            return 64
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(West)
            move(North)
            return 81
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(West)
            move(South)
            return 49
    if 34 in positions:
        if ready[34] <= now:
            move(West)
            move(South)
            move(South)
            return 34
    if 98 in positions:
        if ready[98] <= now:
            move(West)
            move(North)
            move(North)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(North)
            move(North)
            move(North)
            return 115
    if 19 in positions:
        if ready[19] <= now:
            move(South)
            move(South)
            move(South)
            return 19
    if 36 in positions:
        if ready[36] <= now:
            move(East)
            move(South)
            move(South)
            return 36
    if 100 in positions:
        if ready[100] <= now:
            move(East)
            move(North)
            move(North)
            return 100
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(East)
            move(North)
            return 85
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(East)
            move(South)
            return 53
    if 70 in positions:
        if ready[70] <= now:
            move(East)
            move(East)
            move(East)
            return 70
    return -1

def gn_68(positions):
    if 67 in positions:
        move(West)
        return 67
    if 52 in positions:
        move(South)
        return 52
    if 84 in positions:
        move(North)
        return 84
    if 69 in positions:
        move(East)
        return 69
    if 66 in positions:
        move(West)
        move(West)
        return 66
    if 83 in positions:
        move(West)
        move(North)
        return 83
    if 51 in positions:
        move(West)
        move(South)
        return 51
    if 36 in positions:
        move(South)
        move(South)
        return 36
    if 100 in positions:
        move(North)
        move(North)
        return 100
    if 85 in positions:
        move(East)
        move(North)
        return 85
    if 53 in positions:
        move(East)
        move(South)
        return 53
    if 70 in positions:
        move(East)
        move(East)
        return 70
    if 65 in positions:
        move(West)
        move(West)
        move(West)
        return 65
    if 50 in positions:
        move(West)
        move(West)
        move(South)
        return 50
    if 82 in positions:
        move(West)
        move(West)
        move(North)
        return 82
    if 99 in positions:
        move(West)
        move(North)
        move(North)
        return 99
    if 35 in positions:
        move(West)
        move(South)
        move(South)
        return 35
    if 20 in positions:
        move(South)
        move(South)
        move(South)
        return 20
    if 116 in positions:
        move(North)
        move(North)
        move(North)
        return 116
    if 101 in positions:
        move(East)
        move(North)
        move(North)
        return 101
    if 37 in positions:
        move(East)
        move(South)
        move(South)
        return 37
    if 54 in positions:
        move(East)
        move(East)
        move(South)
        return 54
    if 86 in positions:
        move(East)
        move(East)
        move(North)
        return 86
    if 71 in positions:
        move(East)
        move(East)
        move(East)
        return 71
    return -1

def gnr_68(positions, ready, now):
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            return 67
    if 52 in positions:
        if ready[52] <= now:
            move(South)
            return 52
    if 84 in positions:
        if ready[84] <= now:
            move(North)
            return 84
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            return 69
    if 66 in positions:
        if ready[66] <= now:
            move(West)
            move(West)
            return 66
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(North)
            return 83
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(South)
            return 51
    if 36 in positions:
        if ready[36] <= now:
            move(South)
            move(South)
            return 36
    if 100 in positions:
        if ready[100] <= now:
            move(North)
            move(North)
            return 100
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(North)
            return 85
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(South)
            return 53
    if 70 in positions:
        if ready[70] <= now:
            move(East)
            move(East)
            return 70
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(West)
            move(West)
            return 65
    if 50 in positions:
        if ready[50] <= now:
            move(West)
            move(West)
            move(South)
            return 50
    if 82 in positions:
        if ready[82] <= now:
            move(West)
            move(West)
            move(North)
            return 82
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(North)
            move(North)
            return 99
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(South)
            move(South)
            return 35
    if 20 in positions:
        if ready[20] <= now:
            move(South)
            move(South)
            move(South)
            return 20
    if 116 in positions:
        if ready[116] <= now:
            move(North)
            move(North)
            move(North)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(North)
            move(North)
            return 101
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(South)
            move(South)
            return 37
    if 54 in positions:
        if ready[54] <= now:
            move(East)
            move(East)
            move(South)
            return 54
    if 86 in positions:
        if ready[86] <= now:
            move(East)
            move(East)
            move(North)
            return 86
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(East)
            move(East)
            return 71
    return -1

def gn_69(positions):
    if 68 in positions:
        move(West)
        return 68
    if 85 in positions:
        move(North)
        return 85
    if 53 in positions:
        move(South)
        return 53
    if 70 in positions:
        move(East)
        return 70
    if 67 in positions:
        move(West)
        move(West)
        return 67
    if 52 in positions:
        move(West)
        move(South)
        return 52
    if 84 in positions:
        move(West)
        move(North)
        return 84
    if 101 in positions:
        move(North)
        move(North)
        return 101
    if 37 in positions:
        move(South)
        move(South)
        return 37
    if 54 in positions:
        move(East)
        move(South)
        return 54
    if 86 in positions:
        move(East)
        move(North)
        return 86
    if 71 in positions:
        move(East)
        move(East)
        return 71
    if 64 in positions:
        move(East)
        move(East)
        move(East)
        return 64
    if 66 in positions:
        move(West)
        move(West)
        move(West)
        return 66
    if 83 in positions:
        move(West)
        move(West)
        move(North)
        return 83
    if 51 in positions:
        move(West)
        move(West)
        move(South)
        return 51
    if 36 in positions:
        move(West)
        move(South)
        move(South)
        return 36
    if 100 in positions:
        move(West)
        move(North)
        move(North)
        return 100
    if 117 in positions:
        move(North)
        move(North)
        move(North)
        return 117
    if 21 in positions:
        move(South)
        move(South)
        move(South)
        return 21
    if 38 in positions:
        move(East)
        move(South)
        move(South)
        return 38
    if 102 in positions:
        move(East)
        move(North)
        move(North)
        return 102
    if 87 in positions:
        move(East)
        move(East)
        move(North)
        return 87
    if 55 in positions:
        move(East)
        move(East)
        move(South)
        return 55
    return -1

def gnr_69(positions, ready, now):
    if 68 in positions:
        if ready[68] <= now:
            move(West)
            return 68
    if 85 in positions:
        if ready[85] <= now:
            move(North)
            return 85
    if 53 in positions:
        if ready[53] <= now:
            move(South)
            return 53
    if 70 in positions:
        if ready[70] <= now:
            move(East)
            return 70
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(West)
            return 67
    if 52 in positions:
        if ready[52] <= now:
            move(West)
            move(South)
            return 52
    if 84 in positions:
        if ready[84] <= now:
            move(West)
            move(North)
            return 84
    if 101 in positions:
        if ready[101] <= now:
            move(North)
            move(North)
            return 101
    if 37 in positions:
        if ready[37] <= now:
            move(South)
            move(South)
            return 37
    if 54 in positions:
        if ready[54] <= now:
            move(East)
            move(South)
            return 54
    if 86 in positions:
        if ready[86] <= now:
            move(East)
            move(North)
            return 86
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(East)
            return 71
    if 64 in positions:
        if ready[64] <= now:
            move(East)
            move(East)
            move(East)
            return 64
    if 66 in positions:
        if ready[66] <= now:
            move(West)
            move(West)
            move(West)
            return 66
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(West)
            move(North)
            return 83
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(West)
            move(South)
            return 51
    if 36 in positions:
        if ready[36] <= now:
            move(West)
            move(South)
            move(South)
            return 36
    if 100 in positions:
        if ready[100] <= now:
            move(West)
            move(North)
            move(North)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(North)
            move(North)
            move(North)
            return 117
    if 21 in positions:
        if ready[21] <= now:
            move(South)
            move(South)
            move(South)
            return 21
    if 38 in positions:
        if ready[38] <= now:
            move(East)
            move(South)
            move(South)
            return 38
    if 102 in positions:
        if ready[102] <= now:
            move(East)
            move(North)
            move(North)
            return 102
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(East)
            move(North)
            return 87
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(East)
            move(South)
            return 55
    return -1

def gn_70(positions):
    if 69 in positions:
        move(West)
        return 69
    if 54 in positions:
        move(South)
        return 54
    if 86 in positions:
        move(North)
        return 86
    if 71 in positions:
        move(East)
        return 71
    if 64 in positions:
        move(East)
        move(East)
        return 64
    if 68 in positions:
        move(West)
        move(West)
        return 68
    if 85 in positions:
        move(West)
        move(North)
        return 85
    if 53 in positions:
        move(West)
        move(South)
        return 53
    if 38 in positions:
        move(South)
        move(South)
        return 38
    if 102 in positions:
        move(North)
        move(North)
        return 102
    if 87 in positions:
        move(East)
        move(North)
        return 87
    if 55 in positions:
        move(East)
        move(South)
        return 55
    if 48 in positions:
        move(East)
        move(East)
        move(South)
        return 48
    if 80 in positions:
        move(East)
        move(East)
        move(North)
        return 80
    if 65 in positions:
        move(East)
        move(East)
        move(East)
        return 65
    if 67 in positions:
        move(West)
        move(West)
        move(West)
        return 67
    if 52 in positions:
        move(West)
        move(West)
        move(South)
        return 52
    if 84 in positions:
        move(West)
        move(West)
        move(North)
        return 84
    if 101 in positions:
        move(West)
        move(North)
        move(North)
        return 101
    if 37 in positions:
        move(West)
        move(South)
        move(South)
        return 37
    if 22 in positions:
        move(South)
        move(South)
        move(South)
        return 22
    if 118 in positions:
        move(North)
        move(North)
        move(North)
        return 118
    if 103 in positions:
        move(East)
        move(North)
        move(North)
        return 103
    if 39 in positions:
        move(East)
        move(South)
        move(South)
        return 39
    return -1

def gnr_70(positions, ready, now):
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            return 69
    if 54 in positions:
        if ready[54] <= now:
            move(South)
            return 54
    if 86 in positions:
        if ready[86] <= now:
            move(North)
            return 86
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            return 71
    if 64 in positions:
        if ready[64] <= now:
            move(East)
            move(East)
            return 64
    if 68 in positions:
        if ready[68] <= now:
            move(West)
            move(West)
            return 68
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(North)
            return 85
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(South)
            return 53
    if 38 in positions:
        if ready[38] <= now:
            move(South)
            move(South)
            return 38
    if 102 in positions:
        if ready[102] <= now:
            move(North)
            move(North)
            return 102
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(North)
            return 87
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(South)
            return 55
    if 48 in positions:
        if ready[48] <= now:
            move(East)
            move(East)
            move(South)
            return 48
    if 80 in positions:
        if ready[80] <= now:
            move(East)
            move(East)
            move(North)
            return 80
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(East)
            move(East)
            return 65
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(West)
            move(West)
            return 67
    if 52 in positions:
        if ready[52] <= now:
            move(West)
            move(West)
            move(South)
            return 52
    if 84 in positions:
        if ready[84] <= now:
            move(West)
            move(West)
            move(North)
            return 84
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(North)
            move(North)
            return 101
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(South)
            move(South)
            return 37
    if 22 in positions:
        if ready[22] <= now:
            move(South)
            move(South)
            move(South)
            return 22
    if 118 in positions:
        if ready[118] <= now:
            move(North)
            move(North)
            move(North)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(North)
            move(North)
            return 103
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(South)
            move(South)
            return 39
    return -1

def gn_71(positions):
    if 64 in positions:
        move(East)
        return 64
    if 70 in positions:
        move(West)
        return 70
    if 87 in positions:
        move(North)
        return 87
    if 55 in positions:
        move(South)
        return 55
    if 48 in positions:
        move(East)
        move(South)
        return 48
    if 80 in positions:
        move(East)
        move(North)
        return 80
    if 65 in positions:
        move(East)
        move(East)
        return 65
    if 69 in positions:
        move(West)
        move(West)
        return 69
    if 54 in positions:
        move(West)
        move(South)
        return 54
    if 86 in positions:
        move(West)
        move(North)
        return 86
    if 103 in positions:
        move(North)
        move(North)
        return 103
    if 39 in positions:
        move(South)
        move(South)
        return 39
    if 32 in positions:
        move(East)
        move(South)
        move(South)
        return 32
    if 96 in positions:
        move(East)
        move(North)
        move(North)
        return 96
    if 81 in positions:
        move(East)
        move(East)
        move(North)
        return 81
    if 49 in positions:
        move(East)
        move(East)
        move(South)
        return 49
    if 66 in positions:
        move(East)
        move(East)
        move(East)
        return 66
    if 68 in positions:
        move(West)
        move(West)
        move(West)
        return 68
    if 85 in positions:
        move(West)
        move(West)
        move(North)
        return 85
    if 53 in positions:
        move(West)
        move(West)
        move(South)
        return 53
    if 38 in positions:
        move(West)
        move(South)
        move(South)
        return 38
    if 102 in positions:
        move(West)
        move(North)
        move(North)
        return 102
    if 119 in positions:
        move(North)
        move(North)
        move(North)
        return 119
    if 23 in positions:
        move(South)
        move(South)
        move(South)
        return 23
    return -1

def gnr_71(positions, ready, now):
    if 64 in positions:
        if ready[64] <= now:
            move(East)
            return 64
    if 70 in positions:
        if ready[70] <= now:
            move(West)
            return 70
    if 87 in positions:
        if ready[87] <= now:
            move(North)
            return 87
    if 55 in positions:
        if ready[55] <= now:
            move(South)
            return 55
    if 48 in positions:
        if ready[48] <= now:
            move(East)
            move(South)
            return 48
    if 80 in positions:
        if ready[80] <= now:
            move(East)
            move(North)
            return 80
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(East)
            return 65
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(West)
            return 69
    if 54 in positions:
        if ready[54] <= now:
            move(West)
            move(South)
            return 54
    if 86 in positions:
        if ready[86] <= now:
            move(West)
            move(North)
            return 86
    if 103 in positions:
        if ready[103] <= now:
            move(North)
            move(North)
            return 103
    if 39 in positions:
        if ready[39] <= now:
            move(South)
            move(South)
            return 39
    if 32 in positions:
        if ready[32] <= now:
            move(East)
            move(South)
            move(South)
            return 32
    if 96 in positions:
        if ready[96] <= now:
            move(East)
            move(North)
            move(North)
            return 96
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(East)
            move(North)
            return 81
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(East)
            move(South)
            return 49
    if 66 in positions:
        if ready[66] <= now:
            move(East)
            move(East)
            move(East)
            return 66
    if 68 in positions:
        if ready[68] <= now:
            move(West)
            move(West)
            move(West)
            return 68
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(West)
            move(North)
            return 85
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(West)
            move(South)
            return 53
    if 38 in positions:
        if ready[38] <= now:
            move(West)
            move(South)
            move(South)
            return 38
    if 102 in positions:
        if ready[102] <= now:
            move(West)
            move(North)
            move(North)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(North)
            move(North)
            move(North)
            return 119
    if 23 in positions:
        if ready[23] <= now:
            move(South)
            move(South)
            move(South)
            return 23
    return -1

def gn_80(positions):
    if 64 in positions:
        move(South)
        return 64
    if 96 in positions:
        move(North)
        return 96
    if 81 in positions:
        move(East)
        return 81
    if 87 in positions:
        move(West)
        return 87
    if 48 in positions:
        move(South)
        move(South)
        return 48
    if 112 in positions:
        move(North)
        move(North)
        return 112
    if 97 in positions:
        move(East)
        move(North)
        return 97
    if 65 in positions:
        move(East)
        move(South)
        return 65
    if 82 in positions:
        move(East)
        move(East)
        return 82
    if 86 in positions:
        move(West)
        move(West)
        return 86
    if 103 in positions:
        move(West)
        move(North)
        return 103
    if 71 in positions:
        move(West)
        move(South)
        return 71
    if 0 in positions:
        move(North)
        move(North)
        move(North)
        return 0
    if 32 in positions:
        move(South)
        move(South)
        move(South)
        return 32
    if 113 in positions:
        move(East)
        move(North)
        move(North)
        return 113
    if 49 in positions:
        move(East)
        move(South)
        move(South)
        return 49
    if 66 in positions:
        move(East)
        move(East)
        move(South)
        return 66
    if 98 in positions:
        move(East)
        move(East)
        move(North)
        return 98
    if 83 in positions:
        move(East)
        move(East)
        move(East)
        return 83
    if 85 in positions:
        move(West)
        move(West)
        move(West)
        return 85
    if 70 in positions:
        move(West)
        move(West)
        move(South)
        return 70
    if 102 in positions:
        move(West)
        move(West)
        move(North)
        return 102
    if 119 in positions:
        move(West)
        move(North)
        move(North)
        return 119
    if 55 in positions:
        move(West)
        move(South)
        move(South)
        return 55
    return -1

def gnr_80(positions, ready, now):
    if 64 in positions:
        if ready[64] <= now:
            move(South)
            return 64
    if 96 in positions:
        if ready[96] <= now:
            move(North)
            return 96
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            return 81
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            return 87
    if 48 in positions:
        if ready[48] <= now:
            move(South)
            move(South)
            return 48
    if 112 in positions:
        if ready[112] <= now:
            move(North)
            move(North)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(North)
            return 97
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(South)
            return 65
    if 82 in positions:
        if ready[82] <= now:
            move(East)
            move(East)
            return 82
    if 86 in positions:
        if ready[86] <= now:
            move(West)
            move(West)
            return 86
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(North)
            return 103
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(South)
            return 71
    if 0 in positions:
        if ready[0] <= now:
            move(North)
            move(North)
            move(North)
            return 0
    if 32 in positions:
        if ready[32] <= now:
            move(South)
            move(South)
            move(South)
            return 32
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(North)
            move(North)
            return 113
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(South)
            move(South)
            return 49
    if 66 in positions:
        if ready[66] <= now:
            move(East)
            move(East)
            move(South)
            return 66
    if 98 in positions:
        if ready[98] <= now:
            move(East)
            move(East)
            move(North)
            return 98
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(East)
            move(East)
            return 83
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(West)
            move(West)
            return 85
    if 70 in positions:
        if ready[70] <= now:
            move(West)
            move(West)
            move(South)
            return 70
    if 102 in positions:
        if ready[102] <= now:
            move(West)
            move(West)
            move(North)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(North)
            move(North)
            return 119
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(South)
            move(South)
            return 55
    return -1

def gn_81(positions):
    if 80 in positions:
        move(West)
        return 80
    if 97 in positions:
        move(North)
        return 97
    if 65 in positions:
        move(South)
        return 65
    if 82 in positions:
        move(East)
        return 82
    if 64 in positions:
        move(West)
        move(South)
        return 64
    if 96 in positions:
        move(West)
        move(North)
        return 96
    if 113 in positions:
        move(North)
        move(North)
        return 113
    if 49 in positions:
        move(South)
        move(South)
        return 49
    if 66 in positions:
        move(East)
        move(South)
        return 66
    if 98 in positions:
        move(East)
        move(North)
        return 98
    if 83 in positions:
        move(East)
        move(East)
        return 83
    if 87 in positions:
        move(West)
        move(West)
        return 87
    if 48 in positions:
        move(West)
        move(South)
        move(South)
        return 48
    if 112 in positions:
        move(West)
        move(North)
        move(North)
        return 112
    if 33 in positions:
        move(South)
        move(South)
        move(South)
        return 33
    if 1 in positions:
        move(North)
        move(North)
        move(North)
        return 1
    if 50 in positions:
        move(East)
        move(South)
        move(South)
        return 50
    if 114 in positions:
        move(East)
        move(North)
        move(North)
        return 114
    if 99 in positions:
        move(East)
        move(East)
        move(North)
        return 99
    if 67 in positions:
        move(East)
        move(East)
        move(South)
        return 67
    if 84 in positions:
        move(East)
        move(East)
        move(East)
        return 84
    if 86 in positions:
        move(West)
        move(West)
        move(West)
        return 86
    if 103 in positions:
        move(West)
        move(West)
        move(North)
        return 103
    if 71 in positions:
        move(West)
        move(West)
        move(South)
        return 71
    return -1

def gnr_81(positions, ready, now):
    if 80 in positions:
        if ready[80] <= now:
            move(West)
            return 80
    if 97 in positions:
        if ready[97] <= now:
            move(North)
            return 97
    if 65 in positions:
        if ready[65] <= now:
            move(South)
            return 65
    if 82 in positions:
        if ready[82] <= now:
            move(East)
            return 82
    if 64 in positions:
        if ready[64] <= now:
            move(West)
            move(South)
            return 64
    if 96 in positions:
        if ready[96] <= now:
            move(West)
            move(North)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(North)
            move(North)
            return 113
    if 49 in positions:
        if ready[49] <= now:
            move(South)
            move(South)
            return 49
    if 66 in positions:
        if ready[66] <= now:
            move(East)
            move(South)
            return 66
    if 98 in positions:
        if ready[98] <= now:
            move(East)
            move(North)
            return 98
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(East)
            return 83
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(West)
            return 87
    if 48 in positions:
        if ready[48] <= now:
            move(West)
            move(South)
            move(South)
            return 48
    if 112 in positions:
        if ready[112] <= now:
            move(West)
            move(North)
            move(North)
            return 112
    if 33 in positions:
        if ready[33] <= now:
            move(South)
            move(South)
            move(South)
            return 33
    if 1 in positions:
        if ready[1] <= now:
            move(North)
            move(North)
            move(North)
            return 1
    if 50 in positions:
        if ready[50] <= now:
            move(East)
            move(South)
            move(South)
            return 50
    if 114 in positions:
        if ready[114] <= now:
            move(East)
            move(North)
            move(North)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(East)
            move(North)
            return 99
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(East)
            move(South)
            return 67
    if 84 in positions:
        if ready[84] <= now:
            move(East)
            move(East)
            move(East)
            return 84
    if 86 in positions:
        if ready[86] <= now:
            move(West)
            move(West)
            move(West)
            return 86
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(West)
            move(North)
            return 103
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(West)
            move(South)
            return 71
    return -1

def gn_82(positions):
    if 81 in positions:
        move(West)
        return 81
    if 66 in positions:
        move(South)
        return 66
    if 98 in positions:
        move(North)
        return 98
    if 83 in positions:
        move(East)
        return 83
    if 80 in positions:
        move(West)
        move(West)
        return 80
    if 97 in positions:
        move(West)
        move(North)
        return 97
    if 65 in positions:
        move(West)
        move(South)
        return 65
    if 50 in positions:
        move(South)
        move(South)
        return 50
    if 114 in positions:
        move(North)
        move(North)
        return 114
    if 99 in positions:
        move(East)
        move(North)
        return 99
    if 67 in positions:
        move(East)
        move(South)
        return 67
    if 84 in positions:
        move(East)
        move(East)
        return 84
    if 64 in positions:
        move(West)
        move(West)
        move(South)
        return 64
    if 96 in positions:
        move(West)
        move(West)
        move(North)
        return 96
    if 113 in positions:
        move(West)
        move(North)
        move(North)
        return 113
    if 49 in positions:
        move(West)
        move(South)
        move(South)
        return 49
    if 2 in positions:
        move(North)
        move(North)
        move(North)
        return 2
    if 34 in positions:
        move(South)
        move(South)
        move(South)
        return 34
    if 115 in positions:
        move(East)
        move(North)
        move(North)
        return 115
    if 51 in positions:
        move(East)
        move(South)
        move(South)
        return 51
    if 68 in positions:
        move(East)
        move(East)
        move(South)
        return 68
    if 100 in positions:
        move(East)
        move(East)
        move(North)
        return 100
    if 85 in positions:
        move(East)
        move(East)
        move(East)
        return 85
    if 87 in positions:
        move(West)
        move(West)
        move(West)
        return 87
    return -1

def gnr_82(positions, ready, now):
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            return 81
    if 66 in positions:
        if ready[66] <= now:
            move(South)
            return 66
    if 98 in positions:
        if ready[98] <= now:
            move(North)
            return 98
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            return 83
    if 80 in positions:
        if ready[80] <= now:
            move(West)
            move(West)
            return 80
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(North)
            return 97
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(South)
            return 65
    if 50 in positions:
        if ready[50] <= now:
            move(South)
            move(South)
            return 50
    if 114 in positions:
        if ready[114] <= now:
            move(North)
            move(North)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(North)
            return 99
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(South)
            return 67
    if 84 in positions:
        if ready[84] <= now:
            move(East)
            move(East)
            return 84
    if 64 in positions:
        if ready[64] <= now:
            move(West)
            move(West)
            move(South)
            return 64
    if 96 in positions:
        if ready[96] <= now:
            move(West)
            move(West)
            move(North)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(North)
            move(North)
            return 113
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(South)
            move(South)
            return 49
    if 2 in positions:
        if ready[2] <= now:
            move(North)
            move(North)
            move(North)
            return 2
    if 34 in positions:
        if ready[34] <= now:
            move(South)
            move(South)
            move(South)
            return 34
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(North)
            move(North)
            return 115
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(South)
            move(South)
            return 51
    if 68 in positions:
        if ready[68] <= now:
            move(East)
            move(East)
            move(South)
            return 68
    if 100 in positions:
        if ready[100] <= now:
            move(East)
            move(East)
            move(North)
            return 100
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(East)
            move(East)
            return 85
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(West)
            move(West)
            return 87
    return -1

def gn_83(positions):
    if 82 in positions:
        move(West)
        return 82
    if 99 in positions:
        move(North)
        return 99
    if 67 in positions:
        move(South)
        return 67
    if 84 in positions:
        move(East)
        return 84
    if 81 in positions:
        move(West)
        move(West)
        return 81
    if 66 in positions:
        move(West)
        move(South)
        return 66
    if 98 in positions:
        move(West)
        move(North)
        return 98
    if 115 in positions:
        move(North)
        move(North)
        return 115
    if 51 in positions:
        move(South)
        move(South)
        return 51
    if 68 in positions:
        move(East)
        move(South)
        return 68
    if 100 in positions:
        move(East)
        move(North)
        return 100
    if 85 in positions:
        move(East)
        move(East)
        return 85
    if 80 in positions:
        move(West)
        move(West)
        move(West)
        return 80
    if 97 in positions:
        move(West)
        move(West)
        move(North)
        return 97
    if 65 in positions:
        move(West)
        move(West)
        move(South)
        return 65
    if 50 in positions:
        move(West)
        move(South)
        move(South)
        return 50
    if 114 in positions:
        move(West)
        move(North)
        move(North)
        return 114
    if 35 in positions:
        move(South)
        move(South)
        move(South)
        return 35
    if 3 in positions:
        move(North)
        move(North)
        move(North)
        return 3
    if 52 in positions:
        move(East)
        move(South)
        move(South)
        return 52
    if 116 in positions:
        move(East)
        move(North)
        move(North)
        return 116
    if 101 in positions:
        move(East)
        move(East)
        move(North)
        return 101
    if 69 in positions:
        move(East)
        move(East)
        move(South)
        return 69
    if 86 in positions:
        move(East)
        move(East)
        move(East)
        return 86
    return -1

def gnr_83(positions, ready, now):
    if 82 in positions:
        if ready[82] <= now:
            move(West)
            return 82
    if 99 in positions:
        if ready[99] <= now:
            move(North)
            return 99
    if 67 in positions:
        if ready[67] <= now:
            move(South)
            return 67
    if 84 in positions:
        if ready[84] <= now:
            move(East)
            return 84
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(West)
            return 81
    if 66 in positions:
        if ready[66] <= now:
            move(West)
            move(South)
            return 66
    if 98 in positions:
        if ready[98] <= now:
            move(West)
            move(North)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(North)
            move(North)
            return 115
    if 51 in positions:
        if ready[51] <= now:
            move(South)
            move(South)
            return 51
    if 68 in positions:
        if ready[68] <= now:
            move(East)
            move(South)
            return 68
    if 100 in positions:
        if ready[100] <= now:
            move(East)
            move(North)
            return 100
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(East)
            return 85
    if 80 in positions:
        if ready[80] <= now:
            move(West)
            move(West)
            move(West)
            return 80
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(West)
            move(North)
            return 97
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(West)
            move(South)
            return 65
    if 50 in positions:
        if ready[50] <= now:
            move(West)
            move(South)
            move(South)
            return 50
    if 114 in positions:
        if ready[114] <= now:
            move(West)
            move(North)
            move(North)
            return 114
    if 35 in positions:
        if ready[35] <= now:
            move(South)
            move(South)
            move(South)
            return 35
    if 3 in positions:
        if ready[3] <= now:
            move(North)
            move(North)
            move(North)
            return 3
    if 52 in positions:
        if ready[52] <= now:
            move(East)
            move(South)
            move(South)
            return 52
    if 116 in positions:
        if ready[116] <= now:
            move(East)
            move(North)
            move(North)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(East)
            move(North)
            return 101
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(East)
            move(South)
            return 69
    if 86 in positions:
        if ready[86] <= now:
            move(East)
            move(East)
            move(East)
            return 86
    return -1

def gn_84(positions):
    if 83 in positions:
        move(West)
        return 83
    if 68 in positions:
        move(South)
        return 68
    if 100 in positions:
        move(North)
        return 100
    if 85 in positions:
        move(East)
        return 85
    if 82 in positions:
        move(West)
        move(West)
        return 82
    if 99 in positions:
        move(West)
        move(North)
        return 99
    if 67 in positions:
        move(West)
        move(South)
        return 67
    if 52 in positions:
        move(South)
        move(South)
        return 52
    if 116 in positions:
        move(North)
        move(North)
        return 116
    if 101 in positions:
        move(East)
        move(North)
        return 101
    if 69 in positions:
        move(East)
        move(South)
        return 69
    if 86 in positions:
        move(East)
        move(East)
        return 86
    if 81 in positions:
        move(West)
        move(West)
        move(West)
        return 81
    if 66 in positions:
        move(West)
        move(West)
        move(South)
        return 66
    if 98 in positions:
        move(West)
        move(West)
        move(North)
        return 98
    if 115 in positions:
        move(West)
        move(North)
        move(North)
        return 115
    if 51 in positions:
        move(West)
        move(South)
        move(South)
        return 51
    if 4 in positions:
        move(North)
        move(North)
        move(North)
        return 4
    if 36 in positions:
        move(South)
        move(South)
        move(South)
        return 36
    if 117 in positions:
        move(East)
        move(North)
        move(North)
        return 117
    if 53 in positions:
        move(East)
        move(South)
        move(South)
        return 53
    if 70 in positions:
        move(East)
        move(East)
        move(South)
        return 70
    if 102 in positions:
        move(East)
        move(East)
        move(North)
        return 102
    if 87 in positions:
        move(East)
        move(East)
        move(East)
        return 87
    return -1

def gnr_84(positions, ready, now):
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            return 83
    if 68 in positions:
        if ready[68] <= now:
            move(South)
            return 68
    if 100 in positions:
        if ready[100] <= now:
            move(North)
            return 100
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            return 85
    if 82 in positions:
        if ready[82] <= now:
            move(West)
            move(West)
            return 82
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(North)
            return 99
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(South)
            return 67
    if 52 in positions:
        if ready[52] <= now:
            move(South)
            move(South)
            return 52
    if 116 in positions:
        if ready[116] <= now:
            move(North)
            move(North)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(North)
            return 101
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(South)
            return 69
    if 86 in positions:
        if ready[86] <= now:
            move(East)
            move(East)
            return 86
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(West)
            move(West)
            return 81
    if 66 in positions:
        if ready[66] <= now:
            move(West)
            move(West)
            move(South)
            return 66
    if 98 in positions:
        if ready[98] <= now:
            move(West)
            move(West)
            move(North)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(North)
            move(North)
            return 115
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(South)
            move(South)
            return 51
    if 4 in positions:
        if ready[4] <= now:
            move(North)
            move(North)
            move(North)
            return 4
    if 36 in positions:
        if ready[36] <= now:
            move(South)
            move(South)
            move(South)
            return 36
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(North)
            move(North)
            return 117
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(South)
            move(South)
            return 53
    if 70 in positions:
        if ready[70] <= now:
            move(East)
            move(East)
            move(South)
            return 70
    if 102 in positions:
        if ready[102] <= now:
            move(East)
            move(East)
            move(North)
            return 102
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(East)
            move(East)
            return 87
    return -1

def gn_85(positions):
    if 84 in positions:
        move(West)
        return 84
    if 101 in positions:
        move(North)
        return 101
    if 69 in positions:
        move(South)
        return 69
    if 86 in positions:
        move(East)
        return 86
    if 83 in positions:
        move(West)
        move(West)
        return 83
    if 68 in positions:
        move(West)
        move(South)
        return 68
    if 100 in positions:
        move(West)
        move(North)
        return 100
    if 117 in positions:
        move(North)
        move(North)
        return 117
    if 53 in positions:
        move(South)
        move(South)
        return 53
    if 70 in positions:
        move(East)
        move(South)
        return 70
    if 102 in positions:
        move(East)
        move(North)
        return 102
    if 87 in positions:
        move(East)
        move(East)
        return 87
    if 80 in positions:
        move(East)
        move(East)
        move(East)
        return 80
    if 82 in positions:
        move(West)
        move(West)
        move(West)
        return 82
    if 99 in positions:
        move(West)
        move(West)
        move(North)
        return 99
    if 67 in positions:
        move(West)
        move(West)
        move(South)
        return 67
    if 52 in positions:
        move(West)
        move(South)
        move(South)
        return 52
    if 116 in positions:
        move(West)
        move(North)
        move(North)
        return 116
    if 37 in positions:
        move(South)
        move(South)
        move(South)
        return 37
    if 5 in positions:
        move(North)
        move(North)
        move(North)
        return 5
    if 54 in positions:
        move(East)
        move(South)
        move(South)
        return 54
    if 118 in positions:
        move(East)
        move(North)
        move(North)
        return 118
    if 103 in positions:
        move(East)
        move(East)
        move(North)
        return 103
    if 71 in positions:
        move(East)
        move(East)
        move(South)
        return 71
    return -1

def gnr_85(positions, ready, now):
    if 84 in positions:
        if ready[84] <= now:
            move(West)
            return 84
    if 101 in positions:
        if ready[101] <= now:
            move(North)
            return 101
    if 69 in positions:
        if ready[69] <= now:
            move(South)
            return 69
    if 86 in positions:
        if ready[86] <= now:
            move(East)
            return 86
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(West)
            return 83
    if 68 in positions:
        if ready[68] <= now:
            move(West)
            move(South)
            return 68
    if 100 in positions:
        if ready[100] <= now:
            move(West)
            move(North)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(North)
            move(North)
            return 117
    if 53 in positions:
        if ready[53] <= now:
            move(South)
            move(South)
            return 53
    if 70 in positions:
        if ready[70] <= now:
            move(East)
            move(South)
            return 70
    if 102 in positions:
        if ready[102] <= now:
            move(East)
            move(North)
            return 102
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(East)
            return 87
    if 80 in positions:
        if ready[80] <= now:
            move(East)
            move(East)
            move(East)
            return 80
    if 82 in positions:
        if ready[82] <= now:
            move(West)
            move(West)
            move(West)
            return 82
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(West)
            move(North)
            return 99
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(West)
            move(South)
            return 67
    if 52 in positions:
        if ready[52] <= now:
            move(West)
            move(South)
            move(South)
            return 52
    if 116 in positions:
        if ready[116] <= now:
            move(West)
            move(North)
            move(North)
            return 116
    if 37 in positions:
        if ready[37] <= now:
            move(South)
            move(South)
            move(South)
            return 37
    if 5 in positions:
        if ready[5] <= now:
            move(North)
            move(North)
            move(North)
            return 5
    if 54 in positions:
        if ready[54] <= now:
            move(East)
            move(South)
            move(South)
            return 54
    if 118 in positions:
        if ready[118] <= now:
            move(East)
            move(North)
            move(North)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(East)
            move(North)
            return 103
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(East)
            move(South)
            return 71
    return -1

def gn_86(positions):
    if 85 in positions:
        move(West)
        return 85
    if 70 in positions:
        move(South)
        return 70
    if 102 in positions:
        move(North)
        return 102
    if 87 in positions:
        move(East)
        return 87
    if 80 in positions:
        move(East)
        move(East)
        return 80
    if 84 in positions:
        move(West)
        move(West)
        return 84
    if 101 in positions:
        move(West)
        move(North)
        return 101
    if 69 in positions:
        move(West)
        move(South)
        return 69
    if 54 in positions:
        move(South)
        move(South)
        return 54
    if 118 in positions:
        move(North)
        move(North)
        return 118
    if 103 in positions:
        move(East)
        move(North)
        return 103
    if 71 in positions:
        move(East)
        move(South)
        return 71
    if 64 in positions:
        move(East)
        move(East)
        move(South)
        return 64
    if 96 in positions:
        move(East)
        move(East)
        move(North)
        return 96
    if 81 in positions:
        move(East)
        move(East)
        move(East)
        return 81
    if 83 in positions:
        move(West)
        move(West)
        move(West)
        return 83
    if 68 in positions:
        move(West)
        move(West)
        move(South)
        return 68
    if 100 in positions:
        move(West)
        move(West)
        move(North)
        return 100
    if 117 in positions:
        move(West)
        move(North)
        move(North)
        return 117
    if 53 in positions:
        move(West)
        move(South)
        move(South)
        return 53
    if 6 in positions:
        move(North)
        move(North)
        move(North)
        return 6
    if 38 in positions:
        move(South)
        move(South)
        move(South)
        return 38
    if 119 in positions:
        move(East)
        move(North)
        move(North)
        return 119
    if 55 in positions:
        move(East)
        move(South)
        move(South)
        return 55
    return -1

def gnr_86(positions, ready, now):
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            return 85
    if 70 in positions:
        if ready[70] <= now:
            move(South)
            return 70
    if 102 in positions:
        if ready[102] <= now:
            move(North)
            return 102
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            return 87
    if 80 in positions:
        if ready[80] <= now:
            move(East)
            move(East)
            return 80
    if 84 in positions:
        if ready[84] <= now:
            move(West)
            move(West)
            return 84
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(North)
            return 101
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(South)
            return 69
    if 54 in positions:
        if ready[54] <= now:
            move(South)
            move(South)
            return 54
    if 118 in positions:
        if ready[118] <= now:
            move(North)
            move(North)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(North)
            return 103
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(South)
            return 71
    if 64 in positions:
        if ready[64] <= now:
            move(East)
            move(East)
            move(South)
            return 64
    if 96 in positions:
        if ready[96] <= now:
            move(East)
            move(East)
            move(North)
            return 96
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(East)
            move(East)
            return 81
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(West)
            move(West)
            return 83
    if 68 in positions:
        if ready[68] <= now:
            move(West)
            move(West)
            move(South)
            return 68
    if 100 in positions:
        if ready[100] <= now:
            move(West)
            move(West)
            move(North)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(North)
            move(North)
            return 117
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(South)
            move(South)
            return 53
    if 6 in positions:
        if ready[6] <= now:
            move(North)
            move(North)
            move(North)
            return 6
    if 38 in positions:
        if ready[38] <= now:
            move(South)
            move(South)
            move(South)
            return 38
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(North)
            move(North)
            return 119
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(South)
            move(South)
            return 55
    return -1

def gn_87(positions):
    if 80 in positions:
        move(East)
        return 80
    if 86 in positions:
        move(West)
        return 86
    if 103 in positions:
        move(North)
        return 103
    if 71 in positions:
        move(South)
        return 71
    if 64 in positions:
        move(East)
        move(South)
        return 64
    if 96 in positions:
        move(East)
        move(North)
        return 96
    if 81 in positions:
        move(East)
        move(East)
        return 81
    if 85 in positions:
        move(West)
        move(West)
        return 85
    if 70 in positions:
        move(West)
        move(South)
        return 70
    if 102 in positions:
        move(West)
        move(North)
        return 102
    if 119 in positions:
        move(North)
        move(North)
        return 119
    if 55 in positions:
        move(South)
        move(South)
        return 55
    if 48 in positions:
        move(East)
        move(South)
        move(South)
        return 48
    if 112 in positions:
        move(East)
        move(North)
        move(North)
        return 112
    if 97 in positions:
        move(East)
        move(East)
        move(North)
        return 97
    if 65 in positions:
        move(East)
        move(East)
        move(South)
        return 65
    if 82 in positions:
        move(East)
        move(East)
        move(East)
        return 82
    if 84 in positions:
        move(West)
        move(West)
        move(West)
        return 84
    if 101 in positions:
        move(West)
        move(West)
        move(North)
        return 101
    if 69 in positions:
        move(West)
        move(West)
        move(South)
        return 69
    if 54 in positions:
        move(West)
        move(South)
        move(South)
        return 54
    if 118 in positions:
        move(West)
        move(North)
        move(North)
        return 118
    if 39 in positions:
        move(South)
        move(South)
        move(South)
        return 39
    if 7 in positions:
        move(North)
        move(North)
        move(North)
        return 7
    return -1

def gnr_87(positions, ready, now):
    if 80 in positions:
        if ready[80] <= now:
            move(East)
            return 80
    if 86 in positions:
        if ready[86] <= now:
            move(West)
            return 86
    if 103 in positions:
        if ready[103] <= now:
            move(North)
            return 103
    if 71 in positions:
        if ready[71] <= now:
            move(South)
            return 71
    if 64 in positions:
        if ready[64] <= now:
            move(East)
            move(South)
            return 64
    if 96 in positions:
        if ready[96] <= now:
            move(East)
            move(North)
            return 96
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(East)
            return 81
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(West)
            return 85
    if 70 in positions:
        if ready[70] <= now:
            move(West)
            move(South)
            return 70
    if 102 in positions:
        if ready[102] <= now:
            move(West)
            move(North)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(North)
            move(North)
            return 119
    if 55 in positions:
        if ready[55] <= now:
            move(South)
            move(South)
            return 55
    if 48 in positions:
        if ready[48] <= now:
            move(East)
            move(South)
            move(South)
            return 48
    if 112 in positions:
        if ready[112] <= now:
            move(East)
            move(North)
            move(North)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(East)
            move(North)
            return 97
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(East)
            move(South)
            return 65
    if 82 in positions:
        if ready[82] <= now:
            move(East)
            move(East)
            move(East)
            return 82
    if 84 in positions:
        if ready[84] <= now:
            move(West)
            move(West)
            move(West)
            return 84
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(West)
            move(North)
            return 101
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(West)
            move(South)
            return 69
    if 54 in positions:
        if ready[54] <= now:
            move(West)
            move(South)
            move(South)
            return 54
    if 118 in positions:
        if ready[118] <= now:
            move(West)
            move(North)
            move(North)
            return 118
    if 39 in positions:
        if ready[39] <= now:
            move(South)
            move(South)
            move(South)
            return 39
    if 7 in positions:
        if ready[7] <= now:
            move(North)
            move(North)
            move(North)
            return 7
    return -1

def gn_96(positions):
    if 80 in positions:
        move(South)
        return 80
    if 112 in positions:
        move(North)
        return 112
    if 97 in positions:
        move(East)
        return 97
    if 103 in positions:
        move(West)
        return 103
    if 0 in positions:
        move(North)
        move(North)
        return 0
    if 64 in positions:
        move(South)
        move(South)
        return 64
    if 113 in positions:
        move(East)
        move(North)
        return 113
    if 81 in positions:
        move(East)
        move(South)
        return 81
    if 98 in positions:
        move(East)
        move(East)
        return 98
    if 102 in positions:
        move(West)
        move(West)
        return 102
    if 119 in positions:
        move(West)
        move(North)
        return 119
    if 87 in positions:
        move(West)
        move(South)
        return 87
    if 16 in positions:
        move(North)
        move(North)
        move(North)
        return 16
    if 48 in positions:
        move(South)
        move(South)
        move(South)
        return 48
    if 65 in positions:
        move(East)
        move(South)
        move(South)
        return 65
    if 1 in positions:
        move(East)
        move(North)
        move(North)
        return 1
    if 82 in positions:
        move(East)
        move(East)
        move(South)
        return 82
    if 114 in positions:
        move(East)
        move(East)
        move(North)
        return 114
    if 99 in positions:
        move(East)
        move(East)
        move(East)
        return 99
    if 101 in positions:
        move(West)
        move(West)
        move(West)
        return 101
    if 86 in positions:
        move(West)
        move(West)
        move(South)
        return 86
    if 118 in positions:
        move(West)
        move(West)
        move(North)
        return 118
    if 71 in positions:
        move(West)
        move(South)
        move(South)
        return 71
    if 7 in positions:
        move(West)
        move(North)
        move(North)
        return 7
    return -1

def gnr_96(positions, ready, now):
    if 80 in positions:
        if ready[80] <= now:
            move(South)
            return 80
    if 112 in positions:
        if ready[112] <= now:
            move(North)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            return 97
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            return 103
    if 0 in positions:
        if ready[0] <= now:
            move(North)
            move(North)
            return 0
    if 64 in positions:
        if ready[64] <= now:
            move(South)
            move(South)
            return 64
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(North)
            return 113
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(South)
            return 81
    if 98 in positions:
        if ready[98] <= now:
            move(East)
            move(East)
            return 98
    if 102 in positions:
        if ready[102] <= now:
            move(West)
            move(West)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(North)
            return 119
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(South)
            return 87
    if 16 in positions:
        if ready[16] <= now:
            move(North)
            move(North)
            move(North)
            return 16
    if 48 in positions:
        if ready[48] <= now:
            move(South)
            move(South)
            move(South)
            return 48
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(South)
            move(South)
            return 65
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(North)
            move(North)
            return 1
    if 82 in positions:
        if ready[82] <= now:
            move(East)
            move(East)
            move(South)
            return 82
    if 114 in positions:
        if ready[114] <= now:
            move(East)
            move(East)
            move(North)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(East)
            move(East)
            return 99
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(West)
            move(West)
            return 101
    if 86 in positions:
        if ready[86] <= now:
            move(West)
            move(West)
            move(South)
            return 86
    if 118 in positions:
        if ready[118] <= now:
            move(West)
            move(West)
            move(North)
            return 118
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(South)
            move(South)
            return 71
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(North)
            move(North)
            return 7
    return -1

def gn_97(positions):
    if 96 in positions:
        move(West)
        return 96
    if 113 in positions:
        move(North)
        return 113
    if 81 in positions:
        move(South)
        return 81
    if 98 in positions:
        move(East)
        return 98
    if 80 in positions:
        move(West)
        move(South)
        return 80
    if 112 in positions:
        move(West)
        move(North)
        return 112
    if 65 in positions:
        move(South)
        move(South)
        return 65
    if 1 in positions:
        move(North)
        move(North)
        return 1
    if 82 in positions:
        move(East)
        move(South)
        return 82
    if 114 in positions:
        move(East)
        move(North)
        return 114
    if 99 in positions:
        move(East)
        move(East)
        return 99
    if 103 in positions:
        move(West)
        move(West)
        return 103
    if 0 in positions:
        move(West)
        move(North)
        move(North)
        return 0
    if 64 in positions:
        move(West)
        move(South)
        move(South)
        return 64
    if 49 in positions:
        move(South)
        move(South)
        move(South)
        return 49
    if 17 in positions:
        move(North)
        move(North)
        move(North)
        return 17
    if 2 in positions:
        move(East)
        move(North)
        move(North)
        return 2
    if 66 in positions:
        move(East)
        move(South)
        move(South)
        return 66
    if 115 in positions:
        move(East)
        move(East)
        move(North)
        return 115
    if 83 in positions:
        move(East)
        move(East)
        move(South)
        return 83
    if 100 in positions:
        move(East)
        move(East)
        move(East)
        return 100
    if 102 in positions:
        move(West)
        move(West)
        move(West)
        return 102
    if 119 in positions:
        move(West)
        move(West)
        move(North)
        return 119
    if 87 in positions:
        move(West)
        move(West)
        move(South)
        return 87
    return -1

def gnr_97(positions, ready, now):
    if 96 in positions:
        if ready[96] <= now:
            move(West)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(North)
            return 113
    if 81 in positions:
        if ready[81] <= now:
            move(South)
            return 81
    if 98 in positions:
        if ready[98] <= now:
            move(East)
            return 98
    if 80 in positions:
        if ready[80] <= now:
            move(West)
            move(South)
            return 80
    if 112 in positions:
        if ready[112] <= now:
            move(West)
            move(North)
            return 112
    if 65 in positions:
        if ready[65] <= now:
            move(South)
            move(South)
            return 65
    if 1 in positions:
        if ready[1] <= now:
            move(North)
            move(North)
            return 1
    if 82 in positions:
        if ready[82] <= now:
            move(East)
            move(South)
            return 82
    if 114 in positions:
        if ready[114] <= now:
            move(East)
            move(North)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(East)
            return 99
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(West)
            return 103
    if 0 in positions:
        if ready[0] <= now:
            move(West)
            move(North)
            move(North)
            return 0
    if 64 in positions:
        if ready[64] <= now:
            move(West)
            move(South)
            move(South)
            return 64
    if 49 in positions:
        if ready[49] <= now:
            move(South)
            move(South)
            move(South)
            return 49
    if 17 in positions:
        if ready[17] <= now:
            move(North)
            move(North)
            move(North)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(East)
            move(North)
            move(North)
            return 2
    if 66 in positions:
        if ready[66] <= now:
            move(East)
            move(South)
            move(South)
            return 66
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(East)
            move(North)
            return 115
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(East)
            move(South)
            return 83
    if 100 in positions:
        if ready[100] <= now:
            move(East)
            move(East)
            move(East)
            return 100
    if 102 in positions:
        if ready[102] <= now:
            move(West)
            move(West)
            move(West)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(West)
            move(North)
            return 119
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(West)
            move(South)
            return 87
    return -1

def gn_98(positions):
    if 97 in positions:
        move(West)
        return 97
    if 82 in positions:
        move(South)
        return 82
    if 114 in positions:
        move(North)
        return 114
    if 99 in positions:
        move(East)
        return 99
    if 96 in positions:
        move(West)
        move(West)
        return 96
    if 113 in positions:
        move(West)
        move(North)
        return 113
    if 81 in positions:
        move(West)
        move(South)
        return 81
    if 2 in positions:
        move(North)
        move(North)
        return 2
    if 66 in positions:
        move(South)
        move(South)
        return 66
    if 115 in positions:
        move(East)
        move(North)
        return 115
    if 83 in positions:
        move(East)
        move(South)
        return 83
    if 100 in positions:
        move(East)
        move(East)
        return 100
    if 80 in positions:
        move(West)
        move(West)
        move(South)
        return 80
    if 112 in positions:
        move(West)
        move(West)
        move(North)
        return 112
    if 65 in positions:
        move(West)
        move(South)
        move(South)
        return 65
    if 1 in positions:
        move(West)
        move(North)
        move(North)
        return 1
    if 18 in positions:
        move(North)
        move(North)
        move(North)
        return 18
    if 50 in positions:
        move(South)
        move(South)
        move(South)
        return 50
    if 67 in positions:
        move(East)
        move(South)
        move(South)
        return 67
    if 3 in positions:
        move(East)
        move(North)
        move(North)
        return 3
    if 84 in positions:
        move(East)
        move(East)
        move(South)
        return 84
    if 116 in positions:
        move(East)
        move(East)
        move(North)
        return 116
    if 101 in positions:
        move(East)
        move(East)
        move(East)
        return 101
    if 103 in positions:
        move(West)
        move(West)
        move(West)
        return 103
    return -1

def gnr_98(positions, ready, now):
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            return 97
    if 82 in positions:
        if ready[82] <= now:
            move(South)
            return 82
    if 114 in positions:
        if ready[114] <= now:
            move(North)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            return 99
    if 96 in positions:
        if ready[96] <= now:
            move(West)
            move(West)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(North)
            return 113
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(South)
            return 81
    if 2 in positions:
        if ready[2] <= now:
            move(North)
            move(North)
            return 2
    if 66 in positions:
        if ready[66] <= now:
            move(South)
            move(South)
            return 66
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(North)
            return 115
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(South)
            return 83
    if 100 in positions:
        if ready[100] <= now:
            move(East)
            move(East)
            return 100
    if 80 in positions:
        if ready[80] <= now:
            move(West)
            move(West)
            move(South)
            return 80
    if 112 in positions:
        if ready[112] <= now:
            move(West)
            move(West)
            move(North)
            return 112
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(South)
            move(South)
            return 65
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(North)
            move(North)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(North)
            move(North)
            move(North)
            return 18
    if 50 in positions:
        if ready[50] <= now:
            move(South)
            move(South)
            move(South)
            return 50
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(South)
            move(South)
            return 67
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(North)
            move(North)
            return 3
    if 84 in positions:
        if ready[84] <= now:
            move(East)
            move(East)
            move(South)
            return 84
    if 116 in positions:
        if ready[116] <= now:
            move(East)
            move(East)
            move(North)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(East)
            move(East)
            return 101
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(West)
            move(West)
            return 103
    return -1

def gn_99(positions):
    if 98 in positions:
        move(West)
        return 98
    if 115 in positions:
        move(North)
        return 115
    if 83 in positions:
        move(South)
        return 83
    if 100 in positions:
        move(East)
        return 100
    if 97 in positions:
        move(West)
        move(West)
        return 97
    if 82 in positions:
        move(West)
        move(South)
        return 82
    if 114 in positions:
        move(West)
        move(North)
        return 114
    if 67 in positions:
        move(South)
        move(South)
        return 67
    if 3 in positions:
        move(North)
        move(North)
        return 3
    if 84 in positions:
        move(East)
        move(South)
        return 84
    if 116 in positions:
        move(East)
        move(North)
        return 116
    if 101 in positions:
        move(East)
        move(East)
        return 101
    if 96 in positions:
        move(West)
        move(West)
        move(West)
        return 96
    if 113 in positions:
        move(West)
        move(West)
        move(North)
        return 113
    if 81 in positions:
        move(West)
        move(West)
        move(South)
        return 81
    if 2 in positions:
        move(West)
        move(North)
        move(North)
        return 2
    if 66 in positions:
        move(West)
        move(South)
        move(South)
        return 66
    if 51 in positions:
        move(South)
        move(South)
        move(South)
        return 51
    if 19 in positions:
        move(North)
        move(North)
        move(North)
        return 19
    if 4 in positions:
        move(East)
        move(North)
        move(North)
        return 4
    if 68 in positions:
        move(East)
        move(South)
        move(South)
        return 68
    if 117 in positions:
        move(East)
        move(East)
        move(North)
        return 117
    if 85 in positions:
        move(East)
        move(East)
        move(South)
        return 85
    if 102 in positions:
        move(East)
        move(East)
        move(East)
        return 102
    return -1

def gnr_99(positions, ready, now):
    if 98 in positions:
        if ready[98] <= now:
            move(West)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(North)
            return 115
    if 83 in positions:
        if ready[83] <= now:
            move(South)
            return 83
    if 100 in positions:
        if ready[100] <= now:
            move(East)
            return 100
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(West)
            return 97
    if 82 in positions:
        if ready[82] <= now:
            move(West)
            move(South)
            return 82
    if 114 in positions:
        if ready[114] <= now:
            move(West)
            move(North)
            return 114
    if 67 in positions:
        if ready[67] <= now:
            move(South)
            move(South)
            return 67
    if 3 in positions:
        if ready[3] <= now:
            move(North)
            move(North)
            return 3
    if 84 in positions:
        if ready[84] <= now:
            move(East)
            move(South)
            return 84
    if 116 in positions:
        if ready[116] <= now:
            move(East)
            move(North)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(East)
            return 101
    if 96 in positions:
        if ready[96] <= now:
            move(West)
            move(West)
            move(West)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(West)
            move(North)
            return 113
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(West)
            move(South)
            return 81
    if 2 in positions:
        if ready[2] <= now:
            move(West)
            move(North)
            move(North)
            return 2
    if 66 in positions:
        if ready[66] <= now:
            move(West)
            move(South)
            move(South)
            return 66
    if 51 in positions:
        if ready[51] <= now:
            move(South)
            move(South)
            move(South)
            return 51
    if 19 in positions:
        if ready[19] <= now:
            move(North)
            move(North)
            move(North)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(East)
            move(North)
            move(North)
            return 4
    if 68 in positions:
        if ready[68] <= now:
            move(East)
            move(South)
            move(South)
            return 68
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(East)
            move(North)
            return 117
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(East)
            move(South)
            return 85
    if 102 in positions:
        if ready[102] <= now:
            move(East)
            move(East)
            move(East)
            return 102
    return -1

def gn_100(positions):
    if 99 in positions:
        move(West)
        return 99
    if 84 in positions:
        move(South)
        return 84
    if 116 in positions:
        move(North)
        return 116
    if 101 in positions:
        move(East)
        return 101
    if 98 in positions:
        move(West)
        move(West)
        return 98
    if 115 in positions:
        move(West)
        move(North)
        return 115
    if 83 in positions:
        move(West)
        move(South)
        return 83
    if 4 in positions:
        move(North)
        move(North)
        return 4
    if 68 in positions:
        move(South)
        move(South)
        return 68
    if 117 in positions:
        move(East)
        move(North)
        return 117
    if 85 in positions:
        move(East)
        move(South)
        return 85
    if 102 in positions:
        move(East)
        move(East)
        return 102
    if 97 in positions:
        move(West)
        move(West)
        move(West)
        return 97
    if 82 in positions:
        move(West)
        move(West)
        move(South)
        return 82
    if 114 in positions:
        move(West)
        move(West)
        move(North)
        return 114
    if 67 in positions:
        move(West)
        move(South)
        move(South)
        return 67
    if 3 in positions:
        move(West)
        move(North)
        move(North)
        return 3
    if 20 in positions:
        move(North)
        move(North)
        move(North)
        return 20
    if 52 in positions:
        move(South)
        move(South)
        move(South)
        return 52
    if 69 in positions:
        move(East)
        move(South)
        move(South)
        return 69
    if 5 in positions:
        move(East)
        move(North)
        move(North)
        return 5
    if 86 in positions:
        move(East)
        move(East)
        move(South)
        return 86
    if 118 in positions:
        move(East)
        move(East)
        move(North)
        return 118
    if 103 in positions:
        move(East)
        move(East)
        move(East)
        return 103
    return -1

def gnr_100(positions, ready, now):
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            return 99
    if 84 in positions:
        if ready[84] <= now:
            move(South)
            return 84
    if 116 in positions:
        if ready[116] <= now:
            move(North)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            return 101
    if 98 in positions:
        if ready[98] <= now:
            move(West)
            move(West)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(North)
            return 115
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(South)
            return 83
    if 4 in positions:
        if ready[4] <= now:
            move(North)
            move(North)
            return 4
    if 68 in positions:
        if ready[68] <= now:
            move(South)
            move(South)
            return 68
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(North)
            return 117
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(South)
            return 85
    if 102 in positions:
        if ready[102] <= now:
            move(East)
            move(East)
            return 102
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(West)
            move(West)
            return 97
    if 82 in positions:
        if ready[82] <= now:
            move(West)
            move(West)
            move(South)
            return 82
    if 114 in positions:
        if ready[114] <= now:
            move(West)
            move(West)
            move(North)
            return 114
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(South)
            move(South)
            return 67
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(North)
            move(North)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(North)
            move(North)
            move(North)
            return 20
    if 52 in positions:
        if ready[52] <= now:
            move(South)
            move(South)
            move(South)
            return 52
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(South)
            move(South)
            return 69
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(North)
            move(North)
            return 5
    if 86 in positions:
        if ready[86] <= now:
            move(East)
            move(East)
            move(South)
            return 86
    if 118 in positions:
        if ready[118] <= now:
            move(East)
            move(East)
            move(North)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(East)
            move(East)
            return 103
    return -1

def gn_101(positions):
    if 100 in positions:
        move(West)
        return 100
    if 117 in positions:
        move(North)
        return 117
    if 85 in positions:
        move(South)
        return 85
    if 102 in positions:
        move(East)
        return 102
    if 99 in positions:
        move(West)
        move(West)
        return 99
    if 84 in positions:
        move(West)
        move(South)
        return 84
    if 116 in positions:
        move(West)
        move(North)
        return 116
    if 69 in positions:
        move(South)
        move(South)
        return 69
    if 5 in positions:
        move(North)
        move(North)
        return 5
    if 86 in positions:
        move(East)
        move(South)
        return 86
    if 118 in positions:
        move(East)
        move(North)
        return 118
    if 103 in positions:
        move(East)
        move(East)
        return 103
    if 96 in positions:
        move(East)
        move(East)
        move(East)
        return 96
    if 98 in positions:
        move(West)
        move(West)
        move(West)
        return 98
    if 115 in positions:
        move(West)
        move(West)
        move(North)
        return 115
    if 83 in positions:
        move(West)
        move(West)
        move(South)
        return 83
    if 4 in positions:
        move(West)
        move(North)
        move(North)
        return 4
    if 68 in positions:
        move(West)
        move(South)
        move(South)
        return 68
    if 53 in positions:
        move(South)
        move(South)
        move(South)
        return 53
    if 21 in positions:
        move(North)
        move(North)
        move(North)
        return 21
    if 6 in positions:
        move(East)
        move(North)
        move(North)
        return 6
    if 70 in positions:
        move(East)
        move(South)
        move(South)
        return 70
    if 119 in positions:
        move(East)
        move(East)
        move(North)
        return 119
    if 87 in positions:
        move(East)
        move(East)
        move(South)
        return 87
    return -1

def gnr_101(positions, ready, now):
    if 100 in positions:
        if ready[100] <= now:
            move(West)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(North)
            return 117
    if 85 in positions:
        if ready[85] <= now:
            move(South)
            return 85
    if 102 in positions:
        if ready[102] <= now:
            move(East)
            return 102
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(West)
            return 99
    if 84 in positions:
        if ready[84] <= now:
            move(West)
            move(South)
            return 84
    if 116 in positions:
        if ready[116] <= now:
            move(West)
            move(North)
            return 116
    if 69 in positions:
        if ready[69] <= now:
            move(South)
            move(South)
            return 69
    if 5 in positions:
        if ready[5] <= now:
            move(North)
            move(North)
            return 5
    if 86 in positions:
        if ready[86] <= now:
            move(East)
            move(South)
            return 86
    if 118 in positions:
        if ready[118] <= now:
            move(East)
            move(North)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(East)
            return 103
    if 96 in positions:
        if ready[96] <= now:
            move(East)
            move(East)
            move(East)
            return 96
    if 98 in positions:
        if ready[98] <= now:
            move(West)
            move(West)
            move(West)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(West)
            move(North)
            return 115
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(West)
            move(South)
            return 83
    if 4 in positions:
        if ready[4] <= now:
            move(West)
            move(North)
            move(North)
            return 4
    if 68 in positions:
        if ready[68] <= now:
            move(West)
            move(South)
            move(South)
            return 68
    if 53 in positions:
        if ready[53] <= now:
            move(South)
            move(South)
            move(South)
            return 53
    if 21 in positions:
        if ready[21] <= now:
            move(North)
            move(North)
            move(North)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(East)
            move(North)
            move(North)
            return 6
    if 70 in positions:
        if ready[70] <= now:
            move(East)
            move(South)
            move(South)
            return 70
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(East)
            move(North)
            return 119
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(East)
            move(South)
            return 87
    return -1

def gn_102(positions):
    if 101 in positions:
        move(West)
        return 101
    if 86 in positions:
        move(South)
        return 86
    if 118 in positions:
        move(North)
        return 118
    if 103 in positions:
        move(East)
        return 103
    if 96 in positions:
        move(East)
        move(East)
        return 96
    if 100 in positions:
        move(West)
        move(West)
        return 100
    if 117 in positions:
        move(West)
        move(North)
        return 117
    if 85 in positions:
        move(West)
        move(South)
        return 85
    if 6 in positions:
        move(North)
        move(North)
        return 6
    if 70 in positions:
        move(South)
        move(South)
        return 70
    if 119 in positions:
        move(East)
        move(North)
        return 119
    if 87 in positions:
        move(East)
        move(South)
        return 87
    if 80 in positions:
        move(East)
        move(East)
        move(South)
        return 80
    if 112 in positions:
        move(East)
        move(East)
        move(North)
        return 112
    if 97 in positions:
        move(East)
        move(East)
        move(East)
        return 97
    if 99 in positions:
        move(West)
        move(West)
        move(West)
        return 99
    if 84 in positions:
        move(West)
        move(West)
        move(South)
        return 84
    if 116 in positions:
        move(West)
        move(West)
        move(North)
        return 116
    if 69 in positions:
        move(West)
        move(South)
        move(South)
        return 69
    if 5 in positions:
        move(West)
        move(North)
        move(North)
        return 5
    if 22 in positions:
        move(North)
        move(North)
        move(North)
        return 22
    if 54 in positions:
        move(South)
        move(South)
        move(South)
        return 54
    if 71 in positions:
        move(East)
        move(South)
        move(South)
        return 71
    if 7 in positions:
        move(East)
        move(North)
        move(North)
        return 7
    return -1

def gnr_102(positions, ready, now):
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            return 101
    if 86 in positions:
        if ready[86] <= now:
            move(South)
            return 86
    if 118 in positions:
        if ready[118] <= now:
            move(North)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            return 103
    if 96 in positions:
        if ready[96] <= now:
            move(East)
            move(East)
            return 96
    if 100 in positions:
        if ready[100] <= now:
            move(West)
            move(West)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(North)
            return 117
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(South)
            return 85
    if 6 in positions:
        if ready[6] <= now:
            move(North)
            move(North)
            return 6
    if 70 in positions:
        if ready[70] <= now:
            move(South)
            move(South)
            return 70
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(North)
            return 119
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(South)
            return 87
    if 80 in positions:
        if ready[80] <= now:
            move(East)
            move(East)
            move(South)
            return 80
    if 112 in positions:
        if ready[112] <= now:
            move(East)
            move(East)
            move(North)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(East)
            move(East)
            return 97
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(West)
            move(West)
            return 99
    if 84 in positions:
        if ready[84] <= now:
            move(West)
            move(West)
            move(South)
            return 84
    if 116 in positions:
        if ready[116] <= now:
            move(West)
            move(West)
            move(North)
            return 116
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(South)
            move(South)
            return 69
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(North)
            move(North)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(North)
            move(North)
            move(North)
            return 22
    if 54 in positions:
        if ready[54] <= now:
            move(South)
            move(South)
            move(South)
            return 54
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(South)
            move(South)
            return 71
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(North)
            move(North)
            return 7
    return -1

def gn_103(positions):
    if 96 in positions:
        move(East)
        return 96
    if 102 in positions:
        move(West)
        return 102
    if 119 in positions:
        move(North)
        return 119
    if 87 in positions:
        move(South)
        return 87
    if 80 in positions:
        move(East)
        move(South)
        return 80
    if 112 in positions:
        move(East)
        move(North)
        return 112
    if 97 in positions:
        move(East)
        move(East)
        return 97
    if 101 in positions:
        move(West)
        move(West)
        return 101
    if 86 in positions:
        move(West)
        move(South)
        return 86
    if 118 in positions:
        move(West)
        move(North)
        return 118
    if 71 in positions:
        move(South)
        move(South)
        return 71
    if 7 in positions:
        move(North)
        move(North)
        return 7
    if 0 in positions:
        move(East)
        move(North)
        move(North)
        return 0
    if 64 in positions:
        move(East)
        move(South)
        move(South)
        return 64
    if 113 in positions:
        move(East)
        move(East)
        move(North)
        return 113
    if 81 in positions:
        move(East)
        move(East)
        move(South)
        return 81
    if 98 in positions:
        move(East)
        move(East)
        move(East)
        return 98
    if 100 in positions:
        move(West)
        move(West)
        move(West)
        return 100
    if 117 in positions:
        move(West)
        move(West)
        move(North)
        return 117
    if 85 in positions:
        move(West)
        move(West)
        move(South)
        return 85
    if 6 in positions:
        move(West)
        move(North)
        move(North)
        return 6
    if 70 in positions:
        move(West)
        move(South)
        move(South)
        return 70
    if 55 in positions:
        move(South)
        move(South)
        move(South)
        return 55
    if 23 in positions:
        move(North)
        move(North)
        move(North)
        return 23
    return -1

def gnr_103(positions, ready, now):
    if 96 in positions:
        if ready[96] <= now:
            move(East)
            return 96
    if 102 in positions:
        if ready[102] <= now:
            move(West)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(North)
            return 119
    if 87 in positions:
        if ready[87] <= now:
            move(South)
            return 87
    if 80 in positions:
        if ready[80] <= now:
            move(East)
            move(South)
            return 80
    if 112 in positions:
        if ready[112] <= now:
            move(East)
            move(North)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(East)
            return 97
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(West)
            return 101
    if 86 in positions:
        if ready[86] <= now:
            move(West)
            move(South)
            return 86
    if 118 in positions:
        if ready[118] <= now:
            move(West)
            move(North)
            return 118
    if 71 in positions:
        if ready[71] <= now:
            move(South)
            move(South)
            return 71
    if 7 in positions:
        if ready[7] <= now:
            move(North)
            move(North)
            return 7
    if 0 in positions:
        if ready[0] <= now:
            move(East)
            move(North)
            move(North)
            return 0
    if 64 in positions:
        if ready[64] <= now:
            move(East)
            move(South)
            move(South)
            return 64
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(East)
            move(North)
            return 113
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(East)
            move(South)
            return 81
    if 98 in positions:
        if ready[98] <= now:
            move(East)
            move(East)
            move(East)
            return 98
    if 100 in positions:
        if ready[100] <= now:
            move(West)
            move(West)
            move(West)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(West)
            move(North)
            return 117
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(West)
            move(South)
            return 85
    if 6 in positions:
        if ready[6] <= now:
            move(West)
            move(North)
            move(North)
            return 6
    if 70 in positions:
        if ready[70] <= now:
            move(West)
            move(South)
            move(South)
            return 70
    if 55 in positions:
        if ready[55] <= now:
            move(South)
            move(South)
            move(South)
            return 55
    if 23 in positions:
        if ready[23] <= now:
            move(North)
            move(North)
            move(North)
            return 23
    return -1

def gn_112(positions):
    if 0 in positions:
        move(North)
        return 0
    if 96 in positions:
        move(South)
        return 96
    if 113 in positions:
        move(East)
        return 113
    if 119 in positions:
        move(West)
        return 119
    if 16 in positions:
        move(North)
        move(North)
        return 16
    if 80 in positions:
        move(South)
        move(South)
        return 80
    if 97 in positions:
        move(East)
        move(South)
        return 97
    if 1 in positions:
        move(East)
        move(North)
        return 1
    if 114 in positions:
        move(East)
        move(East)
        return 114
    if 118 in positions:
        move(West)
        move(West)
        return 118
    if 103 in positions:
        move(West)
        move(South)
        return 103
    if 7 in positions:
        move(West)
        move(North)
        return 7
    if 32 in positions:
        move(North)
        move(North)
        move(North)
        return 32
    if 64 in positions:
        move(South)
        move(South)
        move(South)
        return 64
    if 81 in positions:
        move(East)
        move(South)
        move(South)
        return 81
    if 17 in positions:
        move(East)
        move(North)
        move(North)
        return 17
    if 2 in positions:
        move(East)
        move(East)
        move(North)
        return 2
    if 98 in positions:
        move(East)
        move(East)
        move(South)
        return 98
    if 115 in positions:
        move(East)
        move(East)
        move(East)
        return 115
    if 117 in positions:
        move(West)
        move(West)
        move(West)
        return 117
    if 6 in positions:
        move(West)
        move(West)
        move(North)
        return 6
    if 102 in positions:
        move(West)
        move(West)
        move(South)
        return 102
    if 87 in positions:
        move(West)
        move(South)
        move(South)
        return 87
    if 23 in positions:
        move(West)
        move(North)
        move(North)
        return 23
    return -1

def gnr_112(positions, ready, now):
    if 0 in positions:
        if ready[0] <= now:
            move(North)
            return 0
    if 96 in positions:
        if ready[96] <= now:
            move(South)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            return 113
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            return 119
    if 16 in positions:
        if ready[16] <= now:
            move(North)
            move(North)
            return 16
    if 80 in positions:
        if ready[80] <= now:
            move(South)
            move(South)
            return 80
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(South)
            return 97
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(North)
            return 1
    if 114 in positions:
        if ready[114] <= now:
            move(East)
            move(East)
            return 114
    if 118 in positions:
        if ready[118] <= now:
            move(West)
            move(West)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(South)
            return 103
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(North)
            return 7
    if 32 in positions:
        if ready[32] <= now:
            move(North)
            move(North)
            move(North)
            return 32
    if 64 in positions:
        if ready[64] <= now:
            move(South)
            move(South)
            move(South)
            return 64
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(South)
            move(South)
            return 81
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(North)
            move(North)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(East)
            move(East)
            move(North)
            return 2
    if 98 in positions:
        if ready[98] <= now:
            move(East)
            move(East)
            move(South)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(East)
            move(East)
            return 115
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(West)
            move(West)
            return 117
    if 6 in positions:
        if ready[6] <= now:
            move(West)
            move(West)
            move(North)
            return 6
    if 102 in positions:
        if ready[102] <= now:
            move(West)
            move(West)
            move(South)
            return 102
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(South)
            move(South)
            return 87
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(North)
            move(North)
            return 23
    return -1

def gn_113(positions):
    if 112 in positions:
        move(West)
        return 112
    if 97 in positions:
        move(South)
        return 97
    if 1 in positions:
        move(North)
        return 1
    if 114 in positions:
        move(East)
        return 114
    if 0 in positions:
        move(West)
        move(North)
        return 0
    if 96 in positions:
        move(West)
        move(South)
        return 96
    if 81 in positions:
        move(South)
        move(South)
        return 81
    if 17 in positions:
        move(North)
        move(North)
        return 17
    if 2 in positions:
        move(East)
        move(North)
        return 2
    if 98 in positions:
        move(East)
        move(South)
        return 98
    if 115 in positions:
        move(East)
        move(East)
        return 115
    if 119 in positions:
        move(West)
        move(West)
        return 119
    if 16 in positions:
        move(West)
        move(North)
        move(North)
        return 16
    if 80 in positions:
        move(West)
        move(South)
        move(South)
        return 80
    if 65 in positions:
        move(South)
        move(South)
        move(South)
        return 65
    if 33 in positions:
        move(North)
        move(North)
        move(North)
        return 33
    if 18 in positions:
        move(East)
        move(North)
        move(North)
        return 18
    if 82 in positions:
        move(East)
        move(South)
        move(South)
        return 82
    if 99 in positions:
        move(East)
        move(East)
        move(South)
        return 99
    if 3 in positions:
        move(East)
        move(East)
        move(North)
        return 3
    if 116 in positions:
        move(East)
        move(East)
        move(East)
        return 116
    if 118 in positions:
        move(West)
        move(West)
        move(West)
        return 118
    if 103 in positions:
        move(West)
        move(West)
        move(South)
        return 103
    if 7 in positions:
        move(West)
        move(West)
        move(North)
        return 7
    return -1

def gnr_113(positions, ready, now):
    if 112 in positions:
        if ready[112] <= now:
            move(West)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(South)
            return 97
    if 1 in positions:
        if ready[1] <= now:
            move(North)
            return 1
    if 114 in positions:
        if ready[114] <= now:
            move(East)
            return 114
    if 0 in positions:
        if ready[0] <= now:
            move(West)
            move(North)
            return 0
    if 96 in positions:
        if ready[96] <= now:
            move(West)
            move(South)
            return 96
    if 81 in positions:
        if ready[81] <= now:
            move(South)
            move(South)
            return 81
    if 17 in positions:
        if ready[17] <= now:
            move(North)
            move(North)
            return 17
    if 2 in positions:
        if ready[2] <= now:
            move(East)
            move(North)
            return 2
    if 98 in positions:
        if ready[98] <= now:
            move(East)
            move(South)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(East)
            return 115
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(West)
            return 119
    if 16 in positions:
        if ready[16] <= now:
            move(West)
            move(North)
            move(North)
            return 16
    if 80 in positions:
        if ready[80] <= now:
            move(West)
            move(South)
            move(South)
            return 80
    if 65 in positions:
        if ready[65] <= now:
            move(South)
            move(South)
            move(South)
            return 65
    if 33 in positions:
        if ready[33] <= now:
            move(North)
            move(North)
            move(North)
            return 33
    if 18 in positions:
        if ready[18] <= now:
            move(East)
            move(North)
            move(North)
            return 18
    if 82 in positions:
        if ready[82] <= now:
            move(East)
            move(South)
            move(South)
            return 82
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(East)
            move(South)
            return 99
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(East)
            move(North)
            return 3
    if 116 in positions:
        if ready[116] <= now:
            move(East)
            move(East)
            move(East)
            return 116
    if 118 in positions:
        if ready[118] <= now:
            move(West)
            move(West)
            move(West)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(West)
            move(South)
            return 103
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(West)
            move(North)
            return 7
    return -1

def gn_114(positions):
    if 113 in positions:
        move(West)
        return 113
    if 2 in positions:
        move(North)
        return 2
    if 98 in positions:
        move(South)
        return 98
    if 115 in positions:
        move(East)
        return 115
    if 112 in positions:
        move(West)
        move(West)
        return 112
    if 97 in positions:
        move(West)
        move(South)
        return 97
    if 1 in positions:
        move(West)
        move(North)
        return 1
    if 18 in positions:
        move(North)
        move(North)
        return 18
    if 82 in positions:
        move(South)
        move(South)
        return 82
    if 99 in positions:
        move(East)
        move(South)
        return 99
    if 3 in positions:
        move(East)
        move(North)
        return 3
    if 116 in positions:
        move(East)
        move(East)
        return 116
    if 0 in positions:
        move(West)
        move(West)
        move(North)
        return 0
    if 96 in positions:
        move(West)
        move(West)
        move(South)
        return 96
    if 81 in positions:
        move(West)
        move(South)
        move(South)
        return 81
    if 17 in positions:
        move(West)
        move(North)
        move(North)
        return 17
    if 34 in positions:
        move(North)
        move(North)
        move(North)
        return 34
    if 66 in positions:
        move(South)
        move(South)
        move(South)
        return 66
    if 83 in positions:
        move(East)
        move(South)
        move(South)
        return 83
    if 19 in positions:
        move(East)
        move(North)
        move(North)
        return 19
    if 4 in positions:
        move(East)
        move(East)
        move(North)
        return 4
    if 100 in positions:
        move(East)
        move(East)
        move(South)
        return 100
    if 117 in positions:
        move(East)
        move(East)
        move(East)
        return 117
    if 119 in positions:
        move(West)
        move(West)
        move(West)
        return 119
    return -1

def gnr_114(positions, ready, now):
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            return 113
    if 2 in positions:
        if ready[2] <= now:
            move(North)
            return 2
    if 98 in positions:
        if ready[98] <= now:
            move(South)
            return 98
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            return 115
    if 112 in positions:
        if ready[112] <= now:
            move(West)
            move(West)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(South)
            return 97
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(North)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(North)
            move(North)
            return 18
    if 82 in positions:
        if ready[82] <= now:
            move(South)
            move(South)
            return 82
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(South)
            return 99
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(North)
            return 3
    if 116 in positions:
        if ready[116] <= now:
            move(East)
            move(East)
            return 116
    if 0 in positions:
        if ready[0] <= now:
            move(West)
            move(West)
            move(North)
            return 0
    if 96 in positions:
        if ready[96] <= now:
            move(West)
            move(West)
            move(South)
            return 96
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(South)
            move(South)
            return 81
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(North)
            move(North)
            return 17
    if 34 in positions:
        if ready[34] <= now:
            move(North)
            move(North)
            move(North)
            return 34
    if 66 in positions:
        if ready[66] <= now:
            move(South)
            move(South)
            move(South)
            return 66
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(South)
            move(South)
            return 83
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(North)
            move(North)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(East)
            move(East)
            move(North)
            return 4
    if 100 in positions:
        if ready[100] <= now:
            move(East)
            move(East)
            move(South)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(East)
            move(East)
            return 117
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(West)
            move(West)
            return 119
    return -1

def gn_115(positions):
    if 114 in positions:
        move(West)
        return 114
    if 99 in positions:
        move(South)
        return 99
    if 3 in positions:
        move(North)
        return 3
    if 116 in positions:
        move(East)
        return 116
    if 113 in positions:
        move(West)
        move(West)
        return 113
    if 2 in positions:
        move(West)
        move(North)
        return 2
    if 98 in positions:
        move(West)
        move(South)
        return 98
    if 83 in positions:
        move(South)
        move(South)
        return 83
    if 19 in positions:
        move(North)
        move(North)
        return 19
    if 4 in positions:
        move(East)
        move(North)
        return 4
    if 100 in positions:
        move(East)
        move(South)
        return 100
    if 117 in positions:
        move(East)
        move(East)
        return 117
    if 112 in positions:
        move(West)
        move(West)
        move(West)
        return 112
    if 97 in positions:
        move(West)
        move(West)
        move(South)
        return 97
    if 1 in positions:
        move(West)
        move(West)
        move(North)
        return 1
    if 18 in positions:
        move(West)
        move(North)
        move(North)
        return 18
    if 82 in positions:
        move(West)
        move(South)
        move(South)
        return 82
    if 67 in positions:
        move(South)
        move(South)
        move(South)
        return 67
    if 35 in positions:
        move(North)
        move(North)
        move(North)
        return 35
    if 20 in positions:
        move(East)
        move(North)
        move(North)
        return 20
    if 84 in positions:
        move(East)
        move(South)
        move(South)
        return 84
    if 101 in positions:
        move(East)
        move(East)
        move(South)
        return 101
    if 5 in positions:
        move(East)
        move(East)
        move(North)
        return 5
    if 118 in positions:
        move(East)
        move(East)
        move(East)
        return 118
    return -1

def gnr_115(positions, ready, now):
    if 114 in positions:
        if ready[114] <= now:
            move(West)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(South)
            return 99
    if 3 in positions:
        if ready[3] <= now:
            move(North)
            return 3
    if 116 in positions:
        if ready[116] <= now:
            move(East)
            return 116
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(West)
            return 113
    if 2 in positions:
        if ready[2] <= now:
            move(West)
            move(North)
            return 2
    if 98 in positions:
        if ready[98] <= now:
            move(West)
            move(South)
            return 98
    if 83 in positions:
        if ready[83] <= now:
            move(South)
            move(South)
            return 83
    if 19 in positions:
        if ready[19] <= now:
            move(North)
            move(North)
            return 19
    if 4 in positions:
        if ready[4] <= now:
            move(East)
            move(North)
            return 4
    if 100 in positions:
        if ready[100] <= now:
            move(East)
            move(South)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(East)
            return 117
    if 112 in positions:
        if ready[112] <= now:
            move(West)
            move(West)
            move(West)
            return 112
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(West)
            move(South)
            return 97
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(West)
            move(North)
            return 1
    if 18 in positions:
        if ready[18] <= now:
            move(West)
            move(North)
            move(North)
            return 18
    if 82 in positions:
        if ready[82] <= now:
            move(West)
            move(South)
            move(South)
            return 82
    if 67 in positions:
        if ready[67] <= now:
            move(South)
            move(South)
            move(South)
            return 67
    if 35 in positions:
        if ready[35] <= now:
            move(North)
            move(North)
            move(North)
            return 35
    if 20 in positions:
        if ready[20] <= now:
            move(East)
            move(North)
            move(North)
            return 20
    if 84 in positions:
        if ready[84] <= now:
            move(East)
            move(South)
            move(South)
            return 84
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(East)
            move(South)
            return 101
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(East)
            move(North)
            return 5
    if 118 in positions:
        if ready[118] <= now:
            move(East)
            move(East)
            move(East)
            return 118
    return -1

def gn_116(positions):
    if 115 in positions:
        move(West)
        return 115
    if 4 in positions:
        move(North)
        return 4
    if 100 in positions:
        move(South)
        return 100
    if 117 in positions:
        move(East)
        return 117
    if 114 in positions:
        move(West)
        move(West)
        return 114
    if 99 in positions:
        move(West)
        move(South)
        return 99
    if 3 in positions:
        move(West)
        move(North)
        return 3
    if 20 in positions:
        move(North)
        move(North)
        return 20
    if 84 in positions:
        move(South)
        move(South)
        return 84
    if 101 in positions:
        move(East)
        move(South)
        return 101
    if 5 in positions:
        move(East)
        move(North)
        return 5
    if 118 in positions:
        move(East)
        move(East)
        return 118
    if 113 in positions:
        move(West)
        move(West)
        move(West)
        return 113
    if 2 in positions:
        move(West)
        move(West)
        move(North)
        return 2
    if 98 in positions:
        move(West)
        move(West)
        move(South)
        return 98
    if 83 in positions:
        move(West)
        move(South)
        move(South)
        return 83
    if 19 in positions:
        move(West)
        move(North)
        move(North)
        return 19
    if 36 in positions:
        move(North)
        move(North)
        move(North)
        return 36
    if 68 in positions:
        move(South)
        move(South)
        move(South)
        return 68
    if 85 in positions:
        move(East)
        move(South)
        move(South)
        return 85
    if 21 in positions:
        move(East)
        move(North)
        move(North)
        return 21
    if 6 in positions:
        move(East)
        move(East)
        move(North)
        return 6
    if 102 in positions:
        move(East)
        move(East)
        move(South)
        return 102
    if 119 in positions:
        move(East)
        move(East)
        move(East)
        return 119
    return -1

def gnr_116(positions, ready, now):
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            return 115
    if 4 in positions:
        if ready[4] <= now:
            move(North)
            return 4
    if 100 in positions:
        if ready[100] <= now:
            move(South)
            return 100
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            return 117
    if 114 in positions:
        if ready[114] <= now:
            move(West)
            move(West)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(South)
            return 99
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(North)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(North)
            move(North)
            return 20
    if 84 in positions:
        if ready[84] <= now:
            move(South)
            move(South)
            return 84
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(South)
            return 101
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(North)
            return 5
    if 118 in positions:
        if ready[118] <= now:
            move(East)
            move(East)
            return 118
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(West)
            move(West)
            return 113
    if 2 in positions:
        if ready[2] <= now:
            move(West)
            move(West)
            move(North)
            return 2
    if 98 in positions:
        if ready[98] <= now:
            move(West)
            move(West)
            move(South)
            return 98
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(South)
            move(South)
            return 83
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(North)
            move(North)
            return 19
    if 36 in positions:
        if ready[36] <= now:
            move(North)
            move(North)
            move(North)
            return 36
    if 68 in positions:
        if ready[68] <= now:
            move(South)
            move(South)
            move(South)
            return 68
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(South)
            move(South)
            return 85
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(North)
            move(North)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(East)
            move(East)
            move(North)
            return 6
    if 102 in positions:
        if ready[102] <= now:
            move(East)
            move(East)
            move(South)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(East)
            move(East)
            return 119
    return -1

def gn_117(positions):
    if 116 in positions:
        move(West)
        return 116
    if 101 in positions:
        move(South)
        return 101
    if 5 in positions:
        move(North)
        return 5
    if 118 in positions:
        move(East)
        return 118
    if 115 in positions:
        move(West)
        move(West)
        return 115
    if 4 in positions:
        move(West)
        move(North)
        return 4
    if 100 in positions:
        move(West)
        move(South)
        return 100
    if 85 in positions:
        move(South)
        move(South)
        return 85
    if 21 in positions:
        move(North)
        move(North)
        return 21
    if 6 in positions:
        move(East)
        move(North)
        return 6
    if 102 in positions:
        move(East)
        move(South)
        return 102
    if 119 in positions:
        move(East)
        move(East)
        return 119
    if 112 in positions:
        move(East)
        move(East)
        move(East)
        return 112
    if 114 in positions:
        move(West)
        move(West)
        move(West)
        return 114
    if 99 in positions:
        move(West)
        move(West)
        move(South)
        return 99
    if 3 in positions:
        move(West)
        move(West)
        move(North)
        return 3
    if 20 in positions:
        move(West)
        move(North)
        move(North)
        return 20
    if 84 in positions:
        move(West)
        move(South)
        move(South)
        return 84
    if 69 in positions:
        move(South)
        move(South)
        move(South)
        return 69
    if 37 in positions:
        move(North)
        move(North)
        move(North)
        return 37
    if 22 in positions:
        move(East)
        move(North)
        move(North)
        return 22
    if 86 in positions:
        move(East)
        move(South)
        move(South)
        return 86
    if 103 in positions:
        move(East)
        move(East)
        move(South)
        return 103
    if 7 in positions:
        move(East)
        move(East)
        move(North)
        return 7
    return -1

def gnr_117(positions, ready, now):
    if 116 in positions:
        if ready[116] <= now:
            move(West)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(South)
            return 101
    if 5 in positions:
        if ready[5] <= now:
            move(North)
            return 5
    if 118 in positions:
        if ready[118] <= now:
            move(East)
            return 118
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(West)
            return 115
    if 4 in positions:
        if ready[4] <= now:
            move(West)
            move(North)
            return 4
    if 100 in positions:
        if ready[100] <= now:
            move(West)
            move(South)
            return 100
    if 85 in positions:
        if ready[85] <= now:
            move(South)
            move(South)
            return 85
    if 21 in positions:
        if ready[21] <= now:
            move(North)
            move(North)
            return 21
    if 6 in positions:
        if ready[6] <= now:
            move(East)
            move(North)
            return 6
    if 102 in positions:
        if ready[102] <= now:
            move(East)
            move(South)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(East)
            return 119
    if 112 in positions:
        if ready[112] <= now:
            move(East)
            move(East)
            move(East)
            return 112
    if 114 in positions:
        if ready[114] <= now:
            move(West)
            move(West)
            move(West)
            return 114
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(West)
            move(South)
            return 99
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(West)
            move(North)
            return 3
    if 20 in positions:
        if ready[20] <= now:
            move(West)
            move(North)
            move(North)
            return 20
    if 84 in positions:
        if ready[84] <= now:
            move(West)
            move(South)
            move(South)
            return 84
    if 69 in positions:
        if ready[69] <= now:
            move(South)
            move(South)
            move(South)
            return 69
    if 37 in positions:
        if ready[37] <= now:
            move(North)
            move(North)
            move(North)
            return 37
    if 22 in positions:
        if ready[22] <= now:
            move(East)
            move(North)
            move(North)
            return 22
    if 86 in positions:
        if ready[86] <= now:
            move(East)
            move(South)
            move(South)
            return 86
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(East)
            move(South)
            return 103
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(East)
            move(North)
            return 7
    return -1

def gn_118(positions):
    if 117 in positions:
        move(West)
        return 117
    if 6 in positions:
        move(North)
        return 6
    if 102 in positions:
        move(South)
        return 102
    if 119 in positions:
        move(East)
        return 119
    if 112 in positions:
        move(East)
        move(East)
        return 112
    if 116 in positions:
        move(West)
        move(West)
        return 116
    if 101 in positions:
        move(West)
        move(South)
        return 101
    if 5 in positions:
        move(West)
        move(North)
        return 5
    if 22 in positions:
        move(North)
        move(North)
        return 22
    if 86 in positions:
        move(South)
        move(South)
        return 86
    if 103 in positions:
        move(East)
        move(South)
        return 103
    if 7 in positions:
        move(East)
        move(North)
        return 7
    if 0 in positions:
        move(East)
        move(East)
        move(North)
        return 0
    if 96 in positions:
        move(East)
        move(East)
        move(South)
        return 96
    if 113 in positions:
        move(East)
        move(East)
        move(East)
        return 113
    if 115 in positions:
        move(West)
        move(West)
        move(West)
        return 115
    if 4 in positions:
        move(West)
        move(West)
        move(North)
        return 4
    if 100 in positions:
        move(West)
        move(West)
        move(South)
        return 100
    if 85 in positions:
        move(West)
        move(South)
        move(South)
        return 85
    if 21 in positions:
        move(West)
        move(North)
        move(North)
        return 21
    if 38 in positions:
        move(North)
        move(North)
        move(North)
        return 38
    if 70 in positions:
        move(South)
        move(South)
        move(South)
        return 70
    if 87 in positions:
        move(East)
        move(South)
        move(South)
        return 87
    if 23 in positions:
        move(East)
        move(North)
        move(North)
        return 23
    return -1

def gnr_118(positions, ready, now):
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            return 117
    if 6 in positions:
        if ready[6] <= now:
            move(North)
            return 6
    if 102 in positions:
        if ready[102] <= now:
            move(South)
            return 102
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            return 119
    if 112 in positions:
        if ready[112] <= now:
            move(East)
            move(East)
            return 112
    if 116 in positions:
        if ready[116] <= now:
            move(West)
            move(West)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(South)
            return 101
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(North)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(North)
            move(North)
            return 22
    if 86 in positions:
        if ready[86] <= now:
            move(South)
            move(South)
            return 86
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(South)
            return 103
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(North)
            return 7
    if 0 in positions:
        if ready[0] <= now:
            move(East)
            move(East)
            move(North)
            return 0
    if 96 in positions:
        if ready[96] <= now:
            move(East)
            move(East)
            move(South)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(East)
            move(East)
            return 113
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(West)
            move(West)
            return 115
    if 4 in positions:
        if ready[4] <= now:
            move(West)
            move(West)
            move(North)
            return 4
    if 100 in positions:
        if ready[100] <= now:
            move(West)
            move(West)
            move(South)
            return 100
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(South)
            move(South)
            return 85
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(North)
            move(North)
            return 21
    if 38 in positions:
        if ready[38] <= now:
            move(North)
            move(North)
            move(North)
            return 38
    if 70 in positions:
        if ready[70] <= now:
            move(South)
            move(South)
            move(South)
            return 70
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(South)
            move(South)
            return 87
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(North)
            move(North)
            return 23
    return -1

def gn_119(positions):
    if 112 in positions:
        move(East)
        return 112
    if 118 in positions:
        move(West)
        return 118
    if 103 in positions:
        move(South)
        return 103
    if 7 in positions:
        move(North)
        return 7
    if 0 in positions:
        move(East)
        move(North)
        return 0
    if 96 in positions:
        move(East)
        move(South)
        return 96
    if 113 in positions:
        move(East)
        move(East)
        return 113
    if 117 in positions:
        move(West)
        move(West)
        return 117
    if 6 in positions:
        move(West)
        move(North)
        return 6
    if 102 in positions:
        move(West)
        move(South)
        return 102
    if 87 in positions:
        move(South)
        move(South)
        return 87
    if 23 in positions:
        move(North)
        move(North)
        return 23
    if 16 in positions:
        move(East)
        move(North)
        move(North)
        return 16
    if 80 in positions:
        move(East)
        move(South)
        move(South)
        return 80
    if 97 in positions:
        move(East)
        move(East)
        move(South)
        return 97
    if 1 in positions:
        move(East)
        move(East)
        move(North)
        return 1
    if 114 in positions:
        move(East)
        move(East)
        move(East)
        return 114
    if 116 in positions:
        move(West)
        move(West)
        move(West)
        return 116
    if 101 in positions:
        move(West)
        move(West)
        move(South)
        return 101
    if 5 in positions:
        move(West)
        move(West)
        move(North)
        return 5
    if 22 in positions:
        move(West)
        move(North)
        move(North)
        return 22
    if 86 in positions:
        move(West)
        move(South)
        move(South)
        return 86
    if 71 in positions:
        move(South)
        move(South)
        move(South)
        return 71
    if 39 in positions:
        move(North)
        move(North)
        move(North)
        return 39
    return -1

def gnr_119(positions, ready, now):
    if 112 in positions:
        if ready[112] <= now:
            move(East)
            return 112
    if 118 in positions:
        if ready[118] <= now:
            move(West)
            return 118
    if 103 in positions:
        if ready[103] <= now:
            move(South)
            return 103
    if 7 in positions:
        if ready[7] <= now:
            move(North)
            return 7
    if 0 in positions:
        if ready[0] <= now:
            move(East)
            move(North)
            return 0
    if 96 in positions:
        if ready[96] <= now:
            move(East)
            move(South)
            return 96
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(East)
            return 113
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(West)
            return 117
    if 6 in positions:
        if ready[6] <= now:
            move(West)
            move(North)
            return 6
    if 102 in positions:
        if ready[102] <= now:
            move(West)
            move(South)
            return 102
    if 87 in positions:
        if ready[87] <= now:
            move(South)
            move(South)
            return 87
    if 23 in positions:
        if ready[23] <= now:
            move(North)
            move(North)
            return 23
    if 16 in positions:
        if ready[16] <= now:
            move(East)
            move(North)
            move(North)
            return 16
    if 80 in positions:
        if ready[80] <= now:
            move(East)
            move(South)
            move(South)
            return 80
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(East)
            move(South)
            return 97
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(East)
            move(North)
            return 1
    if 114 in positions:
        if ready[114] <= now:
            move(East)
            move(East)
            move(East)
            return 114
    if 116 in positions:
        if ready[116] <= now:
            move(West)
            move(West)
            move(West)
            return 116
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(West)
            move(South)
            return 101
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(West)
            move(North)
            return 5
    if 22 in positions:
        if ready[22] <= now:
            move(West)
            move(North)
            move(North)
            return 22
    if 86 in positions:
        if ready[86] <= now:
            move(West)
            move(South)
            move(South)
            return 86
    if 71 in positions:
        if ready[71] <= now:
            move(South)
            move(South)
            move(South)
            return 71
    if 39 in positions:
        if ready[39] <= now:
            move(North)
            move(North)
            move(North)
            return 39
    return -1

SUN_BOOT_SWEEP = [0, 16, 32, 48, 49, 50, 34, 18, 17, 33, 1, 2, 3, 19, 35, 51, 67, 83, 99, 115, 116, 100, 84, 68, 52, 36, 20, 4, 5, 21, 37, 53, 69, 85, 101, 117, 118, 102, 86, 70, 54, 38, 22, 6, 7, 23, 39, 55, 71, 87, 103, 119, 112, 96, 80, 64, 65, 81, 97, 113, 114, 98, 82, 66]
SUN_BOOT_DIRS = [North, North, North, East, East, South, South, West, North, South, East, East, North, North, North, North, North, North, North, East, South, South, South, South, South, South, South, East, North, North, North, North, North, North, North, East, South, South, South, South, South, South, South, East, North, North, North, North, North, North, North, East, South, South, South, East, North, North, North, East, South, South, South]

def sunflower_tables():
    route1d = (sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63,)
    dist1d = (2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2,)
    next_pos = (16, 2, 18, 4, 20, 6, 22, 0, 0, 0, 0, 0, 0, 0, 0, 0, 32, 1, 34, 3, 36, 5, 38, 7, 0, 0, 0, 0, 0, 0, 0, 0, 48, 17, 50, 19, 52, 21, 54, 23, 0, 0, 0, 0, 0, 0, 0, 0, 64, 33, 66, 35, 68, 37, 70, 39, 0, 0, 0, 0, 0, 0, 0, 0, 80, 49, 82, 51, 84, 53, 86, 55, 0, 0, 0, 0, 0, 0, 0, 0, 96, 65, 98, 67, 100, 69, 102, 71, 0, 0, 0, 0, 0, 0, 0, 0, 112, 81, 114, 83, 116, 85, 118, 87, 0, 0, 0, 0, 0, 0, 0, 0, 113, 97, 115, 99, 117, 101, 119, 103,)
    step_dir = (North, East, North, East, North, East, North, East, North, North, North, North, North, North, North, North, North, South, North, South, North, South, North, South, North, North, North, North, North, North, North, North, North, South, North, South, North, South, North, South, North, North, North, North, North, North, North, North, North, South, North, South, North, South, North, South, North, North, North, North, North, North, North, North, North, South, North, South, North, South, North, South, North, North, North, North, North, North, North, North, North, South, North, South, North, South, North, South, North, North, North, North, North, North, North, North, North, South, North, South, North, South, North, South, North, North, North, North, North, North, North, North, East, South, East, South, East, South, East, South,)
    go_near = (gn_0, gn_1, gn_2, gn_3, gn_4, gn_5, gn_6, gn_7, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_16, gn_17, gn_18, gn_19, gn_20, gn_21, gn_22, gn_23, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_32, gn_33, gn_34, gn_35, gn_36, gn_37, gn_38, gn_39, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_48, gn_49, gn_50, gn_51, gn_52, gn_53, gn_54, gn_55, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_64, gn_65, gn_66, gn_67, gn_68, gn_69, gn_70, gn_71, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_80, gn_81, gn_82, gn_83, gn_84, gn_85, gn_86, gn_87, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_96, gn_97, gn_98, gn_99, gn_100, gn_101, gn_102, gn_103, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_112, gn_113, gn_114, gn_115, gn_116, gn_117, gn_118, gn_119,)
    go_near_ripe = (gnr_0, gnr_1, gnr_2, gnr_3, gnr_4, gnr_5, gnr_6, gnr_7, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_16, gnr_17, gnr_18, gnr_19, gnr_20, gnr_21, gnr_22, gnr_23, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_32, gnr_33, gnr_34, gnr_35, gnr_36, gnr_37, gnr_38, gnr_39, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_48, gnr_49, gnr_50, gnr_51, gnr_52, gnr_53, gnr_54, gnr_55, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_64, gnr_65, gnr_66, gnr_67, gnr_68, gnr_69, gnr_70, gnr_71, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_80, gnr_81, gnr_82, gnr_83, gnr_84, gnr_85, gnr_86, gnr_87, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_96, gnr_97, gnr_98, gnr_99, gnr_100, gnr_101, gnr_102, gnr_103, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_112, gnr_113, gnr_114, gnr_115, gnr_116, gnr_117, gnr_118, gnr_119,)
    return route1d, dist1d, next_pos, step_dir, go_near, go_near_ripe


if __name__ == "__main__":
    lb_sunflowers_single()
