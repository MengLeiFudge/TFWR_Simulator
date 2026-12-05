from __builtins__ import *
# 完整轮时间：4:24.175（原版 C# 游戏随机，28 轮，2026-12-05）。


def lb_sunflowers_single():
    clear()
    buckets = [[], [], [], [], [], [], [], [], [], [], [], [], [], [], [], []]
    ready = []
    for _ in range(120):
        ready.append(0)
    count = 0
    current = 0
    for cycle in range(128):
        cap = min(64, 12 + (10010 - num_items(Items.Power)) // 8)
        for column in range(8):
            direction = North
            delta = 16
            if column % 2:
                direction = South
                delta = -16
            for row in range(8):
                if get_entity_type() != Entities.Sunflower:
                    if cycle == 0:
                        till()
                    plant(Entities.Sunflower)
                    rank = measure()
                    while count >= 46 and rank == 15:
                        harvest()
                        plant(Entities.Sunflower)
                        rank = measure()
                    water = sunflower_water(rank, False)
                    ready[current] = get_time() + 7.5 / (1 + 4 * water)
                    buckets[rank].append(current)
                    count += 1
                if cycle == 0 and count >= 10 and num_items(Items.Power) == 0:
                    if sunflower_boot(current, buckets, ready):
                        count -= 1
                if count >= cap:
                    break
                if row < 7:
                    move(direction)
                    current = (current + delta) % 128
            if count >= cap:
                break
            if column < 7:
                move(East)
                if current % 16 == 7:
                    current -= 7
                else:
                    current += 1
        level = 15
        while level >= 7 and count >= 10:
            positions = buckets[level]
            if not positions:
                level -= 1
                continue
            index = 0
            if len(positions) > 1:
                index = sunflower_pick(current, positions, ready, level >= 11)
            position = positions[index]
            positions[index] = positions[-1]
            positions.pop()
            sunflower_move(current, position)
            current = position
            if not can_harvest():
                sunflower_water(15, True)
                while not can_harvest():
                    pass
            harvest()
            count -= 1
            if num_items(Items.Power) >= 10005:
                clear()
                return
            if level >= 12 and count > 32:
                remaining = level
                while remaining >= 12 and not buckets[remaining]:
                    remaining -= 1
                if remaining >= 12:
                    # 被重抽的新苗至少与场上最高瓣持平，保持奖励状态。
                    plant(Entities.Sunflower)
                    rank = measure()
                    while rank >= remaining:
                        harvest()
                        plant(Entities.Sunflower)
                        rank = measure()
                    water = sunflower_water(rank, rank == remaining - 1)
                    ready[current] = get_time() + 7.5 / (1 + 4 * water)
                    buckets[rank].append(current)
                    count += 1


def sunflower_boot(current, buckets, ready):
    level = 15
    while level > 7 and not buckets[level]:
        level -= 1
    positions = buckets[level]
    index = sunflower_pick(current, positions, ready, True)
    position = positions[index]
    if ready[position] > get_time() or SUN_DISTANCE[position - current + 119] > 3:
        return False
    sunflower_move(current, position)
    result = can_harvest()
    if result:
        harvest()
        positions[index] = positions[-1]
        positions.pop()
    sunflower_move(position, current)
    return result


def sunflower_water(rank, priority):
    threshold = 0.5
    if rank < 12:
        threshold = 0.2
    if priority:
        threshold = 0.85
    water = get_water()
    if water < threshold:
        amount = min(4 - water * 4 // 1, num_items(Items.Water) // 1)
        if amount > 0 and use_item(Items.Water, amount):
            water = min(1, water + amount * 0.25)
    return water


def sunflower_pick(current, positions, ready, prefer_mature):
    offset = 119 - current
    now = get_time()
    best = 0
    best_cost = 99
    index = 0
    for position in positions:
        cost = SUN_DISTANCE[position + offset]
        if cost < best_cost:
            if prefer_mature and ready[position] > now:
                cost += 3
            if cost < best_cost:
                if cost <= 1:
                    return index
                best = index
                best_cost = cost
        index += 1
    return best


def sunflower_move(current, position):
    for direction in SUN_PATHS[position - current + 119]:
        move(direction)


def sunflower_tables():
    distances = []
    paths = []
    for delta in range(-119, 120):
        dx = (delta + 7) % 16 - 7
        dy = (delta - dx) // 16
        route = []
        if abs(dx) >= 8 or abs(dy) >= 8:
            distances.append(99)
            paths.append(route)
            continue
        for count, positive, negative in [(dx % 8, East, West), (dy % 8, North, South)]:
            direction = positive
            if count > 4:
                count = 8 - count
                direction = negative
            for _ in range(count):
                route.append(direction)
        distances.append(len(route))
        paths.append(route)
    return distances, paths


#@wrap_paths 8 16
SUN_DISTANCE, SUN_PATHS = sunflower_tables()


if __name__ == "__main__":
    lb_sunflowers_single()
