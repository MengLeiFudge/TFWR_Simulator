from __builtins__ import *
# 完整轮时间：尚无该生成版本的完整实机成绩（2026-12-24 v16 Rust 自适应随机 30 轮均值 3:54.839 ± 0.771s；Rust 80 种子配对均省 -0.869s，61/80 胜；原版 C# 12 种子留出均省 -0.775s）。
# 生成自：leaderboard/research/lb_sunflowers_single/sunflower_single_gen.py + leaderboard/research/lb_sunflowers_single/lb_sunflowers_single.py
# 生成配置：leaderboard/research/lb_sunflowers_single/lb_sunflowers_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


def tail_ripe(positions, plen, current, ready, now, dist1d):
    if plen == 3:
        a, b, c = list(positions)
        ra = ready[a]
        rb = ready[b]
        rc = ready[c]
        ua = ra > now
        ub = rb > now
        uc = rc > now
        off = 119 - current
        if not ua:
            if not ub:
                if not uc:
                    # All 3 ripe: exact 3-tile TSP
                    da = dist1d[a + off]
                    db = dist1d[b + off]
                    dc = dist1d[c + off]
                    dab = dist1d[a - b + 119]
                    dac = dist1d[a - c + 119]
                    dbc = dist1d[b - c + 119]
                    s1 = da - dac
                    s2 = db - dbc
                    if s1 <= s2:
                        sc = s1
                        c0 = a
                        c1 = b
                    else:
                        sc = s2
                        c0 = b
                        c1 = a
                    s1 = da - dab
                    s2 = dc - dbc
                    if s1 <= s2:
                        sb = s1
                        b0 = a
                        b1 = c
                    else:
                        sb = s2
                        b0 = c
                        b1 = a
                    s1 = db - dab
                    s2 = dc - dac
                    if s1 <= s2:
                        sa = s1
                        a0 = b
                        a1 = c
                    else:
                        sa = s2
                        a0 = c
                        a1 = b
                    if sc <= sb:
                        if sc <= sa:
                            return (c0, c1, c)
                        return (a0, a1, a)
                    if sb <= sa:
                        return (b0, b1, b)
                    return (a0, a1, a)
                # Only c unripe -> put c last
                if dist1d[a + off] + dist1d[b - c + 119] <= dist1d[b + off] + dist1d[a - c + 119]:
                    return (a, b, c)
                return (b, a, c)
            if not uc:
                # Only b unripe -> put b last
                if dist1d[a + off] + dist1d[c - b + 119] <= dist1d[c + off] + dist1d[a - b + 119]:
                    return (a, c, b)
                return (c, a, b)
            # Only a ripe -> a first, then earlier of b/c
            if rb <= rc:
                return (a, b, c)
            return (a, c, b)
        if not ub:
            if not uc:
                # Only a unripe -> put a last
                if dist1d[b + off] + dist1d[c - a + 119] <= dist1d[c + off] + dist1d[b - a + 119]:
                    return (b, c, a)
                return (c, b, a)
            # Only b ripe -> b first, then earlier of a/c
            if ra <= rc:
                return (b, a, c)
            return (b, c, a)
        if not uc:
            # Only c ripe -> c first, then earlier of a/b
            if ra <= rb:
                return (c, a, b)
            return (c, b, a)
        # All 3 unripe -> sort by ready ascending
        if ra <= rb:
            if rb <= rc:
                return (a, b, c)
            if ra <= rc:
                return (a, c, b)
            return (c, a, b)
        if ra <= rc:
            return (b, a, c)
        if rb <= rc:
            return (b, c, a)
        return (c, b, a)
    if plen == 2:
        a, b = list(positions)
        ra = ready[a]
        rb = ready[b]
        if ra > now:
            if rb > now:
                if ra <= rb:
                    return (a, b)
                return (b, a)
            return (b, a)
        if rb > now:
            return (a, b)
        off = 119 - current
        if dist1d[a + off] <= dist1d[b + off]:
            return (a, b)
        return (b, a)
    for a in positions:
        return (a,)


def tail_fast(positions, plen, current, dist1d):
    if plen == 1:
        for a in positions:
            return (a,)
    if plen == 2:
        a, b = list(positions)
        off = 119 - current
        if dist1d[a + off] <= dist1d[b + off]:
            return (a, b)
        return (b, a)
    a, b, c = list(positions)
    off = 119 - current
    da = dist1d[a + off]
    db = dist1d[b + off]
    dc = dist1d[c + off]
    dab = dist1d[a - b + 119]
    dac = dist1d[a - c + 119]
    dbc = dist1d[b - c + 119]
    s1 = da - dac
    s2 = db - dbc
    if s1 <= s2:
        sc = s1
        c0 = a
        c1 = b
    else:
        sc = s2
        c0 = b
        c1 = a
    s1 = da - dab
    s2 = dc - dbc
    if s1 <= s2:
        sb = s1
        b0 = a
        b1 = c
    else:
        sb = s2
        b0 = c
        b1 = a
    s1 = db - dab
    s2 = dc - dac
    if s1 <= s2:
        sa = s1
        a0 = b
        a1 = c
    else:
        sa = s2
        a0 = c
        a1 = b
    if sc <= sb:
        if sc <= sa:
            return (c0, c1, c)
        return (a0, a1, a)
    if sb <= sa:
        return (b0, b1, b)
    return (a0, a1, a)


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
    free = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ready = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    current = 0
    count = 0
    top = 7
    powered = False
    jumped = False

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
        free[pos] = 0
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
        if count >= 10:
            if num_items(Items.Power) < 1.0:
                if num_items(Items.Fertilizer) >= 1:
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
                    free[target] = 1
                    count -= 1
                    while top > 7:
                        if buckets[top]:
                            break
                        top -= 1
                    powered = True
                    plant(Entities.Sunflower)
                    rk2 = measure()
                    free[target] = 0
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

    route1d, dist1d, next_pos, go_near, go_near_ripe, rp_near = sunflower_tables()

    power = num_items(Items.Power)
    while power < 9250:
        # 15..13
        for level in SUN_HIGH_ALWAYS:
            positions = buckets[level]
            plen = len(positions)
            while plen >= 4:
                now = get_time()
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
                positions.remove(best)
                plen -= 1
                free[best] = 1
                current = best
                if not can_harvest():
                    if ready[best] - get_time() > 0.25:
                        if num_items(Items.Fertilizer) >= 1:
                            if get_water() < 0.8:
                                use_item(Items.Water, 4)
                            use_item(Items.Fertilizer)
                        elif get_water() < 0.85:
                            use_item(Items.Water, 4)
                    elif get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()
                plant(Entities.Sunflower)
                rank = measure()
                while rank >= level:
                    if rank == level:
                        if plen >= 7:
                            break
                    if num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.8:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    harvest()
                    plant(Entities.Sunflower)
                    rank = measure()
                free[best] = 0
                buckets[rank].add(best)
                if rank == level:
                    plen += 1
                if rank >= 10:
                    water = get_water()
                    if water < SUN_WATER_ROLL[rank]:
                        use_item(Items.Water, 4)
                        ready[best] = get_time() + 1.48
                    else:
                        ready[best] = get_time() + 7.4 / (1 + 4 * water)
            if plen:
                order = tail_ripe(positions, plen, current, ready, get_time(), dist1d)
                buckets[level] = set()
                for best in order:
                    route1d[best - current + 119]()
                    plen -= 1
                    free[best] = 1
                    current = best
                    if not can_harvest():
                        if ready[best] - get_time() > 0.25:
                            if num_items(Items.Fertilizer) >= 1:
                                if get_water() < 0.8:
                                    use_item(Items.Water, 4)
                                use_item(Items.Fertilizer)
                            elif get_water() < 0.85:
                                use_item(Items.Water, 4)
                        elif get_water() < 0.85:
                            use_item(Items.Water, 4)
                        while not can_harvest():
                            continue
                    harvest()
                    if plen:
                        plant(Entities.Sunflower)
                        rank = measure()
                        while rank >= level:
                            if num_items(Items.Fertilizer) >= 1:
                                if get_water() < 0.8:
                                    use_item(Items.Water, 4)
                                use_item(Items.Fertilizer)
                            harvest()
                            plant(Entities.Sunflower)
                            rank = measure()
                        free[best] = 0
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
                        while remaining >= 12:
                            if buckets[remaining]:
                                break
                            remaining -= 1
                        do_roll = False
                        if remaining >= 13:
                            do_roll = True
                        elif remaining == 12:
                            if num_items(Items.Fertilizer) >= 1:
                                do_roll = True
                        if do_roll:
                            plant(Entities.Sunflower)
                            rank = measure()
                            while rank >= remaining:
                                if num_items(Items.Fertilizer) >= 1:
                                    if get_water() < 0.8:
                                        use_item(Items.Water, 4)
                                    use_item(Items.Fertilizer)
                                harvest()
                                plant(Entities.Sunflower)
                                rank = measure()
                            free[best] = 0
                            buckets[rank].add(best)
                            if rank >= 10:
                                water = get_water()
                                if water < SUN_WATER_ROLL[rank]:
                                    use_item(Items.Water, 4)
                                    ready[best] = get_time() + 1.48
                                else:
                                    ready[best] = get_time() + 7.4 / (1 + 4 * water)

        # 12
        positions = buckets[12]
        plen = len(positions)
        while plen >= 4:
            now = get_time()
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
            positions.remove(best)
            plen -= 1
            free[best] = 1
            current = best
            if not can_harvest():
                if ready[best] - get_time() > 0.25:
                    if num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.8:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    elif get_water() < 0.85:
                        use_item(Items.Water, 4)
                elif get_water() < 0.85:
                    use_item(Items.Water, 4)
                while not can_harvest():
                    continue
            harvest()
            if num_items(Items.Fertilizer) >= 1:
                plant(Entities.Sunflower)
                rank = measure()
                while rank >= 12:
                    if rank == 12:
                        if plen >= 7:
                            break
                    if num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.8:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    harvest()
                    plant(Entities.Sunflower)
                    rank = measure()
                free[best] = 0
                buckets[rank].add(best)
                if rank == 12:
                    plen += 1
                if rank >= 10:
                    water = get_water()
                    if water < SUN_WATER_ROLL[rank]:
                        use_item(Items.Water, 4)
                        ready[best] = get_time() + 1.48
                    else:
                        ready[best] = get_time() + 7.4 / (1 + 4 * water)
        if plen:
            order = tail_ripe(positions, plen, current, ready, get_time(), dist1d)
            buckets[12] = set()
            for best in order:
                route1d[best - current + 119]()
                plen -= 1
                free[best] = 1
                current = best
                if not can_harvest():
                    if ready[best] - get_time() > 0.25:
                        if num_items(Items.Fertilizer) >= 1:
                            if get_water() < 0.8:
                                use_item(Items.Water, 4)
                            use_item(Items.Fertilizer)
                        elif get_water() < 0.85:
                            use_item(Items.Water, 4)
                    elif get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()
                if plen:
                    if num_items(Items.Fertilizer) >= 1:
                        plant(Entities.Sunflower)
                        rank = measure()
                        while rank >= 12:
                            if num_items(Items.Fertilizer) >= 1:
                                if get_water() < 0.8:
                                    use_item(Items.Water, 4)
                                use_item(Items.Fertilizer)
                            harvest()
                            plant(Entities.Sunflower)
                            rank = measure()
                        free[best] = 0
                        buckets[rank].add(best)
                        if rank >= 10:
                            water = get_water()
                            if water < SUN_WATER_ROLL[rank]:
                                use_item(Items.Water, 4)
                                ready[best] = get_time() + 1.48
                            else:
                                ready[best] = get_time() + 7.4 / (1 + 4 * water)

        # 11
        positions = buckets[11]
        plen = len(positions)
        while plen >= 4:
            now = get_time()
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
            positions.remove(best)
            plen -= 1
            free[best] = 1
            current = best
            if not can_harvest():
                if get_water() < 0.85:
                    use_item(Items.Water, 4)
                while not can_harvest():
                    continue
            harvest()
            if num_items(Items.Fertilizer) >= 3:
                plant(Entities.Sunflower)
                rank = measure()
                while rank >= 11:
                    if num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.8:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    harvest()
                    plant(Entities.Sunflower)
                    rank = measure()
                free[best] = 0
                buckets[rank].add(best)
                if rank >= 9:
                    water = get_water()
                    if water < SUN_WATER_ROLL[rank]:
                        use_item(Items.Water, 4)
                        ready[best] = get_time() + 1.48
                    elif rank == 10:
                        ready[best] = get_time() + 7.4 / (1 + 4 * water)
        if plen:
            order = tail_ripe(positions, plen, current, ready, get_time(), dist1d)
            buckets[11] = set()
            for best in order:
                route1d[best - current + 119]()
                plen -= 1
                free[best] = 1
                current = best
                if not can_harvest():
                    if get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()
                if plen:
                    if num_items(Items.Fertilizer) >= 3:
                        plant(Entities.Sunflower)
                        rank = measure()
                        while rank >= 11:
                            if num_items(Items.Fertilizer) >= 1:
                                if get_water() < 0.8:
                                    use_item(Items.Water, 4)
                                use_item(Items.Fertilizer)
                            harvest()
                            plant(Entities.Sunflower)
                            rank = measure()
                        free[best] = 0
                        buckets[rank].add(best)
                        if rank >= 9:
                            water = get_water()
                            if water < SUN_WATER_ROLL[rank]:
                                use_item(Items.Water, 4)
                                ready[best] = get_time() + 1.48
                            elif rank == 10:
                                ready[best] = get_time() + 7.4 / (1 + 4 * water)

        # 10
        positions = buckets[10]
        plen = len(positions)
        while plen >= 4:
            now = get_time()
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
            positions.remove(best)
            plen -= 1
            free[best] = 1
            current = best
            if not can_harvest():
                if get_water() < 0.85:
                    use_item(Items.Water, 4)
                while not can_harvest():
                    continue
            harvest()
        if plen:
            order = tail_ripe(positions, plen, current, ready, get_time(), dist1d)
            buckets[10] = set()
            for best in order:
                route1d[best - current + 119]()
                free[best] = 1
                current = best
                if not can_harvest():
                    if get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()

        # 9
        positions = buckets[9]
        plen = len(positions)
        while plen >= 4:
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
            positions.remove(best)
            plen -= 1
            free[best] = 1
            current = best
            if not can_harvest():
                if get_water() < 0.85:
                    use_item(Items.Water, 4)
                while not can_harvest():
                    continue
            harvest()
        if plen:
            order = tail_fast(positions, plen, current, dist1d)
            buckets[9] = set()
            for best in order:
                route1d[best - current + 119]()
                free[best] = 1
                current = best
                if not can_harvest():
                    if get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()

        # 8
        positions = buckets[8]
        plen = len(positions)
        while plen >= 4:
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
            positions.remove(best)
            plen -= 1
            free[best] = 1
            current = best
            harvest()
        if plen:
            order = tail_fast(positions, plen, current, dist1d)
            buckets[8] = set()
            for best in order:
                route1d[best - current + 119]()
                free[best] = 1
                current = best
                harvest()

        # 7 (keep 9)
        positions = buckets[7]
        plen = len(positions)
        while plen >= 10:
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
            positions.remove(best)
            plen -= 1
            free[best] = 1
            current = best
            harvest()

        power = num_items(Items.Power)
        if power >= 9250:
            count = 9
            break

        # Replant 55 tiles
        plant(Entities.Sunflower)
        rank = measure()
        free[current] = 0
        buckets[rank].add(current)
        if rank >= 12:
            water = get_water()
            if water < SUN_WATER_EARLY[rank]:
                use_item(Items.Water, 4)
                ready[current] = get_time() + 1.48
            else:
                ready[current] = get_time() + 7.4 / (1 + 4 * water)
        elif rank >= 10:
            ready[current] = 0
        for _ in range(26):
            pos = rp_near[current](free)
            if pos < 0:
                pos = next_pos[current]
                while not free[pos]:
                    pos = next_pos[pos]
                route1d[pos - current + 119]()
            current = pos
            plant(Entities.Sunflower)
            rank = measure()
            free[pos] = 0
            buckets[rank].add(pos)
            if rank >= 12:
                water = get_water()
                if water < SUN_WATER_EARLY[rank]:
                    use_item(Items.Water, 4)
                    ready[pos] = get_time() + 1.48
                else:
                    ready[pos] = get_time() + 7.4 / (1 + 4 * water)
            elif rank >= 10:
                ready[pos] = 0
        for _ in range(25):
            pos = rp_near[current](free)
            if pos < 0:
                pos = next_pos[current]
                while not free[pos]:
                    pos = next_pos[pos]
                route1d[pos - current + 119]()
            current = pos
            plant(Entities.Sunflower)
            rank = measure()
            free[pos] = 0
            buckets[rank].add(pos)
            if rank >= 11:
                water = get_water()
                if water < SUN_WATER[rank]:
                    use_item(Items.Water, 4)
                    ready[pos] = get_time() + 1.48
                else:
                    ready[pos] = get_time() + 7.4 / (1 + 4 * water)
            elif rank == 10:
                ready[pos] = 0
        for _ in range(3):
            pos = rp_near[current](free)
            if pos < 0:
                pos = next_pos[current]
                while not free[pos]:
                    pos = next_pos[pos]
                route1d[pos - current + 119]()
            current = pos
            plant(Entities.Sunflower)
            rank = measure()
            while rank == 15:
                if num_items(Items.Fertilizer) >= 1:
                    if get_water() < 0.8:
                        use_item(Items.Water, 4)
                    use_item(Items.Fertilizer)
                harvest()
                plant(Entities.Sunflower)
                rank = measure()
            free[pos] = 0
            buckets[rank].add(pos)
            if rank >= 10:
                water = get_water()
                if water < SUN_WATER[rank]:
                    use_item(Items.Water, 4)
                    ready[pos] = get_time() + 1.48
                else:
                    ready[pos] = get_time() + 7.4 / (1 + 4 * water)

    # Endgame
    while True:
        power = num_items(Items.Power)
        if power >= 10000:
            return
        cap = min(64, 11 + (10018 - power) // 8)
        reroll_from = cap - 3
        while count < cap:
            if free[current]:
                pos = current
            else:
                pos = rp_near[current](free)
                if pos < 0:
                    pos = next_pos[current]
                    while not free[pos]:
                        pos = next_pos[pos]
                    route1d[pos - current + 119]()
                current = pos
            plant(Entities.Sunflower)
            rank = measure()
            if count >= reroll_from:
                while rank == 15:
                    if num_items(Items.Fertilizer) >= 1:
                        if get_water() < 0.8:
                            use_item(Items.Water, 4)
                        use_item(Items.Fertilizer)
                    harvest()
                    if num_items(Items.Power) >= 10000:
                        return
                    plant(Entities.Sunflower)
                    rank = measure()
            free[pos] = 0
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

        for level in SUN_HIGH:
            positions = buckets[level]
            is_hi13 = level >= 13
            while positions:
                if count < 10:
                    break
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
                free[best] = 1
                current = best
                if not can_harvest():
                    if ready[best] - get_time() > 0.25:
                        if num_items(Items.Fertilizer) >= 1:
                            if get_water() < 0.8:
                                use_item(Items.Water, 4)
                            use_item(Items.Fertilizer)
                        elif get_water() < 0.85:
                            use_item(Items.Water, 4)
                    elif get_water() < 0.85:
                        use_item(Items.Water, 4)
                    while not can_harvest():
                        continue
                harvest()
                count -= 1
                if num_items(Items.Power) >= 10000:
                    return
                if count > 20:
                    if num_items(Items.Power) + (count - 10) * 8 < 10020:
                        if positions:
                            do_r = is_hi13
                            if not do_r:
                                if num_items(Items.Fertilizer) >= 1:
                                    do_r = True
                            if do_r:
                                plant(Entities.Sunflower)
                                rank = measure()
                                while rank >= level:
                                    if num_items(Items.Fertilizer) >= 1:
                                        if get_water() < 0.8:
                                            use_item(Items.Water, 4)
                                        use_item(Items.Fertilizer)
                                    harvest()
                                    if num_items(Items.Power) >= 10000:
                                        return
                                    plant(Entities.Sunflower)
                                    rank = measure()
                                free[best] = 0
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
                            while remaining >= 12:
                                if buckets[remaining]:
                                    break
                                remaining -= 1
                            do_r = False
                            if remaining >= 13:
                                do_r = True
                            elif remaining == 12:
                                if num_items(Items.Fertilizer) >= 1:
                                    do_r = True
                            if do_r:
                                plant(Entities.Sunflower)
                                rank = measure()
                                while rank >= remaining:
                                    if num_items(Items.Fertilizer) >= 1:
                                        if get_water() < 0.8:
                                            use_item(Items.Water, 4)
                                        use_item(Items.Fertilizer)
                                    harvest()
                                    if num_items(Items.Power) >= 10000:
                                        return
                                    plant(Entities.Sunflower)
                                    rank = measure()
                                free[best] = 0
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
            while positions:
                if count < 10:
                    break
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
                free[best] = 1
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
                if level == 11:
                    if positions:
                        if count > 20:
                            if num_items(Items.Power) + (count - 10) * 8 < 10020:
                                if num_items(Items.Fertilizer) >= 3:
                                    plant(Entities.Sunflower)
                                    rank = measure()
                                    while rank >= 11:
                                        if num_items(Items.Fertilizer) >= 1:
                                            if get_water() < 0.8:
                                                use_item(Items.Water, 4)
                                            use_item(Items.Fertilizer)
                                        harvest()
                                        if num_items(Items.Power) >= 10000:
                                            return
                                        plant(Entities.Sunflower)
                                        rank = measure()
                                    free[best] = 0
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
            while positions:
                if count < 10:
                    break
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
                free[best] = 1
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


SUN_WATER = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.0, 0.12, 0.36, 0.6, 0.66, 0.72]
SUN_WATER_EARLY = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.0, 0.0, 0.15, 0.35, 0.46, 0.52]
SUN_WATER_ROLL = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0.75, 0.45, 0.55, 0.62, 0.66, 0.7, 0.72]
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
    if 17 in positions:
        move(East)
        move(North)
        return 17
    if 113 in positions:
        move(East)
        move(South)
        return 113
    if 2 in positions:
        move(East)
        move(East)
        return 2
    if 6 in positions:
        move(West)
        move(West)
        return 6
    if 23 in positions:
        move(West)
        move(North)
        return 23
    if 119 in positions:
        move(West)
        move(South)
        return 119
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
    if 33 in positions:
        move(East)
        move(North)
        move(North)
        return 33
    if 97 in positions:
        move(East)
        move(South)
        move(South)
        return 97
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
    if 39 in positions:
        move(West)
        move(North)
        move(North)
        return 39
    if 103 in positions:
        move(West)
        move(South)
        move(South)
        return 103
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
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(North)
            return 17
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(South)
            return 113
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
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(North)
            return 23
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(South)
            return 119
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
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(North)
            move(North)
            return 33
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(South)
            move(South)
            return 97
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
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(North)
            move(North)
            return 39
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(South)
            move(South)
            return 103
    return -1

