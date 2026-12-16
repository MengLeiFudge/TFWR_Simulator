from __builtins__ import *
# 完整轮时间：实机 0:36.658（2026-12-13，197 轮，请求 634）。原版随机模拟 0:36.538（198 轮）。
# 32×32 流水线重建。驻点按宝箱命中率分工，每座迷宫只结算一次。

WORLD = 32
TARGET_GOLD = 9863168
DRONES = 32
P = 9
H = 9
F = 5
MISS_DELAY = 20
HIT_DELAY = 225
M = P + H + F
DIRS = [North, East, South, West]
BACK = [2, 3, 0, 1]
MULT = 2 ** (num_unlocked(Unlocks.Mazes) - 1)
COST = WORLD * MULT


def lb_maze():
	if num_items(Items.Gold) >= TARGET_GOLD:
		return
	start_ws = num_items(Items.Weird_Substance)
	cells = make_cells()

	hit_set = set()
	hit_set.add(None)
	for ci in range(M):
		hit_set.add(cells[ci])

	dx_list = [0, 1, 0, -1]
	dy_list = [1, 0, -1, 0]
	for ci in range(P + H, M):
		cx, cy = cells[ci]
		for d in range(4):
			nx = cx + dx_list[d]
			ny = cy + dy_list[d]
			if nx >= 0 and nx < WORLD and ny >= 0 and ny < WORLD:
				hit_set.add((nx, ny))

	deploy(0, DRONES, cells, hit_set, start_ws, True)


def make_cells():
	# 种植与生成配对格、错失清场格、狙击格依序排列。
	return [
		# 种植与生成
		(1, 1), (30, 1), (1, 30), (30, 30),
		(1, 2), (2, 1), (1, 29), (2, 30),
		(29, 1),
		# 错失清场
		(30, 2), (29, 30), (30, 29), (1, 5),
		(1, 26), (5, 30), (26, 1), (30, 5),
		(26, 30),
		# 驻点收宝
		(0, 0), (31, 0), (0, 31), (31, 31),
		(5, 1),
	]


def go_empty(tx, ty):
	dx = (tx - get_pos_x()) % WORLD
	if dx <= 16:
		for _ in range(dx):
			move(East)
	else:
		for _ in range(WORLD - dx):
			move(West)
	dy = (ty - get_pos_y()) % WORLD
	if dy <= 16:
		for _ in range(dy):
			move(North)
	else:
		for _ in range(WORLD - dy):
			move(South)


def deploy(lo, hi, cells, hit_set, start_ws, root=False):
	handles = []
	while hi - lo > 1:
		mid = (lo + hi) // 2
		handles.append(spawn_drone(deploy, mid, hi, cells, hit_set, start_ws))
		hi = mid
	run_drone(lo, cells, hit_set, start_ws)
	if root and num_items(Items.Gold) >= TARGET_GOLD:
		clear()
		return
	for h in handles:
		wait_for(h)


def run_drone(my_id, cells, hit_set, start_ws):
	if my_id < P:
		role = 0
		idx = my_id
		cx, cy = cells[idx]
	elif my_id < 2 * P:
		role = 1
		idx = my_id - P
		cx, cy = cells[idx]
	elif my_id < 2 * P + H:
		role = 2
		idx = my_id - 2 * P
		cx, cy = cells[P + idx]
	else:
		role = 3
		idx = my_id - 2 * P - H
		cx, cy = cells[P + H + idx]

	go_empty(cx, cy)

	if get_entity_type() == None:
		plant(Entities.Grass)
	use_item(Items.Weird_Substance, 1)
	base_ws = start_ws - DRONES
	while num_items(Items.Weird_Substance) > base_ws:
		for _ in range(4):
			pass

	if role == 0:
		# 种植机 idx (0..P-1)
		step_ws = P * COST
		target_ws = base_ws - idx * COST
		if idx == 0:
			plant(Entities.Bush)
			target_ws -= step_ws

		while num_items(Items.Gold) < TARGET_GOLD:
			near_ws = target_ws + COST
			while num_items(Items.Weird_Substance) > near_ws:
				if get_entity_type() == Entities.Treasure:
					harvest()
					if num_items(Items.Gold) >= TARGET_GOLD:
						return
				if num_items(Items.Gold) >= TARGET_GOLD:
					return
				for _ in range(4):
					pass
			while num_items(Items.Weird_Substance) > target_ws:
				if get_entity_type() == Entities.Treasure:
					harvest()
					if num_items(Items.Gold) >= TARGET_GOLD:
						return
				if num_items(Items.Weird_Substance) <= target_ws:
					break
				if num_items(Items.Weird_Substance) <= target_ws:
					break
				if num_items(Items.Gold) >= TARGET_GOLD:
					return
			if get_entity_type() == Entities.Treasure:
				harvest()
				if num_items(Items.Gold) >= TARGET_GOLD:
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
				if num_items(Items.Gold) >= TARGET_GOLD:
					return
			target_ws -= step_ws

	elif role == 1:
		# 生成机 idx (0..P-1)
		while num_items(Items.Gold) < TARGET_GOLD:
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
				if num_items(Items.Gold) >= TARGET_GOLD:
					return
			use_item(Items.Weird_Substance, COST)

	elif role == 2:
		# 错失收割机 idx (0..H-1)
		my_pos = (cx, cy)
		my_hit = set(hit_set)
		my_hit.remove(my_pos)
		if idx == 0:
			stationary_backup(idx, my_hit, base_ws)
			return

		miss_step = H * COST
		next_miss_ws = base_ws - (idx + 1) * COST

		while num_items(Items.Gold) < TARGET_GOLD:
			near_ws = next_miss_ws + COST
			while num_items(Items.Weird_Substance) > near_ws:
				if get_entity_type() == Entities.Treasure:
					harvest()
					if num_items(Items.Gold) >= TARGET_GOLD:
						return
				if num_items(Items.Gold) >= TARGET_GOLD:
					return
				for _ in range(4):
					pass
			if get_entity_type() == Entities.Treasure:
				harvest()
				if num_items(Items.Gold) >= TARGET_GOLD:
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
				if num_items(Items.Gold) >= TARGET_GOLD:
					return
			if measure() not in my_hit:
				harvest()
			next_miss_ws -= miss_step

	else:
		sniper(idx, near_cells(cx, cy), hit_set, base_ws)


