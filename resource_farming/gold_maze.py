from __builtins__ import *
# 基于历史归档 leaderboard/research/lb_maze/history/20261027_v09_2m07.169s_efc2b6b5.py：
# 开局先空地分散无人机 → 建最大整田大迷宫 → 多机并行各绘一片并补全地图 → 树分区互斥驻守取宝 →
# 到达宝藏直接 use_item，返回 False（到 301 次或耗材不足）即 harvest 收宫并开下一座。


def gold_maze():
    set_world_size(0)
    clear()
    size = get_world_size()
    if size < 2 or num_unlocked(Unlocks.Mazes) < 1:
        quick_print("迷宫需要至少 2 格田边并解锁迷宫科技。")
        return
    maze_substance = size * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
    while num_items(Items.Weird_Substance) >= maze_substance:
        if not maze_round(size, maze_substance):
            return
    quick_print("怪异物质不足，下一座大迷宫需要：", maze_substance)


def maze_round(size, maze_substance):
    clear()
    size_max = size - 1
    size_half = size_max // 2
    size_31 = size_max // 3
    size_32 = size_max - size_31
    maze_map = []
    explore_visited = set()

    local_dirs = [North, East, South, West]
    dir_to_pos = {North: (0, 1), East: (1, 0), South: (0, -1), West: (-1, 0)}
    back_dir = {North: South, East: West, South: North, West: East, None: None}

    def current_pos():
        return get_pos_x(), get_pos_y()

    def pos_move(pos, direction):
        x, y = pos
        dx, dy = dir_to_pos[direction]
        return x + dx, y + dy

    def relative_dir(pos1, pos2):
        x1, y1 = pos1
        x2, y2 = pos2
        if x1 == x2:
            if y2 > y1:
                return North
            if y2 < y1:
                return South
        if y1 == y2:
            if x2 > x1:
                return East
            if x2 < x1:
                return West
        return None

    def move_to(pos):
        x, y = pos
        dx = x - get_pos_x()
        if abs(dx) > size // 2:
            if dx > 0:
                for _ in range(size - dx):
                    move(West)
            else:
                for _ in range(size + dx):
                    move(East)
        elif dx < 0:
            for _ in range(-dx):
                move(West)
        elif dx > 0:
            for _ in range(dx):
                move(East)

        dy = y - get_pos_y()
        if abs(dy) > size // 2:
            if dy > 0:
                for _ in range(size - dy):
                    move(South)
            else:
                for _ in range(size + dy):
                    move(North)
        elif dy < 0:
            for _ in range(-dy):
                move(South)
        elif dy > 0:
            for _ in range(dy):
                move(North)

    def wait_spawn(task, label):
        drone = spawn_drone(task)
        tries = 0
        while not drone and tries < 200:
            tries += 1
            drone = spawn_drone(task)
        if not drone:
            quick_print("maze_multi spawn_failed", label)
        return drone

    def check_new_path(paths):
        pos = current_pos()
        for direction in local_dirs:
            if can_move(direction):
                moved_pos = pos_move(pos, direction)
                edge = (pos, moved_pos)
                if edge not in paths:
                    paths.add(edge)

    def explore_maze(start_pos, sub_drone_pos):
        def _explore_maze(curr_dir):
            pos = current_pos()
            explore_visited.add(pos)
            x, y = pos
            back = back_dir[curr_dir]
            paths = []
            sub_drones = []
            while get_ground_type() == Grounds.Grassland:
                first_dir = None
                other_dirs = []
                for direction in local_dirs:
                    moved_pos = pos_move(pos, direction)
                    if can_move(direction):
                        paths.append((pos, moved_pos))
                    if direction == back:
                        continue
                    if can_move(direction) and moved_pos not in explore_visited:
                        if first_dir == None:
                            first_dir = direction
                        else:
                            other_dirs.append(direction)
                if first_dir == None:
                    break

                for branch_dir in other_dirs:
                    def make_branch_task(direction, branch_x, branch_y):
                        def branch_task():
                            if branch_x == size_31 or branch_x == size_32 or branch_y == size_31 or branch_y == size_32:
                                till()
                            move(direction)
                            return _explore_maze(direction)
                        return branch_task

                    drone = wait_spawn(make_branch_task(branch_dir, x, y), "explore_branch")
                    if drone:
                        sub_drones.append(drone)

                if x == size_31 or x == size_32 or y == size_31 or y == size_32:
                    till()
                move(first_dir)
                back = back_dir[first_dir]
                pos = current_pos()
                x, y = pos
                explore_visited.add(pos)

            active_drones = []
            for drone in sub_drones:
                if has_finished(drone):
                    data, sub_sub_drones = wait_for(drone)
                    for path in data:
                        paths.append(path)
                    for sub_drone in sub_sub_drones:
                        active_drones.append(sub_drone)
                else:
                    active_drones.append(drone)
            return paths, active_drones

        def sub_task(pos):
            def _sub_task():
                move_to(pos)
                wait_start = get_time()
                while get_entity_type() == Entities.Grass:
                    if get_time() - wait_start > 1000:
                        quick_print("maze_multi wait_maze_timeout", pos)
                        return [], []
                return _explore_maze(None)
            return _sub_task

        def root_task():
            return _explore_maze(None)

        sub_drones = set()
        seed_limit = max_drones() - 1
        used_seeds = set()
        for pos in sub_drone_pos:
            if len(sub_drones) >= seed_limit:
                break
            if pos == start_pos or pos in used_seeds:
                continue
            used_seeds.add(pos)
            drone = wait_spawn(sub_task(pos), "explore_seed")
            if drone:
                sub_drones.add(drone)

        move_to(start_pos)
        plant(Entities.Bush)
        if not use_item(Items.Weird_Substance, maze_substance):
            return False
        root_paths = []
        if max_drones() > 1:
            drone = wait_spawn(root_task, "explore_root")
            if drone:
                sub_drones.add(drone)
            else:
                root_paths, extra = _explore_maze(None)
                for sub in extra:
                    sub_drones.add(sub)
        else:
            root_paths, extra = _explore_maze(None)
            for sub in extra:
                sub_drones.add(sub)

        for _ in range(size):
            maze_map.append([])
            for _ in range(size):
                maze_map[-1].append(set())

        for path in root_paths:
            (x, y), neighbor = path
            if 0 <= x < size and 0 <= y < size:
                maze_map[x][y].add(neighbor)

        last_progress_time = get_time()
        while sub_drones:
            to_add = set()
            to_remove = set()
            for drone in sub_drones:
                if has_finished(drone):
                    paths, sub_sub_drones = wait_for(drone)
                    for path in paths:
                        (x, y), neighbor = path
                        if 0 <= x < size and 0 <= y < size:
                            maze_map[x][y].add(neighbor)
                    to_remove.add(drone)
                    for sub_drone in sub_sub_drones:
                        to_add.add(sub_drone)
            if to_remove or to_add:
                last_progress_time = get_time()
            for drone in to_remove:
                sub_drones.remove(drone)
            for drone in to_add:
                sub_drones.add(drone)
            if get_time() - last_progress_time > 1000:
                quick_print("maze_multi explore_stall active=", len(sub_drones))
                break
        quick_print("maze_multi explore_done time=", get_time())

    def k_center_on_tree(root, k=32):
        if size == 32:
            return 14
        return max(2, size // 3)

    def solve_maze_in_area(center, area, radius, owned_set):
        parent = {center: None}
        nodes = [center]
        for node in nodes:
            x, y = node
            for neighbor in maze_map[x][y]:
                if neighbor in area and neighbor not in parent:
                    parent[neighbor] = node
                    nodes.append(neighbor)
        path = {}
        reverse_path = {}
        # 路由图可包含途经别区的节点，只有互斥负责集合内的目标需要缓存路线。
        for target in owned_set:
            outward = []
            backward = []
            node = target
            while parent[node] != None:
                previous = parent[node]
                outward.append(relative_dir(previous, node))
                backward.append(relative_dir(node, previous))
                node = previous
            path[target] = []
            for i in range(len(outward) - 1, -1, -1):
                path[target].append(outward[i])
            reverse_path[target] = backward

        hits = 0
        while True:
            treasure = measure()
            while treasure not in owned_set:
                if treasure == None:
                    return True
                # 支付正常换帽的200tick再查询，降低闲机空转；不改实体或负责权。
                change_hat(Hats.Straw_Hat)
                treasure = measure()
            # 负责集合互斥；只有本机可以修改这个宝藏，路线期间它不会被别人推进。
            for direction in path[treasure]:
                if not move(direction):
                    return measure() == None
            if measure() != treasure or get_entity_type() != Entities.Treasure:
                if measure() == None:
                    return True
                change_hat(Hats.Straw_Hat)
                for direction in reverse_path[treasure]:
                    if not move(direction):
                        return measure() == None
                continue
            # 不计数 301 次：直接复用，没反应（返回 False）即说明到 301 次或耗材不足，直接收割结束本宫。
            if num_items(Items.Weird_Substance) < maze_substance or not use_item(Items.Weird_Substance, maze_substance):
                if not harvest():
                    return False
                quick_print("maze_owner final", center, hits, num_items(Items.Gold), get_time())
                return True
            hits += 1
            for direction in reverse_path[treasure]:
                if not move(direction):
                    return measure() == None

    def complete_map(center):
        # 已知边双向化；只有实际走到边界并通过can_move/move才补入未知区域。
        for x in range(size):
            for y in range(size):
                for nx, ny in list(maze_map[x][y]):
                    maze_map[nx][ny].add((x, y))
        start = current_pos()
        parent = {start: None}
        incoming = {}
        nodes = [start]
        for node in nodes:
            x, y = node
            for neighbor in maze_map[x][y]:
                if neighbor not in parent:
                    parent[neighbor] = node
                    incoming[neighbor] = relative_dir(node, neighbor)
                    nodes.append(neighbor)
        repaired = 0
        if len(nodes) < size * size:
            # 标记通向所有未知边界的已知树枝，一次遍历它们；撞墙后不重算全图BFS。
            needed = set()
            for node in nodes:
                frontier = False
                for direction in local_dirs:
                    nx, ny = pos_move(node, direction)
                    if 0 <= nx < size and 0 <= ny < size and (nx, ny) not in parent:
                        frontier = True
                        break
                if frontier:
                    previous = node
                    while previous != None and previous not in needed:
                        needed.add(previous)
                        previous = parent[previous]
            stack = [(start, None, 0)]
            while stack:
                node, back, index = stack[-1]
                if index == len(local_dirs):
                    stack.pop()
                    if back != None and not move(back):
                        quick_print("maze_owner failed", "repair_backtrack")
                        return False
                    continue
                stack[-1] = (node, back, index + 1)
                direction = local_dirs[index]
                neighbor = pos_move(node, direction)
                nx, ny = neighbor
                if not (0 <= nx < size and 0 <= ny < size):
                    continue
                if neighbor in parent:
                    if parent[neighbor] != node or neighbor not in needed:
                        continue
                else:
                    if not can_move(direction):
                        continue
                    x, y = node
                    maze_map[x][y].add(neighbor)
                    maze_map[nx][ny].add(node)
                    parent[neighbor] = node
                    incoming[neighbor] = direction
                    needed.add(neighbor)
                    repaired += 1
                if not move(direction):
                    quick_print("maze_owner failed", "repair_move")
                    return False
                stack.append((neighbor, back_dir[direction], 0))
        if len(parent) != size * size:
            quick_print("maze_owner failed", "repair_incomplete", len(parent))
            return False
        route = []
        node = center
        while parent[node] != None:
            route.append(incoming[node])
            node = parent[node]
        for i in range(len(route) - 1, -1, -1):
            if not move(route[i]):
                quick_print("maze_owner failed", "repair_return")
                return False
        quick_print("maze_owner map_complete", len(parent), repaired, get_time())
        return True

    def maze_chunking(root, radius):
        node_parent = {root: None}
        nodes = [root]
        for node in nodes:
            x, y = node
            for neighbor in maze_map[x][y]:
                if neighbor not in node_parent:
                    nodes.append(neighbor)
                    node_parent[neighbor] = node

        def task(center, area, owned_set):
            def _task():
                path_to_center = []
                node = center
                while node_parent[node]:
                    path_to_center.append(relative_dir(node_parent[node], node))
                    node = node_parent[node]
                for i in range(len(path_to_center) - 1, -1, -1):
                    move(path_to_center[i])
                return solve_maze_in_area(center, area, radius, owned_set)
            return _task

        covered = set()
        solver_drones = []
        root_owned = set()
        for i in range(len(nodes) - 1, -1, -1):
            node = nodes[i]
            if node in covered:
                continue
            for _ in range(radius):
                if node_parent[node] == None:
                    break
                node = node_parent[node]
            center = node
            node_set = set()
            node_set.add(node)
            owned_set = set()
            node_dist = {node: 0}
            node_queue = [node]
            for current in node_queue:
                if current not in covered:
                    owned_set.add(current)
                covered.add(current)
                node_set.add(current)
                x, y = current
                if node_dist[current] < radius:
                    for neighbor in maze_map[x][y]:
                        if neighbor not in node_dist:
                            node_dist[neighbor] = node_dist[current] + 1
                            node_queue.append(neighbor)
            if not owned_set:
                continue
            drone = spawn_drone(task(center, node_set, owned_set))
            if drone:
                solver_drones.append(drone)
            else:
                for position in owned_set:
                    root_owned.add(position)

        quick_print("maze_multi nodes=", len(nodes))
        quick_print("maze_owner assigned", len(covered), len(solver_drones), len(root_owned))
        solve_start_time = get_time()
        # 分区必须全部分配后才处理主机任务；容量不足不能阻塞剩余区域的负责权分配。
        if root_owned:
            if not solve_maze_in_area(root, set(nodes), radius, root_owned):
                quick_print("maze_owner failed", "root_worker")
        last_gold = num_items(Items.Gold)
        last_progress_time = get_time()
        while solver_drones:
            active = []
            for drone in solver_drones:
                if has_finished(drone):
                    if not wait_for(drone):
                        quick_print("maze_owner failed", "worker")
                else:
                    active.append(drone)
            solver_drones = active
            current_gold = num_items(Items.Gold)
            if current_gold != last_gold:
                last_gold = current_gold
                last_progress_time = get_time()
            if get_time() - last_progress_time > 1000:
                quick_print("maze_multi solve_stall gold=", current_gold, "active=", len(solver_drones))
                break
            change_hat(Hats.Straw_Hat)
        for drone in solver_drones:
            if not wait_for(drone):
                quick_print("maze_owner failed", "final_worker")
        quick_print("maze_multi solve_done gold=", num_items(Items.Gold), "time=", get_time(), "solve_time=", get_time() - solve_start_time)
        return True

    center = (size_half, size_half)
    if explore_maze(center, [
        (0, size_max), (size_half, size_max), (size_max, size_max),
        (0, size_half), (size_max, size_half),
        (0, 0), (size_half, 0), (size_max, 0),
    ]) == False:
        return False
    if not complete_map(center):
        return False
    radius = k_center_on_tree(center)
    return maze_chunking(center, radius)


if __name__ == "__main__":
    gold_maze()