def rp_0(free):
    if free[16]:
        move(North)
        return 16
    if free[112]:
        move(South)
        return 112
    if free[1]:
        move(East)
        return 1
    if free[7]:
        move(West)
        return 7
    if free[32]:
        move(North)
        move(North)
        return 32
    if free[96]:
        move(South)
        move(South)
        return 96
    if free[17]:
        move(East)
        move(North)
        return 17
    if free[113]:
        move(East)
        move(South)
        return 113
    if free[2]:
        move(East)
        move(East)
        return 2
    if free[6]:
        move(West)
        move(West)
        return 6
    if free[23]:
        move(West)
        move(North)
        return 23
    if free[119]:
        move(West)
        move(South)
        return 119
    return -1

def gn_1(positions):
    if 0 in positions:
        move(West)
        return 0
    if 17 in positions:
        move(North)
        return 17
    if 113 in positions:
        move(South)
        return 113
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
    if 33 in positions:
        move(North)
        move(North)
        return 33
    if 97 in positions:
        move(South)
        move(South)
        return 97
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
    if 49 in positions:
        move(North)
        move(North)
        move(North)
        return 49
    if 81 in positions:
        move(South)
        move(South)
        move(South)
        return 81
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
    if 19 in positions:
        move(East)
        move(East)
        move(North)
        return 19
    if 115 in positions:
        move(East)
        move(East)
        move(South)
        return 115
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
    if 23 in positions:
        move(West)
        move(West)
        move(North)
        return 23
    if 119 in positions:
        move(West)
        move(West)
        move(South)
        return 119
    return -1

def gnr_1(positions, ready, now):
    if 0 in positions:
        if ready[0] <= now:
            move(West)
            return 0
    if 17 in positions:
        if ready[17] <= now:
            move(North)
            return 17
    if 113 in positions:
        if ready[113] <= now:
            move(South)
            return 113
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
    if 33 in positions:
        if ready[33] <= now:
            move(North)
            move(North)
            return 33
    if 97 in positions:
        if ready[97] <= now:
            move(South)
            move(South)
            return 97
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
    if 49 in positions:
        if ready[49] <= now:
            move(North)
            move(North)
            move(North)
            return 49
    if 81 in positions:
        if ready[81] <= now:
            move(South)
            move(South)
            move(South)
            return 81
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
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(East)
            move(North)
            return 19
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(East)
            move(South)
            return 115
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
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(West)
            move(North)
            return 23
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(West)
            move(South)
            return 119
    return -1

def rp_1(free):
    if free[0]:
        move(West)
        return 0
    if free[17]:
        move(North)
        return 17
    if free[113]:
        move(South)
        return 113
    if free[2]:
        move(East)
        return 2
    if free[16]:
        move(West)
        move(North)
        return 16
    if free[112]:
        move(West)
        move(South)
        return 112
    if free[33]:
        move(North)
        move(North)
        return 33
    if free[97]:
        move(South)
        move(South)
        return 97
    if free[18]:
        move(East)
        move(North)
        return 18
    if free[114]:
        move(East)
        move(South)
        return 114
    if free[3]:
        move(East)
        move(East)
        return 3
    if free[7]:
        move(West)
        move(West)
        return 7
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
    if 17 in positions:
        move(West)
        move(North)
        return 17
    if 113 in positions:
        move(West)
        move(South)
        return 113
    if 34 in positions:
        move(North)
        move(North)
        return 34
    if 98 in positions:
        move(South)
        move(South)
        return 98
    if 19 in positions:
        move(East)
        move(North)
        return 19
    if 115 in positions:
        move(East)
        move(South)
        return 115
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
    if 33 in positions:
        move(West)
        move(North)
        move(North)
        return 33
    if 97 in positions:
        move(West)
        move(South)
        move(South)
        return 97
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
    if 35 in positions:
        move(East)
        move(North)
        move(North)
        return 35
    if 99 in positions:
        move(East)
        move(South)
        move(South)
        return 99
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
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(North)
            return 17
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(South)
            return 113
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
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(North)
            return 19
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(South)
            return 115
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
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(North)
            move(North)
            return 33
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(South)
            move(South)
            return 97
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
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(North)
            move(North)
            return 35
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(South)
            move(South)
            return 99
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

def rp_2(free):
    if free[1]:
        move(West)
        return 1
    if free[18]:
        move(North)
        return 18
    if free[114]:
        move(South)
        return 114
    if free[3]:
        move(East)
        return 3
    if free[0]:
        move(West)
        move(West)
        return 0
    if free[17]:
        move(West)
        move(North)
        return 17
    if free[113]:
        move(West)
        move(South)
        return 113
    if free[34]:
        move(North)
        move(North)
        return 34
    if free[98]:
        move(South)
        move(South)
        return 98
    if free[19]:
        move(East)
        move(North)
        return 19
    if free[115]:
        move(East)
        move(South)
        return 115
    if free[4]:
        move(East)
        move(East)
        return 4
    return -1

def gn_3(positions):
    if 2 in positions:
        move(West)
        return 2
    if 19 in positions:
        move(North)
        return 19
    if 115 in positions:
        move(South)
        return 115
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
    if 35 in positions:
        move(North)
        move(North)
        return 35
    if 99 in positions:
        move(South)
        move(South)
        return 99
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
    if 17 in positions:
        move(West)
        move(West)
        move(North)
        return 17
    if 113 in positions:
        move(West)
        move(West)
        move(South)
        return 113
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
    if 51 in positions:
        move(North)
        move(North)
        move(North)
        return 51
    if 83 in positions:
        move(South)
        move(South)
        move(South)
        return 83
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
    if 21 in positions:
        move(East)
        move(East)
        move(North)
        return 21
    if 117 in positions:
        move(East)
        move(East)
        move(South)
        return 117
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
    if 19 in positions:
        if ready[19] <= now:
            move(North)
            return 19
    if 115 in positions:
        if ready[115] <= now:
            move(South)
            return 115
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
    if 35 in positions:
        if ready[35] <= now:
            move(North)
            move(North)
            return 35
    if 99 in positions:
        if ready[99] <= now:
            move(South)
            move(South)
            return 99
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
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(West)
            move(North)
            return 17
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(West)
            move(South)
            return 113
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
    if 51 in positions:
        if ready[51] <= now:
            move(North)
            move(North)
            move(North)
            return 51
    if 83 in positions:
        if ready[83] <= now:
            move(South)
            move(South)
            move(South)
            return 83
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
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(East)
            move(North)
            return 21
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(East)
            move(South)
            return 117
    if 6 in positions:
        if ready[6] <= now:
            move(East)
            move(East)
            move(East)
            return 6
    return -1

def rp_3(free):
    if free[2]:
        move(West)
        return 2
    if free[19]:
        move(North)
        return 19
    if free[115]:
        move(South)
        return 115
    if free[4]:
        move(East)
        return 4
    if free[1]:
        move(West)
        move(West)
        return 1
    if free[18]:
        move(West)
        move(North)
        return 18
    if free[114]:
        move(West)
        move(South)
        return 114
    if free[35]:
        move(North)
        move(North)
        return 35
    if free[99]:
        move(South)
        move(South)
        return 99
    if free[20]:
        move(East)
        move(North)
        return 20
    if free[116]:
        move(East)
        move(South)
        return 116
    if free[5]:
        move(East)
        move(East)
        return 5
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
    if 19 in positions:
        move(West)
        move(North)
        return 19
    if 115 in positions:
        move(West)
        move(South)
        return 115
    if 36 in positions:
        move(North)
        move(North)
        return 36
    if 100 in positions:
        move(South)
        move(South)
        return 100
    if 21 in positions:
        move(East)
        move(North)
        return 21
    if 117 in positions:
        move(East)
        move(South)
        return 117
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
    if 35 in positions:
        move(West)
        move(North)
        move(North)
        return 35
    if 99 in positions:
        move(West)
        move(South)
        move(South)
        return 99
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
    if 37 in positions:
        move(East)
        move(North)
        move(North)
        return 37
    if 101 in positions:
        move(East)
        move(South)
        move(South)
        return 101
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
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(North)
            return 19
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(South)
            return 115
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
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(North)
            return 21
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(South)
            return 117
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
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(North)
            move(North)
            return 35
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(South)
            move(South)
            return 99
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
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(North)
            move(North)
            return 37
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(South)
            move(South)
            return 101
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

def rp_4(free):
    if free[3]:
        move(West)
        return 3
    if free[20]:
        move(North)
        return 20
    if free[116]:
        move(South)
        return 116
    if free[5]:
        move(East)
        return 5
    if free[2]:
        move(West)
        move(West)
        return 2
    if free[19]:
        move(West)
        move(North)
        return 19
    if free[115]:
        move(West)
        move(South)
        return 115
    if free[36]:
        move(North)
        move(North)
        return 36
    if free[100]:
        move(South)
        move(South)
        return 100
    if free[21]:
        move(East)
        move(North)
        return 21
    if free[117]:
        move(East)
        move(South)
        return 117
    if free[6]:
        move(East)
        move(East)
        return 6
    return -1

def gn_5(positions):
    if 4 in positions:
        move(West)
        return 4
    if 21 in positions:
        move(North)
        return 21
    if 117 in positions:
        move(South)
        return 117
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
    if 37 in positions:
        move(North)
        move(North)
        return 37
    if 101 in positions:
        move(South)
        move(South)
        return 101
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
    if 19 in positions:
        move(West)
        move(West)
        move(North)
        return 19
    if 115 in positions:
        move(West)
        move(West)
        move(South)
        return 115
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
    if 53 in positions:
        move(North)
        move(North)
        move(North)
        return 53
    if 85 in positions:
        move(South)
        move(South)
        move(South)
        return 85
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
    if 23 in positions:
        move(East)
        move(East)
        move(North)
        return 23
    if 119 in positions:
        move(East)
        move(East)
        move(South)
        return 119
    return -1

def gnr_5(positions, ready, now):
    if 4 in positions:
        if ready[4] <= now:
            move(West)
            return 4
    if 21 in positions:
        if ready[21] <= now:
            move(North)
            return 21
    if 117 in positions:
        if ready[117] <= now:
            move(South)
            return 117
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
    if 37 in positions:
        if ready[37] <= now:
            move(North)
            move(North)
            return 37
    if 101 in positions:
        if ready[101] <= now:
            move(South)
            move(South)
            return 101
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
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(West)
            move(North)
            return 19
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(West)
            move(South)
            return 115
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
    if 53 in positions:
        if ready[53] <= now:
            move(North)
            move(North)
            move(North)
            return 53
    if 85 in positions:
        if ready[85] <= now:
            move(South)
            move(South)
            move(South)
            return 85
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
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(East)
            move(North)
            return 23
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(East)
            move(South)
            return 119
    return -1

def rp_5(free):
    if free[4]:
        move(West)
        return 4
    if free[21]:
        move(North)
        return 21
    if free[117]:
        move(South)
        return 117
    if free[6]:
        move(East)
        return 6
    if free[3]:
        move(West)
        move(West)
        return 3
    if free[20]:
        move(West)
        move(North)
        return 20
    if free[116]:
        move(West)
        move(South)
        return 116
    if free[37]:
        move(North)
        move(North)
        return 37
    if free[101]:
        move(South)
        move(South)
        return 101
    if free[22]:
        move(East)
        move(North)
        return 22
    if free[118]:
        move(East)
        move(South)
        return 118
    if free[7]:
        move(East)
        move(East)
        return 7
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
    if 21 in positions:
        move(West)
        move(North)
        return 21
    if 117 in positions:
        move(West)
        move(South)
        return 117
    if 38 in positions:
        move(North)
        move(North)
        return 38
    if 102 in positions:
        move(South)
        move(South)
        return 102
    if 23 in positions:
        move(East)
        move(North)
        return 23
    if 119 in positions:
        move(East)
        move(South)
        return 119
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
    if 37 in positions:
        move(West)
        move(North)
        move(North)
        return 37
    if 101 in positions:
        move(West)
        move(South)
        move(South)
        return 101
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
    if 39 in positions:
        move(East)
        move(North)
        move(North)
        return 39
    if 103 in positions:
        move(East)
        move(South)
        move(South)
        return 103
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
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(North)
            return 21
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(South)
            return 117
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
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(North)
            return 23
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(South)
            return 119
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
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(North)
            move(North)
            return 37
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(South)
            move(South)
            return 101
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
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(North)
            move(North)
            return 39
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(South)
            move(South)
            return 103
    return -1

def rp_6(free):
    if free[5]:
        move(West)
        return 5
    if free[22]:
        move(North)
        return 22
    if free[118]:
        move(South)
        return 118
    if free[7]:
        move(East)
        return 7
    if free[0]:
        move(East)
        move(East)
        return 0
    if free[4]:
        move(West)
        move(West)
        return 4
    if free[21]:
        move(West)
        move(North)
        return 21
    if free[117]:
        move(West)
        move(South)
        return 117
    if free[38]:
        move(North)
        move(North)
        return 38
    if free[102]:
        move(South)
        move(South)
        return 102
    if free[23]:
        move(East)
        move(North)
        return 23
    if free[119]:
        move(East)
        move(South)
        return 119
    return -1

def gn_7(positions):
    if 0 in positions:
        move(East)
        return 0
    if 6 in positions:
        move(West)
        return 6
    if 23 in positions:
        move(North)
        return 23
    if 119 in positions:
        move(South)
        return 119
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
    if 39 in positions:
        move(North)
        move(North)
        return 39
    if 103 in positions:
        move(South)
        move(South)
        return 103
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
    if 17 in positions:
        move(East)
        move(East)
        move(North)
        return 17
    if 113 in positions:
        move(East)
        move(East)
        move(South)
        return 113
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
    if 21 in positions:
        move(West)
        move(West)
        move(North)
        return 21
    if 117 in positions:
        move(West)
        move(West)
        move(South)
        return 117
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
    if 55 in positions:
        move(North)
        move(North)
        move(North)
        return 55
    if 87 in positions:
        move(South)
        move(South)
        move(South)
        return 87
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
    if 23 in positions:
        if ready[23] <= now:
            move(North)
            return 23
    if 119 in positions:
        if ready[119] <= now:
            move(South)
            return 119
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
    if 39 in positions:
        if ready[39] <= now:
            move(North)
            move(North)
            return 39
    if 103 in positions:
        if ready[103] <= now:
            move(South)
            move(South)
            return 103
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
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(East)
            move(North)
            return 17
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(East)
            move(South)
            return 113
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
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(West)
            move(North)
            return 21
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(West)
            move(South)
            return 117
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
    if 55 in positions:
        if ready[55] <= now:
            move(North)
            move(North)
            move(North)
            return 55
    if 87 in positions:
        if ready[87] <= now:
            move(South)
            move(South)
            move(South)
            return 87
    return -1

def rp_7(free):
    if free[0]:
        move(East)
        return 0
    if free[6]:
        move(West)
        return 6
    if free[23]:
        move(North)
        return 23
    if free[119]:
        move(South)
        return 119
    if free[16]:
        move(East)
        move(North)
        return 16
    if free[112]:
        move(East)
        move(South)
        return 112
    if free[1]:
        move(East)
        move(East)
        return 1
    if free[5]:
        move(West)
        move(West)
        return 5
    if free[22]:
        move(West)
        move(North)
        return 22
    if free[118]:
        move(West)
        move(South)
        return 118
    if free[39]:
        move(North)
        move(North)
        return 39
    if free[103]:
        move(South)
        move(South)
        return 103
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
    if 1 in positions:
        move(East)
        move(South)
        return 1
    if 33 in positions:
        move(East)
        move(North)
        return 33
    if 18 in positions:
        move(East)
        move(East)
        return 18
    if 22 in positions:
        move(West)
        move(West)
        return 22
    if 7 in positions:
        move(West)
        move(South)
        return 7
    if 39 in positions:
        move(West)
        move(North)
        return 39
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
    if 49 in positions:
        move(East)
        move(North)
        move(North)
        return 49
    if 113 in positions:
        move(East)
        move(South)
        move(South)
        return 113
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
    if 55 in positions:
        move(West)
        move(North)
        move(North)
        return 55
    if 119 in positions:
        move(West)
        move(South)
        move(South)
        return 119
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
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(South)
            return 1
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(North)
            return 33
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
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(South)
            return 7
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(North)
            return 39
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
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(North)
            move(North)
            return 49
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(South)
            move(South)
            return 113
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
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(North)
            move(North)
            return 55
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(South)
            move(South)
            return 119
    return -1

def rp_16(free):
    if free[0]:
        move(South)
        return 0
    if free[32]:
        move(North)
        return 32
    if free[17]:
        move(East)
        return 17
    if free[23]:
        move(West)
        return 23
    if free[48]:
        move(North)
        move(North)
        return 48
    if free[112]:
        move(South)
        move(South)
        return 112
    if free[1]:
        move(East)
        move(South)
        return 1
    if free[33]:
        move(East)
        move(North)
        return 33
    if free[18]:
        move(East)
        move(East)
        return 18
    if free[22]:
        move(West)
        move(West)
        return 22
    if free[7]:
        move(West)
        move(South)
        return 7
    if free[39]:
        move(West)
        move(North)
        return 39
    return -1

def gn_17(positions):
    if 16 in positions:
        move(West)
        return 16
    if 1 in positions:
        move(South)
        return 1
    if 33 in positions:
        move(North)
        return 33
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
    if 49 in positions:
        move(North)
        move(North)
        return 49
    if 113 in positions:
        move(South)
        move(South)
        return 113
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
    if 65 in positions:
        move(North)
        move(North)
        move(North)
        return 65
    if 97 in positions:
        move(South)
        move(South)
        move(South)
        return 97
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
    if 3 in positions:
        move(East)
        move(East)
        move(South)
        return 3
    if 35 in positions:
        move(East)
        move(East)
        move(North)
        return 35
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
    if 7 in positions:
        move(West)
        move(West)
        move(South)
        return 7
    if 39 in positions:
        move(West)
        move(West)
        move(North)
        return 39
    return -1

