from __builtins__ import *
# 完整轮时间：该版本未实机打榜。
# 生成自：simulator/optimizer/pumpkin_multi_gen.py
# 生成配置：scripts/templates/leaderboard/lb_pumpkins.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。

def lb_pumpkins():
    set_world_size(32)
    clear()
    dispatch(0, 16)

JOBS = ((0, 0, 6), (7, 0, 7), (15, 0, 8), (24, 0, 8), (0, 7, 7), (8, 8, 8), (16, 16, 8), (17, 9, 6), (9, 17, 6), (25, 18, 7), (24, 9, 8), (0, 15, 8), (0, 24, 8), (9, 24, 8), (18, 25, 7), (26, 26, 6))
TARGET = 200000000
PUMPKIN = Entities.Pumpkin
DEAD = Entities.Dead_Pumpkin

def paths_6():
    return (((2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (1, 5), (0, 5), (0, 4), (1, 4), (1, 3), (0, 3), (0, 2), (1, 2), (1, 1), (0, 1), (0, 0), (1, 0)), (North, North, North, North, North, West, West, South, East, South, West, South, East, South, West, South, East), (((North, 1), (West, 17)), ((North, 2), (West, 14), (South, 0)), ((North, 3), (West, 13), (South, 1)), ((North, 4), (West, 10), (South, 2)), ((North, 5), (West, 9), (South, 3)), ((West, 6), (South, 4)), ((East, 5), (West, 7), (South, 9)), ((East, 6), (South, 8)), ((East, 9), (North, 7), (South, 11)), ((East, 4), (North, 6), (West, 8), (South, 10)), ((East, 3), (North, 9), (West, 11), (South, 13)), ((East, 10), (North, 8), (South, 12)), ((East, 13), (North, 11), (South, 15)), ((East, 2), (North, 10), (West, 12), (South, 14)), ((East, 1), (North, 13), (West, 15), (South, 17)), ((East, 14), (North, 12), (South, 16)), ((East, 17), (North, 15)), ((East, 0), (North, 14), (West, 16))), (16, 17, 0, 15, 14, 1, 12, 13, 2, 11, 10, 3, 8, 9, 4, 7, 6, 5), (East,)), (((0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (1, 5), (2, 5), (2, 4), (1, 4), (1, 3), (2, 3), (2, 2), (1, 2), (1, 1), (2, 1), (2, 0), (1, 0)), (North, North, North, North, North, East, East, South, West, South, East, South, West, South, East, South, West), (((East, 17), (North, 1)), ((East, 14), (North, 2), (South, 0)), ((East, 13), (North, 3), (South, 1)), ((East, 10), (North, 4), (South, 2)), ((East, 9), (North, 5), (South, 3)), ((East, 6), (South, 4)), ((East, 7), (West, 5), (South, 9)), ((West, 6), (South, 8)), ((North, 7), (West, 9), (South, 11)), ((East, 8), (North, 6), (West, 4), (South, 10)), ((East, 11), (North, 9), (West, 3), (South, 13)), ((North, 8), (West, 10), (South, 12)), ((North, 11), (West, 13), (South, 15)), ((East, 12), (North, 10), (West, 2), (South, 14)), ((East, 15), (North, 13), (West, 1), (South, 17)), ((North, 12), (West, 14), (South, 16)), ((North, 15), (West, 17)), ((East, 16), (North, 14), (West, 0))), (0, 17, 16, 1, 14, 15, 2, 13, 12, 3, 10, 11, 4, 9, 8, 5, 6, 7), (West,))

def paths_7():
    return (((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (2, 2), (2, 1), (1, 1), (1, 2), (1, 3), (2, 3), (2, 4), (2, 5), (2, 6), (1, 6), (0, 6), (0, 5), (1, 5), (1, 4), (0, 4), (0, 3), (0, 2), (0, 1)), (East, East, East, North, North, West, South, West, North, North, East, North, North, North, West, West, South, East, South, West, South, South, South), (((East, 1), (North, 23)), ((East, 2), (North, 8), (West, 0)), ((East, 3), (North, 7), (West, 1)), ((North, 4), (West, 2)), ((North, 5), (West, 7), (South, 3)), ((West, 6), (South, 4)), ((East, 5), (North, 11), (West, 9), (South, 7)), ((East, 4), (North, 6), (West, 8), (South, 2)), ((East, 7), (North, 9), (West, 23), (South, 1)), ((East, 6), (North, 10), (West, 22), (South, 8)), ((East, 11), (North, 19), (West, 21), (South, 9)), ((North, 12), (West, 10), (South, 6)), ((North, 13), (West, 19), (South, 11)), ((North, 14), (West, 18), (South, 12)), ((West, 15), (South, 13)), ((East, 14), (West, 16), (South, 18)), ((East, 15), (South, 17)), ((East, 18), (North, 16), (South, 20)), ((East, 13), (North, 15), (West, 17), (South, 19)), ((East, 12), (North, 18), (West, 20), (South, 10)), ((East, 19), (North, 17), (South, 21)), ((East, 10), (North, 20), (South, 22)), ((East, 9), (North, 21), (South, 23)), ((East, 8), (North, 22), (South, 0))), (0, 1, 2, 3, -1, -1, -1, 23, 8, 7, 4, -1, -1, -1, 22, 9, 6, 5, -1, -1, -1, 21, 10, 11, -1, -1, -1, -1, 20, 19, 12, -1, -1, -1, -1, 17, 18, 13, -1, -1, -1, -1, 16, 15, 14, -1, -1, -1, -1), (South,)), (((3, 3), (3, 4), (3, 5), (3, 6), (4, 6), (5, 6), (6, 6), (6, 5), (5, 5), (4, 5), (4, 4), (5, 4), (6, 4), (6, 3), (6, 2), (6, 1), (6, 0), (5, 0), (4, 0), (4, 1), (5, 1), (5, 2), (5, 3), (4, 3), (4, 2)), (North, North, North, East, East, East, South, West, West, South, East, East, South, South, South, South, West, West, North, East, North, North, West, South), (((East, 23), (North, 1)), ((East, 10), (North, 2), (South, 0)), ((East, 9), (North, 3), (South, 1)), ((East, 4), (South, 2)), ((East, 5), (West, 3), (South, 9)), ((East, 6), (West, 4), (South, 8)), ((West, 5), (South, 7)), ((North, 6), (West, 8), (South, 12)), ((East, 7), (North, 5), (West, 9), (South, 11)), ((East, 8), (North, 4), (West, 2), (South, 10)), ((East, 11), (North, 9), (West, 1), (South, 23)), ((East, 12), (North, 8), (West, 10), (South, 22)), ((North, 7), (West, 11), (South, 13)), ((North, 12), (West, 22), (South, 14)), ((North, 13), (West, 21), (South, 15)), ((North, 14), (West, 20), (South, 16)), ((North, 15), (West, 17)), ((East, 16), (North, 20), (West, 18)), ((East, 17), (North, 19)), ((East, 20), (North, 24), (South, 18)), ((East, 15), (North, 21), (West, 19), (South, 17)), ((East, 14), (North, 22), (West, 24), (South, 20)), ((East, 13), (North, 11), (West, 23), (South, 21)), ((East, 22), (North, 10), (West, 0), (South, 24)), ((East, 21), (North, 23), (South, 19))), (-1, -1, -1, -1, 18, 17, 16, -1, -1, -1, -1, 19, 20, 15, -1, -1, -1, -1, 24, 21, 14, -1, -1, -1, 0, 23, 22, 13, -1, -1, -1, 1, 10, 11, 12, -1, -1, -1, 2, 9, 8, 7, -1, -1, -1, 3, 4, 5, 6), (North, West,))

def paths_8():
    return (((3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (2, 7), (1, 7), (0, 7), (0, 6), (1, 6), (2, 6), (2, 5), (1, 5), (0, 5), (0, 4), (1, 4), (2, 4), (2, 3), (1, 3), (0, 3), (0, 2), (1, 2), (2, 2), (2, 1), (1, 1), (0, 1), (0, 0), (1, 0), (2, 0)), (North, North, North, North, North, North, North, West, West, West, South, East, East, South, West, West, South, East, East, South, West, West, South, East, East, South, West, West, South, East, East), (((North, 1), (West, 31)), ((North, 2), (West, 26), (South, 0)), ((North, 3), (West, 25), (South, 1)), ((North, 4), (West, 20), (South, 2)), ((North, 5), (West, 19), (South, 3)), ((North, 6), (West, 14), (South, 4)), ((North, 7), (West, 13), (South, 5)), ((West, 8), (South, 6)), ((East, 7), (West, 9), (South, 13)), ((East, 8), (West, 10), (South, 12)), ((East, 9), (South, 11)), ((East, 12), (North, 10), (South, 16)), ((East, 13), (North, 9), (West, 11), (South, 15)), ((East, 6), (North, 8), (West, 12), (South, 14)), ((East, 5), (North, 13), (West, 15), (South, 19)), ((East, 14), (North, 12), (West, 16), (South, 18)), ((East, 15), (North, 11), (South, 17)), ((East, 18), (North, 16), (South, 22)), ((East, 19), (North, 15), (West, 17), (South, 21)), ((East, 4), (North, 14), (West, 18), (South, 20)), ((East, 3), (North, 19), (West, 21), (South, 25)), ((East, 20), (North, 18), (West, 22), (South, 24)), ((East, 21), (North, 17), (South, 23)), ((East, 24), (North, 22), (South, 28)), ((East, 25), (North, 21), (West, 23), (South, 27)), ((East, 2), (North, 20), (West, 24), (South, 26)), ((East, 1), (North, 25), (West, 27), (South, 31)), ((East, 26), (North, 24), (West, 28), (South, 30)), ((East, 27), (North, 23), (South, 29)), ((East, 30), (North, 28)), ((East, 31), (North, 27), (West, 29)), ((East, 0), (North, 26), (West, 30))), (29, 30, 31, 0, 28, 27, 26, 1, 23, 24, 25, 2, 22, 21, 20, 3, 17, 18, 19, 4, 16, 15, 14, 5, 11, 12, 13, 6, 10, 9, 8, 7), (East,)), (((0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (1, 7), (2, 7), (3, 7), (3, 6), (2, 6), (1, 6), (1, 5), (2, 5), (3, 5), (3, 4), (2, 4), (1, 4), (1, 3), (2, 3), (3, 3), (3, 2), (2, 2), (1, 2), (1, 1), (2, 1), (3, 1), (3, 0), (2, 0), (1, 0)), (North, North, North, North, North, North, North, East, East, East, South, West, West, South, East, East, South, West, West, South, East, East, South, West, West, South, East, East, South, West, West), (((East, 31), (North, 1)), ((East, 26), (North, 2), (South, 0)), ((East, 25), (North, 3), (South, 1)), ((East, 20), (North, 4), (South, 2)), ((East, 19), (North, 5), (South, 3)), ((East, 14), (North, 6), (South, 4)), ((East, 13), (North, 7), (South, 5)), ((East, 8), (South, 6)), ((East, 9), (West, 7), (South, 13)), ((East, 10), (West, 8), (South, 12)), ((West, 9), (South, 11)), ((North, 10), (West, 12), (South, 16)), ((East, 11), (North, 9), (West, 13), (South, 15)), ((East, 12), (North, 8), (West, 6), (South, 14)), ((East, 15), (North, 13), (West, 5), (South, 19)), ((East, 16), (North, 12), (West, 14), (South, 18)), ((North, 11), (West, 15), (South, 17)), ((North, 16), (West, 18), (South, 22)), ((East, 17), (North, 15), (West, 19), (South, 21)), ((East, 18), (North, 14), (West, 4), (South, 20)), ((East, 21), (North, 19), (West, 3), (South, 25)), ((East, 22), (North, 18), (West, 20), (South, 24)), ((North, 17), (West, 21), (South, 23)), ((North, 22), (West, 24), (South, 28)), ((East, 23), (North, 21), (West, 25), (South, 27)), ((East, 24), (North, 20), (West, 2), (South, 26)), ((East, 27), (North, 25), (West, 1), (South, 31)), ((East, 28), (North, 24), (West, 26), (South, 30)), ((North, 23), (West, 27), (South, 29)), ((North, 28), (West, 30)), ((East, 29), (North, 27), (West, 31)), ((East, 30), (North, 26), (West, 0))), (0, 31, 30, 29, 1, 26, 27, 28, 2, 25, 24, 23, 3, 20, 21, 22, 4, 19, 18, 17, 5, 14, 15, 16, 6, 13, 12, 11, 7, 8, 9, 10), (West,))

def dispatch(first, last):
    if last - first == 1:
        x, y, size = JOBS[first]
        work(x, y, size)
        return
    middle = (first + last) // 2
    child = spawn_drone(dispatch, middle, last)
    dispatch(first, middle)
    wait_for(child)

def walk_to(x, y):
    dx = (x - get_pos_x()) % 32
    dy = (y - get_pos_y()) % 32
    if dx > 16:
        for _ in range(32 - dx):
            move(West)
    else:
        for _ in range(dx):
            move(East)
    if dy > 16:
        for _ in range(32 - dy):
            move(South)
    else:
        for _ in range(dy):
            move(North)

def work(x, y, size):
    width = size // 2
    if size == 6:
        own, other = paths_6()
    elif size == 7:
        own, other = paths_7()
    else:
        own, other = paths_8()
    balanced = True and size == 7
    if balanced:
        walk_to(x + 3, y)
    else:
        walk_to(x + width - 1, y)
    cold = True
    wave = 0
    began = get_time()
    while num_items(Items.Pumpkin) < TARGET:
        start_y = get_pos_y()
        w = water_line(size)
        if balanced:
            entry = x + 3
            if start_y - y < 3:
                entry = x + 4
            child = spawn_drone(assist, x, y, entry, 7, other, cold, w)
            ready = half(x, y, 7, own, cold, w)
        else:
            child = spawn_drone(assist, x + width, y, x + width, size - width, other, cold, w)
            ready = half(x, y, width, own, cold, w)
        child_ready = wait_for(child)
        if not ready or not child_ready or num_items(Items.Pumpkin) >= TARGET:
            break
        harvest()
        cold = False
        wave += 1


def water_line(size):
    if get_time() < 90:
        return 0.40
    if size == 6:
        return 0.8
    if size == 7:
        return 0.7
    return 0.6

def assist(x, y, entry, width, route, cold, w):
    for _ in range(entry - get_pos_x()):
        move(East)
    return half(x, y, width, route, cold, w)

def wet(w):
    if get_water() < w and num_items(Items.Water) >= 32:
        use_item(Items.Water)


def ready_by():
    water = get_water()
    now = get_time()
    return now + 3.81 / (1 + 2.7 * water)


def advance(pos, count, steps, closing):
    if pos + 1 < count:
        move(steps[pos])
        return pos + 1
    for d in closing:
        move(d)
    return 0

def step_to(cx, cy, x, y):
    for _ in range(x - cx):
        move(East)
    for _ in range(cx - x):
        move(West)
    for _ in range(y - cy):
        move(North)
    for _ in range(cy - y):
        move(South)

def go_near(cx, cy, x, y):
    if x < cx:
        step_to(cx, cy, x + 1, y)
        return West
    if x > cx:
        step_to(cx, cy, x - 1, y)
        return East
    if y < cy:
        step_to(cx, cy, x, y + 1)
        return South
    if y > cy:
        step_to(cx, cy, x, y - 1)
        return North
    return None

def half(x0, y0, width, route, cold, w):
    points, steps, neighbors, rank, closing = route
    count = len(points)
    pos = rank[get_pos_x() - x0 + width * (get_pos_y() - y0)]
    eta = {}
    started = get_time()
    for i in range(count):
        if i % 4 == 0 and num_items(Items.Pumpkin) >= TARGET:
            return False
        if cold:
            till()
        plant(PUMPKIN)
        pos = advance(pos, count, steps, closing)
    for i in range(count):
        if i % 4 == 0 and num_items(Items.Pumpkin) >= TARGET:
            return False
        if not can_harvest():
            if get_entity_type() == DEAD:
                plant(PUMPKIN)
            wet(w)
            eta[pos] = ready_by()
        pos = advance(pos, count, steps, closing)
    pending = list(eta)
    index = 0
    doses = 0
    visits = 0
    while eta:
        if visits % 4 == 0 and num_items(Items.Pumpkin) >= TARGET:
            return False
        visits += 1
        now = get_time()
        cx, cy = points[pos]
        if index >= len(pending):
            pending = list(eta)
            index = 0
        target = pending[index]
        index += 1
        x, y = points[target]
        if width == 7:
            if cx == 3 and x != 3 and cy != y:
                step_to(cx, cy, x, cy)
                cx = x
            elif x == 3 and cx != 3:
                step_to(cx, cy, cx, y)
                cy = y
        d = go_near(cx, cy, x, y)
        if d != None:
            px = get_pos_x() - x0
            py = get_pos_y() - y0
            pos = rank[px + width * py]
            key = measure()
            if key != None and key == measure(d):
                eta.pop(target)
                continue
            if eta[target] <= get_time() and get_entity_type(d) == PUMPKIN:
                eta.pop(target)
                continue
            move(d)
            pos = target
        if can_harvest():
            eta.pop(target)
            continue
        if get_entity_type() != PUMPKIN:
            plant(PUMPKIN)
            wet(w)
            eta[target] = ready_by()
        if len(eta) <= 3 and doses < 2:
            spent, grown = force(w)
            doses += spent
            if grown:
                eta.pop(target)
                continue
            if spent:
                eta[target] = ready_by()
    return True


def pick(eta, points, cx, cy, now):
    best = 10000
    target = 0
    for cell in eta:
        x, y = points[cell]
        distance = abs(cx - x) + abs(cy - y)
        delay = eta[cell] - now
        if delay > 0:
            distance += delay * 14
        if distance < best:
            best = distance
            target = cell
    return target

def force(w):
    units = 1
    if get_water() < 0.50:
        units = 2
    # Leave one action per drone in stock and room for two live doses per half.
    if num_items(Items.Fertilizer) < 32 * units or num_items(Items.Weird_Substance) >= 491520:
        return 0, False
    if not use_item(Items.Fertilizer, units):
        return 0, False
    if get_entity_type() == DEAD:
        plant(PUMPKIN)
        wet(w)
        return 1, False
    return 1, can_harvest()

if __name__ == "__main__":
    lb_pumpkins()
