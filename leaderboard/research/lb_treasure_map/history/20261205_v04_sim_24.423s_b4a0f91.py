from __builtins__ import *
# 完整轮时间：原版游戏随机模拟 24.423 秒（295 轮，累计 7204.782 游戏秒）。


def lb_treasure_map():
    size = get_world_size()
    middle = (size - 1) // 2
    plane = size * size
    shifts = {"E": 1, "W": -1, "N": size, "S": -size, "D": plane}
    neighbors = []
    for y in range(size):
        for x in range(size):
            east = 1
            west = -1
            north = size
            south = -size
            if x == size - 1:
                east -= size
            if x == 0:
                west += size
            if y == size - 1:
                north -= plane
            if y == 0:
                south += plane
            neighbors.append(((east, East), (west, West), (north, North), (south, South)))
    for cycle in range(64):
        # 靠近下一块且井位居中时，沿用当前井比回到地表更省动作。
        if cycle == 0 or (-get_pos_z()) % 16 < 14 or abs(get_pos_x() - middle) + abs(get_pos_y() - middle) > 3:
            clear()
            for _ in range(middle):
                move(East)
                move(North)
        for _ in range(16):
            if get_ground_type() == Grounds.Basalt:
                break
            if not dig():
                return
        target = measure()
        if target == None or not treasure_tunnel(target[0], target[1]):
            return
        for _ in range(32):
            if get_ground_type() == Grounds.Treasure_Map:
                break
            if not dig():
                return
        path = measure()
        if path == None:
            return
        start = target[1] * size + target[0]
        if not treasure_route(path, start, plane, shifts, neighbors):
            return
        if get_entity_type() != Entities.Underground_Treasure or not harvest():
            return
        if num_items(Items.Gold) >= 115000:
            return


def treasure_route(path, start, plane, shifts, neighbors):
    cells = {}
    point = start
    for letter in path:
        point += shifts[letter]
        cells[point] = True
    goal = point
    if not dig():
        return False
    point = start + plane
    while point != goal:
        below = point + plane
        if below not in cells:
            point = treasure_layer(cells, point, plane, neighbors)
            if point == None:
                return False
            below = point + plane
        if not dig():
            return False
        point = below
    return True


def treasure_layer(cells, point, plane, neighbors):
    queue = [point]
    came_from = {point: None}
    head = 0
    while head < len(queue):
        p = queue[head]
        head += 1
        for offset, direction in neighbors[p % plane]:
            q = p + offset
            if q in cells and q not in came_from:
                came_from[q] = (p, direction)
                if q + plane in cells:
                    route = []
                    cursor = q
                    while cursor != point:
                        cursor, direction = came_from[cursor]
                        route.append(direction)
                    while route:
                        if not move(route.pop()):
                            return None
                    return q
                queue.append(q)
    return None


def treasure_tunnel(tx, ty):
    # Basalt横移时只清除中间柱，借坍塌降低下一柱；末柱交给找图循环。
    dx = tx - get_pos_x()
    dy = ty - get_pos_y()
    horizontal = East
    if dx < 0:
        dx = -dx
        horizontal = West
    vertical = North
    if dy < 0:
        dy = -dy
        vertical = South
    left = dx + dy
    for direction, count in [(horizontal, dx), (vertical, dy)]:
        for _ in range(count):
            if not move(direction):
                return False
            left -= 1
            if left and not dig():
                return False
    return True



if __name__ == "__main__":
    lb_treasure_map()