def gnr_17(positions, ready, now):
    if 16 in positions:
        if ready[16] <= now:
            move(West)
            return 16
    if 1 in positions:
        if ready[1] <= now:
            move(South)
            return 1
    if 33 in positions:
        if ready[33] <= now:
            move(North)
            return 33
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
    if 49 in positions:
        if ready[49] <= now:
            move(North)
            move(North)
            return 49
    if 113 in positions:
        if ready[113] <= now:
            move(South)
            move(South)
            return 113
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
    if 65 in positions:
        if ready[65] <= now:
            move(North)
            move(North)
            move(North)
            return 65
    if 97 in positions:
        if ready[97] <= now:
            move(South)
            move(South)
            move(South)
            return 97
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
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(East)
            move(South)
            return 3
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(East)
            move(North)
            return 35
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
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(West)
            move(South)
            return 7
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(West)
            move(North)
            return 39
    return -1

def rp_17(free):
    if free[16]:
        move(West)
        return 16
    if free[1]:
        move(South)
        return 1
    if free[33]:
        move(North)
        return 33
    if free[18]:
        move(East)
        return 18
    if free[0]:
        move(West)
        move(South)
        return 0
    if free[32]:
        move(West)
        move(North)
        return 32
    if free[49]:
        move(North)
        move(North)
        return 49
    if free[113]:
        move(South)
        move(South)
        return 113
    if free[2]:
        move(East)
        move(South)
        return 2
    if free[34]:
        move(East)
        move(North)
        return 34
    if free[19]:
        move(East)
        move(East)
        return 19
    if free[23]:
        move(West)
        move(West)
        return 23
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
    if 1 in positions:
        move(West)
        move(South)
        return 1
    if 33 in positions:
        move(West)
        move(North)
        return 33
    if 50 in positions:
        move(North)
        move(North)
        return 50
    if 114 in positions:
        move(South)
        move(South)
        return 114
    if 3 in positions:
        move(East)
        move(South)
        return 3
    if 35 in positions:
        move(East)
        move(North)
        return 35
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
    if 49 in positions:
        move(West)
        move(North)
        move(North)
        return 49
    if 113 in positions:
        move(West)
        move(South)
        move(South)
        return 113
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
    if 51 in positions:
        move(East)
        move(North)
        move(North)
        return 51
    if 115 in positions:
        move(East)
        move(South)
        move(South)
        return 115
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
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(South)
            return 1
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(North)
            return 33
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
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(South)
            return 3
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(North)
            return 35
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
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(North)
            move(North)
            return 49
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(South)
            move(South)
            return 113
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
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(North)
            move(North)
            return 51
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(South)
            move(South)
            return 115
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

def rp_18(free):
    if free[17]:
        move(West)
        return 17
    if free[2]:
        move(South)
        return 2
    if free[34]:
        move(North)
        return 34
    if free[19]:
        move(East)
        return 19
    if free[16]:
        move(West)
        move(West)
        return 16
    if free[1]:
        move(West)
        move(South)
        return 1
    if free[33]:
        move(West)
        move(North)
        return 33
    if free[50]:
        move(North)
        move(North)
        return 50
    if free[114]:
        move(South)
        move(South)
        return 114
    if free[3]:
        move(East)
        move(South)
        return 3
    if free[35]:
        move(East)
        move(North)
        return 35
    if free[20]:
        move(East)
        move(East)
        return 20
    return -1

def gn_19(positions):
    if 18 in positions:
        move(West)
        return 18
    if 3 in positions:
        move(South)
        return 3
    if 35 in positions:
        move(North)
        return 35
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
    if 51 in positions:
        move(North)
        move(North)
        return 51
    if 115 in positions:
        move(South)
        move(South)
        return 115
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
    if 1 in positions:
        move(West)
        move(West)
        move(South)
        return 1
    if 33 in positions:
        move(West)
        move(West)
        move(North)
        return 33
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
    if 67 in positions:
        move(North)
        move(North)
        move(North)
        return 67
    if 99 in positions:
        move(South)
        move(South)
        move(South)
        return 99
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
    if 5 in positions:
        move(East)
        move(East)
        move(South)
        return 5
    if 37 in positions:
        move(East)
        move(East)
        move(North)
        return 37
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
    if 3 in positions:
        if ready[3] <= now:
            move(South)
            return 3
    if 35 in positions:
        if ready[35] <= now:
            move(North)
            return 35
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
    if 51 in positions:
        if ready[51] <= now:
            move(North)
            move(North)
            return 51
    if 115 in positions:
        if ready[115] <= now:
            move(South)
            move(South)
            return 115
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
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(West)
            move(South)
            return 1
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(West)
            move(North)
            return 33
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
    if 67 in positions:
        if ready[67] <= now:
            move(North)
            move(North)
            move(North)
            return 67
    if 99 in positions:
        if ready[99] <= now:
            move(South)
            move(South)
            move(South)
            return 99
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
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(East)
            move(South)
            return 5
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(East)
            move(North)
            return 37
    if 22 in positions:
        if ready[22] <= now:
            move(East)
            move(East)
            move(East)
            return 22
    return -1

def rp_19(free):
    if free[18]:
        move(West)
        return 18
    if free[3]:
        move(South)
        return 3
    if free[35]:
        move(North)
        return 35
    if free[20]:
        move(East)
        return 20
    if free[17]:
        move(West)
        move(West)
        return 17
    if free[2]:
        move(West)
        move(South)
        return 2
    if free[34]:
        move(West)
        move(North)
        return 34
    if free[51]:
        move(North)
        move(North)
        return 51
    if free[115]:
        move(South)
        move(South)
        return 115
    if free[4]:
        move(East)
        move(South)
        return 4
    if free[36]:
        move(East)
        move(North)
        return 36
    if free[21]:
        move(East)
        move(East)
        return 21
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
    if 3 in positions:
        move(West)
        move(South)
        return 3
    if 35 in positions:
        move(West)
        move(North)
        return 35
    if 52 in positions:
        move(North)
        move(North)
        return 52
    if 116 in positions:
        move(South)
        move(South)
        return 116
    if 5 in positions:
        move(East)
        move(South)
        return 5
    if 37 in positions:
        move(East)
        move(North)
        return 37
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
    if 51 in positions:
        move(West)
        move(North)
        move(North)
        return 51
    if 115 in positions:
        move(West)
        move(South)
        move(South)
        return 115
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
    if 53 in positions:
        move(East)
        move(North)
        move(North)
        return 53
    if 117 in positions:
        move(East)
        move(South)
        move(South)
        return 117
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
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(South)
            return 3
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(North)
            return 35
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
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(South)
            return 5
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(North)
            return 37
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
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(North)
            move(North)
            return 51
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(South)
            move(South)
            return 115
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
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(North)
            move(North)
            return 53
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(South)
            move(South)
            return 117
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

def rp_20(free):
    if free[19]:
        move(West)
        return 19
    if free[4]:
        move(South)
        return 4
    if free[36]:
        move(North)
        return 36
    if free[21]:
        move(East)
        return 21
    if free[18]:
        move(West)
        move(West)
        return 18
    if free[3]:
        move(West)
        move(South)
        return 3
    if free[35]:
        move(West)
        move(North)
        return 35
    if free[52]:
        move(North)
        move(North)
        return 52
    if free[116]:
        move(South)
        move(South)
        return 116
    if free[5]:
        move(East)
        move(South)
        return 5
    if free[37]:
        move(East)
        move(North)
        return 37
    if free[22]:
        move(East)
        move(East)
        return 22
    return -1

def gn_21(positions):
    if 20 in positions:
        move(West)
        return 20
    if 5 in positions:
        move(South)
        return 5
    if 37 in positions:
        move(North)
        return 37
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
    if 53 in positions:
        move(North)
        move(North)
        return 53
    if 117 in positions:
        move(South)
        move(South)
        return 117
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
    if 3 in positions:
        move(West)
        move(West)
        move(South)
        return 3
    if 35 in positions:
        move(West)
        move(West)
        move(North)
        return 35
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
    if 69 in positions:
        move(North)
        move(North)
        move(North)
        return 69
    if 101 in positions:
        move(South)
        move(South)
        move(South)
        return 101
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
    if 7 in positions:
        move(East)
        move(East)
        move(South)
        return 7
    if 39 in positions:
        move(East)
        move(East)
        move(North)
        return 39
    return -1

def gnr_21(positions, ready, now):
    if 20 in positions:
        if ready[20] <= now:
            move(West)
            return 20
    if 5 in positions:
        if ready[5] <= now:
            move(South)
            return 5
    if 37 in positions:
        if ready[37] <= now:
            move(North)
            return 37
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
    if 53 in positions:
        if ready[53] <= now:
            move(North)
            move(North)
            return 53
    if 117 in positions:
        if ready[117] <= now:
            move(South)
            move(South)
            return 117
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
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(West)
            move(South)
            return 3
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(West)
            move(North)
            return 35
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
    if 69 in positions:
        if ready[69] <= now:
            move(North)
            move(North)
            move(North)
            return 69
    if 101 in positions:
        if ready[101] <= now:
            move(South)
            move(South)
            move(South)
            return 101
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
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(East)
            move(South)
            return 7
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(East)
            move(North)
            return 39
    return -1

def rp_21(free):
    if free[20]:
        move(West)
        return 20
    if free[5]:
        move(South)
        return 5
    if free[37]:
        move(North)
        return 37
    if free[22]:
        move(East)
        return 22
    if free[19]:
        move(West)
        move(West)
        return 19
    if free[4]:
        move(West)
        move(South)
        return 4
    if free[36]:
        move(West)
        move(North)
        return 36
    if free[53]:
        move(North)
        move(North)
        return 53
    if free[117]:
        move(South)
        move(South)
        return 117
    if free[6]:
        move(East)
        move(South)
        return 6
    if free[38]:
        move(East)
        move(North)
        return 38
    if free[23]:
        move(East)
        move(East)
        return 23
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
    if 5 in positions:
        move(West)
        move(South)
        return 5
    if 37 in positions:
        move(West)
        move(North)
        return 37
    if 54 in positions:
        move(North)
        move(North)
        return 54
    if 118 in positions:
        move(South)
        move(South)
        return 118
    if 7 in positions:
        move(East)
        move(South)
        return 7
    if 39 in positions:
        move(East)
        move(North)
        return 39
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
    if 53 in positions:
        move(West)
        move(North)
        move(North)
        return 53
    if 117 in positions:
        move(West)
        move(South)
        move(South)
        return 117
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
    if 55 in positions:
        move(East)
        move(North)
        move(North)
        return 55
    if 119 in positions:
        move(East)
        move(South)
        move(South)
        return 119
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
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(South)
            return 5
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(North)
            return 37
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
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(South)
            return 7
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(North)
            return 39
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
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(North)
            move(North)
            return 53
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(South)
            move(South)
            return 117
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
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(North)
            move(North)
            return 55
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(South)
            move(South)
            return 119
    return -1

def rp_22(free):
    if free[21]:
        move(West)
        return 21
    if free[6]:
        move(South)
        return 6
    if free[38]:
        move(North)
        return 38
    if free[23]:
        move(East)
        return 23
    if free[16]:
        move(East)
        move(East)
        return 16
    if free[20]:
        move(West)
        move(West)
        return 20
    if free[5]:
        move(West)
        move(South)
        return 5
    if free[37]:
        move(West)
        move(North)
        return 37
    if free[54]:
        move(North)
        move(North)
        return 54
    if free[118]:
        move(South)
        move(South)
        return 118
    if free[7]:
        move(East)
        move(South)
        return 7
    if free[39]:
        move(East)
        move(North)
        return 39
    return -1

def gn_23(positions):
    if 16 in positions:
        move(East)
        return 16
    if 22 in positions:
        move(West)
        return 22
    if 7 in positions:
        move(South)
        return 7
    if 39 in positions:
        move(North)
        return 39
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
    if 55 in positions:
        move(North)
        move(North)
        return 55
    if 119 in positions:
        move(South)
        move(South)
        return 119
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
    if 1 in positions:
        move(East)
        move(East)
        move(South)
        return 1
    if 33 in positions:
        move(East)
        move(East)
        move(North)
        return 33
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
    if 5 in positions:
        move(West)
        move(West)
        move(South)
        return 5
    if 37 in positions:
        move(West)
        move(West)
        move(North)
        return 37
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
    if 71 in positions:
        move(North)
        move(North)
        move(North)
        return 71
    if 103 in positions:
        move(South)
        move(South)
        move(South)
        return 103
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
    if 7 in positions:
        if ready[7] <= now:
            move(South)
            return 7
    if 39 in positions:
        if ready[39] <= now:
            move(North)
            return 39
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
    if 55 in positions:
        if ready[55] <= now:
            move(North)
            move(North)
            return 55
    if 119 in positions:
        if ready[119] <= now:
            move(South)
            move(South)
            return 119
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
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(East)
            move(South)
            return 1
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(East)
            move(North)
            return 33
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
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(West)
            move(South)
            return 5
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(West)
            move(North)
            return 37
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
    if 71 in positions:
        if ready[71] <= now:
            move(North)
            move(North)
            move(North)
            return 71
    if 103 in positions:
        if ready[103] <= now:
            move(South)
            move(South)
            move(South)
            return 103
    return -1

def rp_23(free):
    if free[16]:
        move(East)
        return 16
    if free[22]:
        move(West)
        return 22
    if free[7]:
        move(South)
        return 7
    if free[39]:
        move(North)
        return 39
    if free[0]:
        move(East)
        move(South)
        return 0
    if free[32]:
        move(East)
        move(North)
        return 32
    if free[17]:
        move(East)
        move(East)
        return 17
    if free[21]:
        move(West)
        move(West)
        return 21
    if free[6]:
        move(West)
        move(South)
        return 6
    if free[38]:
        move(West)
        move(North)
        return 38
    if free[55]:
        move(North)
        move(North)
        return 55
    if free[119]:
        move(South)
        move(South)
        return 119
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
    if 17 in positions:
        move(East)
        move(South)
        return 17
    if 49 in positions:
        move(East)
        move(North)
        return 49
    if 34 in positions:
        move(East)
        move(East)
        return 34
    if 38 in positions:
        move(West)
        move(West)
        return 38
    if 23 in positions:
        move(West)
        move(South)
        return 23
    if 55 in positions:
        move(West)
        move(North)
        return 55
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
    if 1 in positions:
        move(East)
        move(South)
        move(South)
        return 1
    if 65 in positions:
        move(East)
        move(North)
        move(North)
        return 65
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
    if 7 in positions:
        move(West)
        move(South)
        move(South)
        return 7
    if 71 in positions:
        move(West)
        move(North)
        move(North)
        return 71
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
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(South)
            return 17
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(North)
            return 49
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
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(South)
            return 23
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(North)
            return 55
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
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(South)
            move(South)
            return 1
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(North)
            move(North)
            return 65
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
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(South)
            move(South)
            return 7
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(North)
            move(North)
            return 71
    return -1

def rp_32(free):
    if free[16]:
        move(South)
        return 16
    if free[48]:
        move(North)
        return 48
    if free[33]:
        move(East)
        return 33
    if free[39]:
        move(West)
        return 39
    if free[0]:
        move(South)
        move(South)
        return 0
    if free[64]:
        move(North)
        move(North)
        return 64
    if free[17]:
        move(East)
        move(South)
        return 17
    if free[49]:
        move(East)
        move(North)
        return 49
    if free[34]:
        move(East)
        move(East)
        return 34
    if free[38]:
        move(West)
        move(West)
        return 38
    if free[23]:
        move(West)
        move(South)
        return 23
    if free[55]:
        move(West)
        move(North)
        return 55
    return -1

def gn_33(positions):
    if 32 in positions:
        move(West)
        return 32
    if 17 in positions:
        move(South)
        return 17
    if 49 in positions:
        move(North)
        return 49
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
    if 1 in positions:
        move(South)
        move(South)
        return 1
    if 65 in positions:
        move(North)
        move(North)
        return 65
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
    if 81 in positions:
        move(North)
        move(North)
        move(North)
        return 81
    if 113 in positions:
        move(South)
        move(South)
        move(South)
        return 113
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
    if 19 in positions:
        move(East)
        move(East)
        move(South)
        return 19
    if 51 in positions:
        move(East)
        move(East)
        move(North)
        return 51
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
    if 23 in positions:
        move(West)
        move(West)
        move(South)
        return 23
    if 55 in positions:
        move(West)
        move(West)
        move(North)
        return 55
    return -1

def gnr_33(positions, ready, now):
    if 32 in positions:
        if ready[32] <= now:
            move(West)
            return 32
    if 17 in positions:
        if ready[17] <= now:
            move(South)
            return 17
    if 49 in positions:
        if ready[49] <= now:
            move(North)
            return 49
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
    if 1 in positions:
        if ready[1] <= now:
            move(South)
            move(South)
            return 1
    if 65 in positions:
        if ready[65] <= now:
            move(North)
            move(North)
            return 65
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
    if 81 in positions:
        if ready[81] <= now:
            move(North)
            move(North)
            move(North)
            return 81
    if 113 in positions:
        if ready[113] <= now:
            move(South)
            move(South)
            move(South)
            return 113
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
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(East)
            move(South)
            return 19
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(East)
            move(North)
            return 51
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
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(West)
            move(South)
            return 23
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(West)
            move(North)
            return 55
    return -1

def rp_33(free):
    if free[32]:
        move(West)
        return 32
    if free[17]:
        move(South)
        return 17
    if free[49]:
        move(North)
        return 49
    if free[34]:
        move(East)
        return 34
    if free[16]:
        move(West)
        move(South)
        return 16
    if free[48]:
        move(West)
        move(North)
        return 48
    if free[1]:
        move(South)
        move(South)
        return 1
    if free[65]:
        move(North)
        move(North)
        return 65
    if free[18]:
        move(East)
        move(South)
        return 18
    if free[50]:
        move(East)
        move(North)
        return 50
    if free[35]:
        move(East)
        move(East)
        return 35
    if free[39]:
        move(West)
        move(West)
        return 39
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
    if 17 in positions:
        move(West)
        move(South)
        return 17
    if 49 in positions:
        move(West)
        move(North)
        return 49
    if 2 in positions:
        move(South)
        move(South)
        return 2
    if 66 in positions:
        move(North)
        move(North)
        return 66
    if 19 in positions:
        move(East)
        move(South)
        return 19
    if 51 in positions:
        move(East)
        move(North)
        return 51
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
    if 1 in positions:
        move(West)
        move(South)
        move(South)
        return 1
    if 65 in positions:
        move(West)
        move(North)
        move(North)
        return 65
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
    if 3 in positions:
        move(East)
        move(South)
        move(South)
        return 3
    if 67 in positions:
        move(East)
        move(North)
        move(North)
        return 67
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
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(South)
            return 17
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(North)
            return 49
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
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(South)
            return 19
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(North)
            return 51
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
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(South)
            move(South)
            return 1
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(North)
            move(North)
            return 65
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
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(South)
            move(South)
            return 3
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(North)
            move(North)
            return 67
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

def rp_34(free):
    if free[33]:
        move(West)
        return 33
    if free[18]:
        move(South)
        return 18
    if free[50]:
        move(North)
        return 50
    if free[35]:
        move(East)
        return 35
    if free[32]:
        move(West)
        move(West)
        return 32
    if free[17]:
        move(West)
        move(South)
        return 17
    if free[49]:
        move(West)
        move(North)
        return 49
    if free[2]:
        move(South)
        move(South)
        return 2
    if free[66]:
        move(North)
        move(North)
        return 66
    if free[19]:
        move(East)
        move(South)
        return 19
    if free[51]:
        move(East)
        move(North)
        return 51
    if free[36]:
        move(East)
        move(East)
        return 36
    return -1

