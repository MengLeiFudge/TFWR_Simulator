from __builtins__ import *
# 完整轮时间：本地游戏随机 12 轮均值 26:51.031（12/12 达标，95% 自适应区间半宽 33.176 秒）。
# 小迷宫沿用 zzlg-git 的独立收取实现。


def lb_fastest_reset():
    # 第三列保留原供料阶段编号。
    route = [
        (Unlocks.Expand, 1, 0),
        (Unlocks.Plant, 1, 1),
        (Unlocks.Speed, 1, 2),
        (Unlocks.Speed, 2, 3),
        (Unlocks.Expand, 2, 4),
        (Unlocks.Carrots, 1, 5),
        (Unlocks.Trees, 1, 6),
        (Unlocks.Watering, 1, 7),
        (Unlocks.Speed, 3, 8),
        (Unlocks.Grass, 2, 9),
        (Unlocks.Trees, 2, 10),
        (Unlocks.Grass, 3, 11),
        (Unlocks.Trees, 3, 12),
        (Unlocks.Expand, 3, 13),
        (Unlocks.Carrots, 2, 14),
        (Unlocks.Carrots, 3, 15),
        (Unlocks.Watering, 2, 16),
        (Unlocks.Speed, 4, 17),
        (Unlocks.Watering, 3, 18),
        (Unlocks.Fertilizer, 1, 19),
        (Unlocks.Expand, 4, 20),
        (Unlocks.Sunflowers, 1, 21),
        (Unlocks.Watering, 4, 22),
        (Unlocks.Grass, 4, 23),
        (Unlocks.Speed, 5, 24),
        (Unlocks.Mazes, 1, 25),
        (Unlocks.Megafarm, 1, 26),
        (Unlocks.Pumpkins, 1, 27),
        (Unlocks.Expand, 5, 28),
        (Unlocks.Pumpkins, 2, 30),
        (Unlocks.Megafarm, 2, 31),
        (Unlocks.Polyculture, 1, 32),
        (Unlocks.Carrots, 4, 29),
        (Unlocks.Pumpkins, 3, 33),
        (Unlocks.Fertilizer, 2, 34),
        (Unlocks.Trees, 4, 35),
        (Unlocks.Watering, 5, 36),
        (Unlocks.Cactus, 1, 37),
        (Unlocks.Expand, 6, 38),
        (Unlocks.Mazes, 2, 39),
        (Unlocks.Dinosaurs, 1, 40),
        (Unlocks.Polyculture, 2, 41),
        (Unlocks.Megafarm, 3, 42),
        (Unlocks.Carrots, 5, 43),
        (Unlocks.Watering, 6, 44),
        (Unlocks.Pumpkins, 4, 45),
        (Unlocks.Pumpkins, 5, 46),
        (Unlocks.Expand, 7, 47),
        (Unlocks.Fertilizer, 3, 48),
        (Unlocks.Cactus, 2, 49),
        (Unlocks.Mazes, 3, 50),
        (Unlocks.Megafarm, 4, 51),
        (Unlocks.Cactus, 3, 52),
        (Unlocks.Mazes, 4, 53),
        (Unlocks.Dinosaurs, 2, 54),
        (Unlocks.Dinosaurs, 3, 55),
        (Unlocks.Dinosaurs, 4, 56),
        (Unlocks.Dinosaurs, 5, 57),
        (Unlocks.Fertilizer, 4, 58),
        (Unlocks.Leaderboard, 1, 59),
    ]
    for index in range(len(route)):
        tech, level, supply_stage = route[index]
        if num_unlocked(tech) != level - 1:
            quick_print("wrong_level", index, tech, num_unlocked(tech))
            return
        cost = get_cost(tech)
        began = get_time()
        if not pay_materials(cost, tech, level, supply_stage) or not unlock(tech):
            quick_print("unpaid", index, tech, level, get_time(), cost, num_items(Items.Hay), num_items(Items.Wood), num_items(Items.Carrot))
            return
        quick_print("paid", index, tech, num_unlocked(tech), get_time(), num_items(Items.Hay), num_items(Items.Wood), num_items(Items.Carrot), num_items(Items.Pumpkin), num_items(Items.Weird_Substance), num_items(Items.Gold), num_items(Items.Cactus), num_items(Items.Bone), num_items(Items.Power))
        quick_print("reset_order", index + 1, supply_stage + 1, get_time() - began, num_items(Items.Water), num_items(Items.Fertilizer))
        if tech == Unlocks.Sunflowers and not ensure_power(100):
            return


def pay_materials(cost, tech, level, i):
    # 8×8 现有南瓜田同时供应相邻两笔采购及 12×12 第一田的仙人掌种子。
    if tech == Unlocks.Cactus and level == 1:
        if not ensure_power(260) or not pumpkin_stock(get_cost(Unlocks.Cactus)[Items.Pumpkin] + get_cost(Unlocks.Expand)[Items.Pumpkin] + 288):
            return False
    if tech == Unlocks.Expand and level == 7:
        if not pumpkin_stock(cost[Items.Pumpkin] + get_cost(Unlocks.Cactus)[Items.Pumpkin]):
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
            if num_items(Items.Fertilizer) >= max_drones():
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