TICKS_PER_SECOND = 6075
DX = [0, 1, 0, -1]
DY = [1, 0, -1, 0]


def stationary_backup(idx, my_hit, base_ws):
    # 原清场轮转照常推进，空闲时处理持续不换代的迷宫。
    previous = base_ws
    check_after = 0
    miss_step = H * COST
    next_miss_ws = base_ws - (idx + 1) * COST

    while num_items(Items.Gold) < TARGET_GOLD:
        near_ws = next_miss_ws + COST
        while num_items(Items.Weird_Substance) > near_ws:
            if get_entity_type() == Entities.Treasure:
                harvest()
                if num_items(Items.Gold) >= TARGET_GOLD:
                    return
            if num_items(Items.Gold) >= TARGET_GOLD:
                return
            for _ in range(4):
                pass
            clock = get_time()
            if clock >= check_after:
                ws = num_items(Items.Weird_Substance)
                if ws == previous and measure() != None and num_items(Items.Weird_Substance) == ws:
                    harvest()
                previous = ws
                check_after = clock + 500 / TICKS_PER_SECOND
        if get_entity_type() == Entities.Treasure:
            harvest()
            if num_items(Items.Gold) >= TARGET_GOLD:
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
            if num_items(Items.Gold) >= TARGET_GOLD:
                return
            clock = get_time()
            if clock >= check_after:
                ws = num_items(Items.Weird_Substance)
                if ws == previous and measure() != None and num_items(Items.Weird_Substance) == ws:
                    harvest()
                previous = ws
                check_after = clock + 500 / TICKS_PER_SECOND
        if measure() not in my_hit:
            harvest()
        next_miss_ws -= miss_step


def near_cells(x, y):
    near = {}
    for i in range(4):
        nx = x + DX[i]
        ny = y + DY[i]
        if nx >= 0 and nx < WORLD and ny >= 0 and ny < WORLD:
            near[(nx, ny)] = i
    return near


def chase(direction, ws):
    if can_move(DIRS[direction]):
        if move(DIRS[direction]):
            if get_entity_type() == Entities.Treasure:
                harvest()
            while not move(DIRS[BACK[direction]]):
                if num_items(Items.Gold) >= TARGET_GOLD:
                    return
    elif num_items(Items.Weird_Substance) == ws:
        harvest()


def sniper(index, near, hit_set, base):
    last = base
    while num_items(Items.Gold) < TARGET_GOLD:
        ws = num_items(Items.Weird_Substance)
        if ws == last:
            continue
        last = ws
        if get_entity_type() == Entities.Treasure:
            harvest()
            continue
        target = measure()
        if target in near:
            chase(near[target], ws)
            continue
        if target == None:
            continue
        age = MISS_DELAY
        if target in hit_set:
            age = HIT_DELAY
        if F > 1:
            priority = (index - (base - ws) // COST) % F
            age += priority * 13
        deadline = get_time() + age / TICKS_PER_SECOND
        while num_items(Items.Weird_Substance) == ws:
            if get_time() >= deadline:
                if measure() != None and num_items(Items.Weird_Substance) == ws:
                    harvest()
                break


if __name__ == "__main__":
	lb_maze()