def gn_35(positions):
    if 34 in positions:
        move(West)
        return 34
    if 19 in positions:
        move(South)
        return 19
    if 51 in positions:
        move(North)
        return 51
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
    if 3 in positions:
        move(South)
        move(South)
        return 3
    if 67 in positions:
        move(North)
        move(North)
        return 67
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
    if 17 in positions:
        move(West)
        move(West)
        move(South)
        return 17
    if 49 in positions:
        move(West)
        move(West)
        move(North)
        return 49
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
    if 83 in positions:
        move(North)
        move(North)
        move(North)
        return 83
    if 115 in positions:
        move(South)
        move(South)
        move(South)
        return 115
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
    if 21 in positions:
        move(East)
        move(East)
        move(South)
        return 21
    if 53 in positions:
        move(East)
        move(East)
        move(North)
        return 53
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
    if 19 in positions:
        if ready[19] <= now:
            move(South)
            return 19
    if 51 in positions:
        if ready[51] <= now:
            move(North)
            return 51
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
    if 3 in positions:
        if ready[3] <= now:
            move(South)
            move(South)
            return 3
    if 67 in positions:
        if ready[67] <= now:
            move(North)
            move(North)
            return 67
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
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(West)
            move(South)
            return 17
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(West)
            move(North)
            return 49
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
    if 83 in positions:
        if ready[83] <= now:
            move(North)
            move(North)
            move(North)
            return 83
    if 115 in positions:
        if ready[115] <= now:
            move(South)
            move(South)
            move(South)
            return 115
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
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(East)
            move(South)
            return 21
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(East)
            move(North)
            return 53
    if 38 in positions:
        if ready[38] <= now:
            move(East)
            move(East)
            move(East)
            return 38
    return -1

def rp_35(free):
    if free[34]:
        move(West)
        return 34
    if free[19]:
        move(South)
        return 19
    if free[51]:
        move(North)
        return 51
    if free[36]:
        move(East)
        return 36
    if free[33]:
        move(West)
        move(West)
        return 33
    if free[18]:
        move(West)
        move(South)
        return 18
    if free[50]:
        move(West)
        move(North)
        return 50
    if free[3]:
        move(South)
        move(South)
        return 3
    if free[67]:
        move(North)
        move(North)
        return 67
    if free[20]:
        move(East)
        move(South)
        return 20
    if free[52]:
        move(East)
        move(North)
        return 52
    if free[37]:
        move(East)
        move(East)
        return 37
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
    if 19 in positions:
        move(West)
        move(South)
        return 19
    if 51 in positions:
        move(West)
        move(North)
        return 51
    if 4 in positions:
        move(South)
        move(South)
        return 4
    if 68 in positions:
        move(North)
        move(North)
        return 68
    if 21 in positions:
        move(East)
        move(South)
        return 21
    if 53 in positions:
        move(East)
        move(North)
        return 53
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
    if 3 in positions:
        move(West)
        move(South)
        move(South)
        return 3
    if 67 in positions:
        move(West)
        move(North)
        move(North)
        return 67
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
    if 5 in positions:
        move(East)
        move(South)
        move(South)
        return 5
    if 69 in positions:
        move(East)
        move(North)
        move(North)
        return 69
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
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(South)
            return 19
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(North)
            return 51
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
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(South)
            return 21
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(North)
            return 53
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
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(South)
            move(South)
            return 3
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(North)
            move(North)
            return 67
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
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(South)
            move(South)
            return 5
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(North)
            move(North)
            return 69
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

def rp_36(free):
    if free[35]:
        move(West)
        return 35
    if free[20]:
        move(South)
        return 20
    if free[52]:
        move(North)
        return 52
    if free[37]:
        move(East)
        return 37
    if free[34]:
        move(West)
        move(West)
        return 34
    if free[19]:
        move(West)
        move(South)
        return 19
    if free[51]:
        move(West)
        move(North)
        return 51
    if free[4]:
        move(South)
        move(South)
        return 4
    if free[68]:
        move(North)
        move(North)
        return 68
    if free[21]:
        move(East)
        move(South)
        return 21
    if free[53]:
        move(East)
        move(North)
        return 53
    if free[38]:
        move(East)
        move(East)
        return 38
    return -1

def gn_37(positions):
    if 36 in positions:
        move(West)
        return 36
    if 21 in positions:
        move(South)
        return 21
    if 53 in positions:
        move(North)
        return 53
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
    if 5 in positions:
        move(South)
        move(South)
        return 5
    if 69 in positions:
        move(North)
        move(North)
        return 69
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
    if 19 in positions:
        move(West)
        move(West)
        move(South)
        return 19
    if 51 in positions:
        move(West)
        move(West)
        move(North)
        return 51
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
    if 85 in positions:
        move(North)
        move(North)
        move(North)
        return 85
    if 117 in positions:
        move(South)
        move(South)
        move(South)
        return 117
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
    if 23 in positions:
        move(East)
        move(East)
        move(South)
        return 23
    if 55 in positions:
        move(East)
        move(East)
        move(North)
        return 55
    return -1

def gnr_37(positions, ready, now):
    if 36 in positions:
        if ready[36] <= now:
            move(West)
            return 36
    if 21 in positions:
        if ready[21] <= now:
            move(South)
            return 21
    if 53 in positions:
        if ready[53] <= now:
            move(North)
            return 53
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
    if 5 in positions:
        if ready[5] <= now:
            move(South)
            move(South)
            return 5
    if 69 in positions:
        if ready[69] <= now:
            move(North)
            move(North)
            return 69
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
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(West)
            move(South)
            return 19
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(West)
            move(North)
            return 51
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
    if 85 in positions:
        if ready[85] <= now:
            move(North)
            move(North)
            move(North)
            return 85
    if 117 in positions:
        if ready[117] <= now:
            move(South)
            move(South)
            move(South)
            return 117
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
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(East)
            move(South)
            return 23
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(East)
            move(North)
            return 55
    return -1

def rp_37(free):
    if free[36]:
        move(West)
        return 36
    if free[21]:
        move(South)
        return 21
    if free[53]:
        move(North)
        return 53
    if free[38]:
        move(East)
        return 38
    if free[35]:
        move(West)
        move(West)
        return 35
    if free[20]:
        move(West)
        move(South)
        return 20
    if free[52]:
        move(West)
        move(North)
        return 52
    if free[5]:
        move(South)
        move(South)
        return 5
    if free[69]:
        move(North)
        move(North)
        return 69
    if free[22]:
        move(East)
        move(South)
        return 22
    if free[54]:
        move(East)
        move(North)
        return 54
    if free[39]:
        move(East)
        move(East)
        return 39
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
    if 21 in positions:
        move(West)
        move(South)
        return 21
    if 53 in positions:
        move(West)
        move(North)
        return 53
    if 6 in positions:
        move(South)
        move(South)
        return 6
    if 70 in positions:
        move(North)
        move(North)
        return 70
    if 23 in positions:
        move(East)
        move(South)
        return 23
    if 55 in positions:
        move(East)
        move(North)
        return 55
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
    if 5 in positions:
        move(West)
        move(South)
        move(South)
        return 5
    if 69 in positions:
        move(West)
        move(North)
        move(North)
        return 69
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
    if 7 in positions:
        move(East)
        move(South)
        move(South)
        return 7
    if 71 in positions:
        move(East)
        move(North)
        move(North)
        return 71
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
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(South)
            return 21
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(North)
            return 53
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
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(South)
            return 23
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(North)
            return 55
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
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(South)
            move(South)
            return 5
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(North)
            move(North)
            return 69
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
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(South)
            move(South)
            return 7
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(North)
            move(North)
            return 71
    return -1

def rp_38(free):
    if free[37]:
        move(West)
        return 37
    if free[22]:
        move(South)
        return 22
    if free[54]:
        move(North)
        return 54
    if free[39]:
        move(East)
        return 39
    if free[32]:
        move(East)
        move(East)
        return 32
    if free[36]:
        move(West)
        move(West)
        return 36
    if free[21]:
        move(West)
        move(South)
        return 21
    if free[53]:
        move(West)
        move(North)
        return 53
    if free[6]:
        move(South)
        move(South)
        return 6
    if free[70]:
        move(North)
        move(North)
        return 70
    if free[23]:
        move(East)
        move(South)
        return 23
    if free[55]:
        move(East)
        move(North)
        return 55
    return -1

def gn_39(positions):
    if 32 in positions:
        move(East)
        return 32
    if 38 in positions:
        move(West)
        return 38
    if 23 in positions:
        move(South)
        return 23
    if 55 in positions:
        move(North)
        return 55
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
    if 7 in positions:
        move(South)
        move(South)
        return 7
    if 71 in positions:
        move(North)
        move(North)
        return 71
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
    if 17 in positions:
        move(East)
        move(East)
        move(South)
        return 17
    if 49 in positions:
        move(East)
        move(East)
        move(North)
        return 49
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
    if 21 in positions:
        move(West)
        move(West)
        move(South)
        return 21
    if 53 in positions:
        move(West)
        move(West)
        move(North)
        return 53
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
    if 87 in positions:
        move(North)
        move(North)
        move(North)
        return 87
    if 119 in positions:
        move(South)
        move(South)
        move(South)
        return 119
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
    if 23 in positions:
        if ready[23] <= now:
            move(South)
            return 23
    if 55 in positions:
        if ready[55] <= now:
            move(North)
            return 55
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
    if 7 in positions:
        if ready[7] <= now:
            move(South)
            move(South)
            return 7
    if 71 in positions:
        if ready[71] <= now:
            move(North)
            move(North)
            return 71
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
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(East)
            move(South)
            return 17
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(East)
            move(North)
            return 49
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
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(West)
            move(South)
            return 21
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(West)
            move(North)
            return 53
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
    if 87 in positions:
        if ready[87] <= now:
            move(North)
            move(North)
            move(North)
            return 87
    if 119 in positions:
        if ready[119] <= now:
            move(South)
            move(South)
            move(South)
            return 119
    return -1

def rp_39(free):
    if free[32]:
        move(East)
        return 32
    if free[38]:
        move(West)
        return 38
    if free[23]:
        move(South)
        return 23
    if free[55]:
        move(North)
        return 55
    if free[16]:
        move(East)
        move(South)
        return 16
    if free[48]:
        move(East)
        move(North)
        return 48
    if free[33]:
        move(East)
        move(East)
        return 33
    if free[37]:
        move(West)
        move(West)
        return 37
    if free[22]:
        move(West)
        move(South)
        return 22
    if free[54]:
        move(West)
        move(North)
        return 54
    if free[7]:
        move(South)
        move(South)
        return 7
    if free[71]:
        move(North)
        move(North)
        return 71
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
    if 33 in positions:
        move(East)
        move(South)
        return 33
    if 65 in positions:
        move(East)
        move(North)
        return 65
    if 50 in positions:
        move(East)
        move(East)
        return 50
    if 54 in positions:
        move(West)
        move(West)
        return 54
    if 39 in positions:
        move(West)
        move(South)
        return 39
    if 71 in positions:
        move(West)
        move(North)
        return 71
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
    if 17 in positions:
        move(East)
        move(South)
        move(South)
        return 17
    if 81 in positions:
        move(East)
        move(North)
        move(North)
        return 81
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
    if 23 in positions:
        move(West)
        move(South)
        move(South)
        return 23
    if 87 in positions:
        move(West)
        move(North)
        move(North)
        return 87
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
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(South)
            return 33
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(North)
            return 65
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
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(South)
            return 39
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(North)
            return 71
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
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(South)
            move(South)
            return 17
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(North)
            move(North)
            return 81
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
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(South)
            move(South)
            return 23
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(North)
            move(North)
            return 87
    return -1

def rp_48(free):
    if free[32]:
        move(South)
        return 32
    if free[64]:
        move(North)
        return 64
    if free[49]:
        move(East)
        return 49
    if free[55]:
        move(West)
        return 55
    if free[16]:
        move(South)
        move(South)
        return 16
    if free[80]:
        move(North)
        move(North)
        return 80
    if free[33]:
        move(East)
        move(South)
        return 33
    if free[65]:
        move(East)
        move(North)
        return 65
    if free[50]:
        move(East)
        move(East)
        return 50
    if free[54]:
        move(West)
        move(West)
        return 54
    if free[39]:
        move(West)
        move(South)
        return 39
    if free[71]:
        move(West)
        move(North)
        return 71
    return -1

def gn_49(positions):
    if 48 in positions:
        move(West)
        return 48
    if 33 in positions:
        move(South)
        return 33
    if 65 in positions:
        move(North)
        return 65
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
    if 17 in positions:
        move(South)
        move(South)
        return 17
    if 81 in positions:
        move(North)
        move(North)
        return 81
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
    if 1 in positions:
        move(South)
        move(South)
        move(South)
        return 1
    if 97 in positions:
        move(North)
        move(North)
        move(North)
        return 97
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
    if 35 in positions:
        move(East)
        move(East)
        move(South)
        return 35
    if 67 in positions:
        move(East)
        move(East)
        move(North)
        return 67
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
    if 39 in positions:
        move(West)
        move(West)
        move(South)
        return 39
    if 71 in positions:
        move(West)
        move(West)
        move(North)
        return 71
    return -1

def gnr_49(positions, ready, now):
    if 48 in positions:
        if ready[48] <= now:
            move(West)
            return 48
    if 33 in positions:
        if ready[33] <= now:
            move(South)
            return 33
    if 65 in positions:
        if ready[65] <= now:
            move(North)
            return 65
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
    if 17 in positions:
        if ready[17] <= now:
            move(South)
            move(South)
            return 17
    if 81 in positions:
        if ready[81] <= now:
            move(North)
            move(North)
            return 81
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
    if 1 in positions:
        if ready[1] <= now:
            move(South)
            move(South)
            move(South)
            return 1
    if 97 in positions:
        if ready[97] <= now:
            move(North)
            move(North)
            move(North)
            return 97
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
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(East)
            move(South)
            return 35
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(East)
            move(North)
            return 67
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
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(West)
            move(South)
            return 39
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(West)
            move(North)
            return 71
    return -1

def rp_49(free):
    if free[48]:
        move(West)
        return 48
    if free[33]:
        move(South)
        return 33
    if free[65]:
        move(North)
        return 65
    if free[50]:
        move(East)
        return 50
    if free[32]:
        move(West)
        move(South)
        return 32
    if free[64]:
        move(West)
        move(North)
        return 64
    if free[17]:
        move(South)
        move(South)
        return 17
    if free[81]:
        move(North)
        move(North)
        return 81
    if free[34]:
        move(East)
        move(South)
        return 34
    if free[66]:
        move(East)
        move(North)
        return 66
    if free[51]:
        move(East)
        move(East)
        return 51
    if free[55]:
        move(West)
        move(West)
        return 55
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
    if 33 in positions:
        move(West)
        move(South)
        return 33
    if 65 in positions:
        move(West)
        move(North)
        return 65
    if 18 in positions:
        move(South)
        move(South)
        return 18
    if 82 in positions:
        move(North)
        move(North)
        return 82
    if 35 in positions:
        move(East)
        move(South)
        return 35
    if 67 in positions:
        move(East)
        move(North)
        return 67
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
    if 17 in positions:
        move(West)
        move(South)
        move(South)
        return 17
    if 81 in positions:
        move(West)
        move(North)
        move(North)
        return 81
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
    if 19 in positions:
        move(East)
        move(South)
        move(South)
        return 19
    if 83 in positions:
        move(East)
        move(North)
        move(North)
        return 83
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
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(South)
            return 33
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(North)
            return 65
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
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(South)
            return 35
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(North)
            return 67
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
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(South)
            move(South)
            return 17
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(North)
            move(North)
            return 81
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
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(South)
            move(South)
            return 19
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(North)
            move(North)
            return 83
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

def rp_50(free):
    if free[49]:
        move(West)
        return 49
    if free[34]:
        move(South)
        return 34
    if free[66]:
        move(North)
        return 66
    if free[51]:
        move(East)
        return 51
    if free[48]:
        move(West)
        move(West)
        return 48
    if free[33]:
        move(West)
        move(South)
        return 33
    if free[65]:
        move(West)
        move(North)
        return 65
    if free[18]:
        move(South)
        move(South)
        return 18
    if free[82]:
        move(North)
        move(North)
        return 82
    if free[35]:
        move(East)
        move(South)
        return 35
    if free[67]:
        move(East)
        move(North)
        return 67
    if free[52]:
        move(East)
        move(East)
        return 52
    return -1

def gn_51(positions):
    if 50 in positions:
        move(West)
        return 50
    if 35 in positions:
        move(South)
        return 35
    if 67 in positions:
        move(North)
        return 67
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
    if 19 in positions:
        move(South)
        move(South)
        return 19
    if 83 in positions:
        move(North)
        move(North)
        return 83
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
    if 33 in positions:
        move(West)
        move(West)
        move(South)
        return 33
    if 65 in positions:
        move(West)
        move(West)
        move(North)
        return 65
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
    if 3 in positions:
        move(South)
        move(South)
        move(South)
        return 3
    if 99 in positions:
        move(North)
        move(North)
        move(North)
        return 99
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
    if 37 in positions:
        move(East)
        move(East)
        move(South)
        return 37
    if 69 in positions:
        move(East)
        move(East)
        move(North)
        return 69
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
    if 35 in positions:
        if ready[35] <= now:
            move(South)
            return 35
    if 67 in positions:
        if ready[67] <= now:
            move(North)
            return 67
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
    if 19 in positions:
        if ready[19] <= now:
            move(South)
            move(South)
            return 19
    if 83 in positions:
        if ready[83] <= now:
            move(North)
            move(North)
            return 83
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
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(West)
            move(South)
            return 33
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(West)
            move(North)
            return 65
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
    if 3 in positions:
        if ready[3] <= now:
            move(South)
            move(South)
            move(South)
            return 3
    if 99 in positions:
        if ready[99] <= now:
            move(North)
            move(North)
            move(North)
            return 99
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
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(East)
            move(South)
            return 37
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(East)
            move(North)
            return 69
    if 54 in positions:
        if ready[54] <= now:
            move(East)
            move(East)
            move(East)
            return 54
    return -1

def rp_51(free):
    if free[50]:
        move(West)
        return 50
    if free[35]:
        move(South)
        return 35
    if free[67]:
        move(North)
        return 67
    if free[52]:
        move(East)
        return 52
    if free[49]:
        move(West)
        move(West)
        return 49
    if free[34]:
        move(West)
        move(South)
        return 34
    if free[66]:
        move(West)
        move(North)
        return 66
    if free[19]:
        move(South)
        move(South)
        return 19
    if free[83]:
        move(North)
        move(North)
        return 83
    if free[36]:
        move(East)
        move(South)
        return 36
    if free[68]:
        move(East)
        move(North)
        return 68
    if free[53]:
        move(East)
        move(East)
        return 53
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
    if 35 in positions:
        move(West)
        move(South)
        return 35
    if 67 in positions:
        move(West)
        move(North)
        return 67
    if 20 in positions:
        move(South)
        move(South)
        return 20
    if 84 in positions:
        move(North)
        move(North)
        return 84
    if 37 in positions:
        move(East)
        move(South)
        return 37
    if 69 in positions:
        move(East)
        move(North)
        return 69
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
    if 19 in positions:
        move(West)
        move(South)
        move(South)
        return 19
    if 83 in positions:
        move(West)
        move(North)
        move(North)
        return 83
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
    if 21 in positions:
        move(East)
        move(South)
        move(South)
        return 21
    if 85 in positions:
        move(East)
        move(North)
        move(North)
        return 85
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
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(South)
            return 35
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(North)
            return 67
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
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(South)
            return 37
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(North)
            return 69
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
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(South)
            move(South)
            return 19
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(North)
            move(North)
            return 83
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
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(South)
            move(South)
            return 21
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(North)
            move(North)
            return 85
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

def rp_52(free):
    if free[51]:
        move(West)
        return 51
    if free[36]:
        move(South)
        return 36
    if free[68]:
        move(North)
        return 68
    if free[53]:
        move(East)
        return 53
    if free[50]:
        move(West)
        move(West)
        return 50
    if free[35]:
        move(West)
        move(South)
        return 35
    if free[67]:
        move(West)
        move(North)
        return 67
    if free[20]:
        move(South)
        move(South)
        return 20
    if free[84]:
        move(North)
        move(North)
        return 84
    if free[37]:
        move(East)
        move(South)
        return 37
    if free[69]:
        move(East)
        move(North)
        return 69
    if free[54]:
        move(East)
        move(East)
        return 54
    return -1

def gn_53(positions):
    if 52 in positions:
        move(West)
        return 52
    if 37 in positions:
        move(South)
        return 37
    if 69 in positions:
        move(North)
        return 69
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
    if 21 in positions:
        move(South)
        move(South)
        return 21
    if 85 in positions:
        move(North)
        move(North)
        return 85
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
    if 35 in positions:
        move(West)
        move(West)
        move(South)
        return 35
    if 67 in positions:
        move(West)
        move(West)
        move(North)
        return 67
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
    if 5 in positions:
        move(South)
        move(South)
        move(South)
        return 5
    if 101 in positions:
        move(North)
        move(North)
        move(North)
        return 101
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
    if 39 in positions:
        move(East)
        move(East)
        move(South)
        return 39
    if 71 in positions:
        move(East)
        move(East)
        move(North)
        return 71
    return -1