# 方向表与分带改自 9d7e489 恐龙母版。
def run_dinosaur_chase_loop(size, cactus_floor, safe_cycle=False):
    # 由 bones_stock 换帽与结算。本核只控制蛇的移动。
    if safe_cycle or size == 4:
        dino_small_safe(size, cactus_floor)
        return
    if size == 16:
        config = dino_small_tables_16
        switch, maximum = (136, 6)
    elif size == 12:
        config = dino_small_tables_12
        switch, maximum = (72, 4)
    elif size == 10:
        config = dino_small_tables_10
        switch, maximum = (60, 2)
    else:
        return
    goal = size * size - 1
    if cactus_floor >= 0:
        fee = get_cost(Entities.Apple)[Items.Cactus]
        goal = min(goal, (num_items(Items.Cactus) - cactus_floor) // fee)
    if goal <= 0:
        return
    last = size - 1
    pair_width = size * 2
    band_count = size // 2
    policy, unwind, pairs, walks, positions, best, numbers, run_codes, rim, next_north, next_west = config()
    c = 0
    eaten = 0
    ac = 0

    while True:
        if c == ac:
            eaten += 1
            target = measure()
            if target == None:
                return
            ax, ay = target
            ac = ax + size * ay
            row = policy[ac]
            if eaten >= switch or eaten == goal:
                break
        direction, stride, fallback, alternate = pairs[row[c]]

        if move(direction):
            c += stride
        elif move(fallback):
            c += alternate
        else:
            return
    # 连续沿固定主环走过整条蛇身后，才允许重排头尾间的空带。
    if eaten > 1 and eaten < goal:
        unwound = 0
        while c != 0 or unwound < eaten + 2:
            if c == ac:
                eaten += 1
                if eaten == goal:
                    direction, stride, fallback, alternate = pairs[unwind[c]]
                    if not move(direction):
                        move(fallback)
                    return
                target = measure()
                if target == None:
                    return
                ax, ay = target
                ac = ax + ay * size
            direction, stride, fallback, alternate = pairs[unwind[c]]
            if move(direction):
                c += stride
                unwound += 1
            elif move(fallback):
                c += alternate
                unwound = 0
            else:
                return

    # 分带路径保持两个端点和全部格子。整段位于头尾之间的前向空弧时才重排。
    if eaten == goal:
        direction, stride, fallback, alternate = pairs[policy[ac][c]]
        if not move(direction):
            move(fallback)
        return
    sizes = []
    selected = []
    for _ in range(band_count):
        sizes.append(2)
        selected.append(0)
    ac, eaten = dino_small_band(size, goal, rim, "", 0, 0, ac, eaten, last, numbers, run_codes)
    while eaten < goal:
        tooth = 0
        while tooth < band_count and eaten < goal:
            anchor = tooth * pair_width
            height = sizes[tooth]
            free = size * size - 1 - eaten
            if height * last - 1 <= free:
                target = ac
                if ac == anchor + 1 and eaten + 1 < goal:
                    preview = measure()
                    if preview == None:
                        return
                    ax, ay = preview
                    target = ax + ay * size
                wanted = 2
                if target % size != 0:
                    wanted = 2 * ((target - anchor) // pair_width + 1)
                limit = (free + 1) // (2 * last) * 2
                if limit > maximum:
                    limit = maximum
                if limit > (band_count - tooth) * 2:
                    limit = (band_count - tooth) * 2
                if wanted > limit or wanted <= 0:
                    wanted = 2
                span = height
                while span < wanted:
                    span += sizes[tooth + span // 2]
                if span <= limit:
                    offset = 0
                    while offset < span // 2:
                        sizes[tooth + offset] = 2
                        selected[tooth + offset] = 0
                        offset += 1
                    height = wanted
                    sizes[tooth] = height
                    local = target - anchor
                    if local >= 0 and local < height * size:
                        selected[tooth] = numbers[best[height // 2 - 1][local]]
            index = height // 2 - 1
            choice = selected[tooth]
            tooth += height // 2
            closing = next_north
            if tooth == band_count:
                closing = next_west
            ac, eaten = dino_small_band(size, goal, walks[index][choice] + closing, positions[index][choice], anchor, height, ac, eaten, 0, numbers, run_codes)
        if eaten < goal:
            ac, eaten = dino_small_band(size, goal, rim, "", 0, 0, ac, eaten, 0, numbers, run_codes)


def dino_small_offset(size, ac, anchor, height, positions, end, numbers):
    last = size - 1
    if height == 0:
        if ac % size == 0:
            return last - ac // size
    else:
        local = ac - anchor
        if local >= 0 and local < height * size and ac % size != 0:
            return numbers[positions[local]]
    return end


def dino_small_band(size, goal, walk, positions, anchor, height, ac, eaten, at, numbers, run_codes):
    end = height * (size - 1)
    if height == 0:
        end = size
    stop = dino_small_offset(size, ac, anchor, height, positions, end, numbers)
    run_end = 0
    for code in walk:
        direction, steps = run_codes[code]
        run_end += steps
        if run_end <= at:
            continue
        while stop < run_end:
            if not dino_small_straight(direction, stop - at):
                return ac, goal
            at = stop
            eaten += 1
            if eaten == goal:
                move(direction)
                return ac, eaten
            preview = measure()
            if preview == None:
                return ac, goal
            ax, ay = preview
            ac = ax + ay * size
            stop = dino_small_offset(size, ac, anchor, height, positions, end, numbers)
        if not dino_small_straight(direction, run_end - at):
            return ac, goal
        at = run_end
    return ac, eaten


def dino_small_straight(direction, steps):
    while steps >= 8:
        if not (move(direction) and move(direction) and move(direction) and move(direction) and move(direction) and move(direction) and move(direction) and move(direction)):
            return False
        steps -= 8
    if steps >= 4:
        if not (move(direction) and move(direction) and move(direction) and move(direction)):
            return False
        steps -= 4
    if steps >= 2:
        if not (move(direction) and move(direction)):
            return False
        steps -= 2
    return steps == 0 or move(direction)


def dino_small_safe(size, cactus_floor):
    # 固定哈密顿环为补单和重试保底，在原点起步，沿首列返回。
    path = []
    for y in range(size):
        step = East
        if y % 2:
            step = West
        count = size - 2
        if y == 0 or y == size - 1:
            count = size - 1
        for _ in range(count):
            path.append(step)
        if y < size - 1:
            path.append(North)
    for _ in range(size - 1):
        path.append(South)
    while True:
        for direction in path:
            if not move(direction):
                return
            if cactus_floor >= 0 and num_items(Items.Cactus) <= cactus_floor:
                return



def dino_small_tables_10():
    policy = [
        '3030303030567676767642404040405676565656424240404056767656564242424040567676765642424242405676767676',
        '3030303030567676767642404040405676565656424240404056767656564242424040567676765642424242405676767676',
        '3230303030515676767642424040405656765656324242404056567676563242424240565676767632424242405656767676',
        '3230303030515676767642424040405656765656324242404056567676563242424240565676767632424242405656767676',
        '3232303030515156767642424240405156567656423242424056565676763232424240565656767632324242405656567676',
        '3232303030515156767642424240405156567656423242424056565676763232424240565656767632324242405656567676',
        '3232323030515151567642424242405151565676424232424051565656764232324240565656567632323242405656565676',
        '3232323030515151567642424242405151565676424232424051565656764232324240565656567632323242405656565676',
        '3232323230515151515642424242405151515656424242324051515656564242323240515656565642323232405656565656',
        '3232323230515151515642424242405151515656424242324051515656564242323240515656565642323232405656565656',
        '3030303030567676767640404040405656565656424040404056765656564242404040567676565642424240405676767656',
        '3030303030517676767642404040405656565656324240404056567656563242424040565676765632424242405656767676',
        '3030303030515676767632404040405656565656324240404056567656563242424040565676765632424242405656767676',
        '3230303030515176767642424040405156565656423242404056565676563232424240565656767632324242405656567676',
        '3030303030515156767632324040405156565656423242404056565676563232424240565656767632324242405656567676',
        '3232303030515151767642424240405151565656424232424051565656764232324240565656567632323242405656565676',
        '3030303030515151567632323240405151565656424232424051565656764232324240565656567632323242405656565676',
        '3232323030515151517642424242405151515656424242324051515656564242323240515656565642323232405656565656',
        '3030303030515151515632323232405151515656424242324051515656564242323240515656565642323232405656565656',
        '3232323230515151515642424242405151515156424242424051515156564242423240515156565642423232405656565656',
        '3030303030517171717130404040405676767676424040404056765656564242404040567676565642424240405676767656',
        '3030303030517676767630404040405656565656424040404056765656564242404040567676565642424240405676767656',
        '3030303030517171717132404040405156767676424240404056567656563242424040565676765632424242405656767676',
        '3030303030515176767632304040405156565656424240404056567656563242424040565676765632424242405656767676',
        '3030303030515171717132324040405151567676424242404051565676564232424240565656767632324242405656567676',
        '3030303030515151767632323040405151565656424242404051565676564232424240565656767632324242405656567676',
        '3030303030515151717132323240405151515676424242424051515656764242324240515656567642323242405656565676',
        '3030303030515151517632323230405151515656424242424051515656764242324240515656567642323242405656565676',
        '3030303030515151517132323232405151515156424242424051515156564242423240515156565642423232405656565656',
        '3030303030515151515132323232305151515156424242424051515156564242423240515156565642423232405656565656',
        '3030303030517171717130404040405676767676404040404056565656564240404040567656565642424040405676765656',
        '3030303030517171717130404040405176767676424040404056565656563242404040565676565632424240405656767656',
        '3230303030517171717130304040405156767676324040404056565656563242404040565676565632424240405656767656',
        '3230303030517171717132304040405151767676424240404051565656564232424040565656765632324242405656567676',
        '3032303030515171717130303040405151567676323240404051565656564232424040565656765632324242405656567676',
        '3032303030515171717132323040405151517676424242404051515656564242324240515656567642323242405656565676',
        '3030323030515151717130303030405151515676323232404051515656564242324240515656567642323242405656565676',
        '3030323030515151717132323230405151515176424242424051515156564242423240515156565642423232405656565656',
        '3030303230515151517130303030305151515156323232324051515156564242423240515156565642423232405656565656',
        '3030303230515151517132323232305151515156424242424051515151564242424240515151565642424232405656565656',
        '3030303030517171717130404040405171717171304040404056767676764240404040567656565642424040405676765656',
        '3030303030517671717130304040405176767676304040404056565656564240404040567656565642424040405676765656',
        '3030303030517671717130304040405171717171324040404051567676764242404040565676565632424240405656767656',
        '3230303030517176717130303040405151767676323040404051565656564242404040565676565632424240405656767656',
        '3230303030517176717130303040405151717171323240404051515676764242424040515656765642324242405656567676',
        '3032303030515171767130303030405151517676323230404051515656564242424040515656765642324242405656567676',
        '3032303030515171767130303030405151517171323232404051515156764242424240515156567642423242405656565676',
        '3030323030515151717630303030305151515176323232304051515156564242424240515156567642423242405656565676',
        '3030323030515151717630303030305151515171323232324051515151564242424240515151565642424232405656565656',
        '3030303230515151517130303030305151515151323232323051515151564242424240515151565642424232405656565656',
        '3030303030517671717130304040405171717171304040404056767676764040404040565656565642404040405676565656',
        '3030303030517671717130304040405171717171304040404051767676764240404040565656565632424040405656765656',
        '3230303030517176717132303040405171717171303040404051567676763240404040565656565632424040405656765656',
        '3230303030517176717132303040405171717171323040404051517676764242404040515656565642324240405656567656',
        '3232303030517171767130323030405151717171303030404051515676763232404040515656565642324240405656567656',
        '3232303030517171767130323030405151717171323230404051515176764242424040515156565642423242405656565676',
        '3032323030515171717630303230305151517171303030304051515156763232324040515156565642423242405656565676',
        '3032323030515171717630303230305151517171323232304051515151764242424240515151565642424232405656565656',
        '3030323230515151717130303032305151515171303030303051515151563232323240515151565642424232405656565656',
        '3030323230515151717130303032305151515171323232323051515151564242424240515151515642424242405656565656',
        '3030303030517671717130304040405171717171304040404051717171713040404040567676767642404040405676565656',
        '3030303030517676717130303040405176717171303040404051767676763040404040565656565642404040405676565656',
        '3030303030517676717130303040405176717171303040404051717171713240404040515676767642424040405656765656',
        '3230303030517176767132303030405171767171303030404051517676763230404040515656565642424040405656765656',
        '3230303030517176767132303030405171767171303030404051517171713232404040515156767642424240405656567656',
        '3232303030517171767630323030305151717671303030304051515176763232304040515156565642424240405656567656',
        '3232303030517171767630323030305151717671303030304051515171713232324040515151567642424242405656565676',
        '3032323030515171717630303230305151517176303030303051515151763232323040515151565642424242405656565676',
        '3032323030515171717630303230305151517176303030303051515151713232323240515151515642424242405656565656',
        '3030323230515151717130303032305151515171303030303051515151513232323230515151515642424242405656565656',
        '3030303030517676717130303040405176717171303040404051717171713040404040567676767640404040405656565656',
        '3030303030517676717130303040405176717171303040404051717171713040404040517676767642404040405656565656',
        '3230303030517176767132303030405171767171323030404051717171713030404040515676767632404040405656565656',
        '3230303030517176767132303030405171767171323030404051717171713230404040515176767642424040405656565656',
        '3232303030517171767632323030305171717671303230304051517171713030304040515156767632324040405656565656',
        '3232303030517171767632323030305171717671303230304051517171713232304040515151767642424240405656565656',
        '3232323030517171717630323230305151717176303032303051515171713030303040515151567632323240405656565656',
        '3232323030517171717630323230305151717176303032303051515171713232323040515151517642424242405656565656',
        '3032323230515171717130303232305151517171303030323051515151713030303030515151515632323232405656565656',
        '3032323230515171717130303232305151517171303030323051515151713232323230515151515642424242405656565656',
        '3030303030517676717130303040405176717171303040404051717171713040404040517171717130404040405676767676',
        '3030303030517676767130303030405176767171303030404051767171713030404040517676767630404040405656565656',
        '3030303030517676767130303030405176767171303030404051767171713030404040517171717132404040405656767676',
        '3230303030517176767632303030305171767671323030304051717671713030304040515176767632304040405656565656',
        '3230303030517176767632303030305171767671323030304051717671713030304040515171717132324040405656567676',
        '3232303030517171767632323030305171717676303230303051517176713030303040515151767632323040405656565656',
        '3232303030517171767632323030305171717676303230303051517176713030303040515151717132323240405656565676',
        '3232323030517171717630323230305151717176303032303051515171763030303030515151517632323230405656565656',
        '3232323030517171717630323230305151717176303032303051515171763030303030515151517132323232405656565656',
        '3032323230515171717130303232305151517171303030323051515151713030303030515151515132323232305656565656',
        '3030303030517676767130303030405176767171303030404051767171713030404040517171717130404040405676767676',
        '3030303030517676767130303030405176767171303030404051767171713030404040517171717130404040405676767676',
        '3230303030517176767632303030305171767671323030304051717671713230304040517171717132304040405656767676',
        '3230303030517176767632303030305171767671323030304051717671713230304040517171717132304040405656767676',
        '3232303030517171767632323030305171717676323230303051717176713032303040515171717132323040405656567676',
        '3232303030517171767632323030305171717676323230303051717176713032303040515171717132323040405656567676',
        '3232323030517171717632323230305171717176303232303051517171763030323030515151717132323230405656565676',
        '3232323030517171717632323230305171717176303232303051517171763030323030515151717132323230405656565676',
        '3232323230517171717130323232305151717171303032323051515171713030303230515151517132323232305656565656',
        '3232323230517171717130323232305151717171303032323051515171713030303230515151517132323232305656565656'
    ]
    walks = [
        ['儑儀儥']
    ]
    positions = [
        ['一一丁丂七丄丅丆万丈一丑丐丏与不丌下上三']
    ]
    best = [
        '一一一一一一一一一一一一一一一一一一一一'
    ]
    numbers = {'一': 0, '丁': 1, '丂': 2, '七': 3, '丄': 4, '丅': 5, '丆': 6, '万': 7, '丈': 8, '三': 9, '上': 10, '下': 11, '丌': 12, '不': 13, '与': 14, '丏': 15, '丐': 16, '丑': 17, '丒': 18, '专': 19}
    run_codes = {'儀': (North, 1), '儊': (East, 1), '儑': (East, 8), '儜': (South, 9), '儞': (West, 1), '儥': (West, 8)}
    return policy, '3232323230517676767642323232305176767676423232323051767676764232323230517676767642323232305676767676', {'0': (North, 10, East, 1), '1': (North, 10, West, -1), '2': (East, 1, North, 10), '3': (East, 1, South, -10), '4': (South, -10, East, 1), '5': (South, -10, West, -1), '6': (West, -1, North, 10), '7': (West, -1, South, -10)}, walks, positions, best, numbers, run_codes, '儜儊', '儀', '儞'


def dino_small_tables_12():
    policy = [
        '303030303030567676767676424040404040567656565656424240404040567676565656424242404040567676765656424242424040567676767656424242424240567676767676',
        '303030303030567676767676424040404040567656565656424240404040567676565656424242404040567676765656424242424040567676767656424242424240567676767676',
        '323030303030515676767676424240404040565676565656324242404040565676765656324242424040565676767656324242424240565676767676324242424240565676767676',
        '323030303030515676767676424240404040565676565656324242404040565676765656324242424040565676767656324242424240565676767676324242424240565676767676',
        '323230303030515156767676424242404040515656765656423242424040565656767656323242424240565656767676323242424240565656767676323242424240565656767676',
        '323230303030515156767676424242404040515656765656423242424040565656767656323242424240565656767676323242424240565656767676323242424240565656767676',
        '323232303030515151567676424242424040515156567656424232424240515656567676423232424240565656567676323232424240565656567676323232424240565656567676',
        '323232303030515151567676424242424040515156567656424232424240515656567676423232424240565656567676323232424240565656567676323232424240565656567676',
        '323232323030515151515676424242424240515151565676424242324240515156565676424232324240515656565676423232324240565656565676323232324240565656565676',
        '323232323030515151515676424242424240515151565676424242324240515156565676424232324240515656565676423232324240565656565676323232324240565656565676',
        '323232323230515151515156424242424240515151515656424242423240515151565656424242323240515156565656424232323240515656565656423232323240565656565656',
        '323232323230515151515156424242424240515151515656424242423240515151565656424242323240515156565656424232323240515656565656423232323240565656565656',
        '303030303030567676767676404040404040565656565656424040404040567656565656424240404040567676565656424242404040567676765656424242424040567676767656',
        '303030303030517676767676424040404040565656565656324240404040565676565656324242404040565676765656324242424040565676767656324242424240565676767676',
        '303030303030515676767676324040404040565656565656324240404040565676565656324242404040565676765656324242424040565676767656324242424240565676767676',
        '323030303030515176767676424240404040515656565656423242404040565656765656323242424040565656767656323242424240565656767676323242424240565656767676',
        '303030303030515156767676323240404040515656565656423242404040565656765656323242424040565656767656323242424240565656767676323242424240565656767676',
        '323230303030515151767676424242404040515156565656424232424040515656567656423232424240565656567676323232424240565656567676323232424240565656567676',
        '303030303030515151567676323232404040515156565656424232424040515656567656423232424240565656567676323232424240565656567676323232424240565656567676',
        '323232303030515151517676424242424040515151565656424242324240515156565676424232324240515656565676423232324240565656565676323232324240565656565676',
        '303030303030515151515676323232324040515151565656424242324240515156565676424232324240515656565676423232324240565656565676323232324240565656565676',
        '323232323030515151515176424242424240515151515656424242423240515151565656424242323240515156565656424232323240515656565656423232323240565656565656',
        '303030303030515151515156323232323240515151515656424242423240515151565656424242323240515156565656424232323240515656565656423232323240565656565656',
        '323232323230515151515156424242424240515151515156424242424240515151515656424242423240515151565656424242323240515156565656424232323240565656565656',
        '303030303030517171717171304040404040567676767676424040404040567656565656424240404040567676565656424242404040567676765656424242424040567676767656',
        '303030303030517676767676304040404040565656565656424040404040567656565656424240404040567676565656424242404040567676765656424242424040567676767656',
        '303030303030517171717171324040404040515676767676424240404040565676565656324242404040565676765656324242424040565676767656324242424240565676767676',
        '303030303030515176767676323040404040515656565656424240404040565676565656324242404040565676765656324242424040565676767656324242424240565676767676',
        '303030303030515171717171323240404040515156767676424242404040515656765656423242424040565656767656323242424240565656767676323242424240565656767676',
        '303030303030515151767676323230404040515156565656424242404040515656765656423242424040565656767656323242424240565656767676323242424240565656767676',
        '303030303030515151717171323232404040515151567676424242424040515156567656424232424240515656567676423232424240565656567676323232424240565656567676',
        '303030303030515151517676323232304040515151565656424242424040515156567656424232424240515656567676423232424240565656567676323232424240565656567676',
        '303030303030515151517171323232324040515151515676424242424240515151565676424242324240515156565676424232324240515656565676423232324240565656565676',
        '303030303030515151515176323232323040515151515656424242424240515151565676424242324240515156565676424232324240515656565676423232324240565656565676',
        '303030303030515151515171323232323240515151515156424242424240515151515656424242423240515151565656424242323240515156565656424232323240565656565656',
        '303030303030515151515151323232323230515151515156424242424240515151515656424242423240515151565656424242323240515156565656424232323240565656565656',
        '303030303030517171717171304040404040567676767676404040404040565656565656424040404040567656565656424240404040567676565656424242404040567676765656',
        '303030303030517171717171304040404040517676767676424040404040565656565656324240404040565676565656324242404040565676765656324242424040565676767656',
        '323030303030517171717171303040404040515676767676324040404040565656565656324240404040565676565656324242404040565676765656324242424040565676767656',
        '323030303030517171717171323040404040515176767676424240404040515656565656423242404040565656765656323242424040565656767656323242424240565656767676',
        '303230303030515171717171303030404040515156767676323240404040515656565656423242404040565656765656323242424040565656767656323242424240565656767676',
        '303230303030515171717171323230404040515151767676424242404040515156565656424232424040515656567656423232424240565656567676323232424240565656567676',
        '303032303030515151717171303030304040515151567676323232404040515156565656424232424040515656567656423232424240565656567676323232424240565656567676',
        '303032303030515151717171323232304040515151517676424242424040515151565656424242324240515156565676424232324240515656565676423232324240565656565676',
        '303030323030515151517171303030303040515151515676323232324040515151565656424242324240515156565676424232324240515656565676423232324240565656565676',
        '303030323030515151517171323232323040515151515176424242424240515151515656424242423240515151565656424242323240515156565656424232323240565656565656',
        '303030303230515151515171303030303030515151515156323232323240515151515656424242423240515151565656424242323240515156565656424232323240565656565656',
        '303030303230515151515171323232323230515151515156424242424240515151515156424242424240515151515656424242423240515151565656424242323240565656565656',
        '303030303030517171717171304040404040517171717171304040404040567676767676424040404040567656565656424240404040567676565656424242404040567676765656',
        '303030303030517671717171303040404040517676767676304040404040565656565656424040404040567656565656424240404040567676565656424242404040567676765656',
        '303030303030517671717171303040404040517171717171324040404040515676767676424240404040565676565656324242404040565676765656324242424040565676767656',
        '323030303030517176717171303030404040515176767676323040404040515656565656424240404040565676565656324242404040565676765656324242424040565676767656',
        '323030303030517176717171303030404040515171717171323240404040515156767676424242404040515656765656423242424040565656767656323242424240565656767676',
        '303230303030515171767171303030304040515151767676323230404040515156565656424242404040515656765656423242424040565656767656323242424240565656767676',
        '303230303030515171767171303030304040515151717171323232404040515151567676424242424040515156567656424232424240515656567676423232424240565656567676',
        '303032303030515151717671303030303040515151517676323232304040515151565656424242424040515156567656424232424240515656567676423232424240565656567676',
        '303032303030515151717671303030303040515151517171323232324040515151515676424242424240515151565676424242324240515156565676424232324240565656565676',
        '303030323030515151517176303030303030515151515176323232323040515151515656424242424240515151565676424242324240515156565676424232324240565656565676',
        '303030323030515151517176303030303030515151515171323232323240515151515156424242424240515151515656424242423240515151565656424242323240565656565656',
        '303030303230515151515171303030303030515151515151323232323230515151515156424242424240515151515656424242423240515151565656424242323240565656565656',
        '303030303030517671717171303040404040517171717171304040404040567676767676404040404040565656565656424040404040567656565656424240404040567676565656',
        '303030303030517671717171303040404040517171717171304040404040517676767676424040404040565656565656324240404040565676565656324242404040565676765656',
        '323030303030517176717171323030404040517171717171303040404040515676767676324040404040565656565656324240404040565676565656324242404040565676765656',
        '323030303030517176717171323030404040517171717171323040404040515176767676424240404040515656565656423242404040565656765656323242424040565656767656',
        '323230303030517171767171303230304040515171717171303030404040515156767676323240404040515656565656423242404040565656765656323242424040565656767656',
        '323230303030517171767171303230304040515171717171323230404040515151767676424242404040515156565656424232424040515656567656423232424240565656567676',
        '303232303030515171717671303032303040515151717171303030304040515151567676323232404040515156565656424232424040515656567656423232424240565656567676',
        '303232303030515171717671303032303040515151717171323232304040515151517676424242424040515151565656424242324240515156565676424232324240565656565676',
        '303032323030515151717176303030323030515151517171303030303040515151515676323232324040515151565656424242324240515156565676424232324240565656565676',
        '303032323030515151717176303030323030515151517171323232323040515151515176424242424240515151515656424242423240515151565656424242323240565656565656',
        '303030323230515151517171303030303230515151515171303030303030515151515156323232323240515151515656424242423240515151565656424242323240565656565656',
        '303030323230515151517171303030303230515151515171323232323230515151515156424242424240515151515156424242424240515151515656424242423240565656565656',
        '303030303030517671717171303040404040517171717171304040404040517171717171304040404040567676767676424040404040567656565656424240404040567676565656',
        '303030303030517676717171303030404040517671717171303040404040517676767676304040404040565656565656424040404040567656565656424240404040567676565656',
        '303030303030517676717171303030404040517671717171303040404040517171717171324040404040515676767676424240404040565676565656324242404040565676765656',
        '323030303030517176767171323030304040517176717171303030404040515176767676323040404040515656565656424240404040565676565656324242404040565676765656',
        '323030303030517176767171323030304040517176717171303030404040515171717171323240404040515156767676424242404040515656765656423242424040565656767656',
        '323230303030517171767671303230303040515171767171303030304040515151767676323230404040515156565656424242404040515656765656423242424040565656767656',
        '323230303030517171767671303230303040515171767171303030304040515151717171323232404040515151567676424242424040515156567656424232424240565656567676',
        '303232303030515171717676303032303030515151717671303030303040515151517676323232304040515151565656424242424040515156567656424232424240565656567676',
        '303232303030515171717676303032303030515151717671303030303040515151517171323232324040515151515676424242424240515151565676424242324240565656565676',
        '303032323030515151717176303030323030515151517176303030303030515151515176323232323040515151515656424242424240515151565676424242324240565656565676',
        '303032323030515151717176303030323030515151517176303030303030515151515171323232323240515151515156424242424240515151515656424242423240565656565656',
        '303030323230515151517171303030303230515151515171303030303030515151515151323232323230515151515156424242424240515151515656424242423240565656565656',
        '303030303030517676717171303030404040517671717171303040404040517171717171304040404040567676767676404040404040565656565656424040404040567656565656',
        '303030303030517676717171303030404040517671717171303040404040517171717171304040404040517676767676424040404040565656565656324240404040565676565656',
        '323030303030517176767171323030304040517176717171323030404040517171717171303040404040515676767676324040404040565656565656324240404040565676565656',
        '323030303030517176767171323030304040517176717171323030404040517171717171323040404040515176767676424240404040515656565656423242404040565656765656',
        '323230303030517171767671323230303040517171767171303230304040515171717171303030404040515156767676323240404040515656565656423242404040565656765656',
        '323230303030517171767671323230303040517171767171303230304040515171717171323230404040515151767676424242404040515156565656424232424040565656567656',
        '323232303030517171717676303232303030515171717671303032303040515151717171303030304040515151567676323232404040515156565656424232424040565656567656',
        '323232303030517171717676303232303030515171717671303032303040515151717171323232304040515151517676424242424040515151565656424242324240565656565676',
        '303232323030515171717176303032323030515151717176303030323030515151517171303030303040515151515676323232324040515151565656424242324240565656565676',
        '303232323030515171717176303032323030515151717176303030323030515151517171323232323040515151515176424242424240515151515656424242423240565656565656',
        '303032323230515151717171303030323230515151517171303030303230515151515171303030303030515151515156323232323240515151515656424242423240565656565656',
        '303032323230515151717171303030323230515151517171303030303230515151515171323232323230515151515156424242424240515151515156424242424240565656565656',
        '303030303030517676717171303030404040517671717171303040404040517171717171304040404040517171717171304040404040567676767676424040404040567656565656',
        '303030303030517676767171303030304040517676717171303030404040517671717171303040404040517676767676304040404040565656565656424040404040567656565656',
        '303030303030517676767171303030304040517676717171303030404040517671717171303040404040517171717171324040404040515676767676424240404040565676565656',
        '323030303030517176767671323030303040517176767171323030304040517176717171303030404040515176767676323040404040515656565656424240404040565676565656',
        '323030303030517176767671323030303040517176767171323030304040517176717171303030404040515171717171323240404040515156767676424242404040565656765656',
        '323230303030517171767676323230303030517171767671303230303040515171767171303030304040515151767676323230404040515156565656424242404040565656765656',
        '323230303030517171767676323230303030517171767671303230303040515171767171303030304040515151717171323232404040515151567676424242424040565656567656',
        '323232303030517171717676303232303030515171717676303032303030515151717671303030303040515151517676323232304040515151565656424242424040565656567656',
        '323232303030517171717676303232303030515171717676303032303030515151717671303030303040515151517171323232324040515151515676424242424240565656565676',
        '303232323030515171717176303032323030515151717176303030323030515151517176303030303030515151515176323232323040515151515656424242424240565656565676',
        '303232323030515171717176303032323030515151717176303030323030515151517176303030303030515151515171323232323240515151515156424242424240565656565656',
        '303032323230515151717171303030323230515151517171303030303230515151515171303030303030515151515151323232323230515151515156424242424240565656565656',
        '303030303030517676767171303030304040517676717171303030404040517671717171303040404040517171717171304040404040567676767676404040404040565656565656',
        '303030303030517676767171303030304040517676717171303030404040517671717171303040404040517171717171304040404040517676767676424040404040565656565656',
        '323030303030517176767671323030303040517176767171323030304040517176717171323030404040517171717171303040404040515676767676324040404040565656565656',
        '323030303030517176767671323030303040517176767171323030304040517176717171323030404040517171717171323040404040515176767676424240404040565656565656',
        '323230303030517171767676323230303030517171767671323230303040517171767171303230304040515171717171303030404040515156767676323240404040565656565656',
        '323230303030517171767676323230303030517171767671323230303040517171767171303230304040515171717171323230404040515151767676424242404040565656565656',
        '323232303030517171717676323232303030517171717676303232303030515171717671303032303040515151717171303030304040515151567676323232404040565656565656',
        '323232303030517171717676323232303030517171717676303232303030515171717671303032303040515151717171323232304040515151517676424242424040565656565656',
        '323232323030517171717176303232323030515171717176303032323030515151717176303030323030515151517171303030303040515151515676323232324040565656565656',
        '323232323030517171717176303232323030515171717176303032323030515151717176303030323030515151517171323232323040515151515176424242424240565656565656',
        '303232323230515171717171303032323230515151717171303030323230515151517171303030303230515151515171303030303030515151515156323232323240565656565656',
        '303232323230515171717171303032323230515151717171303030323230515151517171303030303230515151515171323232323230515151515156424242424240565656565656',
        '303030303030517676767171303030304040517676717171303030404040517671717171303040404040517171717171304040404040517171717171304040404040567676767676',
        '303030303030517676767671303030303040517676767171303030304040517676717171303030404040517671717171303040404040517676767676304040404040565656565656',
        '303030303030517676767671303030303040517676767171303030304040517676717171303030404040517671717171303040404040517171717171324040404040565676767676',
        '323030303030517176767676323030303030517176767671323030303040517176767171323030304040517176717171303030404040515176767676323040404040565656565656',
        '323030303030517176767676323030303030517176767671323030303040517176767171323030304040517176717171303030404040515171717171323240404040565656767676',
        '323230303030517171767676323230303030517171767676323230303030517171767671303230303040515171767171303030304040515151767676323230404040565656565656',
        '323230303030517171767676323230303030517171767676323230303030517171767671303230303040515171767171303030304040515151717171323232404040565656567676',
        '323232303030517171717676323232303030517171717676303232303030515171717676303032303030515151717671303030303040515151517676323232304040565656565656',
        '323232303030517171717676323232303030517171717676303232303030515171717676303032303030515151717671303030303040515151517171323232324040565656565676',
        '323232323030517171717176303232323030515171717176303032323030515151717176303030323030515151517176303030303030515151515176323232323040565656565656',
        '323232323030517171717176303232323030515171717176303032323030515151717176303030323030515151517176303030303030515151515171323232323240565656565656',
        '303232323230515171717171303032323230515151717171303030323230515151517171303030303230515151515171303030303030515151515151323232323230565656565656',
        '303030303030517676767671303030303040517676767171303030304040517676717171303030404040517671717171303040404040517171717171304040404040567676767676',
        '303030303030517676767671303030303040517676767171303030304040517676717171303030404040517671717171303040404040517171717171304040404040567676767676',
        '323030303030517176767676323030303030517176767671323030303040517176767171323030304040517176717171323030404040517171717171323040404040565676767676',
        '323030303030517176767676323030303030517176767671323030303040517176767171323030304040517176717171323030404040517171717171323040404040565676767676',
        '323230303030517171767676323230303030517171767676323230303030517171767671323230303040517171767171303230304040515171717171323230404040565656767676',
        '323230303030517171767676323230303030517171767676323230303030517171767671323230303040517171767171303230304040515171717171323230404040565656767676',
        '323232303030517171717676323232303030517171717676323232303030517171717676303232303030515171717671303032303040515151717171323232304040565656567676',
        '323232303030517171717676323232303030517171717676323232303030517171717676303232303030515171717671303032303040515151717171323232304040565656567676',
        '323232323030517171717176323232323030517171717176303232323030515171717176303032323030515151717176303030323030515151517171323232323040565656565676',
        '323232323030517171717176323232323030517171717176303232323030515171717176303032323030515151717176303030323030515151517171323232323040565656565676',
        '323232323230517171717171303232323230515171717171303032323230515151717171303030323230515151517171303030303230515151515171323232323230565656565656',
        '323232323230517171717171303232323230515171717171303032323230515151717171303030323230515151517171303030303230515151515171323232323230565656565656'
    ]
    walks = [
        ['儕儀儭'],
        ['儕儀儭儀儕儀儭', '儕儂儬儘儓儘儬儁', '儁儌儙儔儀儫儀儓儀儭', '儁儎儘儥儘儔儀儩儀儑儀儭', '儁儐儘儧儘儔儀儧儀儏儀儭', '儁儒儘儩儘儔儀儥儀儍儀儭', '儁儔儘儫儘儔儂儭']
    ]
    positions = [
        ['一一丁丂七丄丅丆万丈三上一丕且专丒丑丐丏与不丌下'],
        ['一一丁丂七丄丅丆万丈三上一丕且专丒丑丐丏与不丌下一世丗丘丙业丛东丝丞丟丠一丫个丩丨丧並严两丣丢両', '一一丁丂七丄丅丆万丈三上一丩丨丧並严两丣丢両丠下一个丗丘丙业丛东丝丞丟丌一丫世丕且专丒丑丐丏与不', '一一丅丆万丈三上下丌不与一丁丄丗世丕且专丒丑丐丏一丂七丘丙业丛东丝丞丟丠一丫个丩丨丧並严两丣丢両', '一一三上下丌不与丏丐丑丒一丁丈万丆丙丘丗世丕且专一丂七丄丅业丛东丝丞丟丠一丫个丩丨丧並严两丣丢両', '一一不与丏丐丑丒专且丕世一丁丌下上三丈丛业丙丘丗一丂七丄丅丆万东丝丞丟丠一丫个丩丨丧並严两丣丢両', '一一丑丒专且丕世丗丘丙业一丁丐丏与不丌下上丝东丛一丂七丄丅丆万丈三丞丟丠一丫个丩丨丧並严两丣丢両', '一一丕世丗丘丙业丛东丝丞一丁且专丒丑丐丏与不丌丟一丂七丄丅丆万丈三上下丠一丫个丩丨丧並严两丣丢両']
    ]
    best = [
        '一一一一一一一一一一一一一一一一一一一一一一一一',
        '一一一一一一一一一一一一一丂丂七七丄丄丅丅一一一一丂丂七七丄丄丅丅丆丆丁一一丁丁丁丁丁丁丁丁丁丁'
    ]
    numbers = {'一': 0, '丁': 1, '丂': 2, '七': 3, '丄': 4, '丅': 5, '丆': 6, '万': 7, '丈': 8, '三': 9, '上': 10, '下': 11, '丌': 12, '不': 13, '与': 14, '丏': 15, '丐': 16, '丑': 17, '丒': 18, '专': 19, '且': 20, '丕': 21, '世': 22, '丗': 23, '丘': 24, '丙': 25, '业': 26, '丛': 27, '东': 28, '丝': 29, '丞': 30, '丟': 31, '丠': 32, '両': 33, '丢': 34, '丣': 35, '两': 36, '严': 37, '並': 38, '丧': 39, '丨': 40, '丩': 41, '个': 42, '丫': 43, '丬': 44, '中': 45, '丮': 46, '丯': 47}
    run_codes = {'儀': (North, 1), '儁': (North, 2), '儂': (North, 3), '儌': (East, 1), '儍': (East, 2), '儎': (East, 3), '儏': (East, 4), '儐': (East, 5), '儑': (East, 6), '儒': (East, 7), '儓': (East, 8), '儔': (East, 9), '儕': (East, 10), '儘': (South, 1), '儙': (South, 2), '儢': (South, 11), '儤': (West, 1), '儥': (West, 2), '儧': (West, 4), '儩': (West, 6), '儫': (West, 8), '儬': (West, 9), '儭': (West, 10)}
    return policy, '323232323230517676767676423232323230517676767676423232323230517676767676423232323230517676767676423232323230517676767676423232323230567676767676', {'0': (North, 12, East, 1), '1': (North, 12, West, -1), '2': (East, 1, North, 12), '3': (East, 1, South, -12), '4': (South, -12, East, 1), '5': (South, -12, West, -1), '6': (West, -1, North, 12), '7': (West, -1, South, -12)}, walks, positions, best, numbers, run_codes, '儢儌', '儀', '儤'


def dino_small_tables_16():
    policy = [
        '3030303030303030567676767676767642404040404040405676565656565656424240404040404056767656565656564242424040404040567676765656565642424242404040405676767676565656424242424240404056767676767656564242424242424040567676767676765642424242424242405676767676767676',
        '3030303030303030567676767676767642404040404040405676565656565656424240404040404056767656565656564242424040404040567676765656565642424242404040405676767676565656424242424240404056767676767656564242424242424040567676767676765642424242424242405676767676767676',
        '3230303030303030515676767676767642424040404040405656765656565656324242404040404056567676565656563242424240404040565676767656565632424242424040405656767676765656324242424242404056567676767676563242424242424240565676767676767632424242424242405656767676767676',
        '3230303030303030515676767676767642424040404040405656765656565656324242404040404056567676565656563242424240404040565676767656565632424242424040405656767676765656324242424242404056567676767676563242424242424240565676767676767632424242424242405656767676767676',
        '3232303030303030515156767676767642424240404040405156567656565656423242424040404056565676765656563232424242404040565656767676565632324242424240405656567676767656323242424242424056565676767676763232424242424240565656767676767632324242424242405656567676767676',
        '3232303030303030515156767676767642424240404040405156567656565656423242424040404056565676765656563232424242404040565656767676565632324242424240405656567676767656323242424242424056565676767676763232424242424240565656767676767632324242424242405656567676767676',
        '3232323030303030515151567676767642424242404040405151565676565656424232424240404051565656767656564232324242424040565656567676765632323242424242405656565676767676323232424242424056565656767676763232324242424240565656567676767632323242424242405656565676767676',
        '3232323030303030515151567676767642424242404040405151565676565656424232424240404051565656767656564232324242424040565656567676765632323242424242405656565676767676323232424242424056565656767676763232324242424240565656567676767632323242424242405656565676767676',
        '3232323230303030515151515676767642424242424040405151515656765656424242324242404051515656567676564242323242424240515656565676767642323232424242405656565656767676323232324242424056565656567676763232323242424240565656565676767632323232424242405656565656767676',
        '3232323230303030515151515676767642424242424040405151515656765656424242324242404051515656567676564242323242424240515656565676767642323232424242405656565656767676323232324242424056565656567676763232323242424240565656565676767632323232424242405656565656767676',
        '3232323232303030515151515156767642424242424240405151515156567656424242423242424051515156565676764242423232424240515156565656767642423232324242405156565656567676423232323242424056565656565676763232323232424240565656565656767632323232324242405656565656567676',
        '3232323232303030515151515156767642424242424240405151515156567656424242423242424051515156565676764242423232424240515156565656767642423232324242405156565656567676423232323242424056565656565676763232323232424240565656565656767632323232324242405656565656567676',
        '3232323232323030515151515151567642424242424242405151515151565676424242424232424051515151565656764242424232324240515151565656567642424232323242405151565656565676424232323232424051565656565656764232323232324240565656565656567632323232323242405656565656565676',
        '3232323232323030515151515151567642424242424242405151515151565676424242424232424051515151565656764242424232324240515151565656567642424232323242405151565656565676424232323232424051565656565656764232323232324240565656565656567632323232323242405656565656565676',
        '3232323232323230515151515151515642424242424242405151515151515656424242424242324051515151515656564242424242323240515151515656565642424242323232405151515656565656424242323232324051515656565656564242323232323240515656565656565642323232323232405656565656565656',
        '3232323232323230515151515151515642424242424242405151515151515656424242424242324051515151515656564242424242323240515151515656565642424242323232405151515656565656424242323232324051515656565656564242323232323240515656565656565642323232323232405656565656565656',
        '3030303030303030567676767676767640404040404040405656565656565656424040404040404056765656565656564242404040404040567676565656565642424240404040405676767656565656424242424040404056767676765656564242424242404040567676767676565642424242424240405676767676767656',
        '3030303030303030517676767676767642404040404040405656565656565656324240404040404056567656565656563242424040404040565676765656565632424242404040405656767676565656324242424240404056567676767656563242424242424040565676767676765632424242424242405656767676767676',
        '3030303030303030515676767676767632404040404040405656565656565656324240404040404056567656565656563242424040404040565676765656565632424242404040405656767676565656324242424240404056567676767656563242424242424040565676767676765632424242424242405656767676767676',
        '3230303030303030515176767676767642424040404040405156565656565656423242404040404056565676565656563232424240404040565656767656565632324242424040405656567676765656323242424242404056565676767676563232424242424240565656767676767632324242424242405656567676767676',
        '3030303030303030515156767676767632324040404040405156565656565656423242404040404056565676565656563232424240404040565656767656565632324242424040405656567676765656323242424242404056565676767676563232424242424240565656767676767632324242424242405656567676767676',
        '3232303030303030515151767676767642424240404040405151565656565656424232424040404051565656765656564232324242404040565656567676565632323242424240405656565676767656323232424242424056565656767676763232324242424240565656567676767632323242424242405656565676767676',
        '3030303030303030515151567676767632323240404040405151565656565656424232424040404051565656765656564232324242404040565656567676565632323242424240405656565676767656323232424242424056565656767676763232324242424240565656567676767632323242424242405656565676767676',
        '3232323030303030515151517676767642424242404040405151515656565656424242324240404051515656567656564242323242424040515656565676765642323232424242405656565656767676323232324242424056565656567676763232323242424240565656565676767632323232424242405656565656767676',
        '3030303030303030515151515676767632323232404040405151515656565656424242324240404051515656567656564242323242424040515656565676765642323232424242405656565656767676323232324242424056565656567676763232323242424240565656565676767632323232424242405656565656767676',
        '3232323230303030515151515176767642424242424040405151515156565656424242423242404051515156565676564242423232424240515156565656767642423232324242405156565656567676423232323242424056565656565676763232323232424240565656565656767632323232324242405656565656567676',
        '3030303030303030515151515156767632323232324040405151515156565656424242423242404051515156565676564242423232424240515156565656767642423232324242405156565656567676423232323242424056565656565676763232323232424240565656565656767632323232324242405656565656567676',
        '3232323232303030515151515151767642424242424240405151515151565656424242424232424051515151565656764242424232324240515151565656567642424232323242405151565656565676424232323232424051565656565656764232323232324240565656565656567632323232323242405656565656565676',
        '3030303030303030515151515151567632323232323240405151515151565656424242424232424051515151565656764242424232324240515151565656567642424232323242405151565656565676424232323232424051565656565656764232323232324240565656565656567632323232323242405656565656565676',
        '3232323232323030515151515151517642424242424242405151515151515656424242424242324051515151515656564242424242323240515151515656565642424242323232405151515656565656424242323232324051515656565656564242323232323240515656565656565642323232323232405656565656565656',
        '3030303030303030515151515151515632323232323232405151515151515656424242424242324051515151515656564242424242323240515151515656565642424242323232405151515656565656424242323232324051515656565656564242323232323240515656565656565642323232323232405656565656565656',
        '3232323232323230515151515151515642424242424242405151515151515156424242424242424051515151515156564242424242423240515151515156565642424242423232405151515156565656424242423232324051515156565656564242423232323240515156565656565642423232323232405656565656565656',
        '3030303030303030517171717171717130404040404040405676767676767676424040404040404056765656565656564242404040404040567676565656565642424240404040405676767656565656424242424040404056767676765656564242424242404040567676767676565642424242424240405676767676767656',
        '3030303030303030517676767676767630404040404040405656565656565656424040404040404056765656565656564242404040404040567676565656565642424240404040405676767656565656424242424040404056767676765656564242424242404040567676767676565642424242424240405676767676767656',
        '3030303030303030517171717171717132404040404040405156767676767676424240404040404056567656565656563242424040404040565676765656565632424242404040405656767676565656324242424240404056567676767656563242424242424040565676767676765632424242424242405656767676767676',
        '3030303030303030515176767676767632304040404040405156565656565656424240404040404056567656565656563242424040404040565676765656565632424242404040405656767676565656324242424240404056567676767656563242424242424040565676767676765632424242424242405656767676767676',
        '3030303030303030515171717171717132324040404040405151567676767676424242404040404051565676565656564232424240404040565656767656565632324242424040405656567676765656323242424242404056565676767676563232424242424240565656767676767632324242424242405656567676767676',
        '3030303030303030515151767676767632323040404040405151565656565656424242404040404051565676565656564232424240404040565656767656565632324242424040405656567676765656323242424242404056565676767676563232424242424240565656767676767632324242424242405656567676767676',
        '3030303030303030515151717171717132323240404040405151515676767676424242424040404051515656765656564242324242404040515656567676565642323242424240405656565676767656323232424242424056565656767676763232324242424240565656567676767632323242424242405656565676767676',
        '3030303030303030515151517676767632323230404040405151515656565656424242424040404051515656765656564242324242404040515656567676565642323242424240405656565676767656323232424242424056565656767676763232324242424240565656567676767632323242424242405656565676767676',
        '3030303030303030515151517171717132323232404040405151515156767676424242424240404051515156567656564242423242424040515156565676765642423232424242405156565656767676423232324242424056565656567676763232323242424240565656565676767632323232424242405656565656767676',
        '3030303030303030515151515176767632323232304040405151515156565656424242424240404051515156567656564242423242424040515156565676765642423232424242405156565656767676423232324242424056565656567676763232323242424240565656565676767632323232424242405656565656767676',
        '3030303030303030515151515171717132323232324040405151515151567676424242424242404051515151565676564242424232424240515151565656767642424232324242405151565656567676424232323242424051565656565676764232323232424240565656565656767632323232324242405656565656567676',
        '3030303030303030515151515151767632323232323040405151515151565656424242424242404051515151565676564242424232424240515151565656767642424232324242405151565656567676424232323242424051565656565676764232323232424240565656565656767632323232324242405656565656567676',
        '3030303030303030515151515151717132323232323240405151515151515676424242424242424051515151515656764242424242324240515151515656567642424242323242405151515656565676424242323232424051515656565656764242323232324240515656565656567642323232323242405656565656565676',
        '3030303030303030515151515151517632323232323230405151515151515656424242424242424051515151515656764242424242324240515151515656567642424242323242405151515656565676424242323232424051515656565656764242323232324240515656565656567642323232323242405656565656565676',
        '3030303030303030515151515151517132323232323232405151515151515156424242424242424051515151515156564242424242423240515151515156565642424242423232405151515156565656424242423232324051515156565656564242423232323240515156565656565642423232323232405656565656565656',
        '3030303030303030515151515151515132323232323232305151515151515156424242424242424051515151515156564242424242423240515151515156565642424242423232405151515156565656424242423232324051515156565656564242423232323240515156565656565642423232323232405656565656565656',
        '3030303030303030517171717171717130404040404040405676767676767676404040404040404056565656565656564240404040404040567656565656565642424040404040405676765656565656424242404040404056767676565656564242424240404040567676767656565642424242424040405676767676765656',
        '3030303030303030517171717171717130404040404040405176767676767676424040404040404056565656565656563242404040404040565676565656565632424240404040405656767656565656324242424040404056567676765656563242424242404040565676767676565632424242424240405656767676767656',
        '3230303030303030517171717171717130304040404040405156767676767676324040404040404056565656565656563242404040404040565676565656565632424240404040405656767656565656324242424040404056567676765656563242424242404040565676767676565632424242424240405656767676767656',
        '3230303030303030517171717171717132304040404040405151767676767676424240404040404051565656565656564232424040404040565656765656565632324242404040405656567676565656323242424240404056565676767656563232424242424040565656767676765632324242424242405656567676767676',
        '3032303030303030515171717171717130303040404040405151567676767676323240404040404051565656565656564232424040404040565656765656565632324242404040405656567676565656323242424240404056565676767656563232424242424040565656767676765632324242424242405656567676767676',
        '3032303030303030515171717171717132323040404040405151517676767676424242404040404051515656565656564242324240404040515656567656565642323242424040405656565676765656323232424242404056565656767676563232324242424240565656567676767632323242424242405656565676767676',
        '3030323030303030515151717171717130303030404040405151515676767676323232404040404051515656565656564242324240404040515656567656565642323242424040405656565676765656323232424242404056565656767676563232324242424240565656567676767632323242424242405656565676767676',
        '3030323030303030515151717171717132323230404040405151515176767676424242424040404051515156565656564242423242404040515156565676565642423232424240405156565656767656423232324242424056565656567676763232323242424240565656565676767632323232424242405656565656767676',
        '3030303230303030515151517171717130303030304040405151515156767676323232324040404051515156565656564242423242404040515156565676565642423232424240405156565656767656423232324242424056565656567676763232323242424240565656565676767632323232424242405656565656767676',
        '3030303230303030515151517171717132323232304040405151515151767676424242424240404051515151565656564242424232424040515151565656765642424232324242405151565656567676424232323242424051565656565676764232323232424240565656565656767632323232324242405656565656567676',
        '3030303032303030515151515171717130303030303040405151515151567676323232323240404051515151565656564242424232424040515151565656765642424232324242405151565656567676424232323242424051565656565676764232323232424240565656565656767632323232324242405656565656567676',
        '3030303032303030515151515171717132323232323040405151515151517676424242424242404051515151515656564242424242324240515151515656567642424242323242405151515656565676424242323232424051515656565656764242323232324240515656565656567642323232323242405656565656565676',
        '3030303030323030515151515151717130303030303030405151515151515676323232323232404051515151515656564242424242324240515151515656567642424242323242405151515656565676424242323232424051515656565656764242323232324240515656565656567642323232323242405656565656565676',
        '3030303030323030515151515151717132323232323230405151515151515176424242424242424051515151515156564242424242423240515151515156565642424242423232405151515156565656424242423232324051515156565656564242423232323240515156565656565642423232323232405656565656565656',
        '3030303030303230515151515151517130303030303030305151515151515156323232323232324051515151515156564242424242423240515151515156565642424242423232405151515156565656424242423232324051515156565656564242423232323240515156565656565642423232323232405656565656565656',
        '3030303030303230515151515151517132323232323232305151515151515156424242424242424051515151515151564242424242424240515151515151565642424242424232405151515151565656424242424232324051515151565656564242424232323240515151565656565642424232323232405656565656565656',
        '3030303030303030517171717171717130404040404040405171717171717171304040404040404056767676767676764240404040404040567656565656565642424040404040405676765656565656424242404040404056767676565656564242424240404040567676767656565642424242424040405676767676765656',
        '3030303030303030517671717171717130304040404040405176767676767676304040404040404056565656565656564240404040404040567656565656565642424040404040405676765656565656424242404040404056767676565656564242424240404040567676767656565642424242424040405676767676765656',
        '3030303030303030517671717171717130304040404040405171717171717171324040404040404051567676767676764242404040404040565676565656565632424240404040405656767656565656324242424040404056567676765656563242424242404040565676767676565632424242424240405656767676767656',
        '3230303030303030517176717171717130303040404040405151767676767676323040404040404051565656565656564242404040404040565676565656565632424240404040405656767656565656324242424040404056567676765656563242424242404040565676767676565632424242424240405656767676767656',
        '3230303030303030517176717171717130303040404040405151717171717171323240404040404051515676767676764242424040404040515656765656565642324242404040405656567676565656323242424240404056565676767656563232424242424040565656767676765632324242424242405656567676767676',
        '3032303030303030515171767171717130303030404040405151517676767676323230404040404051515656565656564242424040404040515656765656565642324242404040405656567676565656323242424240404056565676767656563232424242424040565656767676765632324242424242405656567676767676',
        '3032303030303030515171767171717130303030404040405151517171717171323232404040404051515156767676764242424240404040515156567656565642423242424040405156565676765656423232424242404056565656767676563232324242424240565656567676767632323242424242405656565676767676',
        '3030323030303030515151717671717130303030304040405151515176767676323232304040404051515156565656564242424240404040515156567656565642423242424040405156565676765656423232424242404056565656767676563232324242424240565656567676767632323242424242405656565676767676',
        '3030323030303030515151717671717130303030304040405151515171717171323232324040404051515151567676764242424242404040515151565676565642424232424240405151565656767656424232324242424051565656567676764232323242424240565656565676767632323232424242405656565656767676',
        '3030303230303030515151517176717130303030303040405151515151767676323232323040404051515151565656564242424242404040515151565676565642424232424240405151565656767656424232324242424051565656567676764232323242424240565656565676767632323232424242405656565656767676',
        '3030303230303030515151517176717130303030303040405151515151717171323232323240404051515151515676764242424242424040515151515656765642424242324242405151515656567676424242323242424051515656565676764242323232424240515656565656767642323232324242405656565656567676',
        '3030303032303030515151515171767130303030303030405151515151517676323232323230404051515151515656564242424242424040515151515656765642424242324242405151515656567676424242323242424051515656565676764242323232424240515656565656767642323232324242405656565656567676',
        '3030303032303030515151515171767130303030303030405151515151517171323232323232404051515151515156764242424242424240515151515156567642424242423242405151515156565676424242423232424051515156565656764242423232324240515156565656567642423232323242405656565656565676',
        '3030303030323030515151515151717630303030303030305151515151515176323232323232304051515151515156564242424242424240515151515156567642424242423242405151515156565676424242423232424051515156565656764242423232324240515156565656567642423232323242405656565656565676',
        '3030303030323030515151515151717630303030303030305151515151515171323232323232324051515151515151564242424242424240515151515151565642424242424232405151515151565656424242424232324051515151565656564242424232323240515151565656565642424232323232405656565656565656',
        '3030303030303230515151515151517130303030303030305151515151515151323232323232323051515151515151564242424242424240515151515151565642424242424232405151515151565656424242424232324051515151565656564242424232323240515151565656565642424232323232405656565656565656',
        '3030303030303030517671717171717130304040404040405171717171717171304040404040404056767676767676764040404040404040565656565656565642404040404040405676565656565656424240404040404056767656565656564242424040404040567676765656565642424242404040405676767676565656',
        '3030303030303030517671717171717130304040404040405171717171717171304040404040404051767676767676764240404040404040565656565656565632424040404040405656765656565656324242404040404056567676565656563242424240404040565676767656565632424242424040405656767676765656',
        '3230303030303030517176717171717132303040404040405171717171717171303040404040404051567676767676763240404040404040565656565656565632424040404040405656765656565656324242404040404056567676565656563242424240404040565676767656565632424242424040405656767676765656',
        '3230303030303030517176717171717132303040404040405171717171717171323040404040404051517676767676764242404040404040515656565656565642324240404040405656567656565656323242424040404056565676765656563232424242404040565656767676565632324242424240405656567676767656',
        '3232303030303030517171767171717130323030404040405151717171717171303030404040404051515676767676763232404040404040515656565656565642324240404040405656567656565656323242424040404056565676765656563232424242404040565656767676565632324242424240405656567676767656',
        '3232303030303030517171767171717130323030404040405151717171717171323230404040404051515176767676764242424040404040515156565656565642423242404040405156565676565656423232424240404056565656767656563232324242424040565656567676765632323242424242405656565676767676',
        '3032323030303030515171717671717130303230304040405151517171717171303030304040404051515156767676763232324040404040515156565656565642423242404040405156565676565656423232424240404056565656767656563232324242424040565656567676765632323242424242405656565676767676',
        '3032323030303030515171717671717130303230304040405151517171717171323232304040404051515151767676764242424240404040515151565656565642424232424040405151565656765656424232324242404051565656567676564232323242424240565656565676767632323232424242405656565656767676',
        '3030323230303030515151717176717130303032303040405151515171717171303030303040404051515151567676763232323240404040515151565656565642424232424040405151565656765656424232324242404051565656567676564232323242424240565656565676767632323232424242405656565656767676',
        '3030323230303030515151717176717130303032303040405151515171717171323232323040404051515151517676764242424242404040515151515656565642424242324240405151515656567656424242323242424051515656565676764242323232424240515656565656767642323232324242405656565656567676',
        '3030303232303030515151517171767130303030323030405151515151717171303030303030404051515151515676763232323232404040515151515656565642424242324240405151515656567656424242323242424051515656565676764242323232424240515656565656767642323232324242405656565656567676',
        '3030303232303030515151517171767130303030323030405151515151717171323232323230404051515151515176764242424242424040515151515156565642424242423242405151515156565676424242423232424051515156565656764242423232324240515156565656567642423232323242405656565656565676',
        '3030303032323030515151515171717630303030303230305151515151517171303030303030304051515151515156763232323232324040515151515156565642424242423242405151515156565676424242423232424051515156565656764242423232324240515156565656567642423232323242405656565656565676',
        '3030303032323030515151515171717630303030303230305151515151517171323232323232304051515151515151764242424242424240515151515151565642424242424232405151515151565656424242424232324051515151565656564242424232323240515151565656565642424232323232405656565656565656',
        '3030303030323230515151515151717130303030303032305151515151515171303030303030303051515151515151563232323232323240515151515151565642424242424232405151515151565656424242424232324051515151565656564242424232323240515151565656565642424232323232405656565656565656',
        '3030303030323230515151515151717130303030303032305151515151515171323232323232323051515151515151564242424242424240515151515151515642424242424242405151515151515656424242424242324051515151515656564242424242323240515151515656565642424242323232405656565656565656',
        '3030303030303030517671717171717130304040404040405171717171717171304040404040404051717171717171713040404040404040567676767676767642404040404040405676565656565656424240404040404056767656565656564242424040404040567676765656565642424242404040405676767676565656',
        '3030303030303030517676717171717130303040404040405176717171717171303040404040404051767676767676763040404040404040565656565656565642404040404040405676565656565656424240404040404056767656565656564242424040404040567676765656565642424242404040405676767676565656',
        '3030303030303030517676717171717130303040404040405176717171717171303040404040404051717171717171713240404040404040515676767676767642424040404040405656765656565656324242404040404056567676565656563242424240404040565676767656565632424242424040405656767676765656',
        '3230303030303030517176767171717132303030404040405171767171717171303030404040404051517676767676763230404040404040515656565656565642424040404040405656765656565656324242404040404056567676565656563242424240404040565676767656565632424242424040405656767676765656',
        '3230303030303030517176767171717132303030404040405171767171717171303030404040404051517171717171713232404040404040515156767676767642424240404040405156567656565656423242424040404056565676765656563232424242404040565656767676565632324242424240405656567676767656',
        '3232303030303030517171767671717130323030304040405151717671717171303030304040404051515176767676763232304040404040515156565656565642424240404040405156567656565656423242424040404056565676765656563232424242404040565656767676565632324242424240405656567676767656',
        '3232303030303030517171767671717130323030304040405151717671717171303030304040404051515171717171713232324040404040515151567676767642424242404040405151565676565656424232424240404051565656767656564232324242424040565656567676765632323242424242405656565676767676',
        '3032323030303030515171717676717130303230303040405151517176717171303030303040404051515151767676763232323040404040515151565656565642424242404040405151565676565656424232424240404051565656767656564232324242424040565656567676765632323242424242405656565676767676',
        '3032323030303030515171717676717130303230303040405151517176717171303030303040404051515151717171713232323240404040515151515676767642424242424040405151515656765656424242324242404051515656567676564242323242424240515656565676767642323232424242405656565656767676',
        '3030323230303030515151717176767130303032303030405151515171767171303030303030404051515151517676763232323230404040515151515656565642424242424040405151515656765656424242324242404051515656567676564242323242424240515656565676767642323232424242405656565656767676',
        '3030323230303030515151717176767130303032303030405151515171767171303030303030404051515151517171713232323232404040515151515156767642424242424240405151515156567656424242423242424051515156565676764242423232424240515156565656767642423232324242405656565656567676',
        '3030303232303030515151517171767630303030323030305151515151717671303030303030304051515151515176763232323232304040515151515156565642424242424240405151515156567656424242423242424051515156565676764242423232424240515156565656767642423232324242405656565656567676',
        '3030303232303030515151517171767630303030323030305151515151717671303030303030304051515151515171713232323232324040515151515151567642424242424242405151515151565676424242424232424051515151565656764242424232324240515151565656567642424232323242405656565656565676',
        '3030303032323030515151515171717630303030303230305151515151517176303030303030303051515151515151763232323232323040515151515151565642424242424242405151515151565676424242424232424051515151565656764242424232324240515151565656567642424232323242405656565656565676',
        '3030303032323030515151515171717630303030303230305151515151517176303030303030303051515151515151713232323232323240515151515151515642424242424242405151515151515656424242424242324051515151515656564242424242323240515151515656565642424242323232405656565656565656',
        '3030303030323230515151515151717130303030303032305151515151515171303030303030303051515151515151513232323232323230515151515151515642424242424242405151515151515656424242424242324051515151515656564242424242323240515151515656565642424242323232405656565656565656',
        '3030303030303030517676717171717130303040404040405176717171717171303040404040404051717171717171713040404040404040567676767676767640404040404040405656565656565656424040404040404056765656565656564242404040404040567676565656565642424240404040405676767656565656',
        '3030303030303030517676717171717130303040404040405176717171717171303040404040404051717171717171713040404040404040517676767676767642404040404040405656565656565656324240404040404056567656565656563242424040404040565676765656565632424242404040405656767676565656',
        '3230303030303030517176767171717132303030404040405171767171717171323030404040404051717171717171713030404040404040515676767676767632404040404040405656565656565656324240404040404056567656565656563242424040404040565676765656565632424242404040405656767676565656',
        '3230303030303030517176767171717132303030404040405171767171717171323030404040404051717171717171713230404040404040515176767676767642424040404040405156565656565656423242404040404056565676565656563232424240404040565656767656565632324242424040405656567676765656',
        '3232303030303030517171767671717132323030304040405171717671717171303230304040404051517171717171713030304040404040515156767676767632324040404040405156565656565656423242404040404056565676565656563232424240404040565656767656565632324242424040405656567676765656',
        '3232303030303030517171767671717132323030304040405171717671717171303230304040404051517171717171713232304040404040515151767676767642424240404040405151565656565656424232424040404051565656765656564232324242404040565656567676565632323242424240405656565676767656',
        '3232323030303030517171717676717130323230303040405151717176717171303032303040404051515171717171713030303040404040515151567676767632323240404040405151565656565656424232424040404051565656765656564232324242404040565656567676565632323242424240405656565676767656',
        '3232323030303030517171717676717130323230303040405151717176717171303032303040404051515171717171713232323040404040515151517676767642424242404040405151515656565656424242324240404051515656567656564242323242424040515656565676765642323232424242405656565656767676',
        '3032323230303030515171717176767130303232303030405151517171767171303030323030404051515151717171713030303030404040515151515676767632323232404040405151515656565656424242324240404051515656567656564242323242424040515656565676765642323232424242405656565656767676',
        '3032323230303030515171717176767130303232303030405151517171767171303030323030404051515151717171713232323230404040515151515176767642424242424040405151515156565656424242423242404051515156565676564242423232424240515156565656767642423232324242405656565656567676',
        '3030323232303030515151717171767630303032323030305151515171717671303030303230304051515151517171713030303030304040515151515156767632323232324040405151515156565656424242423242404051515156565676564242423232424240515156565656767642423232324242405656565656567676',
        '3030323232303030515151717171767630303032323030305151515171717671303030303230304051515151517171713232323232304040515151515151767642424242424240405151515151565656424242424232424051515151565656764242424232324240515151565656567642424232323242405656565656565676',
        '3030303232323030515151517171717630303030323230305151515151717176303030303032303051515151515171713030303030303040515151515151567632323232323240405151515151565656424242424232424051515151565656764242424232324240515151565656567642424232323242405656565656565676',
        '3030303232323030515151517171717630303030323230305151515151717176303030303032303051515151515171713232323232323040515151515151517642424242424242405151515151515656424242424242324051515151515656564242424242323240515151515656565642424242323232405656565656565656',
        '3030303032323230515151515171717130303030303232305151515151517171303030303030323051515151515151713030303030303030515151515151515632323232323232405151515151515656424242424242324051515151515656564242424242323240515151515656565642424242323232405656565656565656',
        '3030303032323230515151515171717130303030303232305151515151517171303030303030323051515151515151713232323232323230515151515151515642424242424242405151515151515156424242424242424051515151515156564242424242423240515151515156565642424242423232405656565656565656',
        '3030303030303030517676717171717130303040404040405176717171717171303040404040404051717171717171713040404040404040517171717171717130404040404040405676767676767676424040404040404056765656565656564242404040404040567676565656565642424240404040405676767656565656',
        '3030303030303030517676767171717130303030404040405176767171717171303030404040404051767171717171713030404040404040517676767676767630404040404040405656565656565656424040404040404056765656565656564242404040404040567676565656565642424240404040405676767656565656',
        '3030303030303030517676767171717130303030404040405176767171717171303030404040404051767171717171713030404040404040517171717171717132404040404040405156767676767676424240404040404056567656565656563242424040404040565676765656565632424242404040405656767676565656',
        '3230303030303030517176767671717132303030304040405171767671717171323030304040404051717671717171713030304040404040515176767676767632304040404040405156565656565656424240404040404056567656565656563242424040404040565676765656565632424242404040405656767676565656',
        '3230303030303030517176767671717132303030304040405171767671717171323030304040404051717671717171713030304040404040515171717171717132324040404040405151567676767676424242404040404051565676565656564232424240404040565656767656565632324242424040405656567676765656',
        '3232303030303030517171767676717132323030303040405171717676717171303230303040404051517176717171713030303040404040515151767676767632323040404040405151565656565656424242404040404051565676565656564232424240404040565656767656565632324242424040405656567676765656',
        '3232303030303030517171767676717132323030303040405171717676717171303230303040404051517176717171713030303040404040515151717171717132323240404040405151515676767676424242424040404051515656765656564242324242404040515656567676565642323242424240405656565676767656',
        '3232323030303030517171717676767130323230303030405151717176767171303032303030404051515171767171713030303030404040515151517676767632323230404040405151515656565656424242424040404051515656765656564242324242404040515656567676565642323242424240405656565676767656',
        '3232323030303030517171717676767130323230303030405151717176767171303032303030404051515171767171713030303030404040515151517171717132323232404040405151515156767676424242424240404051515156567656564242423242424040515156565676765642423232424242405656565656767676',
        '3032323230303030515171717176767630303232303030305151517171767671303030323030304051515151717671713030303030304040515151515176767632323232304040405151515156565656424242424240404051515156567656564242423242424040515156565676765642423232424242405656565656767676',
        '3032323230303030515171717176767630303232303030305151517171767671303030323030304051515151717671713030303030304040515151515171717132323232324040405151515151567676424242424242404051515151565676564242424232424240515151565656767642424232324242405656565656567676',
        '3030323232303030515151717171767630303032323030305151515171717676303030303230303051515151517176713030303030303040515151515151767632323232323040405151515151565656424242424242404051515151565676564242424232424240515151565656767642424232324242405656565656567676',
        '3030323232303030515151717171767630303032323030305151515171717676303030303230303051515151517176713030303030303040515151515151717132323232323240405151515151515676424242424242424051515151515656764242424242324240515151515656567642424242323242405656565656565676',
        '3030303232323030515151517171717630303030323230305151515151717176303030303032303051515151515171763030303030303030515151515151517632323232323230405151515151515656424242424242424051515151515656764242424242324240515151515656567642424242323242405656565656565676',
        '3030303232323030515151517171717630303030323230305151515151717176303030303032303051515151515171763030303030303030515151515151517132323232323232405151515151515156424242424242424051515151515156564242424242423240515151515156565642424242423232405656565656565656',
        '3030303032323230515151515171717130303030303232305151515151517171303030303030323051515151515151713030303030303030515151515151515132323232323232305151515151515156424242424242424051515151515156564242424242423240515151515156565642424242423232405656565656565656',
        '3030303030303030517676767171717130303030404040405176767171717171303030404040404051767171717171713030404040404040517171717171717130404040404040405676767676767676404040404040404056565656565656564240404040404040567656565656565642424040404040405676765656565656',
        '3030303030303030517676767171717130303030404040405176767171717171303030404040404051767171717171713030404040404040517171717171717130404040404040405176767676767676424040404040404056565656565656563242404040404040565676565656565632424240404040405656767656565656',
        '3230303030303030517176767671717132303030304040405171767671717171323030304040404051717671717171713230304040404040517171717171717130304040404040405156767676767676324040404040404056565656565656563242404040404040565676565656565632424240404040405656767656565656',
        '3230303030303030517176767671717132303030304040405171767671717171323030304040404051717671717171713230304040404040517171717171717132304040404040405151767676767676424240404040404051565656565656564232424040404040565656765656565632324242404040405656567676565656',
        '3232303030303030517171767676717132323030303040405171717676717171323230303040404051717176717171713032303040404040515171717171717130303040404040405151567676767676323240404040404051565656565656564232424040404040565656765656565632324242404040405656567676565656',
        '3232303030303030517171767676717132323030303040405171717676717171323230303040404051717176717171713032303040404040515171717171717132323040404040405151517676767676424242404040404051515656565656564242324240404040515656567656565642323242424040405656565676765656',
        '3232323030303030517171717676767132323230303030405171717176767171303232303030404051517171767171713030323030404040515151717171717130303030404040405151515676767676323232404040404051515656565656564242324240404040515656567656565642323242424040405656565676765656',
        '3232323030303030517171717676767132323230303030405171717176767171303232303030404051517171767171713030323030404040515151717171717132323230404040405151515176767676424242424040404051515156565656564242423242404040515156565676565642423232424240405656565656767656',
        '3232323230303030517171717176767630323232303030305151717171767671303032323030304051515171717671713030303230304040515151517171717130303030304040405151515156767676323232324040404051515156565656564242423242404040515156565676565642423232424240405656565656767656',
        '3232323230303030517171717176767630323232303030305151717171767671303032323030304051515171717671713030303230304040515151517171717132323232304040405151515151767676424242424240404051515151565656564242424232424040515151565656765642424232324242405656565656567676',
        '3032323232303030515171717171767630303232323030305151517171717676303030323230303051515151717176713030303032303040515151515171717130303030303040405151515151567676323232323240404051515151565656564242424232424040515151565656765642424232324242405656565656567676',
        '3032323232303030515171717171767630303232323030305151517171717676303030323230303051515151717176713030303032303040515151515171717132323232323040405151515151517676424242424242404051515151515656564242424242324240515151515656567642424242323242405656565656565676',
        '3030323232323030515151717171717630303032323230305151515171717176303030303232303051515151517171763030303030323030515151515151717130303030303030405151515151515676323232323232404051515151515656564242424242324240515151515656567642424242323242405656565656565676',
        '3030323232323030515151717171717630303032323230305151515171717176303030303232303051515151517171763030303030323030515151515151717132323232323230405151515151515176424242424242424051515151515156564242424242423240515151515156565642424242423232405656565656565656',
        '3030303232323230515151517171717130303030323232305151515151717171303030303032323051515151515171713030303030303230515151515151517130303030303030305151515151515156323232323232324051515151515156564242424242423240515151515156565642424242423232405656565656565656',
        '3030303232323230515151517171717130303030323232305151515151717171303030303032323051515151515171713030303030303230515151515151517132323232323232305151515151515156424242424242424051515151515151564242424242424240515151515151565642424242424232405656565656565656',
        '3030303030303030517676767171717130303030404040405176767171717171303030404040404051767171717171713030404040404040517171717171717130404040404040405171717171717171304040404040404056767676767676764240404040404040567656565656565642424040404040405676765656565656',
        '3030303030303030517676767671717130303030304040405176767671717171303030304040404051767671717171713030304040404040517671717171717130304040404040405176767676767676304040404040404056565656565656564240404040404040567656565656565642424040404040405676765656565656',
        '3030303030303030517676767671717130303030304040405176767671717171303030304040404051767671717171713030304040404040517671717171717130304040404040405171717171717171324040404040404051567676767676764242404040404040565676565656565632424240404040405656767656565656',
        '3230303030303030517176767676717132303030303040405171767676717171323030303040404051717676717171713230303040404040517176717171717130303040404040405151767676767676323040404040404051565656565656564242404040404040565676565656565632424240404040405656767656565656',
        '3230303030303030517176767676717132303030303040405171767676717171323030303040404051717676717171713230303040404040517176717171717130303040404040405151717171717171323240404040404051515676767676764242424040404040515656765656565642324242404040405656567676565656',
        '3232303030303030517171767676767132323030303030405171717676767171323230303030404051717176767171713032303030404040515171767171717130303030404040405151517676767676323230404040404051515656565656564242424040404040515656765656565642324242404040405656567676565656',
        '3232303030303030517171767676767132323030303030405171717676767171323230303030404051717176767171713032303030404040515171767171717130303030404040405151517171717171323232404040404051515156767676764242424240404040515156567656565642423242424040405656565676765656',
        '3232323030303030517171717676767632323230303030305171717176767671303232303030304051517171767671713030323030304040515151717671717130303030304040405151515176767676323232304040404051515156565656564242424240404040515156567656565642423242424040405656565676765656',
        '3232323030303030517171717676767632323230303030305171717176767671303232303030304051517171767671713030323030304040515151717671717130303030304040405151515171717171323232324040404051515151567676764242424242404040515151565676565642424232424240405656565656767656',
        '3232323230303030517171717176767630323232303030305151717171767676303032323030303051515171717676713030303230303040515151517176717130303030303040405151515151767676323232323040404051515151565656564242424242404040515151565676565642424232424240405656565656767656',
        '3232323230303030517171717176767630323232303030305151717171767676303032323030303051515171717676713030303230303040515151517176717130303030303040405151515151717171323232323240404051515151515676764242424242424040515151515656765642424242324242405656565656567676',
        '3032323232303030515171717171767630303232323030305151517171717676303030323230303051515151717176763030303032303030515151515171767130303030303030405151515151517676323232323230404051515151515656564242424242424040515151515656765642424242324242405656565656567676',
        '3032323232303030515171717171767630303232323030305151517171717676303030323230303051515151717176763030303032303030515151515171767130303030303030405151515151517171323232323232404051515151515156764242424242424240515151515156567642424242423242405656565656565676',
        '3030323232323030515151717171717630303032323230305151515171717176303030303232303051515151517171763030303030323030515151515151717630303030303030305151515151515176323232323232304051515151515156564242424242424240515151515156567642424242423242405656565656565676',
        '3030323232323030515151717171717630303032323230305151515171717176303030303232303051515151517171763030303030323030515151515151717630303030303030305151515151515171323232323232324051515151515151564242424242424240515151515151565642424242424232405656565656565656',
        '3030303232323230515151517171717130303030323232305151515151717171303030303032323051515151515171713030303030303230515151515151517130303030303030305151515151515151323232323232323051515151515151564242424242424240515151515151565642424242424232405656565656565656',
        '3030303030303030517676767671717130303030304040405176767671717171303030304040404051767671717171713030304040404040517671717171717130304040404040405171717171717171304040404040404056767676767676764040404040404040565656565656565642404040404040405676565656565656',
        '3030303030303030517676767671717130303030304040405176767671717171303030304040404051767671717171713030304040404040517671717171717130304040404040405171717171717171304040404040404051767676767676764240404040404040565656565656565632424040404040405656765656565656',
        '3230303030303030517176767676717132303030303040405171767676717171323030303040404051717676717171713230303040404040517176717171717132303040404040405171717171717171303040404040404051567676767676763240404040404040565656565656565632424040404040405656765656565656',
        '3230303030303030517176767676717132303030303040405171767676717171323030303040404051717676717171713230303040404040517176717171717132303040404040405171717171717171323040404040404051517676767676764242404040404040515656565656565642324240404040405656567656565656',
        '3232303030303030517171767676767132323030303030405171717676767171323230303030404051717176767171713232303030404040517171767171717130323030404040405151717171717171303030404040404051515676767676763232404040404040515656565656565642324240404040405656567656565656',
        '3232303030303030517171767676767132323030303030405171717676767171323230303030404051717176767171713232303030404040517171767171717130323030404040405151717171717171323230404040404051515176767676764242424040404040515156565656565642423242404040405656565676565656',
        '3232323030303030517171717676767632323230303030305171717176767671323232303030304051717171767671713032323030304040515171717671717130303230304040405151517171717171303030304040404051515156767676763232324040404040515156565656565642423242404040405656565676565656',
        '3232323030303030517171717676767632323230303030305171717176767671323232303030304051717171767671713032323030304040515171717671717130303230304040405151517171717171323232304040404051515151767676764242424240404040515151565656565642424232424040405656565656765656',
        '3232323230303030517171717176767632323232303030305171717171767676303232323030303051517171717676713030323230303040515151717176717130303032303040405151515171717171303030303040404051515151567676763232323240404040515151565656565642424232424040405656565656765656',
        '3232323230303030517171717176767632323232303030305171717171767676303232323030303051517171717676713030323230303040515151717176717130303032303040405151515171717171323232323040404051515151517676764242424242404040515151515656565642424242324240405656565656567656',
        '3232323232303030517171717171767630323232323030305151717171717676303032323230303051515171717176763030303232303030515151517171767130303030323030405151515151717171303030303030404051515151515676763232323232404040515151515656565642424242324240405656565656567656',
        '3232323232303030517171717171767630323232323030305151717171717676303032323230303051515171717176763030303232303030515151517171767130303030323030405151515151717171323232323230404051515151515176764242424242424040515151515156565642424242423242405656565656565676',
        '3032323232323030515171717171717630303232323230305151517171717176303030323232303051515151717171763030303032323030515151515171717630303030303230305151515151517171303030303030304051515151515156763232323232324040515151515156565642424242423242405656565656565676',
        '3032323232323030515171717171717630303232323230305151517171717176303030323232303051515151717171763030303032323030515151515171717630303030303230305151515151517171323232323232304051515151515151764242424242424240515151515151565642424242424232405656565656565656',
        '3030323232323230515151717171717130303032323232305151515171717171303030303232323051515151517171713030303030323230515151515151717130303030303032305151515151515171303030303030303051515151515151563232323232323240515151515151565642424242424232405656565656565656',
        '3030323232323230515151717171717130303032323232305151515171717171303030303232323051515151517171713030303030323230515151515151717130303030303032305151515151515171323232323232323051515151515151564242424242424240515151515151515642424242424242405656565656565656',
        '3030303030303030517676767671717130303030304040405176767671717171303030304040404051767671717171713030304040404040517671717171717130304040404040405171717171717171304040404040404051717171717171713040404040404040567676767676767642404040404040405676565656565656',
        '3030303030303030517676767676717130303030303040405176767676717171303030303040404051767676717171713030303040404040517676717171717130303040404040405176717171717171303040404040404051767676767676763040404040404040565656565656565642404040404040405676565656565656',
        '3030303030303030517676767676717130303030303040405176767676717171303030303040404051767676717171713030303040404040517676717171717130303040404040405176717171717171303040404040404051717171717171713240404040404040515676767676767642424040404040405656765656565656',
        '3230303030303030517176767676767132303030303030405171767676767171323030303030404051717676767171713230303030404040517176767171717132303030404040405171767171717171303030404040404051517676767676763230404040404040515656565656565642424040404040405656765656565656',
        '3230303030303030517176767676767132303030303030405171767676767171323030303030404051717676767171713230303030404040517176767171717132303030404040405171767171717171303030404040404051517171717171713232404040404040515156767676767642424240404040405656567656565656',
        '3232303030303030517171767676767632323030303030305171717676767671323230303030304051717176767671713232303030304040517171767671717130323030304040405151717671717171303030304040404051515176767676763232304040404040515156565656565642424240404040405656567656565656',
        '3232303030303030517171767676767632323030303030305171717676767671323230303030304051717176767671713232303030304040517171767671717130323030304040405151717671717171303030304040404051515171717171713232324040404040515151567676767642424242404040405656565676565656',
        '3232323030303030517171717676767632323230303030305171717176767676323232303030303051717171767676713032323030303040515171717676717130303230303040405151517176717171303030303040404051515151767676763232323040404040515151565656565642424242404040405656565676565656',
        '3232323030303030517171717676767632323230303030305171717176767676323232303030303051717171767676713032323030303040515171717676717130303230303040405151517176717171303030303040404051515151717171713232323240404040515151515676767642424242424040405656565656765656',
        '3232323230303030517171717176767632323232303030305171717171767676303232323030303051517171717676763030323230303030515151717176767130303032303030405151515171767171303030303030404051515151517676763232323230404040515151515656565642424242424040405656565656765656',
        '3232323230303030517171717176767632323232303030305171717171767676303232323030303051517171717676763030323230303030515151717176767130303032303030405151515171767171303030303030404051515151517171713232323232404040515151515156767642424242424240405656565656567656',
        '3232323232303030517171717171767630323232323030305151717171717676303032323230303051515171717176763030303232303030515151517171767630303030323030305151515151717671303030303030304051515151515176763232323232304040515151515156565642424242424240405656565656567656',
        '3232323232303030517171717171767630323232323030305151717171717676303032323230303051515171717176763030303232303030515151517171767630303030323030305151515151717671303030303030304051515151515171713232323232324040515151515151567642424242424242405656565656565676',
        '3032323232323030515171717171717630303232323230305151517171717176303030323232303051515151717171763030303032323030515151515171717630303030303230305151515151517176303030303030303051515151515151763232323232323040515151515151565642424242424242405656565656565676',
        '3032323232323030515171717171717630303232323230305151517171717176303030323232303051515151717171763030303032323030515151515171717630303030303230305151515151517176303030303030303051515151515151713232323232323240515151515151515642424242424242405656565656565656',
        '3030323232323230515151717171717130303032323232305151515171717171303030303232323051515151517171713030303030323230515151515151717130303030303032305151515151515171303030303030303051515151515151513232323232323230515151515151515642424242424242405656565656565656',
        '3030303030303030517676767676717130303030303040405176767676717171303030303040404051767676717171713030303040404040517676717171717130303040404040405176717171717171303040404040404051717171717171713040404040404040567676767676767640404040404040405656565656565656',
        '3030303030303030517676767676717130303030303040405176767676717171303030303040404051767676717171713030303040404040517676717171717130303040404040405176717171717171303040404040404051717171717171713040404040404040517676767676767642404040404040405656565656565656',
        '3230303030303030517176767676767132303030303030405171767676767171323030303030404051717676767171713230303030404040517176767171717132303030404040405171767171717171323030404040404051717171717171713030404040404040515676767676767632404040404040405656565656565656',
        '3230303030303030517176767676767132303030303030405171767676767171323030303030404051717676767171713230303030404040517176767171717132303030404040405171767171717171323030404040404051717171717171713230404040404040515176767676767642424040404040405656565656565656',
        '3232303030303030517171767676767632323030303030305171717676767671323230303030304051717176767671713232303030304040517171767671717132323030304040405171717671717171303230304040404051517171717171713030304040404040515156767676767632324040404040405656565656565656',
        '3232303030303030517171767676767632323030303030305171717676767671323230303030304051717176767671713232303030304040517171767671717132323030304040405171717671717171303230304040404051517171717171713232304040404040515151767676767642424240404040405656565656565656',
        '3232323030303030517171717676767632323230303030305171717176767676323232303030303051717171767676713232323030303040517171717676717130323230303040405151717176717171303032303040404051515171717171713030303040404040515151567676767632323240404040405656565656565656',
        '3232323030303030517171717676767632323230303030305171717176767676323232303030303051717171767676713232323030303040517171717676717130323230303040405151717176717171303032303040404051515171717171713232323040404040515151517676767642424242404040405656565656565656',
        '3232323230303030517171717176767632323232303030305171717171767676323232323030303051717171717676763032323230303030515171717176767130303232303030405151517171767171303030323030404051515151717171713030303030404040515151515676767632323232404040405656565656565656',
        '3232323230303030517171717176767632323232303030305171717171767676323232323030303051717171717676763032323230303030515171717176767130303232303030405151517171767171303030323030404051515151717171713232323230404040515151515176767642424242424040405656565656565656',
        '3232323232303030517171717171767632323232323030305171717171717676303232323230303051517171717176763030323232303030515151717171767630303032323030305151515171717671303030303230304051515151517171713030303030304040515151515156767632323232324040405656565656565656',
        '3232323232303030517171717171767632323232323030305171717171717676303232323230303051517171717176763030323232303030515151717171767630303032323030305151515171717671303030303230304051515151517171713232323232304040515151515151767642424242424240405656565656565656',
        '3232323232323030517171717171717630323232323230305151717171717176303032323232303051515171717171763030303232323030515151517171717630303030323230305151515151717176303030303032303051515151515171713030303030303040515151515151567632323232323240405656565656565656',
        '3232323232323030517171717171717630323232323230305151717171717176303032323232303051515171717171763030303232323030515151517171717630303030323230305151515151717176303030303032303051515151515171713232323232323040515151515151517642424242424242405656565656565656',
        '3032323232323230515171717171717130303232323232305151517171717171303030323232323051515151717171713030303032323230515151515171717130303030303232305151515151517171303030303030323051515151515151713030303030303030515151515151515632323232323232405656565656565656',
        '3032323232323230515171717171717130303232323232305151517171717171303030323232323051515151717171713030303032323230515151515171717130303030303232305151515151517171303030303030323051515151515151713232323232323230515151515151515642424242424242405656565656565656',
        '3030303030303030517676767676717130303030303040405176767676717171303030303040404051767676717171713030303040404040517676717171717130303040404040405176717171717171303040404040404051717171717171713040404040404040517171717171717130404040404040405676767676767676',
        '3030303030303030517676767676767130303030303030405176767676767171303030303030404051767676767171713030303030404040517676767171717130303030404040405176767171717171303030404040404051767171717171713030404040404040517676767676767630404040404040405656565656565656',
        '3030303030303030517676767676767130303030303030405176767676767171303030303030404051767676767171713030303030404040517676767171717130303030404040405176767171717171303030404040404051767171717171713030404040404040517171717171717132404040404040405656767676767676',
        '3230303030303030517176767676767632303030303030305171767676767671323030303030304051717676767671713230303030304040517176767671717132303030304040405171767671717171323030304040404051717671717171713030304040404040515176767676767632304040404040405656565656565656',
        '3230303030303030517176767676767632303030303030305171767676767671323030303030304051717676767671713230303030304040517176767671717132303030304040405171767671717171323030304040404051717671717171713030304040404040515171717171717132324040404040405656567676767676',
        '3232303030303030517171767676767632323030303030305171717676767676323230303030303051717176767676713232303030303040517171767676717132323030303040405171717676717171303230303040404051517176717171713030303040404040515151767676767632323040404040405656565656565656',
        '3232303030303030517171767676767632323030303030305171717676767676323230303030303051717176767676713232303030303040517171767676717132323030303040405171717676717171303230303040404051517176717171713030303040404040515151717171717132323240404040405656565676767676',
        '3232323030303030517171717676767632323230303030305171717176767676323232303030303051717171767676763232323030303030517171717676767130323230303030405151717176767171303032303030404051515171767171713030303030404040515151517676767632323230404040405656565656565656',
        '3232323030303030517171717676767632323230303030305171717176767676323232303030303051717171767676763232323030303030517171717676767130323230303030405151717176767171303032303030404051515171767171713030303030404040515151517171717132323232404040405656565656767676',
        '3232323230303030517171717176767632323232303030305171717171767676323232323030303051717171717676763032323230303030515171717176767630303232303030305151517171767671303030323030304051515151717671713030303030304040515151515176767632323232304040405656565656565656',
        '3232323230303030517171717176767632323232303030305171717171767676323232323030303051717171717676763032323230303030515171717176767630303232303030305151517171767671303030323030304051515151717671713030303030304040515151515171717132323232324040405656565656567676',
        '3232323232303030517171717171767632323232323030305171717171717676303232323230303051517171717176763030323232303030515151717171767630303032323030305151515171717676303030303230303051515151517176713030303030303040515151515151767632323232323040405656565656565656',
        '3232323232303030517171717171767632323232323030305171717171717676303232323230303051517171717176763030323232303030515151717171767630303032323030305151515171717676303030303230303051515151517176713030303030303040515151515151717132323232323240405656565656565676',
        '3232323232323030517171717171717630323232323230305151717171717176303032323232303051515171717171763030303232323030515151517171717630303030323230305151515151717176303030303032303051515151515171763030303030303030515151515151517632323232323230405656565656565656',
        '3232323232323030517171717171717630323232323230305151717171717176303032323232303051515171717171763030303232323030515151517171717630303030323230305151515151717176303030303032303051515151515171763030303030303030515151515151517132323232323232405656565656565656',
        '3032323232323230515171717171717130303232323232305151517171717171303030323232323051515151717171713030303032323230515151515171717130303030303232305151515151517171303030303030323051515151515151713030303030303030515151515151515132323232323232305656565656565656',
        '3030303030303030517676767676767130303030303030405176767676767171303030303030404051767676767171713030303030404040517676767171717130303030404040405176767171717171303030404040404051767171717171713030404040404040517171717171717130404040404040405676767676767676',
        '3030303030303030517676767676767130303030303030405176767676767171303030303030404051767676767171713030303030404040517676767171717130303030404040405176767171717171303030404040404051767171717171713030404040404040517171717171717130404040404040405676767676767676',
        '3230303030303030517176767676767632303030303030305171767676767671323030303030304051717676767671713230303030304040517176767671717132303030304040405171767671717171323030304040404051717671717171713230304040404040517171717171717132304040404040405656767676767676',
        '3230303030303030517176767676767632303030303030305171767676767671323030303030304051717676767671713230303030304040517176767671717132303030304040405171767671717171323030304040404051717671717171713230304040404040517171717171717132304040404040405656767676767676',
        '3232303030303030517171767676767632323030303030305171717676767676323230303030303051717176767676713232303030303040517171767676717132323030303040405171717676717171323230303040404051717176717171713032303040404040515171717171717132323040404040405656567676767676',
        '3232303030303030517171767676767632323030303030305171717676767676323230303030303051717176767676713232303030303040517171767676717132323030303040405171717676717171323230303040404051717176717171713032303040404040515171717171717132323040404040405656567676767676',
        '3232323030303030517171717676767632323230303030305171717176767676323232303030303051717171767676763232323030303030517171717676767132323230303030405171717176767171303232303030404051517171767171713030323030404040515151717171717132323230404040405656565676767676',
        '3232323030303030517171717676767632323230303030305171717176767676323232303030303051717171767676763232323030303030517171717676767132323230303030405171717176767171303232303030404051517171767171713030323030404040515151717171717132323230404040405656565676767676',
        '3232323230303030517171717176767632323232303030305171717171767676323232323030303051717171717676763232323230303030517171717176767630323232303030305151717171767671303032323030304051515171717671713030303230304040515151517171717132323232304040405656565656767676',
        '3232323230303030517171717176767632323232303030305171717171767676323232323030303051717171717676763232323230303030517171717176767630323232303030305151717171767671303032323030304051515171717671713030303230304040515151517171717132323232304040405656565656767676',
        '3232323232303030517171717171767632323232323030305171717171717676323232323230303051717171717176763032323232303030515171717171767630303232323030305151517171717676303030323230303051515151717176713030303032303040515151515171717132323232323040405656565656567676',
        '3232323232303030517171717171767632323232323030305171717171717676323232323230303051717171717176763032323232303030515171717171767630303232323030305151517171717676303030323230303051515151717176713030303032303040515151515171717132323232323040405656565656567676',
        '3232323232323030517171717171717632323232323230305171717171717176303232323232303051517171717171763030323232323030515151717171717630303032323230305151515171717176303030303232303051515151517171763030303030323030515151515151717132323232323230405656565656565676',
        '3232323232323030517171717171717632323232323230305171717171717176303232323232303051517171717171763030323232323030515151717171717630303032323230305151515171717176303030303232303051515151517171763030303030323030515151515151717132323232323230405656565656565676',
        '3232323232323230517171717171717130323232323232305151717171717171303032323232323051515171717171713030303232323230515151517171717130303030323232305151515151717171303030303032323051515151515171713030303030303230515151515151517132323232323232305656565656565656',
        '3232323232323230517171717171717130323232323232305151717171717171303032323232323051515171717171713030303232323230515151517171717130303030323232305151515151717171303030303032323051515151515171713030303030303230515151515151517132323232323232305656565656565656'
    ]
    walks = [
        ['儝儀儽'],
        ['儝儀儽儀儝儀儽', '儝儂儼儠儛儠儼儁', '儁儐儡儜儀儻儀儛儀儽', '儁儒儠儱儠儜儀儹儀儙儀儽', '儁儔儠儳儠儜儀儷儀儗儀儽', '儁儖儠儵儠儜儀儵儀儕儀儽', '儁儘儠儷儠儜儀儳儀儓儀儽', '儁儚儠儹儠儜儀儱儀儑儀儽', '儁儜儠儻儠儜儂儽'],
        ['儝儀儽儀儝儀儽儀儝儀儽', '儝億儼儠儛儠儻儠儛儠儼儃', '儁儐儡儜儀儻儀儛儀儻儀儛儀儼儡儰儁', '儁儒儠儱儠儜儀儹儀儙儀儹儀儙儀儼儠儑儠儲儁', '儁儔儠儳儠儜儀儷儀儗儀儷儀儗儀儼儠儓儠儴儁', '儁儖儠儵儠儜儀儵儀儕儀儵儀儕儀儼儠儕儠儶儁', '儁儘儠儷儠儜儀儳儀儓儀儳儀儓儀儼儠儗儠儸儁', '儁儚儠儹儠儜儀儱儀儑儀儱儀儑儀儼儠儙儠儺儁', '儁儜儠儻儠儜億儼儠儛儠儼儁', '儃儐儣儜儀儻儀儛儀儻儀儛儀儽', '儃儒儠儱儠儑儠儱儠儜儀儹儀儙儀儹儀儙儀儽', '儃儔儠儳儠儓儠儳儠儜儀儷儀儗儀儷儀儗儀儽', '儃儖儠儵儠儕儠儵儠儜儀儵儀儕儀儵儀儕儀儽', '儃儘儠儷儠儗儠儷儠儜儀儳儀儓儀儳儀儓儀儽', '儃儚儠儹儠儙儠儹儠儜儀儱儀儑儀儱儀儑儀儽', '儃儜儠儻儠儛儠儻儠儜億儽']
    ]
    positions = [
        ['一一丁丂七丄丅丆万丈三上下丌不与一丝东丛业丙丘丗世丕且专丒丑丐丏'],
        ['一一丁丂七丄丅丆万丈三上下丌不与一丝东丛业丙丘丗世丕且专丒丑丐丏一丞丟丠両丢丣两严並丧丨丩个丫丬一主为丹丸丷丶丵临丳串丱丰丯丮中', '一一丁丂七丄丅丆万丈三上下丌不与一丹丸丷丶丵临丳串丱丰丯丮中丬丏一为丟丠両丢丣两严並丧丨丩个丫丐一主丞丝东丛业丙丘丗世丕且专丒丑', '一一丅丆万丈三上下丌不与丏丐丑丒一丁丄丟丞丝东丛业丙丘丗世丕且专一丂七丠両丢丣两严並丧丨丩个丫丬一主为丹丸丷丶丵临丳串丱丰丯丮中', '一一三上下丌不与丏丐丑丒专且丕世一丁丈万丆両丠丟丞丝东丛业丙丘丗一丂七丄丅丢丣两严並丧丨丩个丫丬一主为丹丸丷丶丵临丳串丱丰丯丮中', '一一不与丏丐丑丒专且丕世丗丘丙业一丁丌下上三丈丣丢両丠丟丞丝东丛一丂七丄丅丆万两严並丧丨丩个丫丬一主为丹丸丷丶丵临丳串丱丰丯丮中', '一一丑丒专且丕世丗丘丙业丛东丝丞一丁丐丏与不丌下上严两丣丢両丠丟一丂七丄丅丆万丈三並丧丨丩个丫丬一主为丹丸丷丶丵临丳串丱丰丯丮中', '一一丕世丗丘丙业丛东丝丞丟丠両丢一丁且专丒丑丐丏与不丌丧並严两丣一丂七丄丅丆万丈三上下丨丩个丫丬一主为丹丸丷丶丵临丳串丱丰丯丮中', '一一丙业丛东丝丞丟丠両丢丣两严並一丁丘丗世丕且专丒丑丐丏与丩丨丧一丂七丄丅丆万丈三上下丌不个丫丬一主为丹丸丷丶丵临丳串丱丰丯丮中', '一一丝丞丟丠両丢丣两严並丧丨丩个一丁东丛业丙丘丗世丕且专丒丑丐丫一丂七丄丅丆万丈三上下丌不与丏丬一主为丹丸丷丶丵临丳串丱丰丯丮中'],
        ['一一丁丂七丄丅丆万丈三上下丌不与一丝东丛业丙丘丗世丕且专丒丑丐丏一丞丟丠両丢丣两严並丧丨丩个丫丬一主为丹丸丷丶丵临丳串丱丰丯丮中一丼丽举丿乀乁乂乃乄久乆乇么义乊一乙乘乗乖乕乔乓乒乑乐乏乎乍乌之', '一一丁丂七丄丅丆万丈三上下丌不与一乕乔乓乒乑乐乏乎乍乌之乊义么丏一乖主丼丽举丿乀乁乂乃乄久乆乇丐一乗为丹丸丷丶丵临丳串丱丰丯丮丑一乘両丢丣两严並丧丨丩个丫丬中丒一乙丠丟丞丝东丛业丙丘丗世丕且专', '一一丅丆万丈三上下丌不与丏丐丑丒一丁丄丟丞丝东丛业丙丘丗世丕且专一丂七丠両丢丣两严並丧丨丩个丫丬一乗乖丹丸丷丶丵临丳串丱丰丯丮中一乘乕为主丼丽举丿乀乁乂乃乄久乆一乙乔乓乒乑乐乏乎乍乌之乊义么乇', '一一三上下丌不与丏丐丑丒专且丕世一丁丈万丆両丠丟丞丝东丛业丙丘丗一丂七丄丅丢丣两严並丧丨丩个丫丬一乗乖乕乔丷丶丵临丳串丱丰丯丮中一乘乑乒乓丸丹为主丼丽举丿乀乁乂一乙乐乏乎乍乌之乊义么乇乆久乄乃', '一一不与丏丐丑丒专且丕世丗丘丙业一丁丌下上三丈丣丢両丠丟丞丝东丛一丂七丄丅丆万两严並丧丨丩个丫丬一乗乖乕乔乓乒丵临丳串丱丰丯丮中一乘乍乎乏乐乑丶丷丸丹为主丼丽举一乙乌之乊义么乇乆久乄乃乂乁乀丿', '一一丑丒专且丕世丗丘丙业丛东丝丞一丁丐丏与不丌下上严两丣丢両丠丟一丂七丄丅丆万丈三並丧丨丩个丫丬一乗乖乕乔乓乒乑乐丳串丱丰丯丮中一乘义乊之乌乍乎乏临丵丶丷丸丹为一乙么乇乆久乄乃乂乁乀丿举丽丼主', '一一丕世丗丘丙业丛东丝丞丟丠両丢一丁且专丒丑丐丏与不丌丧並严两丣一丂七丄丅丆万丈三上下丨丩个丫丬一乗乖乕乔乓乒乑乐乏乎丱丰丯丮中一乘久乆乇么义乊之乌乍串丳临丵丶一乙乄乃乂乁乀丿举丽丼主为丹丸丷', '一一丙业丛东丝丞丟丠両丢丣两严並一丁丘丗世丕且专丒丑丐丏与丩丨丧一丂七丄丅丆万丈三上下丌不个丫丬一乗乖乕乔乓乒乑乐乏乎乍乌丯丮中一乘乁乂乃乄久乆乇么义乊之丰丱串一乙乀丿举丽丼主为丹丸丷丶丵临丳', '一一丝丞丟丠両丢丣两严並丧丨丩个一丁东丛业丙丘丗世丕且专丒丑丐丫一丂七丄丅丆万丈三上下丌不与丏丬一乗乖乕乔乓乒乑乐乏乎乍乌之乊中一乘丽举丿乀乁乂乃乄久乆乇么义丮一乙丼主为丹丸丷丶丵临丳串丱丰丯', '一一三上下丌不与丏丐丑丒专且丕世一丁丈丣丢両丠丟丞丝东丛业丙丘丗一丂万两严並丧丨丩个丫丬中丮丯丰一七丆丽丼主为丹丸丷丶丵临丳串丱一丄丅举丿乀乁乂乃乄久乆乇么义乊一乙乘乗乖乕乔乓乒乑乐乏乎乍乌之', '一一丑丒专且丕世丗丘丙业丛东丝丞一丁丐丏与丩丨丧並严两丣丢両丠丟一丂下丌不个丫丬中丮丯丰丱串丳临一七上三丈丿举丽丼主为丹丸丷丶丵一丄丅丆万乀乁乂乃乄久乆乇么义乊一乙乘乗乖乕乔乓乒乑乐乏乎乍乌之', '一一丙业丛东丝丞丟丠両丢丣两严並一丁丘丗世丕且丯丮中丬丫个丩丨丧一丂丏丐丑丒专丰丱串丳临丵丶丷丸一七与不丌下上乁乀丿举丽丼主为丹一丄丅丆万丈三乂乃乄久乆乇么义乊一乙乘乗乖乕乔乓乒乑乐乏乎乍乌之', '一一両丢丣两严並丧丨丩个丫丬中丮一丁丠丟丞丝东丛业丵临丳串丱丰丯一丂专且丕世丗丘丙丶丷丸丹为主丼一七丒丑丐丏与不丌乃乂乁乀丿举丽一丄丅丆万丈三上下乄久乆乇么义乊一乙乘乗乖乕乔乓乒乑乐乏乎乍乌之', '一一丩个丫丬中丮丯丰丱串丳临丵丶一丁丨丧並严两丣丢両丠主为丹丸丷一丂丗丘丙业丛东丝丞丟丼丽举丿乀一七世丕且专丒丑丐丏与久乄乃乂乁一丄丅丆万丈三上下丌不乆乇么义乊一乙乘乗乖乕乔乓乒乑乐乏乎乍乌之', '一一丱串丳临丵丶丷丸丹为主丼丽举一丁丰丯丮中丬丫个丩丨丧並乁乀丿一丂丛东丝丞丟丠両丢丣两严乂乃乄一七业丙丘丗世丕且专丒丑丐乇乆久一丄丅丆万丈三上下丌不与丏么义乊一乙乘乗乖乕乔乓乒乑乐乏乎乍乌之', '一一丹为主丼丽举丿乀乁乂乃乄久乆一丁丸丷丶丵临丳串丱丰丯丮中丬乇一丂丟丠両丢丣两严並丧丨丩个丫么一七丞丝东丛业丙丘丗世丕且专丒义一丄丅丆万丈三上下丌不与丏丐丑乊一乙乘乗乖乕乔乓乒乑乐乏乎乍乌之']
    ]
    best = [
        '一一一一一一一一一一一一一一一一一一一一一一一一一一一一一一一一',
        '一一一一一一一一一一一一一一一一一丂丂七七丄丄丅丅丆丆万万一一一一丂丂七七丄丄丅丅丆丆万万丈丈丁一一丁丁丁丁丁丁丁丁丁丁丁丁丁丁',
        '一一一一一一一一一一一一一一一一一丂丂七七丄丄丅丅丆丆万万一一一一丂丂七七丄丄丅丅丆丆万万丈丈丁一三三上上下下丌丌不不与与丏丏丁一三三上上下下丌丌不不与与丏丏丁一一丁丁丁丁丁丁丁丁丁丁丁丁丁丁'
    ]
    numbers = {'一': 0, '丁': 1, '丂': 2, '七': 3, '丄': 4, '丅': 5, '丆': 6, '万': 7, '丈': 8, '三': 9, '上': 10, '下': 11, '丌': 12, '不': 13, '与': 14, '丏': 15, '丐': 16, '丑': 17, '丒': 18, '专': 19, '且': 20, '丕': 21, '世': 22, '丗': 23, '丘': 24, '丙': 25, '业': 26, '丛': 27, '东': 28, '丝': 29, '丞': 30, '丟': 31, '丠': 32, '両': 33, '丢': 34, '丣': 35, '两': 36, '严': 37, '並': 38, '丧': 39, '丨': 40, '丩': 41, '个': 42, '丫': 43, '丬': 44, '中': 45, '丮': 46, '丯': 47, '丰': 48, '丱': 49, '串': 50, '丳': 51, '临': 52, '丵': 53, '丶': 54, '丷': 55, '丸': 56, '丹': 57, '为': 58, '主': 59, '丼': 60, '丽': 61, '举': 62, '丿': 63, '乀': 64, '乁': 65, '乂': 66, '乃': 67, '乄': 68, '久': 69, '乆': 70, '乇': 71, '么': 72, '义': 73, '乊': 74, '之': 75, '乌': 76, '乍': 77, '乎': 78, '乏': 79, '乐': 80, '乑': 81, '乒': 82, '乓': 83, '乔': 84, '乕': 85, '乖': 86, '乗': 87, '乘': 88, '乙': 89, '乚': 90, '乛': 91, '乜': 92, '九': 93, '乞': 94, '也': 95}
    run_codes = {'儀': (North, 1), '儁': (North, 2), '儂': (North, 3), '儃': (North, 4), '億': (North, 5), '儐': (East, 1), '儑': (East, 2), '儒': (East, 3), '儓': (East, 4), '儔': (East, 5), '儕': (East, 6), '儖': (East, 7), '儗': (East, 8), '儘': (East, 9), '儙': (East, 10), '儚': (East, 11), '儛': (East, 12), '儜': (East, 13), '儝': (East, 14), '儠': (South, 1), '儡': (South, 2), '儣': (South, 4), '儮': (South, 15), '儰': (West, 1), '儱': (West, 2), '儲': (West, 3), '儳': (West, 4), '儴': (West, 5), '儵': (West, 6), '儶': (West, 7), '儷': (West, 8), '儸': (West, 9), '儹': (West, 10), '儺': (West, 11), '儻': (West, 12), '儼': (West, 13), '儽': (West, 14)}
    return policy, '3232323232323230517676767676767642323232323232305176767676767676423232323232323051767676767676764232323232323230517676767676767642323232323232305176767676767676423232323232323051767676767676764232323232323230517676767676767642323232323232305676767676767676', {'0': (North, 16, East, 1), '1': (North, 16, West, -1), '2': (East, 1, North, 16), '3': (East, 1, South, -16), '4': (South, -16, East, 1), '5': (South, -16, West, -1), '6': (West, -1, North, 16), '7': (West, -1, South, -16)}, walks, positions, best, numbers, run_codes, '儮儐', '儀', '儰'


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
            elif num_items(Items.Fertilizer) >= max_drones():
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
    # 偶行偶列留给主作物。支撑格只由所属分区种植，避免草与胡萝卜同时翻地。
    x, y = position
    x0, x1, y0, y1 = bounds
    return x0 <= x < x1 and y0 <= y < y1 and (x % 2 != 0 or y % 2 != 0)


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
