from __builtins__ import *
# 完整轮时间：本地验收中。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 来源：enihsyou/The-Farmer-Was-Replaced，blob 0f9dcb9479abcf8219819eaa38c0bd6f785196b3。


def lb_carrots():
    launch(0)


def launch(owner):
    for direction in APPROACH[owner]:
        move(direction)
    children = []
    for child in CHILDREN[owner]:
        children.append(spawn_drone(launch, child))
    x, y = ORIGINS[owner]
    produce(x, y)
    for child in children:
        wait_for(child)


def produce(x, y):
    global decode
    global checking
    decode = build_decode(x, y)
    #@start
    for _ in range(CHECK_LAP):
        sweep()
    checking = True
    while not sweep():
        continue


def hydrate(water):
    if water >= 0.90:
        return
    stock = num_items(Items.Water)
    if stock < 12:
        if stock >= MIN_WATER and water < 0.25:
            use_item(Items.Water, 1)
    elif stock < 32:
        if water < 0.50:
            use_item(Items.Water, 1)
    elif stock < 72:
        if water < 0.75:
            use_item(Items.Water, 1)
    elif stock <= 100:
        use_item(Items.Water, 1)
    else:
        if water < 0.75:
            use_item(Items.Water, 2)
        else:
            use_item(Items.Water, 1)


def reject():
    return 0


def reuse_grass():
    return 1


def cross_grass():
    return 2


#@core
def visit_core():
    #@globals
    if checking and num_items(Items.Carrot) >= 2000000000:
        return True
    e = entity
    if growing:
        if not can_harvest():
            hydrate(get_water())
            while not can_harvest():
                pass
        if growing == 2:
            harvest()  # 越区生产
        else:
            harvest()  # 本区生产
        e = None
    elif not soil:
        till()
        soil = True
        e = None
    c = wish
    if c:
        wish = None
        if e != c:
            if e and e != GRASS:
                harvest()  # 清支撑
            plant(c)  # 种支撑
        entity = c
        growing = 0
        return False
    if e and e != GRASS:
        harvest()  # 清支撑
    hydrate(get_water())
    plant(Entities.Carrot)  # 首种生产
    accepted = decode[get_companion()]()
    while not accepted:
        harvest()  # 重抽
        plant(Entities.Carrot)  # 重抽
        accepted = decode[get_companion()]()
    growing = accepted
    entity = None
    return False


#@support
def visit_support():
    #@globals
    c = wish
    wish = None
    dirty = False
    if entity != GRASS:
        harvest()  # 清支撑
    if c != GRASS:
        plant(c)  # 种支撑
    entity = c

#@warm
def warmup(decode_goal):
    wanted = WARM_EMPTY
    refs = WARM_ZERO
    growing_until = WARM_ZERO
    plants = WARM_GRASS
    soil = WARM_FALSE
    companion = WARM_UNSET
    cursor = 0
    live = 0
    while True:
        now = get_time()
        sowing = now < WARM_SECONDS
        if not sowing and not live:
            break
        for at, travel in WARM_NEAR[cursor]:
            kind = plants[at]
            wish = wanted[at]
            if kind == CARROT:
                if growing_until[at] > now + travel:
                    continue
                support = companion[at]
                if support >= 0 and plants[support] != wanted[support]:
                    continue
                for step in WARM_PATHS[cursor][at]:
                    move(step)
                cursor = at
                if can_harvest():
                    if support == -2:
                        harvest()  # 越区生产
                    else:
                        harvest()  # 本区生产
                    live -= 1
                    plants[at] = None
                    companion[at] = -3
                    if support >= 0:
                        refs[support] -= 1
                        if not refs[support]:
                            wanted[support] = None
                else:
                    hydrate(get_water())
                    growing_until[at] = get_time() + 0.12
                break
            if wish:
                if kind == wish:
                    continue
                for step in WARM_PATHS[cursor][at]:
                    move(step)
                cursor = at
                if WARM_CORE[at] and not soil[at]:
                    till()
                    soil[at] = True
                elif kind and kind != GRASS:
                    harvest()  # 清支撑
                if wish != GRASS or soil[at]:
                    plant(wish)  # 种支撑
                plants[at] = wish
                break
            if not sowing or not WARM_CORE[at]:
                continue
            for step in WARM_PATHS[cursor][at]:
                move(step)
            cursor = at
            if not soil[at]:
                till()
                soil[at] = True
            elif kind and kind != GRASS:
                harvest()  # 清支撑
            hydrate(get_water())
            plant(Entities.Carrot)  # 首种生产
            support, kind = decode_goal[get_companion()]
            while not take_request(at, support, kind, wanted, refs, plants, companion):
                harvest()  # 重抽
                plant(Entities.Carrot)  # 重抽
                support, kind = decode_goal[get_companion()]
            plants[at] = CARROT
            companion[at] = support
            live += 1
            growing_until[at] = get_time() + 6.5 / (1 + 4 * get_water())
            break
    for step in WARM_PATHS[cursor][START_SITE]:
        move(step)
    resume_sweep(plants, soil)


def take_request(at, other, kind, wanted, refs, plants, companion):
    if other < 0:
        return other != -3
    request = wanted[other]
    if request and request != kind:
        return False
    if plants[other] == CARROT:
        next_site = other
        while next_site >= 0:
            if next_site == at:
                return False
            if plants[next_site] != CARROT:
                break
            next_site = companion[next_site]
    wanted[other] = kind
    refs[other] += 1
    return True