def gnr_53(positions, ready, now):
    if 52 in positions:
        if ready[52] <= now:
            move(West)
            return 52
    if 37 in positions:
        if ready[37] <= now:
            move(South)
            return 37
    if 69 in positions:
        if ready[69] <= now:
            move(North)
            return 69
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
    if 21 in positions:
        if ready[21] <= now:
            move(South)
            move(South)
            return 21
    if 85 in positions:
        if ready[85] <= now:
            move(North)
            move(North)
            return 85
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
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(West)
            move(South)
            return 35
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(West)
            move(North)
            return 67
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
    if 5 in positions:
        if ready[5] <= now:
            move(South)
            move(South)
            move(South)
            return 5
    if 101 in positions:
        if ready[101] <= now:
            move(North)
            move(North)
            move(North)
            return 101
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
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(East)
            move(South)
            return 39
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(East)
            move(North)
            return 71
    return -1

def rp_53(free):
    if free[52]:
        move(West)
        return 52
    if free[37]:
        move(South)
        return 37
    if free[69]:
        move(North)
        return 69
    if free[54]:
        move(East)
        return 54
    if free[51]:
        move(West)
        move(West)
        return 51
    if free[36]:
        move(West)
        move(South)
        return 36
    if free[68]:
        move(West)
        move(North)
        return 68
    if free[21]:
        move(South)
        move(South)
        return 21
    if free[85]:
        move(North)
        move(North)
        return 85
    if free[38]:
        move(East)
        move(South)
        return 38
    if free[70]:
        move(East)
        move(North)
        return 70
    if free[55]:
        move(East)
        move(East)
        return 55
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
    if 37 in positions:
        move(West)
        move(South)
        return 37
    if 69 in positions:
        move(West)
        move(North)
        return 69
    if 22 in positions:
        move(South)
        move(South)
        return 22
    if 86 in positions:
        move(North)
        move(North)
        return 86
    if 39 in positions:
        move(East)
        move(South)
        return 39
    if 71 in positions:
        move(East)
        move(North)
        return 71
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
    if 21 in positions:
        move(West)
        move(South)
        move(South)
        return 21
    if 85 in positions:
        move(West)
        move(North)
        move(North)
        return 85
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
    if 23 in positions:
        move(East)
        move(South)
        move(South)
        return 23
    if 87 in positions:
        move(East)
        move(North)
        move(North)
        return 87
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
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(South)
            return 37
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(North)
            return 69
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
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(South)
            return 39
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(North)
            return 71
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
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(South)
            move(South)
            return 21
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(North)
            move(North)
            return 85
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
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(South)
            move(South)
            return 23
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(North)
            move(North)
            return 87
    return -1

def rp_54(free):
    if free[53]:
        move(West)
        return 53
    if free[38]:
        move(South)
        return 38
    if free[70]:
        move(North)
        return 70
    if free[55]:
        move(East)
        return 55
    if free[48]:
        move(East)
        move(East)
        return 48
    if free[52]:
        move(West)
        move(West)
        return 52
    if free[37]:
        move(West)
        move(South)
        return 37
    if free[69]:
        move(West)
        move(North)
        return 69
    if free[22]:
        move(South)
        move(South)
        return 22
    if free[86]:
        move(North)
        move(North)
        return 86
    if free[39]:
        move(East)
        move(South)
        return 39
    if free[71]:
        move(East)
        move(North)
        return 71
    return -1

def gn_55(positions):
    if 48 in positions:
        move(East)
        return 48
    if 54 in positions:
        move(West)
        return 54
    if 39 in positions:
        move(South)
        return 39
    if 71 in positions:
        move(North)
        return 71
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
    if 23 in positions:
        move(South)
        move(South)
        return 23
    if 87 in positions:
        move(North)
        move(North)
        return 87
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
    if 33 in positions:
        move(East)
        move(East)
        move(South)
        return 33
    if 65 in positions:
        move(East)
        move(East)
        move(North)
        return 65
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
    if 37 in positions:
        move(West)
        move(West)
        move(South)
        return 37
    if 69 in positions:
        move(West)
        move(West)
        move(North)
        return 69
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
    if 7 in positions:
        move(South)
        move(South)
        move(South)
        return 7
    if 103 in positions:
        move(North)
        move(North)
        move(North)
        return 103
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
    if 39 in positions:
        if ready[39] <= now:
            move(South)
            return 39
    if 71 in positions:
        if ready[71] <= now:
            move(North)
            return 71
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
    if 23 in positions:
        if ready[23] <= now:
            move(South)
            move(South)
            return 23
    if 87 in positions:
        if ready[87] <= now:
            move(North)
            move(North)
            return 87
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
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(East)
            move(South)
            return 33
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(East)
            move(North)
            return 65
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
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(West)
            move(South)
            return 37
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(West)
            move(North)
            return 69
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
    if 7 in positions:
        if ready[7] <= now:
            move(South)
            move(South)
            move(South)
            return 7
    if 103 in positions:
        if ready[103] <= now:
            move(North)
            move(North)
            move(North)
            return 103
    return -1

def rp_55(free):
    if free[48]:
        move(East)
        return 48
    if free[54]:
        move(West)
        return 54
    if free[39]:
        move(South)
        return 39
    if free[71]:
        move(North)
        return 71
    if free[32]:
        move(East)
        move(South)
        return 32
    if free[64]:
        move(East)
        move(North)
        return 64
    if free[49]:
        move(East)
        move(East)
        return 49
    if free[53]:
        move(West)
        move(West)
        return 53
    if free[38]:
        move(West)
        move(South)
        return 38
    if free[70]:
        move(West)
        move(North)
        return 70
    if free[23]:
        move(South)
        move(South)
        return 23
    if free[87]:
        move(North)
        move(North)
        return 87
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
    if 49 in positions:
        move(East)
        move(South)
        return 49
    if 81 in positions:
        move(East)
        move(North)
        return 81
    if 66 in positions:
        move(East)
        move(East)
        return 66
    if 70 in positions:
        move(West)
        move(West)
        return 70
    if 55 in positions:
        move(West)
        move(South)
        return 55
    if 87 in positions:
        move(West)
        move(North)
        return 87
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
    if 33 in positions:
        move(East)
        move(South)
        move(South)
        return 33
    if 97 in positions:
        move(East)
        move(North)
        move(North)
        return 97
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
    if 39 in positions:
        move(West)
        move(South)
        move(South)
        return 39
    if 103 in positions:
        move(West)
        move(North)
        move(North)
        return 103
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
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(South)
            return 49
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(North)
            return 81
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
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(South)
            return 55
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(North)
            return 87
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
    if 33 in positions:
        if ready[33] <= now:
            move(East)
            move(South)
            move(South)
            return 33
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(North)
            move(North)
            return 97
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
    if 39 in positions:
        if ready[39] <= now:
            move(West)
            move(South)
            move(South)
            return 39
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(North)
            move(North)
            return 103
    return -1

def rp_64(free):
    if free[48]:
        move(South)
        return 48
    if free[80]:
        move(North)
        return 80
    if free[65]:
        move(East)
        return 65
    if free[71]:
        move(West)
        return 71
    if free[32]:
        move(South)
        move(South)
        return 32
    if free[96]:
        move(North)
        move(North)
        return 96
    if free[49]:
        move(East)
        move(South)
        return 49
    if free[81]:
        move(East)
        move(North)
        return 81
    if free[66]:
        move(East)
        move(East)
        return 66
    if free[70]:
        move(West)
        move(West)
        return 70
    if free[55]:
        move(West)
        move(South)
        return 55
    if free[87]:
        move(West)
        move(North)
        return 87
    return -1

def gn_65(positions):
    if 64 in positions:
        move(West)
        return 64
    if 49 in positions:
        move(South)
        return 49
    if 81 in positions:
        move(North)
        return 81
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
    if 33 in positions:
        move(South)
        move(South)
        return 33
    if 97 in positions:
        move(North)
        move(North)
        return 97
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
    if 17 in positions:
        move(South)
        move(South)
        move(South)
        return 17
    if 113 in positions:
        move(North)
        move(North)
        move(North)
        return 113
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
    if 51 in positions:
        move(East)
        move(East)
        move(South)
        return 51
    if 83 in positions:
        move(East)
        move(East)
        move(North)
        return 83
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
    if 55 in positions:
        move(West)
        move(West)
        move(South)
        return 55
    if 87 in positions:
        move(West)
        move(West)
        move(North)
        return 87
    return -1

def gnr_65(positions, ready, now):
    if 64 in positions:
        if ready[64] <= now:
            move(West)
            return 64
    if 49 in positions:
        if ready[49] <= now:
            move(South)
            return 49
    if 81 in positions:
        if ready[81] <= now:
            move(North)
            return 81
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
    if 33 in positions:
        if ready[33] <= now:
            move(South)
            move(South)
            return 33
    if 97 in positions:
        if ready[97] <= now:
            move(North)
            move(North)
            return 97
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
    if 17 in positions:
        if ready[17] <= now:
            move(South)
            move(South)
            move(South)
            return 17
    if 113 in positions:
        if ready[113] <= now:
            move(North)
            move(North)
            move(North)
            return 113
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
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(East)
            move(South)
            return 51
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(East)
            move(North)
            return 83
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
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(West)
            move(South)
            return 55
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(West)
            move(North)
            return 87
    return -1

def rp_65(free):
    if free[64]:
        move(West)
        return 64
    if free[49]:
        move(South)
        return 49
    if free[81]:
        move(North)
        return 81
    if free[66]:
        move(East)
        return 66
    if free[48]:
        move(West)
        move(South)
        return 48
    if free[80]:
        move(West)
        move(North)
        return 80
    if free[33]:
        move(South)
        move(South)
        return 33
    if free[97]:
        move(North)
        move(North)
        return 97
    if free[50]:
        move(East)
        move(South)
        return 50
    if free[82]:
        move(East)
        move(North)
        return 82
    if free[67]:
        move(East)
        move(East)
        return 67
    if free[71]:
        move(West)
        move(West)
        return 71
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
    if 49 in positions:
        move(West)
        move(South)
        return 49
    if 81 in positions:
        move(West)
        move(North)
        return 81
    if 34 in positions:
        move(South)
        move(South)
        return 34
    if 98 in positions:
        move(North)
        move(North)
        return 98
    if 51 in positions:
        move(East)
        move(South)
        return 51
    if 83 in positions:
        move(East)
        move(North)
        return 83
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
    if 33 in positions:
        move(West)
        move(South)
        move(South)
        return 33
    if 97 in positions:
        move(West)
        move(North)
        move(North)
        return 97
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
    if 35 in positions:
        move(East)
        move(South)
        move(South)
        return 35
    if 99 in positions:
        move(East)
        move(North)
        move(North)
        return 99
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
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(South)
            return 49
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(North)
            return 81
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
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(South)
            return 51
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(North)
            return 83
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
    if 33 in positions:
        if ready[33] <= now:
            move(West)
            move(South)
            move(South)
            return 33
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(North)
            move(North)
            return 97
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
    if 35 in positions:
        if ready[35] <= now:
            move(East)
            move(South)
            move(South)
            return 35
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(North)
            move(North)
            return 99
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

def rp_66(free):
    if free[65]:
        move(West)
        return 65
    if free[50]:
        move(South)
        return 50
    if free[82]:
        move(North)
        return 82
    if free[67]:
        move(East)
        return 67
    if free[64]:
        move(West)
        move(West)
        return 64
    if free[49]:
        move(West)
        move(South)
        return 49
    if free[81]:
        move(West)
        move(North)
        return 81
    if free[34]:
        move(South)
        move(South)
        return 34
    if free[98]:
        move(North)
        move(North)
        return 98
    if free[51]:
        move(East)
        move(South)
        return 51
    if free[83]:
        move(East)
        move(North)
        return 83
    if free[68]:
        move(East)
        move(East)
        return 68
    return -1

def gn_67(positions):
    if 66 in positions:
        move(West)
        return 66
    if 51 in positions:
        move(South)
        return 51
    if 83 in positions:
        move(North)
        return 83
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
    if 35 in positions:
        move(South)
        move(South)
        return 35
    if 99 in positions:
        move(North)
        move(North)
        return 99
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
    if 49 in positions:
        move(West)
        move(West)
        move(South)
        return 49
    if 81 in positions:
        move(West)
        move(West)
        move(North)
        return 81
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
    if 19 in positions:
        move(South)
        move(South)
        move(South)
        return 19
    if 115 in positions:
        move(North)
        move(North)
        move(North)
        return 115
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
    if 53 in positions:
        move(East)
        move(East)
        move(South)
        return 53
    if 85 in positions:
        move(East)
        move(East)
        move(North)
        return 85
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
    if 51 in positions:
        if ready[51] <= now:
            move(South)
            return 51
    if 83 in positions:
        if ready[83] <= now:
            move(North)
            return 83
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
    if 35 in positions:
        if ready[35] <= now:
            move(South)
            move(South)
            return 35
    if 99 in positions:
        if ready[99] <= now:
            move(North)
            move(North)
            return 99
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
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(West)
            move(South)
            return 49
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(West)
            move(North)
            return 81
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
    if 19 in positions:
        if ready[19] <= now:
            move(South)
            move(South)
            move(South)
            return 19
    if 115 in positions:
        if ready[115] <= now:
            move(North)
            move(North)
            move(North)
            return 115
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
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(East)
            move(South)
            return 53
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(East)
            move(North)
            return 85
    if 70 in positions:
        if ready[70] <= now:
            move(East)
            move(East)
            move(East)
            return 70
    return -1

def rp_67(free):
    if free[66]:
        move(West)
        return 66
    if free[51]:
        move(South)
        return 51
    if free[83]:
        move(North)
        return 83
    if free[68]:
        move(East)
        return 68
    if free[65]:
        move(West)
        move(West)
        return 65
    if free[50]:
        move(West)
        move(South)
        return 50
    if free[82]:
        move(West)
        move(North)
        return 82
    if free[35]:
        move(South)
        move(South)
        return 35
    if free[99]:
        move(North)
        move(North)
        return 99
    if free[52]:
        move(East)
        move(South)
        return 52
    if free[84]:
        move(East)
        move(North)
        return 84
    if free[69]:
        move(East)
        move(East)
        return 69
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
    if 51 in positions:
        move(West)
        move(South)
        return 51
    if 83 in positions:
        move(West)
        move(North)
        return 83
    if 36 in positions:
        move(South)
        move(South)
        return 36
    if 100 in positions:
        move(North)
        move(North)
        return 100
    if 53 in positions:
        move(East)
        move(South)
        return 53
    if 85 in positions:
        move(East)
        move(North)
        return 85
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
    if 35 in positions:
        move(West)
        move(South)
        move(South)
        return 35
    if 99 in positions:
        move(West)
        move(North)
        move(North)
        return 99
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
    if 37 in positions:
        move(East)
        move(South)
        move(South)
        return 37
    if 101 in positions:
        move(East)
        move(North)
        move(North)
        return 101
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
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(South)
            return 51
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(North)
            return 83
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
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(South)
            return 53
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(North)
            return 85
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
    if 35 in positions:
        if ready[35] <= now:
            move(West)
            move(South)
            move(South)
            return 35
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(North)
            move(North)
            return 99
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
    if 37 in positions:
        if ready[37] <= now:
            move(East)
            move(South)
            move(South)
            return 37
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(North)
            move(North)
            return 101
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

def rp_68(free):
    if free[67]:
        move(West)
        return 67
    if free[52]:
        move(South)
        return 52
    if free[84]:
        move(North)
        return 84
    if free[69]:
        move(East)
        return 69
    if free[66]:
        move(West)
        move(West)
        return 66
    if free[51]:
        move(West)
        move(South)
        return 51
    if free[83]:
        move(West)
        move(North)
        return 83
    if free[36]:
        move(South)
        move(South)
        return 36
    if free[100]:
        move(North)
        move(North)
        return 100
    if free[53]:
        move(East)
        move(South)
        return 53
    if free[85]:
        move(East)
        move(North)
        return 85
    if free[70]:
        move(East)
        move(East)
        return 70
    return -1

def gn_69(positions):
    if 68 in positions:
        move(West)
        return 68
    if 53 in positions:
        move(South)
        return 53
    if 85 in positions:
        move(North)
        return 85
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
    if 37 in positions:
        move(South)
        move(South)
        return 37
    if 101 in positions:
        move(North)
        move(North)
        return 101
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
    if 51 in positions:
        move(West)
        move(West)
        move(South)
        return 51
    if 83 in positions:
        move(West)
        move(West)
        move(North)
        return 83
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
    if 21 in positions:
        move(South)
        move(South)
        move(South)
        return 21
    if 117 in positions:
        move(North)
        move(North)
        move(North)
        return 117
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
    if 55 in positions:
        move(East)
        move(East)
        move(South)
        return 55
    if 87 in positions:
        move(East)
        move(East)
        move(North)
        return 87
    return -1

def gnr_69(positions, ready, now):
    if 68 in positions:
        if ready[68] <= now:
            move(West)
            return 68
    if 53 in positions:
        if ready[53] <= now:
            move(South)
            return 53
    if 85 in positions:
        if ready[85] <= now:
            move(North)
            return 85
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
    if 37 in positions:
        if ready[37] <= now:
            move(South)
            move(South)
            return 37
    if 101 in positions:
        if ready[101] <= now:
            move(North)
            move(North)
            return 101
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
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(West)
            move(South)
            return 51
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(West)
            move(North)
            return 83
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
    if 21 in positions:
        if ready[21] <= now:
            move(South)
            move(South)
            move(South)
            return 21
    if 117 in positions:
        if ready[117] <= now:
            move(North)
            move(North)
            move(North)
            return 117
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
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(East)
            move(South)
            return 55
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(East)
            move(North)
            return 87
    return -1

def rp_69(free):
    if free[68]:
        move(West)
        return 68
    if free[53]:
        move(South)
        return 53
    if free[85]:
        move(North)
        return 85
    if free[70]:
        move(East)
        return 70
    if free[67]:
        move(West)
        move(West)
        return 67
    if free[52]:
        move(West)
        move(South)
        return 52
    if free[84]:
        move(West)
        move(North)
        return 84
    if free[37]:
        move(South)
        move(South)
        return 37
    if free[101]:
        move(North)
        move(North)
        return 101
    if free[54]:
        move(East)
        move(South)
        return 54
    if free[86]:
        move(East)
        move(North)
        return 86
    if free[71]:
        move(East)
        move(East)
        return 71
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
    if 53 in positions:
        move(West)
        move(South)
        return 53
    if 85 in positions:
        move(West)
        move(North)
        return 85
    if 38 in positions:
        move(South)
        move(South)
        return 38
    if 102 in positions:
        move(North)
        move(North)
        return 102
    if 55 in positions:
        move(East)
        move(South)
        return 55
    if 87 in positions:
        move(East)
        move(North)
        return 87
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
    if 37 in positions:
        move(West)
        move(South)
        move(South)
        return 37
    if 101 in positions:
        move(West)
        move(North)
        move(North)
        return 101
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
    if 39 in positions:
        move(East)
        move(South)
        move(South)
        return 39
    if 103 in positions:
        move(East)
        move(North)
        move(North)
        return 103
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
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(South)
            return 53
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(North)
            return 85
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
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(South)
            return 55
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(North)
            return 87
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
    if 37 in positions:
        if ready[37] <= now:
            move(West)
            move(South)
            move(South)
            return 37
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(North)
            move(North)
            return 101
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
    if 39 in positions:
        if ready[39] <= now:
            move(East)
            move(South)
            move(South)
            return 39
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(North)
            move(North)
            return 103
    return -1

def rp_70(free):
    if free[69]:
        move(West)
        return 69
    if free[54]:
        move(South)
        return 54
    if free[86]:
        move(North)
        return 86
    if free[71]:
        move(East)
        return 71
    if free[64]:
        move(East)
        move(East)
        return 64
    if free[68]:
        move(West)
        move(West)
        return 68
    if free[53]:
        move(West)
        move(South)
        return 53
    if free[85]:
        move(West)
        move(North)
        return 85
    if free[38]:
        move(South)
        move(South)
        return 38
    if free[102]:
        move(North)
        move(North)
        return 102
    if free[55]:
        move(East)
        move(South)
        return 55
    if free[87]:
        move(East)
        move(North)
        return 87
    return -1

