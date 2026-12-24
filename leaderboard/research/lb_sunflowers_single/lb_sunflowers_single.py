from __builtins__ import *
# 完整轮时间：尚无该生成版本的完整实机成绩（2026-12-24 v16 Rust 自适应随机 30 轮均值 3:54.839 ± 0.771s；Rust 80 种子配对均省 -0.869s，61/80 胜；原版 C# 12 种子留出均省 -0.775s）。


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

#@sun_route_tables


if __name__ == "__main__":
    lb_sunflowers_single()
