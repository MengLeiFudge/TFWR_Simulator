from __builtins__ import *
# 完整轮时间：本地游戏随机 12 轮均值 27:02.921（12/12 达标，95% 自适应区间半宽 18.459 秒）。
# 恐龙路径 Copyright (c) [2026] [lywlucas]，MIT 见 lywlucas_LICENSE.txt。小迷宫沿用 zzlg-git 的合法独立收取实现。


def lb_fastest_reset():
    # 注释是参考路线的游戏时间。只按库存实付，同秒采购按清单次序。
    route = [
        (Unlocks.Expand, 1),  # 0:16
        (Unlocks.Plant, 1),  # 0:42
        (Unlocks.Speed, 1),  # 1:06
        (Unlocks.Speed, 2),  # 1:20
        (Unlocks.Expand, 2),  # 1:46
        (Unlocks.Carrots, 1),  # 2:21
        (Unlocks.Trees, 1),  # 3:42
        (Unlocks.Watering, 1),  # 4:00
        (Unlocks.Speed, 3),  # 4:55
        (Unlocks.Grass, 2),  # 5:04
        (Unlocks.Trees, 2),  # 5:15
        (Unlocks.Grass, 3),  # 5:45
        (Unlocks.Trees, 3),  # 5:59
        (Unlocks.Expand, 3),  # 6:03
        (Unlocks.Carrots, 2),  # 6:16
        (Unlocks.Carrots, 3),  # 6:57
        (Unlocks.Watering, 2),  # 7:04
        (Unlocks.Speed, 4),  # 7:51
        (Unlocks.Watering, 3),  # 7:51
        (Unlocks.Fertilizer, 1),  # 7:51
        (Unlocks.Expand, 4),  # 7:57
        (Unlocks.Sunflowers, 1),  # 8:59
        (Unlocks.Watering, 4),  # 9:29
        (Unlocks.Grass, 4),  # 9:59
        (Unlocks.Speed, 5),  # 10:08
        (Unlocks.Mazes, 1),  # 10:18
        (Unlocks.Megafarm, 1),  # 10:48
        (Unlocks.Pumpkins, 1),  # 11:05
        (Unlocks.Expand, 5),  # 11:32
        (Unlocks.Carrots, 4),  # 11:53
        (Unlocks.Pumpkins, 2),  # 11:53
        (Unlocks.Megafarm, 2),  # 12:48
        (Unlocks.Polyculture, 1),  # 13:19
        (Unlocks.Pumpkins, 3),  # 13:34
        (Unlocks.Fertilizer, 2),  # 13:34
        (Unlocks.Trees, 4),  # 13:38
        (Unlocks.Watering, 5),  # 13:43
        (Unlocks.Cactus, 1),  # 14:01
        (Unlocks.Expand, 6),  # 14:35
        (Unlocks.Mazes, 2),  # 14:47
        (Unlocks.Dinosaurs, 1),  # 14:47
        (Unlocks.Polyculture, 2),  # 15:22
        (Unlocks.Megafarm, 3),  # 16:03
        (Unlocks.Carrots, 5),  # 16:26
        (Unlocks.Watering, 6),  # 16:36
        (Unlocks.Pumpkins, 4),  # 16:36
        (Unlocks.Pumpkins, 5),  # 16:52
        (Unlocks.Expand, 7),  # 17:23
        (Unlocks.Fertilizer, 3),  # 17:23
        (Unlocks.Cactus, 2),  # 17:32
        (Unlocks.Mazes, 3),  # 17:42
        (Unlocks.Megafarm, 4),  # 18:23
        (Unlocks.Cactus, 3),  # 19:07
        (Unlocks.Mazes, 4),  # 19:23
        (Unlocks.Dinosaurs, 2),  # 19:23
        (Unlocks.Dinosaurs, 3),  # 19:27
        (Unlocks.Dinosaurs, 4),  # 19:44
        (Unlocks.Dinosaurs, 5),  # 20:47
        (Unlocks.Fertilizer, 4),  # 20:47
        (Unlocks.Leaderboard, 1),  # 24:49
    ]
    for index in range(len(route)):
        tech, level = route[index]
        if num_unlocked(tech) != level - 1:
            quick_print("wrong_level", index, tech, num_unlocked(tech))
            return
        cost = get_cost(tech)
        if not pay_materials(cost, tech, level, index) or not unlock(tech):
            quick_print("unpaid", index, tech, level, get_time(), cost, num_items(Items.Hay), num_items(Items.Wood), num_items(Items.Carrot))
            return
        quick_print("paid", index, tech, num_unlocked(tech), get_time(), num_items(Items.Hay), num_items(Items.Wood), num_items(Items.Carrot), num_items(Items.Pumpkin), num_items(Items.Weird_Substance), num_items(Items.Gold), num_items(Items.Cactus), num_items(Items.Bone), num_items(Items.Power))
        if tech == Unlocks.Sunflowers and not ensure_power(100):
            return


def pay_materials(cost, tech, level, i):
    # 8×8 现有南瓜田同时供应相邻两笔采购及 12×12 第一田的仙人掌种子。
    if tech == Unlocks.Cactus and level == 1:
        if not ensure_power(260) or not pumpkin_stock(get_cost(Unlocks.Cactus)[Items.Pumpkin] + get_cost(Unlocks.Expand)[Items.Pumpkin] + 288):
            return False
    # Carrots5 前的采购准备。
    if tech == Unlocks.Carrots and level == 5:
        # 八机一次备齐胡萝卜 5、浇水 6 和两级肥料要付的木材。下次筹金的异物来自仙人掌。
        timber = get_cost(Unlocks.Carrots)[Items.Wood] + get_cost(Unlocks.Watering)[Items.Wood] + 63000
        if not stock_anchors({Items.Wood: timber}):
            return False
    # 这两笔相邻订单共用一趟筹集。终点也会独立检查开宫材料。
    if tech == Unlocks.Fertilizer and level == 4:
        if not stock_anchors({Items.Wood: get_cost(Unlocks.Fertilizer)[Items.Wood], Items.Weird_Substance: FINAL_MAZE_WEIRD}):
            return False
    if affordable(cost):
        return True
    if i < 5:
        return starter(cost, i)
    if Items.Gold in cost and num_items(Items.Gold) < cost[Items.Gold]:
        size = get_world_size()
        n = size
        if max_drones() > 1:
            n = size // 2
        if max_drones() >= 8:
            n = 4
            if max_drones() == 8 and size == 16:
                n = 5
        if tech == Unlocks.Leaderboard and num_items(Items.Power) < 1740:
            if not parallel_solar_reserve(size, 1740):
                return False
        power = 80 * max_drones()
        if tech == Unlocks.Megafarm and level == 4:
            power = 160
        if not ensure_power(power):
            return False
        if tech == Unlocks.Leaderboard and size == 16 and max_drones() == 16 and num_unlocked(Unlocks.Mazes) == 4:
            if num_items(Items.Weird_Substance) < FINAL_MAZE_WEIRD and not stock_anchors({Items.Weird_Substance: FINAL_MAZE_WEIRD}):
                return False
            if not pipeline_gold(cost[Items.Gold]):
                clear()
                if not small_maze_gold(cost[Items.Gold], n):
                    return False
        elif not small_maze_gold(cost[Items.Gold], n):
            return False
    if Items.Bone in cost and not bones_stock(cost[Items.Bone]):
        return False
    if Items.Cactus in cost and not cactus_stock(cost[Items.Cactus]):
        return False
    if Items.Pumpkin in cost and not pumpkin_stock(cost[Items.Pumpkin]):
        return False
    if affordable(cost):
        return True
    basic_cost = {}
    for item in cost:
        if item in [Items.Wood, Items.Hay, Items.Carrot, Items.Weird_Substance]:
            basic_cost[item] = cost[item]
    if num_unlocked(Unlocks.Polyculture) > 0:
        return stock_anchors(basic_cost)
    return mixed_stock(basic_cost, i)


def starter(cost, i):
    while not affordable(cost) and get_time() < 300:
        if i < 2:
            if can_harvest():
                harvest()
        else:
            y = get_pos_y()
            if y == 0:
                until = get_time() + 1.5
                while get_time() < until and not affordable(cost):
                    if can_harvest():
                        harvest()
            elif not tend(Entities.Bush, False, False):
                return False
            if not affordable(cost):
                move(North)
    return affordable(cost)


def tend(crop, water, infect):
    kind = get_entity_type()
    if kind != None and can_harvest():
        if kind == Entities.Tree and infect:
            if num_items(Items.Fertilizer) > 0:
                use_item(Items.Fertilizer)
            elif num_items(Items.Weird_Substance) > 0:
                use_item(Items.Weird_Substance)
        if not harvest():
            return False
        kind = None
    if kind == None or kind == Entities.Grass:
        if crop == Entities.Carrot:
            cc = get_cost(Entities.Carrot)
            w_cnt = max_drones()
            if num_items(Items.Hay) < cc[Items.Hay] * w_cnt or num_items(Items.Wood) < cc[Items.Wood] * w_cnt:
                crop = Entities.Grass
        if crop == Entities.Carrot and get_ground_type() != Grounds.Soil:
            till()
        if crop == Entities.Grass:
            if get_ground_type() != Grounds.Grassland:
                till()
        elif not plant(crop):
            if crop != Entities.Carrot:
                return False
            if get_ground_type() == Grounds.Soil:
                till()
    if water and get_water() < 0.45 and num_items(Items.Water) >= max_drones():
        use_item(Items.Water)
    return True


def mixed_stock(cost, stage):
    if affordable(cost):
        return True
    workers = max_drones()
    deadline = min(6800, get_time() + 550)
    handles = []
    for w in range(1, workers):
        job = spawn_drone(mixed_worker, w, workers, cost, stage, deadline)
        if job == None:
            break
        handles.append(job)
    ok = len(handles) == workers - 1 and mixed_worker(0, workers, cost, stage, deadline)
    for job in handles:
        if not wait_for(job):
            ok = False
    return ok and affordable(cost)


def mixed_worker(w, workers, cost, stage, deadline):
    size = get_world_size()
    if workers==1 and size in (4,6) and stage in range(14,22):
        return orchard_lane(cost,stage,deadline)
    if size == 3:
        return nursery(cost, stage, deadline)
    tree = Entities.Tree
    wet = num_unlocked(Unlocks.Watering) > 0
    infect_at = 0
    if num_unlocked(Unlocks.Fertilizer) > 0:
        if stage >= 19 and stage < 27:
            infect_at = 1384
        if size == 8 and workers == 2:
            infect_at = 2064
        if Items.Weird_Substance in cost:
            infect_at = max(infect_at, cost[Items.Weird_Substance])
    start = w * size // workers
    end = (w + 1) * size // workers
    c_wood = get_cost(Entities.Carrot)[Items.Wood]
    go(start, 0)
    while get_time() < deadline:
        for x in range(start, end):
            for y in range(size):
                if affordable(cost):
                    return True
                crop = Entities.Grass
                if (x + y) % 2 == 1:
                    crop = tree
                elif x % 3 != 0 or (Items.Carrot in cost and num_items(Items.Hay) >= 35):
                    crop = Entities.Carrot
                want_weird = num_items(Items.Weird_Substance) < infect_at
                if crop == tree and Items.Wood not in cost and not want_weird and num_items(Items.Wood) >= c_wood * size * 2 and get_entity_type() == tree:
                    move(North)
                    continue
                if not tend(crop, wet and crop != Entities.Grass, want_weird):
                    return False
                move(North)
            if x + 1 == end:
                go(start, 0)
            else:
                move(East)
    return affordable(cost)