def gn_71(positions):
    if 64 in positions:
        move(East)
        return 64
    if 70 in positions:
        move(West)
        return 70
    if 55 in positions:
        move(South)
        return 55
    if 87 in positions:
        move(North)
        return 87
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
    if 39 in positions:
        move(South)
        move(South)
        return 39
    if 103 in positions:
        move(North)
        move(North)
        return 103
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
    if 49 in positions:
        move(East)
        move(East)
        move(South)
        return 49
    if 81 in positions:
        move(East)
        move(East)
        move(North)
        return 81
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
    if 53 in positions:
        move(West)
        move(West)
        move(South)
        return 53
    if 85 in positions:
        move(West)
        move(West)
        move(North)
        return 85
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
    if 23 in positions:
        move(South)
        move(South)
        move(South)
        return 23
    if 119 in positions:
        move(North)
        move(North)
        move(North)
        return 119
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
    if 55 in positions:
        if ready[55] <= now:
            move(South)
            return 55
    if 87 in positions:
        if ready[87] <= now:
            move(North)
            return 87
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
    if 39 in positions:
        if ready[39] <= now:
            move(South)
            move(South)
            return 39
    if 103 in positions:
        if ready[103] <= now:
            move(North)
            move(North)
            return 103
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
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(East)
            move(South)
            return 49
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(East)
            move(North)
            return 81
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
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(West)
            move(South)
            return 53
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(West)
            move(North)
            return 85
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
    if 23 in positions:
        if ready[23] <= now:
            move(South)
            move(South)
            move(South)
            return 23
    if 119 in positions:
        if ready[119] <= now:
            move(North)
            move(North)
            move(North)
            return 119
    return -1

def rp_71(free):
    if free[64]:
        move(East)
        return 64
    if free[70]:
        move(West)
        return 70
    if free[55]:
        move(South)
        return 55
    if free[87]:
        move(North)
        return 87
    if free[48]:
        move(East)
        move(South)
        return 48
    if free[80]:
        move(East)
        move(North)
        return 80
    if free[65]:
        move(East)
        move(East)
        return 65
    if free[69]:
        move(West)
        move(West)
        return 69
    if free[54]:
        move(West)
        move(South)
        return 54
    if free[86]:
        move(West)
        move(North)
        return 86
    if free[39]:
        move(South)
        move(South)
        return 39
    if free[103]:
        move(North)
        move(North)
        return 103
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
    if 65 in positions:
        move(East)
        move(South)
        return 65
    if 97 in positions:
        move(East)
        move(North)
        return 97
    if 82 in positions:
        move(East)
        move(East)
        return 82
    if 86 in positions:
        move(West)
        move(West)
        return 86
    if 71 in positions:
        move(West)
        move(South)
        return 71
    if 103 in positions:
        move(West)
        move(North)
        return 103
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
    if 49 in positions:
        move(East)
        move(South)
        move(South)
        return 49
    if 113 in positions:
        move(East)
        move(North)
        move(North)
        return 113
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
    if 55 in positions:
        move(West)
        move(South)
        move(South)
        return 55
    if 119 in positions:
        move(West)
        move(North)
        move(North)
        return 119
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
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(South)
            return 65
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(North)
            return 97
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
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(South)
            return 71
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(North)
            return 103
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
    if 49 in positions:
        if ready[49] <= now:
            move(East)
            move(South)
            move(South)
            return 49
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(North)
            move(North)
            return 113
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
    if 55 in positions:
        if ready[55] <= now:
            move(West)
            move(South)
            move(South)
            return 55
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(North)
            move(North)
            return 119
    return -1

def rp_80(free):
    if free[64]:
        move(South)
        return 64
    if free[96]:
        move(North)
        return 96
    if free[81]:
        move(East)
        return 81
    if free[87]:
        move(West)
        return 87
    if free[48]:
        move(South)
        move(South)
        return 48
    if free[112]:
        move(North)
        move(North)
        return 112
    if free[65]:
        move(East)
        move(South)
        return 65
    if free[97]:
        move(East)
        move(North)
        return 97
    if free[82]:
        move(East)
        move(East)
        return 82
    if free[86]:
        move(West)
        move(West)
        return 86
    if free[71]:
        move(West)
        move(South)
        return 71
    if free[103]:
        move(West)
        move(North)
        return 103
    return -1

def gn_81(positions):
    if 80 in positions:
        move(West)
        return 80
    if 65 in positions:
        move(South)
        return 65
    if 97 in positions:
        move(North)
        return 97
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
    if 49 in positions:
        move(South)
        move(South)
        return 49
    if 113 in positions:
        move(North)
        move(North)
        return 113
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
    if 1 in positions:
        move(North)
        move(North)
        move(North)
        return 1
    if 33 in positions:
        move(South)
        move(South)
        move(South)
        return 33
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
    if 67 in positions:
        move(East)
        move(East)
        move(South)
        return 67
    if 99 in positions:
        move(East)
        move(East)
        move(North)
        return 99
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
    if 71 in positions:
        move(West)
        move(West)
        move(South)
        return 71
    if 103 in positions:
        move(West)
        move(West)
        move(North)
        return 103
    return -1

def gnr_81(positions, ready, now):
    if 80 in positions:
        if ready[80] <= now:
            move(West)
            return 80
    if 65 in positions:
        if ready[65] <= now:
            move(South)
            return 65
    if 97 in positions:
        if ready[97] <= now:
            move(North)
            return 97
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
    if 49 in positions:
        if ready[49] <= now:
            move(South)
            move(South)
            return 49
    if 113 in positions:
        if ready[113] <= now:
            move(North)
            move(North)
            return 113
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
    if 1 in positions:
        if ready[1] <= now:
            move(North)
            move(North)
            move(North)
            return 1
    if 33 in positions:
        if ready[33] <= now:
            move(South)
            move(South)
            move(South)
            return 33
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
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(East)
            move(South)
            return 67
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(East)
            move(North)
            return 99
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
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(West)
            move(South)
            return 71
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(West)
            move(North)
            return 103
    return -1

def rp_81(free):
    if free[80]:
        move(West)
        return 80
    if free[65]:
        move(South)
        return 65
    if free[97]:
        move(North)
        return 97
    if free[82]:
        move(East)
        return 82
    if free[64]:
        move(West)
        move(South)
        return 64
    if free[96]:
        move(West)
        move(North)
        return 96
    if free[49]:
        move(South)
        move(South)
        return 49
    if free[113]:
        move(North)
        move(North)
        return 113
    if free[66]:
        move(East)
        move(South)
        return 66
    if free[98]:
        move(East)
        move(North)
        return 98
    if free[83]:
        move(East)
        move(East)
        return 83
    if free[87]:
        move(West)
        move(West)
        return 87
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
    if 65 in positions:
        move(West)
        move(South)
        return 65
    if 97 in positions:
        move(West)
        move(North)
        return 97
    if 50 in positions:
        move(South)
        move(South)
        return 50
    if 114 in positions:
        move(North)
        move(North)
        return 114
    if 67 in positions:
        move(East)
        move(South)
        return 67
    if 99 in positions:
        move(East)
        move(North)
        return 99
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
    if 49 in positions:
        move(West)
        move(South)
        move(South)
        return 49
    if 113 in positions:
        move(West)
        move(North)
        move(North)
        return 113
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
    if 51 in positions:
        move(East)
        move(South)
        move(South)
        return 51
    if 115 in positions:
        move(East)
        move(North)
        move(North)
        return 115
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
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(South)
            return 65
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(North)
            return 97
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
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(South)
            return 67
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(North)
            return 99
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
    if 49 in positions:
        if ready[49] <= now:
            move(West)
            move(South)
            move(South)
            return 49
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(North)
            move(North)
            return 113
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
    if 51 in positions:
        if ready[51] <= now:
            move(East)
            move(South)
            move(South)
            return 51
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(North)
            move(North)
            return 115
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

def rp_82(free):
    if free[81]:
        move(West)
        return 81
    if free[66]:
        move(South)
        return 66
    if free[98]:
        move(North)
        return 98
    if free[83]:
        move(East)
        return 83
    if free[80]:
        move(West)
        move(West)
        return 80
    if free[65]:
        move(West)
        move(South)
        return 65
    if free[97]:
        move(West)
        move(North)
        return 97
    if free[50]:
        move(South)
        move(South)
        return 50
    if free[114]:
        move(North)
        move(North)
        return 114
    if free[67]:
        move(East)
        move(South)
        return 67
    if free[99]:
        move(East)
        move(North)
        return 99
    if free[84]:
        move(East)
        move(East)
        return 84
    return -1

def gn_83(positions):
    if 82 in positions:
        move(West)
        return 82
    if 67 in positions:
        move(South)
        return 67
    if 99 in positions:
        move(North)
        return 99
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
    if 51 in positions:
        move(South)
        move(South)
        return 51
    if 115 in positions:
        move(North)
        move(North)
        return 115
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
    if 65 in positions:
        move(West)
        move(West)
        move(South)
        return 65
    if 97 in positions:
        move(West)
        move(West)
        move(North)
        return 97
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
    if 3 in positions:
        move(North)
        move(North)
        move(North)
        return 3
    if 35 in positions:
        move(South)
        move(South)
        move(South)
        return 35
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
    if 69 in positions:
        move(East)
        move(East)
        move(South)
        return 69
    if 101 in positions:
        move(East)
        move(East)
        move(North)
        return 101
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
    if 67 in positions:
        if ready[67] <= now:
            move(South)
            return 67
    if 99 in positions:
        if ready[99] <= now:
            move(North)
            return 99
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
    if 51 in positions:
        if ready[51] <= now:
            move(South)
            move(South)
            return 51
    if 115 in positions:
        if ready[115] <= now:
            move(North)
            move(North)
            return 115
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
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(West)
            move(South)
            return 65
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(West)
            move(North)
            return 97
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
    if 3 in positions:
        if ready[3] <= now:
            move(North)
            move(North)
            move(North)
            return 3
    if 35 in positions:
        if ready[35] <= now:
            move(South)
            move(South)
            move(South)
            return 35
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
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(East)
            move(South)
            return 69
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(East)
            move(North)
            return 101
    if 86 in positions:
        if ready[86] <= now:
            move(East)
            move(East)
            move(East)
            return 86
    return -1

def rp_83(free):
    if free[82]:
        move(West)
        return 82
    if free[67]:
        move(South)
        return 67
    if free[99]:
        move(North)
        return 99
    if free[84]:
        move(East)
        return 84
    if free[81]:
        move(West)
        move(West)
        return 81
    if free[66]:
        move(West)
        move(South)
        return 66
    if free[98]:
        move(West)
        move(North)
        return 98
    if free[51]:
        move(South)
        move(South)
        return 51
    if free[115]:
        move(North)
        move(North)
        return 115
    if free[68]:
        move(East)
        move(South)
        return 68
    if free[100]:
        move(East)
        move(North)
        return 100
    if free[85]:
        move(East)
        move(East)
        return 85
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
    if 67 in positions:
        move(West)
        move(South)
        return 67
    if 99 in positions:
        move(West)
        move(North)
        return 99
    if 52 in positions:
        move(South)
        move(South)
        return 52
    if 116 in positions:
        move(North)
        move(North)
        return 116
    if 69 in positions:
        move(East)
        move(South)
        return 69
    if 101 in positions:
        move(East)
        move(North)
        return 101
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
    if 51 in positions:
        move(West)
        move(South)
        move(South)
        return 51
    if 115 in positions:
        move(West)
        move(North)
        move(North)
        return 115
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
    if 53 in positions:
        move(East)
        move(South)
        move(South)
        return 53
    if 117 in positions:
        move(East)
        move(North)
        move(North)
        return 117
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
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(South)
            return 67
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(North)
            return 99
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
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(South)
            return 69
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(North)
            return 101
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
    if 51 in positions:
        if ready[51] <= now:
            move(West)
            move(South)
            move(South)
            return 51
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(North)
            move(North)
            return 115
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
    if 53 in positions:
        if ready[53] <= now:
            move(East)
            move(South)
            move(South)
            return 53
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(North)
            move(North)
            return 117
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

def rp_84(free):
    if free[83]:
        move(West)
        return 83
    if free[68]:
        move(South)
        return 68
    if free[100]:
        move(North)
        return 100
    if free[85]:
        move(East)
        return 85
    if free[82]:
        move(West)
        move(West)
        return 82
    if free[67]:
        move(West)
        move(South)
        return 67
    if free[99]:
        move(West)
        move(North)
        return 99
    if free[52]:
        move(South)
        move(South)
        return 52
    if free[116]:
        move(North)
        move(North)
        return 116
    if free[69]:
        move(East)
        move(South)
        return 69
    if free[101]:
        move(East)
        move(North)
        return 101
    if free[86]:
        move(East)
        move(East)
        return 86
    return -1

def gn_85(positions):
    if 84 in positions:
        move(West)
        return 84
    if 69 in positions:
        move(South)
        return 69
    if 101 in positions:
        move(North)
        return 101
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
    if 53 in positions:
        move(South)
        move(South)
        return 53
    if 117 in positions:
        move(North)
        move(North)
        return 117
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
    if 67 in positions:
        move(West)
        move(West)
        move(South)
        return 67
    if 99 in positions:
        move(West)
        move(West)
        move(North)
        return 99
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
    if 5 in positions:
        move(North)
        move(North)
        move(North)
        return 5
    if 37 in positions:
        move(South)
        move(South)
        move(South)
        return 37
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
    if 71 in positions:
        move(East)
        move(East)
        move(South)
        return 71
    if 103 in positions:
        move(East)
        move(East)
        move(North)
        return 103
    return -1

def gnr_85(positions, ready, now):
    if 84 in positions:
        if ready[84] <= now:
            move(West)
            return 84
    if 69 in positions:
        if ready[69] <= now:
            move(South)
            return 69
    if 101 in positions:
        if ready[101] <= now:
            move(North)
            return 101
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
    if 53 in positions:
        if ready[53] <= now:
            move(South)
            move(South)
            return 53
    if 117 in positions:
        if ready[117] <= now:
            move(North)
            move(North)
            return 117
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
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(West)
            move(South)
            return 67
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(West)
            move(North)
            return 99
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
    if 5 in positions:
        if ready[5] <= now:
            move(North)
            move(North)
            move(North)
            return 5
    if 37 in positions:
        if ready[37] <= now:
            move(South)
            move(South)
            move(South)
            return 37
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
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(East)
            move(South)
            return 71
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(East)
            move(North)
            return 103
    return -1

def rp_85(free):
    if free[84]:
        move(West)
        return 84
    if free[69]:
        move(South)
        return 69
    if free[101]:
        move(North)
        return 101
    if free[86]:
        move(East)
        return 86
    if free[83]:
        move(West)
        move(West)
        return 83
    if free[68]:
        move(West)
        move(South)
        return 68
    if free[100]:
        move(West)
        move(North)
        return 100
    if free[53]:
        move(South)
        move(South)
        return 53
    if free[117]:
        move(North)
        move(North)
        return 117
    if free[70]:
        move(East)
        move(South)
        return 70
    if free[102]:
        move(East)
        move(North)
        return 102
    if free[87]:
        move(East)
        move(East)
        return 87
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
    if 69 in positions:
        move(West)
        move(South)
        return 69
    if 101 in positions:
        move(West)
        move(North)
        return 101
    if 54 in positions:
        move(South)
        move(South)
        return 54
    if 118 in positions:
        move(North)
        move(North)
        return 118
    if 71 in positions:
        move(East)
        move(South)
        return 71
    if 103 in positions:
        move(East)
        move(North)
        return 103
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
    if 53 in positions:
        move(West)
        move(South)
        move(South)
        return 53
    if 117 in positions:
        move(West)
        move(North)
        move(North)
        return 117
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
    if 55 in positions:
        move(East)
        move(South)
        move(South)
        return 55
    if 119 in positions:
        move(East)
        move(North)
        move(North)
        return 119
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
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(South)
            return 69
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(North)
            return 101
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
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(South)
            return 71
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(North)
            return 103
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
    if 53 in positions:
        if ready[53] <= now:
            move(West)
            move(South)
            move(South)
            return 53
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(North)
            move(North)
            return 117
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
    if 55 in positions:
        if ready[55] <= now:
            move(East)
            move(South)
            move(South)
            return 55
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(North)
            move(North)
            return 119
    return -1

def rp_86(free):
    if free[85]:
        move(West)
        return 85
    if free[70]:
        move(South)
        return 70
    if free[102]:
        move(North)
        return 102
    if free[87]:
        move(East)
        return 87
    if free[80]:
        move(East)
        move(East)
        return 80
    if free[84]:
        move(West)
        move(West)
        return 84
    if free[69]:
        move(West)
        move(South)
        return 69
    if free[101]:
        move(West)
        move(North)
        return 101
    if free[54]:
        move(South)
        move(South)
        return 54
    if free[118]:
        move(North)
        move(North)
        return 118
    if free[71]:
        move(East)
        move(South)
        return 71
    if free[103]:
        move(East)
        move(North)
        return 103
    return -1

def gn_87(positions):
    if 80 in positions:
        move(East)
        return 80
    if 86 in positions:
        move(West)
        return 86
    if 71 in positions:
        move(South)
        return 71
    if 103 in positions:
        move(North)
        return 103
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
    if 55 in positions:
        move(South)
        move(South)
        return 55
    if 119 in positions:
        move(North)
        move(North)
        return 119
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
    if 65 in positions:
        move(East)
        move(East)
        move(South)
        return 65
    if 97 in positions:
        move(East)
        move(East)
        move(North)
        return 97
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
    if 69 in positions:
        move(West)
        move(West)
        move(South)
        return 69
    if 101 in positions:
        move(West)
        move(West)
        move(North)
        return 101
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
    if 7 in positions:
        move(North)
        move(North)
        move(North)
        return 7
    if 39 in positions:
        move(South)
        move(South)
        move(South)
        return 39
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
    if 71 in positions:
        if ready[71] <= now:
            move(South)
            return 71
    if 103 in positions:
        if ready[103] <= now:
            move(North)
            return 103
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
    if 55 in positions:
        if ready[55] <= now:
            move(South)
            move(South)
            return 55
    if 119 in positions:
        if ready[119] <= now:
            move(North)
            move(North)
            return 119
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
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(East)
            move(South)
            return 65
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(East)
            move(North)
            return 97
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
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(West)
            move(South)
            return 69
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(West)
            move(North)
            return 101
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
    if 7 in positions:
        if ready[7] <= now:
            move(North)
            move(North)
            move(North)
            return 7
    if 39 in positions:
        if ready[39] <= now:
            move(South)
            move(South)
            move(South)
            return 39
    return -1

def rp_87(free):
    if free[80]:
        move(East)
        return 80
    if free[86]:
        move(West)
        return 86
    if free[71]:
        move(South)
        return 71
    if free[103]:
        move(North)
        return 103
    if free[64]:
        move(East)
        move(South)
        return 64
    if free[96]:
        move(East)
        move(North)
        return 96
    if free[81]:
        move(East)
        move(East)
        return 81
    if free[85]:
        move(West)
        move(West)
        return 85
    if free[70]:
        move(West)
        move(South)
        return 70
    if free[102]:
        move(West)
        move(North)
        return 102
    if free[55]:
        move(South)
        move(South)
        return 55
    if free[119]:
        move(North)
        move(North)
        return 119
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
    if 81 in positions:
        move(East)
        move(South)
        return 81
    if 113 in positions:
        move(East)
        move(North)
        return 113
    if 98 in positions:
        move(East)
        move(East)
        return 98
    if 102 in positions:
        move(West)
        move(West)
        return 102
    if 87 in positions:
        move(West)
        move(South)
        return 87
    if 119 in positions:
        move(West)
        move(North)
        return 119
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
    if 1 in positions:
        move(East)
        move(North)
        move(North)
        return 1
    if 65 in positions:
        move(East)
        move(South)
        move(South)
        return 65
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
    if 7 in positions:
        move(West)
        move(North)
        move(North)
        return 7
    if 71 in positions:
        move(West)
        move(South)
        move(South)
        return 71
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
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(South)
            return 81
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(North)
            return 113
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
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(South)
            return 87
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(North)
            return 119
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
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(North)
            move(North)
            return 1
    if 65 in positions:
        if ready[65] <= now:
            move(East)
            move(South)
            move(South)
            return 65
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
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(North)
            move(North)
            return 7
    if 71 in positions:
        if ready[71] <= now:
            move(West)
            move(South)
            move(South)
            return 71
    return -1

