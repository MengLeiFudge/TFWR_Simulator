from __builtins__ import *
# 完整轮时间：2:25.185（2026-12-10，官方完整 50 轮，request 610，Steam #4；原版 C# 游戏随机 50 轮均值 2:25.277）。


def lb_sunflowers():
    clear()
    sunflower_launch(0, 32, get_time())


def sunflower_launch(lo, hi, began):
    while hi - lo > 1:
        mid = (lo + hi) // 2
        spawn_drone(sunflower_launch, mid, hi, began)
        hi = mid
    sunflower_worker(lo, began)


def sunflower_worker(owner, began):
    x0 = 4 * (owner % 8)
    y0 = 8 * (owner // 8)
    sunflower_move(x0, y0)
    current = 0
    boot_b = [[], []]
    for i in range(4):
        if i:
            move(SUN_FWD[i - 1])
        current = i
        till()
        plant(Entities.Sunflower)
        v = measure()
        if v >= 14:
            boot_b[v - 14].append(i)
            pool = max(0, num_items(Items.Water) - 16) // 1
            amt = min(2, pool)
            if amt > 0:
                use_item(Items.Water, amt)
    for i in range(4, 16):
        move(SUN_FWD[i - 1])
        current = i
        till()
    t_boot = began + 4.3
    for r in range(1, -1, -1):
        pts = boot_b[r]
        if pts:
            current = sunflower_local(pts[0], current)
            sunflower_wait(t_boot)
            for p in pts:
                current = sunflower_local(p, current)
                if can_harvest():
                    harvest()
        t_boot += 0.30
    current = sunflower_local(0, current)
    sunflower_wait(t_boot)
    began = t_boot
    next_sowing = 6.2
    for cycle in range(128):
        sowing = next_sowing
        growth = max(0.4, 0.4 + 1.35 * 0.78 ** (cycle - 1))
        maturity = 1.4 + 1.6 * 0.78 ** cycle
        extra = 0
        if cycle == 0:
            growth = 3.2
            extra = 0.7
        sow_end = began + sowing
        harvest_start = sow_end + growth
        buckets = [[], [], [], [], [], [], []]
        work = [0, 0, 0, 0, 0, 0, 0]
        last = [0, 0, 0, 0, 0, 0, 0]
        first = 0
        stride = 1
        steps = SUN_FWD
        if current >= 16:
            first = 31
            stride = -1
            steps = SUN_BWD
        current = sunflower_local(first, current)
        for offset in range(32):
            index = first + offset * stride
            if offset:
                move(steps[offset - 1])
            current = index
            if cycle == 0:
                if get_ground_type() != Grounds.Soil:
                    till()
            if get_entity_type() != None:
                harvest()
            cutoff = sow_end - (31 - offset) * 0.083
            plant(Entities.Sunflower)
            value = measure()
            phase = harvest_start
            while True:
                invalid = value < 9
                if not invalid:
                    rank = value - 9
                    phase = harvest_start + (15 - value) * 0.65
                    if value < 15:
                        phase += extra
                    if buckets[rank]:
                        added = SUN_DISTS[last[rank]][index] * 200 + 215
                    else:
                        added = 215
                    invalid = phase - get_time() < maturity or len(buckets[rank]) >= 8 or (buckets[rank] and work[rank] + added > 3650)
                if not invalid:
                    break
                if get_time() >= cutoff:
                    if value >= 9 and get_time() < harvest_start - 0.3:
                        harvest()
                        value = 0
                    break
                harvest()
                plant(Entities.Sunflower)
                value = measure()
            if value >= 9:
                rank = value - 9
                if buckets[rank]:
                    work[rank] += SUN_DISTS[last[rank]][index] * 200 + 215
                else:
                    work[rank] = 215
                buckets[rank].append(index)
                last[rank] = index
                left = phase - get_time()
                if left < 7.0:
                    w = get_water()
                    wanted = 7.0 / max(left, 0.05) - 1 - 4 * w
                    if wanted > 0.01:
                        amt = wanted // 1
                        if amt < wanted:
                            amt += 1
                        cap_w = (1 - w) * 4
                        max_w = cap_w // 1
                        if max_w < cap_w:
                            max_w += 1
                        amt = min(4, amt, max_w, max(0, num_items(Items.Water) - 24) // 1)
                        if amt > 0:
                            use_item(Items.Water, amt)
        stage_end = harvest_start
        finish = cycle >= 10 and num_items(Items.Power) >= 91000
        for value in range(15, 8, -1):
            duration = 0.65
            if cycle == 0 and value == 15:
                duration = 1.35
            stage_end += duration
            positions = buckets[value - 9]
            if positions:
                row_d = SUN_DISTS[current]
                if row_d[positions[0]] > row_d[positions[-1]]:
                    positions = positions[::-1]
                current = sunflower_local(positions[0], current)
                sunflower_wait(stage_end - duration)
                for position in positions:
                    current = sunflower_local(position, current)
                    harvest()
                    if finish and num_items(Items.Power) >= 100010:
                        clear()
                        return
        if current >= 16:
            current = sunflower_local(31, current)
        else:
            current = sunflower_local(0, current)
        sunflower_wait(stage_end)
        began = stage_end
        next_sowing = 3.8
        if cycle >= 10:
            frac = began % 0.2
            if frac < 0.03 or frac > 0.17:
                began = (began // 0.2 + 1) * 0.2 + 0.05
                sunflower_wait(began)
            if 100010 - num_items(Items.Power) < 3800:
                next_sowing = 2.5


def sunflower_local(target, current):
    dx = SUN_XS[target] - SUN_XS[current]
    dy = SUN_YS[target] - SUN_YS[current]
    if dx > 0:
        for _ in range(dx):
            move(East)
    elif dx < 0:
        for _ in range(-dx):
            move(West)
    if dy > 0:
        for _ in range(dy):
            move(North)
    elif dy < 0:
        for _ in range(-dy):
            move(South)
    return target


def sunflower_move(x, y):
    for target, current, positive, negative in [(x, get_pos_x(), East, West), (y, get_pos_y(), North, South)]:
        count = (target - current) % 32
        direction = positive
        if count > 16:
            count = 32 - count
            direction = negative
        for _ in range(count):
            move(direction)


def sunflower_wait(target):
    while get_time() + 1 < target:
        do_a_flip()
    while get_time() < target:
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        pass


SUN_XS = [0, 1, 2, 3, 3, 2, 1, 0, 0, 1, 2, 3, 3, 2, 1, 0, 0, 1, 2, 3, 3, 2, 1, 0, 0, 1, 2, 3, 3, 2, 1, 0]
SUN_YS = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7]
SUN_FWD = [East, East, East, North, West, West, West, North, East, East, East, North, West, West, West, North, East, East, East, North, West, West, West, North, East, East, East, North, West, West, West]
SUN_BWD = [East, East, East, South, West, West, West, South, East, East, East, South, West, West, West, South, East, East, East, South, West, West, West, South, East, East, East, South, West, West, West]
SUN_DISTS = [[0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 7, 8, 9, 10, 9, 8, 7], [1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4, 5, 4, 5, 6, 7, 6, 5, 6, 7, 6, 7, 8, 9, 8, 7, 8], [2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 5, 6, 5, 6, 7, 8, 7, 6, 7, 8, 7, 8, 9], [3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 6, 7, 8, 9, 8, 7, 6, 7, 8, 9, 10], [4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 7, 8, 9], [3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4, 5, 4, 5, 6, 7, 6, 5, 6, 7, 6, 7, 8], [2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 5, 6, 5, 6, 7, 8, 7, 6, 7], [1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 6, 7, 8, 9, 8, 7, 6], [2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7, 8, 7, 6, 5], [3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4, 5, 4, 5, 6, 7, 6, 5, 6], [4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 5, 6, 5, 6, 7], [5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 6, 7, 6, 5, 4, 5, 6, 7, 8], [6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7], [5, 4, 3, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4, 5, 4, 5, 6], [4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 3, 4, 5, 6, 5, 4, 5], [3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 6, 7, 6, 5, 4], [4, 5, 6, 7, 6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5, 6, 5, 4, 3], [5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 5, 4, 3, 4], [6, 5, 4, 5, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3, 4, 3, 4, 5], [7, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 6], [8, 7, 6, 5, 4, 5, 6, 7, 6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 5], [7, 6, 5, 6, 5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4], [6, 5, 6, 7, 6, 5, 4, 5, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3, 4, 3, 2, 3], [5, 6, 7, 8, 7, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5, 4, 3, 2], [6, 7, 8, 9, 8, 7, 6, 5, 4, 5, 6, 7, 6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1], [7, 6, 7, 8, 7, 6, 5, 6, 5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2], [8, 7, 6, 7, 6, 5, 6, 7, 6, 5, 4, 5, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1, 2, 1, 2, 3], [9, 8, 7, 6, 5, 6, 7, 8, 7, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4], [10, 9, 8, 7, 6, 7, 8, 9, 8, 7, 6, 5, 4, 5, 6, 7, 6, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 1, 0, 1, 2, 3], [9, 8, 7, 8, 7, 6, 7, 8, 7, 6, 5, 6, 5, 4, 5, 6, 5, 4, 3, 4, 3, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1, 2], [8, 7, 8, 9, 8, 7, 6, 7, 6, 5, 6, 7, 6, 5, 4, 5, 4, 3, 4, 5, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 0, 1], [7, 8, 9, 10, 9, 8, 7, 6, 5, 6, 7, 8, 7, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 0]]


if __name__ == "__main__":
    lb_sunflowers()