def nursery(cost, stage, deadline):
    # 3×3 环面用九步闭环。(0,0) 专产草，另外八格在同一圈供木和胡萝卜，库存足时让成熟支撑留在田里。
    points = [
        (0, 0, North), (0, 1, North), (0, 2, East),
        (1, 2, North), (1, 0, North), (1, 1, East),
        (2, 1, North), (2, 2, North), (2, 0, East),
    ]
    go(0, 0)
    wood = Entities.Bush
    if num_unlocked(Unlocks.Trees) > 0:
        wood = Entities.Tree
    wet = num_unlocked(Unlocks.Watering) > 0
    carrots = num_unlocked(Unlocks.Carrots) > 0
    while get_time() < deadline:
        for x, y, direction in points:
            if affordable(cost):
                return True
            if x == 0 and y == 0:
                if not tend(Entities.Grass, False, False):
                    return False
                if wet and get_water() < 0.84 and num_items(Items.Water) > 0 and (stage != 11 or num_items(Items.Water) > 3):
                    use_item(Items.Water, min(3, num_items(Items.Water)))  # ty: ignore[invalid-argument-type]  水箱库存按整箱增减。
                span = 0
                if carrots and num_items(Items.Hay) < 20:
                    span = 2
                # 浇水1到树3要兼付大额草、木，两次回访间保留树和胡萝卜。
                if stage >= 7 and stage <= 12:
                    span = 3
                    if Items.Hay in cost:
                        span = 6
                    if stage == 11:
                        span = 1.5
                end = get_time() + span
                while get_time() < end and not affordable(cost):
                    if can_harvest():
                        harvest()
            else:
                crop = wood
                if carrots and wood == Entities.Bush:
                    if x == 1 or (x == 0 and y == 1):
                        crop = Entities.Carrot
                elif carrots:
                    if y == (x + 1) % 3:
                        crop = Entities.Tree
                    elif (x == 0 and y == 2) or (x == 2 and y == 2):
                        crop = Entities.Bush
                    else:
                        crop = Entities.Carrot
                if crop == Entities.Bush and wood == Entities.Tree and get_entity_type() == Entities.Bush:
                    move(direction)
                    continue
                if crop == Entities.Carrot and stage >= 7 and num_items(Items.Carrot) >= 78 and get_entity_type() == crop:
                    move(direction)
                    continue
                if not tend(crop, wet and (stage == 11 or num_items(Items.Water) > 2) and crop == wood, False):
                    return False
            move(direction)
    return affordable(cost)


def basic(cost):
    if affordable(cost):
        return True
    if num_unlocked(Unlocks.Polyculture) > 0:
        return stock_anchors(cost)
    return mixed_stock(cost, 99)


def bones_stock(target):
    if num_items(Items.Bone) >= target:
        return True
    size = get_world_size()
    if size == 12 and num_unlocked(Unlocks.Dinosaurs) == 1 and target == 10000:
        # 首蛇满十格边长收 99² 骨，第二条在四格边长收 15² 骨。按实际差额选择第二张田。
        price = get_cost(Entities.Apple)[Items.Cactus]
        if not cactus_stock(120 * price) or not ensure_power(170):
            return False
        for side in (10, 4):
            if side == 4 and target - num_items(Items.Bone) > 225:
                break
            set_world_size(side)
            clear()
            change_hat(Hats.Dinosaur_Hat)
            run_dinosaur_chase_loop(side, -1)
            change_hat(Hats.Straw_Hat)
        set_world_size(0)  # ty: ignore[invalid-argument-type]  原版以 0 解除临时边长限制，后续扩田恢复生效。
        if num_items(Items.Bone) >= target:
            return True
    maximum = size * size - 1
    factor = 2 ** (num_unlocked(Unlocks.Dinosaurs) - 1)
    while num_items(Items.Bone) < target and get_time() < 6800:
        length = 1
        while length < maximum and length * length * factor < target - num_items(Items.Bone):
            length += 1
        apple = get_cost(Entities.Apple)[Items.Cactus]
        battery = 220
        if size == 16 and num_unlocked(Unlocks.Dinosaurs) == 5:
            battery = 115
        if not cactus_stock((length+2)*apple) or not ensure_power(battery):
            return False
        clear()
        floor = -1
        if length < maximum:
            floor = num_items(Items.Cactus) - (length + 1) * apple
        before = num_items(Items.Bone)
        change_hat(Hats.Dinosaur_Hat)
        run_dinosaur_chase_loop(size, floor, False)
        change_hat(Hats.Straw_Hat)
        if num_items(Items.Bone) == before:
            clear()
            change_hat(Hats.Dinosaur_Hat)
            run_dinosaur_chase_loop(size, floor, True)
            change_hat(Hats.Straw_Hat)
            if num_items(Items.Bone) == before:
                return False
    return num_items(Items.Bone) >= target


REVERSE = {East: West, West: East, North: South, South: North}
farm_size = 32
cycle_deadline = 0
main_area = None


def stock_anchors(cost, companions=True):
    # 原料订单复用现成田；所有工人回收后才允许调用方切换机制。
    if affordable(cost):
        return True
    for item in cost:
        if item not in [Items.Hay, Items.Wood, Items.Carrot, Items.Weird_Substance]:
            quick_print("persistent_failed", "unsupported", item)
            return False
    began = get_time()
    deadline = min(7000, began + 700)
    size = get_world_size()
    workers = 1
    limit = min(size, max_drones())
    while workers * 2 <= limit:
        workers *= 2
    handles = []
    passed = True
    for worker in range(1, workers):
        handle = spawn_drone(stock_worker, worker, workers, cost, deadline, companions)
        if handle == None:
            passed = False
            break
        handles.append(handle)
    if passed and not stock_worker(0, workers, cost, deadline, companions):
        passed = False
    for handle in handles:
        if not wait_for(handle):
            passed = False
    quick_print("persistent_stock", passed, began, get_time(), cost,
                num_items(Items.Hay), num_items(Items.Wood), num_items(Items.Carrot),
                num_items(Items.Weird_Substance))
    return passed and affordable(cost)

def affordable(cost):
    for item in cost:
        if num_items(item) < cost[item]:
            return False
    return True


def missing(cost, item):
    if item in cost:
        return max(0, cost[item] - num_items(item))
    return 0


def origin():
    size = get_world_size()
    for _ in range((size - get_pos_x()) % size):
        move(East)
    for _ in range((size - get_pos_y()) % size):
        move(North)


def go(x, y):
    size = get_world_size()
    dx = (x - get_pos_x()) % size
    dy = (y - get_pos_y()) % size
    if dx > size // 2:
        for _ in range(size - dx):
            move(West)
    else:
        for _ in range(dx):
            move(East)
    if dy > size // 2:
        for _ in range(size - dy):
            move(South)
    else:
        for _ in range(dy):
            move(North)


def pumpkin_stock(target):
    if num_items(Items.Pumpkin) < target:
        size = get_world_size()
        gain = size * size * min(6, size) * 2 ** (num_unlocked(Unlocks.Pumpkins) - 1)
        fields = (target - num_items(Items.Pumpkin) + gain - 1) // gain
        seeds = (fields * size * size * 3 + 1) // 2
        price = get_cost(Entities.Pumpkin)[Items.Carrot]
        if not basic({Items.Carrot: seeds * price}):
            return False
    if max_drones() > 1:
        return parallel_pumpkin_stock(target)
    size = get_world_size()
    while num_items(Items.Pumpkin) < target:
        if get_time() > 7000:
            return False
        # 预备一田和额外一田重补料，每株仍逐次核价。
        cost = get_cost(Entities.Pumpkin)
        if not basic({Items.Carrot: cost[Items.Carrot] * size * size * 2}):
            return False
        origin()
        if not pumpkin_strip(0, 1, size, -1):
            return False
        before = num_items(Items.Pumpkin)
        harvest()
        quick_print("directed_pumpkin", get_time(), num_items(Items.Pumpkin) - before)
    return True