def rp_96(free):
    if free[80]:
        move(South)
        return 80
    if free[112]:
        move(North)
        return 112
    if free[97]:
        move(East)
        return 97
    if free[103]:
        move(West)
        return 103
    if free[0]:
        move(North)
        move(North)
        return 0
    if free[64]:
        move(South)
        move(South)
        return 64
    if free[81]:
        move(East)
        move(South)
        return 81
    if free[113]:
        move(East)
        move(North)
        return 113
    if free[98]:
        move(East)
        move(East)
        return 98
    if free[102]:
        move(West)
        move(West)
        return 102
    if free[87]:
        move(West)
        move(South)
        return 87
    if free[119]:
        move(West)
        move(North)
        return 119
    return -1

def gn_97(positions):
    if 96 in positions:
        move(West)
        return 96
    if 81 in positions:
        move(South)
        return 81
    if 113 in positions:
        move(North)
        return 113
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
    if 1 in positions:
        move(North)
        move(North)
        return 1
    if 65 in positions:
        move(South)
        move(South)
        return 65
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
    if 17 in positions:
        move(North)
        move(North)
        move(North)
        return 17
    if 49 in positions:
        move(South)
        move(South)
        move(South)
        return 49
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
    if 83 in positions:
        move(East)
        move(East)
        move(South)
        return 83
    if 115 in positions:
        move(East)
        move(East)
        move(North)
        return 115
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
    if 87 in positions:
        move(West)
        move(West)
        move(South)
        return 87
    if 119 in positions:
        move(West)
        move(West)
        move(North)
        return 119
    return -1

def gnr_97(positions, ready, now):
    if 96 in positions:
        if ready[96] <= now:
            move(West)
            return 96
    if 81 in positions:
        if ready[81] <= now:
            move(South)
            return 81
    if 113 in positions:
        if ready[113] <= now:
            move(North)
            return 113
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
    if 1 in positions:
        if ready[1] <= now:
            move(North)
            move(North)
            return 1
    if 65 in positions:
        if ready[65] <= now:
            move(South)
            move(South)
            return 65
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
    if 17 in positions:
        if ready[17] <= now:
            move(North)
            move(North)
            move(North)
            return 17
    if 49 in positions:
        if ready[49] <= now:
            move(South)
            move(South)
            move(South)
            return 49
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
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(East)
            move(South)
            return 83
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(East)
            move(North)
            return 115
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
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(West)
            move(South)
            return 87
    if 119 in positions:
        if ready[119] <= now:
            move(West)
            move(West)
            move(North)
            return 119
    return -1

def rp_97(free):
    if free[96]:
        move(West)
        return 96
    if free[81]:
        move(South)
        return 81
    if free[113]:
        move(North)
        return 113
    if free[98]:
        move(East)
        return 98
    if free[80]:
        move(West)
        move(South)
        return 80
    if free[112]:
        move(West)
        move(North)
        return 112
    if free[1]:
        move(North)
        move(North)
        return 1
    if free[65]:
        move(South)
        move(South)
        return 65
    if free[82]:
        move(East)
        move(South)
        return 82
    if free[114]:
        move(East)
        move(North)
        return 114
    if free[99]:
        move(East)
        move(East)
        return 99
    if free[103]:
        move(West)
        move(West)
        return 103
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
    if 81 in positions:
        move(West)
        move(South)
        return 81
    if 113 in positions:
        move(West)
        move(North)
        return 113
    if 2 in positions:
        move(North)
        move(North)
        return 2
    if 66 in positions:
        move(South)
        move(South)
        return 66
    if 83 in positions:
        move(East)
        move(South)
        return 83
    if 115 in positions:
        move(East)
        move(North)
        return 115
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
    if 1 in positions:
        move(West)
        move(North)
        move(North)
        return 1
    if 65 in positions:
        move(West)
        move(South)
        move(South)
        return 65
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
    if 3 in positions:
        move(East)
        move(North)
        move(North)
        return 3
    if 67 in positions:
        move(East)
        move(South)
        move(South)
        return 67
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
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(South)
            return 81
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(North)
            return 113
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
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(South)
            return 83
    if 115 in positions:
        if ready[115] <= now:
            move(East)
            move(North)
            return 115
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
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(North)
            move(North)
            return 1
    if 65 in positions:
        if ready[65] <= now:
            move(West)
            move(South)
            move(South)
            return 65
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
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(North)
            move(North)
            return 3
    if 67 in positions:
        if ready[67] <= now:
            move(East)
            move(South)
            move(South)
            return 67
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

def rp_98(free):
    if free[97]:
        move(West)
        return 97
    if free[82]:
        move(South)
        return 82
    if free[114]:
        move(North)
        return 114
    if free[99]:
        move(East)
        return 99
    if free[96]:
        move(West)
        move(West)
        return 96
    if free[81]:
        move(West)
        move(South)
        return 81
    if free[113]:
        move(West)
        move(North)
        return 113
    if free[2]:
        move(North)
        move(North)
        return 2
    if free[66]:
        move(South)
        move(South)
        return 66
    if free[83]:
        move(East)
        move(South)
        return 83
    if free[115]:
        move(East)
        move(North)
        return 115
    if free[100]:
        move(East)
        move(East)
        return 100
    return -1

def gn_99(positions):
    if 98 in positions:
        move(West)
        return 98
    if 83 in positions:
        move(South)
        return 83
    if 115 in positions:
        move(North)
        return 115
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
    if 3 in positions:
        move(North)
        move(North)
        return 3
    if 67 in positions:
        move(South)
        move(South)
        return 67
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
    if 81 in positions:
        move(West)
        move(West)
        move(South)
        return 81
    if 113 in positions:
        move(West)
        move(West)
        move(North)
        return 113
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
    if 19 in positions:
        move(North)
        move(North)
        move(North)
        return 19
    if 51 in positions:
        move(South)
        move(South)
        move(South)
        return 51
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
    if 85 in positions:
        move(East)
        move(East)
        move(South)
        return 85
    if 117 in positions:
        move(East)
        move(East)
        move(North)
        return 117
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
    if 83 in positions:
        if ready[83] <= now:
            move(South)
            return 83
    if 115 in positions:
        if ready[115] <= now:
            move(North)
            return 115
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
    if 3 in positions:
        if ready[3] <= now:
            move(North)
            move(North)
            return 3
    if 67 in positions:
        if ready[67] <= now:
            move(South)
            move(South)
            return 67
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
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(West)
            move(South)
            return 81
    if 113 in positions:
        if ready[113] <= now:
            move(West)
            move(West)
            move(North)
            return 113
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
    if 19 in positions:
        if ready[19] <= now:
            move(North)
            move(North)
            move(North)
            return 19
    if 51 in positions:
        if ready[51] <= now:
            move(South)
            move(South)
            move(South)
            return 51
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
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(East)
            move(South)
            return 85
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(East)
            move(North)
            return 117
    if 102 in positions:
        if ready[102] <= now:
            move(East)
            move(East)
            move(East)
            return 102
    return -1

def rp_99(free):
    if free[98]:
        move(West)
        return 98
    if free[83]:
        move(South)
        return 83
    if free[115]:
        move(North)
        return 115
    if free[100]:
        move(East)
        return 100
    if free[97]:
        move(West)
        move(West)
        return 97
    if free[82]:
        move(West)
        move(South)
        return 82
    if free[114]:
        move(West)
        move(North)
        return 114
    if free[3]:
        move(North)
        move(North)
        return 3
    if free[67]:
        move(South)
        move(South)
        return 67
    if free[84]:
        move(East)
        move(South)
        return 84
    if free[116]:
        move(East)
        move(North)
        return 116
    if free[101]:
        move(East)
        move(East)
        return 101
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
    if 83 in positions:
        move(West)
        move(South)
        return 83
    if 115 in positions:
        move(West)
        move(North)
        return 115
    if 4 in positions:
        move(North)
        move(North)
        return 4
    if 68 in positions:
        move(South)
        move(South)
        return 68
    if 85 in positions:
        move(East)
        move(South)
        return 85
    if 117 in positions:
        move(East)
        move(North)
        return 117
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
    if 3 in positions:
        move(West)
        move(North)
        move(North)
        return 3
    if 67 in positions:
        move(West)
        move(South)
        move(South)
        return 67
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
    if 5 in positions:
        move(East)
        move(North)
        move(North)
        return 5
    if 69 in positions:
        move(East)
        move(South)
        move(South)
        return 69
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
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(South)
            return 83
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(North)
            return 115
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
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(South)
            return 85
    if 117 in positions:
        if ready[117] <= now:
            move(East)
            move(North)
            return 117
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
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(North)
            move(North)
            return 3
    if 67 in positions:
        if ready[67] <= now:
            move(West)
            move(South)
            move(South)
            return 67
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
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(North)
            move(North)
            return 5
    if 69 in positions:
        if ready[69] <= now:
            move(East)
            move(South)
            move(South)
            return 69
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

def rp_100(free):
    if free[99]:
        move(West)
        return 99
    if free[84]:
        move(South)
        return 84
    if free[116]:
        move(North)
        return 116
    if free[101]:
        move(East)
        return 101
    if free[98]:
        move(West)
        move(West)
        return 98
    if free[83]:
        move(West)
        move(South)
        return 83
    if free[115]:
        move(West)
        move(North)
        return 115
    if free[4]:
        move(North)
        move(North)
        return 4
    if free[68]:
        move(South)
        move(South)
        return 68
    if free[85]:
        move(East)
        move(South)
        return 85
    if free[117]:
        move(East)
        move(North)
        return 117
    if free[102]:
        move(East)
        move(East)
        return 102
    return -1

def gn_101(positions):
    if 100 in positions:
        move(West)
        return 100
    if 85 in positions:
        move(South)
        return 85
    if 117 in positions:
        move(North)
        return 117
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
    if 5 in positions:
        move(North)
        move(North)
        return 5
    if 69 in positions:
        move(South)
        move(South)
        return 69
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
    if 83 in positions:
        move(West)
        move(West)
        move(South)
        return 83
    if 115 in positions:
        move(West)
        move(West)
        move(North)
        return 115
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
    if 21 in positions:
        move(North)
        move(North)
        move(North)
        return 21
    if 53 in positions:
        move(South)
        move(South)
        move(South)
        return 53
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
    if 87 in positions:
        move(East)
        move(East)
        move(South)
        return 87
    if 119 in positions:
        move(East)
        move(East)
        move(North)
        return 119
    return -1

def gnr_101(positions, ready, now):
    if 100 in positions:
        if ready[100] <= now:
            move(West)
            return 100
    if 85 in positions:
        if ready[85] <= now:
            move(South)
            return 85
    if 117 in positions:
        if ready[117] <= now:
            move(North)
            return 117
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
    if 5 in positions:
        if ready[5] <= now:
            move(North)
            move(North)
            return 5
    if 69 in positions:
        if ready[69] <= now:
            move(South)
            move(South)
            return 69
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
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(West)
            move(South)
            return 83
    if 115 in positions:
        if ready[115] <= now:
            move(West)
            move(West)
            move(North)
            return 115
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
    if 21 in positions:
        if ready[21] <= now:
            move(North)
            move(North)
            move(North)
            return 21
    if 53 in positions:
        if ready[53] <= now:
            move(South)
            move(South)
            move(South)
            return 53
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
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(East)
            move(South)
            return 87
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(East)
            move(North)
            return 119
    return -1

def rp_101(free):
    if free[100]:
        move(West)
        return 100
    if free[85]:
        move(South)
        return 85
    if free[117]:
        move(North)
        return 117
    if free[102]:
        move(East)
        return 102
    if free[99]:
        move(West)
        move(West)
        return 99
    if free[84]:
        move(West)
        move(South)
        return 84
    if free[116]:
        move(West)
        move(North)
        return 116
    if free[5]:
        move(North)
        move(North)
        return 5
    if free[69]:
        move(South)
        move(South)
        return 69
    if free[86]:
        move(East)
        move(South)
        return 86
    if free[118]:
        move(East)
        move(North)
        return 118
    if free[103]:
        move(East)
        move(East)
        return 103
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
    if 85 in positions:
        move(West)
        move(South)
        return 85
    if 117 in positions:
        move(West)
        move(North)
        return 117
    if 6 in positions:
        move(North)
        move(North)
        return 6
    if 70 in positions:
        move(South)
        move(South)
        return 70
    if 87 in positions:
        move(East)
        move(South)
        return 87
    if 119 in positions:
        move(East)
        move(North)
        return 119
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
    if 5 in positions:
        move(West)
        move(North)
        move(North)
        return 5
    if 69 in positions:
        move(West)
        move(South)
        move(South)
        return 69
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
    if 7 in positions:
        move(East)
        move(North)
        move(North)
        return 7
    if 71 in positions:
        move(East)
        move(South)
        move(South)
        return 71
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
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(South)
            return 85
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(North)
            return 117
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
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(South)
            return 87
    if 119 in positions:
        if ready[119] <= now:
            move(East)
            move(North)
            return 119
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
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(North)
            move(North)
            return 5
    if 69 in positions:
        if ready[69] <= now:
            move(West)
            move(South)
            move(South)
            return 69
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
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(North)
            move(North)
            return 7
    if 71 in positions:
        if ready[71] <= now:
            move(East)
            move(South)
            move(South)
            return 71
    return -1

def rp_102(free):
    if free[101]:
        move(West)
        return 101
    if free[86]:
        move(South)
        return 86
    if free[118]:
        move(North)
        return 118
    if free[103]:
        move(East)
        return 103
    if free[96]:
        move(East)
        move(East)
        return 96
    if free[100]:
        move(West)
        move(West)
        return 100
    if free[85]:
        move(West)
        move(South)
        return 85
    if free[117]:
        move(West)
        move(North)
        return 117
    if free[6]:
        move(North)
        move(North)
        return 6
    if free[70]:
        move(South)
        move(South)
        return 70
    if free[87]:
        move(East)
        move(South)
        return 87
    if free[119]:
        move(East)
        move(North)
        return 119
    return -1

def gn_103(positions):
    if 96 in positions:
        move(East)
        return 96
    if 102 in positions:
        move(West)
        return 102
    if 87 in positions:
        move(South)
        return 87
    if 119 in positions:
        move(North)
        return 119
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
    if 7 in positions:
        move(North)
        move(North)
        return 7
    if 71 in positions:
        move(South)
        move(South)
        return 71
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
    if 81 in positions:
        move(East)
        move(East)
        move(South)
        return 81
    if 113 in positions:
        move(East)
        move(East)
        move(North)
        return 113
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
    if 85 in positions:
        move(West)
        move(West)
        move(South)
        return 85
    if 117 in positions:
        move(West)
        move(West)
        move(North)
        return 117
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
    if 23 in positions:
        move(North)
        move(North)
        move(North)
        return 23
    if 55 in positions:
        move(South)
        move(South)
        move(South)
        return 55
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
    if 87 in positions:
        if ready[87] <= now:
            move(South)
            return 87
    if 119 in positions:
        if ready[119] <= now:
            move(North)
            return 119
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
    if 7 in positions:
        if ready[7] <= now:
            move(North)
            move(North)
            return 7
    if 71 in positions:
        if ready[71] <= now:
            move(South)
            move(South)
            return 71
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
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(East)
            move(South)
            return 81
    if 113 in positions:
        if ready[113] <= now:
            move(East)
            move(East)
            move(North)
            return 113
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
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(West)
            move(South)
            return 85
    if 117 in positions:
        if ready[117] <= now:
            move(West)
            move(West)
            move(North)
            return 117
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
    if 23 in positions:
        if ready[23] <= now:
            move(North)
            move(North)
            move(North)
            return 23
    if 55 in positions:
        if ready[55] <= now:
            move(South)
            move(South)
            move(South)
            return 55
    return -1

def rp_103(free):
    if free[96]:
        move(East)
        return 96
    if free[102]:
        move(West)
        return 102
    if free[87]:
        move(South)
        return 87
    if free[119]:
        move(North)
        return 119
    if free[80]:
        move(East)
        move(South)
        return 80
    if free[112]:
        move(East)
        move(North)
        return 112
    if free[97]:
        move(East)
        move(East)
        return 97
    if free[101]:
        move(West)
        move(West)
        return 101
    if free[86]:
        move(West)
        move(South)
        return 86
    if free[118]:
        move(West)
        move(North)
        return 118
    if free[7]:
        move(North)
        move(North)
        return 7
    if free[71]:
        move(South)
        move(South)
        return 71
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
    if 1 in positions:
        move(East)
        move(North)
        return 1
    if 97 in positions:
        move(East)
        move(South)
        return 97
    if 114 in positions:
        move(East)
        move(East)
        return 114
    if 118 in positions:
        move(West)
        move(West)
        return 118
    if 7 in positions:
        move(West)
        move(North)
        return 7
    if 103 in positions:
        move(West)
        move(South)
        return 103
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
    if 17 in positions:
        move(East)
        move(North)
        move(North)
        return 17
    if 81 in positions:
        move(East)
        move(South)
        move(South)
        return 81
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
    if 23 in positions:
        move(West)
        move(North)
        move(North)
        return 23
    if 87 in positions:
        move(West)
        move(South)
        move(South)
        return 87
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
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(North)
            return 1
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(South)
            return 97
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
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(North)
            return 7
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(South)
            return 103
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
    if 17 in positions:
        if ready[17] <= now:
            move(East)
            move(North)
            move(North)
            return 17
    if 81 in positions:
        if ready[81] <= now:
            move(East)
            move(South)
            move(South)
            return 81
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
    if 23 in positions:
        if ready[23] <= now:
            move(West)
            move(North)
            move(North)
            return 23
    if 87 in positions:
        if ready[87] <= now:
            move(West)
            move(South)
            move(South)
            return 87
    return -1

def rp_112(free):
    if free[0]:
        move(North)
        return 0
    if free[96]:
        move(South)
        return 96
    if free[113]:
        move(East)
        return 113
    if free[119]:
        move(West)
        return 119
    if free[16]:
        move(North)
        move(North)
        return 16
    if free[80]:
        move(South)
        move(South)
        return 80
    if free[1]:
        move(East)
        move(North)
        return 1
    if free[97]:
        move(East)
        move(South)
        return 97
    if free[114]:
        move(East)
        move(East)
        return 114
    if free[118]:
        move(West)
        move(West)
        return 118
    if free[7]:
        move(West)
        move(North)
        return 7
    if free[103]:
        move(West)
        move(South)
        return 103
    return -1

def gn_113(positions):
    if 112 in positions:
        move(West)
        return 112
    if 1 in positions:
        move(North)
        return 1
    if 97 in positions:
        move(South)
        return 97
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
    if 17 in positions:
        move(North)
        move(North)
        return 17
    if 81 in positions:
        move(South)
        move(South)
        return 81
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
    if 33 in positions:
        move(North)
        move(North)
        move(North)
        return 33
    if 65 in positions:
        move(South)
        move(South)
        move(South)
        return 65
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
    if 3 in positions:
        move(East)
        move(East)
        move(North)
        return 3
    if 99 in positions:
        move(East)
        move(East)
        move(South)
        return 99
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
    if 7 in positions:
        move(West)
        move(West)
        move(North)
        return 7
    if 103 in positions:
        move(West)
        move(West)
        move(South)
        return 103
    return -1

def gnr_113(positions, ready, now):
    if 112 in positions:
        if ready[112] <= now:
            move(West)
            return 112
    if 1 in positions:
        if ready[1] <= now:
            move(North)
            return 1
    if 97 in positions:
        if ready[97] <= now:
            move(South)
            return 97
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
    if 17 in positions:
        if ready[17] <= now:
            move(North)
            move(North)
            return 17
    if 81 in positions:
        if ready[81] <= now:
            move(South)
            move(South)
            return 81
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
    if 33 in positions:
        if ready[33] <= now:
            move(North)
            move(North)
            move(North)
            return 33
    if 65 in positions:
        if ready[65] <= now:
            move(South)
            move(South)
            move(South)
            return 65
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
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(East)
            move(North)
            return 3
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(East)
            move(South)
            return 99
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
    if 7 in positions:
        if ready[7] <= now:
            move(West)
            move(West)
            move(North)
            return 7
    if 103 in positions:
        if ready[103] <= now:
            move(West)
            move(West)
            move(South)
            return 103
    return -1

