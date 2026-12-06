from __builtins__ import *
# Copyright (c) [2026] [lywlucas]; MIT 许可见 lywlucas_LICENSE.txt。
# 来源：https://github.com/lywlucas/The_Farmer_was_Replaced/tree/99091a59855da87276573fe37d1bb7e3854704de
# 偶数田沿哈密顿环追果，空余时沿安全捷径抄近路；奇数田按整田蛇形走完。
# 摘帽结算骨头：尾巴格数的平方 × 恐龙科技倍率。

DIRECTIONS = [East, North, West, South]
OFFSETS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def bone_dinosaur():
    set_world_size(0)
    clear()
    size = get_world_size()
    level = num_unlocked(Unlocks.Dinosaurs)
    if size < 2 or level < 1:
        quick_print("恐龙：需要至少 2 格田边，并解锁恐龙。")
        return
    scale = 2 ** (level - 1)
    cost = get_cost(Entities.Apple)
    cycle = []
    if size % 2 == 0:
        cycle = build_cycle(size)
    while enough_apples(cost, scale):
        walk_to_origin()
        before = num_items(Items.Bone)
        start = get_time()
        change_hat(Hats.Dinosaur_Hat)
        if cycle:
            chase_apples(size, cycle, cost, scale)
        else:
            snake_round(size)
        change_hat(Hats.Straw_Hat)
        gained = num_items(Items.Bone) - before
        quick_print("恐龙：摘帽结算", gained, "骨头；游戏秒", get_time() - start)
        if gained <= 0:
            quick_print("恐龙：没有吃到苹果，停止。")
            return
    quick_print("恐龙：苹果种料不足。")


def build_cycle(size):
    # 底行向东，中间各行在 x=1..size-1 来回，最左列留给回程。
    cycle = []
    for _ in range(size - 1):
        cycle.append(East)
    cycle.append(North)
    for row in range(1, size):
        direction = West
        if row % 2 == 0:
            direction = East
        for _ in range(size - 2):
            cycle.append(direction)
        if row < size - 1:
            cycle.append(North)
    cycle.append(West)
    for _ in range(size - 1):
        cycle.append(South)
    return cycle


def index_of(size, x, y):
    if y == 0:
        return x
    if x == 0:
        return size * size - y
    if y % 2 == 1:
        return y * (size - 1) + size - x
    return y * (size - 1) + x


def chase_apples(size, cycle, cost, scale):
    total = len(cycle)
    if total == 0:
        return
    # 每格预先列出环上顺序可向前跳的邻居。恐龙帽禁止环绕，越界格直接略过。
    shortcuts = []
    for _ in cycle:
        shortcuts.append([])
    for y in range(size):
        for x in range(size):
            index = index_of(size, x, y)
            for i in range(4):
                dx, dy = OFFSETS[i]
                nx = x + dx
                ny = y + dy
                if nx >= 0 and nx < size and ny >= 0 and ny < size:
                    shift = (index_of(size, nx, ny) - index) % total
                    if shift > 1:
                        shortcuts[index].append((shift, DIRECTIONS[i]))
    # 先分配好队列；尾尖前方的空段才可抄近路，包住整条尾巴的环顺序必须保持不变。
    trail = []
    for _ in cycle:
        trail.append(0)
    tail = 0
    eaten = 0
    cursor = 0
    while get_entity_type() == Entities.Apple:
        next_apple = measure()
        if next_apple == None:
            return
        goal = index_of(size, next_apple[0], next_apple[1])
        growing = True
        while cursor != goal:
            remaining = (goal - cursor) % total
            room = total
            if eaten > 0:
                room = (trail[tail] - cursor) % total
            stride = 1
            direction = cycle[cursor]
            for shift, turn in shortcuts[cursor]:
                if shift > stride and shift <= remaining and shift < room:
                    stride = shift
                    direction = turn
            if not move(direction):
                return
            if growing:
                trail[(tail + eaten) % total] = cursor
                eaten += 1
                growing = False
                if eaten >= total - 2 or not enough_apples(cost, scale):
                    return
            else:
                trail[(tail + eaten) % total] = cursor
                tail = (tail + 1) % total
            cursor = (cursor + stride) % total


def snake_round(size):
    direction = East
    for row in range(size):
        for _ in range(size - 1):
            if not move(direction):
                return
        if row < size - 1 and not move(North):
            return
        if direction == East:
            direction = West
        else:
            direction = East


def walk_to_origin():
    for x in range(get_pos_x()):
        move(West)
    for y in range(get_pos_y()):
        move(South)


def enough_apples(cost, scale):
    for item in cost:
        if num_items(item) < cost[item] * scale:
            return False
    return True


if __name__ == "__main__":
    bone_dinosaur()