def pumpkin_strip(worker, workers, size, start_stock):
    # 相邻矩形只归一台机，坏苗复查不横穿其他区。所有区域汇合后仍一次收整田。
    columns = 1
    while columns * columns < workers:
        columns *= 2
    rows = workers // columns
    x0, x1 = (worker % columns) * size // columns, (worker % columns + 1) * size // columns
    y0, y1 = (worker // columns) * size // rows, (worker // columns + 1) * size // rows
    pending = []
    for y in range(y0, y1):
        xs = range(x0, x1)
        if (y - y0) % 2:
            xs = range(x1 - 1, x0 - 1, -1)
        for x in xs:
            pending.append((x, y))
    first = True
    deadline = get_time() + 120
    while pending and get_time() < deadline:
        retry = []
        for x, y in pending:
            if start_stock >= 0 and num_items(Items.Pumpkin) > start_stock:
                return True
            go(x, y)
            crop = get_entity_type()
            if crop != Entities.Pumpkin:
                if crop != None and crop != Entities.Grass and crop != Entities.Dead_Pumpkin:
                    harvest()
                if get_ground_type() != Grounds.Soil:
                    till()
                if not plant(Entities.Pumpkin):
                    return False
                if get_water() < 0.45:
                    if num_items(Items.Water) >= 2 * workers:
                        use_item(Items.Water, 2)
                    elif num_items(Items.Water) >= workers:
                        use_item(Items.Water)
                if not first and len(pending) <= 3 and num_items(Items.Fertilizer) > 1:
                    use_item(Items.Fertilizer)
            if not can_harvest():
                retry.append((x, y))
        pending = retry
        first = False
    return not pending


def parallel_pumpkin_stock(target):
    # 同一块田的连续批次由同一组工人种到交货，主机在田角检查大南瓜是否已经连到对角。
    size = get_world_size()
    workers = min(size, max_drones())
    price = get_cost(Entities.Pumpkin)[Items.Carrot]
    gain = size * size * min(size, 6) * 2 ** (num_unlocked(Unlocks.Pumpkins) - 1)
    fee = size * size * price * 3 // 2

    def harvest_full_pumpkin(before, expected):
        weird = num_items(Items.Weird_Substance)
        if not harvest():
            return False
        return num_items(Items.Pumpkin) - before + num_items(Items.Weird_Substance) - weird == expected

    def pumpkin_batch_worker(w, count):
        for batch in range(count):
            initial = num_items(Items.Pumpkin)
            if not pumpkin_strip(w, workers, size, initial):
                return False
            if batch + 1 == count:
                # 最后一批由主机在所有分区退出后收割，给下一项生产交付空田。
                return True
            deadline = get_time() + 30
            if w == 0:
                go(0, size - 1)
                while get_time() < deadline:
                    key = measure(North)
                    if key != None and measure(West) == key and can_harvest():
                        if not harvest_full_pumpkin(initial, gain):
                            return False
                        break
            while num_items(Items.Pumpkin) == initial and get_time() < deadline:
                pass
            if num_items(Items.Pumpkin) == initial:
                quick_print('pumpkin_timeout', w, get_time())
                return False
        return True

    while num_items(Items.Pumpkin) < target:
        if not basic({Items.Carrot: fee}):
            return False
        count = min((target - num_items(Items.Pumpkin) + gain - 1) // gain, num_items(Items.Carrot) // fee)
        jobs = []
        for w in range(1, workers):
            h = spawn_drone(pumpkin_batch_worker, w, count)
            if h == None:
                break
            jobs.append(h)
        ok = len(jobs) == workers - 1 and pumpkin_batch_worker(0, count)
        for h in jobs:
            if not wait_for(h):
                ok = False
        if not ok:
            return False
        if not harvest_full_pumpkin(num_items(Items.Pumpkin), gain):
            return False
    return True


def solar_reserve():
    size = get_world_size()
    if max_drones() == 1 and size == 6:
        if not orchard_lane({Items.Carrot: size * size}, 21, get_time() + 60):
            return False
    elif not basic({Items.Carrot: size * size}):
        return False
    if max_drones() > 1:
        return parallel_solar_reserve(size)
    origin()
    buckets = {}
    for petals in range(7, 16):
        buckets[petals] = []
    for x in range(size):
        for y in range(size):
            if get_entity_type() != None:
                harvest()
            if get_ground_type() != Grounds.Soil:
                till()
            if not plant(Entities.Sunflower):
                return False
            buckets[measure()].append((x, y))  # ty: ignore[invalid-argument-type]  播种成功后的向日葵返回整数瓣数。
            move(North)
        move(East)
    remaining = size * size
    rolls = 0
    for petals in range(15, 6, -1):
        for x, y in buckets[petals]:
            go(x, y)
            while not can_harvest():
                if get_time() > 7000:
                    return False
                if get_water() < 0.5 and num_items(Items.Water) >= max_drones():
                    use_item(Items.Water)
            harvest()
            remaining -= 1
            # 仅用现有种子少量滚动补低瓣；不抬高未收花的最大瓣数。
            if remaining >= 10 and petals > 7 and rolls < size:
                for _ in range(16):
                    if num_items(Items.Carrot) < 1 or not plant(Entities.Sunflower):
                        break
                    next_petals = measure()
                    if next_petals < petals:  # ty: ignore[unsupported-operator]  已种向日葵，measure只返回整数花瓣数。
                        buckets[next_petals].append((x, y))  # ty: ignore[invalid-argument-type]
                        remaining += 1
                        rolls += 1
                        break
                    harvest()
    clear()
    quick_print("directed_solar", get_time(), num_items(Items.Power))
    return True


def solar_plant_strip(worker, workers, size, deadline, width):
    buckets = {}
    for petals in range(7, 16):
        buckets[petals] = []
    first = worker * size // workers
    last = (worker + 1) * size // workers
    for y in range(first, last):
        for x in range(width):
            if get_time() > deadline:
                return None
            go(x, y)
            if get_entity_type() != None:
                harvest()
            if get_ground_type() != Grounds.Soil:
                till()
            if x == 0 and y == first and workers >= 4:
                continue
            if not plant(Entities.Sunflower):
                return None
            buckets[measure()].append((x, y))  # ty: ignore[invalid-argument-type]  播种成功后的向日葵返回整数瓣数。
    return buckets


def solar_harvest_rank(points, deadline):
    for x, y in points:
        if get_time() > deadline:
            return False
        go(x, y)
        while not can_harvest():
            if get_time() > deadline:
                return False
            if get_water() < 0.5 and num_items(Items.Water) >= max_drones():
                use_item(Items.Water)
        if not harvest():
            return False
    return True


def parallel_solar_reserve(size, target=0):
    started = get_time()
    deadline = min(7000, started + 180)
    workers = min(size, max_drones())
    handles = []
    passed = True
    batches = []
    width = size
    if target > 0 and workers == size:
        width = min(size, max(2, (target-num_items(Items.Power)+184+8*size-1)//(8*size)+1))
    for worker in range(1, workers):
        handle = spawn_drone(solar_plant_strip, worker, workers, size, deadline, width)
        if handle == None:
            passed = False
            break
        handles.append(handle)
    if passed:
        own = solar_plant_strip(0, workers, size, deadline, width)
        if own == None:
            passed = False
        else:
            batches.append(own)
    for handle in handles:
        result = wait_for(handle)
        if result == None:
            passed = False
        else:
            batches.append(result)
    if not passed or len(batches) != workers:
        quick_print("directed_failed", "solar_plant_workers", get_time())
        return False
    if workers >= 4:
        fee = get_cost(Entities.Carrot)[Items.Wood]
        if num_items(Items.Wood) >= 9*workers*fee and num_items(Items.Hay) >= 9*workers*fee:
            lowest = 7
            if target > 0:
                count = 0
                for rank in range(15, 6, -1):
                    for buckets in batches:
                        count += len(buckets[rank])
                    if num_items(Items.Power) + 8 * count >= target + 75:
                        lowest = rank
                        break
            if not solar_wave(0,workers,batches,num_items(Items.Wood),fee,workers,lowest,deadline):
                return False
            quick_print('solar_wave',get_time()-started,num_items(Items.Power))
            return True
    for petals in range(15, 6, -1):
        # 同花瓣工人全部回收后检查库存，末段够用即停止；target=0收完整田。
        if target > 0 and num_items(Items.Power) >= target:
            break
        handles = []
        passed = True
        for worker in range(1, workers):
            if len(batches[worker][petals]) > 0:
                handle = spawn_drone(solar_harvest_rank, batches[worker][petals], deadline)
                if handle == None:
                    passed = False
                    break
                handles.append(handle)
        if passed:
            passed = solar_harvest_rank(batches[0][petals], deadline)
        for handle in handles:
            if not wait_for(handle):
                passed = False
        if not passed:
            quick_print("directed_failed", "solar_rank_workers", petals, get_time())
            return False
    quick_print("directed_parallel_solar", get_time(), workers, get_time() - started, num_items(Items.Power))
    return True


def ensure_power(target):
    attempts = 0
    while num_items(Items.Power) < target:
        if attempts >= 5 or get_time() > 7000 or not solar_reserve():
            return False
        attempts += 1
    return True


def cactus_worker_supply(start, stride, phase, deadline):
    size = get_world_size()
    for line in range(start, size, stride):
        if get_time() > deadline:
            return False
        if phase == 0:
            go(line, 0)
            for y in range(size):
                if get_ground_type() != Grounds.Soil:
                    till()
                if get_entity_type() != None and get_entity_type() != Entities.Grass:
                    harvest()
                if not affordable(get_cost(Entities.Cactus)) or not plant(Entities.Cactus):
                    return False
                # 铺田时先消除相邻逆序，复用已支付的访问。
                if y > 0 and measure(South) > measure():  # ty: ignore[unsupported-operator]  本行只比较仙人掌的整数大小。
                    if not swap(South):
                        return False
                if not move(North):
                    return False
            # 最后一株播种后至少一秒；排序与自然成熟重叠，不做空巡回。
            mature_at = get_time() + 1
            if not sort_cactus_line(North, South, deadline):
                return False
            while get_time() < mature_at:
                if get_time() > deadline:
                    return False
        else:
            go(0, line)
            if not sort_cactus_line(East, West, deadline):
                return False
    return True


def cactus_stock(target):
    global cactus_size
    size = get_world_size()
    workers = min(size, max_drones())
    def mid_chain(target):
        global chain_cells
        if not chain_cells:
            pos = 1
            chain_cells.append(pos)
            for d in chain_directions[1:]:
                pos += [1, 16, -1, -16][d]
                chain_cells.append(pos)
        length = len(chain_cells)
        grade = 2
        converted = 3 * length * grade // 2
        gross = length * length * grade
        fee = get_cost(Entities.Cactus)[Items.Pumpkin] * length
        while num_items(Items.Cactus) < target or num_items(Items.Weird_Substance) < 27000:
            if not ensure_power(120) or not pumpkin_stock(fee):
                return False
            flips = min(length // 3, (max(0, 27000 - num_items(Items.Weird_Substance)) + converted - 2) // (converted - 1))
            # 三个连续位置为一组，各中心的十字不重叠。第一趟完成播种及段内排序。
            for planting in [True, False]:
                handles = []
                for w in range(1, 8):
                    h = spawn_drone(mid_chain_strip, w, planting, flips)
                    if h == None:
                        break
                    handles.append(h)
                ok = len(handles) == 7 and mid_chain_strip(0, planting, flips)
                for h in handles:
                    if not wait_for(h):
                        ok = False
                if not ok:
                    return False
            p = chain_cells[0]
            go(p // 16, p % 16)
            cactus, weird = num_items(Items.Cactus), num_items(Items.Weird_Substance)
            if not harvest() or num_items(Items.Cactus) - cactus + num_items(Items.Weird_Substance) - weird != gross:
                return False
        return True


    def mid_chain_strip(w, planting, flips):
        length = len(chain_cells)
        s, e = chain_cuts[2 * w], chain_cuts[2 * w + 2]
        if planting:
            ready = sp_pass(chain_cells, chain_directions, 0, s, e, True, length, get_time() + 30)
            if not ready:
                return False
            while get_time() < ready:
                pass
            return True
        if not chain_join(chain_directions, 0, s, e, False, length):
            return False
        for group in range(w * flips // 8, (w + 1) * flips // 8):
            p = chain_cells[3 * group + 1]
            go(p // 16, p % 16)
            if not use_item(Items.Weird_Substance):
                return False
        return True

    while num_items(Items.Cactus) < target:
        if size == 16 and workers == 8 and num_unlocked(Unlocks.Cactus) == 2:
            return mid_chain(target)
        if workers == 16 and num_unlocked(Unlocks.Cactus) == 3:
            if not chain_harvest(target):
                # 一批只收回部分仙人掌时，库存已经能付款就清走残株交货。
                if num_items(Items.Cactus) >= target:
                    clear()
                    return True
                return False
            continue
        if not ensure_power(300):
            return False
        price = get_cost(Entities.Cactus)[Items.Pumpkin]
        if not pumpkin_stock(price * size * size):
            return False
        if workers == size:
            cactus_size = size
            before = num_items(Items.Cactus)
            dispatch_lines(0, workers, False)
            dispatch_lines(0, workers, True)
            grade = 2 ** (num_unlocked(Unlocks.Cactus) - 1)
            if size == 16 and grade == 4 and not convert_cactus(FINAL_MAZE_WEIRD, grade):
                return False
            weird = num_items(Items.Weird_Substance)
            if not harvest() or num_items(Items.Cactus) - before + num_items(Items.Weird_Substance) - weird != size ** 4 * grade:
                return False
            continue
        for phase in range(2):
            deadline = get_time() + 120
            handles = []
            passed = True
            for worker in range(1, workers):
                handle = spawn_drone(cactus_worker_supply, worker, workers, phase, deadline)
                if handle == None:
                    passed = False
                    break
                handles.append(handle)
            if passed:
                passed = cactus_worker_supply(0, workers, phase, deadline)
            for handle in handles:
                if not wait_for(handle):
                    passed = False
            if not passed:
                quick_print("directed_failed", "cactus_workers", get_time(), phase)
                return False
        origin()
        expected = size * size * size * size * 2 ** (num_unlocked(Unlocks.Cactus) - 1)
        before = num_items(Items.Cactus)
        if size == 12 and num_unlocked(Unlocks.Cactus) == 1:
            if not mark_crop_loan(5760, 1, 14210, before):
                return False
        if size == 16 and num_unlocked(Unlocks.Cactus) == 2:
            if not mark_crop_loan(27000, 2, 72000, before):
                return False
        go(0, 0)
        previous_weird = num_items(Items.Weird_Substance)
        if not can_harvest() or not harvest() or num_items(Items.Cactus) - before + num_items(Items.Weird_Substance) - previous_weird != expected:
            quick_print("directed_failed", "cactus_gain", get_time(), expected, num_items(Items.Cactus) - before)
            return False
        quick_print("directed_cactus", get_time(), num_items(Items.Cactus), num_items(Items.Power))
    return True


def sort_cactus_line(forward, backward, deadline):
    size = get_world_size()
    bound_low = 0
    bound_high = size - 1
    while True:
        if get_time() >= deadline:
            return False
        swap_pos_last = -1
        if not move_cactus_line_to(forward, backward, bound_low, deadline):
            return False
        i = bound_low
        while i < bound_high - 1:
            if get_time() >= deadline:
                return False
            if not move(forward):
                return False
            i = i + 1
            a = measure(backward)
            b = measure()
            c = measure(forward)
            if a > b:  # ty: ignore[unsupported-operator]  本行只比较仙人掌的整数大小。
                if not swap(backward):
                    return False
                swap_pos_last = max(swap_pos_last, i)
                a, b = b, a
            if b > c:  # ty: ignore[unsupported-operator]  本行只比较仙人掌的整数大小。
                if not swap(forward):
                    return False
                swap_pos_last = max(swap_pos_last, i + 1)
                b, c = c, b
                if a > b:  # ty: ignore[unsupported-operator]  本行只比较仙人掌的整数大小。
                    if not swap(backward):
                        return False
        if swap_pos_last == -1:
            break
        bound_high = swap_pos_last - 2
        if bound_low >= bound_high:
            break
        swap_pos_first = size
        if not move_cactus_line_to(forward, backward, bound_high, deadline):
            return False
        i = bound_high
        while i > bound_low + 1:
            if get_time() >= deadline:
                return False
            if not move(backward):
                return False
            i = i - 1
            a = measure(backward)
            b = measure()
            c = measure(forward)
            if b > c:  # ty: ignore[unsupported-operator]  本行只比较仙人掌的整数大小。
                if not swap(forward):
                    return False
                swap_pos_first = min(swap_pos_first, i)
                b, c = c, b
            if a > b:  # ty: ignore[unsupported-operator]  本行只比较仙人掌的整数大小。
                if not swap(backward):
                    return False
                swap_pos_first = min(swap_pos_first, i - 1)
                a, b = b, a
                if b > c:  # ty: ignore[unsupported-operator]  本行只比较仙人掌的整数大小。
                    if not swap(forward):
                        return False
        if swap_pos_first == size:
            break
        bound_low = swap_pos_first + 2
        if bound_low >= bound_high:
            break
    if bound_low + 1 == bound_high:
        if not move_cactus_line_to(forward, backward, bound_low, deadline):
            return False
        if get_time() >= deadline:
            return False
        if measure() > measure(forward):  # ty: ignore[unsupported-operator]  两格均为仙人掌。
            if not swap(forward):
                return False
    return get_time() < deadline


def move_cactus_line_to(forward, backward, target, deadline):
    size = get_world_size()
    if forward == North:
        current = get_pos_y()
    else:
        current = get_pos_x()
    delta = (target - current) % size
    if delta <= size // 2:
        for _ in range(delta):
            if get_time() >= deadline:
                return False
            if not move(forward):
                return False
    else:
        for _ in range(size - delta):
            if get_time() >= deadline:
                return False
            if not move(backward):
                return False
    return get_time() < deadline


def run_dinosaur_chase_loop(size, cactus_floor, safe_cycle=False):
    global farm_size
    global cycle_deadline
    global main_area
    farm_size = size
    cycle_deadline = min(7000, get_time() + 12)
    A = size ** 2
    turn_point = A // 2
    if size == 10:
        turn_point = 32
    elif size == 16:
        turn_point = 100
    if safe_cycle:
        turn_point = 1
    main_area = ((1, size - 1), size - 1, West, North)
    global cycle_rows
    cycle_rows = []
    main_move = []
    for _ in range(A):
        main_move.append(North)
    for x in range(size):
        row = []
        for y in range(size):
            if x == 0:
                pos = size - y
                direction = South
                if y == 0:
                    direction = East
            elif y % 2 == 0:
                pos = size + (size-1)*y + x
                direction = East
                if x == size-1:
                    direction = North
            else:
                pos = size + (size-1)*y + size-x
                direction = West
                if x == 1 and y < size-1:
                    direction = North
            row.append(pos)
            main_move[pos % A] = direction
        cycle_rows.append(row)
    cnt = 1
    next_x, next_y = measure()  # ty: ignore[not-iterable]  此处位于Apple上，measure返回下一苹果坐标。
    next_id = cycle_index(next_x, next_y)
    while get_time() < cycle_deadline:
        x, y = (get_pos_x(), get_pos_y())
        id = cycle_index(x, y)
        if id == next_id:
            cycle_deadline = min(7000, get_time() + 12)
            cnt += 1
            next_x, next_y = measure()  # ty: ignore[not-iterable]  此处位于Apple上，measure返回下一苹果坐标。
            next_id = cycle_index(next_x, next_y)
        if cnt >= turn_point:
            quick_print('dinosaur_finish', cnt, get_time())
            fill_main_cycle(id, main_move, next_id, cactus_floor)
            break
        ccnt = cnt - size + cnt // size
        if id < ccnt:
            if id < next_id <= ccnt:
                l = next_id - id
                for _ in range(l):
                    move(main_move[id])
                    id += 1
                continue
            else:
                l = ccnt - id
                for _ in range(l):
                    move(main_move[id])
                    id += 1
                continue
        elif x == 0:
            move(main_move[id])
            continue
        else:
            next_target, new_cnt = collect_in_region((next_x, next_y), main_area, cnt)
            next_x, next_y = next_target
            next_id = cycle_index(next_x, next_y)
            cnt = new_cnt
    return


def cycle_index(x, y):
    return cycle_rows[x][y]


def in_region(location, area, upper=False, can_equal=True):
    size = farm_size
    (x_n, y_n), width, dir, up = area
    x, y = location
    if width == farm_size - 1:
        if upper == False:
            return x != 0
        else:
            a, b = (get_pos_x(), get_pos_y())
            return size < cycle_index(a, b) <= cycle_index(x, y)
    if upper == True:
        a, b = (get_pos_x(), get_pos_y())
        flg = False
        if in_region((a, b), area) == False:
            return False
        if up == East:
            if a > x:
                return False
            elif a == x:
                if can_equal == False:
                    return False
                else:
                    flg = True
        elif up == West:
            if a < x:
                return False
            elif a == x:
                if can_equal == False:
                    return False
                else:
                    flg = True
        elif up == North:
            if b > y:
                return False
            elif b == y:
                if can_equal == False:
                    return False
                else:
                    flg = True
        elif b < y:
            return False
        elif b == y:
            if can_equal == False:
                return False
            else:
                flg = True
        if flg != False:
            d = region_step(area, (a, b))
            if a > x:
                if d != West:
                    return False
            elif a < x:
                if d != East:
                    return False
            elif b > y:
                if d != South:
                    return False
            elif b < y:
                if d != North:
                    return False
    if dir == East:
        if x <= x_n - width or x > x_n:
            return False
    elif dir == West:
        if x < x_n or x >= x_n + width:
            return False
    elif dir == North:
        if y > y_n or y <= y_n - width:
            return False
    elif y < y_n or y >= y_n + width:
        return False
    if up == North:
        if y > y_n:
            return False
    elif up == West:
        if x < x_n:
            return False
    elif up == South:
        if y < y_n:
            return False
    elif x > x_n:
        return False
    return True


def region_step(area, simulating=None):
    (x_n, y_n), width, dir, up = area
    if simulating == None:
        x, y = (get_pos_x(), get_pos_y())
        if in_region((x, y), area) == False:
            return None
    else:
        x, y = simulating
    if dir == East or dir == West:
        up_dist = abs(y - y_n)
        hor_dist = abs(x - x_n)
    else:
        up_dist = abs(x - x_n)
        hor_dist = abs(y - y_n)
    new_dir = dir
    if up_dist % 2 == 0:
        if hor_dist == 0 and up_dist != 0:
            new_dir = up
        else:
            pass
    elif hor_dist == width - 1:
        new_dir = up
    else:
        new_dir = REVERSE[dir]
    if simulating == None:
        move(new_dir)
    return new_dir


def reach_in_region(target, area):
    a, b = target
    (x_n, y_n), width, dir, up = area
    break_point = None
    x, y = (get_pos_x(), get_pos_y())
    if in_region((x, y), area) == False:
        return None
    if in_region(target, area, True, True) == False:
        reach_in_region((x_n, y_n), area)
        region_step(area)
        return None
    horizontal = dir == East or dir == West
    u, v, across, along = y, x, b, a
    positive, negative = North, South
    if horizontal:
        u, v, across, along = x, y, a, b
        positive, negative = East, West
    while get_time() < cycle_deadline:
        if u == across:
            for _ in range(abs(along - v)):
                if not move(up):
                    return None
            if horizontal:
                return (u,v)
            return (v,u)
        if horizontal:
            direction = region_step(area, (u,v))
        else:
            direction = region_step(area, (v,u))
        if direction == positive and u < across or direction == negative and u > across:
            for _ in range(abs(across-u)):
                if not move(direction):
                    return None
            u = across
        else:
            if not move(up):
                return None
            if up == East or up == North:
                v += 1
            else:
                v -= 1
    return None


def leave_region(area):
    (x_n, y_n), width, dir, up = area
    x, y = (get_pos_x(), get_pos_y())
    if in_region((x, y), area) == False:
        return True
    if up == North or up == South:
        if y != y_n:
            move(up)
        for _ in range(abs(x - x_n) + 1):
            move(dir)
    else:
        if x != x_n:
            move(up)
        for _ in range(abs(y - y_n) + 1):
            move(dir)


def collect_in_region(target, area, cnt):
    global cycle_deadline
    if get_time() >= cycle_deadline:
        return (target, cnt)
    (x_n, y_n), width, dir, up = area
    a, b = target
    x, y = (get_pos_x(), get_pos_y())
    if in_region((x, y), area) == False:
        return (target, cnt)
    if a == 0:
        reach_in_region((x_n, y_n), area)
        region_step(area)
        return (target, cnt)
    last_break = reach_in_region(target, area)
    if last_break == None:
        return (target, cnt)
    cnt += 1
    x, y = (get_pos_x(), get_pos_y())
    if x != a or y != b:
        return (target, cnt)
    cycle_deadline = min(7000, get_time() + 12)
    newt = measure()
    if in_region(newt, area, True) == True:
        newt, cnt = collect_in_region(newt, area, cnt)
    else:
        # 目标需要跨区时才计算转折带；外侧区域仅在内侧不可达时构造。
        x_b, y_b = last_break
        x_g, y_g = (x, y)
        x_f, y_f = (x, y)
        if up == North or up == South:
            warn = abs(y - y_n)
            n_width = abs(y - y_b)
            if dir == East:
                x_f = x_n - width + 1
                x_g = x_n
            else:
                x_f = x_n + width - 1
                x_g = x_n
        else:
            warn = abs(x - x_n)
            n_width = abs(x - x_b)
            if dir == North:
                y_f = y_n - width + 1
                y_g = y_n
            else:
                y_f = y_n + width - 1
                y_g = y_n
        if warn != 0:
            area_ins = ((x_g, y_g), n_width - 1, up, dir)
            if in_region(newt, area_ins, True, False) == True:
                move(dir)
                newt, cnt = collect_in_region(newt, area_ins, cnt)
                newt, cnt = collect_in_region(newt, area, cnt)
            else:
                area_out = ((x_f, y_f), n_width - 1, up, REVERSE[dir])
                if in_region(newt, area_out, True, False) == True:
                    move(REVERSE[dir])
                    newt, cnt = collect_in_region(newt, area_out, cnt)
                    newt, cnt = collect_in_region(newt, area, cnt)
    if width < farm_size - 1:
        leave_region(area)
    elif cnt <= y * 2 + 1:
        leave_region(area)
    else:
        reach_in_region((x_n, y_n), area)
        region_step(area)
    return (newt, cnt)


def fill_main_cycle(start, moves, apple_index, cactus_floor):
    count = len(moves)
    start = start % count
    if cactus_floor >= 0:
        apple_index = apple_index % count
        if num_items(Items.Cactus) <= cactus_floor:
            return
        if get_entity_type() == Entities.Apple:
            if not move(moves[start]):
                return
            start = (start + 1) % count
        while num_items(Items.Cactus) > cactus_floor:
            if start > apple_index:
                for i in range(start, count):
                    if not move(moves[i]):
                        return
                start = 0
            for i in range(start, apple_index):
                if not move(moves[i]):
                    return
            x, y = measure()  # ty: ignore[not-iterable]  此时沿已知回路到达唯一Apple。
            following = cycle_index(x, y) % count
            if not move(moves[apple_index]):
                return
            start = (apple_index + 1) % count
            apple_index = following
        return
    while True:
        for i in range(start, count):
            if not move(moves[i]):
                return
        start = 0


def small_maze_gold(target, n=None):
    # 中期用半幅小迷宫，末段16机用四列布局；工人全回收后才清场。
    WORLD = get_world_size()
    TARGET_GOLD = target
    DRONES = min(max_drones(), 16)
    REUSE_LIMIT = 300
    DIRS = [North, East, South, West]
    BACK = [2, 3, 0, 1]
    MULT = 2 ** (num_unlocked(Unlocks.Mazes) - 1)
    if n == None:
        n = WORLD // 4
    if n <= 0:
        quick_print("directed_failed", "maze_size_invalid", get_time(), n)
        return False
    cols = WORLD // n
    if DRONES > cols * cols:
        quick_print("directed_failed", "maze_capacity", get_time(), DRONES, cols)
        return False
    deadline = min(7000, get_time() + 800)
    # 金币/Weird比为宫边长；另付创建、到位登记和并行超收的完整储备。
    required = (max(0, target - num_items(Items.Gold)) + n - 1) // n + 8 * n * MULT * DRONES + 2 * DRONES
    if num_items(Items.Weird_Substance) < required:
        if not basic({Items.Weird_Substance: required}):
            return False
    clear()
    start_stock = num_items(Items.Weird_Substance)
    jobs = []
    for index in range(DRONES):
        jobs.append((n, n // 2 + n * (index % cols), n // 2 + n * (index // cols)))

    if n == 5 and WORLD == 16 and DRONES == 8:
        # 前七个中心留给独立迷宫，第八台在右上角供电，也参加全员到位检查。
        jobs[-1] = (0, 7, 10)

    def go_empty(tx, ty):
        # 仅在迷宫生成前使用农场环绕，分别走较短的横、纵位移。
        dx = (tx - get_pos_x()) % WORLD
        if dx <= WORLD // 2:
            for _ in range(dx):
                move(East)
        else:
            for _ in range(WORLD - dx):
                move(West)
        dy = (ty - get_pos_y()) % WORLD
        if dy <= WORLD // 2:
            for _ in range(dy):
                move(North)
        else:
            for _ in range(WORLD - dy):
                move(South)

    def go_home(cx, cy):
        # 本宫harvest消失后回到中心；路径不穿越邻宫。
        while get_pos_x() < cx:
            move(East)
        while get_pos_x() > cx:
            move(West)
        while get_pos_y() < cy:
            move(North)
        while get_pos_y() > cy:
            move(South)

    def geometry(n):
        # 本地格号p=y*n+x；grid[p][方向]是几何邻居，-1表示本宫边界。
        grid = []
        for y in range(n):
            for x in range(n):
                p = y * n + x
                row = [-1, -1, -1, -1]
                if y < n - 1:
                    row[0] = p + n
                if x < n - 1:
                    row[1] = p + 1
                if y > 0:
                    row[2] = p - n
                if x > 0:
                    row[3] = p - 1
                grid.append(row)
        return grid

    def explore(n, grid, home):
        # links是实测通路，walls是以后可能打开的墙；DFS给出初始树。
        count = n * n
        links = []
        graph = []
        walls = []
        seen = []
        parent = []
        up_hop = []
        down_hop = []
        for _ in range(count):
            links.append([-1, -1, -1, -1])
            graph.append([])
            walls.append([])
            seen.append(False)
            parent.append(-1)
            up_hop.append(None)
            down_hop.append(None)
        order = []
        trail = []
        p = home
        visited = 0
        while True:
            if get_time() > deadline:
                return None
            if not seen[p]:
                if num_items(Items.Gold) >= TARGET_GOLD:
                    return None
                seen[p] = True
                visited += 1
                order.append(p)
                for d in range(4):
                    q = grid[p][d]
                    if q == -1 or links[p][d] != -1:
                        continue
                    if can_move(DIRS[d]):
                        back = BACK[d]
                        links[p][d] = q
                        links[q][back] = p
                        graph[p].append((q, d))
                        graph[q].append((p, back))
                    else:
                        walls[p].append(d)
                if visited == count:
                    break
            choice = -1
            next_p = -1
            for q, d in graph[p]:
                if not seen[q]:
                    choice = d
                    next_p = q
                    break
            if choice != -1:
                move(DIRS[choice])
                parent[next_p] = p
                up_hop[next_p] = (p, DIRS[BACK[choice]])
                down_hop[next_p] = (next_p, DIRS[choice])
                trail.append(BACK[choice])
                p = next_p
            else:
                d = trail.pop()
                move(DIRS[d])
                p = grid[p][d]
        tree = (parent, up_hop, down_hop, order)
        return (p, links, walls, tree)

    def build_all_routes(tree, blank):
        # rows[目标]保存各起点的距离与首步；每个无序点对只计算一次。
        parent, up_hop, down_hop, order = tree
        rows = []
        for goal in range(len(blank)):
            dist = list(blank)
            hop = list(up_hop)
            dist[goal] = 0
            hop[goal] = None
            rows.append([dist, hop])
        visited = []
        for v in order:
            p = parent[v]
            if p != -1:
                dist_v, toward_v = rows[v]
                parent_hop = rows[p][1]
                up = up_hop[v]
                down = down_hop[v]
                for u in visited:
                    dist_u, toward_u = rows[u]
                    distance = dist_u[p] + 1
                    dist_u[v] = distance
                    toward_u[v] = up
                    dist_v[u] = distance
                    if u == p:
                        toward_v[u] = down
                    else:
                        toward_v[u] = parent_hop[u]
            visited.append(v)
        return rows

    def add_route_edge(rows, a, b, hop_ab, hop_ba):
        # 先冻结新边两端的旧距离，再只更新可能经该边缩短的点对。
        da, ha = rows[a]
        db, hb = rows[b]
        left = []
        right = []
        for u in range(len(rows)):
            x = da[u]
            y = db[u]
            if x + 1 < y:
                next_hop = ha[u]
                if u == a:
                    next_hop = hop_ab
                left.append((u, x + 1, next_hop, rows[u]))
            elif y + 1 < x:
                next_hop = hb[u]
                if u == b:
                    next_hop = hop_ba
                right.append((u, y, next_hop, rows[u]))
        if len(left) > len(right):
            left, right = right, left
        for u, x, hop_u, row_u in left:
            dist_u, toward_u = row_u
            for v, y, hop_v, row_v in right:
                candidate = x + y
                if candidate < dist_u[v]:
                    dist_u[v] = candidate
                    toward_u[v] = hop_v
                    dist_v, toward_v = row_v
                    dist_v[u] = candidate
                    toward_v[u] = hop_u

    def scan_departure(p, links, walls, grid, routes):
        # 从上一宝箱位置检查旧墙，发现新边后更新下一次导航。
        remaining = []
        for side in walls[p]:
            if links[p][side] != -1:
                continue
            if can_move(DIRS[side]):
                q = grid[p][side]
                back = BACK[side]
                links[p][side] = q
                links[q][back] = p
                add_route_edge(routes, p, q, (q, DIRS[side]), (p, DIRS[back]))
            else:
                remaining.append(side)
        walls[p] = remaining

    def solve_one(n, bx, by, grid, mapped, blank):
        p, links, walls, tree = mapped
        cost = n * MULT
        routes = build_all_routes(tree, blank)
        relocations = 0
        while num_items(Items.Gold) < TARGET_GOLD:
            if get_time() > deadline:
                return 0
            t = measure()
            goal = (t[1] - by) * n + t[0] - bx  # ty: ignore[not-subscriptable]  本机始终处于独占迷宫，measure返回坐标。
            if p != goal:
                if relocations > 0 and len(walls[p]) > 0:
                    scan_departure(p, links, walls, grid, routes)
                dist, hop = routes[goal]
                for _ in range(dist[p]):
                    p, direction = hop[p]
                    move(direction)
            if num_items(Items.Gold) >= TARGET_GOLD:
                return relocations
            if relocations >= REUSE_LIMIT:
                # 300次成功迁移后只正常收取一次末箱，再重建本宫。
                harvest()
                return relocations + 1
            use_item(Items.Weird_Substance, cost)
            relocations += 1
        return relocations

    def margin_sunflowers():
        # 常驻九株低瓣花，另外十六株按瓣收割。收到最后一株时，田里仍有十株。
        for y in range(10, 13):
            for x in range(7, 10):
                go(x, y)
                if get_ground_type() != Grounds.Soil:
                    till()
                for attempt in range(65):
                    if num_items(Items.Gold) >= TARGET_GOLD or num_items(Items.Carrot) < 1:
                        return
                    if not plant(Entities.Sunflower):
                        return
                    if measure() <= 9:  # ty: ignore[unsupported-operator]  刚种好的向日葵返回整数瓣数。
                        break
                    harvest()
        coords = []
        for y in range(10, 14):
            xs = range(10,14)
            if y % 2:
                xs = range(13,9,-1)
            for x in xs:
                coords.append((x, y))
        began = get_time()
        while num_items(Items.Gold) < TARGET_GOLD and get_time() < deadline:
            buckets = []
            for _ in range(16):
                buckets.append([])
            for x,y in coords:
                if num_items(Items.Gold) >= TARGET_GOLD or num_items(Items.Carrot) < 5:
                    return
                go(x,y)
                if get_ground_type() != Grounds.Soil:
                    till()
                for attempt in range(16):
                    if not plant(Entities.Sunflower):
                        return
                    rank = measure()
                    if rank >= 9:  # ty: ignore[unsupported-operator]  已种向日葵的花瓣数。
                        buckets[rank].append((x, y))  # ty: ignore[invalid-argument-type]
                        break
                    harvest()
                if get_water() < 0.55 and num_items(Items.Water) >= 2:
                    use_item(Items.Water, 2)
            for rank in range(15,8,-1):
                for x,y in buckets[rank]:
                    if num_items(Items.Gold) >= TARGET_GOLD:
                        quick_print('margin_power',get_time()-began,num_items(Items.Power))
                        return
                    go(x,y)
                    while not can_harvest() and get_time()<deadline:
                        pass
                    if get_time()>=deadline or not harvest():
                        return

    def worker(job, start_stock):
        n, cx, cy = job
        generations = 0
        boxes = 0
        go_empty(cx, cy)
        grid = geometry(n)
        blank = []
        for _ in range(n * n):
            blank.append(-1)
        half = n // 2
        home = half * n + half
        bx = cx - half
        by = cy - half
        if get_entity_type() == None:
            plant(Entities.Grass)
        # 每台感染再恢复草，合计2*DRONES次消耗构成全部到位的屏障。
        for _ in range(2):
            use_item(Items.Weird_Substance, 1)
        while num_items(Items.Weird_Substance) > start_stock - 2 * DRONES:
            if get_time() > deadline:
                return (n, 0, 0)
            if num_unlocked(Unlocks.Dinosaurs) > 0:
                change_hat(Hats.Straw_Hat)
            else:
                can_harvest()
        if n == 0:
            margin_sunflowers()
            return (0, 0, 0)
        while num_items(Items.Gold) < TARGET_GOLD and get_time() <= deadline:
            go_home(cx, cy)
            if get_entity_type() != None:
                harvest()
            plant(Entities.Bush)
            use_item(Items.Weird_Substance, n * MULT)
            mapped = explore(n, grid, home)
            generations += 1
            if mapped == None:
                # 达标或超时都结束本机，父机最终按实际Gold判断成功。
                break
            boxes += solve_one(n, bx, by, grid, mapped, blank)
        return (n, generations, boxes)

    handles = []
    passed = True
    for job in jobs[1:]:
        handle = spawn_drone(worker, job, start_stock)
        if handle == None:
            passed = False
            break
        handles.append(handle)
    if passed:
        worker(jobs[0], start_stock)
    for handle in handles:
        wait_for(handle)
    clear()
    quick_print("reset_small_maze_gold", get_time(), num_items(Items.Gold))
    return num_items(Items.Gold) >= target


def stock_worker(worker, workers, cost, deadline, companions=True):
    size = get_world_size()
    columns = 1
    while columns * columns < workers:
        columns *= 2
    rows = workers // columns
    x0 = (worker % columns) * size // columns
    x1 = (worker % columns + 1) * size // columns
    y0 = (worker // columns) * size // rows
    y1 = (worker // columns + 1) * size // rows
    bounds = (x0, x1, y0, y1)
    anchors = []
    # 本区树位蛇形排列并往返巡视，避免每轮从末端绕回起点。
    for y in range(y0, y1):
        xs = range(x0, x1)
        if (y // 2) % 2 != 0:
            xs = range(x1 - 1, x0 - 1, -1)
        for x in xs:
            if x % 2 == 0 and y % 2 == 0:
                anchors.append((x, y))
    if len(anchors) == 0:
        return True
    prepared = None
    if companions and workers >= 4 and Items.Weird_Substance not in cost:
        prepared = set()
    index = 0
    step = 1
    for visit in range(20000):
        if affordable(cost):
            return True
        if get_time() > deadline:
            quick_print("persistent_failed", "deadline", worker, cost)
            return False
        x, y = anchors[index]
        go(x, y)
        if not stock_cell(cost, bounds, deadline, companions, prepared):
            return False
        if len(anchors) > 1:
            if index + step < 0 or index + step >= len(anchors):
                step = -step
            index += step
    return affordable(cost)


def stock_crop(cost):
    hay, wood = stock_seed_budget(cost, 4 * max_drones() + 4)
    if num_items(Items.Hay) < hay:
        return Entities.Grass
    if num_items(Items.Wood) < wood:
        return Entities.Tree
    if missing(cost, Items.Carrot) > 0:
        return Entities.Carrot
    return Entities.Tree


def stock_cell(cost, bounds, deadline, companions, prepared):
    point = (get_pos_x(), get_pos_y())
    entity = get_entity_type()
    if entity in [Entities.Grass, Entities.Bush, Entities.Tree, Entities.Carrot]:
        if not can_harvest():
            if get_water() < 0.5 and num_items(Items.Water) >= 2 * max_drones():
                use_item(Items.Water, 2)
            return True
        companion = None
        if companions and (prepared == None or point not in prepared):
            companion = get_companion()
        if companion != None:
            kind, position = companion
            if stock_companion_inside(position, bounds):
                hay, wood = stock_seed_budget(cost, 2 * max_drones() + 2)
                if kind != Entities.Carrot or (prepared == None and num_items(Items.Hay) >= hay and num_items(Items.Wood) >= wood):
                    if not stock_support(kind, position):
                        return False
        if entity == Entities.Tree and missing(cost, Items.Weird_Substance) > 0:
            if num_items(Items.Weird_Substance) > 0:
                if not use_item(Items.Weird_Substance, 1):
                    return False
            elif num_items(Items.Fertilizer) > 0:
                if not use_item(Items.Fertilizer):
                    return False
            else:
                return True
        if not harvest():
            return False
    elif entity != None:
        if not harvest():
            return False
    if affordable(cost):
        return True
    crop = stock_crop(cost)
    if crop == Entities.Grass and get_ground_type() != Grounds.Grassland:
        till()
    elif crop == Entities.Carrot and get_ground_type() != Grounds.Soil:
        till()
    tries = 128
    if prepared != None:
        tries = 10
    for attempt in range(tries):
        if get_time() > deadline:
            return False
        if not affordable(get_cost(crop)):
            # 胡萝卜成本随等级上涨，草见底时本格重抽无意义：结束本格，回外层按缺草/木重选作物。
            return True
        if not plant(crop):
            quick_print("persistent_failed", "plant", crop, get_time())
            return False
        if not companions:
            return True
        companion = get_companion()
        if companion != None and stock_companion_inside(companion[1], bounds):
            if prepared != None:
                if get_water() < 0.6 and num_items(Items.Water) >= 2 * max_drones():
                    use_item(Items.Water, 2)
                prepared.add(point)
                kind, position = companion
                stock_support(kind, position, False)
            return True
        if not harvest():
            return False
    if prepared != None:
        return True
    quick_print("persistent_failed", "companion", get_time())
    return False


def stock_companion_inside(position, bounds):
    # 偶行偶列留给主作物。其余格子可以跨分区种伴生植物。
    x, y = position
    x0, x1, y0, y1 = bounds
    return x % 2 != 0 or y % 2 != 0


def stock_seed_budget(cost, margin):
    # 并发种子留工作余量，支撑播种不能花掉订单要求保留的Hay/Wood。
    seed = get_cost(Entities.Carrot)
    hay = seed[Items.Hay] * margin
    wood = seed[Items.Wood] * margin
    if Items.Hay in cost:
        hay += cost[Items.Hay]
    if Items.Wood in cost:
        wood += cost[Items.Wood]
    return hay, wood


def stock_support(kind, position, return_home=True):
    x, y = get_pos_x(), get_pos_y()
    px, py = position
    go(px, py)
    if get_entity_type() != kind:
        if get_entity_type() != None:
            harvest()
        if kind == Entities.Grass and get_ground_type() != Grounds.Grassland:
            till()
        elif kind == Entities.Carrot and get_ground_type() != Grounds.Soil:
            till()
        if affordable(get_cost(kind)):
            plant(kind)
    if return_home:
        go(x, y)
    return True


cactus_size = 0

def dispatch_lines(first, count, columns):
    # 每个分发者也处理一条线；最多31次spawn，子树结束后才返回。
    handles = []
    while count > 1:
        left = count // 2
        handle = spawn_drone(dispatch_lines, first + left, count - left, columns)
        if handle == None:
            # 容量意外不足时按同一分区顺序执行，不丢弃任务。
            dispatch_lines(first + left, count - left, columns)
        else:
            handles.append(handle)
        count = left
    index = cactus_size - 1 - first
    if columns:
        go(index, 0)
        sort_one_way()
    else:
        go(0, index)
        plant_and_sort_x()
    for handle in handles:
        wait_for(handle)


def plant_and_sort_x():
    # plant each row
    for _ in range(cactus_size):  # x
        entity = get_entity_type()
        if entity != None and entity != Entities.Grass and entity != Entities.Cactus:
            harvest()
        if entity != Entities.Cactus:
            if get_ground_type() != Grounds.Soil:
                till()
            plant(Entities.Cactus)
        # 利用本行铺田的既有访问先消除左邻逆序。
        if get_pos_x() > 0 and measure(West) > measure():  # ty: ignore[unsupported-operator]  已铺仙人掌，测量值为整数。
            swap(West)
        move(East)
    # sort x
    sort_one_way("x")


def sort_one_way(dir="y"):
    if dir == "x":
        forward = East
        backward = West

        def move_to(tx):
            x = get_pos_x()
            dx = (tx - x) % cactus_size
            if dx <= cactus_size // 2:
                for _ in range(dx):
                    move(East)
            else:
                for _ in range(cactus_size - dx):
                    move(West)

    else:
        forward = North
        backward = South

        def move_to(ty):
            y = get_pos_y()
            dy = (ty - y) % cactus_size
            if dy <= cactus_size // 2:
                for _ in range(dy):
                    move(North)
            else:
                for _ in range(cactus_size - dy):
                    move(South)

    bound_low = 0
    bound_high = cactus_size - 1
    while True:
        # move forward
        swap_pos_last = -1
        move_to(bound_low)
        i = bound_low
        # 每趟重新读取起点两格；前移后只测量新进入窗口的一格。
        b = measure()
        c = measure(forward)
        while i < bound_high - 1:
            move(forward)
            i += 1
            # sort window 3
            a = b
            b = c
            c = measure(forward)
            if a > b:  # ty: ignore[unsupported-operator]
                swap(backward)
                swap_pos_last = i
                a, b = b, a
            if b > c:  # ty: ignore[unsupported-operator]
                swap(forward)
                swap_pos_last = i + 1
                b, c = c, b
                if a > b:  # ty: ignore[unsupported-operator]
                    swap(backward)
                    b = a
        if swap_pos_last == -1:  # no update
            break
        bound_high = swap_pos_last - 2
        if bound_low >= bound_high:
            break

        # move backward
        swap_pos_first = cactus_size
        move_to(bound_high)
        i = bound_high
        a = measure(backward)
        b = measure()
        while i > bound_low + 1:
            move(backward)
            i -= 1
            # sort window 3
            c = b
            b = a
            a = measure(backward)
            if b > c:  # ty: ignore[unsupported-operator]
                swap(forward)
                swap_pos_first = i
                b, c = c, b
            if a > b:  # ty: ignore[unsupported-operator]
                swap(backward)
                swap_pos_first = i - 1
                a, b = b, a
                if b > c:  # ty: ignore[unsupported-operator]
                    swap(forward)
                    b = c
        if swap_pos_first == cactus_size:  # no update
            break
        bound_low = swap_pos_first + 2
        if bound_low >= bound_high:
            break

    if bound_low + 1 == bound_high:
        move_to(bound_low)
        # sort window 2
        a = measure()
        b = measure(forward)
        if a > b:  # ty: ignore[unsupported-operator]
            swap(forward)

def mark_cactus_column(x, count):
    # 五格十字互不重叠，也不跨地图边界；排序结束才翻转，工人不再交换植株。
    for row in range(count):
        go(1 + 4 * x, 1 + 4 * row)
        if not use_item(Items.Weird_Substance, 1):
            return False
    return True


def convert_cactus(wanted, grade):
    # 固定 16×16：一处换得 5×(256×倍率/2) 异物，花 1 异物。逐田只生产余下的缺口。
    net = 5 * 128 * grade - 1
    spots = min(16, (max(0, wanted - num_items(Items.Weird_Substance)) + net - 1) // net)
    if spots == 0:
        return True
    if num_items(Items.Weird_Substance) < spots:
        return False
    jobs = []
    passed = True
    for x in range(1, 4):
        rows = (spots + 3 - x) // 4
        if rows > 0:
            job = spawn_drone(mark_cactus_column, x, rows)
            if job == None:
                passed = False
                break
            jobs.append(job)
    if passed:
        passed = mark_cactus_column(0, (spots + 3) // 4)
    for job in jobs:
        if not wait_for(job):
            passed = False
    return passed


chain_cells = []
chain_moves = [North, East, South, West]
chain_cuts = [0, 8, 19, 29, 38, 48, 57, 65, 76, 86, 97, 105, 115, 124, 132, 143, 153]
chain_directions = [0, 2, 1, 1, 0, 0, 3, 0, 3, 0, 0, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 0, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 0, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 0, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 0, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 0, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 3, 0, 0, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 0, 0, 3, 0, 3, 0, 3]

def chain_harvest(target):
    global chain_cells
    # 16×16 内的 153 株连成单链。每组在谷峰交界处接合，整链产量按 153² × 4 计算。
    if not chain_cells:
        pos = 1
        chain_cells.append(pos)
        for direction in chain_directions[1:]:
            pos += [1, 16,-1,-16][direction]
            chain_cells.append(pos)
    length = len(chain_cells)
    grade = 4
    gross = length * length * grade
    # 从链内翻转一株会连同相邻两株转产异物。未分配转产的工人翻转两次恢复原状，用实际异物支出同步。
    converted = 3 * length * grade // 2
    price = get_cost(Entities.Cactus)[Items.Pumpkin]
    before, weird = num_items(Items.Cactus), num_items(Items.Weird_Substance)
    cactus, bank = before, weird
    plan = []
    while cactus < target:
        infected = min(16, max(0,(FINAL_MAZE_WEIRD + 32 - bank + converted - 1) // converted))
        toggles = 32 - infected
        cactus += gross - infected * converted
        bank = bank - toggles + infected * converted
        plan.append((infected, toggles, cactus))
    if not pumpkin_stock(len(plan)*length*price) or not ensure_power(40*len(plan)+140):
        return False
    # 备南瓜时施肥会改变异物账户。屏障按此次实际库存起算。
    cactus = num_items(Items.Cactus)
    weird = num_items(Items.Weird_Substance)
    if num_items(Items.Pumpkin) < len(plan)*length*price or weird < 32:
        return False
    start = get_time()
    ok = chain_group(0, 8, plan, weird, num_items(Items.Pumpkin), length*price, converted, start+200)
    quick_print('chain_mixed', len(plan), get_time()-start, num_items(Items.Cactus)-cactus, num_items(Items.Weird_Substance)-weird)
    if not ok and num_items(Items.Cactus) < target:
        # 该批已回收所有子机。余料保留在库存，下一次按实际缺口重建。
        clear()
        return num_items(Items.Cactus) > cactus
    return ok and num_items(Items.Cactus) >= target


def chain_group(w, half, plan, weird, seeds, planting, converted, deadline):
    handles = []
    while half >= 1:
        h = spawn_drone(chain_group, w+half, half//2, plan, weird, seeds, planting, converted, deadline)
        if h == None:
            return False
        handles.append(h)
        half //= 2
    ok = True
    s, e = chain_cuts[w], chain_cuts[w+1]
    for r in range(len(plan)):
        take, flips, expected = plan[r]
        fwd = True
        ready = sp_pass(chain_cells, chain_directions, 0, s, e, fwd, len(chain_cells), deadline)
        if not ready:
            ok = False
            break
        # 收获以本轮的实物收据为准。子机在本区的链上等待，发生部分收获也能在本轮退出。
        settle_by = min(deadline, get_time() + 6)
        while num_items(Items.Pumpkin) > seeds - planting * (r + 1) and get_time() < settle_by:
            pass
        if get_time() >= settle_by or not chain_join(chain_directions, 0, s, e, False, len(chain_cells)):
            ok = False
            break
        pos = chain_cells[s + 2]
        go(pos // 16, pos % 16)
        while get_time() < ready and get_time() < settle_by:
            pass
        if not use_item(Items.Weird_Substance) or (w >= take and not use_item(Items.Weird_Substance)):
            ok = False
            break
        if w == 0:
            while num_items(Items.Weird_Substance) > weird - flips and get_time() < settle_by:
                pass
            if get_time() >= settle_by or not harvest():
                ok = False
        previous = expected + take * converted - len(chain_cells) ** 2 * 4
        while num_items(Items.Cactus) <= previous and get_time() < settle_by:
            pass
        if num_items(Items.Cactus) != expected or not ok:
            if w == 0:
                quick_print('chain_partial', r, expected, num_items(Items.Cactus), num_items(Items.Weird_Substance), get_time())
            ok = False
            break
        weird += take*converted-flips
    for h in handles:
        if not wait_for(h):
            ok = False
    return ok


def sp_pass(cells, dirs, base, s, e, fwd, L, deadline):
    # 蛇形相邻格必是山谷-山峰关系，插入时只跟已种好的邻居比一次，序列内才继续往前冒泡。
    if fwd:
        i0 = s
        i1 = e
        st = 1
    else:
        i0 = e - 1
        i1 = s - 1
        st = -1
    low_water = 1
    go(cells[i0 - base] // 16, cells[i0 - base] % 16)
    i = i0
    while i != i1:
        if i != i0:
            move(sp_dir(dirs, base, i - st, i))
        if get_ground_type() != Grounds.Soil:
            till()
        if get_entity_type() != None and get_entity_type() != Entities.Grass:
            harvest()
        moisture = get_water()
        if moisture < 0.38 and num_items(Items.Water) >= 2 * max_drones():
            use_item(Items.Water, 2)
            moisture = get_water()
        low_water = min(low_water, moisture)
        if not plant(Entities.Cactus):
            return False
        i += st
    ripe_at = get_time() + 1 / (1 + 3.5 * low_water) + 0.025
    i0, i1 = i1 - st, i0 - st
    st = -st
    fwd = not fwd
    i = i0
    while i != i1:
        if i != i0:
            move(sp_dir(dirs, base, i-st, i))
        j = i
        while j != i0:
            p = j - st
            d = sp_dir(dirs, base, j, p)
            a = measure(d)
            b = measure()
            lo = p
            vlo = a
            vhi = b
            if j < p:
                lo = j
                vlo = b
                vhi = a
            if edge_asc(dirs, base, lo):
                if vlo <= vhi:  # ty: ignore[unsupported-operator]  已播种的相邻仙人掌大小均为整数。
                    break
            elif vlo >= vhi:  # ty: ignore[unsupported-operator]  已播种的相邻仙人掌大小均为整数。
                break
            swap(d)
            if not is_mid(dirs, base, p):
                break
            move(d)
            j = p
        while j != i:
            move(sp_dir(dirs, base, j, j + st))
            j += st
        i += st
    return ripe_at


def sp_dir(dirs, base, a, b):
    # 从 a 格指向 b 格的方向，只在同一条边上来回用。
    if b > a:
        return chain_moves[dirs[b - base]]
    return chain_moves[(dirs[a - base] + 2) % 4]


def edge_asc(dirs, base, i):
    # 第 i 格到第 i+1 格这条边要求升序（到达方向是北或东）。
    return dirs[i + 1 - base] < 2


def is_mid(dirs, base, i):
    # 第 i 格两侧的边方向相同才算同一条序列内部。
    if i <= 0 or i >= len(chain_cells) - 1:
        return False
    return (dirs[i + 1 - base] < 2) == (dirs[i - base] < 2)


def solar_wave(first, count, batches, start_wood, fee, rows, lowest, deadline):
    jobs = []
    while count > 1:
        split = count//2
        h = spawn_drone(solar_wave, first+split, count-split, batches, start_wood, fee, rows, lowest, deadline)
        if h==None:
            return False
        jobs.append(h)
        count=split
    marker_y = first * get_world_size() // rows
    ok=True
    for rank in range(15, lowest-1,-1):
        ready = start_wood - (16-rank)*rows*fee
        for x, y in batches[first][rank]:
            go(x, y)
            while not can_harvest() and get_time() < deadline:
                if get_water() < 0.5:
                    if num_items(Items.Water) >= 2 * rows:
                        use_item(Items.Water, 2)
                    elif num_items(Items.Water) >= rows:
                        use_item(Items.Water)
            if not can_harvest() or not harvest():
                ok=False
                break
        # 最后一株收割后就地种胡萝卜。首波空桶的工人先到自己留下的空位。
        if rank == 15 and len(batches[first][rank]) == 0:
            go(0, marker_y)
        if get_entity_type()!=None and get_entity_type()!=Entities.Grass:
            harvest()
        if get_ground_type()!=Grounds.Soil:
            till()
        if not plant(Entities.Carrot):
            ok=False
        while num_items(Items.Wood)>ready and get_time() < deadline:
            for _ in range(16):
                pass
        if get_time() >= deadline or not ok:
            ok=False
            break
    for h in jobs:
        if not wait_for(h):
            ok=False
    return ok


def mark_crop_loan(target, grade, keep, stock):
    # 一个十字转产五株。先保留下一笔科技与苹果所需的仙人掌，再给迷宫备异物。
    size = get_world_size()
    repay = 5 * size * size * grade // 2
    need = (max(0, target - num_items(Items.Weird_Substance)) + repay - 2) // (repay-1)
    surplus = max(0, stock + size**4 * grade - keep)
    count = min(need, surplus//repay)
    if not count:
        return True
    points = []
    for y in range(1, size-1):
        for x in range(1, size-1):
            if (x + 2 * y) % 5 == 0 and len(points) < count:
                points.append((x, y))
    if num_items(Items.Weird_Substance)<len(points):
        return False
    workers = max_drones()

    def mark(k):
        for i in range(k, len(points), workers):
            x, y = points[i]
            go(x, y)
            if not use_item(Items.Weird_Substance):
                return False
        return True

    jobs = []
    for k in range(1, workers):
        jobs.append(spawn_drone(mark, k))
    ok = mark(0)
    for h in jobs:
        if h==None or not wait_for(h):
            ok=False
    return ok


def orchard_lane(cost, stage, deadline):
    size = get_world_size()
    if size == 4:
        go(0, 2)
        if get_entity_type() == Entities.Grass:
            for ax, ay in [(0, 2), (1, 2), (3, 2), (3, 3), (2, 3), (1, 3), (0, 3)]:
                if affordable(cost):
                    return True
                go(ax, ay)
                if get_entity_type() == Entities.Grass:
                    plant(Entities.Bush)
    go(0, 0)
    wet = num_unlocked(Unlocks.Watering) > 0
    fee = get_cost(Entities.Carrot)[Items.Hay]
    while get_time() < deadline:
        for y in range(2):
            xs = range(size)
            step = East
            if y == 1:
                xs = range(size-1,-1,-1)
                step = West
            for x in xs:
                if affordable(cost):
                    return True
                crop = Entities.Carrot
                if x == 0 and y == 0:
                    crop = Entities.Grass
                elif (x+y)%2 == 1:
                    if stage<=17 or x%3 != 1:
                        crop = Entities.Tree
                if not tend(crop, False, stage>=19 and num_items(Items.Weird_Substance)<1384):
                    return False
                if wet and get_water()<0.54 and num_items(Items.Water)>1:
                    use_item(Items.Water, 2)
                if crop == Entities.Grass:
                    end = get_time() + 3
                    while num_items(Items.Hay) < fee*size*2 and get_time()<end:
                        if can_harvest():
                            harvest()
                if y==0 and x==size-1:
                    move(North)
                elif y==1 and x==0:
                    move(South)
                else:
                    move(step)
    return affordable(cost)


def chain_join(dirs, base, s, e, fwd, L):
    # 与相邻块交界的边由后种完的一侧补一次交换。
    nb = -1
    if fwd and e < L:
        nb = e
        cur = e - 1
    if not fwd and s > 0:
        nb = s - 1
        cur = s
    if nb >= 0:
        pos = chain_cells[cur]
        go(pos//16, pos%16)
        d = sp_dir(dirs, base, cur, nb)
        if measure(d)==None:
            return False
        lo = cur
        vlo = measure()
        vhi = measure(d)
        if nb < cur:
            lo = nb
            vlo = vhi
            vhi = measure()
        if edge_asc(dirs, base, lo) != (vlo <= vhi) and vlo != vhi:  # ty: ignore[unsupported-operator]  已播种的相邻仙人掌大小均为整数。
            swap(d)
    return True


FINAL_MAZE_WEIRD = 650000
PIPE_WORLD = 16
PIPE_DRONES = 16
PIPE_P = 4
PIPE_H = 4
PIPE_M = 12
PIPE_DIRS = [North, East, South, West]
PIPE_BACK = [2, 3, 0, 1]
PIPE_COST = 128
PIPE_GOLD = 0
PIPE_STOP = 0


def pipeline_gold(target):
    global PIPE_GOLD
    global PIPE_STOP
    PIPE_GOLD = target
    PIPE_STOP = get_time() + 95
    start_ws = num_items(Items.Weird_Substance)
    cells = pipeline_make_cells()

    hit_set = set()
    hit_set.add(None)
    for ci in range(PIPE_M):
        hit_set.add(cells[ci])

    dx_list = [0, 1, 0, -1]
    dy_list = [1, 0, -1, 0]
    for ci in range(PIPE_P + PIPE_H, PIPE_M):
        cx, cy = cells[ci]
        for d in range(4):
            nx = cx + dx_list[d]
            ny = cy + dy_list[d]
            if nx >= 0 and nx < PIPE_WORLD and ny >= 0 and ny < PIPE_WORLD:
                hit_set.add((nx, ny))

    clear()
    began = get_time()
    # 每座新迷宫通过正常收获结算。错过的宫直接清场。
    pipeline_deploy(0, PIPE_DRONES, cells, hit_set, start_ws, True)
    quick_print("maze_pipeline", began, get_time(), num_items(Items.Gold), start_ws - num_items(Items.Weird_Substance))
    return num_items(Items.Gold) >= PIPE_GOLD


def pipeline_make_cells():
    return [(1, 1), (14, 1), (1, 14), (14, 14), (3, 5), (12, 5), (3, 10), (12, 10), (0, 0), (15, 0), (0, 15), (15, 15)]


def pipeline_go_empty(tx, ty):
    dx = (tx - get_pos_x()) % PIPE_WORLD
    if dx <= PIPE_WORLD // 2:
        for _ in range(dx):
            move(East)
    else:
        for _ in range(PIPE_WORLD - dx):
            move(West)
    dy = (ty - get_pos_y()) % PIPE_WORLD
    if dy <= PIPE_WORLD // 2:
        for _ in range(dy):
            move(North)
    else:
        for _ in range(PIPE_WORLD - dy):
            move(South)


def pipeline_deploy(lo, hi, cells, hit_set, start_ws, root=False):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(pipeline_deploy, mid, hi, cells, hit_set, start_ws)
        if h == None:
            break
        handles.append(h)
        hi = mid
    pipeline_run_drone(lo, cells, hit_set, start_ws)
    if root and pipeline_done():
        clear()
        return
    for h in handles:
        wait_for(h)


def pipeline_return_home(back_dir):
    tries = 0
    while not move(back_dir):
        if pipeline_done():
            return
        tries += 1
        if tries >= 20:
            harvest()
            tries = 0


def pipeline_run_drone(my_id, cells, hit_set, start_ws):
    if my_id < PIPE_P:
        role = 0
        idx = my_id
        cx, cy = cells[idx]
    elif my_id < 2 * PIPE_P:
        role = 1
        idx = my_id - PIPE_P
        cx, cy = cells[idx]
    elif my_id < 2 * PIPE_P + PIPE_H:
        role = 2
        idx = my_id - 2 * PIPE_P
        cx, cy = cells[PIPE_P + idx]
    else:
        role = 3
        idx = my_id - 2 * PIPE_P - PIPE_H
        cx, cy = cells[PIPE_P + PIPE_H + idx]

    pipeline_go_empty(cx, cy)

    if get_entity_type() == None:
        plant(Entities.Grass)
    use_item(Items.Weird_Substance, 1)
    base_ws = start_ws - PIPE_DRONES
    # 异物先作为到位信号，之后每少一笔建宫费就进入下一座。
    while num_items(Items.Weird_Substance) > base_ws:
        if get_time() >= PIPE_STOP:
            return

    if role == 0:
        # 种植机 idx (0..PIPE_P-1)
        step_ws = PIPE_P * PIPE_COST
        target_ws = base_ws - idx * PIPE_COST
        if idx == 0:
            plant(Entities.Bush)
            target_ws -= step_ws

        while not pipeline_done():
            near_ws = target_ws + PIPE_COST
            while num_items(Items.Weird_Substance) > near_ws:
                if get_entity_type() == Entities.Treasure:
                    harvest()
                    if pipeline_done():
                        return
                if pipeline_done():
                    return
                for _ in range(4):
                    pass
            while num_items(Items.Weird_Substance) > target_ws:
                if get_entity_type() == Entities.Treasure:
                    harvest()
                    if pipeline_done():
                        return
                if num_items(Items.Weird_Substance) <= target_ws:
                    break
                if num_items(Items.Weird_Substance) <= target_ws:
                    break
                if pipeline_done():
                    return
            if get_entity_type() == Entities.Treasure:
                harvest()
                if pipeline_done():
                    return
            while not plant(Entities.Bush):
                if plant(Entities.Bush):
                    break
                if plant(Entities.Bush):
                    break
                if plant(Entities.Bush):
                    break
                if plant(Entities.Bush):
                    break
                if plant(Entities.Bush):
                    break
                if plant(Entities.Bush):
                    break
                if pipeline_done():
                    return
            target_ws -= step_ws

    elif role == 1:
        # 生成机 idx (0..PIPE_P-1)
        while not pipeline_done():
            while get_entity_type() != Entities.Bush:
                if get_entity_type() == Entities.Bush:
                    break
                if get_entity_type() == Entities.Bush:
                    break
                if get_entity_type() == Entities.Bush:
                    break
                if get_entity_type() == Entities.Bush:
                    break
                if get_entity_type() == Entities.Bush:
                    break
                if get_entity_type() == Entities.Bush:
                    break
                if pipeline_done():
                    return
            use_item(Items.Weird_Substance, PIPE_COST)

    elif role == 2:
        # 错失收割机 idx (0..PIPE_H-1)
        my_pos = (cx, cy)
        my_hit = set(hit_set)
        my_hit.remove(my_pos)

        miss_step = PIPE_H * PIPE_COST
        next_miss_ws = base_ws - (idx + 1) * PIPE_COST

        while not pipeline_done():
            near_ws = next_miss_ws + PIPE_COST
            while num_items(Items.Weird_Substance) > near_ws:
                if get_entity_type() == Entities.Treasure:
                    harvest()
                    if pipeline_done():
                        return
                if pipeline_done():
                    return
                for _ in range(4):
                    pass
            if get_entity_type() == Entities.Treasure:
                harvest()
                if pipeline_done():
                    return
            while num_items(Items.Weird_Substance) > next_miss_ws:
                if num_items(Items.Weird_Substance) <= next_miss_ws:
                    break
                if num_items(Items.Weird_Substance) <= next_miss_ws:
                    break
                if num_items(Items.Weird_Substance) <= next_miss_ws:
                    break
                if num_items(Items.Weird_Substance) <= next_miss_ws:
                    break
                if num_items(Items.Weird_Substance) <= next_miss_ws:
                    break
                if get_entity_type() == Entities.Treasure:
                    harvest()
                if pipeline_done():
                    return
            if measure() not in my_hit:
                harvest()
            next_miss_ws -= miss_step

    else:
        # 纯狙击机 idx (0..PIPE_F-1)：覆盖 d=0 与开放 d=1
        my_d1 = {}
        dx_list = [0, 1, 0, -1]
        dy_list = [1, 0, -1, 0]
        for d in range(4):
            nx = cx + dx_list[d]
            ny = cy + dy_list[d]
            if nx >= 0 and nx < PIPE_WORLD and ny >= 0 and ny < PIPE_WORLD:
                my_d1[(nx, ny)] = d

        last_ws = base_ws
        while not pipeline_done():
            cur_ws = num_items(Items.Weird_Substance)
            if cur_ws < last_ws:
                last_ws = cur_ws
                if get_entity_type() == Entities.Treasure:
                    harvest()
                    continue
                t = measure()
                if t in my_d1:
                    d = my_d1[t]
                    if can_move(PIPE_DIRS[d]):
                        move(PIPE_DIRS[d])
                        harvest()
                        pipeline_return_home(PIPE_DIRS[PIPE_BACK[d]])
                    else:
                        harvest()
            else:
                if get_entity_type() == Entities.Treasure:
                    harvest()
                else:
                    for _ in range(3):
                        pass



def pipeline_done():
    return num_items(Items.Gold) >= PIPE_GOLD or num_items(Items.Weird_Substance) <= PIPE_COST * 4 or get_time() >= PIPE_STOP


if __name__ == "__main__":
    lb_fastest_reset()