def rp_113(free):
    if free[112]:
        move(West)
        return 112
    if free[1]:
        move(North)
        return 1
    if free[97]:
        move(South)
        return 97
    if free[114]:
        move(East)
        return 114
    if free[0]:
        move(West)
        move(North)
        return 0
    if free[96]:
        move(West)
        move(South)
        return 96
    if free[17]:
        move(North)
        move(North)
        return 17
    if free[81]:
        move(South)
        move(South)
        return 81
    if free[2]:
        move(East)
        move(North)
        return 2
    if free[98]:
        move(East)
        move(South)
        return 98
    if free[115]:
        move(East)
        move(East)
        return 115
    if free[119]:
        move(West)
        move(West)
        return 119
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
    if 1 in positions:
        move(West)
        move(North)
        return 1
    if 97 in positions:
        move(West)
        move(South)
        return 97
    if 18 in positions:
        move(North)
        move(North)
        return 18
    if 82 in positions:
        move(South)
        move(South)
        return 82
    if 3 in positions:
        move(East)
        move(North)
        return 3
    if 99 in positions:
        move(East)
        move(South)
        return 99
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
    if 17 in positions:
        move(West)
        move(North)
        move(North)
        return 17
    if 81 in positions:
        move(West)
        move(South)
        move(South)
        return 81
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
    if 19 in positions:
        move(East)
        move(North)
        move(North)
        return 19
    if 83 in positions:
        move(East)
        move(South)
        move(South)
        return 83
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
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(North)
            return 1
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(South)
            return 97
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
    if 3 in positions:
        if ready[3] <= now:
            move(East)
            move(North)
            return 3
    if 99 in positions:
        if ready[99] <= now:
            move(East)
            move(South)
            return 99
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
    if 17 in positions:
        if ready[17] <= now:
            move(West)
            move(North)
            move(North)
            return 17
    if 81 in positions:
        if ready[81] <= now:
            move(West)
            move(South)
            move(South)
            return 81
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
    if 19 in positions:
        if ready[19] <= now:
            move(East)
            move(North)
            move(North)
            return 19
    if 83 in positions:
        if ready[83] <= now:
            move(East)
            move(South)
            move(South)
            return 83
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

def rp_114(free):
    if free[113]:
        move(West)
        return 113
    if free[2]:
        move(North)
        return 2
    if free[98]:
        move(South)
        return 98
    if free[115]:
        move(East)
        return 115
    if free[112]:
        move(West)
        move(West)
        return 112
    if free[1]:
        move(West)
        move(North)
        return 1
    if free[97]:
        move(West)
        move(South)
        return 97
    if free[18]:
        move(North)
        move(North)
        return 18
    if free[82]:
        move(South)
        move(South)
        return 82
    if free[3]:
        move(East)
        move(North)
        return 3
    if free[99]:
        move(East)
        move(South)
        return 99
    if free[116]:
        move(East)
        move(East)
        return 116
    return -1

def gn_115(positions):
    if 114 in positions:
        move(West)
        return 114
    if 3 in positions:
        move(North)
        return 3
    if 99 in positions:
        move(South)
        return 99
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
    if 19 in positions:
        move(North)
        move(North)
        return 19
    if 83 in positions:
        move(South)
        move(South)
        return 83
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
    if 1 in positions:
        move(West)
        move(West)
        move(North)
        return 1
    if 97 in positions:
        move(West)
        move(West)
        move(South)
        return 97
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
    if 35 in positions:
        move(North)
        move(North)
        move(North)
        return 35
    if 67 in positions:
        move(South)
        move(South)
        move(South)
        return 67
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
    if 5 in positions:
        move(East)
        move(East)
        move(North)
        return 5
    if 101 in positions:
        move(East)
        move(East)
        move(South)
        return 101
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
    if 3 in positions:
        if ready[3] <= now:
            move(North)
            return 3
    if 99 in positions:
        if ready[99] <= now:
            move(South)
            return 99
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
    if 19 in positions:
        if ready[19] <= now:
            move(North)
            move(North)
            return 19
    if 83 in positions:
        if ready[83] <= now:
            move(South)
            move(South)
            return 83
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
    if 1 in positions:
        if ready[1] <= now:
            move(West)
            move(West)
            move(North)
            return 1
    if 97 in positions:
        if ready[97] <= now:
            move(West)
            move(West)
            move(South)
            return 97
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
    if 35 in positions:
        if ready[35] <= now:
            move(North)
            move(North)
            move(North)
            return 35
    if 67 in positions:
        if ready[67] <= now:
            move(South)
            move(South)
            move(South)
            return 67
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
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(East)
            move(North)
            return 5
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(East)
            move(South)
            return 101
    if 118 in positions:
        if ready[118] <= now:
            move(East)
            move(East)
            move(East)
            return 118
    return -1

def rp_115(free):
    if free[114]:
        move(West)
        return 114
    if free[3]:
        move(North)
        return 3
    if free[99]:
        move(South)
        return 99
    if free[116]:
        move(East)
        return 116
    if free[113]:
        move(West)
        move(West)
        return 113
    if free[2]:
        move(West)
        move(North)
        return 2
    if free[98]:
        move(West)
        move(South)
        return 98
    if free[19]:
        move(North)
        move(North)
        return 19
    if free[83]:
        move(South)
        move(South)
        return 83
    if free[4]:
        move(East)
        move(North)
        return 4
    if free[100]:
        move(East)
        move(South)
        return 100
    if free[117]:
        move(East)
        move(East)
        return 117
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
    if 3 in positions:
        move(West)
        move(North)
        return 3
    if 99 in positions:
        move(West)
        move(South)
        return 99
    if 20 in positions:
        move(North)
        move(North)
        return 20
    if 84 in positions:
        move(South)
        move(South)
        return 84
    if 5 in positions:
        move(East)
        move(North)
        return 5
    if 101 in positions:
        move(East)
        move(South)
        return 101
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
    if 19 in positions:
        move(West)
        move(North)
        move(North)
        return 19
    if 83 in positions:
        move(West)
        move(South)
        move(South)
        return 83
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
    if 21 in positions:
        move(East)
        move(North)
        move(North)
        return 21
    if 85 in positions:
        move(East)
        move(South)
        move(South)
        return 85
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
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(North)
            return 3
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(South)
            return 99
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
    if 5 in positions:
        if ready[5] <= now:
            move(East)
            move(North)
            return 5
    if 101 in positions:
        if ready[101] <= now:
            move(East)
            move(South)
            return 101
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
    if 19 in positions:
        if ready[19] <= now:
            move(West)
            move(North)
            move(North)
            return 19
    if 83 in positions:
        if ready[83] <= now:
            move(West)
            move(South)
            move(South)
            return 83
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
    if 21 in positions:
        if ready[21] <= now:
            move(East)
            move(North)
            move(North)
            return 21
    if 85 in positions:
        if ready[85] <= now:
            move(East)
            move(South)
            move(South)
            return 85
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

def rp_116(free):
    if free[115]:
        move(West)
        return 115
    if free[4]:
        move(North)
        return 4
    if free[100]:
        move(South)
        return 100
    if free[117]:
        move(East)
        return 117
    if free[114]:
        move(West)
        move(West)
        return 114
    if free[3]:
        move(West)
        move(North)
        return 3
    if free[99]:
        move(West)
        move(South)
        return 99
    if free[20]:
        move(North)
        move(North)
        return 20
    if free[84]:
        move(South)
        move(South)
        return 84
    if free[5]:
        move(East)
        move(North)
        return 5
    if free[101]:
        move(East)
        move(South)
        return 101
    if free[118]:
        move(East)
        move(East)
        return 118
    return -1

def gn_117(positions):
    if 116 in positions:
        move(West)
        return 116
    if 5 in positions:
        move(North)
        return 5
    if 101 in positions:
        move(South)
        return 101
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
    if 21 in positions:
        move(North)
        move(North)
        return 21
    if 85 in positions:
        move(South)
        move(South)
        return 85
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
    if 3 in positions:
        move(West)
        move(West)
        move(North)
        return 3
    if 99 in positions:
        move(West)
        move(West)
        move(South)
        return 99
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
    if 37 in positions:
        move(North)
        move(North)
        move(North)
        return 37
    if 69 in positions:
        move(South)
        move(South)
        move(South)
        return 69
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
    if 7 in positions:
        move(East)
        move(East)
        move(North)
        return 7
    if 103 in positions:
        move(East)
        move(East)
        move(South)
        return 103
    return -1

def gnr_117(positions, ready, now):
    if 116 in positions:
        if ready[116] <= now:
            move(West)
            return 116
    if 5 in positions:
        if ready[5] <= now:
            move(North)
            return 5
    if 101 in positions:
        if ready[101] <= now:
            move(South)
            return 101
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
    if 21 in positions:
        if ready[21] <= now:
            move(North)
            move(North)
            return 21
    if 85 in positions:
        if ready[85] <= now:
            move(South)
            move(South)
            return 85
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
    if 3 in positions:
        if ready[3] <= now:
            move(West)
            move(West)
            move(North)
            return 3
    if 99 in positions:
        if ready[99] <= now:
            move(West)
            move(West)
            move(South)
            return 99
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
    if 37 in positions:
        if ready[37] <= now:
            move(North)
            move(North)
            move(North)
            return 37
    if 69 in positions:
        if ready[69] <= now:
            move(South)
            move(South)
            move(South)
            return 69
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
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(East)
            move(North)
            return 7
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(East)
            move(South)
            return 103
    return -1

def rp_117(free):
    if free[116]:
        move(West)
        return 116
    if free[5]:
        move(North)
        return 5
    if free[101]:
        move(South)
        return 101
    if free[118]:
        move(East)
        return 118
    if free[115]:
        move(West)
        move(West)
        return 115
    if free[4]:
        move(West)
        move(North)
        return 4
    if free[100]:
        move(West)
        move(South)
        return 100
    if free[21]:
        move(North)
        move(North)
        return 21
    if free[85]:
        move(South)
        move(South)
        return 85
    if free[6]:
        move(East)
        move(North)
        return 6
    if free[102]:
        move(East)
        move(South)
        return 102
    if free[119]:
        move(East)
        move(East)
        return 119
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
    if 5 in positions:
        move(West)
        move(North)
        return 5
    if 101 in positions:
        move(West)
        move(South)
        return 101
    if 22 in positions:
        move(North)
        move(North)
        return 22
    if 86 in positions:
        move(South)
        move(South)
        return 86
    if 7 in positions:
        move(East)
        move(North)
        return 7
    if 103 in positions:
        move(East)
        move(South)
        return 103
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
    if 21 in positions:
        move(West)
        move(North)
        move(North)
        return 21
    if 85 in positions:
        move(West)
        move(South)
        move(South)
        return 85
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
    if 23 in positions:
        move(East)
        move(North)
        move(North)
        return 23
    if 87 in positions:
        move(East)
        move(South)
        move(South)
        return 87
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
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(North)
            return 5
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(South)
            return 101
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
    if 7 in positions:
        if ready[7] <= now:
            move(East)
            move(North)
            return 7
    if 103 in positions:
        if ready[103] <= now:
            move(East)
            move(South)
            return 103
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
    if 21 in positions:
        if ready[21] <= now:
            move(West)
            move(North)
            move(North)
            return 21
    if 85 in positions:
        if ready[85] <= now:
            move(West)
            move(South)
            move(South)
            return 85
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
    if 23 in positions:
        if ready[23] <= now:
            move(East)
            move(North)
            move(North)
            return 23
    if 87 in positions:
        if ready[87] <= now:
            move(East)
            move(South)
            move(South)
            return 87
    return -1

def rp_118(free):
    if free[117]:
        move(West)
        return 117
    if free[6]:
        move(North)
        return 6
    if free[102]:
        move(South)
        return 102
    if free[119]:
        move(East)
        return 119
    if free[112]:
        move(East)
        move(East)
        return 112
    if free[116]:
        move(West)
        move(West)
        return 116
    if free[5]:
        move(West)
        move(North)
        return 5
    if free[101]:
        move(West)
        move(South)
        return 101
    if free[22]:
        move(North)
        move(North)
        return 22
    if free[86]:
        move(South)
        move(South)
        return 86
    if free[7]:
        move(East)
        move(North)
        return 7
    if free[103]:
        move(East)
        move(South)
        return 103
    return -1

def gn_119(positions):
    if 112 in positions:
        move(East)
        return 112
    if 118 in positions:
        move(West)
        return 118
    if 7 in positions:
        move(North)
        return 7
    if 103 in positions:
        move(South)
        return 103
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
    if 23 in positions:
        move(North)
        move(North)
        return 23
    if 87 in positions:
        move(South)
        move(South)
        return 87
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
    if 1 in positions:
        move(East)
        move(East)
        move(North)
        return 1
    if 97 in positions:
        move(East)
        move(East)
        move(South)
        return 97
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
    if 5 in positions:
        move(West)
        move(West)
        move(North)
        return 5
    if 101 in positions:
        move(West)
        move(West)
        move(South)
        return 101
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
    if 39 in positions:
        move(North)
        move(North)
        move(North)
        return 39
    if 71 in positions:
        move(South)
        move(South)
        move(South)
        return 71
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
    if 7 in positions:
        if ready[7] <= now:
            move(North)
            return 7
    if 103 in positions:
        if ready[103] <= now:
            move(South)
            return 103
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
    if 23 in positions:
        if ready[23] <= now:
            move(North)
            move(North)
            return 23
    if 87 in positions:
        if ready[87] <= now:
            move(South)
            move(South)
            return 87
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
    if 1 in positions:
        if ready[1] <= now:
            move(East)
            move(East)
            move(North)
            return 1
    if 97 in positions:
        if ready[97] <= now:
            move(East)
            move(East)
            move(South)
            return 97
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
    if 5 in positions:
        if ready[5] <= now:
            move(West)
            move(West)
            move(North)
            return 5
    if 101 in positions:
        if ready[101] <= now:
            move(West)
            move(West)
            move(South)
            return 101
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
    if 39 in positions:
        if ready[39] <= now:
            move(North)
            move(North)
            move(North)
            return 39
    if 71 in positions:
        if ready[71] <= now:
            move(South)
            move(South)
            move(South)
            return 71
    return -1

def rp_119(free):
    if free[112]:
        move(East)
        return 112
    if free[118]:
        move(West)
        return 118
    if free[7]:
        move(North)
        return 7
    if free[103]:
        move(South)
        return 103
    if free[0]:
        move(East)
        move(North)
        return 0
    if free[96]:
        move(East)
        move(South)
        return 96
    if free[113]:
        move(East)
        move(East)
        return 113
    if free[117]:
        move(West)
        move(West)
        return 117
    if free[6]:
        move(West)
        move(North)
        return 6
    if free[102]:
        move(West)
        move(South)
        return 102
    if free[23]:
        move(North)
        move(North)
        return 23
    if free[87]:
        move(South)
        move(South)
        return 87
    return -1

SUN_BOOT_SWEEP = [0, 16, 32, 48, 49, 50, 34, 18, 17, 33, 1, 2, 3, 19, 35, 51, 67, 83, 99, 115, 116, 100, 84, 68, 52, 36, 20, 4, 5, 21, 37, 53, 69, 85, 101, 117, 118, 102, 86, 70, 54, 38, 22, 6, 7, 23, 39, 55, 71, 87, 103, 119, 112, 96, 80, 64, 65, 81, 97, 113, 114, 98, 82, 66]
SUN_BOOT_DIRS = [North, North, North, East, East, South, South, West, North, South, East, East, North, North, North, North, North, North, North, East, South, South, South, South, South, South, South, East, North, North, North, North, North, North, North, East, South, South, South, South, South, South, South, East, North, North, North, North, North, North, North, East, South, South, South, East, North, North, North, East, South, South, South]

def sunflower_tables():
    route1d = (sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_8, sun_move_16, sun_move_24, sun_move_32, sun_move_40, sun_move_48, sun_move_56, sun_move_0, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_9, sun_move_17, sun_move_25, sun_move_33, sun_move_41, sun_move_49, sun_move_57, sun_move_1, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_10, sun_move_18, sun_move_26, sun_move_34, sun_move_42, sun_move_50, sun_move_58, sun_move_2, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_11, sun_move_19, sun_move_27, sun_move_35, sun_move_43, sun_move_51, sun_move_59, sun_move_3, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_12, sun_move_20, sun_move_28, sun_move_36, sun_move_44, sun_move_52, sun_move_60, sun_move_4, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_13, sun_move_21, sun_move_29, sun_move_37, sun_move_45, sun_move_53, sun_move_61, sun_move_5, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_14, sun_move_22, sun_move_30, sun_move_38, sun_move_46, sun_move_54, sun_move_62, sun_move_6, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63, sun_move_7, sun_move_15, sun_move_23, sun_move_31, sun_move_39, sun_move_47, sun_move_55, sun_move_63,)
    dist1d = (2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 0, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 5, 6, 7, 8, 7, 6, 5, 4, 5, 6, 7, 8, 7, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5, 4, 3, 3, 4, 5, 6, 5, 4, 3, 2, 3, 4, 5, 6, 5, 4, 3, 2, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2,)
    next_pos = (16, 2, 18, 4, 20, 6, 22, 0, 0, 0, 0, 0, 0, 0, 0, 0, 32, 1, 34, 3, 36, 5, 38, 7, 0, 0, 0, 0, 0, 0, 0, 0, 48, 17, 50, 19, 52, 21, 54, 23, 0, 0, 0, 0, 0, 0, 0, 0, 64, 33, 66, 35, 68, 37, 70, 39, 0, 0, 0, 0, 0, 0, 0, 0, 80, 49, 82, 51, 84, 53, 86, 55, 0, 0, 0, 0, 0, 0, 0, 0, 96, 65, 98, 67, 100, 69, 102, 71, 0, 0, 0, 0, 0, 0, 0, 0, 112, 81, 114, 83, 116, 85, 118, 87, 0, 0, 0, 0, 0, 0, 0, 0, 113, 97, 115, 99, 117, 101, 119, 103,)
    go_near = (gn_0, gn_1, gn_2, gn_3, gn_4, gn_5, gn_6, gn_7, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_16, gn_17, gn_18, gn_19, gn_20, gn_21, gn_22, gn_23, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_32, gn_33, gn_34, gn_35, gn_36, gn_37, gn_38, gn_39, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_48, gn_49, gn_50, gn_51, gn_52, gn_53, gn_54, gn_55, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_64, gn_65, gn_66, gn_67, gn_68, gn_69, gn_70, gn_71, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_80, gn_81, gn_82, gn_83, gn_84, gn_85, gn_86, gn_87, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_96, gn_97, gn_98, gn_99, gn_100, gn_101, gn_102, gn_103, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gn_112, gn_113, gn_114, gn_115, gn_116, gn_117, gn_118, gn_119,)
    go_near_ripe = (gnr_0, gnr_1, gnr_2, gnr_3, gnr_4, gnr_5, gnr_6, gnr_7, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_16, gnr_17, gnr_18, gnr_19, gnr_20, gnr_21, gnr_22, gnr_23, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_32, gnr_33, gnr_34, gnr_35, gnr_36, gnr_37, gnr_38, gnr_39, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_48, gnr_49, gnr_50, gnr_51, gnr_52, gnr_53, gnr_54, gnr_55, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_64, gnr_65, gnr_66, gnr_67, gnr_68, gnr_69, gnr_70, gnr_71, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_80, gnr_81, gnr_82, gnr_83, gnr_84, gnr_85, gnr_86, gnr_87, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_96, gnr_97, gnr_98, gnr_99, gnr_100, gnr_101, gnr_102, gnr_103, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, gnr_112, gnr_113, gnr_114, gnr_115, gnr_116, gnr_117, gnr_118, gnr_119,)
    rp_near = (rp_0, rp_1, rp_2, rp_3, rp_4, rp_5, rp_6, rp_7, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, rp_16, rp_17, rp_18, rp_19, rp_20, rp_21, rp_22, rp_23, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, rp_32, rp_33, rp_34, rp_35, rp_36, rp_37, rp_38, rp_39, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, rp_48, rp_49, rp_50, rp_51, rp_52, rp_53, rp_54, rp_55, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, rp_64, rp_65, rp_66, rp_67, rp_68, rp_69, rp_70, rp_71, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, rp_80, rp_81, rp_82, rp_83, rp_84, rp_85, rp_86, rp_87, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, rp_96, rp_97, rp_98, rp_99, rp_100, rp_101, rp_102, rp_103, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, sun_move_0, rp_112, rp_113, rp_114, rp_115, rp_116, rp_117, rp_118, rp_119,)
    return route1d, dist1d, next_pos, go_near, go_near_ripe, rp_near


if __name__ == "__main__":
    lb_sunflowers_single()
