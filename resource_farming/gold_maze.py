from __builtins__ import *
# 基于 leaderboard/research/lb_maze/history/20261027_v09_2m07.169s_efc2b6b5.py：
# 整田建宫 → 多路探图并补齐 → 树上选驻点 → 互斥分区搬箱 → 收宫重建。

DIRECTIONS = [North, East, South, West]
OFFSETS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
BACK = [2, 3, 0, 1]


def gold_maze():
    set_world_size(0)
    clear()
    size = get_world_size()
    level = num_unlocked(Unlocks.Mazes)
    if level < 1 or size < 2:
        quick_print("迷宫：需要至少 2 格田边，并解锁迷宫科技。")
        return
    cost = size * 2 ** (level - 1)
    workers = min(max_drones(), size * size)
    home = ((size - 1) // 2, (size - 1) // 2)
    while num_items(Items.Weird_Substance) >= cost:
        if not maze_round(size, home, cost, workers):
            return
    quick_print("迷宫：怪异物质不足，下一座需要", cost)


def maze_round(size, home, cost, workers):
    edges = {}
    for y in range(size):
        for x in range(size):
            edges[(x, y)] = {}
    walk_open(home, size)
    if not plant(Entities.Bush) or not use_item(Items.Weird_Substance, cost):
        quick_print("迷宫：建宫失败。")
        return False
    quick_print("迷宫：开新宫", size, get_time())

    # 每台探路机从建宫点沿树的一条分支向前；主机把实际走通的边合并后再补图。
    handles = []
    for direction in range(4):
        if len(handles) < workers - 1 and can_move(DIRECTIONS[direction]):
            handle = spawn_drone(explore_branch, direction, size)
            if handle != None:
                handles.append(handle)
    for handle in handles:
        for cell, next_cell, direction in wait_for(handle):
            connect(edges, cell, next_cell, direction)
    parent, order = complete_map(edges, home)
    if len(order) != size * size:
        quick_print("迷宫：探图不完整，已确认格数", len(order))
        return False

    centers = k_centers(edges, parent, order, workers)
    owned_sets, routes = assign_regions(edges, centers)
    handles = []
    for i in range(1, len(centers)):
        handle = spawn_drone(guard_region, cost, path_from_home(parent, centers[i]), owned_sets[i], routes[i])
        if handle == None:
            quick_print("迷宫：驻守机位不足。")
            # 仍由主机接管未派出的格，已经派出的区域保持互斥。
            for j in range(i, len(centers)):
                for cell in owned_sets[j]:
                    owned_sets[0].add(cell)
                    routes[0][cell] = route_between(parent, centers[0], cell)
            break
        handles.append(handle)
    quick_print("迷宫：探图格数", len(order), "驻守机数", len(handles) + 1)
    ok = guard_region(cost, path_from_home(parent, centers[0]), owned_sets[0], routes[0])
    for handle in handles:
        if wait_for(handle):
            ok = True
    return ok


def walk_open(goal, size):
    for delta, forward, backward in [((goal[0] - get_pos_x()) % size, East, West), ((goal[1] - get_pos_y()) % size, North, South)]:
        if delta <= size // 2:
            for _ in range(delta):
                move(forward)
        else:
            for _ in range(size - delta):
                move(backward)


def position():
    return (get_pos_x(), get_pos_y())


def neighbor(cell, direction):
    dx, dy = OFFSETS[direction]
    return (cell[0] + dx, cell[1] + dy)


def explore_branch(direction, size):
    paths = []
    # 初始迷宫是树。探路的每一步排除原路，走到叶子为止，同时记下路口的其他开放边。
    for _ in range(size * size):
        cell = position()
        if not move(DIRECTIONS[direction]):
            break
        next_cell = position()
        paths.append((cell, next_cell, direction))
        first = -1
        for d in range(4):
            if d != BACK[direction] and can_move(DIRECTIONS[d]):
                paths.append((next_cell, neighbor(next_cell, d), d))
                if first < 0:
                    first = d
        if first < 0:
            break
        direction = first
    return paths


def connect(edges, cell, next_cell, direction):
    edges[cell][next_cell] = direction
    edges[next_cell][cell] = BACK[direction]


def complete_map(edges, home):
    # 沿归档的补图思路：已确认的双向边直接用，其余边在现场 can_move 验证。
    # 深度优先扫描后回到建宫点；之后按 BFS 顺序从最深叶子挑驻点。
    seen = {home}
    stack = [(home, -1, 0)]
    while stack:
        cell, back, direction = stack[-1]
        if direction == 4:
            stack.pop()
            if back >= 0:
                move(DIRECTIONS[back])
            continue
        stack[-1] = (cell, back, direction + 1)
        next_cell = neighbor(cell, direction)
        if next_cell not in edges or next_cell in seen:
            continue
        if next_cell not in edges[cell] and not can_move(DIRECTIONS[direction]):
            continue
        if not move(DIRECTIONS[direction]):
            continue
        connect(edges, cell, next_cell, direction)
        seen.add(next_cell)
        stack.append((next_cell, BACK[direction], 0))
    order = [home]
    parent = {home: None}
    for cell in order:
        for next_cell in edges[cell]:
            if next_cell not in parent:
                parent[next_cell] = (cell, edges[cell][next_cell])
                order.append(next_cell)
    return parent, order


def cover_tree(edges, parent, order, radius, workers):
    covered = set()
    centers = []
    for i in range(len(order) - 1, -1, -1):
        center = order[i]
        if center in covered:
            continue
        for _ in range(radius):
            if parent[center] == None:
                break
            center = parent[center][0]
        centers.append(center)
        if len(centers) > workers:
            return centers
        queue = [(center, 0)]
        seen = {center}
        for cell, depth in queue:
            covered.add(cell)
            if depth < radius:
                for next_cell in edges[cell]:
                    if next_cell not in seen:
                        seen.add(next_cell)
                        queue.append((next_cell, depth + 1))
    return centers


def k_centers(edges, parent, order, workers):
    # 二分能用现有机位覆盖整棵树的最小半径；从最深未覆盖格向根走半径步选驻点。
    if workers == 1:
        return [order[0]]
    lo = 0
    hi = len(order) - 1
    while lo < hi:
        radius = (lo + hi) // 2
        if len(cover_tree(edges, parent, order, radius, workers)) <= workers:
            hi = radius
        else:
            lo = radius + 1
    return cover_tree(edges, parent, order, lo, workers)


def assign_regions(edges, centers):
    # 所有驻点同时向外扩展，每格只认第一个到达的驻点。去程和回程由同一棵分区子树产生。
    owners = {}
    owned_sets = []
    routes = []
    queue = []
    for i in range(len(centers)):
        cell = centers[i]
        owners[cell] = i
        owned_sets.append({cell})
        routes.append({cell: ([], [])})
        queue.append(cell)
    for cell in queue:
        i = owners[cell]
        forward, backward = routes[i][cell]
        for next_cell in edges[cell]:
            if next_cell not in owners:
                direction = edges[cell][next_cell]
                owners[next_cell] = i
                owned_sets[i].add(next_cell)
                routes[i][next_cell] = (forward + [direction], [BACK[direction]] + backward)
                queue.append(next_cell)
    return owned_sets, routes


def path_from_home(parent, cell):
    path = []
    while parent[cell] != None:
        cell, direction = parent[cell]
        path = [direction] + path
    return path


def route_between(parent, station, cell):
    forward = path_from_home(parent, cell)
    station_path = path_from_home(parent, station)
    backward = []
    for direction in station_path:
        backward = [BACK[direction]] + backward
    reverse_forward = []
    for direction in forward:
        reverse_forward = [BACK[direction]] + reverse_forward
    return (backward + forward, reverse_forward + station_path)


def follow(path):
    for direction in path:
        if not move(DIRECTIONS[direction]):
            return False
    return True


def guard_region(cost, station_path, owned_set, routes):
    follow(station_path)
    while True:
        treasure = measure()
        if treasure == None:
            return True
        if treasure not in owned_set:
            # 换帽花 200 tick，等负责机把宝藏移走。
            change_hat(Hats.Straw_Hat)
            continue
        forward, backward = routes[treasure]
        if not follow(forward):
            return measure() == None
        # 宝藏搬走后原格变回树篱。结算中的宝藏先等一档，回驻点再读新落点。
        if get_entity_type() != Entities.Treasure or not can_harvest():
            change_hat(Hats.Straw_Hat)
            if not follow(backward):
                return measure() == None
            continue
        reserve = num_items(Items.Weird_Substance)
        if reserve < cost or not use_item(Items.Weird_Substance, cost):
            if not harvest():
                return False
            if reserve >= cost:
                quick_print("迷宫：搬箱到顶，最终收宫", num_items(Items.Gold), get_time())
            else:
                quick_print("迷宫：怪异物质不足，提前收宫。")
            return True
        if not follow(backward):
            return measure() == None


if __name__ == "__main__":
    gold_maze()
