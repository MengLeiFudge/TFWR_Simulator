from __builtins__ import *
# 完整轮时间：17:33.748（2026-12-29 v29 炸药 v15 内核 + -672 十二机爆破下潜 + 稻米限水与四机环井 + 铁预备收紧；Rust 固定 8 种子配对 1,065.064→1,053.748s 7/8 胜均省 -11.316s，C# seed 1 17:48.862 省 -8.291s 零地下警告；地表前缀移植自本地研究用 u9g@58bbb77，无开源再分发许可，严禁对外推送）。
def lb_fastest_underground_reset():
	run_plan(UNLOCK_PLAN)
	if get_world_size() != 12 or max_drones() != 16 or num_drones() != 1:
		quick_print("underground_reset_failed", "surface_handoff", get_time(), get_world_size(), max_drones(), num_drones())
		return
	if UR_TRACE:
		quick_print("underground_reset_prefix", get_time(), max_drones(), get_world_size(), num_items(Items.Power), num_items(Items.Weird_Substance), num_items(Items.Gold))

	clear()

	stages = [
		(Unlocks.Mining, 2), (Unlocks.Coal, 1), (Unlocks.Rice, 1),
		(Unlocks.Mining, 3), (Unlocks.Rice, 3), (Unlocks.Coal, 2),
		(Unlocks.Iron, 1), (Unlocks.Mining, 4), (Unlocks.Bamboo, 1),
		(Unlocks.Mining, 5), (Unlocks.Prospecting, 1),
		(Unlocks.Rice, 4), (Unlocks.Coal, 3), (Unlocks.Iron, 3),
		(Unlocks.Mining, 6), (Unlocks.Iron, 4),
		(Unlocks.Quartz, 2), (Unlocks.Ore_Boost, 1), (Unlocks.Quartz, 3), 
		(Unlocks.Mining, 7), (Unlocks.Mushrooms, 3), (Unlocks.Mining, 8),
		(Unlocks.Dynamite, 4),
		(Unlocks.Underground_Leaderboard, 1),
	]
	item_order = [
		Items.Quartz, Items.Iron, Items.Coal, Items.Block,
		Items.Mushroom, Items.Dynamite, Items.Bamboo, Items.Rice,
		Items.Gold, Items.Pumpkin, Items.Carrot, Items.Wood, Items.Hay,
	]
	for tech, level in stages:
		while num_unlocked(tech) < level:
			if get_time() > 6900:
				quick_print("underground_reset_failed", "deadline", tech)
				return
			cost = get_cost(tech)
			ready = False
			for funding in range(8):
				ordered = []
				for key in item_order:
					if key in cost:
						ordered.append(key)
				for key in cost:
					if key not in ordered:
						ordered.append(key)
				for item in ordered:
					pw_floor = 180
					power_goal = 560
					if tech == Unlocks.Underground_Leaderboard:
						if item == Items.Bamboo:
							pw_floor = 80
							power_goal = 180
						else:
							pw_floor = 220
							power_goal = 460
					if num_items(Items.Power) < pw_floor:
						if not ur_power_stock(power_goal):
							quick_print("underground_reset_failed", "power", tech)
							return
					target_amt = cost[item]
					if item == Items.Rice and tech == Unlocks.Coal and num_unlocked(Unlocks.Coal) == 1:
						target_amt = max(target_amt, 240)
					elif item == Items.Coal and tech == Unlocks.Iron and num_unlocked(Unlocks.Iron) == 2:
						target_amt = max(target_amt, 170)
					elif item == Items.Coal and tech == Unlocks.Iron and num_unlocked(Unlocks.Iron) == 3:
						target_amt = max(target_amt, 660)
					# Pre-stock Iron in ONE 7s/11s parallel sweep so Quartz NEVER stops for Iron 52 refuels!
					elif item == Items.Iron and tech == Unlocks.Quartz and num_unlocked(Unlocks.Quartz) == 1:
						target_amt = max(target_amt, 310)
					elif item == Items.Iron and tech == Unlocks.Quartz and num_unlocked(Unlocks.Quartz) == 2:
						target_amt = max(target_amt, 480)
					elif item == Items.Rice and tech == Unlocks.Bamboo and num_unlocked(Unlocks.Bamboo) == 1:
						target_amt = max(target_amt, 1200)
					elif item == Items.Quartz and tech == Unlocks.Mining and num_unlocked(Unlocks.Mining) == 6:
						target_amt = max(target_amt, 150)
					elif item == Items.Gold and tech == Unlocks.Mushrooms and num_unlocked(Unlocks.Mushrooms) == 1:
						target_amt = max(target_amt, 7600)
					elif item == Items.Quartz and tech == Unlocks.Dynamite and num_unlocked(Unlocks.Dynamite) == 2:
						target_amt = max(target_amt, 250)
					if not ur_need(item, target_amt):
						quick_print("underground_reset_failed", "resource", tech, item, target_amt)
						return
				ready = True
				for item in cost:
					if num_items(item) < cost[item]:
						ready = False
				if ready:
					break
			if not ready or not unlock(tech):
				quick_print("underground_reset_failed", "unlock", tech)
				return
			if UR_TRACE:
				quick_print("underground_reset_upgrade", tech, num_unlocked(tech), get_time(), num_items(Items.Power))
	quick_print("underground_reset_done", num_unlocked(Unlocks.Underground_Leaderboard) > 0, get_time())
UR_TRACE = False
def e_o_h10():
	harvest()
	harvest()
	harvest()
	harvest()
	harvest()
	harvest()
	harvest()
	harvest()
	harvest()
	harvest()
def e_wh():
	while not can_harvest():
		continue
	harvest()
def e_o_mw(mv):
	move(mv)
	e_wh()
def e_o_pmw(mv):
	plant(Entities.Bush)
	move(mv)
	e_wh()
def e_o_b(mv):
	e_wh()
	plant(Entities.Bush)
	move(mv)
def opening():
	while not can_harvest():
		continue
	e_o_h10()
	e_o_h10()
	e_o_h10()
	e_o_h10()
	e_o_h10()
	unlock(Unlocks.Plant)
	e_o_h10()
	e_o_h10()
	e_o_h10()
	u_exp = Unlocks.Expand
	u_spd = Unlocks.Speed
	e_bush = Entities.Bush
	i_hay = Items.Hay
	i_wood = Items.Wood
	unlock(u_exp)
	plant(e_bush)
	move(North)
	plant(e_bush)
	move(North)
	harvest()
	harvest()
	harvest()
	harvest()
	while num_items(i_hay) < 20:
		harvest()
	unlock(u_spd)
	e_o_mw(North)
	e_o_mw(North)
	plant(e_bush)
	due = get_time() + 3.0
	move(South)
	plant(e_bush)
	move(South)
	while True:
		harvest()
		while get_time() < due:
			e_wh()
		e_o_mw(South)
		if unlock(u_exp):
			break
		e_o_mw(South)
		if unlock(u_exp):
			break
		plant(e_bush)
		due = get_time() + 3.0
		move(North)
		plant(e_bush)
		move(North)
		harvest()
		while get_time() < due:
			e_wh()
		e_o_mw(North)
		if unlock(u_exp):
			break
		e_o_mw(North)
		if unlock(u_exp):
			break
		plant(e_bush)
		due = get_time() + 3.0
		move(South)
		plant(e_bush)
		move(South)
	u_wat = Unlocks.Watering
	u_car = Unlocks.Carrots
	y = get_pos_y()
	if not y:
		for d in (North, East, North, West, North):
			plant(e_bush)
			move(d)
		e_o_b(North)
		e_o_b(East)
		e_o_b(North)
		e_o_b(West)
	elif y == 1:
		for d in (East, North, West, North, North):
			plant(e_bush)
			move(d)
		e_o_b(East)
		e_o_b(North)
		e_o_b(West)
	while True:
		e_wh()
		if unlock(u_spd):
			m0 = North
			rem5 = (North, East, North, West)
			break
		e_o_pmw(North)
		if unlock(u_spd):
			m0 = North
			rem5 = (East, North, West)
			break
		e_o_pmw(North)
		if unlock(u_spd):
			m0 = East
			rem5 = (North, West)
			break
		e_o_pmw(East)
		if unlock(u_spd):
			m0 = North
			rem5 = (West,)
			break
		e_o_pmw(North)
		if unlock(u_spd):
			m0 = West
			rem5 = ()
			break
		plant(e_bush)
		move(West)
	plant(e_bush)
	move(m0)
	for mv2 in rem5:
		e_o_b(mv2)
	cy6 = (North, North, East, South, South)
	w1 = True
	ut = u_wat
	while True:
		w = num_items(i_wood)
		if w < 20:
			e_o_b(North)
			e_o_b(North)
			e_o_b(East)
			e_o_b(South)
			e_o_b(South)
			e_o_b(East)
			harvest()
			move(East)
			continue
		if w < 30:
			e_o_b(North)
			e_o_b(North)
			e_o_b(East)
			e_o_b(South)
			e_wh()
			if unlock(ut):
				rem6 = (South,)
			else:
				e_o_pmw(South)
				if unlock(ut):
					rem6 = ()
				else:
					plant(e_bush)
					move(East)
					harvest()
					move(East)
					continue
		else:
			e_wh()
			if unlock(ut):
				rem6 = cy6
			else:
				e_o_pmw(North)
				if unlock(ut):
					rem6 = (North, East, South, South)
				else:
					e_o_pmw(North)
					if unlock(ut):
						rem6 = (East, South, South)
					else:
						e_o_pmw(East)
						if unlock(ut):
							rem6 = (South, South)
						else:
							e_o_pmw(South)
							if unlock(ut):
								rem6 = (South,)
							else:
								e_o_pmw(South)
								if unlock(ut):
									rem6 = ()
								else:
									plant(e_bush)
									move(East)
									harvest()
									move(East)
									continue
		plant(e_bush)
		for mv2 in rem6:
			move(mv2)
			e_wh()
			plant(e_bush)
		if w1:
			w1 = False
			ut = u_car
			move(East)
			harvest()
			move(East)
		else:
			return
if not num_unlocked(Unlocks.Carrots):
	opening()
ENTITY_GRASS = Entities.Grass
ENTITY_TREE = Entities.Tree
ENTITY_BUSH = Entities.Bush
ENTITY_CARROT = Entities.Carrot
ENTITY_PUMPKIN = Entities.Pumpkin
ENTITY_DEAD_PUMPKIN = Entities.Dead_Pumpkin
ENTITY_SUNFLOWER = Entities.Sunflower
ENTITY_TREASURE = Entities.Treasure
ENTITY_HEDGE = Entities.Hedge
ENTITY_APPLE = Entities.Apple
ENTITY_DINOSAUR = Entities.Dinosaur
GROUND_SOIL = Grounds.Soil
ITEM_HAY = Items.Hay
ITEM_WOOD = Items.Wood
ITEM_CARROT = Items.Carrot
ITEM_WATER = Items.Water
ITEM_FERTILIZER = Items.Fertilizer
ITEM_WEIRD_SUBSTANCE = Items.Weird_Substance
ITEM_PUMPKIN = Items.Pumpkin
ITEM_GOLD = Items.Gold
ITEM_POWER = Items.Power
ITEM_CACTUS = Items.Cactus
ITEM_BONE = Items.Bone
UNLOCK_GRASS = Unlocks.Grass
UNLOCK_TREES = Unlocks.Trees
UNLOCK_CARROTS = Unlocks.Carrots
UNLOCK_SUNFLOWERS = Unlocks.Sunflowers
UNLOCK_PUMPKINS = Unlocks.Pumpkins
UNLOCK_CACTUS = Unlocks.Cactus
UNLOCK_MEGAFARM = Unlocks.Megafarm
UNLOCK_EXPAND = Unlocks.Expand
UNLOCK_POLYCULTURE = Unlocks.Polyculture
HAT_DINOSAUR = Hats.Dinosaur_Hat
HAT_STRAW = Hats.Straw_Hat
LS_ARM = False
LS_H = None
LS_WS = 0
EARLY_3X3_COL0_CARROT_COUNT = 0
EARLY_3X3_COL0_ALL_CARROTS = False
EARLY_3X3_COL0_WATER_SKIP = False
EARLY_3X3_CAR5_NEW = True
EARLY_3X3_REP7 = 0, 0, 0, 0, 0, 0, 0
def e_3_go(target_x, target_y):
	delta_x = (target_x - get_pos_x()) % 3
	if delta_x == 1:
		move(East)
	elif delta_x == 2:
		move(West)
	delta_y = (target_y - get_pos_y()) % 3
	if delta_y == 1:
		move(North)
	elif delta_y == 2:
		move(South)
def e_3_w7():
	if get_water() < 0.7:
		use_item(ITEM_WATER)
def e_3_b_unr():
	e = get_entity_type()
	if e == ENTITY_BUSH:
		e_wh()
		return True
	if e == ENTITY_GRASS:
		harvest()
		plant(ENTITY_BUSH)
	elif not e:
		plant(ENTITY_BUSH)
	return False
def e_3_pc0(w3):
	global EARLY_3X3_COL0_CARROT_COUNT
	global EARLY_3X3_COL0_ALL_CARROTS
	if not EARLY_3X3_COL0_ALL_CARROTS:
		if get_ground_type() != GROUND_SOIL:
			till()
		EARLY_3X3_COL0_CARROT_COUNT += 1
		if EARLY_3X3_COL0_CARROT_COUNT >= 3:
			EARLY_3X3_COL0_ALL_CARROTS = True
	plant(ENTITY_CARROT)
	if w3:
		if get_water() < w3:
			use_item(ITEM_WATER)
def e_3_c0_unr(w3, clim):
	global EARLY_3X3_COL0_CARROT_COUNT
	global EARLY_3X3_COL0_ALL_CARROTS
	e = get_entity_type()
	if e == ENTITY_BUSH:
		e_wh()
	elif e == ENTITY_CARROT:
		w = get_water()
		if w > 0.1:
			e_wh()
		else:
			if w3:
				if w < w3:
					use_item(ITEM_WATER)
			if not EARLY_3X3_COL0_ALL_CARROTS:
				EARLY_3X3_COL0_CARROT_COUNT += 1
				if EARLY_3X3_COL0_CARROT_COUNT >= 3:
					EARLY_3X3_COL0_ALL_CARROTS = True
			return False
	elif not e or e == ENTITY_GRASS:
		if e:
			harvest()
	else:
		if not EARLY_3X3_COL0_ALL_CARROTS:
			EARLY_3X3_COL0_CARROT_COUNT = 0
		return False
	if clim:
		if num_items(ITEM_CARROT) >= clim:
			plant(ENTITY_BUSH)
			if not EARLY_3X3_COL0_ALL_CARROTS:
				EARLY_3X3_COL0_CARROT_COUNT = 0
			return True
	e_3_pc0(w3)
	return False
def e_3_c0_hi_unr(clim):
	e = get_entity_type()
	if e == ENTITY_BUSH:
		while not can_harvest():
			continue
		return True
	if e == ENTITY_CARROT:
		if get_water() > 0.1:
			while not can_harvest():
				continue
			return True
	elif not e or e == ENTITY_GRASS:
		if e:
			harvest()
		if num_items(ITEM_CARROT) >= clim:
			if num_items(ITEM_WOOD) < 50:
				plant(ENTITY_BUSH)
				return False
		plant(ENTITY_CARROT)
	return False
def e_3_c0_g2_unr(cur, home, c, tx, ty, n, is_m4, cost, lt1, known, paths, own, own_t, own_s):
	pre = None
	used_w = False
	bv = cur
	bd = abs(cur % 16 - tx) + abs(cur // 16 - ty)
	for kv in known:
		kd = abs(kv % 16 - tx) + abs(kv // 16 - ty)
		if kd < bd:
			bd = kd
			bv = kv
			if bd == 1:
				break
	if bv != cur:
		if cur == home and bv in paths:
			rp_m = {North: South, East: West, South: North, West: East}
			for pk in paths[bv][0]:
				if measure() not in lt1:
					break
				move(pk)
				pre = rp_m[pk], pre
		else:
			mz_walk(cur, bv, 9999)
			used_w = True
	x = get_pos_x() + get_pos_y() * 16
	p = mz_seek(c, True)
	repaired = False
	if get_pos_x() + get_pos_y() * 16 == c:
		use_item(ITEM_WEIRD_SUBSTANCE, cost)
		if x in known:
			if x not in MAZE_OPEN_NEIGHBORS:
				MAZE_OPEN_NEIGHBORS[x] = []
			regs = []
			for k in p:
				y = x + DIR_TILE_INDEX_OFFSET[k]
				regs.append((x, y, k))
				x = y
			st2 = []
			todo = [[]]
			for k in range(4):
				if can_move(ALL_DIRECTIONS[k]) and x + DIR_TILE_INDEX_OFFSET[k] not in known:
					todo[0].append(k)
			seen = {}
			for _, y, _ in regs:
				seen[y] = True
			left = MAZE_MAX_REPAIR_STEPS
			while todo:
				if todo[-1] and left > 0:
					k = todo[-1].pop()
					y = x + DIR_TILE_INDEX_OFFSET[k]
					if y in known or y in seen or not move(ALL_DIRECTIONS[k]):
						continue
					left -= 1
					seen[y] = True
					regs.append((x, y, k))
					st2.append(k)
					x = y
					ks = []
					for k2 in range(4):
						if k2 != OPPOSITE_DIR_INDEX[k] and can_move(ALL_DIRECTIONS[k2]) and x + DIR_TILE_INDEX_OFFSET[k2] not in known and x + DIR_TILE_INDEX_OFFSET[k2] not in seen:
							ks.append(k2)
					todo.append(ks)
				else:
					todo.pop()
					if st2 and todo:
						k = st2.pop()
						move(OPPOSITE_DIRECTIONS[k])
						x -= DIR_TILE_INDEX_OFFSET[k]
			adj = MAZE_OPEN_NEIGHBORS
			for rx, ry, rk in regs:
				if ry not in known:
					MAZE_PARENT_DIR[ry] = OPPOSITE_DIRECTIONS[rk], ALL_DIRECTIONS[rk], rx
					known[ry] = known[rx] + 1
				if ry not in adj:
					adj[ry] = []
				if ry not in adj[rx]:
					adj[rx].append(ry)
					adj[ry].append(rx)
				own[ry] = True
				otk = ry % 16, ry // 16
				own_t[otk] = ry
				own_s[otk] = ry
				if rx in paths:
					px0, rx0, lx0, fp0 = paths[rx]
					if ry not in paths or lx0 + 1 < paths[ry][2]:
						_d0 = ALL_DIRECTIONS[rk]
						paths[ry] = px0 + [_d0], (OPPOSITE_DIRECTIONS[rk], rx, rx0), lx0 + 1, fp0 or _d0
			repaired = True
	for loc_k in p[::-1]:
		move(OPPOSITE_DIRECTIONS[loc_k])
	if pre != None:
		while pre:
			mv, pre = pre
			move(mv)
	elif used_w:
		mz_walk(bv, cur, 9999)
	return repaired
def e_3_pl_cw():
	plant(ENTITY_CARROT)
	if num_items(ITEM_WATER):
		if get_water() < 0.25:
			use_item(ITEM_WATER)
def e_3_pl_c(should_water):
	if not EARLY_3X3_COL0_ALL_CARROTS:
		if get_ground_type() != GROUND_SOIL:
			till()
	plant(ENTITY_CARROT)
	if should_water:
		if num_items(ITEM_WATER):
			if get_water() < 0.25:
				use_item(ITEM_WATER)
def e_3_c2_c0(lp_q, lp_i, lp_p, lp_fp, lp_rp, home, hx, hy, n, n1, nn_n, own, own_t, prb, d2mv, race, lp_race, do_fr):
	adj = MAZE_OPEN_NEIGHBORS
	xy = MIXED_GRID_ROUTE_CACHE[n]
	if lp_q == None:
		lp_p = {home: ([], None, 0, None)}
		if do_fr:
			lp_fp = {(hx, hy): (home, [], None)}
			lp_rp = {}
		lp_q = [home]
		lp_i = 0
	if lp_i > 0:
		lp_q = lp_q[lp_i:]
		lp_i = 0
	fp_lim = (7, 12)[n == 12]
	lqa = lp_q.append
	for x in lp_q:
		t3 = measure()
		if t3 in own_t:
			return True, t3, lp_q, lp_i, lp_p, lp_fp, lp_rp
		lp_i += 1
		px, rx, lpx, fpx = lp_p[x]
		axl = adj[x]
		if x in own:
			if x not in prb:
				if len(axl) == 4:
					prb[x] = ()
				else:
					pr0 = []
					px0 = x % n
					if x < nn_n:
						if x + n not in axl:
							pr0.append(North)
					if px0 < n1:
						if x + 1 not in axl:
							pr0.append(East)
					if x >= n:
						if x - n not in axl:
							pr0.append(South)
					if px0:
						if x - 1 not in axl:
							pr0.append(West)
					if pr0:
						prb[x] = pr0
					else:
						prb[x] = ()
		elif lpx >= lp_race:
			continue
		lpx1 = lpx + 1
		for y in axl:
			if y not in lp_p:
				u_d, rd, fd1 = d2mv[y - x]
				py = px + fd1
				ry = rd, x, rx
				lp_p[y] = py, ry, lpx1, fpx or u_d
				if do_fr:
					if y in own:
						if lpx < fp_lim:
							lp_fp[xy[y]] = y, py, ry
					elif lpx < race:
						lp_rp[xy[y]] = py
				lqa(y)
	return False, None, None, 0, lp_p, lp_fp, lp_rp
def e_3_c2_car(e3):
	if can_harvest():
		if e3 or num_items(ITEM_CARROT) < 20:
			harvest()
			if e3:
				if unlock(UNLOCK_EXPAND):
					return True
			if num_items(ITEM_CARROT) < 20:
				if num_items(ITEM_HAY) >= 4:
					if num_items(ITEM_WOOD) >= 4:
						if EARLY_3X3_COL0_ALL_CARROTS:
							e_3_pl_cw()
						else:
							e_3_pl_c(True)
			else:
				plant(ENTITY_BUSH)
	else:
		if num_items(ITEM_CARROT) < 20:
			e = get_entity_type()
			if e != ENTITY_CARROT:
				if num_items(ITEM_HAY) >= 4:
					if num_items(ITEM_WOOD) >= 4:
						if e:
							harvest()
						if EARLY_3X3_COL0_ALL_CARROTS:
							plant(ENTITY_CARROT)
						else:
							e_3_pl_c(False)
	return False
def e_3_pt():
	e = get_entity_type()
	if e != ENTITY_TREE:
		if e:
			harvest()
		plant(ENTITY_TREE)
def e_3_e3_u():
	e_3_pt()
	e_3_w7()
def e_3_e3_t(mv):
	if can_harvest():
		harvest()
		if unlock(UNLOCK_EXPAND):
			return True
		plant(ENTITY_TREE)
		if get_water() < 0.7:
			use_item(ITEM_WATER)
	else:
		e_3_e3_u()
	move(mv)
	return False
def e_3_e3_01(wt):
	want_c = False
	if num_items(ITEM_CARROT) < 20:
		if num_items(ITEM_HAY) >= 4:
			if num_items(ITEM_WOOD) >= 4:
				want_c = True
	if can_harvest():
		harvest()
		if unlock(UNLOCK_EXPAND):
			return True
		if want_c:
			if EARLY_3X3_COL0_ALL_CARROTS:
				e_3_pl_cw()
			else:
				e_3_pl_c(True)
		else:
			plant(ENTITY_TREE)
			if wt:
				e_3_w7()
	else:
		e = get_entity_type()
		if want_c:
			if e != ENTITY_CARROT:
				if e != ENTITY_TREE:
					if e:
						harvest()
					e_3_pl_c(True)
		elif e != ENTITY_TREE:
			if e:
				harvest()
			plant(ENTITY_TREE)
			if wt:
				e_3_w7()
		elif wt:
			e_3_w7()
	return False
def e_3_c0f(mv):
	if can_harvest():
		harvest()
		plant(ENTITY_CARROT)
	else:
		e_3_c0_unr(0, 0)
	move(mv)
def e_3_c1f(mv):
	e_wh()
	plant(ENTITY_BUSH)
	move(mv)
def e_3_s3_lap():
	e_3_c0f(North)
	e_3_c0f(North)
	e_3_c0f(East)
	e_3_c1f(South)
	e_3_c1f(South)
	e_3_c1f(East)
	harvest()
	move(East)
def e_3_c1g(own, paths, home, gdiv, cur_t, wk_set):
	ad = MAZE_OPEN_NEIGHBORS
	med_home_s = 0
	mc_hi = []
	med_cands = []
	mc2 = []
	if not paths:
		return
	if not MAZE_MAP_IS_COMPLETE:
		for v in own:
			if v not in paths:
				return
	no_d3 = True
	for v in own:
		loc_t = measure()
		if wk_set:
			if loc_t in wk_set:
				return False, loc_t
		elif loc_t != cur_t:
			return False, loc_t
		p0, r0, lv, _f = paths[v]
		med_home_s += lv
		dv = len(ad[v])
		if dv >= 3:
			if lv:
				no_d3 = False
				if lv <= 2:
					mc_hi.append(v)
				else:
					med_cands.append(v)
		elif no_d3:
			if dv == 2:
				if lv:
					mc2.append(v)
	if mc_hi:
		med_cands = mc_hi + med_cands
	elif not med_cands:
		med_cands = mc2
	if med_cands:
		min_g = len(own) // gdiv
		if min_g < 1:
			min_g = 1
		return med_cands, med_home_s - min_g + 1, 0, None, None, 0, 0, 0, None, home, 2
	return
def e_3_c1b20(med_best_v, paths, own_t, t, n, chk_md):
	wp, wr0, wl0, _f = paths[med_best_v]
	ab = False
	pt = None
	for d in wp:
		move(d)
		loc_t2 = measure()
		if loc_t2 == None or loc_t2 in own_t:
			if loc_t2 in own_t:
				pt = loc_t2
			ab = True
			break
		if chk_md:
			if max_drones() > MAZE_KNOWN_MAX_DRONES:
				ab = True
				break
	if ab:
		return get_pos_x() + get_pos_y() * n, pt
	return med_best_v, pt
def e_3_c0g_w(goal, per, cost, g0):
	global MAZE_CURRENT_TILE
	global MAZE_PATHS_NEED_REBUILD
	global MAZE_SHORTEST_PATHS
	global MAZE_HAS_SHORTCUT_WALL
	global MAZE_WAITING_TILE
	dirs = ALL_DIRECTIONS
	rdirs = OPPOSITE_DIRECTIONS
	own = MAZE_TILE_OWNER
	known = MAZE_TILE_DEPTH
	paths = MAZE_SHORTEST_PATHS
	home = MAZE_WAITING_TILE
	prb = MAZE_WALLS_TO_CHECK
	dmv, d2mv, tm, lim, gmin, own_t, own_s, cur, pref_t, goal_h, goal_h4, goal_h8, g_now, can_med, g20 = _free_slot_13(8, goal, per, g0, own, home, MAZE_CURRENT_TILE, None, None)
	last = -1
	pend_wk = []
	lp_q = None
	lp_i = 0
	lp_p = None
	pno = None
	med_cnt = 0
	med_st = 0
	med_q = None
	med_best_v = home
	ap_p = {}
	lm8 = []
	lm8_pend = []
	lm_rot = 0
	lm_q = None
	lm_d = None
	lm_i = 0
	lm_rem = 0
	while True:
		if pref_t:
			t = pref_t
			pref_t = None
		else:
			t = measure()
			if not t:
				MAZE_CURRENT_TILE = cur
				if num_items(ITEM_GOLD) >= goal:
					return 0
				return 1
		tx, ty = t
		c = tx + ty * 8
		if c in own:
			while True:
				has_crp = False
				if cur == home:
					if paths:
						pk, crp, lpk, _f = paths[c]
						has_crp = True
						if lpk <= 14:
							for d in pk:
								move(d)
							cur = c
						else:
							oab, oat = _free_slot_17(pk, t)
							if oab:
								cur, ow0, med_st = e_4_d3_w(get_pos_x() + get_pos_y() * 8, home, oat, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, 8, 7, 56)
								if ow0:
									pref_t = ow0
								break
							cur = c
					else:
						mz_walk(cur, c, 9999)
						cur = c
				else:
					cur, has_crp, crp, _oab, _oat = mz_walk_off(cur, c, t, 9, ap_p, dmv, paths, lm8, own)
					if _oab:
						cur, ow0, med_st = e_4_d3_w(get_pos_x() + get_pos_y() * 8, home, _oat, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, 8, 7, 56)
						if ow0:
							pref_t = ow0
						break
				if g_now >= goal_h8:
					hr = mz_try_harv(goal_h, goal)
					if hr < 2:
						if not hr:
							return 0
						break
				if use_item(ITEM_WEIRD_SUBSTANCE, cost):
					g_now += per
					pno = None
					last = -1
					nt = measure()
					if nt in own_t:
						cg = False
						if c in prb:
							cpr = prb[c]
							for cd in cpr:
								if can_move(cd):
									mz_open_dirs(c, cpr, prb, tm, MAZE_OPEN_NEIGHBORS, MAZE_OPEN_NEIGHBORS[c])
									cg = True
									break
						elif mz_try_cell(c, prb, tm, 8, 7, 56):
							cg = True
						if cg:
							pend_wk.append(c)
							lm8_pend.append(c)
							if not med_st:
								if can_med:
									med_st = 1
							MAZE_HAS_SHORTCUT_WALL = True
						t = nt
						c = own_t[nt]
						continue
				else:
					nt = -1
					if mz_endh(lim, cost):
						MAZE_CURRENT_TILE = cur
						return 2
				if not has_crp:
					if paths:
						p0, crp, l0, _f = paths[c]
						has_crp = True
				if has_crp:
					x, wk, brk, ow2 = mz_wh_prb(c, crp, nt, own_s, prb, tm, 8, 7, 56)
					if wk:
						lm8_pend.append(wk[-1])
						med_st, pr, _u = _free_slot_14(wk, brk, paths, 7, own_t, d2mv, None, None, pend_wk, med_st, can_med)
						if pr:
							pref_t = pr
					cur = x
					if ow2:
						t = ow2
						c = own_t[ow2]
						continue
				else:
					cur, loc_p = mz_walk_home(cur, home, own_s, nt)
					if loc_p != None:
						pref_t = loc_p
				break
			continue
		go_for = False
		adj_k = -1
		did_f = False
		if c != last:
			last = c
			old_pno = pno
			pno = t
			g_now = num_items(ITEM_GOLD)
			if g_now >= gmin:
				if g_now >= goal:
					return 0
				if g_now > lim:
					MAZE_CURRENT_TILE = cur
					return 1
			df = c - cur
			if df in dmv:
				if df == 8:
					if can_move(North):
						adj_k = 0
						go_for = True
				elif df == -8:
					if can_move(South):
						adj_k = 2
						go_for = True
				elif df == 1:
					if tx:
						if can_move(East):
							adj_k = 1
							go_for = True
				elif tx < 7:
					if can_move(West):
						adj_k = 3
						go_for = True
			if not go_for:
				if MAZE_PATHS_NEED_REBUILD:
					intr_p, p_t3, lp_q, lp_i, lp_p, _u1, _u2 = e_3_c2_c0(lp_q, lp_i, lp_p, None, None, home, 0, 0, 8, 7, 56, own, own_t, prb, d2mv, 4, 9, False)
					if intr_p:
						pref_t = p_t3
						continue
					MAZE_PATHS_NEED_REBUILD = False
					MAZE_SHORTEST_PATHS = lp_p
					paths = lp_p
				if pend_wk:
					pr = mz_relax_bfs(pend_wk, paths, 9, own_t, d2mv, None, None)
					if pr != None:
						pref_t = pr
						continue
					pend_wk = []
				if cur == home:
					if c in paths:
						p0, r0, loc_lp, _f = paths[c]
						if loc_lp <= 4:
							go_for = True
						elif old_pno:
							if loc_lp <= 9:
								ox, oy = old_pno
								if loc_lp < abs(tx - ox) + abs(ty - oy):
									go_for = True
								elif _free_slot_21(ox + oy * 8, c, loc_lp + 4):
									go_for = True
				if not go_for:
					do_med = True
					if lm_q or lm8_pend:
						adj8 = MAZE_OPEN_NEIGHBORS
						if not lm_q:
							src8 = lm8_pend.pop()
							if src8 in adj8:
								r08 = None, North, North, src8, 0
								lm_d = {src8: r08}
								lm_q = src8, r08, None
								lm_i = 1
								lm_rem = len(own)
								if src8 in own:
									lm_rem -= 1
						if lm_q:
							t18 = {t: 1}
							intr8 = False
							while lm_q:
								t8 = measure()
								if t8 not in t18:
									pref_t = t8
									intr8 = True
									break
								ln8 = None
								while lm_q:
									x8, xn8, lm_q = lm_q
									for y8 in adj8[x8]:
										if y8 not in lm_d:
											fm8, rm8, u8 = d2mv[y8 - x8]
											yn8 = xn8, rm8, fm8, x8, lm_i
											lm_d[y8] = yn8
											ln8 = y8, yn8, ln8
											if y8 in own:
												lm_rem -= 1
												if not lm_rem:
													lm_q = None
													break
								if lm_rem:
									lm_q = ln8
									lm_i += 1
								else:
									break
							if intr8:
								continue
							if not lm_rem:
								if len(lm8) < 24:
									lm8.append(lm_d)
								else:
									lm8[lm_rot] = lm_d
									lm_rot = (lm_rot + 1) % 24
							lm_q = None
						if lm_q or lm8_pend:
							do_med = False
					if do_med and med_st:
						if cur == home:
							if med_st < 2:
								if g_now >= g20:
									med_st = 0
							if med_st == 1:
								m1_r = e_3_c1g(own, paths, home, 5, t, own_s)
								if m1_r:
									if m1_r[0] == False:
										pref_t = m1_r[1]
										continue
									med_cands, med_best_s, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_v, med_st = m1_r
								else:
									med_st = 0
							if med_st == 2:
								intr, _mt, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v = mz_med_b2(med_cands, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v, own, ap_p, t, False, None, True)
								if intr:
									pref_t = _mt
									continue
								if med_best_v != home:
									if med_best_v in paths:
										med_np = {med_best_v: ([], None, 0, None)}
										med_nq = med_best_v, [], None, None, None
										med_nq2 = None
										med_ni = 0
										med_st = 3
									else:
										med_st = 0
								else:
									med_st = 0
							if med_st == 3:
								ad = MAZE_OPEN_NEIGHBORS
								intr3 = False
								t1 = {t: 1}
								while med_nq:
									loc_t3 = measure()
									if loc_t3 not in t1:
										pref_t = loc_t3
										intr3 = True
										break
									ln1 = med_ni + 1
									while med_nq:
										x, px, rx, fpx, med_nq = med_nq
										if x in own or med_ni < 9:
											for y in ad[x]:
												if y not in med_np:
													u_d, rd, fd1 = d2mv[y - x]
													py = px + fd1
													ry = rd, x, rx
													fpy = fpx or u_d
													med_np[y] = py, ry, ln1, fpy
													med_nq2 = y, py, ry, fpy, med_nq2
									med_nq = med_nq2
									med_nq2 = None
									med_ni = ln1
								if intr3:
									continue
								if med_best_v in paths:
									loc_p0, loc_r0, loc_l0, _f = paths[med_best_v]
									for loc_d in loc_p0:
										move(loc_d)
									home = med_best_v
									cur = home
									MAZE_WAITING_TILE = home
									MAZE_SHORTEST_PATHS = med_np
									paths = med_np
									MAZE_PATHS_NEED_REBUILD = False
									lp_q = None
									med_st = 0
									med_cnt += 1
									if med_cnt >= 12:
										can_med = False
									continue
								med_st = 0
		if not go_for:
			lt_p = t
			lt1 = {lt_p: 1}
			if cur == home:
				if paths and g_now < goal_h4:
					t = measure()
					while t in lt1:
						t = measure()
					if t in own_t:
						c = own_t[t]
						fpk, frp, fl0, _f = paths[c]
						for d in fpk:
							move(d)
						fok = use_item(ITEM_WEIRD_SUBSTANCE, cost)
						did_f = True
					else:
						pref_t = t
						continue
				else:
					t = measure()
					while t in lt1:
						t = measure()
					pref_t = t
					continue
			else:
				t = measure()
				while t in lt1:
					t = measure()
				pref_t = t
				continue
		if did_f:
			cur = c
			if fok:
				g_now += per
				pno = None
				last = -1
				nt = measure()
				if nt in own_t:
					cg = False
					if c in prb:
						cpr = prb[c]
						for cd in cpr:
							if can_move(cd):
								mz_open_dirs(c, cpr, prb, tm, MAZE_OPEN_NEIGHBORS, MAZE_OPEN_NEIGHBORS[c])
								cg = True
								break
					elif mz_try_cell(c, prb, tm, 8, 7, 56):
						cg = True
					if cg:
						pend_wk.append(c)
						lm8_pend.append(c)
						if not med_st and can_med:
							med_st = 1
						MAZE_HAS_SHORTCUT_WALL = True
					pref_t = nt
					continue
			else:
				nt = -1
				if mz_endh(lim, cost):
					MAZE_CURRENT_TILE = cur
					return 2
			x, wk, brk, ow2 = mz_wh_prb(c, frp, nt, own_s, prb, tm, 8, 7, 56)
			if ow2:
				pref_t = ow2
			if wk:
				lm8_pend.append(wk[-1])
				med_st, pr, _u = _free_slot_14(wk, brk, paths, 7, own_t, d2mv, None, None, pend_wk, med_st, can_med)
				if pr:
					pref_t = pr
			cur = x
			continue
		if go_for:
			cur, prev_cur, aborted, abt_t = mz_step_tgt(cur, c, home, t, adj_k, dirs, rdirs, known, paths, 4, g_now, 8)
			if aborted:
				cur, ow0, med_st = e_4_d3_w(cur, home, abt_t, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, 8, 7, 56)
				if ow0:
					pref_t = ow0
				continue
			if g_now >= goal_h8:
				hr = mz_try_harv(goal_h, goal)
				if hr < 2:
					if not hr:
						return 0
					continue
			if can_harvest():
				ok = use_item(ITEM_WEIRD_SUBSTANCE, cost)
			else:
				ok = False
			if ok:
				g_now += per
				pno = None
				last = -1
				nt = measure()
				if nt in own_t:
					pref_t = nt
					continue
			else:
				nt = -1
				if mz_endh(lim, cost):
					MAZE_CURRENT_TILE = cur
					return 2
			cur, med_st, _pt, _rd = _free_slot_20(cur, c, home, prev_cur, adj_k, rdirs, paths, nt, own_t, own_s, prb, tm, 8, 7, 56, 7, d2mv, None, None, pend_wk, med_st, can_med)
			if _pt:
				pref_t = _pt
def mz1d_fch(pnd, c, pd, n, dc, do_f):
	if num_items(ITEM_GOLD) >= MAZE_GOLD_GOAL or not use_item(ITEM_WEIRD_SUBSTANCE, MAZE_SUBSTANCE_COST):
		return -1, -1, -1
	t0 = measure()
	if not t0:
		return -1, -1, -1
	tx0, ty0 = t0
	tc0 = tx0 + ty0 * n
	if not do_f or tc0 not in pd:
		return tc0, tx0, ty0
	cur_p = pnd
	while tc0 in pd:
		a = cur_p
		b = pd[tc0]
		u0, u1, u2, u3, ca, u5, u6, da, u8 = a
		u0, u1, u2, u3, cb, u5, u6, db, u8 = b
		up = []
		dn = None
		dif = da - db
		if dif > 0:
			if dif > dc:
				break
			for iter_idx in range(dif):
				a, rm, fm, ca, x, pa, pb, dd, u8 = a
				up.append(rm)
		elif dif:
			if -dif > dc:
				break
			for iter_idx in range(-dif):
				b, rm, fm, cb, x, pa, pb, dd, u8 = b
				dn = fm, dn
		steps = abs(dif)
		while ca != cb and steps <= dc:
			a, rm, fm, ca, x, pa, pb, dd, u8 = a
			up.append(rm)
			b, rm, fm, cb, x, pa, pb, dd, u8 = b
			dn = fm, dn
			steps += 2
		if ca != cb or steps > dc:
			break
		for m_f in up:
			move(m_f)
		while dn:
			m_f, dn = dn
			move(m_f)
		cur_p = pd[tc0]
		if num_items(ITEM_GOLD) >= MAZE_GOLD_GOAL or not use_item(ITEM_WEIRD_SUBSTANCE, MAZE_SUBSTANCE_COST):
			tc0 = -1
			tx0 = -1
			break
		t0 = measure()
		if t0:
			tx0, ty0 = t0
			tc0 = tx0 + ty0 * n
		else:
			tc0 = -1
			tx0 = -1
			break
	u0, u1, u2, u3, cp_c, u5, u6, da, u8 = cur_p
	if cp_c != c:
		u0, u1, u2, u3, cb, u5, u6, db, u8 = pnd
		mz_w1d(cp_c, c, da, db, None, None, 0, None, cur_p, pnd)
	return tc0, tx0, ty0
def e_3_t1_hi(seed):
	if num_items(ITEM_WOOD) < 32 or num_items(ITEM_HAY) < 32:
		return False
	for iter_idx in range(6):
		if plant(ENTITY_CARROT):
			while get_water() < 0.75 and num_items(ITEM_WATER):
				use_item(ITEM_WATER)
			if num_items(ITEM_FERTILIZER):
				use_item(ITEM_FERTILIZER)
			else:
				while not can_harvest():
					continue
			harvest()
		if plant(ENTITY_PUMPKIN):
			return True
	return False
def e_pm_hvc():
	# stands in for harvest() in e_pm_go once power_mini sees that the 4x4 round will end short of Expand 4's
	# 50 carrots: a carrot goes on each of the next cut cells that get no replant, and the round's last cut
	# walks back to harvest them
	global MINI_POWER_HARVEST
	global MINI_POWER_4X4_CARROTS
	global MINI_POWER_CARROT_SKIP
	global MINI_POWER_CARROT_NEED
	global MINI_POWER_CARROT_LEFT
	harvest()
	MINI_POWER_CARROT_LEFT -= 1
	if MINI_POWER_CARROT_SKIP:
		MINI_POWER_CARROT_SKIP -= 1
	elif MINI_POWER_CARROT_NEED > 0:
		MINI_POWER_CARROT_NEED -= 1
		if plant(ENTITY_CARROT):
			if get_water() < 0.5:
				use_item(ITEM_WATER)
			MINI_POWER_4X4_CARROTS = MINI_POWER_CURRENT_FLOWERS, MINI_POWER_4X4_CARROTS
	elif MINI_POWER_CARROT_LEFT < 1:
		MINI_POWER_HARVEST = harvest
		pc = MINI_POWER_4X4_CARROTS
		MINI_POWER_4X4_CARROTS = None
		if get_world_size() == 4:
			while pc:
				dx = (pc[0] // 7 - get_pos_x()) % 4
				if dx == 3:
					move(West)
				else:
					for iter_idx in range(dx):
						move(East)
				dy = (pc[0] % 7 - get_pos_y()) % 4
				if dy == 3:
					move(South)
				else:
					for iter_idx in range(dy):
						move(North)
				if get_entity_type() == ENTITY_CARROT:
					while not can_harvest():
						continue
					harvest()
				pc = pc[1]
def wsub_dry(i, goal):
	if i:
		left = [(7, 5), (6, 4), (7, 3), (7, 1), (6, 0)]
	elif get_pos_x() < 2:
		left = [(1, 7), (3, 7), (5, 7), (7, 7)]
	else:
		left = [(3, 7), (1, 7), (7, 7), (5, 7)]
	while left:
		nxt = []
		for c in left:
			if num_items(ITEM_WEIRD_SUBSTANCE) >= goal:
				return
			x, y = c
			go_n(x, y, 8)
			_we = get_entity_type()
			if _we == ENTITY_TREE:
				if can_harvest():
					use_item(ITEM_WEIRD_SUBSTANCE)
					harvest()
				else:
					nxt.insert(0, c)
			elif _we == ENTITY_HEDGE or _we == ENTITY_TREASURE:
				return
		left = nxt
def e_3_wt():
	if get_water() >= 0.45:
		if get_entity_type() == ENTITY_TREE:
			while not can_harvest():
				continue
			return True
	return False
def _run_3x3():
	global EARLY_3X3_COL0_CARROT_COUNT
	global EARLY_3X3_COL0_ALL_CARROTS
	global EARLY_3X3_COL0_WATER_SKIP
	global EARLY_3X3_CAR5_NEW
	x = get_pos_x()
	move(East)
	x = (x + 1) % 3
	EARLY_3X3_COL0_CARROT_COUNT = 0
	EARLY_3X3_COL0_ALL_CARROTS = False
	EARLY_3X3_COL0_WATER_SKIP = False
	EARLY_3X3_CAR5_NEW = True
	m_nne = North, North, East
	m_sse = South, South, East
	t1 = num_unlocked(UNLOCK_TREES) >= 1
	if not t1:
		if x == 2:
			yb = get_pos_y()
			if yb == 1:
				if can_harvest():
					harvest()
				move(North)
			elif yb == 0:
				if can_harvest():
					harvest()
				move(South)
			if can_harvest():
				harvest()
			move(East)
			x = 0
	clim = 64
	w3 = 0.01
	c1_s3b = False
	while not t1:
		if EARLY_3X3_COL0_ALL_CARROTS and EARLY_3X3_COL0_WATER_SKIP and c1_s3b:
			break
		wcnt = 0
		chk_cl = num_items(ITEM_CARROT) >= clim - 15
		for mv in m_nne:
			if can_harvest():
				harvest()
				if chk_cl and num_items(ITEM_CARROT) >= clim and num_items(ITEM_WOOD) < 50:
					plant(ENTITY_BUSH)
					if not EARLY_3X3_COL0_ALL_CARROTS:
						EARLY_3X3_COL0_CARROT_COUNT = 0
				else:
					e_3_pc0(w3)
					if get_water() >= 0.15:
						wcnt += 1
			else:
				if not e_3_c0_unr(w3, clim) and get_water() >= 0.15:
					wcnt += 1
			move(mv)
		if wcnt == 3:
			EARLY_3X3_COL0_WATER_SKIP = True
		for mv in m_sse:
			if can_harvest():
				harvest()
				plant(ENTITY_BUSH)
			elif e_3_b_unr():
				plant(ENTITY_BUSH)
			move(mv)
		c1_s3b = True
		harvest()
		move(East)
	while not t1:
		ic = num_items(ITEM_CARROT)
		if ic < 70 and num_items(ITEM_WOOD) >= 55 and num_items(ITEM_HAY) >= 3:
			while not t1:
				for _si in (0, 1, 2):
					if get_entity_type():
						e_wh()
					if unlock(UNLOCK_TREES):
						t1 = True
						if num_items(ITEM_WOOD) >= 4 and num_items(ITEM_HAY) >= 1:
							plant(ENTITY_CARROT)
						break
					if num_items(ITEM_WOOD) >= 53 and num_items(ITEM_HAY) >= 1:
						if get_ground_type() != GROUND_SOIL:
							till()
						plant(ENTITY_CARROT)
						if get_water() < 0.25:
							use_item(ITEM_WATER)
					else:
						plant(ENTITY_BUSH)
					move(North)
				if t1 or num_items(ITEM_WOOD) < 53 or num_items(ITEM_CARROT) >= 70 or num_items(ITEM_HAY) < 1:
					break
			if t1:
				break
			ic = num_items(ITEM_CARROT)
		if ic < 49:
			e_3_s3_lap()
			continue
		for mv in m_nne:
			rdy = can_harvest()
			if not rdy:
				rdy = e_3_c0_hi_unr(clim)
			if rdy:
				harvest()
				iw = num_items(ITEM_WOOD)
				if iw >= 50:
					if unlock(UNLOCK_TREES):
						t1 = True
						break
					plant(ENTITY_CARROT)
				elif num_items(ITEM_CARROT) >= clim:
					plant(ENTITY_BUSH)
				else:
					plant(ENTITY_CARROT)
			move(mv)
		if t1:
			break
		chk_c1 = num_items(ITEM_CARROT) >= 88 and num_items(ITEM_WOOD) >= 35
		need_h = num_items(ITEM_HAY) < 55
		for mv in (South, South, (West, East)[need_h]):
			if can_harvest():
				harvest()
				if chk_c1 and unlock(UNLOCK_TREES):
					t1 = True
					break
				plant(ENTITY_BUSH)
			elif e_3_b_unr():
				if chk_c1 and unlock(UNLOCK_TREES):
					t1 = True
					break
				plant(ENTITY_BUSH)
			move(mv)
		if t1:
			break
		if need_h:
			harvest()
			move(East)
	# Phase 2: Trees 1 -> Speed 3 (50w + 50c) on 5-move 3C + 1T cycle:
	# (0,0)[C] -> N -> (0,1)[C] -> N -> (0,2)[C] -> W -> (2,2)[T] -> N -> (2,0)[B] -> E -> (0,0)
	s3 = num_unlocked(Unlocks.Speed) >= 3
	if not s3:
		e_3_go(2, 2)
		if get_entity_type() != ENTITY_TREE:
			if can_harvest():
				harvest()
			plant(ENTITY_TREE)
		if get_water() < 0.55:
			if use_item(ITEM_WATER):
				if get_water() < 0.55:
					use_item(ITEM_WATER)
		move(North)
		if get_entity_type() != ENTITY_BUSH:
			if can_harvest():
				harvest()
			plant(ENTITY_BUSH)
		move(East)
	s3_steps = (North, ENTITY_TREE), (North, ENTITY_BUSH), (West, ENTITY_TREE)
	while not s3:
		for mv, tc in s3_steps:
			e = get_entity_type()
			if e == ENTITY_CARROT:
				e_wh()
				if num_items(ITEM_CARROT) >= 50:
					if unlock(Unlocks.Speed):
						plant(tc)
						s3 = True
						break
					plant(tc)
				elif num_items(ITEM_WOOD):
					if num_items(ITEM_HAY):
						plant(ENTITY_CARROT)
						if get_water() < 0.2:
							use_item(ITEM_WATER)
					else:
						plant(ENTITY_GRASS)
				elif not num_items(ITEM_HAY):
					plant(ENTITY_GRASS)
				else:
					plant(ENTITY_BUSH)
			else:
				if can_harvest():
					harvest()
					if unlock(Unlocks.Speed):
						plant(tc)
						s3 = True
						break
				elif e:
					e_wh()
					if unlock(Unlocks.Speed):
						plant(tc)
						s3 = True
						break
				if get_ground_type() != GROUND_SOIL:
					till()
				if num_items(ITEM_CARROT) >= 50:
					# Speed 3's carrots are in hand and only its wood is missing: a bush (wood)
					# instead of another carrot (which costs wood)
					if tc:
						plant(ENTITY_TREE)
					else:
						plant(ENTITY_BUSH)
				elif num_items(ITEM_WOOD):
					if num_items(ITEM_HAY):
						plant(ENTITY_CARROT)
						if get_water() < 0.2:
							use_item(ITEM_WATER)
					else:
						plant(ENTITY_GRASS)
				elif not num_items(ITEM_HAY):
					plant(ENTITY_GRASS)
				else:
					plant(ENTITY_BUSH)
			move(mv)
		if s3:
			break
		e_wh()
		if unlock(Unlocks.Speed):
			s3 = True
			break
		plant(ENTITY_TREE)
		if get_water() < 0.41:
			use_item(ITEM_WATER)
		move(North)
		move(East)
	# Phase 3: Grass 2 (300h) + Trees 2 (300h) burst on (2,2)!
	g2 = num_unlocked(UNLOCK_GRASS) >= 2
	if not g2 or num_unlocked(UNLOCK_TREES) < 2:
		e_3_go(2, 1)
		if get_entity_type() != ENTITY_BUSH:
			if can_harvest():
				harvest()
			plant(ENTITY_BUSH)
		move(North)
		if get_entity_type() != ENTITY_GRASS:
			harvest()
		if get_ground_type() == GROUND_SOIL:
			till()
		if not g2:
			while True:
				ih = num_items(ITEM_HAY)
				if ih >= 300:
					unlock(UNLOCK_GRASS)
					g2 = True
					break
				wv = get_water()
				ok_w = True
				if wv < 0.607:
					if use_item(ITEM_WATER):
						wv += 0.25
						if wv < 0.607:
							if use_item(ITEM_WATER):
								wv += 0.25
					ok_w = wv >= 0.607
				if ok_w:
					if ih <= 250:
						e_o_h10()
					else:
						sk = (299 - ih) // 5
						if sk > 0:
							for iter_idx in range(sk):
								harvest()
						else:
							e_wh()
				else:
					sk = (299 - ih) // 5
					if sk > 0:
						for iter_idx in range(sk):
							e_wh()
					else:
						e_wh()
		if num_unlocked(UNLOCK_TREES) < 2:
			while True:
				ih = num_items(ITEM_HAY)
				if ih >= 300:
					unlock(UNLOCK_TREES)
					break
				wv = get_water()
				ok_w = True
				if wv < 0.607:
					if use_item(ITEM_WATER):
						wv += 0.25
					ok_w = wv >= 0.607
				if ok_w:
					if ih <= 200:
						e_o_h10()
					else:
						sk = (299 - ih) // 10
						if sk > 0:
							for iter_idx in range(sk):
								harvest()
						else:
							e_wh()
				else:
					sk = (299 - ih) // 10
					if sk > 0:
						for iter_idx in range(sk):
							e_wh()
					else:
						e_wh()
	# Phase 4: 5->4 Adaptive 3-Corner Torus Loop (v1ae)
	plant(ENTITY_TREE)
	if get_water() < 0.7:
		use_item(ITEM_WATER)
	nw2 = num_unlocked(Unlocks.Watering) < 2
	# Setup Lap 0: (2,2)->E->(0,2)T->S->(0,1)C->S->(0,0)T[dp00]->W->(2,0)G->S->(2,2)
	move(East)
	if can_harvest():
		harvest()
		if nw2:
			if unlock(Unlocks.Watering):
				nw2 = False
		plant(ENTITY_TREE)
	else:
		e_3_pt()
	if get_water() < 0.7:
		use_item(ITEM_WATER)
	if num_items(ITEM_CARROT) < 20:
		move(South)
		if can_harvest():
			harvest()
			if num_items(ITEM_CARROT) < 20 and num_items(ITEM_HAY) >= 1 and num_items(ITEM_WOOD) >= 1:
				if not EARLY_3X3_COL0_ALL_CARROTS and get_ground_type() != GROUND_SOIL:
					till()
				plant(ENTITY_CARROT)
			elif num_items(ITEM_CARROT) >= 20:
				plant(ENTITY_BUSH)
		else:
			_ec = get_entity_type()
			if _ec != ENTITY_CARROT and num_items(ITEM_HAY) >= 1 and num_items(ITEM_WOOD) >= 1:
				if _ec:
					harvest()
				if not EARLY_3X3_COL0_ALL_CARROTS and get_ground_type() != GROUND_SOIL:
					till()
				plant(ENTITY_CARROT)
		move(South)
	else:
		move(North)
	if can_harvest():
		harvest()
		if nw2:
			if unlock(Unlocks.Watering):
				nw2 = False
		plant(ENTITY_TREE)
	else:
		e_3_pt()
	if get_water() < 0.7:
		use_item(ITEM_WATER)
	if get_water() < 0.7:
		use_item(ITEM_WATER)
	move(West)
	if can_harvest():
		harvest()
	move(South)
	ng3 = num_unlocked(UNLOCK_GRASS) < 3
	while ng3:
		# (2,2) Tree
		if can_harvest() or e_3_wt():
			harvest()
			if nw2:
				if unlock(Unlocks.Watering):
					nw2 = False
			elif unlock(UNLOCK_GRASS):
				ng3 = False
				break
			plant(ENTITY_TREE)
		if get_water() < 0.7:
			use_item(ITEM_WATER)
		move(East)
		# (0,2) Tree
		if can_harvest() or e_3_wt():
			harvest()
			if nw2:
				if unlock(Unlocks.Watering):
					nw2 = False
			elif unlock(UNLOCK_GRASS):
				ng3 = False
				plant(ENTITY_TREE)
				break
			plant(ENTITY_TREE)
		if get_water() < 0.7:
			use_item(ITEM_WATER)
		# Adaptive 5->4 collapse once carrots >= 20
		if num_items(ITEM_CARROT) < 20:
			move(South)
			if can_harvest():
				harvest()
				if num_items(ITEM_CARROT) < 20 and num_items(ITEM_HAY) >= 1 and num_items(ITEM_WOOD) >= 1:
					plant(ENTITY_CARROT)
				elif num_items(ITEM_CARROT) >= 20:
					plant(ENTITY_BUSH)
			else:
				_ec = get_entity_type()
				if _ec != ENTITY_CARROT and num_items(ITEM_HAY) >= 1 and num_items(ITEM_WOOD) >= 1:
					if _ec:
						harvest()
					plant(ENTITY_CARROT)
			move(South)
		else:
			move(North)
		# (0,0) Tree
		if can_harvest() or e_3_wt():
			harvest()
			if nw2:
				if unlock(Unlocks.Watering):
					nw2 = False
			elif unlock(UNLOCK_GRASS):
				ng3 = False
				plant(ENTITY_TREE)
				break
			plant(ENTITY_TREE)
		if get_water() < 0.7:
			use_item(ITEM_WATER)
		move(West)
		# (2,0) Grass
		if can_harvest():
			harvest()
		move(South)
	st = 0
	if num_unlocked(UNLOCK_TREES) < 3:
		e_3_go(2, 0)
		if get_entity_type() != ENTITY_BUSH:
			plant(ENTITY_BUSH)
		move(South)
		if get_entity_type() != ENTITY_GRASS:
			harvest()
		if get_ground_type() == GROUND_SOIL:
			till()
		while True:
			ih = num_items(ITEM_HAY)
			if ih >= 1200:
				break
			wv = get_water()
			ok_w = True
			if wv < 0.607:
				if use_item(ITEM_WATER):
					wv += 0.25
				ok_w = wv >= 0.607
			if ok_w:
				if ih <= 1000:
					e_o_h10()
				else:
					sk = (1199 - ih) // 20
					if sk > 0:
						for iter_idx in range(sk):
							harvest()
					else:
						e_wh()
			else:
				sk = (1199 - ih) // 20
				if sk > 0:
					for iter_idx in range(sk):
						e_wh()
				else:
					e_wh()
		unlock(UNLOCK_TREES)
		if unlock(UNLOCK_EXPAND):
			return
		move(East)
		harvest()
		if unlock(UNLOCK_EXPAND):
			return
		move(South)
		if can_harvest():
			harvest()
			if unlock(UNLOCK_EXPAND):
				return
			if num_items(ITEM_CARROT) < 20 and num_items(ITEM_HAY) >= 4 and num_items(ITEM_WOOD) >= 4:
				e_3_pl_cw()
		move(South)
	while True:
		if st <= 0:
			if e_3_e3_01(True):
				return
			move(South)
		if st <= 1:
			if e_3_e3_01(False):
				return
			move(West)
		if st <= 2:
			if e_3_e3_t(South):
				return
		if st <= 3:
			if can_harvest():
				harvest()
			move(West)
		if st <= 4:
			if e_3_e3_t(West):
				return
		if e_3_c2_car(True):
			return
		move(South)
		st = 0
if num_unlocked(Unlocks.Expand) < 3:
	_run_3x3()
def e_pm_go(mc, mtab):
	global MINI_POWER_CURRENT_FLOWERS
	for d in mtab[mc - MINI_POWER_CURRENT_FLOWERS]:
		move(d)
	MINI_POWER_CURRENT_FLOWERS = mc
	if not can_harvest():
		use_item(ITEM_WATER)
		while not can_harvest():
			continue
	MINI_POWER_HARVEST()
def e_pm_one(b, mtab):
	for mc in b:
		break
	b.pop(mc)
	e_pm_go(mc, mtab)
def e_pm_one_d(b, mtab):
	for mc in b:
		break
	e_pm_go(mc, mtab)
def e_pm_rip(b, dtab, mtab):
	c = MINI_POWER_CURRENT_FLOWERS
	bd = 99
	mc = 0
	for qc in b:
		dd = dtab[qc - c]
		if dd < bd:
			bd = dd
			mc = qc
	b.pop(mc)
	e_pm_go(mc, mtab)
def e_pm_chk(b, dtab, mtab):
	now = get_time()
	c = MINI_POWER_CURRENT_FLOWERS
	bd = 99
	br = 999999999
	mc = 0
	nr = True
	all_r = True
	for qc in b:
		r = b[qc]
		if r <= now:
			dd = dtab[qc - c]
			if dd < bd:
				bd = dd
				mc = qc
			nr = False
		else:
			all_r = False
			if nr:
				if r < br:
					br = r
					mc = qc
	b.pop(mc)
	e_pm_go(mc, mtab)
	return all_r
def e_pm4_p1(bk, c):
	harvest()
	if plant(ENTITY_SUNFLOWER):
		bk[measure()][c] = get_time() + 1.75 / (0.25 + get_water())
def e_pm_pf1(bk, c):
	if not plant(ENTITY_SUNFLOWER):
		return
	m = measure()
	wv = get_water()
	if wv:
		if m >= 12:
			if use_item(ITEM_WATER):
				wv += 0.25
		bk[m][c] = get_time() + 1.75 / (0.25 + wv)
	elif m >= 10:
		if use_item(ITEM_WATER):
			bk[m][c] = get_time() + 3.5
		else:
			bk[m][c] = get_time() + 7.0
	else:
		bk[m][c] = get_time() + 7.0
def e_pm4_p2(bk, c):
	till()
	e_pm_pf1(bk, c)
def e_pm4_walk(bk, c, d1, d2, d3, d4, t1, t2, t3, t4):
	for iter_idx in (0, 1, 2):
		move(d1)
		c = t1[c]
		e_pm4_p1(bk, c)
		move(d2)
		c = t2[c]
		e_pm4_p1(bk, c)
	move(d1)
	c = t1[c]
	e_pm4_p1(bk, c)
	move(d2)
	c = t2[c]
	e_wh()
	plant(ENTITY_SUNFLOWER)
	bk[measure()][c] = get_time() + 1.75 / (0.25 + get_water())
	move(d2)
	c = t2[c]
	e_pm4_p2(bk, c)
	for iter_idx in (0, 1, 2):
		move(d3)
		c = t3[c]
		e_pm4_p2(bk, c)
		move(d4)
		c = t4[c]
		e_pm4_p2(bk, c)
	move(d3)
	c = t3[c]
	e_pm4_p2(bk, c)
	return c
STEPS_EAST_1 = East,
STEPS_EAST_2 = East, East
STEPS_WEST_1 = West,
STEPS_NORTH_1 = North,
STEPS_NORTH_2 = North, North
STEPS_SOUTH_1 = South,
POWER_MINI_6X6_DONE = False
MINI_POWER_4X4_DIST_TABLE = 0, 1, 2, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 3, 2, 3, 4, 3, 2, 3, 2, 1, 2, 3, 2, 2, 3, 2, 1, 2, 3, 2, 3, 4, 3, 2, 3, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 2, 1
MINI_POWER_CURRENT_FLOWERS = 0
MINI_POWER_4X4_CARROTS = None
MINI_POWER_HARVEST = harvest
MINI_POWER_CARROT_SKIP = 0
MINI_POWER_CARROT_NEED = 0
MINI_POWER_CARROT_LEFT = 0
def power_mini():
	global MINI_POWER_CURRENT_FLOWERS
	global MINI_POWER_HARVEST
	global MINI_POWER_CARROT_SKIP
	global MINI_POWER_CARROT_NEED
	global MINI_POWER_CARROT_LEFT
	global POWER_MINI_6X6_DONE
	n = get_world_size()
	bk = None, None, None, None, None, None, None, {}, {}, {}, {}, {}, {}, {}, {}, {}
	cnt = 0
	poisoned = False
	miss = []
	nw = n * n
	px = get_pos_x()
	py = get_pos_y()
	if n == 4 and EARLY_4X4_PM4_SOIL and num_items(ITEM_POWER) < 1 and num_items(ITEM_CARROT) >= 17:
		n4c = 1, 2, 3, 0, 0, 0, 0, 8, 9, 10, 7, 0, 0, 0, 15, 16, 17, 14, 0, 0, 0, 22, 23, 24, 21
		s4c = 3, 0, 1, 2, 0, 0, 0, 10, 7, 8, 9, 0, 0, 0, 17, 14, 15, 16, 0, 0, 0, 24, 21, 22, 23
		e4c = 7, 8, 9, 10, 0, 0, 0, 14, 15, 16, 17, 0, 0, 0, 21, 22, 23, 24, 0, 0, 0, 0, 1, 2, 3
		w4c = 21, 22, 23, 24, 0, 0, 0, 0, 1, 2, 3, 0, 0, 0, 7, 8, 9, 10, 0, 0, 0, 14, 15, 16, 17
		if get_entity_type():
			harvest()
		if get_ground_type() != GROUND_SOIL:
			till()
		plant(ENTITY_SUNFLOWER)
		if get_water() < 0.28:
			use_item(ITEM_WATER)
		c = px * 7 + py
		if not (py - px) % 4:
			MINI_POWER_CURRENT_FLOWERS = e_pm4_walk(bk, c, North, East, South, West, n4c, e4c, s4c, w4c)
		else:
			MINI_POWER_CURRENT_FLOWERS = e_pm4_walk(bk, c, East, North, West, South, e4c, n4c, w4c, s4c)
		cnt = 16
		poisoned = True
	else:
		st = 7
		if n == 6:
			POWER_MINI_6X6_DONE = True
			st = 11
		for ix in range(n):
			for iy in range(n):
				cc = px * st + py
				e = get_entity_type()
				if e == ENTITY_SUNFLOWER:
					bk[measure()][cc] = 0
					cnt += 1
				elif num_items(ITEM_CARROT):
					harvest()
					if get_ground_type() != GROUND_SOIL:
						till()
					if cnt >= nw - 14:
						e_pm_pf1(bk, cc)
					else:
						plant(ENTITY_SUNFLOWER)
						bk[measure()][cc] = get_time() + 1.75 / (0.25 + get_water())
					cnt += 1
				else:
					if e:
						harvest()
					miss.append(cc)
				move(North)
				py = (py + 1) % n
			move(East)
			px = (px + 1) % n
		MINI_POWER_CURRENT_FLOWERS = px * st + py
	t_all = get_time() + 7.0
	if n == 4:
		dtab = MINI_POWER_4X4_DIST_TABLE
		rep = 2
		lim = 51
		m4_11 = East, North
		m4_12 = East, North, North
		m4_13 = East, South
		m4_21 = East, East, North
		m4_22 = East, East, North, North
		m4_23 = East, East, South
		m4_31 = West, North
		m4_32 = West, North, North
		m4_33 = West, South
		mtab = (), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_SOUTH_1, m4_11, m4_12, m4_13, STEPS_EAST_1, m4_11, m4_12, m4_13, m4_21, m4_22, m4_23, STEPS_EAST_2, m4_21, m4_22, m4_23, m4_31, m4_32, m4_33, STEPS_WEST_1, m4_31, m4_32, m4_33, m4_11, m4_12, m4_13, STEPS_EAST_1, m4_11, m4_12, m4_13, m4_21, m4_22, m4_23, STEPS_EAST_2, m4_21, m4_22, m4_23, m4_31, m4_32, m4_33, STEPS_WEST_1, m4_31, m4_32, m4_33, STEPS_NORTH_1, STEPS_NORTH_2, STEPS_SOUTH_1
	else:
		rep = 3
		lim = 0
		fx6 = FAST_MOVE_X_STEPS[6]
		fy6 = FAST_MOVE_Y_STEPS[6]
		w6 = WRAP_DISTANCE_BY_SIZE[6]
		mtab = []
		dtab = []
		for df in range(121):
			d2 = df
			if df > 60:
				d2 = df - 121
			dx = (d2 + 5) // 11
			dy = d2 - dx * 11
			mtab.append(fx6[dx] + fy6[dy])
			dtab.append(w6[dx % 6] + w6[dy % 6])
	for mc in miss:
		if cnt >= nw or not num_items(ITEM_CARROT):
			break
		for d in mtab[mc - MINI_POWER_CURRENT_FLOWERS]:
			move(d)
		MINI_POWER_CURRENT_FLOWERS = mc
		e_pm_pf1(bk, mc)
		cnt += 1
	m = 15
	while rep:
		if cnt < MINI_POWER_MIN_FLOWERS:
			return
		b = bk[m]
		while not b:
			m -= 1
			b = bk[m]
		if poisoned:
			poisoned = False
			now = get_time()
			c_cur = MINI_POWER_CURRENT_FLOWERS
			mc = -1
			br = now
			bd = 99
			rc = 0
			for qc in b:
				rq = b[qc]
				if rq > br:
					br = rq
					mc = qc
				elif mc < 0:
					dd = dtab[qc - c_cur]
					if dd < bd:
						bd = dd
						rc = qc
			if mc < 0:
				mc = rc
			b.pop(mc)
			for d in mtab[mc - c_cur]:
				move(d)
			MINI_POWER_CURRENT_FLOWERS = mc
			MINI_POWER_HARVEST()
		elif len(b) == 1:
			e_pm_one(b, mtab)
		else:
			e_pm_chk(b, dtab, mtab)
		if num_items(ITEM_CARROT) > lim and plant(ENTITY_SUNFLOWER):
			rep -= 1
			m2 = measure()
			lim -= 1
		else:
			cnt -= 1
			if lim < 1:
				break
			# 4x4 round that will end short of Expand 4's 50 carrots (one short when Sunflowers was bought at
			# exactly 540 and the planting walk had no companion hit): e_pm_hvc grows the missing carrots on
			# cut cells during the round. Every other round takes the branch above, tick for tick as before
			k = (51 + 4 - num_items(ITEM_CARROT)) // 4
			if k < 4 and num_items(ITEM_WOOD) >= 100 + 4 * k and num_items(ITEM_HAY) >= 4 * k:
				MINI_POWER_CARROT_NEED = k
				MINI_POWER_CARROT_SKIP = rep - 1
				MINI_POWER_CARROT_LEFT = rep + cnt + 1 - MINI_POWER_MIN_FLOWERS
				MINI_POWER_HARVEST = e_pm_hvc
			lim = -1
			if not plant(ENTITY_SUNFLOWER):
				break
			rep -= 1
			m2 = measure()
			cnt += 1
		if m2 > m:
			m = m2
		wv2 = get_water()
		if m2 >= 12:
			if wv2 < 0.45:
				if use_item(ITEM_WATER):
					wv2 += 0.25
		r2 = get_time() + 1.75 / (0.25 + wv2)
		bk[m2][MINI_POWER_CURRENT_FLOWERS] = r2
		if r2 > t_all:
			t_all = r2
	rem = cnt - MINI_POWER_MIN_FLOWERS + 1
	while rem > 0:
		b = bk[m]
		while not b:
			m -= 1
			b = bk[m]
		bn = len(b)
		if bn == 1:
			e_pm_one_d(b, mtab)
			m -= 1
			rem -= 1
		else:
			take = bn - 1
			last = True
			if rem < bn:
				take = rem
				last = False
			rem -= bn
			if get_time() >= t_all:
				for iter_idx in range(take):
					e_pm_rip(b, dtab, mtab)
			else:
				brp = False
				for iter_idx in range(take):
					if brp:
						e_pm_rip(b, dtab, mtab)
					else:
						brp = e_pm_chk(b, dtab, mtab)
			if last:
				e_pm_one_d(b, mtab)
				m -= 1
MINI_POWER_LOW_THRESHOLD = 10
MINI_POWER_MIN_FLOWERS = 10
EARLY_4X4_HAS_SUNFLOWERS = False
EARLY_4X4_PM4_SOIL = False
def e_4_d3_set():
	tile_crop = get_entity_type()
	if tile_crop == ENTITY_GRASS:
		if can_harvest():
			harvest()
	elif tile_crop:
		harvest()
		if get_ground_type() == GROUND_SOIL:
			till()
	elif get_ground_type() == GROUND_SOIL:
		till()
def e_4_post_g3():
	global EARLY_4X4_HAS_SUNFLOWERS
	ic = num_items(ITEM_CARROT)
	if ic >= 500:
		unlock(UNLOCK_SUNFLOWERS)
		EARLY_4X4_HAS_SUNFLOWERS = True
		return True
	return num_items(ITEM_WOOD) >= 350.0 - ic * 0.45
def e_4_m_hay(mw3, hay_diag_cleared):
	mixed_phase_done = False
	for diag_step in (0, 1, 2, 3):
		if can_harvest():
			harvest()
			if mw3:
				if unlock(Unlocks.Watering):
					mw3 = False
					if e_4_post_g3():
						mixed_phase_done = True
						break
			elif e_4_post_g3():
				mixed_phase_done = True
				break
			plant(ENTITY_TREE)
		move(East)
		if hay_diag_cleared:
			harvest()
		else:
			e_4_d3_set()
		move(North)
	if not mixed_phase_done:
		hay_diag_cleared = True
	return mw3, mixed_phase_done, hay_diag_cleared
def e_4_m_fb(mw3, d1a, d1pa):
	global EARLY_4X4_HAS_SUNFLOWERS
	done_m = False
	all1 = True
	for s4 in (0, 1, 2, 3):
		if can_harvest():
			harvest()
			if mw3:
				if unlock(Unlocks.Watering):
					mw3 = False
					if e_4_post_g3():
						done_m = True
						break
			elif e_4_post_g3():
				done_m = True
				break
			plant(ENTITY_TREE)
		move(North)
		if num_items(ITEM_HAY) >= 4:
			if num_items(ITEM_WOOD) >= 4:
				if can_harvest():
					harvest()
					if num_items(ITEM_CARROT) >= 540:
						unlock(UNLOCK_SUNFLOWERS)
						EARLY_4X4_HAS_SUNFLOWERS = True
						done_m = True
						break
					e_4_pc(d1a)
				elif not d1pa:
					_e4 = get_entity_type()
					if _e4 != ENTITY_CARROT:
						if _e4:
							harvest()
						e_4_pc(d1a)
				if get_water() < 0.3:
					use_item(ITEM_WATER)
			else:
				all1 = False
		else:
			all1 = False
		move(East)
	if not done_m and all1:
		d1a = True
		d1pa = True
	return mw3, done_m, d1a, d1pa
def e_4_sun_unr():
	tile_crop = get_entity_type()
	if tile_crop != ENTITY_CARROT:
		if tile_crop:
			harvest()
		plant(ENTITY_CARROT)
def e_4_sun_d0_u(d0a, chk_h):
	e = get_entity_type()
	if e != ENTITY_CARROT:
		iw = num_items(ITEM_WOOD)
		if e != ENTITY_TREE or iw >= 4:
			if e:
				harvest()
			if iw < 4:
				plant(ENTITY_TREE)
				return False
			elif not chk_h or num_items(ITEM_HAY) >= 4:
				e_4_pc(d0a)
				return True
		return False
	return True
def mz12_vcut(ord_l, cn, pd, root, q, mw, buy_g, need_sub):
	tot = len(ord_l)
	j0 = q // 2
	targ = j0 * tot // q
	if need_sub == 0 or need_sub == 12:
		bi = tot // 2
		s0 = 1
	else:
		bi = 1
		s0 = 2
	best = ord_l[bi][0]
	bc = cn[best]
	bv = abs(bc - targ)
	stp = tot
	if mw:
		stp = 4
	if bv:
		lo = targ - bv
		hi = targ + bv
		for oi0 in range(s0, tot, stp):
			if mw and (measure() in mw or buy_g and num_items(ITEM_GOLD) >= buy_g):
				return
			oi1 = oi0 + stp
			if oi1 > tot:
				oi1 = tot
			for oi in range(oi0, oi1):
				x, loc_px = ord_l[oi]
				cx = cn[x]
				if lo < cx < hi:
					best = x
					bi = oi
					bc = cx
					bv = abs(cx - targ)
					if bv:
						lo = targ - bv
						hi = targ + bv
					else:
						break
			if not bv:
				break
	bj = j0
	if q > 2 and bv * 10 > tot:
		q2 = 2 * q
		t2 = 2 * tot
		qm = q - 1
		bv2 = abs(q * bc - j0 * tot) * 32 + abs(2 * j0 - q) + 1
		c_min = (tot - bv2 // 32) // q
		for oi0 in range(1, tot, stp):
			if mw and (measure() in mw or buy_g and num_items(ITEM_GOLD) >= buy_g):
				return
			oi1 = oi0 + stp
			if oi1 > tot:
				oi1 = tot
			for oi in range(oi0, oi1):
				x, loc_px = ord_l[oi]
				c = cn[x]
				if c >= c_min:
					jc = (q2 * c + tot) // t2
					if jc < 1:
						jc = 1
					elif jc > qm:
						jc = qm
					v = abs(q * c - jc * tot) * 32 + abs(2 * jc - q)
					if v < bv2:
						bv2 = v
						best = x
						bi = oi
						bc = c
						bj = jc
						c_min = (tot - bv2 // 32) // q
	if mw and (measure() in mw or buy_g and num_items(ITEM_GOLD) >= buy_g):
		return
	ts = bc
	rest_ord = ord_l[:bi]
	if bi + ts == tot:
		sub_ord = ord_l[bi:]
		if need_sub:
			sub = {}
			for x, loc_px in sub_ord:
				sub[x] = True
	else:
		sub = {best: True}
		sub_ord = [ord_l[bi]]
		sa = sub_ord.append
		ra = rest_ord.append
		for oi0 in range(bi + 1, tot, stp):
			if mw and (measure() in mw or buy_g and num_items(ITEM_GOLD) >= buy_g):
				return
			oi1 = oi0 + stp
			if oi1 > tot:
				oi1 = tot
			for e in ord_l[oi0:oi1]:
				x, px = e
				if px in sub:
					sub[x] = True
					sa(e)
				else:
					ra(e)
	u0, u1, y = pd[best]
	while y != root:
		cn[y] -= ts
		u0, u1, y = pd[y]
	cn[root] -= ts
	if need_sub:
		return best, sub_ord, bj, root, rest_ord, sub
	return best, sub_ord, bj, root, rest_ord, q - bj
def e_4_d3_w(cur, home, oat, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, n, n1, nn_n):
	global MAZE_HAS_SHORTCUT_WALL
	if oat in own_t:
		return cur, oat, med_st
	if cur != home:
		if cur in paths:
			p0, rp, l0, _f = paths[cur]
			cur, wk, ow0 = mz_wh_ab(cur, own_s, prb, tm, rp, n, n1, nn_n)
			if wk:
				if not med_st:
					if can_med:
						med_st = 1
				pend_wk += wk
				MAZE_HAS_SHORTCUT_WALL = True
			return cur, ow0, med_st
	return cur, None, med_st
def e_4_d3_4(nc2):
	for s4 in (0, 1, 2, 3):
		if can_harvest():
			harvest()
			if nc2:
				if unlock(UNLOCK_CARROTS):
					nc2 = False
			plant(ENTITY_TREE)
		if get_water() < 0.45:
			use_item(ITEM_WATER)
		move(East)
		harvest()
		move(North)
	return nc2
def e_4_c3_d1w(nc2):
	for s4 in (0, 1, 2, 3):
		if can_harvest():
			harvest()
			if nc2:
				if unlock(UNLOCK_CARROTS):
					nc2 = False
			plant(ENTITY_TREE)
		if get_water() < 0.45:
			use_item(ITEM_WATER)
		move(North)
		if can_harvest():
			harvest()
			plant(ENTITY_CARROT)
		move(East)
	return nc2
def mz_greedy_step_dir(cx, cy, tx, ty):
	dx = tx - cx
	dy = ty - cy
	if dx > 0:
		d1 = East
	elif dx < 0:
		d1 = West
		dx = -dx
	else:
		d1 = None
	if dy > 0:
		d2 = North
	elif dy < 0:
		d2 = South
		dy = -dy
	else:
		d2 = None
	if dy > dx:
		if d2 != None:
			if can_move(d2):
				return d2
		if d1 != None:
			if can_move(d1):
				return d1
		return
	if d1 != None:
		if can_move(d1):
			return d1
	if d2 != None:
		if can_move(d2):
			return d2
	return
def mz_greedy_sprint(cur, cx, cy, c, tx, ty, t, cost, n, n1, nn_n, tm, prb, own_t, own_s, lim_h4):
	adj = MAZE_OPEN_NEIGHBORS
	known = MAZE_TILE_DEPTH
	pd = MAZE_PARENT_DIR
	step_d = mz_greedy_step_dir(cx, cy, tx, ty)
	if step_d == None:
		return cur, 0, None, None, False
	g0 = num_items(ITEM_GOLD)
	if g0 >= lim_h4:
		return cur, 0, None, None, False
	t1 = {t: 1}
	wk = None
	bk = None
	pref = None
	got = 0
	if cur not in adj:
		adj[cur] = []
	while True:
		k_i, off_d, rev_d = tm[step_d]
		nxt = cur + off_d
		move(step_d)
		ac = adj[cur]
		if nxt not in ac:
			ac.append(nxt)
			if nxt in adj:
				adj[nxt].append(cur)
			else:
				adj[nxt] = [cur]
			if wk == None:
				wk = [cur]
			else:
				wk.append(cur)
		if nxt not in known:
			if cur in known:
				known[nxt] = known[cur] + 1
				pd[nxt] = rev_d, step_d, cur
		bk = rev_d, cur, bk
		cur = nxt
		if cur == c:
			if num_items(ITEM_GOLD) == g0:
				if can_harvest():
					if use_item(ITEM_WEIRD_SUBSTANCE, cost):
						got += 1
						nt = measure()
						if nt in own_t:
							return cur, got, wk, nt, True
						if nt != None:
							ntx, nty = nt
							dx = ntx - tx
							if dx < 0:
								dx = -dx
							if dx <= 3:
								dy = nty - ty
								if dy < 0:
									dy = -dy
								if dx + dy <= 3:
									g0 = num_items(ITEM_GOLD)
									if g0 < lim_h4:
										nsd = mz_greedy_step_dir(tx, ty, ntx, nty)
										if nsd != None:
											t = nt
											cx = tx
											cy = ty
											tx = ntx
											ty = nty
											c = tx + ty * n
											t1 = {t: 1}
											step_d = nsd
											continue
						break
			nt = measure()
			if nt in own_t:
				return cur, got, wk, nt, True
			break
		if num_items(ITEM_GOLD) != g0:
			pref = measure()
			break
		t2 = measure()
		if t2 not in t1:
			pref = t2
			break
		if k_i == 0:
			cy += 1
		elif k_i == 1:
			cx += 1
		elif k_i == 2:
			cy -= 1
		else:
			cx -= 1
		step_d = mz_greedy_step_dir(cx, cy, tx, ty)
		if step_d == None:
			break
	if pref in own_t:
		return cur, got, wk, pref, True
	cur, wk2, ow0 = mz_wh_ab(cur, own_s, prb, tm, bk, n, n1, nn_n)
	if wk2:
		if wk == None:
			wk = wk2
		else:
			wk += wk2
	return cur, got, wk, ow0, True
def mz_gs_post(cur, cx, cy, nt, cost, per, g_now, last, tm, prb, own_t, own_s, pend_wk, med_st, can_med, lim_h4):
	global MAZE_HAS_SHORTCUT_WALL
	_ntx, _nty = nt
	if abs(_ntx - cx) + abs(_nty - cy) > 3:
		return cur, g_now, last, None, med_st
	cur, got, wk, pt, mv = mz_greedy_sprint(cur, cx, cy, _ntx + _nty * 16, _ntx, _nty, nt, cost, 16, 15, 240, tm, prb, own_t, own_s, lim_h4)
	if got:
		g_now += per * got
		last = -1
	if wk:
		if not med_st and can_med:
			med_st = 1
		pend_wk += wk
		MAZE_HAS_SHORTCUT_WALL = True
	return cur, g_now, last, pt, med_st
def e_4_pc(da):
	if not da:
		if get_ground_type() != GROUND_SOIL:
			till()
	plant(ENTITY_CARROT)
def mz12_step_vor8(mw, buy_g):
	global MAZE_VOR8
	global MAZE_VOR8_ST
	global MAZE_VOR8_TMP
	st = MAZE_VOR8_ST
	ord0 = MAZE_INIT_ORD
	pd = MAZE_PARENT_DIR
	if st == 0:
		if MAZE_VOR8_TMP == None:
			r0 = ord0[0][0]
			MAZE_VOR8_TMP = [r0, {r0: []}, 1]
		root0, s_adj, idx = MAZE_VOR8_TMP
		n0 = len(ord0)
		chk = 0
		while idx < n0:
			x, px = ord0[idx]
			s_adj[x] = [px]
			s_adj[px].append(x)
			idx += 1
			MAZE_VOR8_TMP[2] = idx
			if mw:
				if measure() in mw:
					return False
				if buy_g:
					if num_items(ITEM_GOLD) >= buy_g:
						return False

		cn = MAZE_BRANCH_SIZES
		_ip4, _istk = MAZE_INIT_P4
		MAZE_VOR8_TMP = [s_adj, cn, list(_istk), list(_ip4)]
		MAZE_VOR8_ST = 2
		st = 2
	if st == 2:
		s_adj, cn, stk, p4 = MAZE_VOR8_TMP
		while stk:
			r, ol, qq = stk[-1]
			if qq <= 1:
				stk.pop()
				p4.append((r, ol))
			else:
				res = mz12_vcut(ol, cn, pd, r, qq, mw, buy_g, 0)
				if res == None:
					return False
				stk.pop()
				b1, so, bj, r1, ro, rj = res
				stk.append((r1, ro, rj))
				stk.append((b1, so, bj))
		MAZE_VOR8_TMP = [s_adj, cn, p4, 0, [], {}, {}]
		MAZE_VOR8_ST = 3
		st = 3
	if st == 3:
		s_adj, cn, p4, pi, homes8, h2i, p4p = MAZE_VOR8_TMP
		while pi < len(p4):
			r4, ol4 = p4[pi]
			if len(ol4) < 2:
				pieces = [(r4, ol4)]
			else:
				res = mz12_vcut(ol4, cn, pd, r4, 2, mw, buy_g, 0)
				if res == None:
					return False
				b1, so, bj, r1, ro, rj = res
				pieces = [(b1, so), (r1, ro)]
			pi += 1
			MAZE_VOR8_TMP[3] = pi
			_pbs = []
			for pr, pol in pieces:
				idx = len(homes8)
				half = len(pol) // 2
				pb = pr
				for x, px in pol:
					if cn[x] > half:
						pb = x
				homes8.append(pb)
				h2i[pb] = idx
				_pbs.append(pb)
			if len(_pbs) == 2:
				p4p[r4] = _pbs[0], _pbs[1]
			if mw:
				if measure() in mw:
					return False
				if buy_g:
					if num_items(ITEM_GOLD) >= buy_g:
						return False
		vo8 = {}
		q = []
		for i in range(len(homes8)):
			h = homes8[i]
			vo8[h] = i
			q.append(h)
		MAZE_VOR8_TMP = [s_adj, homes8, h2i, p4p, vo8, q, 0]
		MAZE_VOR8_ST = 4
		st = 4
	if st == 4:
		s_adj, homes8, h2i, p4p, vo8, q, qi = MAZE_VOR8_TMP
		chk = 0
		while qi < len(q):
			x = q[qi]
			qi += 1
			ox = vo8[x]
			for y in s_adj[x]:
				if y not in vo8:
					vo8[y] = ox
					q.append(y)
			MAZE_VOR8_TMP[6] = qi
			if mw:
				if measure() in mw:
					return False
				if buy_g:
					if num_items(ITEM_GOLD) >= buy_g:
						return False

		o8 = []
		ot8 = []
		os8 = []
		for i in range(len(homes8)):
			o8.append({})
			ot8.append({})
			os8.append({None: -1})
		ia = -1
		ib = -1
		if MAZE_ROOT_TILE in p4p:
			_ha, _hb = p4p[MAZE_ROOT_TILE]
			ia = h2i[_ha]
			ib = h2i[_hb]
		MAZE_VOR8_TMP = [h2i, p4p, vo8, o8, ot8, os8, 0, ia, ib]
		MAZE_VOR8_ST = 5
		if mw and (measure() in mw or buy_g and num_items(ITEM_GOLD) >= buy_g):
			return False
		st = 5
	if st == 5:
		h2i, p4p, vo8, o8, ot8, os8, u, ia, ib = MAZE_VOR8_TMP
		xy12 = MIXED_GRID_ROUTE_CACHE[12]
		chk = 0
		while u < 144:
			oid = vo8[u]
			if oid == ia or oid == ib:
				kt = xy12[u]
				o8[oid][u] = True
				ot8[oid][kt] = u
				os8[oid][kt] = u
			u += 1
			chk += 1
			if chk >= 2:
				chk = 0
				MAZE_VOR8_TMP[6] = u
				if mw:
					if measure() in mw:
						return False
					if buy_g:
						if num_items(ITEM_GOLD) >= buy_g:
							return False
		MAZE_VOR8 = h2i, o8, ot8, os8, p4p
		MAZE_VOR8_TMP = None
		MAZE_VOR8_ST = 6
		return True
	return True
def e_4_c3_tail(rem):
	plant(ENTITY_TREE)
	for i in range(rem + 1):
		if i:
			if can_harvest():
				harvest()
				plant(ENTITY_TREE)
		move(North)
		if num_items(ITEM_WOOD) >= 4:
			if can_harvest():
				harvest()
				plant(ENTITY_CARROT)
			if get_water() < 0.3:
				use_item(ITEM_WATER)
		move(East)
def e_4_c3_t(d0a):
	if can_harvest():
		harvest()
		if num_unlocked(UNLOCK_CARROTS) < 2:
			unlock(UNLOCK_CARROTS)
		plant(ENTITY_TREE)
	elif not d0a:
		e_3_pt()
	if get_water() < 0.45:
		use_item(ITEM_WATER)
def e_4_sc(mv):
	if can_harvest():
		harvest()
		plant(ENTITY_CARROT)
	else:
		e_4_sun_unr()
	move(mv)
def e_4_sc540(mv):
	global EARLY_4X4_HAS_SUNFLOWERS
	if can_harvest():
		harvest()
		if num_items(ITEM_CARROT) >= 540:
			unlock(UNLOCK_SUNFLOWERS)
			EARLY_4X4_HAS_SUNFLOWERS = True
			return True
		plant(ENTITY_CARROT)
	else:
		e_4_sun_unr()
	move(mv)
	return False
def e_4_try_sun(lim):
	global EARLY_4X4_HAS_SUNFLOWERS
	if num_items(ITEM_CARROT) >= lim:
		unlock(UNLOCK_SUNFLOWERS)
		EARLY_4X4_HAS_SUNFLOWERS = True
		return True
	return False
def _run_4x4():
	global EARLY_4X4_HAS_SUNFLOWERS
	global EARLY_4X4_PM4_SOIL
	if num_unlocked(UNLOCK_SUNFLOWERS) == 0:
		gy4 = (), (North,), (North, North), (South,)
		d1a = True
		d1pa = True
		px = get_pos_x()
		py = get_pos_y()
		go_w = (py - px) % 4 == 1
		hd = (East, West)[go_w]
		k = (py - px) % 4
		dkc = (3, 1)[go_w]
		for vd, dkr, mv_c in ((North, 1, hd), (South, 3, hd), (North, 1, hd), (South, 3, None)):
			for mv_r in (vd, vd, vd, None):
				if not k:
					plant(ENTITY_TREE)
					if get_water() < 0.45:
						use_item(ITEM_WATER)
						if num_items(ITEM_WATER) >= 3:
							if get_water() < 0.45:
								use_item(ITEM_WATER)
				elif k == 1:
					if num_items(ITEM_HAY) >= 1 and num_items(ITEM_WOOD) >= 1:
						if get_ground_type() != GROUND_SOIL:
							till()
						if not plant(ENTITY_CARROT):
							d1a = False
							d1pa = False
					else:
						d1a = False
						d1pa = False
				elif k == 2:
					plant(ENTITY_BUSH)
				else:
					harvest()
				if mv_r:
					move(mv_r)
					k = (k + dkr) % 4
			if mv_c:
				move(mv_c)
				k = (k + dkc) % 4
		for d in gy4[(-k) % 4]:
			move(d)
		c3 = num_unlocked(UNLOCK_CARROTS) >= 3
		d0a = True
		d3c = True
		last_d3 = True
		lim_h = 10
		r4s = 0, 1, 2, 3
		while not c3 and not d1pa:
			if num_unlocked(UNLOCK_CARROTS) < 2 and num_items(ITEM_WOOD) >= 250:
				unlock(UNLOCK_CARROTS)
			if num_items(ITEM_HAY) < lim_h:
				lim_h = 220
				last_d3 = True
				e_4_d3_4(num_unlocked(UNLOCK_CARROTS) < 2)
			else:
				lim_h = 220
				last_d3 = False
				all1 = True
				for s4 in r4s:
					e_4_c3_t(True)
					move(North)
					if num_items(ITEM_HAY) >= 2 and num_items(ITEM_WOOD) >= 2:
						if can_harvest():
							harvest()
							e_4_pc(d1a)
						else:
							_e4 = get_entity_type()
							if _e4 != ENTITY_CARROT:
								if _e4:
									harvest()
								e_4_pc(d1a)
					else:
						all1 = False
					move(East)
				if all1:
					d1a = True
					d1pa = True
		nc3 = not c3
		nc2 = num_unlocked(UNLOCK_CARROTS) < 2
		while nc3:
			if nc2:
				if num_items(ITEM_WOOD) >= 250:
					if unlock(UNLOCK_CARROTS):
						nc2 = False
			ih = num_items(ITEM_HAY)
			if ih < 275:
				last_d3 = True
				iw = num_items(ITEM_WOOD)
				if iw < 850:
					if ih < 180:
						if iw < 500:
							nc2 = e_4_d3_4(nc2)
					nc2 = e_4_d3_4(nc2)
				else:
					for s4 in r4s:
						if can_harvest():
							harvest()
							if unlock(UNLOCK_CARROTS):
								nc3 = False
								plant(ENTITY_TREE)
								move(East)
								harvest()
								move(North)
								for iter_idx in range(3 - s4):
									if can_harvest():
										harvest()
										plant(ENTITY_TREE)
									move(East)
									harvest()
									move(North)
								break
							plant(ENTITY_TREE)
						move(East)
						harvest()
						move(North)
			else:
				last_d3 = False
				iw = num_items(ITEM_WOOD)
				if 10 <= iw < 850:
					nc2 = e_4_c3_d1w(nc2)
				elif iw < 10:
					for s4 in r4s:
						if can_harvest():
							harvest()
							if num_unlocked(UNLOCK_CARROTS) < 2:
								unlock(UNLOCK_CARROTS)
							plant(ENTITY_TREE)
						if get_water() < 0.45:
							use_item(ITEM_WATER)
						move(North)
						if num_items(ITEM_WOOD) >= 2:
							if can_harvest():
								harvest()
								plant(ENTITY_CARROT)
						move(East)
				else:
					for s4 in r4s:
						if can_harvest():
							harvest()
							if unlock(UNLOCK_CARROTS):
								nc3 = False
								e_4_c3_tail(3 - s4)
								break
							plant(ENTITY_TREE)
						move(North)
						if can_harvest():
							harvest()
							plant(ENTITY_CARROT)
						move(East)
		done_m = False
		EARLY_4X4_HAS_SUNFLOWERS = False
		_mw3 = num_unlocked(Unlocks.Watering) < 3
		while not done_m:
			if last_d3:
				hlim = 12
			else:
				hlim = 80
			ih = num_items(ITEM_HAY)
			if ih < hlim:
				last_d3 = True
				_mw3, done_m, d3c = e_4_m_hay(_mw3, d3c)
			else:
				last_d3 = False
				iw = num_items(ITEM_WOOD)
				if d1pa:
					if ih >= 20:
						if iw >= 20:
							ic = num_items(ITEM_CARROT)
							if ic < 440:
								wlo = 323.0 - ic * 0.45
								if _mw3:
									for s4 in r4s:
										if can_harvest():
											harvest()
											if _mw3:
												if unlock(Unlocks.Watering):
													_mw3 = False
											elif num_items(ITEM_WOOD) >= wlo:
												if num_items(ITEM_WOOD) >= 350.0 - num_items(ITEM_CARROT) * 0.45:
													done_m = True
													break
											plant(ENTITY_TREE)
										move(North)
										if can_harvest():
											harvest()
											plant(ENTITY_CARROT)
										if get_water() < 0.3:
											use_item(ITEM_WATER)
										move(East)
								else:
									for s4 in r4s:
										if can_harvest():
											harvest()
											if num_items(ITEM_WOOD) >= wlo:
												if num_items(ITEM_WOOD) >= 350.0 - num_items(ITEM_CARROT) * 0.45:
													done_m = True
													break
											plant(ENTITY_TREE)
										move(North)
										if can_harvest():
											harvest()
											plant(ENTITY_CARROT)
										if get_water() < 0.3:
											use_item(ITEM_WATER)
										move(East)
								continue
				_mw3, done_m, d1a, d1pa = e_4_m_fb(_mw3, d1a, d1pa)
		if not EARLY_4X4_HAS_SUNFLOWERS:
			d0a = False
			while not EARLY_4X4_HAS_SUNFLOWERS:
				if num_items(ITEM_HAY) < 32:
					all0 = True
					chk_s = num_items(ITEM_CARROT) >= 420
					iw_ok = num_items(ITEM_WOOD) >= 16
					h_ok = False
					for s4 in r4s:
						if can_harvest():
							harvest()
							if iw_ok or num_items(ITEM_WOOD) >= 4:
								if chk_s:
									if e_4_try_sun(540):
										break
								if h_ok or num_items(ITEM_HAY) >= 4:
									if not d0a:
										if get_ground_type() != GROUND_SOIL:
											till()
									plant(ENTITY_CARROT)
								else:
									all0 = False
							else:
								if chk_s:
									if e_4_try_sun(500):
										break
								plant(ENTITY_TREE)
								all0 = False
						else:
							if not e_4_sun_d0_u(d0a, True):
								all0 = False
						move(East)
						if d3c:
							harvest()
							h_ok = True
						else:
							e_4_d3_set()
						move(North)
					d3c = True
					if all0:
						if not EARLY_4X4_HAS_SUNFLOWERS:
							d0a = True
				else:
					if d0a:
						if d1a:
							if num_items(ITEM_WOOD) >= 36:
								for iter_idx in (0, 1):
									if num_items(ITEM_CARROT) < 460:
										e_4_sc(North)
										e_4_sc(East)
										e_4_sc(North)
										e_4_sc(East)
									else:
										for s4 in (0, 1):
											if e_4_sc540(North):
												break
											if e_4_sc540(East):
												break
										if EARLY_4X4_HAS_SUNFLOWERS:
											break
								continue
					all0 = True
					all1 = True
					chk_s = num_items(ITEM_CARROT) >= 340
					iw_ok = num_items(ITEM_WOOD) >= 32
					for s4 in r4s:
						if can_harvest():
							harvest()
							if iw_ok or num_items(ITEM_WOOD) >= 4:
								if chk_s:
									if e_4_try_sun(540):
										break
								e_4_pc(d0a)
							else:
								if chk_s:
									if e_4_try_sun(500):
										break
								plant(ENTITY_TREE)
								all0 = False
						else:
							if not e_4_sun_d0_u(d0a, False):
								all0 = False
						move(North)
						if can_harvest():
							harvest()
							if iw_ok or num_items(ITEM_WOOD) >= 4:
								if chk_s:
									if e_4_try_sun(540):
										break
								e_4_pc(d1a)
							else:
								if chk_s:
									if e_4_try_sun(500):
										break
								all1 = False
						else:
							if not e_4_sun_d0_u(d1a, False):
								all1 = False
						move(East)
					if not EARLY_4X4_HAS_SUNFLOWERS:
						if all0:
							d0a = True
						if all1:
							d1a = True
			EARLY_4X4_PM4_SOIL = d0a and d1a
		else:
			EARLY_4X4_PM4_SOIL = False
	if num_unlocked(UNLOCK_SUNFLOWERS) > 0:
		if num_unlocked(UNLOCK_EXPAND) < 4:
			if num_items(ITEM_POWER) < MINI_POWER_LOW_THRESHOLD:
				power_mini()
if num_unlocked(UNLOCK_EXPAND) == 3:
	if not num_unlocked(UNLOCK_SUNFLOWERS) or num_items(ITEM_POWER) < MINI_POWER_LOW_THRESHOLD:
		_run_4x4()
def mz_1d_up(nu, pt, c):
	u0, u1, u2, u3, u4, u5, rp0, u7, ac0 = pt[nu]
	rn = None, North, North, nu, nu, rp0, rp0, 0, ac0
	dp2 = {nu: rn}
	q = rn, ac0, None
	d1 = 1
	while q:
		nq = None
		while q:
			xn, ax, q = q
			u0, u1, u2, u3, xc, u5, u6, u7, u8 = xn
			for rd, fd, y, px, py, ay in ax:
				if y not in dp2:
					yn = xn, rd, fd, xc, y, px, py, d1, ay
					dp2[y] = yn
					nq = yn, ay, nq
		q = nq
		d1 += 1
	return dp2, dp2[c]
def lacking(target_unlock):
	unlock_cost = get_cost(target_unlock)
	for cost_item in unlock_cost:
		if num_items(cost_item) < unlock_cost[cost_item]:
			return cost_item
	return
def buy(target_unlock):
	return unlock(target_unlock)
def go_n(tx, ty, n):
	for d in FAST_MOVE_X_STEPS[n][tx - get_pos_x()]:
		move(d)
	for d in FAST_MOVE_Y_STEPS[n][ty - get_pos_y()]:
		move(d)
UNLOCK_LEVEL_MULTIPLIERS = 1, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024
STEPS_EAST_3 = East, East, East
STEPS_WEST_2 = West, West
STEPS_NORTH_3 = North, North, North
STEPS_SOUTH_2 = South, South
FAST_MOVE_X_STEPS = {1: ((),), 3: ((), STEPS_EAST_1, STEPS_WEST_1), 4: ((), STEPS_EAST_1, STEPS_EAST_2, STEPS_WEST_1), 6: ((), STEPS_EAST_1, STEPS_EAST_2, STEPS_EAST_3, STEPS_WEST_2, STEPS_WEST_1)}
FAST_MOVE_Y_STEPS = {1: ((),), 3: ((), STEPS_NORTH_1, STEPS_SOUTH_1), 4: ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_SOUTH_1), 6: ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1)}
def drones():
	return min(max_drones(), get_world_size())
def spawn_node(start_drone_index, end_drone_index, total_drones, task_bundle):
	# drone lo runs job for drones lo..hi-1: it hands the upper half of its range to a new drone,
	# again and again, so the drones are spawned in a tree (log2(d) spawns before any drone works)
	child_drones = []
	while end_drone_index - start_drone_index > 1:
		split_index = (start_drone_index + end_drone_index + 1) // 2
		child_drone = spawn_drone(spawn_node, split_index, end_drone_index, total_drones, task_bundle)
		if not child_drone:
			break
		child_drones.append(child_drone)
		end_drone_index = split_index
	worker_func, first_arg, second_arg = task_bundle
	results = [worker_func(start_drone_index, total_drones, first_arg, second_arg)]
	wait_index = len(child_drones) - 1
	while wait_index >= 0:
		results += wait_for(child_drones[wait_index])
		wait_index -= 1
	return results

def my_cols(drone_index, total_drones):
	farm_width = get_world_size()
	return range(drone_index * farm_width // total_drones, (drone_index + 1) * farm_width // total_drones)
CURRENT_ITEM_GOALS = None
COMPANION_REQUESTS = False
PENDING_WOOD_RESERVE = 0
PENDING_CARROT_RESERVE = 0
def set_yld():
	polyculture_mult = 1
	if COMPANION_REQUESTS:
		polyculture_mult = 3 * 2 ** num_unlocked(UNLOCK_POLYCULTURE)
		if num_unlocked(Unlocks.Fertilizer) == 1 and num_unlocked(UNLOCK_TREES) >= 5:
			buy(Unlocks.Fertilizer)
	base_wood_yield = UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_TREES)] * polyculture_mult
	CROP_HARVEST_YIELDS[ENTITY_TREE] = 5 * base_wood_yield
	CROP_HARVEST_YIELDS[ENTITY_BUSH] = base_wood_yield
	CROP_HARVEST_YIELDS[ENTITY_CARROT] = UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_CARROTS)] * polyculture_mult
	CROP_HARVEST_YIELDS[ENTITY_GRASS] = 0
SAVED_DRONE_LAPS = None
MIN_POWER_BEFORE_REFILL = 10
MIXED_CROP_MIN_WATER = 0.25
CROP_HARVEST_YIELDS = {}
ACTIVE_UNLOCK_PLAN = None
MIXED_ALL_CARROT_TILES_TILLED = False
MIXED_JOB_LAP1 = False
MIXED_JOB_ALL_CARROT = True
MIXED_JOB_HAS_WATER = False
MIXED_JOB_WATER_FLAG = False
LS_MZ = None
MIXED_CARROT_TILE_TILLED_FLAGS = None
def e_mj_c(move_dir):
	if can_harvest():
		harvest()
		plant(ENTITY_CARROT)
	else:
		plant(ENTITY_CARROT)
	move(move_dir)
def e_mj_c_pl0():
	if MIXED_JOB_LAP1:
		till()
	elif not MIXED_ALL_CARROT_TILES_TILLED:
		if get_ground_type() != GROUND_SOIL:
			till()
	plant(ENTITY_CARROT)
	if get_water() < 0.01:
		use_item(ITEM_WATER)
def e_mj_pl():
	if MIXED_JOB_HAS_WATER:
		e_mj_c_pl0()
		return True
	if num_items(ITEM_HAY) < CARROT_SEED_HAY_COST:
		return False
	if not MIXED_JOB_WATER_FLAG:
		if num_items(ITEM_WOOD) < CARROT_SEED_WOOD_COST:
			return False
	e_mj_c_pl0()
	return True
def e_mj_l1c(mv):
	global MIXED_JOB_ALL_CARROT
	if can_harvest():
		harvest()
		if MIXED_JOB_HAS_WATER:
			e_mj_c_pl0()
		elif num_items(ITEM_HAY) < CARROT_SEED_HAY_COST:
			MIXED_JOB_ALL_CARROT = False
		elif MIXED_JOB_WATER_FLAG:
			e_mj_c_pl0()
		elif num_items(ITEM_WOOD) >= CARROT_SEED_WOOD_COST:
			e_mj_c_pl0()
		else:
			MIXED_JOB_ALL_CARROT = False
	elif not e_mj_c_unr(MIXED_JOB_HAS_WATER):
		MIXED_JOB_ALL_CARROT = False
	move(mv)
def e_mj_c_unr(hw_ok):
	e = get_entity_type()
	if e == ENTITY_CARROT:
		return True
	if not e or e == ENTITY_GRASS:
		if hw_ok or num_items(ITEM_HAY) >= CARROT_SEED_HAY_COST and num_items(ITEM_WOOD) >= CARROT_SEED_WOOD_COST:
			if e:
				harvest()
			if not MIXED_ALL_CARROT_TILES_TILLED and get_ground_type() != GROUND_SOIL:
				till()
			plant(ENTITY_CARROT)
			return True
	return False

def e_mj_t_nw(mv):
	global MIXED_CARROT_TILE_TILLED_FLAGS
	if MIXED_CARROT_TILE_TILLED_FLAGS:
		if num_items(ITEM_WOOD) >= 400:
			move(mv)
			return
	if can_harvest():
		harvest()
		if not MIXED_CARROT_TILE_TILLED_FLAGS:
			if num_items(ITEM_WOOD) >= 500:
				if unlock(Unlocks.Fertilizer):
					MIXED_CARROT_TILE_TILLED_FLAGS = True
		plant(ENTITY_TREE)
	else:
		plant(ENTITY_TREE)
	move(mv)

def e_mj_g(move_dir):
	if can_harvest():
		harvest()
	move(move_dir)
def e_mj_q0_nw():
	e_mj_t_nw(North)
	e_mj_c(North)
	e_mj_t_nw(North)
	e_mj_c(East)
	e_mj_t_nw(South)
	e_mj_c(South)
def e_mj_q1():
	e_mj_t_nw(South)
	e_mj_c(East)
	e_mj_t_nw(North)
	e_mj_c(North)
	e_mj_g(North)
	e_mj_c(East)
def e_mj_f1():
	e_mj_t_nw(South)
	e_mj_c(South)
	e_mj_g(South)
	e_mj_c(East)
	e_mj_t_nw(North)
	e_mj_c(North)
	e_mj_g(North)
	e_mj_c(East)
	e_mj_g(South)
	e_mj_c(South)
	e_mj_g(South)
	e_mj_c(East)
def mixed_job(i, d, need, flags):
	global PENDING_WOOD_RESERVE
	global PENDING_CARROT_RESERVE
	global CURRENT_ITEM_GOALS
	global COMPANION_REQUESTS
	CURRENT_ITEM_GOALS = need
	COMPANION_REQUESTS = num_unlocked(UNLOCK_POLYCULTURE) > 0
	n = get_world_size()
	w = n
	PENDING_WOOD_RESERVE = 0
	PENDING_CARROT_RESERVE = 0
	lp = len(CURRENT_ITEM_GOALS) > 2
	goal = CURRENT_ITEM_GOALS[0]
	if lp:
		goal = CURRENT_ITEM_GOALS[2]
	need_vars()
	if COMPANION_REQUESTS:
		if d >= 8 or d == 4 and n == 8 and lp and len(goal) == 1 and ITEM_CARROT in goal:
			return mixed_blk(i, d, n, w, lp, goal)
	if COMPANION_REQUESTS or d > 1:
		cl = my_cols(i, d)
		m = len(cl)
		if d < 2:
			lp = False
		set_yld()
		k = 0
		pi = -1
		if lp:
			if len(flags) > 2:
				f2 = flags[2]
				if f2 and len(f2) == d and f2[i][1] == COMPANION_REQUESTS:
					k = f2[i][0]
			if len(flags) > 3:
				pi = flags[3]
		return mixed_ham(cl, m, n, k, lp, goal, COMPANION_REQUESTS, pi, i, d)
	if n == 6:
		if w == 6:
			if GOAL_CARROT_NOW == 500:
				global MIXED_ALL_CARROT_TILES_TILLED
				global MIXED_JOB_LAP1
				global MIXED_JOB_ALL_CARROT
				global MIXED_JOB_HAS_WATER
				global MIXED_JOB_WATER_FLAG
				go_n(0, 0, 6)
				wk = ((0,1,North,1),(1,0,North,2),(0,1,North,3),(1,0,East,4),(0,1,South,5),(1,0,South,6),(0,1,South,7),(1,0,East,8),(0,1,North,9),(1,0,North,10),(0,0,North,11),(1,0,East,12),(0,1,South,13),(1,0,South,14),(0,0,South,15),(1,0,East,16),(0,1,North,17),(1,0,North,18),(0,0,North,19),(1,0,East,20),(0,0,South,21),(1,0,South,22),(0,0,South,23),(1,0,East,24))
				global MIXED_CARROT_TILE_TILLED_FLAGS
				f1d = num_unlocked(Unlocks.Fertilizer) >= 1
				MIXED_CARROT_TILE_TILLED_FLAGS = f1d
				MIXED_ALL_CARROT_TILES_TILLED = False
				MIXED_JOB_LAP1 = not POWER_MINI_6X6_DONE
				s4d = False
				rem = wk
				fl5_12 = CARROT_SEED_HAY_COST * 12
				fl4_12 = CARROT_SEED_WOOD_COST * 12
				while not s4d:
					if not f1d:
						if MIXED_CARROT_TILE_TILLED_FLAGS:
							f1d = True
						elif num_items(ITEM_WOOD) >= 500:
							if unlock(Unlocks.Fertilizer):
								f1d = True
								MIXED_CARROT_TILE_TILLED_FLAGS = True
					MIXED_JOB_WATER_FLAG = num_items(ITEM_WOOD) >= fl4_12
					MIXED_JOB_HAS_WATER = MIXED_JOB_WATER_FLAG and num_items(ITEM_HAY) >= fl5_12
					ic = num_items(ITEM_CARROT)
					swk = wk
					if MIXED_ALL_CARROT_TILES_TILLED:
						if MIXED_JOB_HAS_WATER:
							if ic < 360:
								e_mj_q0_nw()
								if num_items(ITEM_CARROT) < 360:
									e_mj_q1()
									if num_items(ITEM_CARROT) < 360:
										e_mj_f1()
										continue
									swk = wk[12:]
								else:
									swk = wk[6:]
								ic = 420
					if ic < 260:
						MIXED_JOB_ALL_CARROT = True
						e_mj_t_nw(North)
						e_mj_l1c(North)
						e_mj_t_nw(North)
						e_mj_l1c(East)
						e_mj_t_nw(South)
						e_mj_l1c(South)
						e_mj_t_nw(South)
						e_mj_l1c(East)
						e_mj_t_nw(North)
						e_mj_l1c(North)
						e_mj_g(North)
						e_mj_l1c(East)
						e_mj_t_nw(South)
						e_mj_l1c(South)
						e_mj_g(South)
						e_mj_l1c(East)
						e_mj_t_nw(North)
						e_mj_l1c(North)
						e_mj_g(North)
						e_mj_l1c(East)
						e_mj_g(South)
						e_mj_l1c(South)
						e_mj_g(South)
						e_mj_l1c(East)
						MIXED_JOB_LAP1 = False
						if MIXED_JOB_ALL_CARROT:
							MIXED_ALL_CARROT_TILES_TILLED = True
					else:
						fp = MIXED_ALL_CARROT_TILES_TILLED and MIXED_JOB_HAS_WATER
						all_c = True
						for is_c, is_t, mv, nx in swk:
							if is_c:
								if can_harvest():
									harvest()
									if unlock(Unlocks.Speed):
										s4d = True
										if f1d or num_unlocked(Unlocks.Fertilizer) >= 1 or unlock(Unlocks.Fertilizer):
											f1d = True
											break
										move(mv)
										rem = wk[nx:]
										break
									if fp:
										plant(ENTITY_CARROT)
									elif not e_mj_pl():
										all_c = False
								elif not e_mj_c_unr(MIXED_JOB_HAS_WATER):
									all_c = False
								move(mv)
							elif is_t:
								e_mj_t_nw(mv)
							elif f1d and num_items(ITEM_CARROT) >= 360 and num_items(ITEM_HAY) >= 48:
								if get_entity_type() != ENTITY_TREE:
									if can_harvest():
										harvest()
									plant(ENTITY_TREE)
									if get_water() < 0.01 and num_items(ITEM_WATER):
										use_item(ITEM_WATER)
								move(mv)
							else:
								e_mj_g(mv)
						MIXED_JOB_LAP1 = False
						if not s4d:
							if all_c:
								MIXED_ALL_CARROT_TILES_TILLED = True
				while not f1d:
					for is_c, is_t, mv, nx in rem:
						if is_t:
							e_mj_t_nw(mv)
							if MIXED_CARROT_TILE_TILLED_FLAGS:
								f1d = True
								break
						else:
							e_mj_g(mv)
					rem = wk
				return 0
	if n != 6:
		# Expand 4 is still short of wood or carrots after the 4x4 sunflower round: grow only the
		# missing trees and carrots, well watered (trees on every other cell, so no two touch),
		# and buy the moment a harvest makes it affordable
		nc = max(0, (53 - num_items(ITEM_CARROT)) // 4)
		nt = (119 + 4 * nc - num_items(ITEM_WOOD)) // 20
		for step in range(48):
			e = get_entity_type()
			if e == ENTITY_TREE or e == ENTITY_CARROT:
				if can_harvest():
					harvest()
					if unlock(UNLOCK_EXPAND):
						return 0
			else:
				c = None
				if step % 2:
					if nc > 0:
						nc -= 1
						c = ENTITY_CARROT
				elif nt > 0:
					nt -= 1
					c = ENTITY_TREE
				if c:
					if e:
						harvest()
					plant(c)
					for iter_idx in (0, 1, 2):
						if get_water() < 0.75:
							use_item(ITEM_WATER)
			move((North, East)[step % 2])
	cl = my_cols(0, 1)
	set_yld()
	return mixed_ham(cl, len(cl), n, 0, False, goal, False, -1, 0, 1)
LOOP_RANGE_9 = 1, 1, 1, 1, 1, 1, 1, 1, 1, 0
LOOP_RANGE_10 = 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
MIXED_8X8_BLOCK_CACHE = {}
MIXED_12X12_STRIP_CACHE = {}
MIXED_GRID_ROUTE_CACHE = {}
def mh_init_g(n, c0, m, gk):
	mv_all = []
	for y in range(n - 1):
		mv_all.append(North)
	mv_all.append(East)
	m1 = m - 1
	m2 = m - 2
	for r in range(n - 1, -1, -1):
		_ev = (n - 1 - r) % 2 == 0
		_d = (West, East)[_ev]
		for _ in range(m2):
			mv_all.append(_d)
		mv_all.append((West, South)[_ev or r > 0])
	rot = c0 % 2
	if rot:
		mv_all = mv_all[1:] + mv_all[:1]
	segs = []
	starts = []
	for kk in range(m):
		t0 = kk * n
		q0 = t0 + rot
		if q0 < n:
			starts.append((c0, q0))
		else:
			qn = q0 - n
			ri = qn // m1
			ci = qn - ri * m1
			starts.append((c0 + (m1 - ci, 1 + ci)[ri % 2 == 0], n - 1 - ri))
		seg = []
		for qi in range(t0, t0 + n, 2):
			seg.append((mv_all[qi], mv_all[qi + 1]))
		segs.append(seg)
	MIXED_GRID_ROUTE_CACHE[gk] = segs, starts, None
REROLL_TWO_TRIES_TUPLE = 1, 0
def mh_wat(water_target):
	if get_water() < water_target:
		if num_items(ITEM_WATER):
			use_item(ITEM_WATER)
def mh_upd(lp, gn, has_pi, g0, pf_v, n, fm, wc_off):
	hy_chk = False
	if COMPANION_REQUESTS:
		if GOAL_WOOD_NOW >= 100000:
			if not GOAL_CARROT_NOW:
				hy_chk = True
	chk1 = False
	chk1_c = False
	if lp:
		if not has_pi:
			if gn == 1:
				chk1 = True
				chk1_c = g0 == ITEM_CARROT
	wc_c = 0.28
	if g0 == ITEM_WOOD:
		wc_c = 0.15
	pk8_ok = False
	if pf_v > 100:
		if n == 8:
			if num_unlocked(UNLOCK_PUMPKINS) == 2:
				pk8_ok = True
	tw_iw = 10
	if fm:
		if num_unlocked(Unlocks.Watering) < 6:
			tw_iw = 2
	i1 = 0.0
	if GOAL_HAY_LOOKAHEAD:
		i1 = 1.0 / GOAL_HAY_LOOKAHEAD
	i01 = 0.0
	if GOAL_HAY_NOW:
		i01 = 1.0 / GOAL_HAY_NOW + i1
	i3 = 0.0
	if GOAL_WOOD_LOOKAHEAD:
		i3 = 1.0 / GOAL_WOOD_LOOKAHEAD
	i23 = 0.0
	if GOAL_WOOD_NOW:
		i23 = 1.0 / GOAL_WOOD_NOW + i3
	i7 = 0.0
	if GOAL_CARROT_LOOKAHEAD:
		i7 = 1.0 / GOAL_CARROT_LOOKAHEAD
	i67 = 0.0
	if GOAL_CARROT_NOW:
		i67 = 1.0 / GOAL_CARROT_NOW + i7
	h_lim = GOAL_HAY_NOW
	if HAY_EARLY_STOP_LIMIT:
		if HAY_EARLY_STOP_LIMIT < h_lim:
			h_lim = HAY_EARLY_STOP_LIMIT
	w_cut_lim = 999999999
	if fm:
		if WOOD_EARLY_STOP_LIMIT:
			w_cut_lim = WOOD_EARLY_STOP_LIMIT + wc_off
	nv6_pos = GOAL_CARROT_NOW > 0
	w1_t = (0.02, MIXED_CROP_MIN_WATER)[num_unlocked(UNLOCK_CARROTS) < 6]
	fm_m = 0
	if fm:
		if nv6_pos and not GOAL_HAY_NOW and not GOAL_WOOD_NOW:
			fm_m = 1
		elif GOAL_WOOD_NOW and not GOAL_HAY_NOW and not nv6_pos and not GOAL_HAY_LOOKAHEAD:
			fm_m = 2
	elif not GOAL_HAY_NOW:
		if GOAL_WOOD_NOW and not nv6_pos:
			if GOAL_HAY_LOOKAHEAD:
				fm_m = 2
			else:
				fm_m = 1
	return hy_chk, chk1, chk1_c, wc_c, pk8_ok, w1_t, NEEDS_ANY_HAY or NEEDS_ANY_CARROTS or hy_chk, tw_iw, i1, i01, i3, i23, i7, i67, h_lim, w_cut_lim, nv6_pos, fm_m
def mh_done(gn, g0, v0, g1, v1, goal):
	if gn == 1:
		return num_items(g0) >= v0
	for it in goal:
		if num_items(it) < goal[it]:
			return False
	return True
def mh_goal(uc):
	gn = 0
	g0 = None
	v0 = 0
	g1 = None
	v1 = 0
	for it in uc:
		if not gn:
			g0 = it
			v0 = uc[it]
		elif gn == 1:
			g1 = it
			v1 = uc[it]
		gn += 1
	return gn, g0, v0, g1, v1
def mixed_ham(cl, m, n, k, lp, goal, fm, pi, di=0, dd=1):
	global PENDING_WOOD_RESERVE
	global PENDING_CARROT_RESERVE
	ks_full = None
	use_blk = fm and dd == 4 and n == 8
	if use_blk:
		if di not in MIXED_8X8_BLOCK_CACHE:
			mh_init_8(di)
		segs, starts, loc, loc_o, bx0, by0, ks_full = MIXED_8X8_BLOCK_CACHE[di]
		m = 2
		if k >= 2:
			k = 0
	elif fm and m == 3 and n == 12:
		c0 = cl[0]
		if c0 not in MIXED_12X12_STRIP_CACHE:
			mh_init_12(c0)
		segs, starts, loc, ks_full = MIXED_12X12_STRIP_CACHE[c0]
	else:
		c0 = cl[0]
		gk = n, c0, m, fm
		if gk not in MIXED_GRID_ROUTE_CACHE:
			mh_init_g(n, c0, m, gk)
		segs, starts, loc = MIXED_GRID_ROUTE_CACHE[gk]
	wc_off = 0
	if fm:
		m4 = m == 4 or use_blk
		if use_blk:
			wt = list(NONE_17_TILE_TEMPLATE)
			req = list(ZERO_17_TILE_TEMPLATE)
			reqc = list(NONE_17_TILE_TEMPLATE)
			det = list(FALSE_17_TILE_TEMPLATE)
		else:
			wc_off = (1 - di) * 6000
			wt = list(NONE_37_TILE_TEMPLATE)
			req = list(ZERO_37_TILE_TEMPLATE)
			reqc = list(NONE_37_TILE_TEMPLATE)
	y_car = CROP_HARVEST_YIELDS[ENTITY_CARROT]
	y_tree = CROP_HARVEST_YIELDS[ENTITY_TREE]
	y_bush = CROP_HARVEST_YIELDS[ENTITY_BUSH]
	u0 = None
	u0_lvl = 0
	gn = 0
	g0 = None
	v0 = 0
	g1 = None
	v1 = 0
	pf_v = 0
	len_pp = len(ACTIVE_UNLOCK_PLAN)
	if pi >= 0:
		while pi < len_pp and num_unlocked(ACTIVE_UNLOCK_PLAN[pi][0]) >= ACTIVE_UNLOCK_PLAN[pi][1]:
			pi += 1
		if pi < len_pp:
			u0, u0_lvl = ACTIVE_UNLOCK_PLAN[pi]
			gn, g0, v0, g1, v1 = mh_goal(get_cost(u0))
	else:
		gn, g0, v0, g1, v1 = mh_goal(goal)
		if gn == 1 and g0 == ITEM_CARROT and lp:
			pf_v = v0
	has_pi = lp and pi >= 0
	if n == 8 and dd == 2 and not fm and u0 == UNLOCK_TREES:
		c0 = cl[0]
		loc_x = get_pos_x()
		y0 = 3
		if not c0:
			y0 = 7
		go_n(loc_x, y0, n)
		par = (loc_x + y0) % 2 == 0
		for fc in (0, 1, 2):
			for loc_s in (1, 1, 1, 1, 1, 1, 1, 0):
				e = get_entity_type()
				if e:
					if can_harvest():
						harvest()
						if num_items(g0) >= v0:
							return 0, COMPANION_REQUESTS
					elif e != ENTITY_GRASS:
						harvest()
				if par:
					plant(ENTITY_TREE)
				else:
					plant(ENTITY_BUSH)
				if loc_s:
					move(East)
					par = not par
			move(North)
			par = not par
		if not c0:
			for loc_s in (1, 1, 1, 1, 1, 1, 1, 1):
				e = get_entity_type()
				if e == ENTITY_GRASS:
					if can_harvest():
						harvest()
						if num_items(g0) >= v0:
							return 0, COMPANION_REQUESTS
				else:
					if e:
						harvest()
						if num_items(g0) >= v0:
							return 0, COMPANION_REQUESTS
					if get_ground_type() == GROUND_SOIL:
						till()
				move(East)
		while num_items(g0) < v0:
			harvest()
			move(East)
		return 0, COMPANION_REQUESTS
	go_n(starts[k][0], starts[k][1], n)
	gx = FAST_MOVE_X_STEPS[n]
	gy = FAST_MOVE_Y_STEPS[n]
	s5 = n == 6 and num_unlocked(Unlocks.Speed) == 4
	if ks_full == None:
		ks_full = []
		for qi in range(m):
			ks_full.append((qi, (qi + 1) % m, segs[qi]))
	ks = ks_full
	if k:
		ks = ks_full[k:]
	hy_chk, chk1, chk1_c, wc_c, pk8_ok, w1_t, need_h, tw_iw, i1, i01, i3, i23, i7, i67, h_lim, w_cut_lim, nv6_pos, fm_m = mh_upd(lp, gn, has_pi, g0, pf_v, n, fm, wc_off)
	while True:
		trig = False
		did_b = False
		if fm:
			pk_c = 1
			pk_lap = 0
			is12_4 = n == 12 and dd == 4
			cs_cc = ENTITY_CARROT, ENTITY_CARROT
			cs_tc = ENTITY_TREE, ENTITY_CARROT
			cs_tg = ENTITY_TREE, ENTITY_GRASS
			while True:
				did_b = False
				for k, nk, seg_k in ks:
					_fh = False
					if fm_m == 1:
						if num_items(ITEM_CARROT) + PENDING_CARROT_RESERVE < GOAL_CARROT_NOW:
							if num_items(ITEM_HAY) >= CARROT_SEED_HAY_COST_X15:
								if num_items(ITEM_WOOD) >= CARROT_SEED_WOOD_COST_X15:
									ce = ENTITY_CARROT
									co = ENTITY_CARROT
									cs = cs_cc
									co_g = False
									ce_t = False
									cw_ok = True
									_fh = True
					elif fm_m:
						wood = num_items(ITEM_WOOD)
						if wood < w_cut_lim:
							if wood + PENDING_WOOD_RESERVE < GOAL_WOOD_NOW:
								ce = ENTITY_TREE
								ce_t = True
								cw_ok = False
								co = ENTITY_GRASS
								cs = cs_tg
								co_g = True
								if NEEDS_ANY_CARROTS:
									if wood >= CARROT_SEED_WOOD_COST:
										hay = num_items(ITEM_HAY)
										if hay >= CARROT_SEED_HAY_COST:
											if not hy_chk or hay >= 3000:
												if num_items(ITEM_CARROT) + PENDING_CARROT_RESERVE < GOAL_CARROT_LOOKAHEAD:
													co = ENTITY_CARROT
													cs = cs_tc
													co_g = False
								_fh = True
					if not _fh:
						ce = ENTITY_GRASS
						co = ENTITY_GRASS
						hay = 0
						if need_h:
							hay = num_items(ITEM_HAY)
						wood = num_items(ITEM_WOOD)
						sd = 0
						if nv6_pos:
							chv = num_items(ITEM_CARROT) + PENDING_CARROT_RESERVE
							if GOAL_CARROT_NOW > chv:
								sd = (GOAL_CARROT_NOW - chv) // 16
						bs = 0
						if sd:
							c0 = GOAL_HAY_NOW
							l0 = GOAL_HAY_LOOKAHEAD
							if HAY_EARLY_STOP_LIMIT:
								if hay >= HAY_EARLY_STOP_LIMIT:
									c0 = 0
							if hay < CARROT_SEED_HAY_COST_X15:
								if sd < CARROT_SEED_HAY_COST_X25:
									c0 += sd
								else:
									c0 += CARROT_SEED_HAY_COST_X25
							else:
								l0 += sd
							if c0 > hay:
								bs = 11 - hay / c0
							if l0 > hay:
								bs += (l0 - hay) / l0
							so = bs
							hv = wood + PENDING_WOOD_RESERVE
							c0 = GOAL_WOOD_NOW
							l0 = GOAL_WOOD_LOOKAHEAD
							if WOOD_EARLY_STOP_LIMIT:
								if wood >= WOOD_EARLY_STOP_LIMIT:
									c0 = 0
							if wood < CARROT_SEED_WOOD_COST_X15:
								if sd < CARROT_SEED_WOOD_COST_X25:
									c0 += sd
								else:
									c0 += CARROT_SEED_WOOD_COST_X25
							else:
								l0 += sd
							s = 0
							if c0 > hv:
								s = 11 - hv / c0
							if l0 > hv:
								s += (l0 - hv) / l0
							if s > bs:
								bs = s
								ce = ENTITY_TREE
						else:
							if hay < h_lim:
								bs = 12 - hay * i01
							elif hay < GOAL_HAY_LOOKAHEAD:
								bs = 1 - hay * i1
							so = bs
							hv = wood + PENDING_WOOD_RESERVE
							if hv < GOAL_WOOD_NOW:
								if wood < w_cut_lim:
									s = 12 - hv * i23
								elif hv < GOAL_WOOD_LOOKAHEAD:
									s = 1 - hv * i3
								else:
									s = 0
								if s > bs:
									bs = s
									ce = ENTITY_TREE
							elif hv < GOAL_WOOD_LOOKAHEAD:
								s = 1 - hv * i3
								if s > bs:
									bs = s
									ce = ENTITY_TREE
						if NEEDS_ANY_CARROTS:
							if wood >= CARROT_SEED_WOOD_COST:
								if hay >= CARROT_SEED_HAY_COST:
									s = 0
									if nv6_pos:
										if GOAL_CARROT_NOW > chv:
											s = 12 - chv * i67
										elif GOAL_CARROT_LOOKAHEAD > chv:
											s = 1 - chv * i7
									else:
										chv = num_items(ITEM_CARROT) + PENDING_CARROT_RESERVE
										if GOAL_CARROT_LOOKAHEAD > chv:
											s = 1 - chv * i7
									if s > bs:
										ce = ENTITY_CARROT
									if s > so:
										co = ENTITY_CARROT
						if hy_chk:
							if hay < 3000:
								co = ENTITY_GRASS
						cs = ce, co
						co_g = co == ENTITY_GRASS
						ce_t = ce == ENTITY_TREE
						cw_ok = nv6_pos or not ce_t
					if use_blk:
						gr_q = False
						if NEEDS_ANY_HAY:
							gr_q = ce == ENTITY_GRASS
						if gr_q and u0 == UNLOCK_TREES:
							_T = ENTITY_TREE
							_B = ENTITY_BUSH
							t5m = ((_T, None, _T, None, _T, _B, _T, _B), (_B, _T, None, _T, _B, _T, _B, _T), (_T, _B, _T, _B, _T, None, _T, None), (_B, _T, _B, _T, _B, _T, None, _T))
							t5m = t5m + t5m
							dm = {"N": North, "S": South, "E": East, "W": West}
							loc_m3 = ((East, East), (West, North), (West, South))
							gset = (12, 14, 16)
							if bx0:
								gset = (6, 8, 10)
							elif not k:
								loc_m3 = loc_m3[1:] + loc_m3[:1]
							bs = ("NNNESENESSS", "EWNWSWNSSES", "EEEWNWWNNES", "SESWWWNNNES")[(bx0 > 0) * 2 + k]
							move(dm[bs[0]])
							for bi in range(1, 10, 2):
								e = get_entity_type()
								if e != _B:
									if e and e != ENTITY_GRASS:
										harvest()
									plant(_B)
								move(dm[bs[bi]])
								move(dm[bs[bi + 1]])
							for d0, d1 in loc_m3:
								e = get_entity_type()
								if e and e != ENTITY_GRASS:
									harvest()
								if get_ground_type() == GROUND_SOIL:
									till()
								mh_g10(t5m)
								move(d0)
								move(d1)
							while num_unlocked(UNLOCK_TREES) < 5 or num_items(ITEM_HAY) < 600:
								for d0, d1 in loc_m3:
									while not can_harvest():
										if num_unlocked(UNLOCK_TREES) >= 5 and num_items(ITEM_HAY) >= 600:
											break
									if num_unlocked(UNLOCK_TREES) >= 5 and num_items(ITEM_HAY) >= 600:
										break
									harvest()
									if num_unlocked(UNLOCK_TREES) < 5 and num_items(ITEM_HAY) >= v0:
										buy(UNLOCK_TREES)
									if num_unlocked(UNLOCK_TREES) >= 5 and num_items(ITEM_HAY) >= 600:
										break
									mh_g10(t5m)
									move(d0)
									move(d1)
							for si in range(2, 17, 2):
								wt[si] = None
							off_k = 8 * k
							for si in range(1, 16, 2):
								rs = req[si]
								if rs:
									rc_ = reqc[si]
									if (rs - 1 - off_k) % 16 < (si - 1 - off_k) % 16:
										if not wt[rs] or wt[rs] == rc_:
											wt[rs] = rc_
											continue
									elif rc_ == (_B, ENTITY_GRASS)[rs in gset]:
										continue
									det[si] = True
									req[si] = 0
							sx, sy = starts[k]
							go_n(sx, sy, 8)
							nk = k
							did_b = True
						if not did_b:
							car_q_all = ce == ENTITY_CARROT or co == ENTITY_CARROT
							car_wat = cw_ok and car_q_all
							ub_tc = False
							ub_cc = False
							if co == ENTITY_CARROT:
								if ce_t:
									ub_tc = True
								elif ce == ENTITY_CARROT:
									ub_cc = True
							for idx, ix, iy, mv, pr in seg_k:
								wc = wt[idx]
								if can_harvest():
									if det[idx]:
										det[idx] = False
										cmp = get_companion()
										if cmp:
											cc, (cx, cy) = cmp
											dx = cx - ix
											dy = cy - iy
											if dx:
												for d in gx[dx]:
													move(d)
											if dy:
												for d in gy[dy]:
													move(d)
											e2 = get_entity_type()
											if e2 != cc:
												if cc != ENTITY_TREE or not (cx + cy) % 2:
													if e2:
														if e2 != ENTITY_GRASS:
															harvest()
													if cc == ENTITY_GRASS:
														if get_ground_type() == GROUND_SOIL:
															plant(ENTITY_GRASS)
													elif cc == ENTITY_CARROT:
														if num_items(ITEM_WOOD) >= CARROT_SEED_WOOD_COST:
															if num_items(ITEM_HAY) >= CARROT_SEED_HAY_COST:
																if get_ground_type() != GROUND_SOIL:
																	till()
																plant(ENTITY_CARROT)
													else:
														plant(cc)
											if dx:
												for d in gx[-dx]:
													move(d)
											if dy:
												for d in gy[-dy]:
													move(d)
									harvest()
									if pf_v:
										if num_items(ITEM_CARROT) >= pf_v:
											return k, COMPANION_REQUESTS
								else:
									e = get_entity_type()
									if e:
										if e != ENTITY_GRASS:
											if not wc:
												mh_kp(idx, req, reqc, wt)
												move(mv)
												continue
											if wc == e:
												wt[idx] = None
												mh_kp(idx, req, reqc, wt)
												move(mv)
												continue
											if e == ce:
												mh_kp(idx, req, reqc, wt)
												move(mv)
												continue
										harvest()
										if pf_v:
											if num_items(ITEM_CARROT) >= pf_v:
												return k, COMPANION_REQUESTS
									if det[idx]:
										det[idx] = False
								if wc:
									wt[idx] = None
									mh_ub_wc(wc, idx, car_q_all, car_wat, ce_t, co_g, tw_iw, y_car, y_tree, y_bush, loc, loc_o, cs, ce, co, wt, req, reqc, det)
								elif ub_tc:
									if pr:
										mh_ub_car(idx, True, car_wat, True, y_car, loc, cs, wt, req, reqc, det)
									else:
										mh_ub_tr(idx, True, tw_iw, y_tree, loc_o, ce, co, wt, req, reqc, det)
								elif ub_cc:
									mh_ub_car(idx, True, car_wat, False, y_car, loc, cs, wt, req, reqc, det)
								elif pr:
									if get_ground_type() == GROUND_SOIL:
										if co_g:
											till()
										else:
											plant(ENTITY_GRASS)
									req[idx] = 0
								elif ce_t:
									mh_ub_tr(idx, True, tw_iw, y_tree, loc_o, ce, co, wt, req, reqc, det)
								else:
									mh_ub_wc(ce, idx, True, car_wat, False, co_g, tw_iw, y_car, y_tree, y_bush, loc, loc_o, cs, ce, co, wt, req, reqc, det)
								move(mv)
					else:
						do_pk12 = False
						if is12_4:
							if pk_c:
								if pf_v >= 1000:
									do_pk12 = True
								elif u0 == UNLOCK_PUMPKINS:
									if u0_lvl == 5:
										if num_items(ITEM_CARROT) >= 58750:
											do_pk12 = True
						if do_pk12:
							pf_v_m = pf_v - 1500
							if not k:
								pk_lap = 0
							for idx, mv, pr in seg_k:
								wc = wt[idx]
								e = get_entity_type()
								if e == ENTITY_PUMPKIN:
									move(mv)
									continue
								if e == ENTITY_CARROT:
									pk_lap += 1
									if not can_harvest():
										move(mv)
										continue
									harvest()
									if plant(ENTITY_PUMPKIN):
										if get_water() < PUMPKIN_MIN_WATER_LEVEL:
											if num_items(ITEM_WATER):
												use_item(ITEM_WATER)
									if pf_v:
										if num_items(ITEM_CARROT) >= pf_v:
											return k, COMPANION_REQUESTS
									move(mv)
									continue
								if e != ENTITY_DEAD_PUMPKIN:
									if wc:
										if not pf_v or num_items(ITEM_CARROT) < pf_v_m:
											if e != wc:
												if e:
													if e != ENTITY_GRASS:
														harvest()
												if wc == ENTITY_GRASS:
													if get_ground_type() == GROUND_SOIL:
														plant(ENTITY_GRASS)
												else:
													if wc == ENTITY_CARROT:
														if get_ground_type() != GROUND_SOIL:
															till()
													plant(wc)
											wt[idx] = None
											move(mv)
											continue
									if e:
										if e != ENTITY_GRASS:
											harvest()
									if get_ground_type() != GROUND_SOIL:
										till()
								if plant(ENTITY_PUMPKIN):
									if get_water() < PUMPKIN_MIN_WATER_LEVEL:
										if num_items(ITEM_WATER):
											use_item(ITEM_WATER)
								move(mv)
							if not pk_lap:
								if not nk:
									pk_c = 0
									if pf_v:
										if num_items(ITEM_CARROT) >= 1800:
											global PK_HOLD_UNTIL
											PK_HOLD_UNTIL = 1
											return nk, COMPANION_REQUESTS
						else:
							if not nk:
								if not pf_v:
									pk_c = 1
							if not pf_v and ce == ENTITY_CARROT and co == ENTITY_CARROT:
								for idx, mv, pr in seg_k:
									wc = wt[idx]
									if can_harvest():
										harvest()
									else:
										e = get_entity_type()
										if e:
											if e != ENTITY_GRASS:
												if not wc:
													mh_kp(idx, req, reqc, wt)
													move(mv)
													continue
												if wc == e:
													wt[idx] = None
													mh_kp(idx, req, reqc, wt)
													move(mv)
													continue
											harvest()
									if wc:
										wt[idx] = None
										_free_slot_5(wc, idx, False, False, True, w1_t, y_tree, y_car, y_bush, loc, cs, wt, req, reqc)
									else:
										if get_ground_type() != GROUND_SOIL:
											till()
										if plant(ENTITY_CARROT):
											PENDING_CARROT_RESERVE += y_car
											cc, (cx, cy) = get_companion()
											li, pc = loc[cx][cy]
											if li:
												wci = wt[li]
												if wci:
													if wci != cc:
														req[idx] = 0
														move(mv)
														continue
												wt[li] = cc
												req[idx] = li
												reqc[idx] = cc
												if get_water() < w1_t:
													if num_items(ITEM_WATER):
														use_item(ITEM_WATER)
											else:
												req[idx] = 0
										else:
											req[idx] = 0
									move(mv)
							elif not pf_v and ce_t and co == ENTITY_CARROT:
								for idx, mv, pr in seg_k:
									wc = wt[idx]
									if can_harvest():
										harvest()
									else:
										e = get_entity_type()
										if e:
											if e != ENTITY_GRASS:
												if not wc:
													mh_kp(idx, req, reqc, wt)
													move(mv)
													continue
												if wc == e:
													wt[idx] = None
													mh_kp(idx, req, reqc, wt)
													move(mv)
													continue
												if e == ENTITY_TREE:
													mh_kp(idx, req, reqc, wt)
													move(mv)
													continue
											harvest()
									if wc:
										wt[idx] = None
										_free_slot_5(wc, idx, True, False, cw_ok, w1_t, y_tree, y_car, y_bush, loc, cs, wt, req, reqc)
									elif pr:
										mh_12_car(idx, True, cw_ok, w1_t, y_car, loc, wt, req, reqc)
									else:
										req[idx] = 0
										if plant(ENTITY_TREE):
											PENDING_WOOD_RESERVE += y_tree
											mh_12_tr(idx, w1_t, loc, cs, wt, req, reqc)
									move(mv)
							else:
								tr_q = ce_t or m4
								for idx, mv, pr in seg_k:
									wc = wt[idx]
									if can_harvest():
										harvest()
										if pf_v:
											if num_items(ITEM_CARROT) >= pf_v:
												return k, COMPANION_REQUESTS
									else:
										e = get_entity_type()
										if e:
											if e != ENTITY_GRASS:
												if not wc:
													mh_kp(idx, req, reqc, wt)
													move(mv)
													continue
												if wc == e:
													wt[idx] = None
													mh_kp(idx, req, reqc, wt)
													move(mv)
													continue
												if ce_t and e == ENTITY_TREE:
													mh_kp(idx, req, reqc, wt)
													move(mv)
													continue
											harvest()
											if pf_v:
												if num_items(ITEM_CARROT) >= pf_v:
													return k, COMPANION_REQUESTS
									if wc:
										wt[idx] = None
										c = wc
									else:
										c = cs[pr]
									_free_slot_5(c, idx, tr_q, co_g, cw_ok, w1_t, y_tree, y_car, y_bush, loc, cs, wt, req, reqc)
									move(mv)
					if has_pi:
						if num_items(g0) >= v0:
							if gn == 1 or gn == 2 and num_items(g1) >= v1 or gn > 2 and lacking(u0) == None or num_unlocked(u0) >= u0_lvl:
								trig = True
								break
						elif num_unlocked(u0) >= u0_lvl:
							trig = True
							break
					elif lp:
						if mh_done(gn, g0, v0, g1, v1, goal):
							return nk, COMPANION_REQUESTS
					if did_b:
						break
				if trig:
					break
				if did_b and nk:
					ks = ks_full[nk:]
				elif lp:
					ks = ks_full
					if num_items(ITEM_POWER) < MIN_POWER_BEFORE_REFILL:
						return 0, COMPANION_REQUESTS
					PENDING_WOOD_RESERVE = 0
					PENDING_CARROT_RESERVE = 0
				else:
					return 0, COMPANION_REQUESTS
		else:
			pk_c = 1
			pk_lap = 0
			odd_soil = False
			odd_ns = 1
			all_pl = False
			all_ns = 1
			cg_pl = False
			cg_ns = 1
			while True:
				for k, nk, seg_k in ks:
					ce_c = False
					co_c = False
					if chk1_c:
						if pk_c:
							if pk8_ok:
								if num_items(ITEM_CARROT) >= 390:
									if num_items(ITEM_POWER) >= 180:
										odd_soil = False
										odd_ns = 1
										all_pl = False
										all_ns = 1
										cg_pl = False
										cg_ns = 1
										if not k:
											pk_lap = 0
										for mv0, mv1 in seg_k:
											e = get_entity_type()
											if e == ENTITY_CARROT:
												pk_lap += 1
												if can_harvest():
													harvest()
													plant(ENTITY_PUMPKIN)
											elif e != ENTITY_PUMPKIN:
												if e != ENTITY_DEAD_PUMPKIN:
													if e and e != ENTITY_GRASS:
														harvest()
													if get_ground_type() != GROUND_SOIL:
														till()
												plant(ENTITY_PUMPKIN)
											move(mv0)
											e = get_entity_type()
											if e == ENTITY_CARROT:
												pk_lap += 1
												if can_harvest():
													harvest()
													plant(ENTITY_PUMPKIN)
											elif e != ENTITY_PUMPKIN:
												if e != ENTITY_DEAD_PUMPKIN:
													if e and e != ENTITY_GRASS:
														harvest()
													if get_ground_type() != GROUND_SOIL:
														till()
												plant(ENTITY_PUMPKIN)
											move(mv1)
										if not pk_lap and not nk:
											pk_c = 0
											if num_items(ITEM_CARROT) >= 460:
												global PK_HOLD_UNTIL
												PK_HOLD_UNTIL = 1
												return nk, COMPANION_REQUESTS
										if num_items(ITEM_CARROT) >= pf_v:
											return nk, COMPANION_REQUESTS
										continue
						if not nk:
							pk_c = 1
						if num_items(ITEM_WOOD) >= CARROT_SEED_WOOD_COST:
							if num_items(ITEM_HAY) >= CARROT_SEED_HAY_COST:
								ce_c = True
					elif fm_m:
						wood = num_items(ITEM_WOOD)
						if wood + PENDING_WOOD_RESERVE < GOAL_WOOD_NOW:
							if NEEDS_ANY_CARROTS:
								if wood >= CARROT_SEED_WOOD_COST:
									hay = num_items(ITEM_HAY)
									if hay >= CARROT_SEED_HAY_COST:
										chv = num_items(ITEM_CARROT) + PENDING_CARROT_RESERVE
										if GOAL_CARROT_LOOKAHEAD > chv:
											if fm_m == 1:
												co_c = True
											elif GOAL_HAY_LOOKAHEAD > hay:
												if 1 - chv * i7 > 1 - hay * i1:
													co_c = True
											else:
												co_c = True
						else:
							bs = 0
							hay = 0
							if NEEDS_ANY_HAY:
								hay = num_items(ITEM_HAY)
								if GOAL_HAY_LOOKAHEAD > hay:
									bs = 1 - hay * i1
							elif NEEDS_ANY_CARROTS:
								hay = num_items(ITEM_HAY)
							so = bs
							hv = wood + PENDING_WOOD_RESERVE
							if GOAL_WOOD_LOOKAHEAD > hv:
								s = 1 - hv * i3
								if s > bs:
									bs = s
							if NEEDS_ANY_CARROTS:
								if wood >= CARROT_SEED_WOOD_COST:
									if hay >= CARROT_SEED_HAY_COST:
										chv = num_items(ITEM_CARROT) + PENDING_CARROT_RESERVE
										if GOAL_CARROT_LOOKAHEAD > chv:
											s = 1 - chv * i7
											if s > bs:
												ce_c = True
											elif s > so:
												co_c = True
					else:
						bs = 0
						if NEEDS_ANY_HAY:
							hay = num_items(ITEM_HAY)
							if GOAL_HAY_NOW > hay:
								bs = 12 - hay * i01
							elif GOAL_HAY_LOOKAHEAD > hay:
								bs = 1 - hay * i1
						elif NEEDS_ANY_CARROTS:
							hay = num_items(ITEM_HAY)
						so = bs
						if NEEDS_ANY_WOOD:
							wood = num_items(ITEM_WOOD)
							hv = wood + PENDING_WOOD_RESERVE
							if GOAL_WOOD_NOW > hv:
								if nv6_pos:
									s = 12 - hv * i23
									if s > bs:
										bs = s
								else:
									bs = 12
							elif GOAL_WOOD_LOOKAHEAD > hv:
								s = 1 - hv * i3
								if s > bs:
									bs = s
						elif NEEDS_ANY_CARROTS:
							wood = num_items(ITEM_WOOD)
						if NEEDS_ANY_CARROTS:
							if wood >= CARROT_SEED_WOOD_COST:
								if hay >= CARROT_SEED_HAY_COST:
									chv = num_items(ITEM_CARROT) + PENDING_CARROT_RESERVE
									if GOAL_CARROT_NOW > chv:
										s = 12 - chv * i67
										if s > bs:
											ce_c = True
										elif s > so:
											co_c = True
									elif GOAL_CARROT_LOOKAHEAD > chv:
										if bs < 1:
											s = 1 - chv * i7
											if s > bs:
												ce_c = True
											elif s > so:
												co_c = True
										elif not so:
											co_c = True
										elif so < 1:
											if 1 - chv * i7 > so:
												co_c = True
					if not co_c:
						odd_soil = False
						odd_ns = 1
						all_pl = False
						all_ns = 1
						if not ce_c:
							cg_pl = False
							cg_ns = 1
							for mv0, mv1 in seg_k:
								if can_harvest():
									if chk1:
										e = get_entity_type()
										harvest()
										if e != ENTITY_GRASS:
											if num_items(g0) >= v0:
												return k, COMPANION_REQUESTS
									else:
										harvest()
									if plant(ENTITY_TREE):
										PENDING_WOOD_RESERVE += y_tree
										mh_wat(0.3)
								else:
									e = get_entity_type()
									if e != ENTITY_TREE:
										if not e or e == ENTITY_GRASS:
											if plant(ENTITY_TREE):
												PENDING_WOOD_RESERVE += y_tree
												mh_wat(0.3)
								move(mv0)
								e = get_entity_type()
								if e == ENTITY_GRASS:
									if can_harvest():
										harvest()
								elif e:
									if can_harvest():
										harvest()
										if chk1:
											if num_items(g0) >= v0:
												return k, COMPANION_REQUESTS
										if get_ground_type() == GROUND_SOIL:
											till()
								elif get_ground_type() == GROUND_SOIL:
									till()
								move(mv1)
						elif cg_pl:
							for mv0, mv1 in seg_k:
								if can_harvest():
									harvest()
									if chk1:
										if num_items(g0) >= v0:
											return k, COMPANION_REQUESTS
									if plant(ENTITY_CARROT):
										PENDING_CARROT_RESERVE += y_car
										mh_wat(wc_c)
									else:
										cg_pl = False
										cg_ns = 1
								move(mv0)
								if can_harvest():
									harvest()
								move(mv1)
						else:
							if not k:
								cg_ns = 0
							for mv0, mv1 in seg_k:
								if can_harvest():
									if chk1:
										e = get_entity_type()
										harvest()
										if e != ENTITY_GRASS:
											if num_items(g0) >= v0:
												return k, COMPANION_REQUESTS
									else:
										harvest()
									if get_ground_type() != GROUND_SOIL:
										till()
									if plant(ENTITY_CARROT):
										PENDING_CARROT_RESERVE += y_car
										mh_wat(wc_c)
									else:
										cg_ns = 1
								else:
									e = get_entity_type()
									if e != ENTITY_CARROT:
										if not e or e == ENTITY_GRASS:
											if get_ground_type() != GROUND_SOIL:
												till()
											if plant(ENTITY_CARROT):
												PENDING_CARROT_RESERVE += y_car
												mh_wat(wc_c)
											else:
												cg_ns = 1
										else:
											cg_ns = 1
								move(mv0)
								e = get_entity_type()
								if e == ENTITY_GRASS:
									if can_harvest():
										harvest()
								elif e:
									cg_ns = 1
									if can_harvest():
										harvest()
										if chk1:
											if num_items(g0) >= v0:
												return k, COMPANION_REQUESTS
										if get_ground_type() == GROUND_SOIL:
											till()
								else:
									cg_ns = 1
									if get_ground_type() == GROUND_SOIL:
										till()
								move(mv1)
							if not nk:
								if not cg_ns:
									cg_pl = True
					else:
						cg_pl = False
						cg_ns = 1
						if all_pl:
							for mv0, mv1 in seg_k:
								if can_harvest():
									harvest()
									if chk1:
										if num_items(g0) >= v0:
											return k, COMPANION_REQUESTS
									if plant(ENTITY_TREE):
										PENDING_WOOD_RESERVE += y_tree
										mh_wat(0.3)
									else:
										all_pl = False
										all_ns = 1
								move(mv0)
								if can_harvest():
									harvest()
									if chk1:
										if num_items(g0) >= v0:
											return k, COMPANION_REQUESTS
									if plant(ENTITY_CARROT):
										PENDING_CARROT_RESERVE += y_car
										mh_wat(wc_c)
									else:
										all_pl = False
										all_ns = 1
								move(mv1)
						else:
							if not k:
								odd_ns = 0
								all_ns = 0
							for mv0, mv1 in seg_k:
								if can_harvest():
									if chk1:
										e = get_entity_type()
										harvest()
										if e != ENTITY_GRASS:
											if num_items(g0) >= v0:
												return k, COMPANION_REQUESTS
									else:
										harvest()
									if plant(ENTITY_TREE):
										PENDING_WOOD_RESERVE += y_tree
										mh_wat(0.3)
									else:
										all_ns = 1
								else:
									e = get_entity_type()
									if e != ENTITY_TREE:
										if not e or e == ENTITY_GRASS:
											if plant(ENTITY_TREE):
												PENDING_WOOD_RESERVE += y_tree
												mh_wat(0.3)
											else:
												all_ns = 1
										else:
											all_ns = 1
								move(mv0)
								if can_harvest():
									if chk1:
										e = get_entity_type()
										harvest()
										if e != ENTITY_GRASS:
											if num_items(g0) >= v0:
												return k, COMPANION_REQUESTS
									else:
										harvest()
									if not odd_soil:
										if get_ground_type() != GROUND_SOIL:
											till()
									if plant(ENTITY_CARROT):
										PENDING_CARROT_RESERVE += y_car
										mh_wat(wc_c)
									else:
										all_ns = 1
								else:
									e = get_entity_type()
									if e != ENTITY_CARROT:
										if not e or e == ENTITY_GRASS:
											if not odd_soil:
												if get_ground_type() != GROUND_SOIL:
													till()
											if plant(ENTITY_CARROT):
												PENDING_CARROT_RESERVE += y_car
												mh_wat(wc_c)
											else:
												all_ns = 1
										else:
											odd_ns = 1
											all_ns = 1
								move(mv1)
							if not nk:
								if not odd_ns:
									odd_soil = True
								if not all_ns:
									all_pl = True
					if has_pi:
						if s5:
							if num_items(ITEM_CARROT) >= 1000:
								unlock(Unlocks.Speed)
								s5 = False
						if num_items(g0) >= v0:
							if gn == 1 or gn == 2 and num_items(g1) >= v1 or gn > 2 and lacking(u0) == None or num_unlocked(u0) >= u0_lvl:
								trig = True
								break
						elif num_unlocked(u0) >= u0_lvl:
							trig = True
							break
					elif lp:
						if mh_done(gn, g0, v0, g1, v1, goal):
							return nk, COMPANION_REQUESTS
				if trig:
					break
				if lp:
					ks = ks_full
					if num_items(ITEM_POWER) < MIN_POWER_BEFORE_REFILL:
						return 0, COMPANION_REQUESTS
					PENDING_WOOD_RESERVE = 0
					PENDING_CARROT_RESERVE = 0
				else:
					return 0, COMPANION_REQUESTS
		adv = False
		while pi < len_pp:
			u0, u0_lvl = ACTIVE_UNLOCK_PLAN[pi]
			if num_unlocked(u0) >= u0_lvl:
				pi += 1
				adv = True
				continue
			if unlock(u0):
				pi += 1
				adv = True
				continue
			break
		if adv:
			if pi >= len_pp or get_world_size() != n:
				return nk, COMPANION_REQUESTS
			it0 = lacking(ACTIVE_UNLOCK_PLAN[pi][0])
			pk_u = num_unlocked(UNLOCK_PUMPKINS)
			if it0 == ITEM_PUMPKIN and (pk_u in (1, 2, 4) or pk_u == 5 and m == 3):
				pk_amt = get_cost(ACTIVE_UNLOCK_PLAN[pi][0])[ITEM_PUMPKIN]
				if not num_unlocked(UNLOCK_CACTUS) and pk_u >= 5:
					pk_amt += 20000
				per_pk = n * n * min(n, 6) * UNLOCK_LEVEL_MULTIPLIERS[pk_u]
				r_pk = (pk_amt - num_items(ITEM_PUMPKIN) + per_pk - 1) // per_pk
				if r_pk >= 2:
					pf_c = r_pk * n * n * get_cost(ENTITY_PUMPKIN)[ITEM_CARROT] * PUMPKIN_CARROT_MULTIPLIER // 1 + 16
					if n == 8 and pk_u == 2:
						pf_c = 500
					elif n == 12 and pk_u == 5:
						pf_c = 4400
				else:
					pf_c = n * n * 2 * UNLOCK_LEVEL_MULTIPLIERS[pk_u]
				if num_items(ITEM_CARROT) < pf_c:
					pi, has_pi, gn, g0, v0, pf_v = -1, False, 1, ITEM_CARROT, pf_c, pf_c
					goal = {ITEM_CARROT: pf_c}
					_pf2 = {ITEM_CARROT: pf_c * 2}
					global CURRENT_ITEM_GOALS
					CURRENT_ITEM_GOALS = _pf2, _pf2, goal
					need_vars()
					PENDING_WOOD_RESERVE = 0
					PENDING_CARROT_RESERVE = 0
					hy_chk, chk1, chk1_c, wc_c, pk8_ok, w1_t, need_h, tw_iw, i1, i01, i3, i23, i7, i67, h_lim, w_cut_lim, nv6_pos, fm_m = mh_upd(lp, gn, has_pi, g0, pf_v, n, fm, wc_off)
				else:
					return nk, COMPANION_REQUESTS
			elif it0 not in MIXED_FARM_ITEM_SET:
				return nk, COMPANION_REQUESTS
			if has_pi:
				CURRENT_ITEM_GOALS = set_need(ACTIVE_UNLOCK_PLAN, pi)
				goal = CURRENT_ITEM_GOALS[2]
				need_vars()
				set_yld()
				y_car = CROP_HARVEST_YIELDS[ENTITY_CARROT]
				y_tree = CROP_HARVEST_YIELDS[ENTITY_TREE]
				y_bush = CROP_HARVEST_YIELDS[ENTITY_BUSH]
				PENDING_WOOD_RESERVE = 0
				PENDING_CARROT_RESERVE = 0
				u0, u0_lvl = ACTIVE_UNLOCK_PLAN[pi]
				gn, g0, v0, g1, v1 = mh_goal(get_cost(u0))
				hy_chk, chk1, chk1_c, wc_c, pk8_ok, w1_t, need_h, tw_iw, i1, i01, i3, i23, i7, i67, h_lim, w_cut_lim, nv6_pos, fm_m = mh_upd(lp, gn, has_pi, g0, pf_v, n, fm, wc_off)
		if nk:
			ks = ks_full[nk:]
		elif did_b:
			ks = ks_full
		elif lp:
			ks = ks_full
			if num_items(ITEM_POWER) < MIN_POWER_BEFORE_REFILL:
				return 0, COMPANION_REQUESTS
			PENDING_WOOD_RESERVE = 0
			PENDING_CARROT_RESERVE = 0
		else:
			return 0, COMPANION_REQUESTS
def need_vars():
	global GOAL_HAY_NOW
	global GOAL_HAY_LOOKAHEAD
	global GOAL_WOOD_NOW
	global GOAL_WOOD_LOOKAHEAD
	global GOAL_CARROT_NOW
	global GOAL_CARROT_LOOKAHEAD
	global CARROT_SEED_WOOD_COST
	global CARROT_SEED_HAY_COST
	global CARROT_SEED_WOOD_COST_X15
	global CARROT_SEED_WOOD_COST_X25
	global CARROT_SEED_HAY_COST_X15
	global CARROT_SEED_HAY_COST_X25
	global NEEDS_ANY_HAY
	global NEEDS_ANY_WOOD
	global NEEDS_ANY_CARROTS
	global HAY_EARLY_STOP_LIMIT
	global WOOD_EARLY_STOP_LIMIT
	current_needs = CURRENT_ITEM_GOALS[0]
	lookahead_needs = CURRENT_ITEM_GOALS[1]
	GOAL_HAY_NOW = 0
	if ITEM_HAY in current_needs:
		GOAL_HAY_NOW = current_needs[ITEM_HAY]
	GOAL_HAY_LOOKAHEAD = 0
	if ITEM_HAY in lookahead_needs:
		GOAL_HAY_LOOKAHEAD = lookahead_needs[ITEM_HAY]
	GOAL_WOOD_NOW = 0
	if ITEM_WOOD in current_needs:
		GOAL_WOOD_NOW = current_needs[ITEM_WOOD]
	GOAL_WOOD_LOOKAHEAD = 0
	if ITEM_WOOD in lookahead_needs:
		GOAL_WOOD_LOOKAHEAD = lookahead_needs[ITEM_WOOD]
	GOAL_CARROT_NOW = 0
	if ITEM_CARROT in current_needs:
		GOAL_CARROT_NOW = current_needs[ITEM_CARROT]
	GOAL_CARROT_LOOKAHEAD = 0
	if ITEM_CARROT in lookahead_needs:
		GOAL_CARROT_LOOKAHEAD = lookahead_needs[ITEM_CARROT]
	carrot_seed_cost = get_cost(ENTITY_CARROT)
	CARROT_SEED_WOOD_COST = carrot_seed_cost[ITEM_WOOD]
	CARROT_SEED_HAY_COST = carrot_seed_cost[ITEM_HAY]
	CARROT_SEED_WOOD_COST_X15 = CARROT_SEED_WOOD_COST * 15
	CARROT_SEED_WOOD_COST_X25 = CARROT_SEED_WOOD_COST * 25
	CARROT_SEED_HAY_COST_X15 = CARROT_SEED_HAY_COST * 15
	CARROT_SEED_HAY_COST_X25 = CARROT_SEED_HAY_COST * 25
	NEEDS_ANY_HAY = GOAL_HAY_NOW or GOAL_HAY_LOOKAHEAD
	NEEDS_ANY_WOOD = GOAL_WOOD_NOW or GOAL_WOOD_LOOKAHEAD
	NEEDS_ANY_CARROTS = GOAL_CARROT_NOW or GOAL_CARROT_LOOKAHEAD
	HAY_EARLY_STOP_LIMIT = 0
	if GOAL_HAY_NOW >= 15000:
		HAY_EARLY_STOP_LIMIT = GOAL_HAY_NOW - 2000
	WOOD_EARLY_STOP_LIMIT = 0
	if GOAL_WOOD_NOW >= 50000:
		if GOAL_WOOD_NOW >= 100000:
			WOOD_EARLY_STOP_LIMIT = GOAL_WOOD_NOW - 26000
		elif GOAL_WOOD_LOOKAHEAD == GOAL_WOOD_NOW:
			WOOD_EARLY_STOP_LIMIT = GOAL_WOOD_NOW - 8000
MAZE_INIT_ORD = None
MAZE_VOR8 = None
MAZE_VOR8_ST = 0
def mz_ph1d(current_tile, treasure_tile, unopened_walls, pt, pm):
	reached_treasure = False
	opened_dirs = []
	u0, u1, u2, u3, u4, u5, u6, u7, current_passages = pt[current_tile]
	for wall_dir in unopened_walls:
		if can_move(wall_dir):
			opposite_dir, tile_offset = pm[wall_dir]
			neighbor_tile = current_tile + tile_offset
			u0, u1, u2, u3, u4, u5, neighbor_walls, u7, neighbor_passages = pt[neighbor_tile]
			current_passages.append((opposite_dir, wall_dir, neighbor_tile, unopened_walls, neighbor_walls, neighbor_passages))
			neighbor_passages.append((wall_dir, opposite_dir, current_tile, neighbor_walls, unopened_walls, current_passages))
			opened_dirs.append(wall_dir)
			if opposite_dir in neighbor_walls:
				neighbor_walls.remove(opposite_dir)
			if neighbor_tile == treasure_tile:
				reached_treasure = True
				treasure_dir = wall_dir
	for wall_dir in opened_dirs:
		unopened_walls.remove(wall_dir)
	if reached_treasure:
		move(treasure_dir)
		return mz_1d_up(current_tile, pt, treasure_tile)
	dp2, ec2 = mz_1d_up(current_tile, pt, treasure_tile)
	eb = ec2
	u0, u1, u2, u3, u4, u5, u6, dc2, u8 = ec2
	down = None
	for iter_idx in range(dc2):
		eb, rm, fm, b, x, pa, pb, dd, u8 = eb
		down = fm, down
	while down:
		mv, down = down
		move(mv)
	return dp2, ec2
def mz_w1d(cur, c, da, db, lm0, ea1, da1, lms2, ea0, eb0):
	ld = _free_slot_11(cur, c, da, db, ea0, eb0)
	ea = ea0
	eb = eb0
	uda = da - ld
	udb = db - ld
	eb1 = None
	db1 = 0
	if lm0:
		eb1 = lm0[c]
		u0, u1, u2, u3, u4, u5, u6, db1, u8 = eb1
		best_d = da1 + db1
		ba = ea1
		bb = eb1
		bua = da1
		bub = db1
		for d2 in lms2:
			ea2 = d2[cur]
			eb2 = d2[c]
			u0, u1, u2, u3, u4, u5, u6, da2, u8 = ea2
			u0, u1, u2, u3, u4, u5, u6, db2, u8 = eb2
			dv = da2 + db2
			if dv < best_d:
				best_d = dv
				ba = ea2
				bb = eb2
				bua = da2
				bub = db2
		if best_d < uda + udb:
			ea = ba
			eb = bb
			uda = bua
			udb = bub
	down = None
	for iter_idx in range(uda):
		ea, rm, fm, a, x, pa, pb, dd, u8 = ea
		move(rm)
	for iter_idx in range(udb):
		eb, rm, fm, b, x, pa, pb, dd, u8 = eb
		down = fm, down
	while down:
		mv, down = down
		move(mv)
	return eb1, db1
def mz_serve_1d(goal, per, cost, g0):
	global MAZE_GOLD_GOAL
	global MAZE_SUBSTANCE_COST
	clear()
	n = get_world_size()
	cost = n * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(Unlocks.Mazes)]
	per = n * cost
	MAZE_GOLD_GOAL = goal
	MAZE_SUBSTANCE_COST = cost
	plant(ENTITY_BUSH)
	use_item(ITEM_WEIRD_SUBSTANCE, cost)
	nn = n * n
	nn_n = nn - n
	n1_g = n - 1
	c = 0
	ac = []
	pr = []
	pnd = None, North, North, 0, 0, pr, pr, 0, ac
	pd = {0: pnd}
	d0 = n, North, South, nn_n, n1_g, 99, 1
	d1_i = 1, East, West, nn_n, n1_g, n, 0
	d2_i = -n, South, North, -1, n1_g, n, 1
	d3_i = -1, West, East, nn_n, -1, n, 1
	t0 = measure()
	tc0 = -1
	tx0 = -1
	ty0_6 = -6
	ty0_6p = 99
	if t0:
		tx0, ty0 = t0
		ty0_6 = ty0 * n
		ty0_6p = ty0_6 + n
		tc0 = tx0 + ty0_6
		if not tc0:
			use_item(ITEM_WEIRD_SUBSTANCE, cost)
			t0 = measure()
			if t0:
				tx0, ty0 = t0
				ty0_6 = ty0 * n
				ty0_6p = ty0_6 + n
				tc0 = tx0 + ty0_6
			else:
				tc0 = -1
	ks = None
	ks2 = None
	if can_move(North):
		if ty0_6:
			ks2 = d0, ks2
		else:
			ks = d0, ks
	else:
		pr.append(North)
	if can_move(East):
		if tx0:
			ks2 = d1_i, ks2
		else:
			ks = d1_i, ks
	else:
		pr.append(East)
	rem = nn - 1
	nd = 0
	loc_stk = None
	while rem:
		if ks2:
			di, ks2 = ks2
		elif ks:
			di, ks = ks
		else:
			ks2, ks, c, rd, ac, pr, pnd, nd, loc_stk = loc_stk
			move(rd)
			if c == tc0:
				tc0, tx0, ty0 = mz1d_fch(pnd, c, pd, n, 5, True)
				ty0_6 = ty0 * n
				ty0_6p = ty0_6 + n
			continue
		dk, fd, rd, bn, be, bs, bw = di
		nc = c + dk
		if nc in pd:
			pr.append(fd)
			continue
		move(fd)
		ond = nd
		nd += 1
		npr = []
		oac = ac
		oc = c
		opr = pr
		opnd = pnd
		ac = [(fd, rd, c, npr, pr, oac)]
		oac.append((rd, fd, nc, pr, npr, ac))
		pnd = opnd, rd, fd, c, nc, pr, npr, nd, ac
		pd[nc] = pnd
		c = nc
		pr = npr
		rem -= 1
		if nc == tc0:
			tc0, tx0, ty0 = mz1d_fch(pnd, nc, pd, n, 5, rem > 0)
			ty0_6 = ty0 * n
			ty0_6p = ty0_6 + n
			if not rem:
				break
		nks = None
		nks2 = None
		cx = c % n
		if c < bn:
			if can_move(North):
				if c < ty0_6:
					nks2 = d0, nks2
				else:
					nks = d0, nks
			else:
				pr.append(North)
		if cx < be:
			if can_move(East):
				if cx < tx0:
					nks2 = d1_i, nks2
				else:
					nks = d1_i, nks
			else:
				pr.append(East)
		if c >= bs:
			if can_move(South):
				if c >= ty0_6p:
					nks2 = d2_i, nks2
				else:
					nks = d2_i, nks
			else:
				pr.append(South)
		if bw:
			if cx:
				if can_move(West):
					if cx > tx0:
						nks2 = d3_i, nks2
					else:
						nks = d3_i, nks
				else:
					pr.append(West)
		if nks2:
			loc_stk = ks2, ks, oc, rd, oac, opr, opnd, ond, loc_stk
			ks2 = nks2
			ks = nks
		elif nks:
			loc_stk = ks2, ks, oc, rd, oac, opr, opnd, ond, loc_stk
			ks2 = None
			ks = nks
		elif rem:
			move(rd)
			c = oc
			ac = oac
			pr = opr
			pnd = opnd
			nd = ond
			if c == tc0:
				tc0, tx0, ty0 = mz1d_fch(pnd, c, pd, n, 5, True)
				ty0_6 = ty0 * n
				ty0_6p = ty0_6 + n
	pt = pd
	cur = c
	ea0 = pnd
	da = nd
	rem_s = max(1, (goal - num_items(ITEM_GOLD) + per - 1) // per)
	ws_lim = min(rem_s - 1, num_items(ITEM_WEIRD_SUBSTANCE) // cost)
	lm0 = None
	ea1 = None
	da1 = 0
	lms2 = []
	pm = {North: (South, n), East: (West, 1), South: (North, -n), West: (East, -1)}
	tot = ws_lim
	np = max(0, tot - 5)
	np_done = 0
	for np_done in range(1, np + 1):
		tx, ty = measure()
		c = tx + ty * n
		eb0 = pt[c]
		u0, u1, u2, u3, u4, u5, u6, db, u8 = eb0
		lm0 = None
		_dif = da - db
		_a = cur
		_b = c
		_ea = ea0
		_eb = eb0
		_dn = None
		if _dif > 0:
			for iter_idx in range(_dif):
				_ea, rm, fm, _a, x, pa, pb, dd, u8 = _ea
				move(rm)
		elif _dif:
			for iter_idx in range(-_dif):
				_dn = _eb, _dn
				_eb, rm, fm, _b, x, pa, pb, dd, u8 = _eb
		while _a != _b:
			_ea, rm, fm, _a, x, pa, pb, dd, u8 = _ea
			move(rm)
			_dn = _eb, _dn
			_eb, rm, fm, _b, x, pa, pb, dd, u8 = _eb
		while _dn:
			_e, _dn = _dn
			e0, rm, mv, p0, nc, pa, pc, dd, u8 = _e
			move(mv)
			for d0 in pc:
				if can_move(d0):
					lm0, ea1 = mz_ph1d(nc, c, pc, pt, pm)
					_dn = None
					break
		cur = c
		da = db
		ea0 = eb0
		use_item(ITEM_WEIRD_SUBSTANCE, cost)
		if lm0:
			u0, u1, u2, u3, u4, u5, u6, da1, u8 = ea1
			break
	for iter_idx in range(np - np_done):
		tx, ty = measure()
		c = tx + ty * n
		eb0 = pt[c]
		u0, u1, u2, u3, u4, u5, u6, db, u8 = eb0
		sum_d = da + db
		eb1 = lm0[c]
		u0, u1, u2, u3, u4, u5, u6, db1, u8 = eb1
		best_d = da1 + db1
		ea = ea1
		eb = eb1
		uda = da1
		udb = db1
		for d2 in lms2:
			ea2 = d2[cur]
			eb2 = d2[c]
			u0, u1, u2, u3, u4, u5, u6, da2, u8 = ea2
			u0, u1, u2, u3, u4, u5, u6, db2, u8 = eb2
			dv = da2 + db2
			if dv < best_d:
				best_d = dv
				ea = ea2
				eb = eb2
				uda = da2
				udb = db2
		ea1 = eb1
		da1 = db1
		ld = _free_slot_11(cur, c, da, db, ea0, eb0)
		if best_d + 2 * ld >= sum_d:
			ea = ea0
			eb = eb0
			uda = da - ld
			udb = db - ld
		for iter_idx in range(uda):
			ea, rm, fm, _a, x, pa, pb, dd, u8 = ea
			move(rm)
		_dn = None
		for iter_idx in range(udb):
			_dn = eb, _dn
			eb, rm, fm, _b, x, pa, pb, dd, u8 = eb
		while _dn:
			_e, _dn = _dn
			e0, rm, mv, p0, nc, pa, pc, dd, u8 = _e
			move(mv)
			for d0 in pc:
				if can_move(d0):
					dp_new, ec_new = mz_ph1d(nc, c, pc, pt, pm)
					lms2.append(dp_new)
					_dn = None
					break
		cur = c
		da = db
		ea0 = eb0
		use_item(ITEM_WEIRD_SUBSTANCE, cost)
	rem3 = tot - np
	if rem3 > 0:
		for iter_idx in range(rem3):
			tx, ty = measure()
			c = tx + ty * n
			eb0 = pt[c]
			u0, u1, u2, u3, u4, u5, u6, db, u8 = eb0
			ea1, da1 = mz_w1d(cur, c, da, db, lm0, ea1, da1, lms2, ea0, eb0)
			cur = c
			da = db
			ea0 = eb0
			use_item(ITEM_WEIRD_SUBSTANCE, cost)
	t = measure()
	if t:
		tx, ty = t
		c = tx + ty * n
		eb0 = pt[c]
		u0, u1, u2, u3, u4, u5, u6, db, u8 = eb0
		mz_w1d(cur, c, da, db, lm0, ea1, da1, lms2, ea0, eb0)
		if get_entity_type() == ENTITY_TREASURE:
			harvest()
		return 0
	mz_hclr()
	return 1
def mz_hclr():
	current_entity = get_entity_type()
	if current_entity == ENTITY_HEDGE or current_entity == ENTITY_TREASURE:
		harvest()
def mixed_round(item_goals, plan_index=-1):
	global SAVED_DRONE_LAPS
	drone_count = drones()
	if drone_count == 1:
		mixed_job(0, 1, item_goals, (False, False, SAVED_DRONE_LAPS, plan_index))
		SAVED_DRONE_LAPS = None
	else:
		global SUNFLOWER_CHAIN_MIXED_DONE
		if SUNFLOWER_CHAIN_MIXED_DONE:
			SUNFLOWER_CHAIN_MIXED_DONE = False
			return
		SAVED_DRONE_LAPS = spawn_node(0, drone_count, drone_count, (mixed_job, item_goals, (False, False, SAVED_DRONE_LAPS, plan_index)))
def e_ws_th(wst, idx):
	if wst[idx]:
		wst[idx] = 0
	elif not use_item(ITEM_WEIRD_SUBSTANCE):
		use_item(ITEM_FERTILIZER)
	harvest()
def e_ws_pt():
	plant(ENTITY_TREE)
	if get_water() < 0.01:
		use_item(ITEM_WATER)
def e_ws_g0(wst, gc):
	gnb, gn4 = gc
	if gn4:
		t0, t1, t2, t3 = gnb
		ok = wst[t0] + wst[t1] + wst[t2] + wst[t3] <= 1
	else:
		t0, t1, t2 = gnb
		ok = not wst[t0] + wst[t1] + wst[t2]
	if ok:
		e = get_entity_type()
		if not e:
			if get_ground_type() == GROUND_SOIL:
				till()
			e = get_entity_type()
		if e:
			if use_item(ITEM_WEIRD_SUBSTANCE):
				for t in gnb:
					wst[t] = not wst[t]
def e_ws_gtog(wst, gc):
	gnb, gn4 = gc
	if gn4:
		t0, t1, t2, t3 = gnb
		a = wst[t0]
		b = wst[t1]
		c = wst[t2]
		d = wst[t3]
		if a + b + c + d <= 1:
			if use_item(ITEM_WEIRD_SUBSTANCE):
				wst[t0] = not a
				wst[t1] = not b
				wst[t2] = not c
				wst[t3] = not d
	else:
		t0, t1, t2 = gnb
		if wst[t0]:
			return
		if wst[t1]:
			return
		if wst[t2]:
			return
		if use_item(ITEM_WEIRD_SUBSTANCE):
			wst[t0] = 1
			wst[t1] = 1
			wst[t2] = 1
def e_ws_run_nw(wst, hf):
	for idx, mv, gmv, gc in hf:
		if can_harvest():
			e_ws_th(wst, idx)
			plant(ENTITY_TREE)
		move(mv)
		if gc:
			e_ws_gtog(wst, gc)
		harvest()
		move(gmv)
def wsub_job(i, d, goal):
	n = get_world_size()
	if d == 1:
		if num_items(ITEM_WEIRD_SUBSTANCE) >= goal:
			return 0
		x = get_pos_x()
		y = get_pos_y()
		tp = (x + y) % 2
		st_t = get_entity_type() == ENTITY_TREE
		if not st_t:
			tp = 1 - tp
		if not tp:
			gctrs = {8: ((3, 4, 1, 7), 1), 17: ((8, 5, 11), 0), 25: ((12, 13, 9, 15), 1), 34: ((16, 17, 14), 0)}
		else:
			gctrs = {9: ((4, 5, 1, 7), 1), 12: ((6, 3, 9), 0), 28: ((13, 14, 11, 17), 1), 31: ((15, 16, 12), 0)}
		wst = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
		wn = 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 0, 1, 2, 3, 4, 5
		we = 1, 2, 3, 4, 5, 0, 7, 8, 9, 10, 11, 6, 13, 14, 15, 16, 17, 12, 19, 20, 21, 22, 23, 18, 25, 26, 27, 28, 29, 24, 31, 32, 33, 34, 35, 30
		h0 = []
		h1 = []
		halves = h0, h1
		c = x + y * 6
		g0 = None
		if not st_t:
			if c in gctrs:
				g0 = gctrs[c]
			c = wn[c]
		if st_t:
			tm3 = North
			gm3 = East
			t3a = wn
			t3b = we
		else:
			tm3 = East
			gm3 = North
			t3a = we
			t3b = wn
		_gs = (wn, wn, North, North), (wn, wn, North, North), (t3a, t3b, tm3, gm3)
		for hf in halves:
			for iter_idx in (0, 1, 2):
				for _ga, _gb, _dm, _gm in _gs:
					_g1 = _ga[c]
					_gv = None
					if _g1 in gctrs:
						_gv = gctrs[_g1]
					hf.append((c // 2, _dm, _gm, _gv))
					c = _gb[_g1]
		mg = 5 * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_GRASS)] // 2
		mt = 25 * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_TREES)] // 2
		step_m = mt + mg
		g_g = goal - mg
		g_half = goal - 9 * step_m
		g_rp = goal - 4 * mt
		chk_l1 = num_items(ITEM_WEIRD_SUBSTANCE) >= goal - 18 * step_m
		if not st_t:
			if g0:
				e_ws_g0(wst, g0)
			if can_harvest():
				harvest()
				if chk_l1:
					if num_items(ITEM_WEIRD_SUBSTANCE) >= goal:
						return 0
			if get_ground_type() == GROUND_SOIL:
				till()
			move(North)
		for hf in halves:
			for idx, mv, gmv, gc in hf:
				if can_harvest():
					if get_entity_type() == ENTITY_TREE:
						e_ws_th(wst, idx)
						if chk_l1:
							if num_items(ITEM_WEIRD_SUBSTANCE) >= goal:
								return 0
					else:
						harvest()
						wst[idx] = 0
					e_ws_pt()
				else:
					e = get_entity_type()
					if e != ENTITY_TREE:
						if e:
							harvest()
						wst[idx] = 0
						e_ws_pt()
					elif get_water() < 0.01:
						use_item(ITEM_WATER)
				move(mv)
				if gc:
					e_ws_g0(wst, gc)
				if can_harvest():
					harvest()
					if chk_l1:
						if num_items(ITEM_WEIRD_SUBSTANCE) >= goal:
							return 0
				if get_ground_type() == GROUND_SOIL:
					till()
				move(gmv)
		while True:
			for hf in halves:
				loc_ws = num_items(ITEM_WEIRD_SUBSTANCE)
				if loc_ws < g_half:
					e_ws_run_nw(wst, hf)
				else:
					sk = (g_rp - 1 - loc_ws) // step_m
					if sk > 0:
						e_ws_run_nw(wst, hf[:sk])
						rem_hf = hf[sk:]
						loc_ws = num_items(ITEM_WEIRD_SUBSTANCE)
					else:
						rem_hf = hf
					chk_g = loc_ws >= g_g
					for idx, mv, gmv, gc in rem_hf:
						if can_harvest():
							e_ws_th(wst, idx)
							loc_ws = num_items(ITEM_WEIRD_SUBSTANCE)
							if loc_ws >= g_g:
								if loc_ws >= goal:
									return 0
								chk_g = True
							elif loc_ws < g_rp:
								plant(ENTITY_TREE)
						move(mv)
						if gc:
							e_ws_gtog(wst, gc)
						harvest()
						if chk_g:
							if num_items(ITEM_WEIRD_SUBSTANCE) >= goal:
								return 0
						move(gmv)
	cols = list(my_cols(i, d))
	sx = get_pos_x()
	if d == 2 and i == 1:
		cols = [4, 5, 6, 7]
	elif sx in cols:
		ci = sx - cols[0]
		cols = cols[ci:] + cols[:ci]
	elif min((cols[-1] - sx) % n, (sx - cols[-1]) % n) < min((cols[0] - sx) % n, (sx - cols[0]) % n):
		cols = range(cols[-1], cols[0] - 1, -1)
	mn = list(range(n - 1, -1, -1))
	lap = 0
	g16 = goal - 16
	while num_items(ITEM_WEIRD_SUBSTANCE) < goal:
		for x in cols:
			if num_items(ITEM_WEIRD_SUBSTANCE) >= goal:
				return 0
			if get_pos_x() != x:
				go_n(x, get_pos_y(), n)
			par = (x + get_pos_y()) % 2 == 0
			for mv in mn:
				ws = num_items(ITEM_WEIRD_SUBSTANCE)
				if ws >= goal:
					return 0
				e = get_entity_type()
				if e == ENTITY_HEDGE or e == ENTITY_TREASURE:
					return 0
				pl = lap and par
				if e:
					if can_harvest():
						if e == ENTITY_TREE or ws >= g16 and e != ENTITY_BUSH:
							if ws:
								use_item(ITEM_WEIRD_SUBSTANCE)
							elif num_items(ITEM_FERTILIZER):
								use_item(ITEM_FERTILIZER)
							harvest()
							if num_items(ITEM_WEIRD_SUBSTANCE) >= goal:
								return 0
						elif pl or e in (ENTITY_CARROT, ENTITY_GRASS, ENTITY_BUSH):
							harvest()
						else:
							pl = False
					elif pl and e != ENTITY_TREE:
						harvest()
					else:
						pl = False
				if pl:
					plant(ENTITY_TREE)
				if mv:
					move(North)
					par = not par
		lap += 1
		if lap == 1 and n == 8 and d == 2 and goal - num_items(ITEM_WEIRD_SUBSTANCE) <= 300:
			wsub_dry(i, goal)
	return 0
def power_round():
	farm_size = get_world_size()
	total_tiles = farm_size * farm_size
	if max_drones() == 1:
		if total_tiles >= 12:
			if total_tiles >= 36 and num_items(ITEM_CARROT) < total_tiles:
				carrots_for(total_tiles)
			power_mini()
		return
	if num_items(ITEM_CARROT) < total_tiles and SUNFLOWER_PREBUILT_ROUND == None:
		global MIN_POWER_BEFORE_REFILL
		saved_power_limit = MIN_POWER_BEFORE_REFILL
		MIN_POWER_BEFORE_REFILL = 0
		carrots_for(total_tiles)
		MIN_POWER_BEFORE_REFILL = saved_power_limit
		if num_items(ITEM_CARROT) < total_tiles:
			return
	power_round2(total_tiles)
WRAP_DISTANCE_BY_SIZE = {4: (0, 1, 2, 1), 6: (0, 1, 2, 3, 2, 1)}
def sun_near(first_pos, second_pos, start_pos, farm_size):
	return min((first_pos - start_pos) % farm_size, (start_pos - first_pos) % farm_size) < min((second_pos - start_pos) % farm_size, (start_pos - second_pos) % farm_size)
def sun_plant2(i, d, wet, b):
	n = get_world_size()
	by = None, None, None, None, None, None, None, [], [], [], [], [], [], [], [], []
	by_mt = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
	ready = 0
	need_rd = SUNFLOWER_POWER_TARGET > 0
	gm = 8.1
	c4 = n == 8 and d == 4 and num_unlocked(UNLOCK_CARROTS) < 4
	c3 = n == 16 and d == 16 and num_unlocked(UNLOCK_CACTUS) < 3
	pa = 1
	if c4 or c3:
		pa = 2
		gm = 8.4
	elif n == 6 and d == 2:
		pa = 2
	elif d == 4 or num_unlocked(Unlocks.Mazes) >= 4:
		gm = 8.4
	is_blk = d >= 16 or PUMPKIN_CHAIN_ROUNDS_LEFT > 0
	is_w3 = wet[0] == 3
	act_p = 200 / (400 * 1.5 ** num_unlocked(Unlocks.Speed))
	act_c = act_p / 2 * 1.03
	if num_items(ITEM_POWER) > 0:
		act_p = act_p / 2
	act_pm = act_p * 1.03
	pa_t = pa * act_pm
	sx = get_pos_x()
	sy = get_pos_y()
	_yoff = 0
	if is_blk:
		bi, x0, x1, y0, y1 = _blk_box(i, d, n, n)
		_cnd = i > 0 or is_w3 and wet[4]
		fx = _cnd and sun_near(x1 - 1, x0, sx, n)
		fy = _cnd and sun_near(y1 - 1, y0, sy, n)
	else:
		cs = my_cols(i, d)
		x0 = cs[0]
		x1 = cs[-1] + 1
		y0 = 0
		y1 = n
		fy = False
		fx = d == 2 and n == 8 and i == 1 or i > 0 and sun_near(x1 - 1, x0, sx, n)
		if i > 0:
			_yoff = sy
	ci = (x1 - x0) * (y1 - y0)
	use_cl = False
	if b > 0:
		if ci > b:
			ci = b
		if is_blk and is_w3 and wet[4] and b <= 5:
			use_cl = True
			cl = []
			pc = ((1, 0), (1, 1), (1, 2), (2, 1), (0, 1))[:b]
			if b == 1:
				pc = (1, 1),
			for lx, ly in pc:
				if fx:
					lx = x1 - x0 - 1 - lx
				if fy:
					ly = y1 - y0 - 1 - ly
				cl.append((x0 + lx, y0 + ly, None))
			fc = cl[1 % len(cl)]
			fz_c = fc[0], fc[1]
			ci = len(cl)
	if d >= 16:
		step_p = act_p * (ci * 2 / 9 + 7)
		pl_per = act_p * 5.0
	else:
		step_p = act_p * (ci * 2 / 9 + 2)
		pl_per = act_p * 2.6
	if is_w3:
		w3 = wet[3]
		ci_t = wet[1] + 15 * step_p + ci * pl_per
		if is_blk and b <= 5 and wet[4] == 2:
			if not use_cl:
				cl = []
				rt0 = SUNFLOWER_CHAIN_MAZE_DATA[2][bi]
				fz_c = rt0 % n, rt0 // n
				ci = 0
			mine = []
			for x, y, mv in cl:
				go_n(x, y, n)
				e = get_entity_type()
				if e != ENTITY_SUNFLOWER:
					if get_ground_type() != GROUND_SOIL:
						till()
					elif e and e != ENTITY_GRASS:
						harvest()
					plant(ENTITY_SUNFLOWER)
				m = measure()
				while m != None and (m > 8 and m in mine or b >= 5 and m <= 8):
					harvest()
					plant(ENTITY_SUNFLOWER)
					m = measure()
				mine.append(m)
				if m != None and m > 8:
					f_ok = True
					if b == 1 and num_items(ITEM_FERTILIZER) >= 20:
						use_item(ITEM_FERTILIZER, 5)
					elif b == 2 and num_items(ITEM_FERTILIZER) >= 28:
						use_item(ITEM_FERTILIZER, 4)
					else:
						w_cur = get_water()
						if w_cur < 0.98:
							k = (1.24 - w_cur) // 0.25
							if num_items(ITEM_WATER) >= k:
								use_item(ITEM_WATER, k)
						f_ok = use_item(ITEM_FERTILIZER)
					if f_ok:
						by[m].append((x, y, 0))
					else:
						harvest()
			go_n(fz_c[0], fz_c[1], n)
			tgt_ws = SUNFLOWER_WEIRD_START_STOCK - d
			ws0 = num_items(ITEM_WEIRD_SUBSTANCE)
			if b == 0 and not get_entity_type():
				plant(ENTITY_GRASS)
			t_pre = get_time()
			use_item(ITEM_WEIRD_SUBSTANCE)
			tw = t_pre + 3.0
			waited = False
			while num_items(ITEM_WEIRD_SUBSTANCE) > tgt_ws and get_time() < tw:
				waited = True
			if waited:
				t_bar = get_time()
			elif ws0 == tgt_ws + 1:
				t_bar = t_pre
			else:
				t_bar = (t_pre + get_time()) * 0.5
			t0 = t_bar + act_p * 0.8
			fd = act_p * 1.8
			if b >= 5:
				fd = act_p * 3.1
			elif b >= 3:
				fd = act_p * 2.2
			elif b == 1:
				t0 = t_bar + act_p * 0.6
				fd = act_p * 1.15
			for v in range(15, 8, -1):
				for bx, loc_by, bt in by[v]:
					go_n(bx, loc_by, n)
					tv = t0 + (15 - v) * fd
					while get_time() < tv:
						continue
					harvest()
			t_mz = t0 + 6 * fd + act_p * 4.0
			if b == 0:
				t_mz = t_bar + act_p * 3
			_sd = SUNFLOWER_CHAIN_MAZE_DATA
			mz_life(bi, _sd[0], _sd[1], _sd[2], t_mz, _sd[3])
			return
		w3_p = w3 + 0.25
		has_w3 = w3 > 0
	else:
		has_w3 = False
	gm4 = gm * 0.25
	k_col = 0
	if use_cl:
		xr = 0,
		dxm = None
		loc_mv = None
		rem_b = ci
	else:
		if fx:
			xr = range(x1 - 1, x0 - 1, -1)
			dxm = West
			sx0 = x1 - 1
		else:
			xr = range(x0, x1)
			dxm = East
			sx0 = x0
		if fy:
			sy0 = (y1 - 1 + _yoff) % n
		else:
			sy0 = (y0 + _yoff) % n
		go_n(sx0, sy0, n)
		loc_mv = None
		yr_up = range(y0, y1)
		yr_dn = range(y1 - 1, y0 - 1, -1)
		if _yoff:
			u_l = []
			for _y in yr_up:
				u_l.append((_y + _yoff) % n)
			yr_up = u_l
			yr_dn = u_l[::-1]
		rem_b = ci
	for x in xr:
		if use_cl:
			_yr = cl
		else:
			if (k_col % 2 == 0) != fy:
				_yr = yr_up
				_ym = North
			else:
				_yr = yr_dn
				_ym = South
			if b > 0:
				if rem_b <= 0:
					break
				if rem_b < len(_yr):
					_yr = list(_yr)[:rem_b]
				rem_b -= len(_yr)
		for _yitem in _yr:
			if use_cl:
				x, y, _um = _yitem
				go_n(x, y, n)
			else:
				y = _yitem
				if loc_mv:
					move(loc_mv)
				loc_mv = _ym
			e = get_entity_type()
			if e != ENTITY_SUNFLOWER:
				if get_ground_type() != GROUND_SOIL:
					if e:
						if c4:
							if e != ENTITY_GRASS or num_items(ITEM_HAY) < 350:
								harvest()
						else:
							harvest()
					till()
				elif e:
					harvest()
				plant(ENTITY_SUNFLOWER)
			m = measure()
			if c3 and m and num_items(ITEM_CARROT) > 400:
				_rr = 0
				while m and (len(by[m]) >= 3 or len(by[m]) >= 2 and k_col < 2) and _rr < 10:
					harvest()
					if not plant(ENTITY_SUNFLOWER):
						break
					m = measure()
					_rr += 1
			w_cur = get_water()
			if m:
				if is_w3:
					ci_t -= pl_per
					w_raw = 2.025 / (ci_t - m * step_p)
					if has_w3 and w_raw < w3_p:
						w_raw = w3_p
					if w_cur < 0.98 and w_raw > w_cur + 0.27:
						k = (min(w_raw, 1.25) - w_cur - 0.01) // 0.25
						if num_items(ITEM_WATER) >= k:
							use_item(ITEM_WATER, k)
							w_cur = get_water()
				t = get_time() + gm4 / (0.25 + w_cur)
				if need_rd:
					if t > ready:
						ready = t
				by[m].append((x, y, t))
				if t > by_mt[m]:
					by_mt[m] = t
			else:
				t = get_time() + gm4 / (0.25 + w_cur)
				if t > ready:
					ready = t

		loc_mv = dxm
		k_col += 1
	cx = x
	cy = y
	dt = WRAP_DISTANCE_BY_SIZE[n]
	plan = []
	nz = []
	tot_i = 0
	last_xy = 0, 0
	cur_est = get_time() + 0.1
	li = 0
	if d <= 4:
		for v in range(15, 6, -1):
			left = by[v]
			nl = len(left)
			if not nl:
				plan.append(None)
			elif nl == 1:
				tot_i += 1
				lx, ly, lt = left[0]
				arr = cur_est + (dt[lx - cx] + dt[ly - cy]) * act_pm
				if lt > arr:
					cur_est = lt + pa_t
				else:
					cur_est = arr + pa_t
				cx = lx
				cy = ly
				plan.append(left)
				nz.append((li, 1, None))
			else:
				route = []
				tot_i += nl
				mt = by_mt[v]
				while left:
					bj = 0
					bd = 999
					j = 0
					if cur_est >= mt:
						for lx, ly, loc_lt in left:
							dd = dt[lx - cx] + dt[ly - cy]
							if dd < bd:
								bd = dd
								bj = j
								if dd == 1 and route:
									break
							j += 1
						item = left.pop(bj)
						cur_est += bd * act_pm + pa_t
					else:
						bf = 999999999
						bf_lo = 999999998
						bf_hi = 999999999
						for lx, ly, loc_lt in left:
							dd = dt[lx - cx] + dt[ly - cy]
							arr = cur_est + dd * act_pm
							if loc_lt > arr:
								arr = loc_lt
							if arr < bf_hi and (arr < bf_lo or dd < bd):
								bf, bf_lo, bf_hi, bd, bj = arr, arr - 0.001, arr + 0.001, dd, j
							j += 1
						item = left.pop(bj)
						cur_est = bf + pa_t
					route.append(item)
					cx = item[0]
					cy = item[1]
				plan.append(route)
				nz.append((li, nl, None))
			li += 1
		return plan, ready, nz, tot_i, (cx, cy)
	for v in range(15, 6, -1):
		left = by[v]
		nl = len(left)
		pe_i = None
		if not li and nl:
			m1 = -1.0
			m2 = -1.0
			for fx, fy, ft in left:
				if ft > m1:
					m2, m1, pxy = m1, ft, (fx, fy)
				elif ft > m2:
					m2 = ft
			pe_i = pxy, m2 + pa_t
		if not nl:
			plan.append(None)
		else:
			route = []
			walk = 0
			work = nl * pa
			rend = 0
			tot_i += nl
			mt = by_mt[v]
			while left:
				bj = 0
				bd = 999
				j = 0
				if cur_est >= mt:
					for lx, ly, loc_lt in left:
						dd = dt[lx - cx] + dt[ly - cy]
						if dd < bd:
							bd = dd
							bj = j
							if dd == 1 and route:
								break
						j += 1
					lx, ly, lt = left.pop(bj)
					bdt = bd * act_pm
					bf = cur_est + bdt
				else:
					bf = 999999999
					bf_lo = 999999998
					bf_hi = 999999999
					for lx, ly, loc_lt in left:
						dd = dt[lx - cx] + dt[ly - cy]
						arr = max(cur_est + dd * act_pm, loc_lt)
						if arr < bf_hi and (arr < bf_lo or dd < bd):
							bf, bf_lo, bf_hi, bd, bj = arr, arr - 0.001, arr + 0.001, dd, j
						j += 1
					lx, ly, lt = left.pop(bj)
					bdt = bd * act_pm
				cur_est = bf + pa_t
				lt_p = lt + pa_t
				if route:
					work += bd
					rend = max(rend + bdt + pa_t, lt_p)
				else:
					walk = bd
					rend = lt_p
				route.append((lx, ly, lt))
				cx = lx
				cy = ly
			last_xy = cx, cy
			plan.append(route)
			c2 = work * act_c
			nz.append((li, nl, (i, walk * act_c + c2, c2, rend, pe_i)))
		li += 1
	return plan, ready, nz, tot_i, last_xy
def sun_wait(wait_deadline, power_threshold, power_burn_rate):
	now_time = get_time()
	while now_time < wait_deadline:
		if num_items(ITEM_POWER) + now_time * power_burn_rate >= power_threshold:
			break
		now_time = get_time()
	return now_time
def sun_wt_e():
	current_crop = get_entity_type()
	while current_crop == ENTITY_SUNFLOWER:
		if can_harvest():
			return True
		current_crop = get_entity_type()
	return False
def sun_cut2(drone_index, total_drones, cut_args):
	farm_size = get_world_size()
	all_cut_plans, level_start_times, levels_to_cut, maze_handoff, level_power_targets, burn_ref_time, power_burn_rate, pe_d, pe_xy = cut_args
	drone_cut_plan = all_cut_plans[drone_index]
	burn_ref_offset = burn_ref_time * power_burn_rate
	power_deficit_offset = 0.0
	chain_carrot_round = SUNFLOWER_NEXT_CARROT_GOAL != None and maze_handoff == None
	is_plain_cut_mode = maze_handoff == None and SUNFLOWER_NEXT_CARROT_GOAL == None
	is_pre_carrot4_mode = is_plain_cut_mode and farm_size == 8 and total_drones == 4 and num_unlocked(UNLOCK_CARROTS) < 4
	is_pre_pumpkin_mode = is_plain_cut_mode and farm_size == 8 and total_drones == 4 and num_unlocked(UNLOCK_PUMPKINS) == 4 and num_unlocked(UNLOCK_EXPAND) == 5
	is_w4_mode = is_plain_cut_mode and farm_size == 6 and total_drones == 2
	if is_pre_carrot4_mode or is_w4_mode:
		carrot_seed_cost = get_cost(ENTITY_CARROT)[ITEM_HAY]
	elif is_pre_pumpkin_mode:
		pumpkin_seed_cost = get_cost(ENTITY_PUMPKIN)[ITEM_CARROT]
		cut_pumpkin_tiles = []
	if chain_carrot_round:
		if drone_index == pe_d:
			go_n(pe_xy[0], pe_xy[1], farm_size)
			harvest()
			pe_d = -1
		preplanted_carrots = []
		tile_states = {}
		wanted_companions = {}
		for scan_level_idx in range(levels_to_cut):
			scan_route = drone_cut_plan[scan_level_idx]
			if scan_route != None:
				for _sx, _sy, _ft in scan_route:
					tile_states[(_sx, _sy)] = 1
	x_step_table = FAST_MOVE_X_STEPS[farm_size]
	y_step_table = FAST_MOVE_Y_STEPS[farm_size]
	cur_x = get_pos_x()
	cur_y = get_pos_y()
	for level_index in range(levels_to_cut):
		level_route = drone_cut_plan[level_index]
		if not level_route:
			continue
		level_start_time = level_start_times[level_index]
		level_power_target = level_power_targets[level_index]
		is_first_in_level = True
		for target_x, target_y, _ft in level_route:
			for move_dir in x_step_table[target_x - cur_x]:
				move(move_dir)
			cur_x = target_x
			for move_dir in y_step_table[target_y - cur_y]:
				move(move_dir)
			cur_y = target_y
			if is_first_in_level:
				is_first_in_level = False
				if level_index > 0:
					_pwt = level_power_target - power_deficit_offset + burn_ref_offset
					if not drone_index and 99 not in MIXED_GRID_ROUTE_CACHE:
						_free_slot_10(level_start_time, _pwt, power_burn_rate)
					now_time = sun_wait(level_start_time, _pwt, power_burn_rate)
					if now_time >= level_start_time:
						if total_drones >= 4:
							effective_power = num_items(ITEM_POWER) + (now_time - burn_ref_time) * power_burn_rate
							if effective_power < level_power_target:
								power_deficit_offset = level_power_target - effective_power
				else:
					while get_time() < level_start_time:
						continue
			if is_plain_cut_mode:
				if is_pre_pumpkin_mode:
					if not sun_wt_e():
						continue
					harvest()
					if num_items(ITEM_CARROT) >= pumpkin_seed_cost:
						if plant(ENTITY_PUMPKIN):
							cut_pumpkin_tiles.append((target_x, target_y))
				else:
					if not drone_index and 99 not in MIXED_GRID_ROUTE_CACHE and not can_harvest():
						_free_slot_10(_ft, 99999999.0, 0.0)
					while not can_harvest():
						continue
					harvest()
					if is_pre_carrot4_mode or is_w4_mode:
						if (target_x + target_y) % 2 == 0:
							plant(ENTITY_TREE)
						elif num_items(ITEM_HAY) >= carrot_seed_cost and num_items(ITEM_WOOD) >= carrot_seed_cost:
							plant(ENTITY_CARROT)
			elif sun_wt_e():
				harvest()
				if chain_carrot_round:
					current_tile = target_x, target_y
					tile_states[current_tile] = 2
					preplant_crop = None
					is_wanted_companion = current_tile in wanted_companions
					if is_wanted_companion:
						preplant_crop = wanted_companions[current_tile]
					elif len(preplanted_carrots) < 8:
						preplant_crop = ENTITY_CARROT
					if preplant_crop != None:
						if preplant_crop != ENTITY_CARROT or num_items(ITEM_HAY) >= 32 and num_items(ITEM_WOOD) >= 32:
							if plant(preplant_crop):
								if is_wanted_companion:
									tile_states[current_tile] = preplant_crop
								if preplant_crop == ENTITY_CARROT:
									tile_water = get_water()
									companion_info = get_companion()
									if not is_wanted_companion:
										tile_states[current_tile] = 3
									preplanted_carrots.append((get_time() + 6.0 / (1.0 + 4.0 * tile_water), target_x, target_y, companion_info))
									if companion_info:
										companion_crop, companion_pos = companion_info
										if companion_pos in tile_states:
											if tile_states[companion_pos] == 1:
												if companion_pos not in wanted_companions:
													wanted_companions[companion_pos] = companion_crop

	if chain_carrot_round:
		adj_power_target = level_power_targets[levels_to_cut] - power_deficit_offset + burn_ref_offset
		final_level_time = level_start_times[levels_to_cut]
		has_uncut_levels = False
		for level_index in range(levels_to_cut, 9):
			if drone_cut_plan[level_index] != None:
				has_uncut_levels = True
				break
		needs_mixed_round = True
		if preplanted_carrots:
			for sort_idx in range(1, len(preplanted_carrots)):
				sort_item = preplanted_carrots[sort_idx]
				shift_idx = sort_idx - 1
				while shift_idx >= 0 and preplanted_carrots[shift_idx][0] > sort_item[0]:
					preplanted_carrots[shift_idx + 1] = preplanted_carrots[shift_idx]
					shift_idx -= 1
				preplanted_carrots[shift_idx + 1] = sort_item
			target_carrots = SUNFLOWER_NEXT_CARROT_GOAL[2][ITEM_CARROT]
			carrot_cost_map = get_cost(ENTITY_CARROT)
			carrot_wood_cost = carrot_cost_map[ITEM_WOOD]
			carrot_hay_cost = carrot_cost_map[ITEM_HAY]
			carrot_drop_floor = -1
			remaining_carrots = []
			for carrot_entry in preplanted_carrots:
				entry_ready_time, carrot_x, carrot_y, companion_info = carrot_entry
				if companion_info and companion_info[1] in tile_states and tile_states[companion_info[1]] == companion_info[0]:
					current_carrots = num_items(ITEM_CARROT)
					if current_carrots >= target_carrots or current_carrots < carrot_drop_floor:
						needs_mixed_round = False
						break
					if STOP_MIXED_ON_CARROT_GOAL and current_carrots - 48 > carrot_drop_floor:
						carrot_drop_floor = current_carrots - 48
					go_n(carrot_x, carrot_y, farm_size)
					if get_entity_type() == ENTITY_CARROT:
						if can_harvest():
							harvest()
							if num_items(ITEM_CARROT) >= target_carrots:
								needs_mixed_round = False
								break
						else:
							remaining_carrots.append(carrot_entry)
				else:
					remaining_carrots.append(carrot_entry)
			for retry_pass in (0, 1, 2):
				if not remaining_carrots or not needs_mixed_round:
					break
				deferred_carrots = []
				for entry_ready_time, carrot_x, carrot_y, companion_info in remaining_carrots:
					current_carrots = num_items(ITEM_CARROT)
					if current_carrots >= target_carrots or current_carrots < carrot_drop_floor:
						needs_mixed_round = False
						break
					if STOP_MIXED_ON_CARROT_GOAL and current_carrots - 48 > carrot_drop_floor:
						carrot_drop_floor = current_carrots - 48
					companion_blocked = False
					if companion_info:
						companion_crop, (comp_tile_x, comp_tile_y) = companion_info
						go_n(comp_tile_x, comp_tile_y, farm_size)
						comp_tile_crop = get_entity_type()
						should_plant_companion = False
						if comp_tile_crop == ENTITY_CARROT and companion_crop != ENTITY_CARROT:
							if retry_pass < 2:
								companion_blocked = True
						elif comp_tile_crop == ENTITY_SUNFLOWER and comp_tile_crop != companion_crop:
							now_time = get_time()
							if now_time < final_level_time and num_items(ITEM_POWER) + now_time * power_burn_rate < adj_power_target:
								if retry_pass < 2:
									companion_blocked = True
								else:
									sun_wait(final_level_time, adj_power_target, power_burn_rate)
							if not companion_blocked:
								harvest()
								should_plant_companion = True
						elif comp_tile_crop != companion_crop and comp_tile_crop != ENTITY_PUMPKIN and comp_tile_crop != ENTITY_DEAD_PUMPKIN:
							if comp_tile_crop and comp_tile_crop != ENTITY_GRASS:
								harvest()
							should_plant_companion = True
						if should_plant_companion:
							pk_pl_c(companion_crop, carrot_wood_cost, carrot_hay_cost)
					if companion_blocked:
						deferred_carrots.append((entry_ready_time, carrot_x, carrot_y, companion_info))
						continue
					go_n(carrot_x, carrot_y, farm_size)
					if get_entity_type() == ENTITY_CARROT:
						while not can_harvest():
							current_carrots = num_items(ITEM_CARROT)
							if current_carrots >= target_carrots or current_carrots < carrot_drop_floor:
								needs_mixed_round = False
								break
							if get_entity_type() != ENTITY_CARROT:
								break
						if not needs_mixed_round:
							break
						if can_harvest() and get_entity_type() == ENTITY_CARROT:
							harvest()
							if num_items(ITEM_CARROT) >= target_carrots:
								needs_mixed_round = False
								break
				remaining_carrots = deferred_carrots
		if has_uncut_levels:
			sun_wait(final_level_time, adj_power_target, power_burn_rate)
		if needs_mixed_round and num_items(ITEM_CARROT) < SUNFLOWER_NEXT_CARROT_GOAL[2][ITEM_CARROT]:
			mixed_job(drone_index, total_drones, SUNFLOWER_NEXT_CARROT_GOAL, (False, False))
		if PUMPKIN_CHAIN_ROUNDS_LEFT > 0:
			pk_job(drone_index, total_drones, PUMPKIN_CHAIN_ROUNDS_LEFT)
			if drone_index == 0:
				global PUMPKIN_ALREADY_CHAINED
				PUMPKIN_ALREADY_CHAINED = True
		return
	if is_pre_carrot4_mode and SUNFLOWER_CHAIN_MIXED_GOAL != None:
		for level_index in range(levels_to_cut, 9):
			if drone_cut_plan[level_index] != None:
				sun_wait(level_start_times[levels_to_cut], level_power_targets[levels_to_cut] - power_deficit_offset + burn_ref_offset, power_burn_rate)
				break
		start_half = 0
		if cur_y >= 4:
			start_half = 1
		_sh = start_half, False
		mixed_job(drone_index, total_drones, SUNFLOWER_CHAIN_MIXED_GOAL, (False, False, (_sh, _sh, _sh, _sh), SUNFLOWER_CHAIN_PLAN_INDEX))
		if drone_index == 0:
			global SUNFLOWER_CHAIN_MIXED_DONE
			SUNFLOWER_CHAIN_MIXED_DONE = True
		return
	if is_pre_pumpkin_mode and PUMPKIN_CHAIN_ROUNDS_LEFT > 0:
		adj_power_target = level_power_targets[levels_to_cut] - power_deficit_offset + burn_ref_offset
		final_level_time = level_start_times[levels_to_cut]
		pumpkin_replant_deadline = final_level_time - 0.14
		pumpkin_replant_power = adj_power_target - 24
		now_time = get_time()
		while now_time < final_level_time:
			if num_items(ITEM_POWER) + now_time * power_burn_rate >= adj_power_target:
				break
			if cut_pumpkin_tiles:
				if now_time < pumpkin_replant_deadline and num_items(ITEM_POWER) + now_time * power_burn_rate < pumpkin_replant_power:
					replant_x, replant_y = cut_pumpkin_tiles.pop(0)
					go_n(replant_x, replant_y, farm_size)
					if get_entity_type() == ENTITY_DEAD_PUMPKIN:
						if num_items(ITEM_CARROT) >= pumpkin_seed_cost:
							plant(ENTITY_PUMPKIN)
			now_time = get_time()
		pk_job(drone_index, total_drones, PUMPKIN_CHAIN_ROUNDS_LEFT)
		if drone_index == 0:
			PUMPKIN_ALREADY_CHAINED = True
		return
	if maze_handoff != None:
		_m0, _m1, _m2, _m3, _m4, _m5 = maze_handoff
		if total_drones <= 4:
			return mz_sun_exp(_m0[drone_index], _m1, _m2, _m3, _m4, _m5)
		mz_life(_m0[drone_index], _m1, _m2, _m3, _m4, _m5)
	return
def sun_wet(total_tiles, total_drones, farm_size):
	flower_budget = 0
	planned_flowers = total_tiles
	power_per_flower = 8 * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_SUNFLOWERS)]
	if SUNFLOWER_POWER_TARGET > 0:
		flower_budget = ((SUNFLOWER_POWER_TARGET - num_items(ITEM_POWER) + total_drones * 4) // power_per_flower + 10 + total_drones - 1) // total_drones
		planned_flowers = min(total_tiles, flower_budget * total_drones)
	water_stock = num_items(ITEM_WATER)
	if water_stock <= 32 and total_drones == 2 and farm_size != 6:
		water_config = [2]
	else:
		cactus_level = num_unlocked(UNLOCK_CACTUS)
		if farm_size == 6 and total_drones == 2:
			target_grow_time = 2.9
		elif farm_size == 8 and total_drones == 4:
			target_grow_time = (2.4, 3.6)[num_unlocked(UNLOCK_CARROTS) < 4]
		elif farm_size == 12 and total_drones == 4 and cactus_level >= 2:
			target_grow_time = 3.0
		elif farm_size == 12 and total_drones == 4 and water_stock >= 35 or water_stock >= planned_flowers * 0.8:
			target_grow_time = 1.62
		elif water_stock >= planned_flowers * 0.45:
			target_grow_time = (2.15, 2.75)[farm_size >= 16 and cactus_level < 3 and water_stock < 190]
		else:
			target_grow_time = (3.8, 2.9)[water_stock >= planned_flowers * 0.2]
		min_water_level = 0.0
		dino_level = num_unlocked(Unlocks.Dinosaurs)
		if dino_level >= 5 and water_stock >= planned_flowers * 3.5:
			min_water_level = 1.0
		elif total_drones >= 16 and dino_level == 0 and farm_size < 16 and water_stock >= planned_flowers * 2.2:
			min_water_level = 0.5
		fert_mode = 0
		if min_water_level == 1.0 and SUNFLOWER_POWER_TARGET > 0 and total_drones >= 16 and farm_size >= 16 and 0 < flower_budget <= 5 and num_items(ITEM_FERTILIZER) >= flower_budget * total_drones and num_items(ITEM_WEIRD_SUBSTANCE) >= total_drones:
			fert_mode = 1
			global SUNFLOWER_WEIRD_START_STOCK
			SUNFLOWER_WEIRD_START_STOCK = num_items(ITEM_WEIRD_SUBSTANCE)
			if SUNFLOWER_CHAIN_MAZE_DATA != None and len(SUNFLOWER_CHAIN_MAZE_DATA[2]) == total_drones and total_drones == MAZE_EXPECTED_GRID_SIDE * MAZE_EXPECTED_GRID_SIDE:
				fert_mode = 2
		water_config = [3, target_grow_time, 0, min_water_level, fert_mode]
	return water_config, flower_budget
def sun_spawn(lo, hi, d, wb0, wb1):
	hs = []
	while hi - lo > 1:
		mid = (lo + hi + 1) // 2
		h = spawn_drone(sun_spawn, mid, hi, d, wb0, wb1)
		if not h:
			break
		hs.append(h)
		hi = mid
	r0 = sun_plant2(lo, d, wb0, wb1)
	if r0 == None:
		for h in hs:
			wait_for(h)
		return
	pl, ready, nz, tot, lx = r0
	plans = [pl]
	lxs = [lx]
	cnt = [0]
	by_l = [[]]
	for _k in range(8):
		cnt.append(0)
		by_l.append([])
	for li, lc, rec in nz:
		cnt[li] = lc
		by_l[li].append(rec)
	k = len(hs) - 1
	while k >= 0:
		rp, rr, rc, qb, rt, rlx = wait_for(hs[k])
		plans += rp
		lxs += rlx
		ready = max(ready, rr)
		tot += rt
		for loc_li in range(9):
			cnt[loc_li] += rc[loc_li]
			by_l[loc_li] += qb[loc_li]
		k -= 1
	return plans, ready, cnt, by_l, tot, lxs
def power_round2(n):
	ws = get_world_size()
	d = min(max_drones(), ws * ws)
	per_pw = 8 * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_SUNFLOWERS)]
	global SUNFLOWER_PREBUILT_ROUND
	if SUNFLOWER_PREBUILT_ROUND != None:
		res = SUNFLOWER_PREBUILT_ROUND
		SUNFLOWER_PREBUILT_ROUND = None
		if len(res) == 4 and ws == 12 and d == 4 and res[0] != None and len(res[0]) == 5:
			_out = [res[0]]
			for _ci in range(1, 4):
				_ri = wait_for(res[_ci])
				if _ri == 0:
					_ri = sun_plant2(_ci, 4, [3, 3.0, 0, 0.0, 0], 0)
				_out.append(_ri)
			res = _out
		plans = []
		lxs = []
		ready = 0
		cnt = [0]
		by_l = [[]]
		for _k in range(8):
			cnt.append(0)
			by_l.append([])
		tot = 0
		for pl, rd, nz, ti, loc_lx in res:
			plans.append(pl)
			lxs.append(loc_lx)
			ready = max(ready, rd)
			tot += ti
			for li, lc, rec in nz:
				cnt[li] += lc
				by_l[li].append(rec)
	else:
		wb = sun_wet(n, d, ws)
		agg = sun_spawn(0, d, d, wb[0], wb[1])
		if wb[0][0] == 3 and wb[0][4] == 2:
			global SUNFLOWER_CHAIN_MAZE_DONE
			SUNFLOWER_CHAIN_MAZE_DONE = True
			return
		plans, ready, cnt, by_l, tot, lxs = agg
	if SUNFLOWER_POWER_TARGET == 0 and ws >= 16 and SNAKE_BOARD_SIZE != ws:
		dino_setup()
	d = len(plans)
	spd_r = 400 * 1.5 ** num_unlocked(Unlocks.Speed)
	act0_b = 200 / spd_r
	p0_zero = num_items(ITEM_POWER) < 1.0
	act = act0_b / 2 * 1.03
	L = 9
	if SUNFLOWER_POWER_TARGET > 0:
		gain = num_items(ITEM_POWER) - d * 0.5 * (ready - get_time() + 3)
		L = 0
		while L < 9 and gain < SUNFLOWER_POWER_TARGET:
			gain += per_pw * cnt[L]
			L += 1
	else:
		cut_tot = tot
		while L > 0 and tot - cut_tot < 9:
			L -= 1
			cut_tot -= cnt[L]
		# post-Megafarm-1 6x6 round: stock + boosted cuts predicts whether power lasts to the
		# Carrots 4 round (the 8x8 maze runs dry otherwise); if not, cut one more petal level
		if ws == 6 and L < 9 and num_items(ITEM_POWER) + per_pw * cut_tot < 208:
			L += 1
	mz_ok = SUNFLOWER_CHAIN_MAZE_DATA != None and d == len(SUNFLOWER_CHAIN_MAZE_DATA[2]) and (d == MAZE_EXPECTED_GRID_SIDE * MAZE_EXPECTED_GRID_SIDE or d == 4)
	est = 0.015 + d * 0.010
	if mz_ok:
		est += 0.03
	if d >= 16 and SUNFLOWER_POWER_TARGET > 0:
		est = 0.14
	if SNAKE_SETUP_WORKER_DRONES != None:
		dino_wait_setup()
	pe_d = -1
	pe_xy = None
	pe_done = False
	m0 = 999999999.0
	comp_est = 0.0
	mz_last = None
	if L > 0 and d <= 4:
		c4 = ws == 8 and d == 4 and num_unlocked(UNLOCK_CARROTS) < 4
		pa2 = c4 or ws == 6 and d == 2
		pa_t = act
		if pa2:
			pa_t = 2 * act
		pk_x = 0.0
		pe_mode = 0
		pe_cost = 0
		if ws == 8 and d == 4:
			if c4:
				pe_mode = 1
				pe_cost = get_cost(ENTITY_CARROT)[ITEM_HAY]
			else:
				pk_x = act
				if not mz_ok and SUNFLOWER_NEXT_CARROT_GOAL == None and num_unlocked(UNLOCK_PUMPKINS) == 4 and num_unlocked(UNLOCK_EXPAND) == 5:
					pe_mode = 2
					pe_cost = get_cost(ENTITY_PUMPKIN)[ITEM_CARROT]
		h_pe = None
		if cnt[0] and d >= 4:
			bm_ft = -1.0
			pe0_d = -1
			for i in range(d):
				pl0 = plans[i][0]
				if pl0:
					for fx, fy, ft in pl0:
						if ft > bm_ft:
							bm_ft = ft
							pe0_d = i
							pe_xy = fx, fy
			if pe0_d >= 0:
				h_pe = spawn_drone(sun_pe, pe_xy[0], pe_xy[1], ws, pe_mode, pe_cost)
				if h_pe != None:
					_npl0 = []
					for _q in plans[pe0_d][0]:
						if (_q[0], _q[1]) != pe_xy:
							_npl0.append(_q)
					plans[pe0_d][0] = _npl0 or None
					cnt[0] -= 1
					pe_done = True
				pe_xy = None
		comp_est = (0.06, 0.14, 0.22)[(ws >= 8) + (ws >= 12)]
		t_ref = get_time()
		T, m0, ts, pos_x, pos_y = sun_rebal(plans, d, ws, L, get_pos_x(), get_pos_y(), t_ref + est + comp_est + 2 * act, act, pa_t, pk_x, pa2)
		if h_pe != None:
			wait_for(h_pe)
		if mz_ok:
			mz_last = []
			for i in range(d):
				mz_last.append((pos_x[i], pos_y[i]))
	else:
		t_ref = get_time()
		T = [0]
		d_pe = 4
		if SUNFLOWER_NEXT_CARROT_GOAL == None or mz_ok:
			d_pe = 99
		now = t_ref + est + 4 * act
		ts = []
		for iter_idx in range(d):
			ts.append(now)
		tv = 0
		if L > 0:
			bl0 = by_l[0]
			if bl0:
				t_b0 = now
				if d >= d_pe:
					bc3 = -1.0
					for i, c12, c2, c3, pi0 in bl0:
						if c3 > bc3:
							bc3 = c3
							pe_d = i
							pe_xy, pe_alt = pi0
					dp = WRAP_DISTANCE_BY_SIZE[ws]
					t_b0 = now + (dp[get_pos_x() - pe_xy[0]] + dp[get_pos_y() - pe_xy[1]] + 10) * act
					T[0] = t_b0
					_npl0 = []
					for _q in plans[pe_d][0]:
						if (_q[0], _q[1]) != pe_xy:
							_npl0.append(_q)
					plans[pe_d][0] = _npl0
					cnt[0] -= 1
				for i, c12, c2, c3, pi0 in bl0:
					if c3 < m0:
						m0 = c3
					if i == pe_d:
						if _npl0:
							ts[i] = max(t_b0 + c12, pe_alt)
						else:
							ts[i] = t_b0
					else:
						ts[i] = max(t_b0 + c12, c3)
				tv = max(ts)
			T.append(tv)
			for li in range(1, L):
				bl = by_l[li]
				if bl:
					ntv = tv
					for i, c12, c2, c3, pi0 in bl:
						v = ts[i] + c12
						v2 = tv + c2
						if v2 > v:
							v = v2
						if c3 > v:
							v = c3
						ts[i] = v
						if v > ntv:
							ntv = v
					tv = ntv
				T.append(tv)
		if mz_ok:
			mz_last = []
			for i in range(d):
				c = 0, 0
				pl = plans[i]
				for r in pl[::-1]:
					if r != None:
						c = r[-1][0], r[-1][1]
						break
				mz_last.append(c)
	mz_asg = None
	mz = None
	if mz_ok:
		SUNFLOWER_CHAIN_MAZE_DONE = True
		st = SUNFLOWER_CHAIN_MAZE_DATA[2]
		gx = (MAZE_EXPECTED_GRID_SIDE, 2)[d == 4]
		gy = d // gx
		mz_asg = []
		used = set()
		for lx, ly in mz_last:
			j = lx * gx // ws + ly * gy // ws * gx
			if j < d and j not in used:
				mz_asg.append(j)
				used.add(j)
			else:
				mz_asg.append(-1)
		j = 0
		for i in range(d):
			if mz_asg[i] < 0:
				while j in used:
					j += 1
				mz_asg[i] = j
				used.add(j)
			if mz_asg[i] == 0:
				mz_asg[i], mz_asg[0] = mz_asg[0], 0
		start_at = 0
		act0 = act0_b / 2
		dxt = WRAP_DISTANCE_BY_SIZE[ws]
		for i in range(d):
			x = st[mz_asg[i]]
			lx, ly = mz_last[i]
			start_at = max(start_at, ts[i] + act0 * (dxt[x % ws - lx] + dxt[x // ws - ly]))
	rem = get_time() - (t_ref + est + comp_est)
	if rem > 0:
		if pe_d >= 0:
			T[0] += rem
		for li in range(1, len(T)):
			T[li] += rem
		if mz_asg != None:
			start_at += rem
	if mz_asg != None:
		mz = mz_asg, SUNFLOWER_CHAIN_MAZE_DATA[0], SUNFLOWER_CHAIN_MAZE_DATA[1], st, start_at, SUNFLOWER_CHAIN_MAZE_DATA[3]
	P = [0]
	t0_b = get_time()
	p_off = 2.0
	if d == 4 and pe_d < 0 and not pe_done:
		p_off = 8.5
	p_now = num_items(ITEM_POWER)
	br_b = d * spd_r / 3000.0
	p_acc = p_now - p_off
	if cnt[0] and m0 < 99999999.0:
		if m0 > t0_b and (p0_zero or p_now < (m0 - t0_b) * br_b):
			t0_b = m0
			p_acc = -p_off
	for li in range(L):
		p_acc += cnt[li] * per_pw
		P.append(p_acc)
	if (pe_d >= 0 or pe_done) and not cnt[0]:
		P[1] = 9999999.0
	a_sc = plans, T, L, mz, P, t0_b, br_b, pe_d, pe_xy
	if mz != None and d <= 4:
		global SUNFLOWER_WEIRD_START_STOCK
		SUNFLOWER_WEIRD_START_STOCK = num_items(ITEM_WEIRD_SUBSTANCE)
		hs_sc = []
		for si in range(1, d):
			h = spawn_drone(sun_cut2, si, d, a_sc)
			if h != None:
				hs_sc.append((h, False))
		mz_after_exp_live(sun_cut2(0, d, a_sc), hs_sc, mz[1], mz[2], d, mz[5])
	else:
		fan(sun_cut2, 0, d, d, a_sc)
SUNFLOWER_POWER_TARGET = 0
SUNFLOWER_WEIRD_START_STOCK = 0
CARROTS_4_PLAN_INDEX = -1
def power_check():
	if not num_unlocked(UNLOCK_SUNFLOWERS):
		return
	farm_size = get_world_size()
	drone_cap = max_drones()
	if drone_cap == 1:
		if farm_size >= 4 and num_items(ITEM_POWER) < MINI_POWER_LOW_THRESHOLD:
			power_mini()
		return
	if farm_size < 6:
		return
	active_drones = min(drone_cap, farm_size)
	power_threshold = 50 * active_drones
	if active_drones <= 2:
		power_threshold = 20 * active_drones
	elif active_drones == 4:
		global PUMPKIN_CARROT_MULTIPLIER
		if farm_size == 8:
			power_threshold = 140
			pumpkin_level = num_unlocked(UNLOCK_PUMPKINS)
			if pumpkin_level == 2 or pumpkin_level >= 4:
				power_threshold = 180
			PUMPKIN_CARROT_MULTIPLIER = 1.26
			if pumpkin_level >= 4 and num_unlocked(Unlocks.Fertilizer) == 2:
				unlock(Unlocks.Fertilizer)
		elif farm_size == 12:
			power_threshold = 120
			PUMPKIN_CARROT_MULTIPLIER = 1.4
			if num_unlocked(UNLOCK_CACTUS) >= 2:
				power_threshold = 100
	elif drone_cap >= 16:
		power_threshold = 360
	maze_level = num_unlocked(Unlocks.Mazes)
	if farm_size >= 16 and num_unlocked(UNLOCK_CACTUS) < 3:
		power_threshold = 1500
	elif maze_level >= 4 or num_unlocked(Unlocks.Dinosaurs) >= 1:
		power_threshold = 100
	has_bone = num_items(ITEM_BONE) > 0
	if maze_level >= 5:
		power_threshold = (145, 115)[has_bone]
	if num_items(ITEM_POWER) < power_threshold:
		global SUNFLOWER_POWER_TARGET
		global SUNFLOWER_CHAIN_MIXED_GOAL
		global SUNFLOWER_CHAIN_PLAN_INDEX
		global PUMPKIN_CHAIN_ROUNDS_LEFT
		if maze_level >= 5:
			SUNFLOWER_POWER_TARGET = (1160, 1020)[has_bone]
		elif active_drones == 4 and farm_size == 8:
			if num_unlocked(UNLOCK_CARROTS) < 4 and ACTIVE_UNLOCK_PLAN != None:
				global CARROTS_4_PLAN_INDEX
				if CARROTS_4_PLAN_INDEX < 0:
					for plan_step_idx in range(len(ACTIVE_UNLOCK_PLAN)):
						if ACTIVE_UNLOCK_PLAN[plan_step_idx] == (UNLOCK_CARROTS, 4):
							CARROTS_4_PLAN_INDEX = plan_step_idx
							break
				if CARROTS_4_PLAN_INDEX >= 0:
					SUNFLOWER_CHAIN_PLAN_INDEX = CARROTS_4_PLAN_INDEX
					SUNFLOWER_CHAIN_MIXED_GOAL = set_need(ACTIVE_UNLOCK_PLAN, CARROTS_4_PLAN_INDEX)
			elif num_unlocked(UNLOCK_PUMPKINS) == 4 and num_unlocked(UNLOCK_EXPAND) == 5 and PUMPKIN_CHAIN_ROUNDS_LEFT == 0:
				pumpkin_mult = UNLOCK_LEVEL_MULTIPLIERS[4]
				pumpkin_rounds_needed = (get_cost(UNLOCK_EXPAND)[ITEM_PUMPKIN] - num_items(ITEM_PUMPKIN) + 384 * pumpkin_mult - 1) // (384 * pumpkin_mult)
				if pumpkin_rounds_needed >= 2 and num_items(ITEM_CARROT) >= max(128 * pumpkin_mult, pumpkin_rounds_needed * 64 * pumpkin_mult * 1.26):
					PUMPKIN_CHAIN_ROUNDS_LEFT = pumpkin_rounds_needed
		power_round()
		SUNFLOWER_POWER_TARGET = 0
		SUNFLOWER_CHAIN_MIXED_GOAL = None
		SUNFLOWER_CHAIN_PLAN_INDEX = -1
def fan(worker_fn, start_drone, end_drone, total_drones, job_arg):
	# job(i, d, a) on drones lo..hi-1: each drone hands the upper half of its range to a new drone,
	# so the last one starts after log2(d) spawns instead of d - 1
	worker_handles = []
	unspawned_ranges = []
	while end_drone - start_drone > 1:
		mid_drone = (start_drone + end_drone + 1) // 2
		drone_handle = spawn_drone(fan, worker_fn, mid_drone, end_drone, total_drones, job_arg)
		if drone_handle == None:
			unspawned_ranges.append((mid_drone, end_drone))
		else:
			worker_handles.append(drone_handle)
		end_drone = mid_drone
	worker_fn(start_drone, total_drones, job_arg)
	for fallback_range in unspawned_ranges:
		fan(worker_fn, fallback_range[0], fallback_range[1], total_drones, job_arg)
	for drone_handle in worker_handles:
		wait_for(drone_handle)
PUMPKIN_MIN_WATER_LEVEL = 0.2
PUMPKIN_CARROT_MULTIPLIER = 1.4
PUMPKIN_EXTRA_CARROT_CREDIT = 0
PUMPKIN_SHORT_MOVE_TABLE = None
PUMPKIN_SLICE_CACHE = {}
def pk_mk_loop(w, h, st, ds, x0, y0, has_g):
	dmap = {'N': (North, 0, 1, 1), 'E': (East, 1, 0, st), 'S': (South, 0, -1, -1), 'W': (West, -1, 0, -st)}
	dirs = []
	steps = []
	x = x0
	y = y0
	pos = x * st + y
	i = 0
	g = None
	if has_g:
		z = [0, 0, 0, 0, 0, 0][:h]
		g = []
		for ix in range(w):
			g.append(list(z))
	for ch in ds:
		d, dx, dy, dp = dmap[ch]
		if has_g:
			g[x][y] = i
			x += dx
			y += dy
		dirs.append(d)
		steps.append((i, pos, d))
		pos += dp
		i += 1
	if not has_g:
		steps.append((i, pos, None))
	return g, dirs, steps
def pk_tab(tk):
	global PUMPKIN_SHORT_MOVE_TABLE
	if PUMPKIN_SHORT_MOVE_TABLE == None:
		PUMPKIN_SHORT_MOVE_TABLE = [None, None, None, None, None, None, None]
	e = PUMPKIN_SHORT_MOVE_TABLE[tk]
	if e != None:
		return e
	if tk == 0:
		pi, ps, xl, yl, pa, pb = 5, 6, (1, 2, 4, 5), (1, 2, 3, 4, 5, 0, 1, 2, 3, 4, 5), 6, 1
	elif tk == 2:
		pi, ps, xl, yl, pa, pb = 6, 12, (1, 2, 3, 4, 5, 7, 8, 9, 10, 11), (7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5), 6, 7
	else:
		pi, ps, xl, yl, pa, pb = 4, 8, (1, 2, 3, 5, 6, 7), (5, 6, 7, 0, 1, 2, 3), 4, 5
	gp = PUMPKIN_SHORT_MOVE_TABLE[pi]
	if gp == None:
		xs = FAST_MOVE_X_STEPS[ps]
		ys = FAST_MOVE_Y_STEPS[ps]
		gp = list(ys[:pa])
		for xi in xl:
			xv = xs[xi]
			for yi in yl:
				gp.append(xv + ys[yi])
		for yi in range(pb, ps):
			gp.append(ys[yi])
		PUMPKIN_SHORT_MOVE_TABLE[pi] = gp
	if tk <= 2:
		w, h, st, ds = ((3, 6, 11, 'NNNNNEESWSESWSESWW'), (4, 4, 7, 'NNNEEESWWSEESWWW'), (6, 6, 11, 'NNNNNEEEEESWWWWSEEEESWWWWSEEEESWWWWW'))[tk]
		g, ld, ls = pk_mk_loop(w, h, st, ds, 0, 0, True)
		e = w * h, st, g, ld + ld, ls + ls, gp, False
	else:
		e = []
		for x0, y0, ds in ((0, 0, 'NNEESSWN'), (0, 2, 'SSEENNWS'), (2, 0, 'NNWWSSEN'), (2, 2, 'SSWWNNES')):
			u0, ld, ls = pk_mk_loop(3, 3, 7, ds, x0, y0, False)
			e.append((9, 7, None, ld, ls, gp, True))
	PUMPKIN_SHORT_MOVE_TABLE[tk] = e
	return e
ENTITY_CACTUS = Entities.Cactus
CACTUS_12X12_TILE_COUNT = 111
LAST_CACTUS_12X12_TIME = -99.0
LAST_CACTUS_16X16_TIME = -99.0
def _free_slot_10(dl, pt, br):
	st = MIXED_GRID_ROUTE_CACHE
	if dl < 0:
		_n = -dl
		_xy = []
		for _y in range(_n):
			for _x in range(_n):
				_xy.append((_x, _y))
		st[_n] = _xy
		st[_n + 20] = ({_n: North, 1: East, -_n: South, -1: West}, {_n: (North, South, [North]), 1: (East, West, [East]), -_n: (South, North, [South]), -1: (West, East, [West])}, {North: (0, _n, South), East: (1, 1, West), South: (2, -_n, North), West: (3, -1, East)})
		return _xy
	s = 0
	if 0 in st:
		s = st[0]
	while s < 30:
		nt = get_time()
		if nt >= dl - 0.12 or num_items(ITEM_POWER) + nt * br >= pt - 2:
			return
		if s == 0:
			pk_tab(0)
		elif s < 3:
			_gk = 6, (s - 1) * 3, 3, False
			if _gk not in st:
				mh_init_g(6, (s - 1) * 3, 3, _gk)
		elif num_unlocked(Unlocks.Speed) < 5:
			return
		elif s < 6:
			pk_tab(s - 2)
		elif s < 12:
			_j = s - 6
			if _j < 2:
				_c0, _m = _j * 4, 4
			else:
				_c0, _m = (_j - 2) * 2, 2
			_gk = 8, _c0, _m, False
			if _gk not in st:
				mh_init_g(8, _c0, _m, _gk)
		elif s < 16:
			if s - 12 not in MIXED_8X8_BLOCK_CACHE:
				mh_init_8(s - 12)
		elif s < 20:
			_c0 = (s - 16) * 3
			if _c0 not in MIXED_12X12_STRIP_CACHE:
				mh_init_12(_c0)
		elif s < 24:
			_tk, _a, _b = ((1, 0, 16), (2, 0, 12), (2, 12, 24), (2, 24, 36))[s - 20]
			_L, _u1, _u2, _e3, _e4, _u5, _u6 = pk_tab(_tk)
			_L64 = _L * 64
			for _sa in range(_a, _b):
				PUMPKIN_SLICE_CACHE[_L64 + _sa] = _e4[_sa:_sa + _L], _e3[_sa:_sa + _L - 1]
		elif s < 27:
			_sz = (8, 12, 16)[s - 24]
			if _sz not in st:
				_free_slot_10(-_sz, 0, 0)
		else:
			if s == 27:
				b3_init()
			b3_d12((0, 2, 3)[s - 27], True)
		s += 1
		st[0] = s
	st[99] = 1
def _free_slot_11(cur, c, da, db, ta, tb):
	dif = da - db
	a = cur
	b = c
	if dif > 0:
		for iter_idx in range(dif):
			ta, rm, fm, a, x, pa, pb, dd, u8 = ta
	elif dif:
		for iter_idx in range(-dif):
			tb, rm, fm, b, x, pa, pb, dd, u8 = tb
	while a != b:
		ta, rm, fm, a, x, pa, pb, dd, u8 = ta
		tb, rm, fm, b, x, pa, pb, dd, u8 = tb
	u0, u1, u2, u3, u4, u5, u6, ld, u8 = ta
	return ld
def sun_pe(px, py, ws, mode, cost):
	go_n(px, py, ws)
	harvest()
	if mode == 2:
		if num_items(ITEM_CARROT) >= cost:
			plant(ENTITY_PUMPKIN)
	elif mode == 1:
		if (px + py) % 2 == 0:
			plant(ENTITY_TREE)
		elif num_items(ITEM_HAY) >= cost and num_items(ITEM_WOOD) >= cost:
			plant(ENTITY_CARROT)
ALL_DIRECTIONS = North, East, South, West
DIR_STEP_X = 0, 1, 0, -1
DIR_STEP_Y = 1, 0, -1, 0
OPPOSITE_DIR_INDEX = 2, 3, 0, 1
OPPOSITE_DIRECTIONS = South, West, North, East
MAZE_MAX_SECONDS = 90
MAZE_SIZE = 0
MAZE_MY_DRONE_ID = 0
MAZE_PARENT_DIR = {}
MAZE_TILE_DEPTH = {}
MAZE_TILE_OWNER = {}
MAZE_ROOT_TILE = 0
MAZE_WAITING_TILE = 0
MAZE_CURRENT_TILE = 0
MAZE_SHORTEST_PATHS = {}
MAZE_OPEN_NEIGHBORS = {}
MAZE_WALLS_TO_CHECK = {}
MAZE_RACE_DISTANCE = 4
MAZE_GRID_COLS = 1
MAZE_GRID_ROWS = 1
MAZE_MIN_TILES_TO_REPARK = 2
MAZE_SUBSTANCE_COST = 0
MAZE_GOLD_GOAL = 0
MAZE_START_TIME = 0
MAZE_ADOPT_NEIGHBOR_STEPS = 4
SUNFLOWER_CHAIN_MAZE_DATA = None
SUNFLOWER_CHAIN_MAZE_DONE = False
MAZE_EXPECTED_GRID_SIDE = 4
MAZE_MIDRUN_BUY_GOLD = 0
MAZE_MIDRUN_SPENT_GOLD = 0
MAZE_KNOWN_MAX_DRONES = 0
MAZE_SPAWNED_HELPER_DRONE = None
MAZE_HAS_SHORTCUT_WALL = False
MAZE_MAX_REPAIR_STEPS = 24
def mz_starts(maze_size, drone_count):
	if maze_size == 16 and drone_count == 16:
		return [33, 21, 41, 29, 98, 86, 106, 94, 161, 149, 169, 157, 226, 214, 234, 222]
	grid_rows = 1
	while (grid_rows + 1) * (grid_rows + 1) <= drone_count:
		grid_rows += 1
	while drone_count % grid_rows != 0:
		grid_rows -= 1
	grid_cols = drone_count // grid_rows
	start_tiles = []
	for row_index in range(grid_rows):
		for col_index in range(grid_cols):
			start_tiles.append((2 * col_index + 1) * maze_size // (2 * grid_cols) + (2 * row_index + 1) * maze_size // (2 * grid_rows) * maze_size)
	return start_tiles
def mz_life(drone_id, gold_goal, stop_time, start_tiles, maze_start_time, should_park):
	result = mz_life2(drone_id, gold_goal, stop_time, start_tiles, maze_start_time, should_park)
	if MAZE_SPAWNED_HELPER_DRONE != None:
		if not num_unlocked(Unlocks.Leaderboard):
			wait_for(MAZE_SPAWNED_HELPER_DRONE)
	return result
def mz_life2(drone_id, gold_goal, stop_time, start_tiles, maze_start_time, should_park):
	global MAZE_MAP_IS_COMPLETE
	MAZE_MAP_IS_COMPLETE = False
	global MAZE_RACE_DISTANCE
	global MAZE_ADOPT_NEIGHBOR_STEPS
	global MAZE_SIZE
	global MAZE_MY_DRONE_ID
	global MAZE_GRID_COLS
	global MAZE_GRID_ROWS
	maze_size = get_world_size()
	n_st = len(start_tiles)
	grid_rows = 1
	while (grid_rows + 1) * (grid_rows + 1) <= n_st:
		grid_rows += 1
	while n_st % grid_rows != 0:
		grid_rows -= 1
	MAZE_GRID_ROWS = grid_rows
	MAZE_GRID_COLS = n_st // grid_rows
	global MAZE_SUBSTANCE_COST
	global MAZE_GOLD_GOAL
	MAZE_SIZE = maze_size
	MAZE_MY_DRONE_ID = drone_id
	start_tile_owners = {}
	for start_index in range(n_st):
		start_tile_owners[start_tiles[start_index]] = start_index
	if n_st < 16:
		MAZE_ADOPT_NEIGHBOR_STEPS = 4
	else:
		global MAZE_DRONE_START_TILES
		MAZE_DRONE_START_TILES = start_tile_owners
		MAZE_ADOPT_NEIGHBOR_STEPS = 12
		MAZE_RACE_DISTANCE = 7
	_md = max_drones()
	if _md == 2:
		MAZE_RACE_DISTANCE = 4
	elif _md == 4 or _md == 8:
		MAZE_RACE_DISTANCE = 5
	maze_multiplier = UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(Unlocks.Mazes)]
	substance_cost = maze_size * maze_multiplier
	MAZE_SUBSTANCE_COST = substance_cost
	MAZE_GOLD_GOAL = gold_goal
	gold_per_treasure = maze_size * substance_cost
	if n_st == 1:
		root_tile = get_pos_x() + get_pos_y() * maze_size
		plant(ENTITY_BUSH)
		use_item(ITEM_WEIRD_SUBSTANCE, substance_cost)
	else:
		root_tile = start_tiles[drone_id]
		go_n(root_tile % maze_size, root_tile // maze_size, maze_size)
		if drone_id == 0:
			if get_entity_type() != ENTITY_GRASS:
				harvest()
			plant(ENTITY_BUSH)
			while get_time() < maze_start_time:
				continue
			use_item(ITEM_WEIRD_SUBSTANCE, substance_cost)
	entity_type = get_entity_type()
	while entity_type != ENTITY_HEDGE and entity_type != ENTITY_TREASURE:
		entity_type = get_entity_type()
	starting_gold = num_items(ITEM_GOLD)
	global MAZE_START_TIME
	MAZE_START_TIME = get_time()
	if get_pos_x() + get_pos_y() * maze_size != root_tile:
		mz_seek(root_tile, False)
	mz_explore3(start_tile_owners)
	mz_serve3(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park)
	if n_st == 16 and num_items(ITEM_GOLD) >= gold_goal:
		if gold_goal >= 1000000 and not SUNFLOWER_POWER_TARGET and unlock(Unlocks.Leaderboard):
			clear()
			return 0
		mz_hclr()
	return 0
MAZE_STARTING_GOLD = 0
MAZE_MAP_IS_COMPLETE = False
def mz_explore_edges(me, si, n, cost, goal, ret_state):
	global DIR_TILE_INDEX_OFFSET
	md = max_drones()
	DIR_TILE_INDEX_OFFSET = [n, 1, -n, -1]
	o0 = []
	o1 = []
	o2 = []
	o3 = []
	d0 = North, n, South, o2, 0
	d1 = East, 1, West, o3, 1
	d2 = South, -n, North, o0, 2
	d3 = West, -1, East, o1, 3
	e0 = North, n, South, d0
	e1 = East, 1, West, d1
	e2 = South, -n, North, d2
	e3 = West, -1, East, d3
	o0.append(e1)
	o0.append(e2)
	o0.append(e3)
	o1.append(e0)
	o1.append(e2)
	o1.append(e3)
	o2.append(e0)
	o2.append(e1)
	o2.append(e3)
	o3.append(e0)
	o3.append(e1)
	o3.append(e2)
	dp = {}
	for sc in si:
		dp[sc] = -1
	if me < 0:
		c0 = -1 - me
		fd0_, dk0_, rd0_, init_on, k0_ = (d0, d1, d2, d3)[ret_state]
		ret_state = False
		c = c0 + dk0_
		if get_ground_type(fd0_) == GROUND_SOIL:
			return [(c0, c, rd0_, fd0_)], []
		move(fd0_)
		if get_entity_type() == ENTITY_TREASURE:
			if num_items(ITEM_GOLD) < goal:
				use_item(ITEM_WEIRD_SUBSTANCE, cost)
		dp[c0] = 0
		dp[c] = 1
		edges = [(c0, c, rd0_, fd0_)]
		ea = edges.append
	else:
		c = get_pos_x() + get_pos_y() * n
		if not si:
			till()
		if get_entity_type() == ENTITY_TREASURE:
			if num_items(ITEM_GOLD) < goal:
				use_item(ITEM_WEIRD_SUBSTANCE, cost)
		dp[c] = 0
		if ret_state:
			pd = {c: (North, North, c)}
			order = [(c, c)]
			oa = order.append
			ac = []
			adj = {c: ac}
			cnt = {c: 1}
		else:
			edges = []
			ea = edges.append
		init_on = e0, e1, e2, e3
	stk = None
	ks = None
	pending = 0
	help_hs = []
	sp_c = []
	for fd, dk, rd, dt in init_on:
		if can_move(fd):
			nc = c + dk
			if nc in si or get_ground_type(fd) == GROUND_SOIL:
				dp[nc] = 1
				if ret_state:
					pd[nc] = rd, fd, c
					oa((nc, c))
					ac.append(nc)
					adj[nc] = [c]
					cnt[nc] = 1
				else:
					ea((c, nc, rd, fd))
			else:
				ks = dt, ks
				pending += 1
	nd = 0
	cur_di = None
	cur_nc = 0
	while True:
		if cur_di:
			fd, dk, rd, on, k = cur_di
			nc = cur_nc
			cur_di = None
		else:
			if not pending:
				break
			if ks:
				di, ks = ks
				pending -= 1
				if ks:
					if num_drones() < md:
						di2, k_r = ks
						nc2_ = c + di2[1]
						if nc2_ not in dp:
							if get_ground_type(di2[0]) != GROUND_SOIL:
								h = spawn_drone(mz_explore_edges, -1 - c, si, n, cost, goal, di2[4])
								if h:
									help_hs.append(h)
									dp[nc2_] = 1
									sp_c.append(nc2_)
									ks = k_r
									pending -= 1
				fd, dk, rd, on, k = di
				nc = c + dk
				if nc in dp:
					continue
				if get_ground_type(fd) == GROUND_SOIL:
					if ret_state:
						dp[nc] = nd + 1
						pd[nc] = rd, fd, c
						oa((nc, c))
						ac.append(nc)
						adj[nc] = [c]
						cnt[nc] = 1
					else:
						dp[nc] = 1
						ea((c, nc, rd, fd))
					continue
			else:
				rd, c, ac, ks, stk = stk
				move(rd)
				if get_entity_type() == ENTITY_TREASURE:
					if num_items(ITEM_GOLD) < goal:
						use_item(ITEM_WEIRD_SUBSTANCE, cost)
				nd -= 1
				continue
		move(fd)
		if get_entity_type() == ENTITY_TREASURE:
			if num_items(ITEM_GOLD) < goal:
				use_item(ITEM_WEIRD_SUBSTANCE, cost)
		if ret_state:
			oac = ac
			ac.append(nc)
			ac = [c]
			adj[nc] = ac
			cnt[nc] = 1
			pd[nc] = rd, fd, c
			oa((nc, c))
			stk = rd, c, oac, ks, stk
			nd += 1
			dp[nc] = nd
		else:
			ea((c, nc, rd, fd))
			stk = rd, c, None, ks, stk
			dp[nc] = 1
		c = nc
		if get_ground_type() == GROUND_SOIL:
			if pending:
				rd, c, ac, ks, stk = stk
				move(rd)
				if get_entity_type() == ENTITY_TREASURE:
					if num_items(ITEM_GOLD) < goal:
						use_item(ITEM_WEIRD_SUBSTANCE, cost)
				nd -= 1
			continue
		k1 = None
		k2 = None
		k3 = None
		for f2, dk2, r2, dt in on:
			if can_move(f2):
				nc0 = c + dk2
				if nc0 in dp:
					if dp[nc0] >= 0:
						continue
				elif get_ground_type(f2) != GROUND_SOIL:
					if k1:
						if k2:
							k3 = dt
						else:
							k2 = dt
					else:
						k1 = dt
						nc1 = nc0
					continue
				if ret_state:
					dp[nc0] = nd + 1
					pd[nc0] = r2, f2, c
					oa((nc0, c))
					ac.append(nc0)
					adj[nc0] = [c]
					cnt[nc0] = 1
				else:
					dp[nc0] = 1
					ea((c, nc0, r2, f2))
		if k2:
			till()
			while k2:
				if num_drones() >= md:
					break
				h = spawn_drone(mz_explore_edges, -1 - c, si, n, cost, goal, k2[4])
				if not h:
					break
				help_hs.append(h)
				nc2_ = c + k2[1]
				dp[nc2_] = 1
				sp_c.append(nc2_)
				k2 = k3
				k3 = None
			if k2:
				if k3:
					ks = k3, (k2, (k1, None))
					pending += 3
				else:
					ks = k2, (k1, None)
					pending += 2
			else:
				ks = None
				cur_di = k1
				cur_nc = nc1
		elif k1:
			ks = None
			cur_di = k1
			cur_nc = nc1
		elif pending:
			rd, c, ac, ks, stk = stk
			move(rd)
			if get_entity_type() == ENTITY_TREASURE:
				if num_items(ITEM_GOLD) < goal:
					use_item(ITEM_WEIRD_SUBSTANCE, cost)
			nd -= 1
	if ret_state:
		for sc in si:
			if dp[sc] < 0:
				dp.pop(sc)
		for sc in sp_c:
			if sc not in adj:
				dp.pop(sc)
		return adj, dp, pd, order, cnt, c, help_hs
	return edges, help_hs
def mz_after_exp_live(main_explore_result, worker_handles, gold_goal, stop_time, drone_count, should_park):
	global MAZE_MAP_IS_COMPLETE
	global MAZE_RACE_DISTANCE
	global MAZE_KNOWN_MAX_DRONES
	global MAZE_MY_DRONE_ID
	global MAZE_SUBSTANCE_COST
	global MAZE_GOLD_GOAL
	global MAZE_SPAWNED_HELPER_DRONE
	maze_size = get_world_size()
	maze_multiplier = UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(Unlocks.Mazes)]
	substance_cost = maze_size * maze_multiplier
	gold_per_treasure = maze_size * maze_size * maze_multiplier
	MAZE_SUBSTANCE_COST = substance_cost
	MAZE_GOLD_GOAL = gold_goal
	MAZE_MY_DRONE_ID = 0
	MAZE_SPAWNED_HELPER_DRONE = None
	MAZE_RACE_DISTANCE = (9, 4)[max_drones() == 2]
	starting_gold = MAZE_STARTING_GOLD
	merged_map_state = mz_wait_and_solve(main_explore_result, worker_handles, maze_size, substance_cost, gold_goal)
	if num_items(ITEM_GOLD) >= gold_goal:
		mz_hclr()
		return 0
	mz_finalize_merged(merged_map_state, maze_size, substance_cost, gold_goal)
	keep_max_drones = MAZE_MIDRUN_BUY_GOLD > 0
	MAZE_KNOWN_MAX_DRONES = (0, max_drones())[keep_max_drones]
	mz_splitq_m(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park, drone_count, keep_max_drones)
	serve_status, gold_goal = mz_serve_r(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park)
	if MAZE_SPAWNED_HELPER_DRONE:
		wait_for(MAZE_SPAWNED_HELPER_DRONE)
		MAZE_SPAWNED_HELPER_DRONE = None
	mz_hclr()
	MAZE_MAP_IS_COMPLETE = False
	if serve_status and num_items(ITEM_GOLD) < gold_goal and get_time() < stop_time:
		treasures_needed = (gold_goal - num_items(ITEM_GOLD)) // gold_per_treasure + 1
		if num_items(ITEM_WEIRD_SUBSTANCE) >= substance_cost * (min(treasures_needed, 300) + 1):
			maze_round(maze_size, gold_goal)
	return serve_status
def maze_round(requested_size, gold_goal):
	if max_drones() == 1:
		mz_serve_1d(gold_goal, 0, 0, 0)
		return
	global MAZE_KNOWN_MAX_DRONES
	global MAZE_STARTING_GOLD
	global MAZE_START_TIME
	global MAZE_MAP_IS_COMPLETE
	stop_time = get_time() + MAZE_MAX_SECONDS
	maze_size = get_world_size()
	if maze_size == 12:
		global SUNFLOWER_CHAIN_MIXED_GOAL
		if SUNFLOWER_CHAIN_MIXED_GOAL != None:
			for _hx in SUNFLOWER_CHAIN_MIXED_GOAL[1:]:
				wait_for(_hx)
			SUNFLOWER_CHAIN_MIXED_GOAL = None
	drone_count = min(max_drones(), maze_size * maze_size)
	should_park = drone_count >= 2
	start_tiles = mz_starts(maze_size, drone_count)
	_nc8 = maze_size == 8 and drone_count == 2
	_cx0 = (0, get_pos_x())[_nc8]
	_cy0 = (0, get_pos_y())[_nc8]
	start_distances = []
	for drone_index in range(len(start_tiles)):
		start_x = abs(start_tiles[drone_index] % maze_size - _cx0)
		start_y = abs(start_tiles[drone_index] // maze_size - _cy0)
		start_distances.append(min(start_x, maze_size - start_x) + min(start_y, maze_size - start_y))
	spawn_order = list(range(1, len(start_tiles)))
	for oi in range(len(spawn_order)):
		for ii in range(oi + 1, len(spawn_order)):
			if start_distances[spawn_order[ii]] > start_distances[spawn_order[oi]]:
				spawn_order[oi], spawn_order[ii] = spawn_order[ii], spawn_order[oi]
	step_seconds = 200 / (400 * 1.5 ** num_unlocked(Unlocks.Speed))
	is_life = drone_count == 1 or drone_count > 4
	if is_life:
		MAZE_MAP_IS_COMPLETE = False
		MAZE_KNOWN_MAX_DRONES = 0
		if MAZE_MIDRUN_BUY_GOLD > 0:
			MAZE_KNOWN_MAX_DRONES = max_drones()
	else:
		maze_multiplier = UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(Unlocks.Mazes)]
		substance_cost = maze_size * maze_multiplier
		start_tile_owners = {}
		for drone_index in range(len(start_tiles)):
			start_tile_owners[start_tiles[drone_index]] = drone_index
	if not _nc8:
		clear()
	if num_items(ITEM_POWER) > 0:
		step_seconds *= (0.50, 0.55)[is_life]
	spawn_start_time = get_time()
	maze_ready_time = spawn_start_time
	worker_handles = []
	for oi in range(len(spawn_order)):
		di = spawn_order[oi]
		if is_life:
			if not oi and num_items(ITEM_POWER) > 0:
				step_seconds *= 0.927
			wh = spawn_drone(mz_life, di, gold_goal, stop_time, start_tiles, 0, should_park)
		else:
			wh = spawn_drone(mz_exp_worker, di, start_tiles, maze_size, substance_cost, gold_goal)
		if wh:
			worker_handles.append((wh, (wh, False))[not is_life])
		maze_ready_time = max(maze_ready_time, spawn_start_time + step_seconds * (oi + (0.5, 1.5)[is_life] + start_distances[di]))
	if is_life:
		maze_ready_time = max(maze_ready_time, get_time() + step_seconds * (start_distances[0] + 2))
		mz_life(0, gold_goal, stop_time, start_tiles, maze_ready_time, should_park)
		for worker_handle in worker_handles:
			if num_unlocked(Unlocks.Leaderboard):
				return
			wait_for(worker_handle)
		mz_hclr()
		return
	maze_ready_time = max(maze_ready_time, get_time() + step_seconds * start_distances[0])
	root_tile = start_tiles[0]
	go_n(root_tile % maze_size, root_tile // maze_size, maze_size)
	if _nc8:
		_et0 = get_entity_type()
		if _et0 and _et0 != ENTITY_GRASS:
			harvest()
	plant(ENTITY_BUSH)
	while get_time() < maze_ready_time:
		continue
	use_item(ITEM_WEIRD_SUBSTANCE, substance_cost)
	MAZE_STARTING_GOLD = num_items(ITEM_GOLD)
	MAZE_START_TIME = get_time()
	mz_after_exp_live(mz_explore_edges(0, start_tile_owners, maze_size, substance_cost, gold_goal, True), worker_handles, gold_goal, stop_time, drone_count, should_park)
SNAKE_FREE_PATH_MAX_LEN = 30
SNAKE_LINEAR_CHECK_STEP = 32
SNAKE_EXTRA_SAFE_TILES = 1
SNAKE_BOARD_SIZE = 0
SNAKE_TOTAL_TILES = 0
SNAKE_BLOCK_MODE_MIN_LEN = 86
SNAKE_LOOP_INDEX_GRID = []
SNAKE_TILE_X_LIST = []
SNAKE_TILE_Y_LIST = []
SNAKE_TILE_NEIGHBORS = []
SNAKE_LOOP_NEXT_DIRS = []
SNAKE_TILE_OCCUPIED_UNTIL = []
SNAKE_VISITED_HISTORY = []
SNAKE_NEIGHBORS_PADDED = []
SNAKE_CORNER_NEIGHBORS = []
MAZE_VOR8_TMP = []
SNAKE_DIR_PRIORITY_ORDERS = []
SNAKE_FLOOD_VISITED_STAMP = []
SNAKE_BLOCKED_TILE_STAMP = []
LAST_SNAKE_CACTUS_STOCK = 0
LAST_SNAKE_POWER_STOCK = 0
SNAKE_SHORTCUT_JUMP_TABLE = None
SNAKE_SHORTCUT_DIR_TABLE = None
SNAKE_BACKGROUND_TABLES_DRONE = None
def sun_ev(cx, cy, cur, lbar, seq, dpt, pa_t):
	for fx, fy, ft in seq:
		arr = cur + dpt[fx - cx] + dpt[fy - cy]
		if arr < lbar:
			arr = lbar
		if ft > arr:
			cur = ft + pa_t
		else:
			cur = arr + pa_t
		cx = fx
		cy = fy
	return cur, cx, cy
SNAKE_BACKGROUND_STARTED_FLAG = [False]
SNAKE_BLOCK_BUILD_DRONE = None
SNAKE_BLOCK_ROW_POSITIONS = None
SNAKE_TILE_TO_BLOCK_INFO = None
def sun_rebal(plans, d, ws, L, sx, sy, now, act, pa_t, pk_x, pa2):
	dp = WRAP_DISTANCE_BY_SIZE[ws]
	dpt = []
	for dv in dp:
		dpt.append(dv * act)
	pos_x, pos_y, ts = [], [], []
	for _i in range(d):
		pos_x.append(sx)
		pos_y.append(sy)
		ts.append(now)
	T = [0]
	lbar = now
	m0 = 999999999.0
	for li in range(L):
		seqs, fins, exs, eys = [], [], [], []
		for i in range(d):
			pl_i = plans[i][li]
			if pl_i:
				f, ex, ey = sun_ev(pos_x[i], pos_y[i], ts[i], lbar, pl_i, dpt, pa_t)
				seqs.append(pl_i)
			else:
				f = lbar
				ex = pos_x[i]
				ey = pos_y[i]
				seqs.append([])
			fins.append(f)
			exs.append(ex)
			eys.append(ey)
		for _it in range(5):
			b = 0
			bm = fins[0]
			mn = bm
			for i in range(1, d):
				fi = fins[i]
				if fi > bm:
					bm = fi
					b = i
				elif fi < mn:
					mn = fi
			if bm - mn <= pa_t:
				break
			sb = seqs[b]
			nsb = len(sb)
			if nsb <= 1:
				break
			lim = bm - pa_t
			cands = []
			for j in range(d):
				fj = fins[j]
				if fj < lim:
					if seqs[j]:
						cands.append((j, fj, exs[j], eys[j]))
					else:
						cands.append((j, ts[j], pos_x[j], pos_y[j]))
			if not cands:
				break
			best_sc = bm - 0.002
			best_lim = best_sc - pa_t
			best_p = -1
			best_j = -1
			best_fj = 0.0
			if pa2:
				idxs = range(nsb)
			else:
				idxs = 0, nsb - 1
			px0 = pos_x[b]
			py0 = pos_y[b]
			tsb_lt = ts[b] < lbar
			nsb1 = nsb - 1
			for fi_idx in idxs:
				fx, fy, ft = sb[fi_idx]
				if ft >= best_lim:
					continue
				if fi_idx:
					px_b, py_b, _pt = sb[fi_idx - 1]
				else:
					px_b = px0
					py_b = py0
				if fi_idx == nsb1:
					est_fb = lim - dpt[fx - px_b] - dpt[fy - py_b]
				elif not fi_idx and tsb_lt:
					est_fb = lim
				else:
					nx_b, ny_b, _nt = sb[fi_idx + 1]
					est_fb = lim - (dpt[fx - px_b] + dpt[fy - py_b] + dpt[nx_b - fx] + dpt[ny_b - fy] - dpt[nx_b - px_b] - dpt[ny_b - py_b])
				if est_fb >= best_sc:
					continue
				for j, fj, jx, jy in cands:
					if fj >= best_lim:
						continue
					arr_j = fj + dpt[fx - jx] + dpt[fy - jy]
					if arr_j < lbar:
						arr_j = lbar
					if arr_j < best_lim:
						if ft > arr_j:
							fj_n = ft + pa_t
						else:
							fj_n = arr_j + pa_t
						if est_fb > fj_n:
							best_sc = est_fb
						else:
							best_sc = fj_n
						best_lim = best_sc - pa_t
						best_p = fi_idx
						best_j = j
						best_fj = fj_n
			if best_j < 0:
				break
			item = sb.pop(best_p)
			fb_r, ex_b, ey_b = sun_ev(px0, py0, ts[b], lbar, sb, dpt, pa_t)
			sj = seqs[best_j]
			if pa2 and sj:
				fx, fy, _ft = item
				bg = len(sj)
				bgd = dp[fx - exs[best_j]] + dp[fy - eys[best_j]]
				cx = pos_x[best_j]
				cy = pos_y[best_j]
				p = 0
				for nx, ny, _nt in sj:
					gd = dp[fx - cx] + dp[fy - cy] + dp[nx - fx] + dp[ny - fy] - dp[nx - cx] - dp[ny - cy]
					if gd < bgd:
						bgd = gd
						bg = p
					cx = nx
					cy = ny
					p += 1
				sj.insert(bg, item)
				ins_idx = bg
				fj_r, ex_j, ey_j = sun_ev(pos_x[best_j], pos_y[best_j], ts[best_j], lbar, sj, dpt, pa_t)
			else:
				sj.append(item)
				ins_idx = len(sj) - 1
				fj_r = best_fj
				ex_j = item[0]
				ey_j = item[1]
			if fb_r < bm - 0.0001 and fj_r < bm - 0.0001:
				fins[b], exs[b], eys[b] = fb_r, ex_b, ey_b
				fins[best_j], exs[best_j], eys[best_j] = fj_r, ex_j, ey_j
			else:
				sj.pop(ins_idx)
				sb.insert(best_p, item)
				break
		next_bar = lbar
		for i in range(d):
			sq = seqs[i]
			if sq:
				f = fins[i] + pk_x
				pos_x[i] = exs[i]
				pos_y[i] = eys[i]
				ts[i] = f
				if f > next_bar:
					next_bar = f
				if not li:
					if f < m0:
						m0 = f
				plans[i][li] = sq
			else:
				plans[i][li] = None
		T.append(next_bar)
		lbar = next_bar
	return T, m0, ts, pos_x, pos_y
SNAKE_SETUP_WORKER_DRONES = None
SNAKE_EMPTY_DIR_LIST = []
SNAKE_FLOOD_STAMP_STEP = 0
SNAKE_APPLE_TILE = -1
SNAKE_HELPER_MAX_LEN = 25
SNAKE_HELPER_CHAIN_LEN = 25
LS_PW = 0
SNAKE_OCCUPIED_SYNC_INDEX = 0
SNAKE_BONE_GOAL = 0
SNAKE_TARGET_LENGTH = 1000000000
def carrots_for(carrot_goal):
	# make sure n carrots are on hand (seeds for pumpkins / sunflowers)
	while num_items(ITEM_CARROT) < carrot_goal:
		carrot_overshoot_mult = 2
		if num_unlocked(UNLOCK_CARROTS) >= 6:
			if PK_HOLD_UNTIL:
				return
			carrot_overshoot_mult = 1.4
			if get_world_size() >= 16:
				carrot_overshoot_mult = 1.0
		crop_goals = with_seeds({ITEM_CARROT: carrot_goal * carrot_overshoot_mult})
		mixed_round((crop_goals, crop_goals, {ITEM_CARROT: carrot_goal}, 0))
PUMPKIN_TO_CACTUS_ARGS = None
PUMPKIN_TO_CACTUS_12X12_ARGS = None
PK_HOLD_UNTIL = 0
PUMPKIN_CHAIN_ROUNDS_LEFT = 0
PUMPKIN_ALREADY_CHAINED = False
SUNFLOWER_DRONE_ORDER = None
SUNFLOWER_PREBUILT_ROUND = None
STOP_MIXED_ON_CARROT_GOAL = False
SUNFLOWER_NEXT_CARROT_GOAL = None
SUNFLOWER_CHAIN_MIXED_GOAL = None
SUNFLOWER_CHAIN_PLAN_INDEX = -1
SUNFLOWER_CHAIN_MIXED_DONE = False
MIXED_FARM_ITEM_SET = {ITEM_HAY, ITEM_WOOD, ITEM_CARROT}
def farm(target_item, target_amount):
	global SNAKE_BONE_GOAL
	global PUMPKIN_TO_CACTUS_ARGS
	global SUNFLOWER_NEXT_CARROT_GOAL
	global PUMPKIN_CHAIN_ROUNDS_LEFT
	global PUMPKIN_ALREADY_CHAINED
	global LAST_CACTUS_16X16_TIME
	if target_item == ITEM_PUMPKIN and num_unlocked(UNLOCK_CACTUS) == 2 and num_unlocked(UNLOCK_EXPAND) >= 7 and get_world_size() == 16 and drones() == 16:
		unlock_multiplier = UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_PUMPKINS)]
		rounds_needed = (target_amount + 65000 - num_items(ITEM_PUMPKIN) + 1536 * unlock_multiplier - 1) // (1536 * unlock_multiplier)
		carrot_goal = max(512 * unlock_multiplier, rounds_needed * 256 * unlock_multiplier * 1.24 + 256)
		if num_items(ITEM_CARROT) < carrot_goal:
			_cg = {ITEM_CARROT: carrot_goal}
			SUNFLOWER_NEXT_CARROT_GOAL = _cg, _cg, _cg
			pk_chain_setup(rounds_needed)
	if target_item != ITEM_GOLD:
		power_check()
	SUNFLOWER_NEXT_CARROT_GOAL = None
	PUMPKIN_CHAIN_ROUNDS_LEFT = 0
	global SUNFLOWER_DRONE_ORDER
	SUNFLOWER_DRONE_ORDER = None
	global STOP_MIXED_ON_CARROT_GOAL
	STOP_MIXED_ON_CARROT_GOAL = False
	global SUNFLOWER_PREBUILT_ROUND
	SUNFLOWER_PREBUILT_ROUND = None
	world_size = get_world_size()
	if PUMPKIN_ALREADY_CHAINED:
		PUMPKIN_ALREADY_CHAINED = False
		if PUMPKIN_TO_CACTUS_ARGS == 0:
			if get_entity_type() != ENTITY_CACTUS:
				go_n(0, 0, world_size)
			harvest()
			LAST_CACTUS_16X16_TIME = get_time()
		elif get_entity_type() == ENTITY_PUMPKIN:
			harvest()
		PUMPKIN_TO_CACTUS_ARGS = None
		return
	PUMPKIN_TO_CACTUS_ARGS = None
	field_tiles = world_size * world_size
	cac_lvl = num_unlocked(UNLOCK_CACTUS)
	if target_item == ITEM_PUMPKIN:
		pk_lvl = num_unlocked(UNLOCK_PUMPKINS)
		exp_lvl = num_unlocked(UNLOCK_EXPAND)
		if cac_lvl == 0 and world_size == 12 and pk_lvl >= 4:
			target_amount += 19800
		if exp_lvl == 6 and num_unlocked(UNLOCK_MEGAFARM) >= 4:
			target_amount += 10000
		unlock_multiplier = UNLOCK_LEVEL_MULTIPLIERS[pk_lvl]
		carrot_goal = field_tiles * 2 * unlock_multiplier
		if num_items(ITEM_CARROT) < carrot_goal or exp_lvl >= 6:
			rounds_needed = (target_amount - num_items(ITEM_PUMPKIN)) // (field_tiles * min(world_size, 6) * unlock_multiplier) + 1
			carrot_seed_factor = 1.1
			if world_size == 8 and drones() == 4:
				carrot_seed_factor = 1.26
				if pk_lvl == 2:
					carrot_seed_factor = 0.88
			carrot_goal = max(carrot_goal, rounds_needed * field_tiles * unlock_multiplier * carrot_seed_factor)
		global PUMPKIN_EXTRA_CARROT_CREDIT
		chain_status = False
		if exp_lvl == 6 and num_unlocked(UNLOCK_MEGAFARM) >= 4 and num_items(ITEM_CARROT) < carrot_goal:
			pumpkins_per_round = field_tiles * 6 * unlock_multiplier
			chain_status = pk_chain12(carrot_goal, (target_amount - num_items(ITEM_PUMPKIN) + pumpkins_per_round - 1) // pumpkins_per_round)
			if chain_status == 2:
				return
			if not chain_status:
				carrots_for(carrot_goal)
			PUMPKIN_EXTRA_CARROT_CREDIT = 3500
		elif world_size == 8 and drones() == 4 and pk_lvl == 2:
			carrots_for(carrot_goal)
			PUMPKIN_EXTRA_CARROT_CREDIT = 220
		elif world_size == 12 and drones() == 4 and pk_lvl == 4:
			carrots_for(4000)
			PUMPKIN_EXTRA_CARROT_CREDIT = 5000
			if cac_lvl == 0 and num_items(ITEM_WEIRD_SUBSTANCE) >= 10:
				global PUMPKIN_TO_CACTUS_12X12_ARGS
				PUMPKIN_TO_CACTUS_12X12_ARGS = (2, 1, 1, 1), True, True
		else:
			carrots_for(carrot_goal)
		if not chain_status:
			pumpkin_round(target_amount)
		global PK_HOLD_UNTIL
		PK_HOLD_UNTIL = 0
		PUMPKIN_TO_CACTUS_ARGS = None
		PUMPKIN_TO_CACTUS_12X12_ARGS = None
		PUMPKIN_EXTRA_CARROT_CREDIT = 0
		expand7_pumpkin_cost = get_cost(UNLOCK_EXPAND)[ITEM_PUMPKIN]
		if num_unlocked(UNLOCK_EXPAND) == 6 and expand7_pumpkin_cost <= num_items(ITEM_PUMPKIN) < expand7_pumpkin_cost + 10000:
			carrots_for(field_tiles * 2 * unlock_multiplier)
			pumpkin_round(expand7_pumpkin_cost + 10000)
	elif target_item == ITEM_WEIRD_SUBSTANCE and cac_lvl == 0:
		_wd = drones()
		fan(wsub_job, 0, _wd, _wd, target_amount)
	elif target_item == ITEM_CACTUS or target_item == ITEM_WEIRD_SUBSTANCE:
		cac_mult = UNLOCK_LEVEL_MULTIPLIERS[cac_lvl]
		pumpkin_per_cactus_tile = 2 * cac_mult
		while num_items(ITEM_PUMPKIN) < field_tiles * pumpkin_per_cactus_tile:
			farm(ITEM_PUMPKIN, field_tiles * pumpkin_per_cactus_tile)
		make_weird_cactus = target_item == ITEM_WEIRD_SUBSTANCE or num_unlocked(Unlocks.Mazes) >= 3 and num_items(ITEM_WEIRD_SUBSTANCE) < 15500
		cactus_rounds = 1
		if not make_weird_cactus or cac_lvl >= 3 and num_items(ITEM_WEIRD_SUBSTANCE) >= 80:
			cactus_grid_tiles = bd_cells_n()
			cactus_per_round = cactus_grid_tiles * cactus_grid_tiles * cac_mult
			if cac_lvl >= 3:
				target_amount = cac_need(target_amount, make_weird_cactus)
			_dr = drones()
			power_round_limit = (num_items(ITEM_POWER) - 100) // _dr
			if _dr >= 16 and num_items(ITEM_POWER) >= 220:
				power_round_limit = 999
			weird_round_limit = num_items(ITEM_WEIRD_SUBSTANCE) // (2 * _dr)
			if make_weird_cactus:
				weird_round_limit = 999
			cactus_rounds = max(1, min((target_amount - num_items(ITEM_CACTUS) + cactus_per_round - 1) // cactus_per_round, num_items(ITEM_PUMPKIN) // (cactus_grid_tiles * pumpkin_per_cactus_tile), power_round_limit, weird_round_limit))
		cactus_round(make_weird_cactus, cactus_rounds)
	elif target_item == ITEM_GOLD:
		global SUNFLOWER_CHAIN_MAZE_DONE
		mz_lvl = num_unlocked(Unlocks.Mazes)
		md_cap = max_drones()
		unlock_multiplier = UNLOCK_LEVEL_MULTIPLIERS[mz_lvl]
		maze_weird_cost = world_size * unlock_multiplier
		_g_per = world_size * maze_weird_cost
		treasures_needed = (target_amount - num_items(ITEM_GOLD) + _g_per - 1) // _g_per
		if md_cap > 1:
			treasures_needed += 1
		weird_needed = min(treasures_needed, 300) * maze_weird_cost
		if md_cap == 1 and num_unlocked(UNLOCK_SUNFLOWERS) > 0 and num_items(ITEM_POWER) < 25:
			power_round()
		if num_items(ITEM_WEIRD_SUBSTANCE) < weird_needed:
			if world_size == 8 and md_cap == 2 and cac_lvl == 0 and num_items(ITEM_POWER) >= 45:
				global MAZE_STARTING_GOLD
				global MAZE_START_TIME
				global MAZE_SIZE
				global DIR_TILE_INDEX_OFFSET
				MAZE_SIZE = 8
				DIR_TILE_INDEX_OFFSET = [8, 1, -8, -1]
				start_tiles = mz_starts(8, 2)
				start_tile_owners = {start_tiles[0]: 0, start_tiles[1]: 1}
				wh = spawn_drone(_free_slot_8, weird_needed, start_tiles, 8, maze_weird_cost, target_amount)
				if wh:
					wsub_job(0, 2, weird_needed)
					start_tile_owners = {}
					_et = get_entity_type()
					while _et != ENTITY_HEDGE and _et != ENTITY_TREASURE:
						if _et != ENTITY_BUSH:
							if _et and _et != ENTITY_GRASS:
								harvest()
							plant(ENTITY_BUSH)
						use_item(ITEM_WEIRD_SUBSTANCE, maze_weird_cost)
						_et = get_entity_type()
					MAZE_STARTING_GOLD = num_items(ITEM_GOLD)
					MAZE_START_TIME = get_time()
					mz_after_exp_live(mz_explore_edges(0, start_tile_owners, 8, maze_weird_cost, target_amount, True), [(wh, False)], target_amount, get_time() + MAZE_MAX_SECONDS, 2, True)
					return
			farm(ITEM_WEIRD_SUBSTANCE, weird_needed)
		else:
			_md = min(md_cap, field_tiles)
			power_needed = _md * (min(treasures_needed, 600) * 0.22 + 12)
			if MAZE_MIDRUN_BUY_GOLD > 0:
				pre_buy_treasures = (MAZE_MIDRUN_BUY_GOLD - num_items(ITEM_GOLD)) // _g_per + 1
				power_needed = _md * (pre_buy_treasures * 0.22 + 12 + 2 * ((treasures_needed - pre_buy_treasures) * 0.22 + 12))
			if md_cap == 1:
				power_needed = max(power_needed, 25)
			min_power_threshold = power_needed
			if mz_lvl >= 4:
				global LS_H
				if LS_H != None:
					if not has_finished(LS_H):
						LS_H = None
						ls_main()
						return
					LS_H = None
				global MAZE_RACE_DISTANCE
				MAZE_RACE_DISTANCE = 9
				min_power_threshold = power_needed * 0.7
			if world_size == 8 and md_cap == 2:
				min_power_threshold = 25
			if num_unlocked(UNLOCK_SUNFLOWERS) and num_items(ITEM_POWER) < min_power_threshold:
				global SUNFLOWER_POWER_TARGET
				global SUNFLOWER_CHAIN_MAZE_DATA
				if mz_lvl >= 4:
					SUNFLOWER_POWER_TARGET = power_needed * 0.6
					if not MAZE_MIDRUN_BUY_GOLD:
						SUNFLOWER_CHAIN_MAZE_DATA = mz_prep(target_amount)
				elif world_size == 12 and md_cap == 4:
					SUNFLOWER_CHAIN_MAZE_DATA = mz_prep(target_amount)
					global SUNFLOWER_CHAIN_MIXED_GOAL
					if SUNFLOWER_CHAIN_MIXED_GOAL != None:
						SUNFLOWER_PREBUILT_ROUND = SUNFLOWER_CHAIN_MIXED_GOAL
						SUNFLOWER_CHAIN_MIXED_GOAL = None
				power_round()
				SUNFLOWER_POWER_TARGET = 0
				SUNFLOWER_CHAIN_MAZE_DATA = None
			if SUNFLOWER_CHAIN_MAZE_DONE:
				SUNFLOWER_CHAIN_MAZE_DONE = False
			else:
				maze_round(world_size, target_amount)
	elif target_item == ITEM_BONE:
		SNAKE_BONE_GOAL = target_amount
		cactus_for_apples = 2 * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(Unlocks.Dinosaurs)] * field_tiles
		if num_items(ITEM_CACTUS) < cactus_for_apples:
			farm(ITEM_CACTUS, cactus_for_apples)
		else:
			dino_round()
def add_cost(needed_items, unlock_item):
	unlock_cost = get_cost(unlock_item)
	for cost_item in unlock_cost:
		if cost_item in needed_items:
			needed_items[cost_item] += unlock_cost[cost_item]
		else:
			needed_items[cost_item] = unlock_cost[cost_item]
def set_need(unlock_plan, step_index):
	next_unlock_cost = get_cost(unlock_plan[step_index][0])
	lookahead_need = {}
	for cost_item in next_unlock_cost:
		lookahead_need[cost_item] = next_unlock_cost[cost_item]
	plan_length = len(unlock_plan)
	if step_index + 1 < plan_length:
		add_cost(lookahead_need, unlock_plan[step_index + 1][0])
		if step_index + 2 < plan_length:
			add_cost(lookahead_need, unlock_plan[step_index + 2][0])
	if num_unlocked(UNLOCK_POLYCULTURE):
		return next_unlock_cost, lookahead_need, next_unlock_cost
	current_need = {}
	for cost_item in next_unlock_cost:
		current_need[cost_item] = next_unlock_cost[cost_item]
	return with_seeds(current_need), with_seeds(lookahead_need), next_unlock_cost
def with_seeds(needed_items):
	if num_unlocked(UNLOCK_POLYCULTURE):
		return needed_items
	if ITEM_CARROT in needed_items:
		seed_cost = needed_items[ITEM_CARROT] // (UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_CARROTS)] * 10)
		if ITEM_WOOD in needed_items:
			needed_items[ITEM_WOOD] += seed_cost
		else:
			needed_items[ITEM_WOOD] = seed_cost
		if ITEM_HAY in needed_items:
			needed_items[ITEM_HAY] += seed_cost
		else:
			needed_items[ITEM_HAY] = seed_cost
	return needed_items
def run_plan(unlock_plan, stop_u=None):
	global ACTIVE_UNLOCK_PLAN
	ACTIVE_UNLOCK_PLAN = unlock_plan
	for step_index in range(len(unlock_plan)):
		unlock_item, target_level = unlock_plan[step_index]
		if unlock_item == stop_u:
			return
		while num_unlocked(unlock_item) < target_level:
			if unlock(unlock_item):
				continue
			unlock_cost = get_cost(unlock_item)
			target_item = None
			missing_amount = 0
			for cost_item in unlock_cost:
				required_amount = unlock_cost[cost_item]
				if num_items(cost_item) < required_amount:
					target_item = cost_item
					missing_amount = required_amount
					break
			if target_item in MIXED_FARM_ITEM_SET:
				power_check()
				mixed_round(set_need(unlock_plan, step_index), step_index)
			elif target_item == ITEM_WEIRD_SUBSTANCE:
				if not num_unlocked(UNLOCK_CACTUS):
					power_check()
					weird_goal = missing_amount
					if unlock_item == Unlocks.Mazes and not num_unlocked(unlock_item) and step_index + 2 < len(unlock_plan) and UNLOCK_MEGAFARM in (unlock_plan[step_index + 1][0], unlock_plan[step_index + 2][0]):
						world_size = get_world_size()
						weird_goal += (get_cost(UNLOCK_MEGAFARM)[ITEM_GOLD] - num_items(ITEM_GOLD) + world_size * world_size - 1) // (world_size * world_size) * world_size
					_wd = drones()
					fan(wsub_job, 0, _wd, _wd, weird_goal)
				else:
					farm(target_item, missing_amount)
			elif target_item == ITEM_GOLD:
				if unlock_item == UNLOCK_MEGAFARM and step_index + 1 < len(unlock_plan) and unlock_plan[step_index + 1][0] == UNLOCK_MEGAFARM and num_unlocked(UNLOCK_MEGAFARM) >= 2:
					global MAZE_MIDRUN_BUY_GOLD
					global MAZE_MIDRUN_SPENT_GOLD
					MAZE_MIDRUN_BUY_GOLD = missing_amount
					MAZE_MIDRUN_SPENT_GOLD = missing_amount
					global MAZE_BRANCH_SIZES
					global MAZE_TILE_VISIT_ORDER
					MAZE_BRANCH_SIZES = None
					MAZE_TILE_VISIT_ORDER = None
					global MAZE_PATHS_NEED_REBUILD
					MAZE_PATHS_NEED_REBUILD = False
					cur_g = num_items(ITEM_GOLD)
					max_tr = (num_items(ITEM_WEIRD_SUBSTANCE) // 48) - 1
					max_g_t = cur_g + max_tr * 576
					base_g = missing_amount * 5
					want_g = base_g + 7600
					if max_g_t < want_g:
						if max_g_t > base_g:
							want_g = max_g_t
						else:
							want_g = base_g
					farm(target_item, want_g)
					MAZE_MIDRUN_BUY_GOLD = 0
					MAZE_MIDRUN_SPENT_GOLD = 0
				else:
					farm(target_item, missing_amount)
			else:
				farm(target_item, missing_amount)
if num_unlocked(Unlocks.Speed) < 5:
	EARLY_PLAN_S5 = (
	 (UNLOCK_SUNFLOWERS, 1),
	 (UNLOCK_EXPAND, 4),
	 (Unlocks.Speed, 4),
	 (Unlocks.Fertilizer, 1),
	 (UNLOCK_TREES, 3),
	 (Unlocks.Mazes, 1),
	 (Unlocks.Watering, 3),
	 (UNLOCK_MEGAFARM, 1),
	 (Unlocks.Watering, 4),
	 (UNLOCK_GRASS, 4),
	 (Unlocks.Speed, 5),
	 (UNLOCK_PUMPKINS, 1),
	 (UNLOCK_EXPAND, 5),
	)
	run_plan(EARLY_PLAN_S5, UNLOCK_PUMPKINS)
def mz_walk_off(cur, c, t, via_lim, ap_p, dmv, paths, lm=None, own=None):
	if ap_p:
		if c in ap_p:
			ap = ap_p[c]
			if cur in ap:
				u = cur
				p = ap[u]
				while p >= 0:
					move(dmv[p - u])
					u = p
					p = ap[u]
				return c, False, None, False, None
		if cur in ap_p:
			ap = ap_p[cur]
			if c in ap:
				st = None
				u = c
				p = ap[u]
				while p >= 0:
					st = dmv[u - p], st
					u = p
					p = ap[u]
				while st:
					mv, st = st
					move(mv)
				return c, False, None, False, None
	if cur in paths:
		if c not in paths:
			mz_walk(cur, c, 9999)
			return c, False, None, False, None
		p, rp_cur, lp, fp = paths[cur]
		q, crp, lq, fq = paths[c]
		if fp != fq:
			j = 0
			via_d = lp + lq
		else:
			j = 0
			if lp <= lq:
				for d in p:
					if d != q[j]:
						break
					j += 1
			else:
				for d in q:
					if d != p[j]:
						break
					j += 1
			via_d = lp + lq - j - j
		if lm:
			if via_d > 3:
				bd = via_d
				best_ea = None
				if cur in own:
					for d8 in lm:
						ea8 = d8[cur]
						eb8 = d8[c]
						u0, u1, u2, u3, da8 = ea8
						u0, u1, u2, u3, db8 = eb8
						dv8 = da8 + db8
						if dv8 < bd:
							bd = dv8
							best_ea = ea8
							best_eb = eb8
				else:
					for d8 in lm:
						if cur in d8:
							ea8 = d8[cur]
							eb8 = d8[c]
							u0, u1, u2, u3, da8 = ea8
							u0, u1, u2, u3, db8 = eb8
							dv8 = da8 + db8
							if dv8 < bd:
								bd = dv8
								best_ea = ea8
								best_eb = eb8
				if best_ea:
					a8 = cur
					b8 = c
					dw8 = None
					u0, u1, u2, u3, da8 = best_ea
					u0, u1, u2, u3, db8 = best_eb
					dif8 = da8 - db8
					if dif8:
						if dif8 > 0:
							for iter_idx in range(dif8):
								best_ea, rm, fm, a8, loc_dd = best_ea
								move(rm)
						else:
							for iter_idx in range(-dif8):
								best_eb, rm, fm, b8, loc_dd = best_eb
								dw8 = fm, dw8
					while a8 != b8:
						best_ea, rm, fm, a8, loc_dd = best_ea
						move(rm)
						best_eb, rm, fm, b8, loc_dd = best_eb
						dw8 = fm, dw8
					while dw8:
						mv, dw8 = dw8
						move(mv)
					return c, True, crp, False, None
		if via_d <= via_lim:
			if j:
				if j < lp:
					for iter_idx in range(lp - j):
						rd, nx, rp_cur = rp_cur
						move(rd)
				for d in q[j:]:
					move(d)
			else:
				while rp_cur:
					rd, nx, rp_cur = rp_cur
					move(rd)
				for d in q:
					move(d)
			return c, True, crp, False, None
		t1 = {t: 1}
		rem = lp - j
		while rem >= 3:
			rd, nx, rp_cur = rp_cur
			move(rd)
			rd, nx, rp_cur = rp_cur
			move(rd)
			rd, nx, rp_cur = rp_cur
			move(rd)
			rem -= 3
			via_d -= 3
			if via_d:
				loc_t2 = measure()
				if loc_t2 not in t1:
					return cur, True, crp, True, loc_t2
		st0 = 3 - rem
		while rem:
			rd, nx, rp_cur = rp_cur
			move(rd)
			rem -= 1
		if j:
			q = q[j:]
		for d in q:
			if st0:
				st0 -= 1
			else:
				st0 = 2
				loc_t2 = measure()
				if loc_t2 not in t1:
					return cur, True, crp, True, loc_t2
			move(d)
		return c, True, crp, False, None
	mz_walk(cur, c, 9999)
	return c, False, None, False, None
STEPS_EAST_4 = East, East, East, East
STEPS_EAST_5 = East, East, East, East, East
STEPS_EAST_6 = East, East, East, East, East, East
STEPS_EAST_7 = East, East, East, East, East, East, East
STEPS_EAST_8 = East, East, East, East, East, East, East, East
STEPS_WEST_3 = West, West, West
STEPS_WEST_4 = West, West, West, West
STEPS_WEST_5 = West, West, West, West, West
STEPS_WEST_6 = West, West, West, West, West, West
STEPS_WEST_7 = West, West, West, West, West, West, West
STEPS_NORTH_4 = North, North, North, North
STEPS_NORTH_5 = North, North, North, North, North
STEPS_NORTH_6 = North, North, North, North, North, North
STEPS_NORTH_7 = North, North, North, North, North, North, North
STEPS_NORTH_8 = North, North, North, North, North, North, North, North
STEPS_SOUTH_3 = South, South, South
STEPS_SOUTH_4 = South, South, South, South
STEPS_SOUTH_5 = South, South, South, South, South
STEPS_SOUTH_6 = South, South, South, South, South, South
STEPS_SOUTH_7 = South, South, South, South, South, South, South
FAST_MOVE_X_STEPS[8], FAST_MOVE_X_STEPS[12], FAST_MOVE_X_STEPS[16] = ((), STEPS_EAST_1, STEPS_EAST_2, STEPS_EAST_3, STEPS_EAST_4, STEPS_WEST_3, STEPS_WEST_2, STEPS_WEST_1), ((), STEPS_EAST_1, STEPS_EAST_2, STEPS_EAST_3, STEPS_EAST_4, STEPS_EAST_5, STEPS_EAST_6, STEPS_WEST_5, STEPS_WEST_4, STEPS_WEST_3, STEPS_WEST_2, STEPS_WEST_1), ((), STEPS_EAST_1, STEPS_EAST_2, STEPS_EAST_3, STEPS_EAST_4, STEPS_EAST_5, STEPS_EAST_6, STEPS_EAST_7, STEPS_EAST_8, STEPS_WEST_7, STEPS_WEST_6, STEPS_WEST_5, STEPS_WEST_4, STEPS_WEST_3, STEPS_WEST_2, STEPS_WEST_1)
FAST_MOVE_Y_STEPS[8], FAST_MOVE_Y_STEPS[12], FAST_MOVE_Y_STEPS[16] = ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_NORTH_4, STEPS_SOUTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1), ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_NORTH_4, STEPS_NORTH_5, STEPS_NORTH_6, STEPS_SOUTH_5, STEPS_SOUTH_4, STEPS_SOUTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1), ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_NORTH_4, STEPS_NORTH_5, STEPS_NORTH_6, STEPS_NORTH_7, STEPS_NORTH_8, STEPS_SOUTH_7, STEPS_SOUTH_6, STEPS_SOUTH_5, STEPS_SOUTH_4, STEPS_SOUTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1)

def pk_pl_c(companion_crop, wood_floor, hay_floor):
	if companion_crop == ENTITY_GRASS:
		if get_ground_type() == GROUND_SOIL:
			plant(ENTITY_GRASS)
	elif companion_crop != ENTITY_CARROT or num_items(ITEM_WOOD) >= wood_floor and num_items(ITEM_HAY) >= hay_floor:
		if companion_crop == ENTITY_CARROT and get_ground_type() != GROUND_SOIL:
			till()
		plant(companion_crop)
def pk_mb_comp(companion_info, farm_size):
	companion_crop, (companion_x, companion_y) = companion_info
	go_n(companion_x, companion_y, farm_size)
	tile_crop = get_entity_type()
	if tile_crop != companion_crop and tile_crop != ENTITY_PUMPKIN and tile_crop != ENTITY_DEAD_PUMPKIN and (tile_crop != ENTITY_CARROT or (companion_x + companion_y) % 2 == 1):
		if tile_crop and tile_crop != ENTITY_GRASS:
			harvest()
		pk_pl_c(companion_crop, CARROT_SEED_WOOD_COST, CARROT_SEED_HAY_COST)
def _blk_box(drone_index, total_drones, farm_height, farm_width):
	if total_drones == 16:
		block_index = drone_index
		if SUNFLOWER_DRONE_ORDER != None:
			block_index = SUNFLOWER_DRONE_ORDER[drone_index]
		block_col = block_index % 4
		block_row = block_index // 4
		return block_index, block_col * farm_width // 4, (block_col + 1) * farm_width // 4, block_row * farm_height // 4, (block_row + 1) * farm_height // 4
	grid_rows = 1
	while (grid_rows + 1) * (grid_rows + 1) <= total_drones:
		grid_rows += 1
	while total_drones % grid_rows != 0:
		grid_rows -= 1
	grid_cols = total_drones // grid_rows
	block_col = drone_index % grid_cols
	block_row = drone_index // grid_cols
	return drone_index, block_col * farm_width // grid_cols, (block_col + 1) * farm_width // grid_cols, block_row * farm_height // grid_rows, (block_row + 1) * farm_height // grid_rows
def mixed_blk(i, d, n, w, lp, goal):
	bi, x0, x1, y0, y1 = _blk_box(i, d, n, w)
	cells = []
	if (y1 - y0) % 2 == 0 and x1 - x0 >= 2:
		for y in range(y0, y1):
			if (x0 + y) % 2 == 0:
				cells.append((x0, y))
		for r in range(y1 - 1, y0 - 1, -1):
			if (y1 - 1 - r) % 2 == 0:
				xr = range(x0 + 1, x1)
			else:
				xr = range(x1 - 1, x0, -1)
			for x in xr:
				if (x + r) % 2 == 0:
					cells.append((x, r))
	else:
		for x in range(x0, x1):
			if (x - x0) % 2 == 0:
				yr = range(y0, y1)
			else:
				yr = range(y1 - 1, y0 - 1, -1)
			for y in yr:
				if (x + y) % 2 == 0:
					cells.append((x, y))
	if d == 4 and n == 8 and len(cells) > 3:
		cells = cells[:3]
	v0 = goal[ITEM_CARROT]
	cl = -1
	while num_items(ITEM_CARROT) < v0 and num_items(ITEM_POWER) >= MIN_POWER_BEFORE_REFILL:
		if num_items(ITEM_WOOD) < CARROT_SEED_WOOD_COST * 20 or num_items(ITEM_HAY) < CARROT_SEED_HAY_COST * 20:
			cn = num_items(ITEM_CARROT)
			if cn < cl:
				return 0, True
			if STOP_MIXED_ON_CARROT_GOAL and cn - 48 > cl:
				# keep the floor here too: a drone that starts in this branch must also see the stock
				# fall when the others begin their pumpkins, or it farms on alone while they wait
				cl = cn - 48
			nh = num_items(ITEM_HAY) < CARROT_SEED_HAY_COST * 20
			rx, ry = cells[0]
			go_n(rx, ry, n)
			e = get_entity_type()
			if e:
				harvest()
			if nh:
				if get_ground_type() == GROUND_SOIL:
					plant(ENTITY_GRASS)
			else:
				plant(ENTITY_TREE)
				if num_items(ITEM_WATER) and get_water() < 0.25:
					use_item(ITEM_WATER)
			cp = None
			for loc_r in (1, 1, 1, 1, 0):
				cp = get_companion()
				if not cp or (cp[1][0] + cp[1][1]) % 2 == 1 and (not nh or cp[0] != ENTITY_TREE):
					break
				if loc_r:
					if nh:
						plant(ENTITY_GRASS)
					else:
						harvest()
						plant(ENTITY_TREE)
			if cp:
				pk_mb_comp(cp, n)
				go_n(rx, ry, n)
			while not can_harvest():
				if not get_entity_type() or num_items(ITEM_CARROT) >= v0 or num_items(ITEM_CARROT) < cl:
					break
			if can_harvest():
				harvest()
			continue
		todo = []
		for rx, ry in cells:
			cn = num_items(ITEM_CARROT)
			if cn >= v0 or cn < cl:
				return 0, True
			if STOP_MIXED_ON_CARROT_GOAL and cn - 48 > cl:
				cl = cn - 48
			go_n(rx, ry, n)
			e = get_entity_type()
			if e == ENTITY_CARROT:
				todo.append((0.0, rx, ry, get_companion()))
				continue
			elif e and e != ENTITY_GRASS:
				harvest()
			if num_items(ITEM_WOOD) < CARROT_SEED_WOOD_COST or num_items(ITEM_HAY) < CARROT_SEED_HAY_COST:
				break
			if get_ground_type() != GROUND_SOIL:
				till()
			if plant(ENTITY_CARROT):
				wv = get_water()
				if wv < 0.25 and num_items(ITEM_WATER) >= 1 or wv < 0.65 and num_items(ITEM_WATER) >= 45:
					use_item(ITEM_WATER)
					wv += 0.25
					if wv > 1.0:
						wv = 1.0
				comp = None
				for loc_r in (1, 1, 1, 1, 0):
					comp = get_companion()
					if not comp or (comp[1][0] + comp[1][1]) % 2 == 1:
						break
					if loc_r:
						if num_items(ITEM_WOOD) < CARROT_SEED_WOOD_COST or num_items(ITEM_HAY) < CARROT_SEED_HAY_COST:
							break
						harvest()
						if not plant(ENTITY_CARROT):
							comp = False
							break
				if comp != False:
					todo.append((get_time() + 6.0 / (1.0 + 4.0 * wv), rx, ry, comp))
			else:
				break
		for si in range(1, len(todo)):
			cur = todo[si]
			sj = si - 1
			while sj >= 0 and todo[sj][0] > cur[0]:
				todo[sj + 1] = todo[sj]
				sj -= 1
			todo[sj + 1] = cur
		for tr, rx, ry, comp in todo:
			cn = num_items(ITEM_CARROT)
			if cn >= v0 or cn < cl:
				return 0, True
			if STOP_MIXED_ON_CARROT_GOAL and cn - 48 > cl:
				cl = cn - 48
			if comp:
				pk_mb_comp(comp, n)
			go_n(rx, ry, n)
			if get_entity_type() == ENTITY_CARROT:
				while not can_harvest():
					ic = num_items(ITEM_CARROT)
					if not cl <= ic < v0:
						return 0, True
				harvest()
				if STOP_MIXED_ON_CARROT_GOAL and n == 12 and num_items(ITEM_CARROT) >= 16:
					plant(ENTITY_PUMPKIN)
				if num_items(ITEM_CARROT) >= v0:
					return 0, True
	return 0, True
_p0 = 0, 0
_p1 = 0, 1
ROW_PARITY_8X8_EVEN = _p0, _p1, _p0, _p1, _p0, _p1, _p0, _p1
ROW_PARITY_8X8_ODD = _p1, _p0, _p1, _p0, _p1, _p0, _p1, _p0
ROW_PARITY_12X12_EVEN = _p0, _p1, _p0, _p1, _p0, _p1, _p0, _p1, _p0, _p1, _p0, _p1
ROW_PARITY_12X12_ODD = _p1, _p0, _p1, _p0, _p1, _p0, _p1, _p0, _p1, _p0, _p1, _p0
NONE_17_TILE_TEMPLATE = True, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None
NONE_37_TILE_TEMPLATE = True, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None
ZERO_17_TILE_TEMPLATE = 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
ZERO_37_TILE_TEMPLATE = 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
FALSE_17_TILE_TEMPLATE = False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False
def mh_init_8(di):
	bx0 = di % 2 * 4
	by0 = di // 2 * 4
	E8 = ROW_PARITY_8X8_EVEN
	O8 = ROW_PARITY_8X8_ODD
	loc = [E8, O8, E8, O8, E8, O8, E8, O8]
	loc_o = [E8, O8, E8, O8, E8, O8, E8, O8]
	for ry in (by0, by0 + 1, by0 + 2, by0 + 3):
		rw = loc[ry]
		loc[ry] = list(rw)
		loc_o[ry] = list(rw)
	s0 = []
	s1 = []
	_dm = {'N': (0, 1, North), 'S': (0, -1, South), 'E': (1, 0, East), 'W': (-1, 0, West)}
	ox, oy, li = 0, 0, 1
	for _ch in 'NNNEEESWWSEESWWW':
		_dx, _dy, mv = _dm[_ch]
		gx = bx0 + ox
		gy = by0 + oy
		pr = (ox + oy) % 2
		t = li, pr
		loc[gy][gx] = t
		if pr:
			loc_o[gy][gx] = t
		(s0, s1)[li > 8].append((li, gx, gy, mv, pr))
		ox += _dx
		oy += _dy
		li += 1
	MIXED_8X8_BLOCK_CACHE[di] = (s0, s1), ((bx0, by0), (bx0 + 2, by0 + 2)), loc, loc_o, bx0, by0, ((0, 1, s0), (1, 0, s1))
def mh_init_12(c0):
	di = c0 // 3
	bx0 = di % 2 * 6
	by0 = di // 2 * 6
	if -1 not in MIXED_12X12_STRIP_CACHE:
		E12 = ROW_PARITY_12X12_EVEN
		O12 = ROW_PARITY_12X12_ODD
		e6 = list(E12[:6])
		o6 = list(O12[:6])
		cols = [[], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]
		s0, s1, s2 = [], [], []
		li = 1
		for oy in (0, 1, 2, 3, 4, 5):
			pr = oy % 2
			cols[0].append((li, pr))
			s0.append((li, (North, East)[oy == 5], pr))
			li += 1
		for oy, xs, m_row, m_end in ((5, (1, 2, 3, 4, 5), East, South), (4, (5, 4, 3, 2, 1), West, South), (3, (1, 2, 3, 4, 5), East, South), (2, (5, 4, 3, 2, 1), West, South), (1, (1, 2, 3, 4, 5), East, South), (0, (5, 4, 3, 2, 1), West, West)):
			for j in (0, 1, 2, 3, 4):
				ox = xs[j]
				pr = (ox + oy) % 2
				cols[ox][oy] = li, pr
				(s0, s1, s2)[(li - 1) // 12].append((li, (m_row, m_end)[j == 4], pr))
				li += 1
		c0_, c1_, c2_, c3_, c4_, c5_ = cols
		lo6 = [c0_ + e6, c1_ + o6, c2_ + e6, c3_ + o6, c4_ + e6, c5_ + o6]
		hi6 = [e6 + c0_, o6 + c1_, e6 + c2_, o6 + c3_, e6 + c4_, o6 + c5_]
		eo6 = [E12, O12, E12, O12, E12, O12]
		MIXED_12X12_STRIP_CACHE[-1] = (lo6, hi6, eo6), (s0, s1, s2), ((0, 1, s0), (1, 2, s1), (2, 0, s2))
	(lo6, hi6, eo6), s_tup, s_ord = MIXED_12X12_STRIP_CACHE[-1]
	r6 = (lo6, hi6)[by0 > 0]
	if bx0:
		loc = eo6 + r6
	else:
		loc = r6 + eo6
	MIXED_12X12_STRIP_CACHE[c0] = s_tup, ((bx0, by0), (bx0 + 4, by0 + 4), (bx0 + 2, by0 + 2)), loc, s_ord
def mh_ub_car(idx, do_rr, car_wat, ce_t, y_car, loc, cs, wt, req, reqc, det):
	global PENDING_CARROT_RESERVE
	if get_ground_type() != GROUND_SOIL:
		till()
	if plant(ENTITY_CARROT):
		PENDING_CARROT_RESERVE += y_car
		mc = False
		if do_rr:
			for rr in REROLL_TWO_TRIES_TUPLE:
				cmp = get_companion()
				if cmp:
					cc, (cx, cy) = cmp
					li, pc = loc[cy][cx]
					if li:
						if not pc or cc != ENTITY_TREE:
							wci = wt[li]
							if not wci or wci == cc:
								wt[li] = cc
								req[idx] = li
								reqc[idx] = cc
								mc = True
								break
					if pc:
						if cc != ENTITY_TREE:
							req[idx] = 0
							det[idx] = True
							mc = True
							break
					elif not ce_t:
						req[idx] = 0
						det[idx] = True
						mc = True
						break
					if cc == cs[pc]:
						req[idx] = 0
						mc = True
						break
					if not rr:
						req[idx] = 0
						break
					if num_items(ITEM_WOOD) < CARROT_SEED_WOOD_COST_X15:
						req[idx] = 0
						break
					if num_items(ITEM_HAY) < CARROT_SEED_HAY_COST_X15:
						req[idx] = 0
						break
					harvest()
					if not plant(ENTITY_CARROT):
						req[idx] = 0
						break
				else:
					req[idx] = 0
					break
		else:
			req[idx] = 0
		if mc:
			if car_wat:
				wv = get_water()
				if wv < 0.5:
					iw = num_items(ITEM_WATER)
					if iw >= 10:
						use_item(ITEM_WATER)
					elif iw:
						if wv < MIXED_CROP_MIN_WATER:
							use_item(ITEM_WATER)
	else:
		req[idx] = 0
def mh_ub_tr(idx, ce_t, tw_iw, y_tree, loc_o, ce, co, wt, req, reqc, det):
	global PENDING_WOOD_RESERVE
	if plant(ENTITY_TREE):
		PENDING_WOOD_RESERVE += y_tree
		if ce_t:
			wv = get_water()
			if wv < 0.35:
				iw = num_items(ITEM_WATER)
				if iw >= tw_iw:
					use_item(ITEM_WATER)
				elif iw:
					if wv < MIXED_CROP_MIN_WATER:
						use_item(ITEM_WATER)
		for rr in LOOP_RANGE_9:
			cmp = get_companion()
			if cmp:
				cc, (cx, cy) = cmp
				li, pc = loc_o[cy][cx]
				if li:
					wci = wt[li]
					if not wci or wci == cc:
						wt[li] = cc
						req[idx] = li
						reqc[idx] = cc
						break
				elif pc:
					if cc == co:
						req[idx] = 0
						if not NEEDS_ANY_HAY:
							det[idx] = True
						break
				elif cc == ce:
					req[idx] = 0
					break
				if not rr:
					req[idx] = 0
					if not li and pc:
						det[idx] = True
					break
				harvest()
				plant(ENTITY_TREE)
			else:
				req[idx] = 0
				break
	else:
		req[idx] = 0
def mh_ub_wc(c, idx, car_q_all, car_wat, ce_t, co_g, tw_iw, y_car, y_tree, y_bush, loc, loc_o, cs, ce, co, wt, req, reqc, det):
	global PENDING_WOOD_RESERVE
	if c == ENTITY_GRASS:
		if get_ground_type() == GROUND_SOIL:
			if co_g:
				till()
			else:
				plant(ENTITY_GRASS)
		req[idx] = 0
	elif c == ENTITY_BUSH:
		req[idx] = 0
		if plant(c):
			PENDING_WOOD_RESERVE += y_bush
	elif c == ENTITY_CARROT:
		mh_ub_car(idx, car_q_all, car_wat, ce_t, y_car, loc, cs, wt, req, reqc, det)
	else:
		mh_ub_tr(idx, ce_t, tw_iw, y_tree, loc_o, ce, co, wt, req, reqc, det)
def mh_kp(idx, req, reqc, wt):
	wt[req[idx]] = reqc[idx]
def mh_g10(t5m):
	for rr in LOOP_RANGE_10:
		cmp = get_companion()
		if not cmp:
			plant(ENTITY_GRASS)
			continue
		cc, (cx, cy) = cmp
		if cc == t5m[cy][cx]:
			break
		plant(ENTITY_GRASS)
def mz_endh(max_maze_gold, substance_cost):
	gold_before = num_items(ITEM_GOLD)
	if (gold_before >= max_maze_gold or num_items(ITEM_WEIRD_SUBSTANCE) < substance_cost) and can_harvest() and get_entity_type() == ENTITY_TREASURE:
		harvest()
		return num_items(ITEM_GOLD) > gold_before
	return False
def mz_open_dirs(x, cand, prb, tm, adj, ax):
	got = False
	keep = []
	for d in cand:
		if can_move(d):
			got = True
			k, df, bd = tm[d]
			y = x + df
			ax.append(y)
			if y in adj:
				adj[y].append(x)
				if y in prb:
					py = prb[y]
					if py:
						if bd in py:
							py.remove(bd)
			else:
				adj[y] = [x]
				if y not in MAZE_TILE_DEPTH:
					MAZE_TILE_DEPTH[y] = MAZE_TILE_DEPTH[x] + 1
					MAZE_PARENT_DIR[y] = bd, d, x
		else:
			keep.append(d)
	prb[x] = keep
	return got
def mz_try_cell(x, prb, tm, n, n1, nn_n):
	adj = MAZE_OPEN_NEIGHBORS
	ax = adj[x]
	px = x % n
	keep = []
	opened = []
	if x < nn_n:
		if x + n not in ax:
			if can_move(North):
				opened.append(North)
			else:
				keep.append(North)
	if px < n1:
		if x + 1 not in ax:
			if can_move(East):
				opened.append(East)
			else:
				keep.append(East)
	if x >= n:
		if x - n not in ax:
			if can_move(South):
				opened.append(South)
			else:
				keep.append(South)
	if px:
		if x - 1 not in ax:
			if can_move(West):
				opened.append(West)
			else:
				keep.append(West)
	if opened:
		mz_open_dirs(x, opened, prb, tm, adj, ax)
		prb[x] = keep
		return True
	prb[x] = keep
	return False
def mz_relax_bfs(wk, paths, race, own_t, d2mv, fast_p=None, race_p=None):
	global MAZE_SHORTEST_PATHS
	global MAZE_HAS_SHORTCUT_WALL
	adj = MAZE_OPEN_NEIGHBORS
	own = MAZE_TILE_OWNER
	n = MAZE_SIZE
	xy = MIXED_GRID_ROUTE_CACHE[n]
	rlim2 = race
	if not MAZE_MAP_IS_COMPLETE:
		if n != 8:
			rlim2 = 9999
	rlim = MAZE_RACE_DISTANCE
	has_fp = fast_p != None
	q = []
	qa = q.append
	for x2 in wk:
		if x2 in paths:
			px2, rx2, lx2, fpx2 = paths[x2]
			lx1 = lx2 + 1
			lxm = lx2 - 1
			for y in adj[x2]:
				upd = False
				if y not in paths:
					if lx2 < rlim2:
						upd = True
				else:
					py0, ry0, ly, fpy0 = paths[y]
					if lx1 < ly:
						upd = True
					elif ly < lxm:
						u_d, rd, fd1 = d2mv[x2 - y]
						px2 = py0 + fd1
						rx2 = rd, y, ry0
						lx2 = ly + 1
						fpx2 = fpy0 or u_d
						paths[x2] = px2, rx2, lx2, fpx2
						lx1 = lx2 + 1
						lxm = ly
						if has_fp:
							if x2 in own:
								if lx2 <= 11:
									fast_p[xy[x2]] = x2, px2, rx2
							elif lx2 <= rlim:
								race_p[xy[x2]] = px2
						qa(x2)
				if upd:
					u_d, rd, fd1 = d2mv[y - x2]
					py = px2 + fd1
					ry = rd, x2, rx2
					paths[y] = py, ry, lx1, fpx2 or u_d
					if has_fp:
						if y in own:
							if lx2 < 11:
								fast_p[xy[y]] = y, py, ry
						elif lx2 < rlim:
							race_p[xy[y]] = py
					qa(y)
	pref = None
	if has_fp:
		for x2 in q:
			t3 = measure()
			if t3 in own_t:
				pref = t3
				break
			px, rx, lpx, fpx = paths[x2]
			L = lpx + 1
			for y in adj[x2]:
				if y in paths:
					p0, r0, loc_ly, _f = paths[y]
					if L >= loc_ly:
						continue
				elif L > rlim2:
					continue
				u_d, rd, fd1 = d2mv[y - x2]
				py = px + fd1
				ry = rd, x2, rx
				paths[y] = py, ry, L, fpx or u_d
				if y in own:
					if L <= 11:
						fast_p[xy[y]] = y, py, ry
				elif L <= rlim:
					race_p[xy[y]] = py
				qa(y)
	else:
		for x2 in q:
			t3 = measure()
			if t3 in own_t:
				pref = t3
				break
			px, rx, lpx, fpx = paths[x2]
			L = lpx + 1
			for y in adj[x2]:
				if y in paths:
					p0, r0, loc_ly, _f = paths[y]
					if L >= loc_ly:
						continue
				elif L > rlim2:
					continue
				u_d, rd, fd1 = d2mv[y - x2]
				paths[y] = px + fd1, (rd, x2, rx), L, fpx or u_d
				qa(y)
	MAZE_SHORTEST_PATHS = paths
	MAZE_HAS_SHORTCUT_WALL = True
	return pref
def mz_walk_home(cur, home, own_t, skip_t):
	pd_w = MAZE_PARENT_DIR
	dp_w = MAZE_TILE_DEPTH
	a_w = cur
	b_w = home
	dif = dp_w[a_w] - dp_w[b_w]
	dn_w = None
	if dif < 0:
		for iter_idx in range(-dif):
			r0, f0, pb = pd_w[b_w]
			dn_w = f0, b_w, dn_w
			b_w = pb
	elif dif > 0:
		for iter_idx in range(dif):
			r0, f0, a_w = pd_w[a_w]
			move(r0)
			t_w = measure()
			if t_w in own_t:
				return a_w, t_w
	while a_w != b_w:
		r0, f0, a_w = pd_w[a_w]
		move(r0)
		t_w = measure()
		if t_w in own_t:
			return a_w, t_w
		r0, f0, pb = pd_w[b_w]
		dn_w = f0, b_w, dn_w
		b_w = pb
	while dn_w:
		mv, a_w, dn_w = dn_w
		move(mv)
		t_w = measure()
		if t_w in own_t:
			return a_w, t_w
	return a_w, None
def mz_do_race(race_path_dirs, treasure_coords, substance_cost):
	race_aborted = False
	new_treasure_coords = None
	has_stepped = False
	g0 = num_items(ITEM_GOLD)
	target_treasure_set = {treasure_coords: 1}
	for step_dir in race_path_dirs:
		if has_stepped:
			if num_items(ITEM_GOLD) != g0:
				race_aborted = True
				new_treasure_coords = measure()
				break
			measured_treasure = measure()
			if measured_treasure not in target_treasure_set:
				race_aborted = True
				new_treasure_coords = measured_treasure
				break
		move(step_dir)
		has_stepped = True
	if not race_aborted:
		if num_items(ITEM_GOLD) != g0 or not can_harvest():
			return True, measure(), False
		return False, None, use_item(ITEM_WEIRD_SUBSTANCE, substance_cost)
	return True, new_treasure_coords, False
def mz_try_harv(harvest_gold_threshold, gold_goal):
	if num_items(ITEM_GOLD) >= harvest_gold_threshold:
		if can_harvest() and get_entity_type() == ENTITY_TREASURE:
			harvest()
		if num_items(ITEM_GOLD) >= gold_goal:
			return 0
		return 1
	return 2
def mz16_su(m, c, t, fp):
	own, ps = MAZE_TILE_OWNER, MAZE_SHORTEST_PATHS
	sec, ot, os = _MZ16_EC
	if m < 0:
		if c != MAZE_WAITING_TILE and len(own) > 1 and (c not in sec or (c in ps and ps[c][2] >= 5)):
			if t in fp:
				fp.pop(t)
			if c in own:
				own.pop(c)
				ot.pop(t)
				os.pop(t)
				return 1
		return 0
	xy = MIXED_GRID_ROUTE_CACHE[16]
	for _u in (sec, (c,))[m > 9]:
		if _u not in own and (_u in sec or (m > 9 and len(own) < 22)):
			_in_p = _u in ps
			if m > 9 or (_in_p and ps[_u][2] <= m):
				_kt = xy[_u]
				own[_u] = True
				ot[_kt] = _u
				os[_kt] = _u
				if fp and _in_p and ps[_u][2] <= 7:
					_p = ps[_u]
					fp[_kt] = _u, _p[0], _p[1]
				if m > 9:
					return 1
	return 0
def mz_wait_md(goal, per, cost, g0):
	global MAZE_CURRENT_TILE
	global MAZE_PATHS_NEED_REBUILD
	global MAZE_SHORTEST_PATHS
	global MAZE_HAS_SHORTCUT_WALL
	global MAZE_WAITING_TILE
	global _MZ16_EC
	dirs = ALL_DIRECTIONS
	rdirs = OPPOSITE_DIRECTIONS
	up_e = MAZE_START_TIME + 4
	up_35 = MAZE_START_TIME + 3.5
	up_75 = MAZE_START_TIME + 7.5
	own = MAZE_TILE_OWNER
	known = MAZE_TILE_DEPTH
	paths = MAZE_SHORTEST_PATHS
	home = MAZE_WAITING_TILE
	hx = home % 16
	hy = home // 16
	hx_lo = hx - 5
	hx_hi = hx + 5
	hy_lo = hy - 5
	hy_hi = hy + 5
	prb = MAZE_WALLS_TO_CHECK
	dmv, d2mv, tm, lim, gmin, own_t, own_s, cur, pref_t, goal_h, goal_h4, goal_h8, g_now, can_med, g20 = _free_slot_13(16, goal, per, g0, own, home, MAZE_CURRENT_TILE, None, None)
	can_med = True
	last = -1
	seen = 0
	adopt = -1
	pend_wk = []
	lp_q = None
	lp_i = 0
	lp_p = None
	lp_fp = None
	lp_rp = None
	sec = {}
	if MAZE_GRID_COLS == 4:
		_sb = MAZE_MY_DRONE_ID // 4 * 64 + MAZE_MY_DRONE_ID % 4 * 4
		for _i in range(16):
			sec[_sb + _i // 4 * 16 + _i % 4] = 1
	_MZ16_EC = sec, own_t, own_s
	fast_p = ({}, {(hx, hy): (home, [], None)})[g_now < goal_h4]
	race_p = {}
	lim_h4 = min(goal_h4, lim - 4 * per)
	med_cnt = 0
	med_st = 0
	med_q = None
	med_best_v = home
	ap_p = {}
	while True:
		if pref_t:
			t = pref_t
			pref_t = None
		else:
			t = measure()
			if not t:
				MAZE_CURRENT_TILE = cur
				if num_items(ITEM_GOLD) >= goal:
					return 0
				return 1
		tx, ty = t
		c = tx + ty * 16
		if c in own:
			while True:
				has_crp = False
				if cur == home:
					if c in paths:
						pk, crp, lpk, _f = paths[c]
						has_crp = True
						if lpk <= 7:
							for d in pk:
								move(d)
							cur = c
						else:
							oab, oat = _free_slot_17(pk, t)
							if oab:
								if mz16_su(-1, c, t, fast_p):
									med_st = 1
								cur, ow0, med_st = e_4_d3_w(get_pos_x() + get_pos_y() * 16, home, oat, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, 16, 15, 240)
								if ow0:
									pref_t = ow0
								break
							cur = c
					else:
						mz_walk(cur, c, 9999)
						cur = c
				else:
					cur, has_crp, crp, oab, oat = mz_walk_off(cur, c, t, 7, ap_p, dmv, paths)
					if oab:
						cur, ow0, med_st = e_4_d3_w(get_pos_x() + get_pos_y() * 16, home, oat, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, 16, 15, 240)
						if ow0:
							pref_t = ow0
						break
				if g_now >= goal_h8:
					hr = mz_try_harv(goal_h, goal)
					if hr < 2:
						if not hr:
							return 0
						break
				if use_item(ITEM_WEIRD_SUBSTANCE, cost):
					g_now += per
					if g_now >= goal_h4:
						fast_p = {}
					last = -1
					nt = measure()
					if nt in own_t:
						cg = False
						if c in prb:
							cpr = prb[c]
							for cd in cpr:
								if can_move(cd):
									mz_open_dirs(c, cpr, prb, tm, MAZE_OPEN_NEIGHBORS, MAZE_OPEN_NEIGHBORS[c])
									cg = True
									break
						elif mz_try_cell(c, prb, tm, 16, 15, 240):
							cg = True
						if cg:
							pend_wk.append(c)
							if not med_st:
								if can_med:
									med_st = 1
							MAZE_HAS_SHORTCUT_WALL = True
						t = nt
						c = own_t[nt]
						continue
					if nt and g_now < lim_h4:
						_cx, _cy = t
						_nx, _ny = nt
						if -3 <= _nx - _cx <= 3 and -3 <= _ny - _cy <= 3:
							cur, g_now, last, _gs_pt, med_st = mz_gs_post(cur, _cx, _cy, nt, cost, per, g_now, last, tm, prb, own_t, own_s, pend_wk, med_st, can_med, lim_h4)
							if _gs_pt:
								t = _gs_pt
								c = own_t[_gs_pt]
								continue
							if cur != c:
								break
				else:
					nt = -1
					if mz_endh(lim, cost):
						MAZE_CURRENT_TILE = cur
						return 2
					if measure() and mz16_su(-1, c, t, fast_p):
						med_st = 1
				if not has_crp:
					if c in paths:
						p0, crp, l0, _f = paths[c]
						has_crp = True
				if has_crp:
					x, wk, brk, ow2 = mz_wh_prb(c, crp, nt, own_s, prb, tm, 16, 15, 240)
					if wk:
						med_st, pr, _u = _free_slot_14(wk, brk, paths, 7, own_t, d2mv, fast_p or None, race_p, pend_wk, med_st, can_med)
						if pr:
							pref_t = pr
					cur = x
					if ow2:
						t = ow2
						c = own_t[ow2]
						continue
				else:
					cur, loc_p = mz_walk_home(cur, home, own_s, nt)
					if loc_p != None:
						pref_t = loc_p
				break
			continue
		go_for = False
		adj_k = -1
		cfr = False
		if c != last:
			last = c
			g_now = num_items(ITEM_GOLD)
			if g_now >= gmin:
				if g_now >= goal:
					return 0
				if g_now > lim:
					MAZE_CURRENT_TILE = cur
					return 1
			seen = get_time()
			df = c - cur
			if df in dmv:
				if df == 16:
					if can_move(North):
						adj_k = 0
						go_for = True
				elif df == -16:
					if can_move(South):
						adj_k = 2
						go_for = True
				elif df == 1:
					if tx:
						if can_move(East):
							adj_k = 1
							go_for = True
				elif tx < 15:
					if can_move(West):
						adj_k = 3
						go_for = True
			if not go_for:
				if MAZE_PATHS_NEED_REBUILD:
					intr_p, p_t3, lp_q, lp_i, lp_p, lp_fp, lp_rp = e_3_c2_c0(lp_q, lp_i, lp_p, lp_fp, lp_rp, home, hx, hy, 16, 15, 240, own, own_t, prb, d2mv, 7, 999, True)
					if intr_p:
						pref_t = p_t3
						continue
					MAZE_PATHS_NEED_REBUILD = False
					MAZE_SHORTEST_PATHS = lp_p
					paths = lp_p
					fast_p = ({}, lp_fp)[g_now < goal_h4]
					race_p = lp_rp
				if pend_wk:
					pr = mz_relax_bfs(pend_wk, paths, 7, own_t, d2mv, fast_p or None, race_p)
					if pr != None:
						pref_t = pr
						continue
					pend_wk = []
				if cur == home:
					if c in paths:
						p0, r0, loc_lp, _f = paths[c]
						if loc_lp <= 7:
							go_for = True
					if not go_for:
						if hx_lo <= tx <= hx_hi:
							if hy_lo <= ty <= hy_hi:
								_dm = abs(tx - hx) + abs(ty - hy)
								if 1 < _dm <= 5 and g_now < lim_h4:
									_bn = -1
									_bl = 6
									if 0 < tx < 15:
										_nbs = c + 16, c - 16, c + 1, c - 1
									elif tx:
										_nbs = c + 16, c - 16, c - 1
									else:
										_nbs = c + 16, c - 16, c + 1
									for _nb in _nbs:
										if _nb in paths and _nb not in prb and paths[_nb][2] < _bl:
											_bl, _bn = paths[_nb][2], _nb
									if _bn >= 0:
										_g0 = num_items(ITEM_GOLD)
										_gs_got = 0
										_gs_wk = None
										_gs_pt = None
										_gs_mv = False
										if _g0 < lim_h4:
											_t1 = {t: 1}
											_hs = False
											for _d in paths[_bn][0]:
												if _hs and (num_items(ITEM_GOLD) != _g0 or measure() not in _t1):
													break
												move(_d)
												_hs = True
											cur = get_pos_x() + get_pos_y() * 16
											_gs_mv = True
											if cur == _bn:
												if mz_try_cell(_bn, prb, tm, 16, 15, 240):
													_gs_wk = [_bn]
												if c in MAZE_OPEN_NEIGHBORS[_bn] and num_items(ITEM_GOLD) == _g0 and measure() in _t1:
													_mc = dmv[c - _bn]
													move(_mc)
													cur = c
													if num_items(ITEM_GOLD) == _g0 and can_harvest() and use_item(ITEM_WEIRD_SUBSTANCE, cost):
														_gs_got = 1
														if mz_try_cell(c, prb, tm, 16, 15, 240):
															_gs_wk = [_bn, c]
														_nt2 = measure()
														if _nt2 in own_t:
															_gs_pt = _nt2
													if not _gs_pt:
														move(tm[_mc][2])
														cur = _bn
											if not _gs_pt and cur != home and cur in paths:
												cur, _wk2, _gs_pt = mz_wh_ab(cur, own_s, prb, tm, paths[cur][1], 16, 15, 240)
												if _wk2:
													if _gs_wk:
														_gs_wk += _wk2
													else:
														_gs_wk = _wk2
									elif _dm <= 4:
										cur, _gs_got, _gs_wk, _gs_pt, _gs_mv = mz_greedy_sprint(cur, hx, hy, c, tx, ty, t, cost, 16, 15, 240, tm, prb, own_t, own_s, lim_h4)
									else:
										_gs_got, _gs_wk, _gs_pt, _gs_mv = 0, None, None, False
									if _gs_wk:
										if not med_st:
											if can_med:
												med_st = 1
										if _gs_pt or measure() in own_t:
											pend_wk += _gs_wk
											MAZE_HAS_SHORTCUT_WALL = True
										else:
											_pr = mz_relax_bfs(_gs_wk, paths, 7, own_t, d2mv, fast_p or None, race_p)
											if _pr:
												pend_wk += _gs_wk
												_gs_pt = _pr
									if _gs_got:
										g_now += per * _gs_got
										last = -1
										if mz16_su(99, c, t, fast_p):
											med_st = 1
									if _gs_pt:
										pref_t = _gs_pt
										continue
									if _gs_mv:
										continue
						hgot = False
						if home in prb:
							hpr = prb[home]
							for hd in hpr:
								if can_move(hd):
									mz_open_dirs(home, hpr, prb, tm, MAZE_OPEN_NEIGHBORS, MAZE_OPEN_NEIGHBORS[home])
									hgot = True
									break
						elif mz_try_cell(home, prb, tm, 16, 15, 240):
							hgot = True
						if hgot:
							if not med_st:
								if can_med:
									med_st = 1
							pr = mz_relax_bfs([home], paths, 7, own_t, d2mv, fast_p or None, race_p)
							if pr != None:
								pend_wk.append(home)
								pref_t = pr
								continue
						if med_st:
							if med_st == 1:
								mz16_su(6, 0, None, fast_p)
								if g_now < g20 and len(own) >= 4 and med_cnt < 12:
									m1_r = e_3_c1g(own, paths, home, 10, t, None)
									if m1_r:
										if m1_r[0] == False:
											pref_t = m1_r[1]
											continue
										med_cands, med_best_s, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_v, med_st = m1_r
									else:
										med_st = 0
								else:
									med_st = 0
							if med_st == 2:
								intr, _mt, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v = mz_med_b2(med_cands, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v, own, ap_p, t, False, None, False)
								if intr:
									pref_t = _mt
									continue
								if med_best_v != home and med_best_v in paths:
									med_np = {med_best_v: ([], None, 0, None)}
									med_fp = {MIXED_GRID_ROUTE_CACHE[16][med_best_v]: (med_best_v, [], None)}
									med_rp = {}
									med_nq = med_best_v, [], None, None, None
									med_nq2 = None
									med_ni = 0
									med_st = 3
								else:
									med_st = 0
							if med_st == 3:
								intr, p_t3, med_nq, med_nq2, med_ni = b3_jc_plant_sort(med_nq, med_nq2, med_ni, med_np, med_fp, med_rp, own, d2mv, 7, 999, 16, t, False, None)
								if intr:
									pref_t = p_t3
									continue
								med_st = 4
							if med_st == 4:
								if med_best_v in paths:
									if measure() == t:
										cur, p_t4 = e_3_c1b20(med_best_v, paths, own_t, t, 16, False)
										if p_t4 != None:
											pref_t = p_t4
										home = med_best_v
										hx = home % 16
										hy = home // 16
										hx_lo = hx - 5
										hx_hi = hx + 5
										hy_lo = hy - 5
										hy_hi = hy + 5
										MAZE_WAITING_TILE = home
										paths = med_np
										MAZE_SHORTEST_PATHS = paths
										fast_p = ({}, med_fp)[g_now < goal_h4]
										race_p = med_rp
										med_st = 0
										med_cnt += 1
										if med_cnt >= 12:
											can_med = False
										continue
								else:
									med_st = 0
		if not go_for:
			if c in known:
				is_early = seen < up_e
				is_w2 = False
				if is_early:
					deadline = seen + 0.2
				else:
					deadline = seen + 1.0
					if cur == home:
						if c in paths:
							p0, r0, lp2, _f = paths[c]
							if lp2 <= 14:
								w2d = seen + 0.16 + 0.03 * (lp2 - 7)
								if w2d < deadline:
									deadline = w2d
									is_w2 = True
					if not is_w2:
						if c in paths:
							p0, r0, rd, _f = paths[c]
						else:
							rd = abs(cur % 16 - tx) + abs(cur // 16 - ty)
						if rd > 12:
							rd = 12
						deadline = seen + 0.55 + 0.04 * rd
				lt1 = {t: 1}
				if cur == home:
					t = measure()
					while True:
						if t not in lt1:
							cfr = True
							break
						t = measure()
						if t not in lt1:
							cfr = True
							break
						if get_time() >= deadline:
							go_for = True
							if not is_w2:
								if not is_early:
									if seen >= up_75:
										if c in MAZE_OPEN_NEIGHBORS:
											adopt = c
							break
						t = measure()
				else:
					while measure() in lt1 and get_time() < deadline:
						continue
					go_for = measure() in lt1
					if go_for:
						if not is_w2:
							if not is_early:
								if seen >= up_75:
									if c in MAZE_OPEN_NEIGHBORS:
										adopt = c
			else:
				in_sec = c in sec
				do_lost = in_sec
				if not do_lost:
					if seen >= up_35:
						if c + 16 in known:
							do_lost = True
						elif c - 16 in known:
							do_lost = True
						else:
							if tx < 15:
								if c + 1 in known:
									do_lost = True
							if not do_lost:
								if tx:
									if c - 1 in known:
										do_lost = True
				if do_lost:
					lw = 3.0
					if seen >= up_35:
						if in_sec:
							lw = 0.65
						else:
							lw = 1.1
					deadline = seen + lw
					lt1 = {t: 1}
					lgo = False
					if cur == home:
						t = measure()
						while True:
							if t not in lt1:
								cfr = True
								break
							t = measure()
							if t not in lt1:
								cfr = True
								break
							if get_time() >= deadline:
								lgo = True
								break
							t = measure()
					else:
						while measure() in lt1 and get_time() < deadline:
							continue
						lgo = measure() in lt1
					if lgo:
						if e_3_c0_g2_unr(cur, home, c, tx, ty, 16, True, cost, lt1, known, paths, own, own_t, own_s):
							MAZE_PATHS_NEED_REBUILD = True
							lp_q = None
							race_p = {}
							if not med_st:
								if can_med:
									med_st = 1
				else:
					lt1 = {t: 1}
					if cur == home:
						t = measure()
						while t in lt1:
							t = measure()
						cfr = True
					else:
						t = measure()
						while t in lt1:
							t = measure()
						pref_t = t
						continue
		if cfr:
			if t in fast_p:
				c, fpk, frp = fast_p[t]
				for d in fpk:
					move(d)
				fok = use_item(ITEM_WEIRD_SUBSTANCE, cost)
				cur = c
				if fok:
					g_now += per
					if g_now >= goal_h4:
						fast_p = {}
					last = -1
					nt = measure()
					if nt in own_t:
						pref_t = nt
						continue
					if nt and g_now < lim_h4:
						_cx, _cy = t
						_nx, _ny = nt
						if -3 <= _nx - _cx <= 3 and -3 <= _ny - _cy <= 3:
							cur, g_now, last, _gs_pt, med_st = mz_gs_post(cur, _cx, _cy, nt, cost, per, g_now, last, tm, prb, own_t, own_s, pend_wk, med_st, can_med, lim_h4)
							if _gs_pt:
								pref_t = _gs_pt
								continue
							if cur != c:
								continue
				else:
					nt = -1
					if mz_endh(lim, cost):
						MAZE_CURRENT_TILE = cur
						return 2
					if measure() and mz16_su(-1, c, t, fast_p):
						med_st = 1
				x, wk, brk, ow2 = mz_wh_prb(c, frp, nt, own_s, prb, tm, 16, 15, 240)
				if ow2:
					pref_t = ow2
				if wk:
					med_st, pr, _u = _free_slot_14(wk, brk, paths, 7, own_t, d2mv, fast_p or None, race_p, pend_wk, med_st, can_med)
					if pr:
						pref_t = pr
				cur = x
				continue
			elif t in race_p:
				if g_now < lim_h4:
					rab, rat, rok = mz_do_race(race_p[t], t, cost)
					cur = get_pos_x() + get_pos_y() * 16
					if not rab:
						if rok:
							g_now += per
							last = -1
							if mz16_su(99, cur, t, fast_p):
								med_st = 1
							rnt = measure()
							if rnt in own_t:
								pref_t = rnt
								continue
							if rnt != None:
								if g_now < lim_h4:
									_cx, _cy = t
									cur, g_now, last, _gs_pt, med_st = mz_gs_post(cur, _cx, _cy, rnt, cost, per, g_now, last, tm, prb, own_t, own_s, pend_wk, med_st, can_med, lim_h4)
									if _gs_pt:
										pref_t = _gs_pt
										continue
									rnt = measure()
							rat = rnt
					cur, ow0, med_st = e_4_d3_w(cur, home, rat, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, 16, 15, 240)
					if ow0:
						pref_t = ow0
					continue
				pref_t = t
				continue
			pref_t = t
			continue
		if go_for:
			cur, prev_cur, aborted, abt_t = mz_step_tgt(cur, c, home, t, adj_k, dirs, rdirs, known, paths, 7, g_now, 16)
			if aborted:
				cur, ow0, med_st = e_4_d3_w(cur, home, abt_t, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, 16, 15, 240)
				if ow0:
					pref_t = ow0
				continue
			if g_now >= goal_h8:
				hr = mz_try_harv(goal_h, goal)
				if hr < 2:
					if not hr:
						return 0
					continue
			if can_harvest():
				ok = use_item(ITEM_WEIRD_SUBSTANCE, cost)
			else:
				ok = False
			if ok:
				g_now += per
				last = -1
			if adopt >= 0:
				if ok:
					mz_adopt(adopt)
					can_med = len(own) >= 4 and med_cnt < 12
					MAZE_PATHS_NEED_REBUILD = True
					lp_q = None
					race_p = {}
					if not med_st:
						if can_med:
							med_st = 1
					for ox_i in own:
						ot_k = MIXED_GRID_ROUTE_CACHE[16][ox_i]
						if ot_k not in own_t:
							own_t[ot_k] = ox_i
							own_s[ot_k] = ox_i
					adopt = -1
			if not ok:
				if mz_endh(lim, cost):
					MAZE_CURRENT_TILE = cur
					return 2
			nt = -1
			if ok:
				nt = measure()
				if nt in own_t:
					pref_t = nt
					continue
				if nt and g_now < lim_h4:
					_cx, _cy = t
					_nx, _ny = nt
					if -3 <= _nx - _cx <= 3 and -3 <= _ny - _cy <= 3:
						cur, g_now, last, _gs_pt, med_st = mz_gs_post(cur, _cx, _cy, nt, cost, per, g_now, last, tm, prb, own_t, own_s, pend_wk, med_st, can_med, lim_h4)
						if _gs_pt:
							pref_t = _gs_pt
							continue
						if cur != c:
							continue
			cur, med_st, _pt, _rd = _free_slot_20(cur, c, home, prev_cur, adj_k, rdirs, paths, nt, own_t, own_s, prb, tm, 16, 15, 240, 7, d2mv, fast_p or None, race_p, pend_wk, med_st, can_med)
			if _pt:
				pref_t = _pt
def mz_wh_prb(x, rp, nt, own_s, prb, tm, n, n1, nn_n):
	adj = MAZE_OPEN_NEIGHBORS
	wk = None
	if x in prb:
		pr = prb[x]
		for d in pr:
			if can_move(d):
				mz_open_dirs(x, pr, prb, tm, adj, adj[x])
				wk = [x]
				break
	elif mz_try_cell(x, prb, tm, n, n1, nn_n):
		wk = [x]
	while rp:
		rd, x, rp = rp
		move(rd)
		t2 = measure()
		if t2 in own_s:
			return x, wk, True, t2
		if x in prb:
			pr = prb[x]
			for d in pr:
				if can_move(d):
					mz_open_dirs(x, pr, prb, tm, adj, adj[x])
					if wk:
						wk.append(x)
					else:
						wk = [x]
					break
		elif mz_try_cell(x, prb, tm, n, n1, nn_n):
			if wk:
				wk.append(x)
			else:
				wk = [x]
	return x, wk, False, None
def mz_wh_ab(x, own_s, prb, tm, rp, n, n1, nn_n):
	adj = MAZE_OPEN_NEIGHBORS
	wk = None
	if x in prb:
		pr = prb[x]
		for d in pr:
			if can_move(d):
				mz_open_dirs(x, pr, prb, tm, adj, adj[x])
				wk = [x]
				break
	elif mz_try_cell(x, prb, tm, n, n1, nn_n):
		wk = [x]
	ow = None
	while rp:
		t2 = measure()
		if t2 in own_s:
			ow = t2
			break
		rd, x, rp = rp
		move(rd)
		if x in prb:
			pr = prb[x]
			for d in pr:
				if can_move(d):
					mz_open_dirs(x, pr, prb, tm, adj, adj[x])
					if wk == None:
						wk = [x]
					else:
						wk.append(x)
					break
		elif mz_try_cell(x, prb, tm, n, n1, nn_n):
			if wk == None:
				wk = [x]
			else:
				wk.append(x)
	return x, wk, ow
def mz_serve3(goal, per, cost, g0, park):
 # 0: done, 1: the maze's uses are spent, 2: I harvested the spent maze, 3: megafarm split
	if not park:
		return mz_serve_1d(goal, per, cost, g0)
	if MAZE_SIZE == 8:
		if MAZE_MAP_IS_COMPLETE:
			if not MAZE_KNOWN_MAX_DRONES:
				return e_3_c0g_w(goal, per, cost, g0)
	if MAZE_SIZE == 16:
		if not MAZE_MAP_IS_COMPLETE:
			if not MAZE_KNOWN_MAX_DRONES:
				return mz_wait_md(goal, per, cost, g0)
	global MAZE_CURRENT_TILE
	global MAZE_PATHS_NEED_REBUILD
	global MAZE_SHORTEST_PATHS
	global MAZE_HAS_SHORTCUT_WALL
	global MAZE_WAITING_TILE
	global MAZE_TILE_OWNER
	n = MAZE_SIZE
	n1 = n - 1
	nn_n = n * n1
	dirs = ALL_DIRECTIONS
	rdirs = OPPOSITE_DIRECTIONS
	own = MAZE_TILE_OWNER
	known = MAZE_TILE_DEPTH
	paths = MAZE_SHORTEST_PATHS
	home = MAZE_WAITING_TILE
	_v8_hit = False
	_ot0 = None
	_os0 = None
	if n == 12 and MAZE_KNOWN_MAX_DRONES == 0 and MAZE_MAP_IS_COMPLETE and MAZE_VOR8 != None:
		_h2i, _o8, _ot8, _os8, _p4p = MAZE_VOR8
		if home in _h2i:
			_vid = _h2i[home]
			own = _o8[_vid]
			MAZE_TILE_OWNER = own
			_ot0 = _ot8[_vid]
			_os0 = _os8[_vid]
			_v8_hit = True
	hx = home % n
	hy = home // n
	race = MAZE_RACE_DISTANCE
	prb = MAZE_WALLS_TO_CHECK
	dmv, d2mv, tm, lim, gmin, own_t, own_s, cur, pref_t, goal_h, goal_h4, goal_h8, g_now, can_med, g20 = _free_slot_13(n, goal, per, g0, own, home, MAZE_CURRENT_TILE, _ot0, _os0)
	gmin4 = min(goal_h4, gmin - 4 * per)
	last = -1
	pend_wk = []
	lp_q = None
	lp_i = 0
	lp_p = None
	lp_fp = None
	lp_rp = None
	lp_race = race
	fast_p = {(hx, hy): (home, [], None)}
	race_p = {}
	mwake = None
	mw_dirty = False
	lim_h4 = min(goal_h4, lim - 4 * per)
	chk_md = MAZE_KNOWN_MAX_DRONES > 0
	buy_md = chk_md and MAZE_MIDRUN_BUY_GOLD > 0 and MAZE_MY_DRONE_ID == 0
	gs_lim = lim_h4
	if chk_md and MAZE_MIDRUN_BUY_GOLD > 0 and MAZE_MIDRUN_BUY_GOLD - per < gs_lim:
		gs_lim = MAZE_MIDRUN_BUY_GOLD - per
	sp_chk = False
	if not _v8_hit and not chk_md and n == 12 and max_drones() == 8 and len(own) >= 24:
		sp_chk = True
		sp_t = get_time() + 0.5 + max(0, 60 - len(own)) * 0.02
	med_cnt = 0
	med_st = 0
	if MAZE_HAS_SHORTCUT_WALL and n == 12 and len(own) >= 6:
		med_st = 1
	med_q = None
	med_best_v = home
	ap_p = {}
	while True:
		if chk_md:
			if buy_md:
				if num_items(ITEM_GOLD) >= MAZE_MIDRUN_BUY_GOLD:
					unlock(UNLOCK_MEGAFARM)
			if max_drones() > MAZE_KNOWN_MAX_DRONES:
				MAZE_CURRENT_TILE = cur
				return 3
		if pref_t:
			t = pref_t
			pref_t = None
		else:
			t = measure()
			if not t:
				MAZE_CURRENT_TILE = cur
				if num_items(ITEM_GOLD) >= goal:
					return 0
				return 1
  # ULTRA-FAST PATH: t is in my own territory!
		tx, ty = t
		c = tx + ty * n
		if c in own:
			while True:
				has_crp = False
				if cur == home:
					if c in paths:
						pk, crp, lpk, _f = paths[c]
						has_crp = True
						if lpk <= 7:
							for d in pk:
								move(d)
							cur = c
						else:
							oab, oat = _free_slot_17(pk, t)
							if oab:
								cur, ow0, med_st = e_4_d3_w(get_pos_x() + get_pos_y() * n, home, oat, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, n, n1, nn_n)
								if ow0:
									pref_t = ow0
								break
							cur = c
					else:
						mz_walk(cur, c, 9999)
						cur = c
				else:
					cur, has_crp, crp, oab, oat = mz_walk_off(cur, c, t, 7, ap_p, dmv, paths)
					if oab:
						cur, ow0, med_st = e_4_d3_w(get_pos_x() + get_pos_y() * n, home, oat, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, n, n1, nn_n)
						if ow0:
							pref_t = ow0
						break
				if g_now >= goal_h8:
					hr = mz_try_harv(goal_h, goal)
					if hr < 2:
						if not hr:
							return 0
						break
				if use_item(ITEM_WEIRD_SUBSTANCE, cost):
					g_now += per
					last = -1
					if chk_md:
						if buy_md:
							if num_items(ITEM_GOLD) >= MAZE_MIDRUN_BUY_GOLD:
								unlock(UNLOCK_MEGAFARM)
								MAZE_CURRENT_TILE = cur
								return 3
						if max_drones() > MAZE_KNOWN_MAX_DRONES:
							MAZE_CURRENT_TILE = cur
							return 3
					nt = measure()
					if nt in own_t:
						cg = False
						if c in prb:
							cpr = prb[c]
							for cd in cpr:
								if can_move(cd):
									mz_open_dirs(c, cpr, prb, tm, MAZE_OPEN_NEIGHBORS, MAZE_OPEN_NEIGHBORS[c])
									cg = True
									break
						elif mz_try_cell(c, prb, tm, n, n1, nn_n):
							cg = True
						if cg:
							pend_wk.append(c)
							if not med_st and can_med:
								med_st = 1
							MAZE_HAS_SHORTCUT_WALL = True
						t = nt
						c = own_t[nt]
						continue
					if nt and g_now < gs_lim:
						_tx, _ty = t
						_nx, _ny = nt
						if -1 <= _nx - _tx <= 1 and -1 <= _ny - _ty <= 1:
							cur, g_now, last, _st_pt = _free_slot_22(c, t, nt, g_now, per, cost, gs_lim, last, n, n1, dmv, tm, own_t, pend_wk)
							if _st_pt:
								t = _st_pt
								c = own_t[_st_pt]
								continue
							if cur != c:
								break
				else:
					nt = -1
					if mz_endh(lim, cost):
						MAZE_CURRENT_TILE = cur
						return 2
				if not has_crp:
					if c in paths:
						p0, crp, l0, _f = paths[c]
						has_crp = True
				if has_crp:
					x, wk, brk, ow2 = mz_wh_prb(c, crp, nt, own_s, prb, tm, n, n1, nn_n)
					if wk:
						med_st, pr, _rd = _free_slot_14(wk, brk, paths, race, own_t, d2mv, fast_p, race_p, pend_wk, med_st, can_med)
						if _rd:
							mw_dirty = True
						if pr:
							pref_t = pr
					cur = x
					if ow2:
						if not chk_md:
							t = ow2
							c = own_t[ow2]
							continue
						pref_t = ow2
				else:
					cur, loc_p = mz_walk_home(cur, home, own_s, nt)
					if loc_p != None:
						pref_t = loc_p
				break
			continue
  # NON-OWN TREASURE PATH
		go_for = False
		adj_k = -1
		did_f = False
		did_r = False
		cfr = False
		if c != last:
			last = c
			g_now = num_items(ITEM_GOLD)
			if g_now >= gmin:
				if g_now >= goal:
					return 0
				if g_now > lim:
					MAZE_CURRENT_TILE = cur
					return 1
			df = c - cur
			if df in dmv:
				if df == n:
					if can_move(North):
						adj_k = 0
						go_for = True
				elif df == -n:
					if can_move(South):
						adj_k = 2
						go_for = True
				elif df == 1:
					if tx > 0 and can_move(East):
						adj_k = 1
						go_for = True
				elif df == -1:
					if tx < n1 and can_move(West):
						adj_k = 3
						go_for = True
			if not go_for:
				if MAZE_PATHS_NEED_REBUILD:
					if lp_q == None:
						lp_race = race
						if not MAZE_MAP_IS_COMPLETE:
							lp_race = 999
					intr_p, p_t3, lp_q, lp_i, lp_p, lp_fp, lp_rp = e_3_c2_c0(lp_q, lp_i, lp_p, lp_fp, lp_rp, home, hx, hy, n, n1, nn_n, own, own_t, prb, d2mv, race, lp_race, True)
					if intr_p:
						pref_t = p_t3
						continue
					MAZE_PATHS_NEED_REBUILD = False
					MAZE_SHORTEST_PATHS = lp_p
					paths = lp_p
					fast_p = lp_fp
					race_p = lp_rp
					mw_dirty = True
				if pend_wk:
					pr = mz_relax_bfs(pend_wk, paths, race, own_t, d2mv, fast_p, race_p)
					mw_dirty = True
					if pr != None:
						pref_t = pr
						continue
					pend_wk = []
				if cur == home:
					if c in paths:
						p0, r0, loc_lp, _f = paths[c]
						if loc_lp <= race:
							go_for = True
					if not go_for:
						hgot = False
						if home in prb:
							hpr = prb[home]
							for hd in hpr:
								if can_move(hd):
									mz_open_dirs(home, hpr, prb, tm, MAZE_OPEN_NEIGHBORS, MAZE_OPEN_NEIGHBORS[home])
									hgot = True
									break
						elif mz_try_cell(home, prb, tm, n, n1, nn_n):
							hgot = True
						if hgot:
							if not med_st:
								if can_med:
									med_st = 1
							pr = mz_relax_bfs([home], paths, race, own_t, d2mv, fast_p, race_p)
							mw_dirty = True
							if pr != None:
								pend_wk.append(home)
								pref_t = pr
								continue
				if not go_for:
					if sp_chk:
						if num_drones() >= 8:
							sp_chk = False
						elif get_time() >= sp_t:
							MAZE_CURRENT_TILE = cur
							return 4
					if chk_md and n == 12 and MAZE_VOR8 == None and cur == home and MAZE_INIT_ORD and not MAZE_PATHS_NEED_REBUILD and (med_cnt >= 1 or g_now >= MAZE_MIDRUN_BUY_GOLD - 25 * per):
						mwake, mw_dirty = _free_slot_19(mwake, mw_dirty, own_t, race_p)
						_bg = (0, MAZE_MIDRUN_BUY_GOLD)[buy_md]
						if not mz12_step_vor8(mwake, _bg):
							pref_t = measure()
							continue
					if med_st:
						if cur == home:
							if med_st < 2:
								if g_now >= g20 or (chk_md and MAZE_MIDRUN_BUY_GOLD > 0 and g_now >= MAZE_MIDRUN_BUY_GOLD - 15 * per):
									med_st = 0
							if med_st == 1:
								m1_r = e_3_c1g(own, paths, home, 10, t, mwake)
								if m1_r:
									if m1_r[0] == False:
										pref_t = m1_r[1]
										continue
									med_cands, med_best_s, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_v, med_st = m1_r
								else:
									med_st = 0
							if med_st == 2:
								t1 = {t: 1}
								m_cont = MAZE_MAP_IS_COMPLETE and not chk_md and not sp_chk
								if m_cont:
									mwake, mw_dirty = _free_slot_19(mwake, mw_dirty, own_t, race_p)
								intr, _mt, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v = mz_med_b2(med_cands, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v, own, ap_p, t, m_cont, mwake, False)
								if intr:
									if m_cont:
										t = _mt
										cfr = True
										go_for = True
									else:
										pref_t = _mt
										continue
								else:
									if med_best_v != home and med_best_v in paths:
										med_np = {med_best_v: ([], None, 0, None)}
										med_fp = {MIXED_GRID_ROUTE_CACHE[n][med_best_v]: (med_best_v, [], None)}
										med_rp = {}
										med_nq = med_best_v, [], None, None, None
										med_nq2 = None
										med_ni = 0
										med_st = 3
									else:
										med_st = 0
									if m_cont:
										loc_t3 = measure()
										if loc_t3 not in t1:
											pref_t = loc_t3
											continue
							if med_st == 3:
								mr = race
								if not MAZE_MAP_IS_COMPLETE:
									mr = 999
								m_cont = MAZE_MAP_IS_COMPLETE and not chk_md and not sp_chk
								if m_cont:
									mwake, mw_dirty = _free_slot_19(mwake, mw_dirty, own_t, race_p)
								intr, p_t3, med_nq, med_nq2, med_ni = b3_jc_plant_sort(med_nq, med_nq2, med_ni, med_np, med_fp, med_rp, own, d2mv, race, mr, n, t, m_cont, mwake)
								if intr:
									if m_cont:
										t = p_t3
										cfr = True
										go_for = True
									else:
										pref_t = p_t3
										continue
								else:
									med_st = 4
									if m_cont:
										loc_t3 = measure()
										if loc_t3 != t:
											pref_t = loc_t3
											continue
							if med_st == 4:
								if med_best_v in paths:
									if measure() == t:
										cur, p_t4 = e_3_c1b20(med_best_v, paths, own_t, t, n, chk_md)
										if p_t4 != None:
											pref_t = p_t4
										home = med_best_v
										hx = home % n
										hy = home // n
										MAZE_WAITING_TILE = home
										paths = med_np
										MAZE_SHORTEST_PATHS = paths
										fast_p = med_fp
										race_p = med_rp
										mwake = None
										med_st = 0
										med_cnt += 1
										if med_cnt >= 12:
											can_med = False
										continue
								else:
									med_st = 0
		if not go_for:
			if MAZE_MAP_IS_COMPLETE:
				lt_p = t
				lt1 = {lt_p: 1}
				if chk_md:
					if n == 12 and MAZE_VOR8 == None and cur == home and MAZE_INIT_ORD and not MAZE_PATHS_NEED_REBUILD:
						mwake, mw_dirty = _free_slot_19(mwake, mw_dirty, own_t, race_p)
						_bg = (0, MAZE_MIDRUN_BUY_GOLD)[buy_md]
						if not mz12_step_vor8(mwake, _bg):
							pref_t = measure()
							continue
					at_h = cur == home and g_now < goal_h4
					t = measure()
					if buy_md:
						while True:
							if t not in lt1:
								break
							t = measure()
							if t not in lt1:
								break
							if num_items(ITEM_GOLD) >= MAZE_MIDRUN_BUY_GOLD:
								unlock(UNLOCK_MEGAFARM)
								MAZE_CURRENT_TILE = cur
								return 3
							t = measure()
					else:
						while True:
							if t not in lt1:
								break
							t = measure()
							if t not in lt1:
								break
							if max_drones() > MAZE_KNOWN_MAX_DRONES:
								MAZE_CURRENT_TILE = cur
								return 3
							t = measure()
					if at_h:
						if t in fast_p:
							c, fpk, frp = fast_p[t]
							for d in fpk:
								move(d)
							fok = use_item(ITEM_WEIRD_SUBSTANCE, cost)
							did_f = True
						elif t in race_p:
							cfr = True
						else:
							pref_t = t
							continue
					elif cur == home:
						cfr = True
					else:
						pref_t = t
						continue
				elif cur == home:
					can_stay = False
					if g_now < goal_h4:
						if not sp_chk:
							if not MAZE_PATHS_NEED_REBUILD:
								if not pend_wk:
									if not med_st:
										if home in prb:
											hp0 = prb[home]
											all_fp = len(fast_p) == len(own)
											can_stay = True
					t = measure()
					if can_stay:
						while True:
							while t in lt1:
								t = measure()
							if t in fast_p:
								c, fpk, frp = fast_p[t]
								for d in fpk:
									move(d)
								fok = use_item(ITEM_WEIRD_SUBSTANCE, cost)
								did_f = True
								break
							if t in race_p:
								if g_now < lim_h4:
									rab, rat, rok = mz_do_race(race_p[t], t, cost)
									did_r = True
									break
							if t:
								if all_fp or t not in own_t:
									g_now += per
									if g_now < gmin4:
										stay = True
										for d0 in hp0:
											if can_move(d0):
												stay = False
												break
										if stay:
											lt1 = {t: 1}
											t = measure()
											continue
							pref_t = t
							break
						if not did_f and not did_r:
							continue
					else:
						while t in lt1:
							t = measure()
						cfr = True
				else:
					t = measure()
					while t in lt1:
						t = measure()
					pref_t = t
					continue
		if cfr:
			if t in fast_p:
				c, fpk, frp = fast_p[t]
				for d in fpk:
					move(d)
				if g_now >= goal_h4:
					hr = mz_try_harv(goal_h, goal)
					if hr < 2:
						cur = c
						if not hr:
							return 0
						continue
				fok = use_item(ITEM_WEIRD_SUBSTANCE, cost)
				did_f = True
			elif t in race_p:
				if g_now < lim_h4:
					rab, rat, rok = mz_do_race(race_p[t], t, cost)
					did_r = True
				else:
					pref_t = t
					continue
			else:
				pref_t = t
				continue
		if did_f:
			cur = c
			if fok:
				g_now += per
				last = -1
				if chk_md:
					if buy_md and num_items(ITEM_GOLD) >= MAZE_MIDRUN_BUY_GOLD:
						unlock(UNLOCK_MEGAFARM)
						MAZE_CURRENT_TILE = cur
						return 3
					if max_drones() > MAZE_KNOWN_MAX_DRONES:
						MAZE_CURRENT_TILE = cur
						return 3
				nt = measure()
				if nt in own_t:
					pref_t = nt
					continue
				if nt and g_now < gs_lim:
					_tx, _ty = t
					_nx, _ny = nt
					if -1 <= _nx - _tx <= 1 and -1 <= _ny - _ty <= 1:
						cur, g_now, last, _st_pt = _free_slot_22(c, t, nt, g_now, per, cost, gs_lim, last, n, n1, dmv, tm, own_t, pend_wk)
						if _st_pt:
							pref_t = _st_pt
							continue
						if cur != c:
							continue
			else:
				nt = -1
				if mz_endh(lim, cost):
					MAZE_CURRENT_TILE = cur
					return 2
			x, wk, brk, ow2 = mz_wh_prb(c, frp, nt, own_s, prb, tm, n, n1, nn_n)
			if ow2:
				pref_t = ow2
			if wk:
				med_st, pr, _rd = _free_slot_14(wk, brk, paths, race, own_t, d2mv, fast_p, race_p, pend_wk, med_st, can_med)
				if _rd:
					mw_dirty = True
				if pr:
					pref_t = pr
			cur = x
			continue
		if did_r:
			cur = get_pos_x() + get_pos_y() * n
			if not rab:
				if rok:
					g_now += per
					last = -1
					rnt = measure()
					if rnt in own_t:
						pref_t = rnt
						continue
					rat = rnt
			cur, ow0, med_st = e_4_d3_w(cur, home, rat, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, n, n1, nn_n)
			if ow0:
				pref_t = ow0
			continue
		if go_for:
			cur, prev_cur, aborted, abt_t = mz_step_tgt(cur, c, home, t, adj_k, dirs, rdirs, known, paths, race, g_now, n)
			if aborted:
				cur, ow0, med_st = e_4_d3_w(cur, home, abt_t, own_t, own_s, prb, tm, paths, pend_wk, med_st, can_med, n, n1, nn_n)
				if ow0:
					pref_t = ow0
				continue
			if g_now >= goal_h8:
				hr = mz_try_harv(goal_h, goal)
				if hr < 2:
					if not hr:
						return 0
					continue
			if can_harvest():
				ok = use_item(ITEM_WEIRD_SUBSTANCE, cost)
			else:
				ok = False
			if ok:
				g_now += per
				last = -1

			if not ok:
				if mz_endh(lim, cost):
					MAZE_CURRENT_TILE = cur
					return 2
			nt = -1
			if ok:
				nt = measure()
				if nt in own_t:
					pref_t = nt
					continue
			cur, med_st, _pt, _rd = _free_slot_20(cur, c, home, prev_cur, adj_k, rdirs, paths, nt, own_t, own_s, prb, tm, n, n1, nn_n, race, d2mv, fast_p, race_p, pend_wk, med_st, can_med)
			if _rd:
				mw_dirty = True
			if _pt:
				pref_t = _pt
def mz_park():
	global MAZE_WAITING_TILE
	global MAZE_SHORTEST_PATHS
	global MAZE_PATHS_NEED_REBUILD
	root = MAZE_ROOT_TILE
	cn = MAZE_BRANCH_SIZES
	pb = root
	no = len(MAZE_TILE_OWNER)
	if cn and root in cn and cn[root] == no:
				half = no // 2
				for x, px in MAZE_TILE_VISIT_ORDER:
					if cn[x] > half:
						pb = x
	MAZE_WAITING_TILE = pb
	MAZE_PATHS_NEED_REBUILD = True
	MAZE_SHORTEST_PATHS = {}
def mz_med_b2(med_cands, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v, own, ap_p, t, m_cont, mwake, per_lvl):
	ad = MAZE_OPEN_NEIGHBORS
	own_m1 = len(own) - 1
	mc_n = len(med_cands)
	t1 = {t: 1}
	while med_ci < mc_n:
		pruned = False
		if not med_q:
			loc_t3 = measure()
			if m_cont:
				if loc_t3 in mwake:
					return True, loc_t3, med_ci, None, None, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v
			elif loc_t3 not in t1:
				return True, loc_t3, med_ci, None, None, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v
			med_v0 = med_cands[med_ci]
			med_lb = own_m1
			med_rem = own_m1
			med_par = {med_v0: -1}
			if med_lb >= med_best_s:
				pruned = True
			else:
				med_q = None
				for loc_y in ad[med_v0]:
					med_par[loc_y] = med_v0
					med_q = loc_y, med_q
					if loc_y in own:
						med_rem -= 1
				if med_rem:
					med_lb += med_rem
					if med_lb >= med_best_s:
						pruned = True
				else:
					med_q = None
				med_nq2 = None
		if not pruned:
			while med_q:
				if per_lvl:
					loc_t3 = measure()
					if loc_t3 not in t1:
						return True, loc_t3, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v
					while med_q:
						loc_x, med_q = med_q
						for loc_y in ad[loc_x]:
							if loc_y not in med_par:
								med_par[loc_y] = loc_x
								med_nq2 = loc_y, med_nq2
								if loc_y in own:
									med_rem -= 1
				elif m_cont:
					while med_q:
						loc_t3 = measure()
						if loc_t3 in mwake:
							return True, loc_t3, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v
						loc_x, med_q = med_q
						for loc_y in ad[loc_x]:
							if loc_y not in med_par:
								med_par[loc_y] = loc_x
								med_nq2 = loc_y, med_nq2
								if loc_y in own:
									med_rem -= 1
				else:
					while med_q:
						loc_t3 = measure()
						if loc_t3 not in t1:
							return True, loc_t3, med_ci, med_q, med_nq2, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v
						loc_x, med_q = med_q
						for loc_y in ad[loc_x]:
							if loc_y not in med_par:
								med_par[loc_y] = loc_x
								med_nq2 = loc_y, med_nq2
								if loc_y in own:
									med_rem -= 1
				if not med_rem:
					break
				med_lb += med_rem
				if med_lb >= med_best_s:
					pruned = True
					break
				med_q = med_nq2
				med_nq2 = None
		ap_p[med_v0] = med_par
		if not pruned and not med_rem and med_lb < med_best_s:
			med_best_s = med_lb
			med_best_v = med_v0
		med_q = None
		med_ci += 1
	return False, None, med_ci, None, None, med_v0, med_lb, med_rem, med_par, med_best_s, med_best_v
def mz_sto(start_tiles):
	start_tile_owners = {}
	for start_index in range(len(start_tiles)):
		start_tile_owners[start_tiles[start_index]] = start_index
	return start_tile_owners
def _free_slot_8(weird_goal, start_tiles, maze_size, substance_cost, gold_goal):
	global MAZE_SIZE
	global DIR_TILE_INDEX_OFFSET
	MAZE_SIZE = maze_size
	DIR_TILE_INDEX_OFFSET = [maze_size, 1, -maze_size, -1]
	wsub_job(1, 2, weird_goal)
	entity_type = get_entity_type()
	while entity_type != ENTITY_HEDGE and entity_type != ENTITY_TREASURE:
		entity_type = get_entity_type()
	return mz_explore_edges(1, {}, maze_size, substance_cost, gold_goal, False)
WRAP_DISTANCE_BY_SIZE[8], WRAP_DISTANCE_BY_SIZE[12], WRAP_DISTANCE_BY_SIZE[16] = (0, 1, 2, 3, 4, 3, 2, 1), (0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 1)
def mh_12_tr(idx, w1_t, loc, cs, wt, req, reqc):
	mt = False
	for rr in LOOP_RANGE_9:
		cc, (cx, cy) = get_companion()
		li, pc = loc[cx][cy]
		if li:
			wci = wt[li]
			if not wci or wci == cc:
				wt[li] = cc
				req[idx] = li
				reqc[idx] = cc
				mt = True
				break
		elif cc == cs[pc]:
			mt = True
			break
		if not rr:
			break
		harvest()
		plant(ENTITY_TREE)
	if mt:
		if get_water() < w1_t:
			if num_items(ITEM_WATER):
				use_item(ITEM_WATER)
def mh_12_car(idx, tr_q, cw_ok, w1_t, y_car, loc, wt, req, reqc):
	global PENDING_CARROT_RESERVE
	if get_ground_type() != GROUND_SOIL:
		till()
	if plant(ENTITY_CARROT):
		PENDING_CARROT_RESERVE += y_car
		cc, (cx, cy) = get_companion()
		li, pc = loc[cx][cy]
		if li:
			wci = wt[li]
			if wci:
				if wci != cc:
					req[idx] = 0
					return
			if tr_q:
				if pc:
					if cc == ENTITY_TREE:
						req[idx] = 0
						return
			wt[li] = cc
			req[idx] = li
			reqc[idx] = cc
			if cw_ok:
				if get_water() < w1_t:
					if num_items(ITEM_WATER):
						use_item(ITEM_WATER)
		else:
			req[idx] = 0
	else:
		req[idx] = 0
def _free_slot_5(c, idx, tr_q, co_g, cw_ok, w1_t, y_tree, y_car, y_bush, loc, cs, wt, req, reqc):
	global PENDING_WOOD_RESERVE
	if c == ENTITY_GRASS:
		if get_ground_type() == GROUND_SOIL:
			if co_g:
				till()
			else:
				plant(ENTITY_GRASS)
	elif c == ENTITY_BUSH:
		req[idx] = 0
		if plant(c):
			PENDING_WOOD_RESERVE += y_bush
	elif c == ENTITY_TREE:
		req[idx] = 0
		if plant(ENTITY_TREE):
			PENDING_WOOD_RESERVE += y_tree
			if tr_q:
				mh_12_tr(idx, w1_t, loc, cs, wt, req, reqc)
	else:
		mh_12_car(idx, tr_q, cw_ok, w1_t, y_car, loc, wt, req, reqc)
def pk_wait(merge_check_dir, pumpkin_carrot_cost, wait_seconds, harvest_on_timeout):
	wait_deadline = get_time() + wait_seconds
	hard_deadline = wait_deadline + 25.0
	if PK_HOLD_UNTIL:
		global PK_HOLD_UNTIL
		PK_HOLD_UNTIL = 0
		t_hold = get_time() + 0.08
		while get_time() < t_hold:
			continue
	while True:
		if can_harvest():
			if measure() == measure(merge_check_dir):
				harvest()
				return True
		if get_time() > wait_deadline:
			if num_items(ITEM_CARROT) < pumpkin_carrot_cost:
				if harvest_on_timeout and get_entity_type() == ENTITY_PUMPKIN:
					harvest()
				return False
			if get_time() > hard_deadline:
				return False
def pk_replant(current_crop, still_unripe, tile_entry, is_multi_round, initial_pumpkins, max_expected_pumpkins, replant_water_limit, is_small_farm, min_water_stock, use_fertilizer):
	if current_crop != ENTITY_DEAD_PUMPKIN:
		if is_multi_round:
			current_pumpkins = num_items(ITEM_PUMPKIN)
			if not initial_pumpkins <= current_pumpkins < max_expected_pumpkins:
				return 0
		if current_crop:
			harvest()
		if get_ground_type() != GROUND_SOIL:
			till()
	if plant(ENTITY_PUMPKIN):
		tile_water = get_water()
		if use_fertilizer:
			if num_items(ITEM_FERTILIZER):
				if tile_water < 0.225:
					if num_items(ITEM_WATER) >= min_water_stock:
						use_item(ITEM_WATER)
				use_item(ITEM_FERTILIZER)
				return 2
		if tile_water < replant_water_limit:
			if is_small_farm:
				if num_items(ITEM_WATER) >= min_water_stock:
					use_item(ITEM_WATER)
			else:
				water_stock = num_items(ITEM_WATER)
				if water_stock >= 12:
					use_item(ITEM_WATER)
				elif water_stock:
					if tile_water < 0.25:
						use_item(ITEM_WATER)
		if still_unripe != None:
			still_unripe.append(tile_entry)
		return 1
	if e_3_t1_hi(16):
		if still_unripe != None:
			still_unripe.append(tile_entry)
		return 1
	return -1
def pk_job(drone_index, total_drones, rounds_left):
	global PUMPKIN_TO_CACTUS_ARGS
	global PUMPKIN_TO_CACTUS_12X12_ARGS
	farm_size = get_world_size()
	patch_loop_mode = 1
	harvester_drone = 0
	if total_drones == 2:
		patch_width = 3
		patch_height = 6
		patch_origin_x = drone_index * 3
		patch_origin_y = 0
		_ptab = pk_tab(0)
	elif total_drones == 4:
		if farm_size == 8:
			patch_width, patch_height, _ptab = 4, 4, pk_tab(1)
		else:
			patch_width, patch_height, _ptab = 6, 6, pk_tab(2)
		patch_origin_x = drone_index % 2 * patch_width
		patch_origin_y = drone_index // 2 * patch_height
	elif farm_size == 16:
		patch_width = 4
		patch_height = 4
		harvester_drone = 1
		patch_slot_16 = PUMPKIN_16_DRONE_TILE_ORDER[drone_index]
		patch_origin_x = patch_slot_16 % 4 * 4
		patch_origin_y = patch_slot_16 // 4 * 4
		_ptab = pk_tab(1)
	else:
		patch_slot_12 = drone_index
		if SUNFLOWER_DRONE_ORDER != None:
			patch_slot_12 = SUNFLOWER_DRONE_ORDER[drone_index]
			harvester_drone = 1
		patch_origin_x = patch_slot_12 % 4 * 3
		patch_origin_y = patch_slot_12 // 4 * 3
		orient_idx = 0
		if drone_index != harvester_drone:
			if sun_near(patch_origin_x + 2, patch_origin_x, get_pos_x(), 12):
				orient_idx = 2
			if sun_near(patch_origin_y + 2, patch_origin_y, get_pos_y(), 12):
				orient_idx += 1
		_ptab = pk_tab(3)[orient_idx]
		patch_loop_mode = 2
	patch_tile_count, tile_coord_stride, tile_to_cycle_idx, cycle_step_dirs, cycle_tile_entries, local_move_table, skip_route_slice = _ptab
	pumpkin_seed_cost = get_cost(ENTITY_PUMPKIN)[ITEM_CARROT]
	cycle_start_idx = 0
	if patch_loop_mode == 1:
		start_x = get_pos_x()
		start_y = get_pos_y()
		rel_start_x = (start_x - patch_origin_x) % farm_size
		if rel_start_x < patch_width:
			entry_local_x = rel_start_x
		elif rel_start_x - patch_width + 1 < farm_size - rel_start_x:
			entry_local_x = patch_width - 1
		else:
			entry_local_x = 0
		rel_start_y = (start_y - patch_origin_y) % farm_size
		if rel_start_y < patch_height:
			entry_local_y = rel_start_y
		elif entry_local_x == 0:
			if rel_start_y - patch_height + 1 < farm_size - rel_start_y:
				entry_local_y = patch_height - 1
			else:
				entry_local_y = 0
		elif rel_start_y - patch_height + 1 <= farm_size - rel_start_y:
			entry_local_y = patch_height - 1
		else:
			entry_local_y = 0
		cycle_start_idx = tile_to_cycle_idx[entry_local_x][entry_local_y]
	start_tile_entry = cycle_tile_entries[cycle_start_idx][1]
	go_n(patch_origin_x + start_tile_entry // tile_coord_stride, patch_origin_y + start_tile_entry % tile_coord_stride, farm_size)
	last_tile_idx = patch_tile_count - 1
	min_water_stock = 1
	if farm_size == 12:
		if num_unlocked(UNLOCK_MEGAFARM) >= 4:
			if num_unlocked(UNLOCK_EXPAND) == 6:
				min_water_stock = 125
	is_first_round = True
	while True:
		t_rs = get_time()
		end_cycle_idx = pk_pass(patch_tile_count, last_tile_idx, min_water_stock, pumpkin_seed_cost, drone_index, farm_size, rounds_left, is_first_round, cycle_step_dirs, cycle_tile_entries, cycle_start_idx, local_move_table, skip_route_slice)
		is_first_round = False
		if rounds_left <= 1:
			if PUMPKIN_TO_CACTUS_12X12_ARGS != None:
				cactus_12_plan = b3_d12(drone_index, True)
				if drone_index == 0:
					go_n(1, 0, farm_size)
					if not pk_wait(South, pumpkin_seed_cost, 4.0, False):
						return 0
					if num_drones() < 4 or not buy(UNLOCK_CACTUS):
						return 0
					if num_drones() < 4 or not buy(UNLOCK_CACTUS):
						return 0
				else:
					_gx, _gy = ((3, 2), (3, 10), (8, 5))[drone_index - 1]
					go_n(_gx, _gy, farm_size)
					wait_deadline = get_time() + 20.0
					while num_unlocked(UNLOCK_CACTUS) < 2:
						if num_drones() < 4 or get_time() > wait_deadline:
							return 0
				_br = b3_job12(drone_index, total_drones, (PUMPKIN_TO_CACTUS_12X12_ARGS[0], PUMPKIN_TO_CACTUS_12X12_ARGS[1], PUMPKIN_TO_CACTUS_12X12_ARGS[2], cactus_12_plan))
				if drone_index == 0:
					if _br == 0 or _br == 2:
						PUMPKIN_TO_CACTUS_12X12_ARGS = _br
					return 0
				return _br
			if PUMPKIN_TO_CACTUS_ARGS == None:
				if farm_size == 12 and total_drones >= 16 and drone_index != harvester_drone and num_unlocked(UNLOCK_EXPAND) < 7 and num_items(ITEM_POWER) > 1.0:
					while num_unlocked(UNLOCK_EXPAND) < 7 and get_time() - t_rs < 1.65:
						do_a_flip()
				return 0
			if drone_index == harvester_drone:
				go_n(3, 0, farm_size)
				if not pk_wait(South, pumpkin_seed_cost, 2.5, False):
					return 0
				if num_items(ITEM_PUMPKIN) < 121560 or not buy(UNLOCK_CACTUS):
					return 0
			global LS_PW
			LS_PW = t_rs
			if b3_job16(drone_index, total_drones, PUMPKIN_TO_CACTUS_ARGS) == 0 and drone_index == 0:
				PUMPKIN_TO_CACTUS_ARGS = 0
			return 0
		rounds_left -= 1
		if drone_index == harvester_drone:
			merge_check_dir = South
			cycle_start_idx = 0
			if patch_loop_mode != 1 or end_cycle_idx < 0:
				go_n(0, 0, farm_size)
			else:
				end_tile_entry = cycle_tile_entries[end_cycle_idx][1]
				end_local_x = end_tile_entry // tile_coord_stride
				end_local_y = end_tile_entry % tile_coord_stride
				if end_local_x == 0 and end_local_y > 0:
					merge_check_dir = West
				elif end_local_y > 0:
					if end_local_x <= end_local_y:
						go_n(0, end_local_y, farm_size)
						end_cycle_idx = tile_to_cycle_idx[0][end_local_y]
						merge_check_dir = West
					else:
						go_n(end_local_x, 0, farm_size)
						end_cycle_idx = tile_to_cycle_idx[end_local_x][0]
				cycle_start_idx = end_cycle_idx
			if not pk_wait(merge_check_dir, pumpkin_seed_cost, 2.5, True):
				return 0
		else:
			if patch_loop_mode == 1 and end_cycle_idx >= 0:
				cycle_start_idx = end_cycle_idx
			else:
				first_tile_entry = cycle_tile_entries[0][1]
				go_n(patch_origin_x + first_tile_entry // tile_coord_stride, patch_origin_y + first_tile_entry % tile_coord_stride, farm_size)
				cycle_start_idx = 0
			wait_deadline = get_time() + 2.5
			hard_deadline = wait_deadline + 25.0
			t_fl = 0.0
			if total_drones >= 16:
				if farm_size == 16:
					t_fl = 2.75
				elif farm_size == 12:
					t_fl = 1.55
			if end_cycle_idx != -2:
				if t_fl:
					t_fe = t_rs + t_fl
					while get_entity_type() == ENTITY_PUMPKIN and get_time() < t_fe and num_items(ITEM_POWER) > 1.0:
						do_a_flip()
				while get_entity_type() == ENTITY_PUMPKIN:
					if get_time() > wait_deadline:
						if num_items(ITEM_CARROT) < pumpkin_seed_cost or get_time() > hard_deadline:
							return 0
def pk_pass(L, Lm1, wwg, seed, i, n, a, first, pdir_init, all_t2, start_at, gxy, nosl):
	p0 = num_items(ITEM_PUMPKIN)
	if L == 36:
		if a <= 1:
			wwg = 999
	if nosl:
		ts = all_t2
		ps = pdir_init
	else:
		sk = L * 64 + start_at
		if sk in PUMPKIN_SLICE_CACHE:
			ts, ps = PUMPKIN_SLICE_CACHE[sk]
		else:
			ts = all_t2[start_at:start_at + L]
			ps = pdir_init[start_at:start_at + Lm1]
			PUMPKIN_SLICE_CACHE[sk] = ts, ps
	if first:
		todo = []
		tda = todo.append
		no_cr = not COMPANION_REQUESTS
		rem = Lm1
		for item in ts:
			e = get_entity_type()
			if e != ENTITY_PUMPKIN:
				if e == ENTITY_DEAD_PUMPKIN:
					if not plant(ENTITY_PUMPKIN):
						if not e_3_t1_hi(seed):
							return -1
				else:
					if e:
						if no_cr:
							harvest()
						elif e != ENTITY_GRASS:
							harvest()
					elif a > 0 and num_items(ITEM_PUMPKIN) >= p0 + n * n * seed:
						return -2
					if num_items(ITEM_CARROT) < seed:
						if get_ground_type() != GROUND_SOIL:
							till()
						if not e_3_t1_hi(seed):
							return -1
					else:
						if get_ground_type() != GROUND_SOIL:
							till()
						if not plant(ENTITY_PUMPKIN):
							harvest()
							plant(ENTITY_PUMPKIN)
				if get_water() < PUMPKIN_MIN_WATER_LEVEL:
					if num_items(ITEM_WATER) >= wwg:
						use_item(ITEM_WATER)
				tda(item)
			elif not can_harvest():
				tda(item)
			if rem:
				loc_a, b, dm = item
				move(dm)
				rem -= 1
	else:
		pm2 = PUMPKIN_MIN_WATER_LEVEL
		if n >= 16 and a > 1:
			pm2 = 0.15
		if num_items(ITEM_CARROT) >= n * n * seed:
			if wwg < 999 and num_items(ITEM_WATER) + 2 >= wwg:
				for d_m in ps:
					plant(ENTITY_PUMPKIN)
					if get_water() < pm2:
						if num_items(ITEM_WATER) >= wwg:
							use_item(ITEM_WATER)
					move(d_m)
				plant(ENTITY_PUMPKIN)
				if get_water() < pm2:
					if num_items(ITEM_WATER) >= wwg:
						use_item(ITEM_WATER)
			else:
				for d_m in ps:
					plant(ENTITY_PUMPKIN)
					move(d_m)
				plant(ENTITY_PUMPKIN)
		else:
			for d_m in ps:
				if not plant(ENTITY_PUMPKIN):
					if not e_3_t1_hi(seed):
						return -1
				if get_water() < pm2:
					if num_items(ITEM_WATER) >= wwg:
						use_item(ITEM_WATER)
				move(d_m)
			if not plant(ENTITY_PUMPKIN):
				if not e_3_t1_hi(seed):
					return -1
			if get_water() < pm2:
				if num_items(ITEM_WATER) >= wwg:
					use_item(ITEM_WATER)
		todo = ts
	at, ax, d_at = ts[Lm1]
	t0 = get_time()
	w_rep = 0.42
	if n == 6:
		w_rep = 0.25
	if n >= 16:
		if a <= 1:
			ft = 2.8
		else:
			ft = 3.6 - min(1.0, num_items(ITEM_FERTILIZER) / (a * 5.0))
	elif n == 12:
		if L > 16:
			ft = 1.8
			w_rep = 0.0
		else:
			r = a
			if r < 1:
				r = 1
			ft = 2.95 - min(1.1, max(0, num_items(ITEM_FERTILIZER) - 24) / (r * 4.0))
	elif n == 8:
		ft = 1.8
		if L == 16:
			ft = (2.2, 1.6)[num_unlocked(UNLOCK_PUMPKINS) >= 4]
	else:
		ft = 2.0
	tf = t0 + ft
	w_lt16 = n < 16
	a_pos = a > 0
	pk_hi = p0 + n * n * seed
	if not first:
		if d_at:
			nt = []
			for item in todo:
				move(d_at)
				a0, c0, d_at = item
				if can_harvest():
					continue
				e = get_entity_type()
				if e == ENTITY_PUMPKIN:
					nt.append(item)
				elif pk_replant(e, nt, item, a_pos, p0, pk_hi, w_rep, w_lt16, wwg, False) < 0:
					return -1
			todo = nt
	lt = len(todo)
	while lt > 1:
		if lt <= 3:
			if get_time() >= tf:
				break
		nt = []
		for item in todo:
			at, tc, d_at = item
			for d in gxy[tc - ax]:
				move(d)
			ax = tc
			if can_harvest():
				continue
			e = get_entity_type()
			if e == ENTITY_PUMPKIN:
				nt.append(item)
			elif pk_replant(e, nt, item, a_pos, p0, pk_hi, w_rep, w_lt16, wwg, False) < 0:
				return -1
		todo = nt
		lt = len(todo)
	if n >= 16 and lt > 1 and len(gxy[todo[-1][1] - ax]) < len(gxy[todo[0][1] - ax]):
		todo = todo[::-1]
	while lt > 1:
		nt = []
		for item in todo:
			at, tc, d_at = item
			for d in gxy[tc - ax]:
				move(d)
			ax = tc
			while True:
				if can_harvest():
					break
				e = get_entity_type()
				if e == ENTITY_PUMPKIN:
					if num_items(ITEM_FERTILIZER):
						if get_water() < 0.225:
							if num_items(ITEM_WATER) >= wwg:
								use_item(ITEM_WATER)
						use_item(ITEM_FERTILIZER)
						continue
					nt.append(item)
					break
				rc = pk_replant(e, nt, item, a_pos, p0, pk_hi, w_rep, w_lt16, wwg, True)
				if rc == 2:
					continue
				if rc < 0:
					return -1
				break
		todo = nt
		lt = len(todo)
	if lt == 1:
		at, tc, d_at = todo[0]
		for d in gxy[tc - ax]:
			move(d)
		while True:
			if can_harvest():
				return at
			e = get_entity_type()
			if e == ENTITY_PUMPKIN:
				if get_time() >= tf:
					if num_items(ITEM_FERTILIZER):
						use_item(ITEM_FERTILIZER)
			else:
				rc = pk_replant(e, None, None, a_pos, p0, pk_hi, w_rep, w_lt16, wwg, get_time() >= tf)
				if rc < 0:
					return -1
				if rc == 0:
					return at
	return at
def pumpkin_round(goal):
	global PUMPKIN_TO_CACTUS_ARGS
	global PUMPKIN_TO_CACTUS_12X12_ARGS
	global LAST_CACTUS_12X12_TIME
	global LAST_CACTUS_16X16_TIME
	# every drone returns once its columns have grown, so the field is one pumpkin by then
	mz_hclr()
	n = get_world_size()
	d = min(max_drones(), n * n)
	if d == 2:
		pk_tab(0)
	elif d == 4:
		if n == 8:
			pk_tab(1)
		else:
			pk_tab(2)
	elif n == 16:
		pk_tab(1)
	else:
		pk_tab(3)
	r = 0
	if d >= 2 and n >= 6:
	 # several rounds with the same drones: drone 0 harvests once the field has merged and
	 # the others replant as soon as their cells are cut
		per = n * n * 6 * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_PUMPKINS)]
		pc = PUMPKIN_CARROT_MULTIPLIER
		if n >= 16:
			pc = 0.92
		elif n == 8:
			pc = 1.26
		elif n == 6:
			pc = 1.48
		r = (goal - num_items(ITEM_PUMPKIN) + per - 1) // per
		rc = (num_items(ITEM_CARROT) + PUMPKIN_EXTRA_CARROT_CREDIT) // (n * n * get_cost(ENTITY_PUMPKIN)[ITEM_CARROT] * pc)
		if rc < r:
			r = rc
			PUMPKIN_TO_CACTUS_ARGS = None
			PUMPKIN_TO_CACTUS_12X12_ARGS = None
	if r < 2:
		PUMPKIN_TO_CACTUS_ARGS = None
		PUMPKIN_TO_CACTUS_12X12_ARGS = None
		r = 0
	if PUMPKIN_TO_CACTUS_12X12_ARGS != None:
		b3_init()
		_hs = (spawn_drone(pk_job, 1, 4, r), spawn_drone(pk_job, 2, 4, r), spawn_drone(pk_job, 3, 4, r))
		pk_job(0, 4, r)
		if PUMPKIN_TO_CACTUS_12X12_ARGS == 2:
			if get_entity_type() != ENTITY_CACTUS:
				go_n(0, 0, 12)
			harvest()
			LAST_CACTUS_12X12_TIME = get_time()
			if _hs[0] and _hs[1] and _hs[2] and (num_items(ITEM_CACTUS) >= 72000 or num_unlocked(Unlocks.Mazes) >= 3) and num_items(ITEM_CARROT) >= 140 and num_items(ITEM_POWER) < 480:
				global SUNFLOWER_CHAIN_MIXED_GOAL
				SUNFLOWER_CHAIN_MIXED_GOAL = (sun_plant2(0, 4, [3, 3.0, 0, 0.0, 0], 0), _hs[0], _hs[1], _hs[2])
				return
		for _hx in _hs:
			if _hx:
				wait_for(_hx)
		if PUMPKIN_TO_CACTUS_12X12_ARGS == 2:
			return
	else:
		fan(pk_job, 0, d, d, r)
	if PUMPKIN_TO_CACTUS_12X12_ARGS == 0 or PUMPKIN_TO_CACTUS_ARGS == 0:
		if get_entity_type() != ENTITY_CACTUS:
			go_n(0, 0, n)
		harvest()
		if PUMPKIN_TO_CACTUS_12X12_ARGS == 0:
			LAST_CACTUS_12X12_TIME = get_time()
		else:
			LAST_CACTUS_16X16_TIME = get_time()
	elif get_entity_type() == ENTITY_PUMPKIN:
		p0 = num_items(ITEM_PUMPKIN)
		harvest()
		if n == 16 and num_items(ITEM_PUMPKIN) - p0 >= 10000:
			LAST_CACTUS_16X16_TIME = get_time()
		elif n == 12 and num_items(ITEM_PUMPKIN) - p0 >= 5000:
			LAST_CACTUS_12X12_TIME = get_time()
def bd_cells_n():
	if get_world_size() == 12 and drones() == 4:
		return CACTUS_12X12_TILE_COUNT
	return 195
def b3_mk_fj(tile_count, encoded_layout, world_size):
	fj_cols = []
	pos = 0
	for tbl in (HEX_CHAR_TO_INT, HEX_CHAR_TO_INT, DIR_CHAR_TO_DIRECTION, DIR_CHAR_TO_DIRECTION, HEX_CHAR_TO_INT, HEX_CHAR_TO_INT, HEX_CHAR_TO_INT, DIR_CHAR_TO_DIRECTION, DIR_CHAR_TO_DIRECTION, HEX_CHAR_TO_INT):
		col = []
		for ch in encoded_layout[pos:pos + tile_count]:
			col.append(tbl[ch])
		fj_cols.append(col)
		pos += tile_count
	tile_coords = []
	offset_external_flags = pos + tile_count + tile_count
	for ci in range(pos, offset_external_flags, 2):
		tile_coords.append((HEX_CHAR_TO_INT[encoded_layout[ci]] - 4, HEX_CHAR_TO_INT[encoded_layout[ci + 1]] - 4))
	has_external_neighbor = None
	if len(encoded_layout) > offset_external_flags:
		has_external_neighbor = []
		for ch in encoded_layout[offset_external_flags:]:
			has_external_neighbor.append(ch == '1')
	xs = FAST_MOVE_X_STEPS[world_size]
	ys = FAST_MOVE_Y_STEPS[world_size]
	step_distances = []
	step_paths = []
	for fx, fy in tile_coords:
		dr = []
		pr = []
		for tx, ty in tile_coords:
			ms = xs[tx - fx] + ys[ty - fy]
			dr.append(len(ms))
			pr.append(ms)
		step_distances.append(dr)
		step_paths.append(pr)
	fj_cols += step_distances, has_external_neighbor, step_paths
	return fj_cols
def b3_d12(i, cl0):
	_k = 40 + i
	if _k in MIXED_GRID_ROUTE_CACHE:
		return MIXED_GRID_ROUTE_CACHE[_k]
	wf, _f0 = (((1, 0), (5, '6234812348SWSSSWWSSS211115012350127EEENNEEENE11112665646454410001')), ((3, 2), None), ((1, 4), (8, '4c35567e4345567eSSSWSSSSSWWWSSSS122111118a9204569ba1235dNNNNNNNNEEEEEENE22222212486657564746454411100001')), ((9, 4), (8, '125b76de924c37ebSSSSSSSSWSWWWWWW21222222801a225480142255NNNNENNNNNNEENNE11121112686766465665645510010011')))[i]
	f0 = None
	if _f0:
		f0 = b3_mk_fj(_f0[0], _f0[1], 12)
	_r = f0, wf
	MIXED_GRID_ROUTE_CACHE[_k] = _r
	return _r
def b3_r0_16(i, d, a):
	n, g, bw = ((16, 4, 4), (12, 2, 6))[a == 12]
	bx, by = i % g * bw, i // g * bw
	for dy in range(bw):
		y = by + dy
		for dx in range(bw):
			go_n(bx + (bw - 1 - dx, dx)[dy % 2 == 0], y, n)
			if get_entity_type() != None:
				if can_harvest():
					harvest()
				else:
					till()
			if get_ground_type() != GROUND_SOIL:
				till()
def mz_step_tgt(cur, c, home, t, adj_k, dirs, rdirs, known, paths, race_lim, g_now, n):
	if adj_k >= 0:
		move(dirs[adj_k])
		adj = MAZE_OPEN_NEIGHBORS
		if c not in known:
			known[c] = known[cur] + 1
			MAZE_PARENT_DIR[c] = rdirs[adj_k], dirs[adj_k], cur
		if cur in adj and c not in adj[cur]:
			adj[cur].append(c)
			if c in adj:
				adj[c].append(cur)
			else:
				adj[c] = [cur]
			if cur in paths and c not in paths:
				pc0, rc0, lc0, fpc0 = paths[cur]
				if lc0 < race_lim:
					_d1 = dirs[adj_k]
					paths[c] = pc0 + [_d1], (rdirs[adj_k], cur, rc0), lc0 + 1, fpc0 or _d1
		return c, cur, False, None
	if cur == home and c in paths:
		gms = False
		t1 = {t: 1}
		pc1, rc1, lc1, _f = paths[c]
		for d in pc1:
			if gms:
				if num_items(ITEM_GOLD) != g_now:
					return get_pos_x() + get_pos_y() * n, cur, True, measure()
				t2 = measure()
				if t2 not in t1:
					return get_pos_x() + get_pos_y() * n, cur, True, t2
			move(d)
			gms = True
		return c, cur, False, None
	mz_walk(cur, c, 9999)
	return c, cur, False, None
def b3_fj16(dh0, dl0, dh1, dl1, d_hi, d_lo, d_bk, d1, d2, par, can_wat):
	gt = b3_rl1_cross(dh0, dl0, dh1, dl1)
	gt = b3_s3(False, gt, d_hi, d_lo, d_bk, d_lo, d_hi)
	plant(ENTITY_CACTUS)
	w = get_water()
	if w < 0.42:
		if can_wat:
			st_w = num_items(ITEM_WATER)
			if w < 0.24 and st_w >= 18:
				use_item(ITEM_WATER, 3)
				w = get_water()
			elif w < 0.36 and st_w >= 12:
				use_item(ITEM_WATER, 2)
				w = get_water()
			elif st_w >= 4:
				use_item(ITEM_WATER)
				w = get_water()
			elif w < 0.22 and st_w >= 1:
				use_item(ITEM_WATER)
				w = get_water()
	gt = b3_gt1(w, gt)
	if par == 1:
		b3_fm_nn(True, True, False, True)
		s, e = b3_srt3_wn(d1, d2)
		w = measure(West)
		nn = measure(North)
	elif par == 2:
		b3_fm3()
		s, e = b3_srt3_wn(d1, d2)
		w = measure(West)
		nn = measure(North)
	else:
		b3_fm_nn(False, True, True, True)
		w, nn = b3_srt3_wn(d1, d2, True)
		s = measure(South)
		e = measure(East)
	h = measure()
	while max(w, s) > h or min(e, nn) < h:
		b3_f2w(West, South, East, North, h, w, s, e, nn)
		h = measure()
		w = measure(West)
		s = measure(South)
		e = measure(East)
		nn = measure(North)
	return gt
def b3_gt1(water_level, latest_ready_time):
	return max(latest_ready_time, get_time() + 0.2631578947368421 / (0.2631578947368421 + water_level))
def b3_gt(water_level, min_water_level, latest_ready_time):
	return max(latest_ready_time, get_time() + 0.2631578947368421 / (0.2631578947368421 + min(water_level, min_water_level)))
def b3_pk_gt(tx, ty, x0, y0):
	go_n(tx, ty, 16)
	if get_water() < 0.35 and num_items(ITEM_WATER) >= 1:
		use_item(ITEM_WATER)
	go_n(x0, y0, 16)
def b3_pk_wm(tx, ty, x0, y0):
	go_n(tx, ty, 16)
	b3_w34(0.38, 0.38, 6, 1)
	go_n(x0, y0, 16)
def b3_pk_mv(r, d_e, d_w, d_n, d_s):
	if r == 1 or r == 11:
		b3_w14(d_s, d_n)
	elif r == 5 or r == 19:
		b3_w14(d_e, d_w)
	elif r == 8:
		move(d_e)
		move(d_s)
		b3_w14(d_e, d_w)
		move(d_w)
		move(d_n)
def b3_pk(v0, v1, v2, v3, v4, v5, v6, v7, vlo, vhi):
	cur = 0
	first0 = True
	while True:
		if cur >= 3:
			if cur == 3:
				v3, v2, v4, v5 = b3_1l2u_hi(North, South, West, v3, v2, v4, v5)
				if v1 > v2:
					move(North)
					cur = 2
				elif v5 > v6 or v5 > v7:
					move(West)
					cur = 5
				elif v4 > v6:
					move(South)
					move(West)
					cur = 6
				elif v0 > v1:
					b3_mv2(North)
					cur = 1
				elif vlo > v0 or v0 > vhi:
					b3_mv3(North)
					cur = 0
				else:
					return
			elif cur == 5:
				v5, v3, v6, v7 = b3_1l2u_hi(East, South, West, v5, v3, v6, v7)
				if v2 > v3 or v3 > v4:
					move(East)
					cur = 3
				elif v4 > v6:
					move(South)
					cur = 6
				elif v1 > v2:
					move(East)
					move(North)
					cur = 2
				elif v0 > v1:
					move(East)
					b3_mv2(North)
					cur = 1
				elif vlo > v0 or v0 > vhi:
					move(East)
					b3_mv3(North)
					cur = 0
				else:
					return
			else:
				if v4 > v6 and v4 >= v5:
					swap(East)
					t = v6
					v6 = v4
					v4 = t
				elif v5 > v6:
					swap(North)
					t = v6
					v6 = v5
					v5 = t
				if v3 > v5 or v5 > v7:
					move(North)
					cur = 5
				elif v2 > v3 or v3 > v4:
					move(North)
					move(East)
					cur = 3
				elif v1 > v2:
					move(East)
					b3_mv2(North)
					cur = 2
				elif v0 > v1:
					move(East)
					b3_mv3(North)
					cur = 1
				elif vlo > v0 or v0 > vhi:
					move(East)
					b3_mv4(North)
					cur = 0
				else:
					return

		elif cur == 2:
			v2, v1, v3 = b3_w75(North, South, v2, v1, v3)
			if v0 > v1:
				move(North)
				cur = 1
			elif v3 > v4 or v3 > v5:
				move(South)
				cur = 3
			elif vlo > v0 or v0 > vhi:
				b3_mv2(North)
				cur = 0
			elif v5 > v6 or v5 > v7:
				move(South)
				move(West)
				cur = 5
			elif v4 > v6:
				b3_mv2(South)
				move(West)
				cur = 6
			else:
				return

		elif cur == 1:
			v1, v0, v2 = b3_w75(North, South, v1, v0, v2)
			if vlo > v0 or v0 > vhi:
				move(North)
				cur = 0
			elif v2 > v3:
				move(South)
				cur = 2
			elif v3 > v4 or v3 > v5:
				b3_mv2(South)
				cur = 3
			elif v5 > v6 or v5 > v7:
				b3_mv2(South)
				move(West)
				cur = 5
			elif v4 > v6:
				b3_mv3(South)
				move(West)
				cur = 6
			else:
				return

		else:
			if first0:
				first0 = False
			else:
				vlo = 9 - measure(North)
				vhi = 9 - measure(West)
			v0, vlo, v1, vhi = b3_1l2u_hi(North, South, West, v0, vlo, v1, vhi)
			v0 = 9 - measure()
			vlo = 9 - measure(North)
			v1 = 9 - measure(South)
			vhi = 9 - measure(West)
			if vlo > v0 or v0 > v1 or v0 > vhi:
				continue
			if v1 > v2:
				move(South)
				cur = 1
			elif v2 > v3:
				b3_mv2(South)
				cur = 2
			elif v3 > v4 or v3 > v5:
				b3_mv3(South)
				cur = 3
			elif v5 > v6 or v5 > v7:
				b3_mv3(South)
				move(West)
				cur = 5
			elif v4 > v6:
				b3_mv4(South)
				move(West)
				cur = 6
			else:
				return
def b3_pk_f5(dir_toward_larger, dir_toward_smaller, step_back_dir):
	plant(ENTITY_CACTUS)
	cactus_size = measure()
	has_pending_mid = False
	if cactus_size >= 6:
		swap(dir_toward_larger)
		plant(ENTITY_CACTUS)
		move(dir_toward_smaller)
		plant(ENTITY_CACTUS)
		move(dir_toward_larger)
	elif cactus_size <= 3:
		swap(dir_toward_smaller)
		plant(ENTITY_CACTUS)
		move(dir_toward_larger)
		plant(ENTITY_CACTUS)
		move(dir_toward_smaller)
	else:
		move(dir_toward_smaller)
		plant(ENTITY_CACTUS)
		move(dir_toward_larger)
		has_pending_mid = True
	plant(ENTITY_CACTUS)
	cactus_size = measure()
	already_placed_pair = False
	if has_pending_mid:
		if cactus_size <= 3:
			swap(dir_toward_smaller)
			plant(ENTITY_CACTUS)
			swap(step_back_dir)
			plant(ENTITY_CACTUS)
			swap(dir_toward_larger)
			plant(ENTITY_CACTUS)
			already_placed_pair = True
		else:
			swap(step_back_dir)
			plant(ENTITY_CACTUS)
			cactus_size = measure()
	if not already_placed_pair:
		if cactus_size >= 5:
			swap(dir_toward_larger)
			plant(ENTITY_CACTUS)
			swap(dir_toward_smaller)
			plant(ENTITY_CACTUS)
		else:
			swap(dir_toward_smaller)
			plant(ENTITY_CACTUS)
			swap(dir_toward_larger)
			plant(ENTITY_CACTUS)
def b3_f3_u2(t2, go_after, x0, y0):
	while get_time() < t2:
		continue
	c_pre = num_items(ITEM_CACTUS)
	use_item(ITEM_WEIRD_SUBSTANCE, 2)
	if go_after:
		go_n(x0, y0, 16)
	return c_pre
def b3_pk_f3(r, rm1, gt, w0_r, wf_sh, rl, need_go, x0, y0):
	if r < rm1:
		go_after = need_go
		if need_go:
			if gt - get_time() >= 0.035:
				go_n(x0, y0, 16)
				go_after = False
		ws_now = num_items(ITEM_WEIRD_SUBSTANCE)
		if ws_now < 95000:
			dw = w0_r - ws_now
			if dw >= 26:
				if get_time() > gt - 0.004:
					if dw >= 28 or ws_now < 78000 and (dw >= 27 or ws_now < 2000 * r + 10000):
						return b3_f3_u2(gt + 0.024, go_after, x0, y0)
			if ws_now < 78000:
				if r < 10:
					if not rl and not wf_sh:
						return b3_f3_u2(gt + 0.024, go_after, x0, y0)
				elif r >= 34 and ws_now < 73000:
					if not rl or r >= 37:
						return b3_f3_u2(gt + 0.024, go_after, x0, y0)
		t1 = gt - 0.018
		while get_time() < t1:
			continue
		use_item(ITEM_WEIRD_SUBSTANCE)
		t2 = gt + 0.024
		while get_time() < t2:
			continue
		c_pre = num_items(ITEM_CACTUS)
		use_item(ITEM_WEIRD_SUBSTANCE)
		if go_after:
			go_n(x0, y0, 16)
		return c_pre
	t3 = gt + 0.028
	while get_time() < t3:
		continue
	return 0
def b3_f2w(d_l1, d_l2, d_u1, d_u2, c, l1, l2, u1, u2):
	if l1 > l2:
		if l1 > c:
			swap(d_l1)
			t = c
			c = l1
			l1 = t
	elif l2 > c:
		swap(d_l2)
		t = c
		c = l2
		l2 = t
	if u1 < u2:
		if u1 < c:
			swap(d_u1)
			t = c
			c = u1
			u1 = t
			if l1 > l2:
				if l1 > c:
					swap(d_l1)
					t = c
					c = l1
					l1 = t
					if u2 < c:
						swap(d_u2)
						t = c
						c = u2
						u2 = t
						if l2 > c:
							swap(d_l2)
							t = c
							c = l2
							l2 = t
			elif l2 > c:
				swap(d_l2)
				t = c
				c = l2
				l2 = t
				if u2 < c:
					swap(d_u2)
					t = c
					c = u2
					u2 = t
					if l1 > c:
						swap(d_l1)
						t = c
						c = l1
						l1 = t
	elif u2 < c:
		swap(d_u2)
		t = c
		c = u2
		u2 = t
		if l1 > l2:
			if l1 > c:
				swap(d_l1)
				t = c
				c = l1
				l1 = t
				if u1 < c:
					swap(d_u1)
					t = c
					c = u1
					u1 = t
					if l2 > c:
						swap(d_l2)
						t = c
						c = l2
						l2 = t
		elif l2 > c:
			swap(d_l2)
			t = c
			c = l2
			l2 = t
			if u1 < c:
				swap(d_u1)
				t = c
				c = u1
				u1 = t
				if l1 > c:
					swap(d_l1)
					t = c
					c = l1
					l1 = t
	return c, l1, l2, u1, u2
def b3_pk_f2(d_e, d_w, d_n, d_s, rev, v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11):
	cur = 3
	while True:
		if cur >= 5:
			if cur == 6:
				v6, v5, v2, v7, v10 = b3_f2w(d_w, d_s, d_e, d_n, v6, v5, v2, v7, v10)
				if v1 > v5 or v5 > v9:
					move(d_w)
					cur = 5
				elif v1 > v2 or v2 > v3:
					move(d_s)
					cur = 2
				elif v8 > v9 or v9 > v10 or v9 > v11:
					move(d_w)
					move(d_n)
					cur = 9
				elif v3 > v4 or v3 > v7:
					move(d_e)
					move(d_s)
					cur = 3
				elif v0 > v1:
					move(d_w)
					move(d_s)
					cur = 1
				else:
					return
			elif cur == 5:
				v5, v1, v6, v9 = b3_1l2u_hi(d_s, d_e, d_n, v5, v1, v6, v9)
				if v2 > v6 or v6 > v7 or v6 > v10:
					move(d_e)
					cur = 6
				elif v8 > v9 or v9 > v10 or v9 > v11:
					move(d_n)
					cur = 9
				elif v0 > v1 or v1 > v2:
					move(d_s)
					cur = 1
				elif v2 > v3:
					move(d_e)
					move(d_s)
					cur = 2
				elif v3 > v4 or v3 > v7:
					b3_mv2(d_e)
					move(d_s)
					cur = 3
				else:
					return
			else:
				v8 = measure(d_w)
				v11 = measure(d_n)
				if rev:
					v8 = 9 - v8
					v11 = 9 - v11
				v9, v8, v5, v10, v11 = b3_f2w(d_w, d_s, d_e, d_n, v9, v8, v5, v10, v11)
				v9 = measure()
				v8 = measure(d_w)
				v5 = measure(d_s)
				v10 = measure(d_e)
				v11 = measure(d_n)
				if rev:
					v9 = 9 - v9
					v8 = 9 - v8
					v5 = 9 - v5
					v10 = 9 - v10
					v11 = 9 - v11
				if max(v8, v5) > v9 or min(v10, v11) < v9:
					continue
				if v1 > v5 or v5 > v6:
					move(d_s)
					cur = 5
				elif v2 > v6 or v6 > v7 or v6 > v10:
					move(d_e)
					move(d_s)
					cur = 6
				elif v0 > v1 or v1 > v2:
					b3_mv2(d_s)
					cur = 1
				elif v2 > v3:
					move(d_e)
					b3_mv2(d_s)
					cur = 2
				elif v3 > v4 or v3 > v7:
					b3_mv2(d_e)
					b3_mv2(d_s)
					cur = 3
				else:
					return

		elif cur == 2:
			v2, v1, v3, v6 = b3_1l2u_hi(d_w, d_e, d_n, v2, v1, v3, v6)
			if v5 > v6 or v6 > v7 or v6 > v10:
				move(d_n)
				cur = 6
			elif v0 > v1 or v1 > v5:
				move(d_w)
				cur = 1
			elif v3 > v4 or v3 > v7:
				move(d_e)
				cur = 3
			elif v5 > v9:
				move(d_w)
				move(d_n)
				cur = 5
			elif v8 > v9 or v9 > v10 or v9 > v11:
				move(d_w)
				b3_mv2(d_n)
				cur = 9
			else:
				return

		elif cur == 3:
			v3, v2, v4, v7 = b3_1l2u_hi(d_w, d_e, d_n, v3, v2, v4, v7)
			if v1 > v2 or v2 > v6:
				move(d_w)
				cur = 2
			elif v5 > v6 or v6 > v7 or v6 > v10:
				move(d_w)
				move(d_n)
				cur = 6
			elif v0 > v1 or v1 > v5:
				b3_mv2(d_w)
				cur = 1
			elif v5 > v9:
				b3_mv2(d_w)
				move(d_n)
				cur = 5
			elif v8 > v9 or v9 > v10 or v9 > v11:
				b3_mv2(d_w)
				b3_mv2(d_n)
				cur = 9
			else:
				return

		else:
			v1, v0, v2, v5 = b3_1l2u_hi(d_w, d_e, d_n, v1, v0, v2, v5)
			if v2 > v3 or v2 > v6:
				move(d_e)
				cur = 2
			elif v5 > v6 or v5 > v9:
				move(d_n)
				cur = 5
			elif v6 > v7 or v6 > v10:
				move(d_e)
				move(d_n)
				cur = 6
			elif v8 > v9 or v9 > v10 or v9 > v11:
				b3_mv2(d_n)
				cur = 9
			elif v3 > v4 or v3 > v7:
				b3_mv2(d_e)
				cur = 3
			else:
				return
def b3_srt():
	pass
def b3_fm2():
	center_size = measure()
	west_size = measure(West)
	while west_size == None:
		west_size = measure(West)
	south_size = measure(South)
	while south_size == None:
		south_size = measure(South)
	east_size = measure(East)
	while east_size == None:
		east_size = measure(East)
	north_size = measure(North)
	while north_size == None:
		north_size = measure(North)
	b3_f2w(West, South, East, North, center_size, west_size, south_size, east_size, north_size)
def b3_fm3():
	w = measure(West)
	while w == None:
		w = measure(West)
	s = measure(South)
	while s == None:
		s = measure(South)
	e = measure(East)
	while e == None:
		e = measure(East)
	n = measure(North)
	while n == None:
		n = measure(North)
	c = measure()
	while max(w, s) > c or min(e, n) < c:
		b3_f2w(West, South, East, North, c, w, s, e, n)
		c = measure()
		w = measure(West)
		s = measure(South)
		e = measure(East)
		n = measure(North)
def _free_slot_22(c, t, nt, g_now, per, cost, gs_lim, last, n, n1, dmv, tm, own_t, pend_wk):
	if not nt or g_now >= gs_lim:
		return c, g_now, last, None
	cx, cy = t
	nx, ny = nt
	nc = nx + ny * n
	df = nc - c
	if df not in dmv:
		return c, g_now, last, None
	if df == 1 and cx == n1 or df == -1 and cx == 0:
		return c, g_now, last, None
	d = dmv[df]
	if not can_move(d):
		return c, g_now, last, None
	g0 = num_items(ITEM_GOLD)
	move(d)
	adj = MAZE_OPEN_NEIGHBORS
	if nc not in adj[c]:
		adj[c].append(nc)
		adj[nc].append(c)
		pend_wk.append(c)
	k_i, off_d, rev_d = tm[d]
	if num_items(ITEM_GOLD) == g0 and can_harvest() and use_item(ITEM_WEIRD_SUBSTANCE, cost):
		g_now += per
		last = -1
		nt2 = measure()
		if nt2 in own_t:
			return nc, g_now, last, nt2
		if nt2 == None:
			return nc, g_now, last, None
	move(rev_d)
	nt2 = measure()
	if nt2 in own_t:
		return c, g_now, last, nt2
	return c, g_now, last, None
def b3_fm_nn(hw, hs, he, hn):
	w = -1
	if hw:
		w = measure(West)
		while w == None:
			w = measure(West)
	s = -1
	if hs:
		s = measure(South)
		while s == None:
			s = measure(South)
	e = 10
	if he:
		e = measure(East)
		while e == None:
			e = measure(East)
	n = 10
	if hn:
		n = measure(North)
		while n == None:
			n = measure(North)
	c = measure()
	while max(w, s) > c or min(e, n) < c:
		b3_f2w(West, South, East, North, c, w, s, e, n)
		c = measure()
		if hw:
			w = measure(West)
		if hs:
			s = measure(South)
		if he:
			e = measure(East)
		if hn:
			n = measure(North)
def b3_rm(d):
	v = measure(d)
	while v == None or v > 9:
		v = measure(d)
	return v
def b3_cj_fix_r0(k, L0, L1, LD0, LD1, NL, U0, U1, UD0, UD1, NU, m, V, wl):
	nl2 = NL[k] > 1
	jl0 = L0[k]
	dl0 = LD0[k]
	if nl2:
		jl1 = L1[k]
		dl1 = LD1[k]
	nu2 = NU[k] > 1
	ju0 = U0[k]
	du0 = UD0[k]
	if nu2:
		ju1 = U1[k]
		du1 = UD1[k]
	h = measure()
	while True:
		z0 = b3_rm(dl0)
		V[jl0] = z0
		z1 = -1
		if nl2:
			z1 = b3_rm(dl1)
			V[jl1] = z1
		if z0 >= z1:
			if z0 > h:
				swap(dl0)
				V[jl0] = h
				h = z0
				if jl0 < m:
					wl[jl0] = True
				continue
		elif z1 > h:
			swap(dl1)
			V[jl1] = h
			h = z1
			if jl1 < m:
				wl[jl1] = True
			continue
		v0 = b3_rm(du0)
		V[ju0] = v0
		v1 = 10
		if nu2:
			v1 = b3_rm(du1)
			V[ju1] = v1
		if v0 <= v1:
			if v0 < h:
				swap(du0)
				V[ju0] = h
				h = v0
				if ju0 < m:
					wl[ju0] = True
				continue
		elif v1 < h:
			swap(du1)
			V[ju1] = h
			h = v1
			if ju1 < m:
				wl[ju1] = True
			continue
		break
	V[k] = h
def b3_1l2u_hi(dl, du1, du2, c, l, u1, u2):
	if l > c:
		swap(dl)
		t = c
		c = l
		l = t
	if u1 <= u2:
		if u1 < c:
			swap(du1)
			t = c
			c = u1
			u1 = t
			if l > c:
				swap(dl)
				t = c
				c = l
				l = t
				if u2 < c:
					swap(du2)
					t = c
					c = u2
					u2 = t
	elif u2 < c:
		swap(du2)
		t = c
		c = u2
		u2 = t
		if l > c:
			swap(dl)
			t = c
			c = l
			l = t
			if u1 < c:
				swap(du1)
				t = c
				c = u1
				u1 = t
	return c, l, u1, u2
def b3_jcr_j5(d_hi, d_in, va, vb, vc, vd, ve, vf, zdx):
	if ve < vf:
		b3_mv2(d_hi)
		return 2
	if not vb >= ve <= vd:
		b3_mv3(d_hi)
		return 0
	if not vc >= vd <= zdx:
		b3_mv3(d_hi)
		move(d_in)
		return 3
	if not va >= vb <= vc:
		b3_mv4(d_hi)
		return 4
	return -1
def b3_mv2(d):
	move(d)
	move(d)
def b3_mv3(d):
	move(d)
	move(d)
	move(d)
def b3_mv4(d):
	move(d)
	move(d)
	move(d)
	move(d)
def b3_jc_rep(d_hi, d_lo, d_in, d_out, va, vb, vc, vd, ve, vf, vg, vh, zdx, v6, v7, neg):
	if not vh <= vg <= vf:
		move(d_hi)
		cur = 1
	else:
		cur = b3_jcr_j5(d_hi, d_in, va, vb, vc, vd, ve, vf, zdx)
		if cur < 0:
			return
	while True:
		if cur <= 1:
			if cur:
				vg, vh, vf = b3_w75(d_lo, d_hi, vg, vh, vf)
				if v7 > vh:
					move(d_lo)
					cur = 5
				elif ve < vf:
					move(d_hi)
					cur = 2
				elif not vb >= ve <= vd:
					b3_mv2(d_hi)
					cur = 0
				elif not vc >= vd <= zdx:
					b3_mv2(d_hi)
					move(d_in)
					cur = 3
				elif not va >= vb <= vc:
					b3_mv3(d_hi)
					cur = 4
				else:
					return
			else:
				ve, vf, vb, vd = b3_1l2u_hi(d_lo, d_hi, d_in, ve, vf, vb, vd)
				if vg > vf:
					move(d_lo)
					cur = 2
				elif not vc >= vd <= zdx:
					move(d_in)
					cur = 3
				elif not va >= vb <= vc:
					move(d_hi)
					cur = 4
				elif vh > vg:
					b3_mv2(d_lo)
					cur = 1
				else:
					return
		elif cur <= 3:
			if cur == 2:
				vf, vg, ve = b3_w75(d_lo, d_hi, vf, vg, ve)
				if vh > vg:
					move(d_lo)
					cur = 1
				elif not vb >= ve <= vd:
					move(d_hi)
					cur = 0
				elif not vc >= vd <= zdx:
					move(d_hi)
					move(d_in)
					cur = 3
				elif not va >= vb <= vc:
					b3_mv2(d_hi)
					cur = 4
				else:
					return
			else:
				while True:
					if ve > vd:
						swap(d_out)
						tmp = vd
						vd = ve
						ve = tmp
					vc = measure(d_hi)
					zdx = measure(d_in)
					if neg:
						vc = -vc
						zdx = -zdx
					if vc <= zdx:
						if vc < vd:
							swap(d_hi)
							tmp = vd
							vd = vc
							vc = tmp
							continue
					elif zdx < vd:
						swap(d_in)
						vd = measure()
						if neg:
							vd = -vd
						continue
					break
				if not vf <= ve <= vb:
					move(d_out)
					cur = 0
				elif vg > vf:
					move(d_out)
					move(d_lo)
					cur = 2
				elif not va >= vb <= vc:
					move(d_out)
					move(d_hi)
					cur = 4
				elif vh > vg:
					move(d_out)
					b3_mv2(d_lo)
					cur = 1
				else:
					return
		elif cur == 4:
			vb, ve, va, vc = b3_1l2u_hi(d_lo, d_hi, d_in, vb, ve, va, vc)
			if not vf <= ve <= vd:
				move(d_lo)
				cur = 0
			elif vg > vf:
				b3_mv2(d_lo)
				cur = 2
			elif not vc >= vd <= zdx:
				move(d_lo)
				move(d_in)
				cur = 3
			elif vh > vg:
				b3_mv3(d_lo)
				cur = 1
			else:
				return
		else:
			v7 = measure(d_lo)
			v6 = measure(d_in)
			if neg:
				v7 = -v7
				v6 = -v6
			while True:
				if v7 > vh:
					swap(d_lo)
					vh = measure()
					if neg:
						vh = -vh
				elif vg <= v6:
					if vg < vh:
						swap(d_hi)
						tmp = vh
						vh = vg
						vg = tmp
					else:
						break
				elif v6 < vh:
					swap(d_in)
					vh = measure()
					if neg:
						vh = -vh
				else:
					break
				v7 = measure(d_lo)
				v6 = measure(d_in)
				if neg:
					v7 = -v7
					v6 = -v6
			if vf < vg:
				move(d_hi)
				cur = 1
			else:
				cur = b3_jcr_j5(d_hi, d_in, va, vb, vc, vd, ve, vf, zdx)
				if cur < 0:
					return
def b3_jw1(can_wat, gt, thr, cap, cap_v, low_thr):
	w = get_water()
	if w < thr:
		if can_wat:
			if num_items(ITEM_WATER) >= 14:
				use_item(ITEM_WATER, 2)
				w = get_water()
			elif w < low_thr and num_items(ITEM_WATER) >= 3:
				use_item(ITEM_WATER)
				w = get_water()
	if w > cap:
		return max(gt, get_time() + cap_v)
	return max(gt, get_time() + 0.2631578947368421 / (0.2631578947368421 + w))
def _free_slot_19(mwake, mw_dirty, own_t, race_p):
	if not mwake:
		mwake = {None: 1}
		for _w in own_t:
			mwake[_w] = 1
		for _w in race_p:
			mwake[_w] = 1
		return mwake, False
	if mw_dirty:
		for _w in race_p:
			mwake[_w] = 1
		return mwake, False
	return mwake, mw_dirty
def _free_slot_20(cur, c, home, prev_cur, adj_k, rdirs, paths, nt, own_t, own_s, prb, tm, n, n1, nn_n, race, d2mv, fast_p, race_p, pend_wk, med_st, can_med):
	if adj_k >= 0 and c not in paths:
		move(rdirs[adj_k])
		return prev_cur, med_st, None, False
	if c in paths:
		p0, wh_r, l0, _f = paths[c]
		x, wk, brk, ow2 = mz_wh_prb(c, wh_r, nt, own_s, prb, tm, n, n1, nn_n)
		pt = ow2
		rd = False
		if wk:
			med_st, pr, rd = _free_slot_14(wk, brk, paths, race, own_t, d2mv, fast_p, race_p, pend_wk, med_st, can_med)
			if pr:
				pt = pr
		return x, med_st, pt, rd
	mz_walk(cur, home, 9999)
	return home, med_st, None, False
def b3_jc_fast_hi(d_hi, d_lo, d_in, d_out, gt, can_wat, is_lo=False):
	s = 1
	t4 = 4
	t3 = 3
	t2 = 2
	if is_lo:
		d_hi, d_lo = d_lo, d_hi
		s = -1
		t4 = -5
		t3 = -6
		t2 = -7
	f_done = False
	g_done = False
	plant(ENTITY_CACTUS)
	v1 = s * measure()
	if v1 <= t4:
		ve = v1
		swap(d_out)
		plant(ENTITY_CACTUS)
		v1 = s * measure()
		if v1 > t4:
			zdx = v1
			swap(d_in)
			plant(ENTITY_CACTUS)
			vc = s * measure()
			swap(d_hi)
		else:
			vc = v1
			swap(d_hi)
			plant(ENTITY_CACTUS)
			zdx = s * measure()
			swap(d_in)
	else:
		zdx = v1
		swap(d_in)
		plant(ENTITY_CACTUS)
		v1 = s * measure()
		if v1 <= t4:
			ve = v1
			swap(d_out)
			plant(ENTITY_CACTUS)
			vc = s * measure()
			swap(d_hi)
		else:
			vc = v1
			swap(d_hi)
			plant(ENTITY_CACTUS)
			ve = s * measure()
			swap(d_out)
	gt = b3_gt1(get_water(), gt)
	plant(ENTITY_CACTUS)
	vd = s * measure()
	vd, ve, vc, zdx = b3_1l2u_hi(d_out, d_hi, d_in, vd, ve, vc, zdx)
	move(d_out)
	if ve <= t3:
		vf = ve
		swap(d_lo)
		f_done = True
		plant(ENTITY_CACTUS)
		ve = s * measure()
		gt = b3_gt1(get_water(), gt)
	move(d_hi)
	plant(ENTITY_CACTUS)
	va = s * measure()
	swap(d_hi)
	plant(ENTITY_CACTUS)
	vb = s * measure()
	vb, ve, va, vc = b3_1l2u_hi(d_lo, d_hi, d_in, vb, ve, va, vc)
	move(d_lo)
	if f_done:
		ve, vf, vb, vd = b3_1l2u_hi(d_lo, d_hi, d_in, ve, vf, vb, vd)
	move(d_lo)
	if not f_done:
		plant(ENTITY_CACTUS)
		vf = s * measure()
	if vf <= t2:
		vg = vf
		swap(d_lo)
		g_done = True
		plant(ENTITY_CACTUS)
		vf = s * measure()
	gt = b3_jw1(can_wat, gt, 0.12, 9.0, 0.0, 0.0)
	if vf > ve:
		swap(d_hi)
		ve, vf = vf, ve
	move(d_lo)
	if not g_done:
		plant(ENTITY_CACTUS)
		vg = s * measure()
	gt = b3_jw1(can_wat, gt, 0.26, 0.45, 0.36900369003690037, 0.0)
	if vg > vf:
		swap(d_hi)
		vf, vg = vg, vf
	move(d_lo)
	plant(ENTITY_CACTUS)
	vh = s * measure()
	gt = b3_jw1(can_wat, gt, 0.34, 0.40, 0.3968253968253968, 0.22)
	v7 = measure(d_lo)
	while v7 == None:
		v7 = measure(d_lo)
	v6 = measure(d_in)
	while v6 == None:
		v6 = measure(d_in)
	v7 *= s
	v6 *= s
	while True:
		if v7 > vh:
			swap(d_lo)
			vh = s * measure()
		elif vg <= v6:
			if vg < vh:
				swap(d_hi)
				vh, vg = vg, vh
			else:
				break
		elif v6 < vh:
			swap(d_in)
			vh = s * measure()
		else:
			break
		v7 = s * measure(d_lo)
		v6 = s * measure(d_in)
	b3_jc_rep(d_hi, d_lo, d_in, d_out, va, vb, vc, vd, ve, vf, vg, vh, zdx, v6, v7, is_lo)
	return gt
def _free_slot_17(pk, t):
	st0 = 3
	t1 = {t: 1}
	for d in pk:
		if st0:
			st0 -= 1
		else:
			st0 = 2
			loc_t2 = measure()
			if loc_t2 not in t1:
				return True, loc_t2
		move(d)
	return False, None
def b3_wg0(latest_ready_time):
	ready_time = get_time() + 0.2631578947368421 / (0.2631578947368421 + get_water())
	if ready_time > latest_ready_time:
		return ready_time
	return latest_ready_time
def b3_wgw(latest_ready_time, water_threshold):
	water_level = get_water()
	if water_level < water_threshold:
		if num_items(ITEM_WATER) >= 4:
			use_item(ITEM_WATER)
			water_level = get_water()
	ready_time = get_time() + 0.2631578947368421 / (0.2631578947368421 + water_level)
	if ready_time > latest_ready_time:
		return ready_time
	return latest_ready_time
def b3_s3_12(c, s, w, n):
	while True:
		if s > w:
			if s > c:
				swap(South)
				c, s = s, c
		elif w > c:
			swap(West)
			c, w = w, c
		if n < c:
			swap(North)
			c, n = n, c
			continue
		return c, s, w, n
def b3_p2_12(dir_toward_larger, dir_toward_smaller):
	plant(ENTITY_CACTUS)
	if measure() >= 5:
		swap(dir_toward_larger)
		plant(ENTITY_CACTUS)
		swap(dir_toward_smaller)
	else:
		swap(dir_toward_smaller)
		plant(ENTITY_CACTUS)
		swap(dir_toward_larger)
def b3_wl12_fn(m, fj, ks, V, wl, cur, use_ext):
	L0, L1, LD0, LD1, NL, U0, U1, UD0, UD1, NU, JLEN, EXT, JMOVD = fj
	wdir = False
	while True:
		best = -1
		bd = 999
		row_l = JLEN[cur]
		for k, l0k, l1k, u0k, u1k in ks:
			if wl[k]:
				dd = row_l[k]
				if dd < bd:
					if wdir:
						pn = k < cur
					else:
						pn = k > cur
					if pn:
						dd += 20
						if dd >= bd:
							continue
					h = V[k]
					if V[l0k] <= h <= V[u0k]:
						if V[l1k] <= h <= V[u1k]:
							wl[k] = False
							continue
					bd = dd
					best = k
		if best < 0:
			break
		if best > cur:
			wdir = True
		elif best < cur:
			wdir = False
		for md in JMOVD[cur][best]:
			move(md)
		cur = best
		wl[cur] = False
		do_ext = False
		if use_ext:
			if EXT[cur]:
				do_ext = True
		if do_ext:
			b3_cj_fix_r0(cur, L0, L1, LD0, LD1, NL, U0, U1, UD0, UD1, NU, m, V, wl)
		else:
			h = V[cur]
			lj0 = L0[cur]
			dl0 = LD0[cur]
			lj1 = L1[cur]
			dl1 = LD1[cur]
			uj0 = U0[cur]
			du0 = UD0[cur]
			uj1 = U1[cur]
			du1 = UD1[cur]
			while True:
				z0 = V[lj0]
				z1 = V[lj1]
				if z0 >= z1:
					if z0 > h:
						swap(dl0)
						V[lj0] = h
						h = z0
						if lj0 < m:
							wl[lj0] = True
				elif z1 > h:
					swap(dl1)
					V[lj1] = h
					h = z1
					if lj1 < m:
						wl[lj1] = True
				v0 = V[uj0]
				v1 = V[uj1]
				if v0 <= v1:
					if v0 < h:
						swap(du0)
						V[uj0] = h
						h = v0
						if uj0 < m:
							wl[uj0] = True
						continue
				elif v1 < h:
					swap(du1)
					V[uj1] = h
					h = v1
					if uj1 < m:
						wl[uj1] = True
					continue
				break
			V[cur] = h
def b3_w75(d_lo, d_hi, c, lo, hi):
	if lo > c:
		swap(d_lo)
		t = c
		c = lo
		lo = t
	if hi < c:
		swap(d_hi)
		t = c
		c = hi
		hi = t
		if lo > c:
			swap(d_lo)
			t = c
			c = lo
			lo = t
	return c, lo, hi
def b3_w14(d_mv, d_bk):
	move(d_mv)
	b3_w34(0.38, 0.38, 6, 1)
	move(d_bk)
def b3_r4_mid(d_e, d_w, d_n, d_s, rev, can_wat, is_r0):
	gt = 0.0
	v5 = -1
	v2 = -1
	v7 = -1
	v10 = -1
	for _k in range(4):
		plant(ENTITY_CACTUS)
		v = measure()
		if rev:
			v = 9 - v
		if v <= 4:
			if v5 < 0:
				swap(d_w)
				v5 = v
			elif v2 < 0:
				swap(d_s)
				v2 = v
			elif v7 < 0:
				swap(d_e)
				v7 = v
			else:
				swap(d_n)
				v10 = v
		elif v7 < 0:
			swap(d_e)
			v7 = v
		elif v10 < 0:
			swap(d_n)
			v10 = v
		elif v5 < 0:
			swap(d_w)
			v5 = v
		else:
			swap(d_s)
			v2 = v
	plant(ENTITY_CACTUS)
	v6 = measure()
	if rev:
		v6 = 9 - v6
	gt = b3_cw(can_wat, 0.30, gt)
	v6, v5, v2, v7, v10 = b3_f2w(d_w, d_s, d_e, d_n, v6, v5, v2, v7, v10)
	move(d_w)
	move(d_n)
	if is_r0 and can_wat:
		b3_w14(d_w, d_e)
	plant(ENTITY_CACTUS)
	v = measure()
	if rev:
		v = 9 - v
	if v <= 4:
		swap(d_w)
		v8 = v
		plant(ENTITY_CACTUS)
		v11 = measure()
		if rev:
			v11 = 9 - v11
		swap(d_n)
	else:
		swap(d_n)
		v11 = v
		plant(ENTITY_CACTUS)
		v8 = measure()
		if rev:
			v8 = 9 - v8
		swap(d_w)
	plant(ENTITY_CACTUS)
	v9 = measure()
	if rev:
		v9 = 9 - v9
	v9, v8, v5, v10, v11 = b3_f2w(d_w, d_s, d_e, d_n, v9, v8, v5, v10, v11)
	v9 = measure()
	v8 = measure(d_w)
	v5 = measure(d_s)
	v10 = measure(d_e)
	v11 = measure(d_n)
	if rev:
		v9 = 9 - v9
		v8 = 9 - v8
		v5 = 9 - v5
		v10 = 9 - v10
		v11 = 9 - v11
	if v8 > v9 or v5 > v9 or v9 > v10 or v9 > v11:
		v9, v8, v5, v10, v11 = b3_f2w(d_w, d_s, d_e, d_n, v9, v8, v5, v10, v11)
		v9 = measure()
		v5 = measure(d_s)
		v10 = measure(d_e)
		if rev:
			v9 = 9 - v9
			v5 = 9 - v5
			v10 = 9 - v10
	b3_mv2(d_s)
	plant(ENTITY_CACTUS)
	v0 = measure()
	if rev:
		v0 = 9 - v0
	swap(d_w)
	plant(ENTITY_CACTUS)
	v1 = measure()
	if rev:
		v1 = 9 - v1
	gt = b3_cw(can_wat, 0.56, gt)
	b3_mv2(d_e)
	plant(ENTITY_CACTUS)
	v4 = measure()
	if rev:
		v4 = 9 - v4
	swap(d_e)
	plant(ENTITY_CACTUS)
	v3 = measure()
	if rev:
		v3 = 9 - v3
	gt = b3_cw(can_wat, 0.68, gt)
	t_fl = get_time() + 0.25
	if t_fl > gt:
		gt = t_fl
	b3_pk_f2(d_e, d_w, d_n, d_s, rev, v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11)
	return gt
def b3_r4_end(can_wat):
	gt = 0.0
	plant(ENTITY_CACTUS)
	v = 9 - measure()
	if v <= 4:
		vs = v
		swap(North)
		plant(ENTITY_CACTUS)
		v = 9 - measure()
		if v >= 5:
			ve = v
			swap(West)
			plant(ENTITY_CACTUS)
			vn = 9 - measure()
			swap(South)
		else:
			vn = v
			swap(South)
			plant(ENTITY_CACTUS)
			ve = 9 - measure()
			swap(West)
	else:
		ve = v
		swap(West)
		plant(ENTITY_CACTUS)
		v = 9 - measure()
		if v <= 4:
			vs = v
			swap(North)
			plant(ENTITY_CACTUS)
			vn = 9 - measure()
			swap(South)
		else:
			vn = v
			swap(South)
			plant(ENTITY_CACTUS)
			vs = 9 - measure()
			swap(North)
	plant(ENTITY_CACTUS)
	vc = 9 - measure()
	vc, vs, ve, vn = b3_1l2u_hi(North, West, South, vc, vs, ve, vn)
	v7 = vn
	move(South)
	move(East)
	plant(ENTITY_CACTUS)
	v = 9 - measure()
	if v <= 4:
		swap(East)
		v3 = v
		plant(ENTITY_CACTUS)
		v6 = 9 - measure()
		swap(South)
	else:
		swap(South)
		v6 = v
		plant(ENTITY_CACTUS)
		v3 = 9 - measure()
		swap(East)
	plant(ENTITY_CACTUS)
	v5 = 9 - measure()
	gt = b3_cw(can_wat, 0.34, gt)
	v5, v3, v6, v7 = b3_1l2u_hi(East, South, West, v5, v3, v6, v7)
	move(East)
	f_done = False
	g_done = False
	v2 = 0
	v1 = 0
	if v3 <= 3:
		swap(North)
		v2 = v3
		f_done = True
		plant(ENTITY_CACTUS)
		v3 = 9 - measure()
	swap(South)
	v4 = v3
	plant(ENTITY_CACTUS)
	v3 = 9 - measure()
	gt = b3_cw(can_wat, 0.36, gt)
	if f_done:
		v3, v2, v4, v5 = b3_1l2u_hi(North, South, West, v3, v2, v4, v5)
	elif v4 <= v5:
		if v4 < v3:
			swap(South)
			t = v3
			v3 = v4
			v4 = t
	elif v5 < v3:
		swap(West)
		t = v3
		v3 = v5
		v5 = t
	move(North)
	if not f_done:
		plant(ENTITY_CACTUS)
		v2 = 9 - measure()
	if v2 <= 2:
		swap(North)
		v1 = v2
		g_done = True
		plant(ENTITY_CACTUS)
		v2 = 9 - measure()
	gt = b3_cw(can_wat, 0.36, gt)
	if v2 > v3:
		swap(South)
		t = v2
		v2 = v3
		v3 = t
	move(North)
	if not g_done:
		plant(ENTITY_CACTUS)
		v1 = 9 - measure()
	gt = b3_cw(can_wat, 0.46, gt)
	if v1 > v2:
		swap(South)
		t = v1
		v1 = v2
		v2 = t
	move(North)
	plant(ENTITY_CACTUS)
	v0 = 9 - measure()
	gt = b3_cw(can_wat, 0.54, gt)
	vlo = measure(North)
	while vlo == None:
		vlo = measure(North)
	vhi = measure(West)
	while vhi == None:
		vhi = measure(West)
	b3_pk(v0, v1, v2, v3, v4, v5, v6, v7, 9 - vlo, 9 - vhi)
	return gt
def b3_r5_tail(can_wat):
	gt = 0.0
	plant(ENTITY_CACTUS)
	v4 = measure()
	swap(North)
	plant(ENTITY_CACTUS)
	v3 = measure()
	gt = b3_cw(can_wat, 0.24, gt)
	if v3 > v4:
		swap(North)
		t = v3
		v3 = v4
		v4 = t
	move(East)
	plant(ENTITY_CACTUS)
	v = measure()
	if v <= 4:
		v5 = v
		swap(South)
		plant(ENTITY_CACTUS)
		v = measure()
		if v >= 5:
			v7 = v
			swap(North)
			plant(ENTITY_CACTUS)
			v10 = measure()
			swap(East)
		else:
			v10 = v
			swap(East)
			plant(ENTITY_CACTUS)
			v7 = measure()
			swap(North)
	else:
		v7 = v
		swap(North)
		plant(ENTITY_CACTUS)
		v = measure()
		if v <= 4:
			v5 = v
			swap(South)
			plant(ENTITY_CACTUS)
			v10 = measure()
			swap(East)
		else:
			v10 = v
			swap(East)
			plant(ENTITY_CACTUS)
			v5 = measure()
			swap(South)
	plant(ENTITY_CACTUS)
	v6 = measure()
	gt = b3_cw(can_wat, 0.24, gt)
	v6, v3, v5, v7, v10 = b3_f2w(West, South, North, East, v6, v3, v5, v7, v10)
	move(South)
	move(East)
	plant(ENTITY_CACTUS)
	if get_water() < 0.22 and can_wat and num_items(ITEM_WATER) >= 4:
		use_item(ITEM_WATER)
	v9 = measure()
	v8 = measure(South)
	while v8 == None:
		v8 = measure(South)
	v11 = measure(East)
	while v11 == None:
		v11 = measure(East)
	v9, v5, v8, v10, v11 = b3_f2w(West, South, North, East, v9, v5, v8, v10, v11)
	v9 = measure()
	v5 = measure(West)
	v8 = measure(South)
	v10 = measure(North)
	v11 = measure(East)
	if max(v5, v8) > v9 or min(v10, v11) < v9:
		v9, v5, v8, v10, v11 = b3_f2w(West, South, North, East, v9, v5, v8, v10, v11)
		v9 = measure()
		v5 = measure(West)
		v10 = measure(North)
	move(West)
	if get_water() < 0.22 and can_wat and num_items(ITEM_WATER) >= 4:
		use_item(ITEM_WATER)
	c013 = False
	v2 = 0
	if v5 <= 2:
		swap(West)
		v2 = v5
		c013 = True
		plant(ENTITY_CACTUS)
		v5 = measure()
		v5, v2, v6, v9 = b3_1l2u_hi(West, North, East, v5, v2, v6, v9)
	move(West)
	c012 = False
	v1 = 0
	v0 = 0
	if not c013:
		plant(ENTITY_CACTUS)
		v2 = measure()
	if v2 <= 2:
		swap(South)
		v1 = v2
		c012 = True
		plant(ENTITY_CACTUS)
		v2 = measure()
	gt = b3_cw(can_wat, 0.36, gt)
	if v3 <= v5:
		if v3 < v2:
			swap(North)
			t = v2
			v2 = v3
			v3 = t
	elif v5 < v2:
		swap(East)
		t = v2
		v2 = v5
		v5 = t
	move(South)
	if not c012:
		plant(ENTITY_CACTUS)
		v1 = measure()
	gt = b3_cw(can_wat, 0.46, gt)
	if v1 > v2:
		swap(North)
		t = v1
		v1 = v2
		v2 = t
	move(South)
	plant(ENTITY_CACTUS)
	v0 = measure()
	gt = b3_cw(can_wat, 0.54, gt)
	vlo = measure(South)
	while vlo == None:
		vlo = measure(South)
	vhi = measure(East)
	while vhi == None:
		vhi = measure(East)
	b3_rl0_step(v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, vlo, vhi)
	return gt
def _free_slot_13(n, goal, per, g0, own, home, cur, own_t, own_s):
	if n not in MIXED_GRID_ROUTE_CACHE:
		_free_slot_10(-n, 0, 0)
	xy = MIXED_GRID_ROUTE_CACHE[n]
	dmv, d2mv, tm = MIXED_GRID_ROUTE_CACHE[n + 20]
	lim = g0 + 300 * per
	gmin = min(goal, lim + 1)
	if own_t == None:
		own_t = {}
		own_s = {None: -1}
		for ox_i in own:
			otk = xy[ox_i]
			own_t[otk] = ox_i
			own_s[otk] = ox_i
	pref_t = None
	t = measure()
	if t == None or t not in own_t:
		if cur != home:
			cur, pref_t = mz_walk_home(cur, home, own_s, None)
	goal_h = goal - per
	return dmv, d2mv, tm, lim, gmin, own_t, own_s, cur, pref_t, goal_h, goal_h - 4 * per, goal_h - 8 * per, num_items(ITEM_GOLD), len(own) >= 4, goal - 20 * per
def b3_12_sw(smaller_side_size, larger_side_size, swap_dir):
	if smaller_side_size > larger_side_size:
		swap(swap_dir)
		return larger_side_size, smaller_side_size
	return smaller_side_size, larger_side_size
def b3_12_mn(center_size, neighbor_a_size, neighbor_b_size, neighbor_a_dir, neighbor_b_dir):
	if neighbor_a_size < neighbor_b_size:
		if neighbor_a_size < center_size:
			swap(neighbor_a_dir)
			return neighbor_a_size, center_size, neighbor_b_size
	elif neighbor_b_size < center_size:
		swap(neighbor_b_dir)
		return neighbor_b_size, neighbor_a_size, center_size
	return center_size, neighbor_a_size, neighbor_b_size
def b3_12_c3(dir_slot_a, dir_slot_b, dir_slot_c, prefer_large_for_a):
	slot_a_filled = False
	slot_b_filled = False
	slot_c_filled = False
	for plant_step in (0, 1, 2):
		plant(ENTITY_CACTUS)
		cactus_size = measure()
		if prefer_large_for_a:
			fits_slot_a = cactus_size >= 6
			fits_slot_b = cactus_size <= 4
		else:
			fits_slot_a = cactus_size <= 3
			fits_slot_b = cactus_size >= 5
		if not slot_a_filled and fits_slot_a:
			swap(dir_slot_a)
			slot_a_filled = True
		elif not slot_b_filled and (fits_slot_b or slot_a_filled and slot_c_filled):
			swap(dir_slot_b)
			slot_b_filled = True
		elif not slot_c_filled:
			swap(dir_slot_c)
			slot_c_filled = True
		else:
			swap(dir_slot_a)
			slot_a_filled = True
	plant(ENTITY_CACTUS)
def b3_12_gw(d_mv, prev, d_sw, thr, gt):
	move(d_mv)
	plant(ENTITY_CACTUS)
	if thr:
		gt = b3_wgw(gt, thr)
	else:
		gt = b3_wg0(gt)
	prev, v = b3_12_sw(prev, measure(), d_sw)
	return prev, v, gt
def b3_12_pf2(dh, dl):
	b3_p2_12(dh, dl)
	plant(ENTITY_CACTUS)
	b3_fm2()
def b3_job12(i, d, a):
	w0 = num_items(ITEM_WEIRD_SUBSTANCE)
	n = 12
	chain_sun = False
	if len(a) == 4:
		wmodes, cl0, buy_m2, pre12 = a
		f0, wf = pre12
		chain_sun = buy_m2
	else:
		wmodes, cl0, buy_m2 = a
		f0, wf = b3_d12(i, True)
	ks0 = None
	if f0:
		f0_0, f0_1, f0_2, f0_3, f0_4, f0_5, f0_6, f0_7, f0_8, f0_9 = f0[0], f0[1], f0[2], f0[3], f0[4], f0[5], f0[6], f0[7], f0[8], f0[9]
		ks0 = []
		for k in range(len(f0_0)):
			ks0.append((k, f0_0[k], f0_1[k], f0_5[k], f0_6[k]))
	R = len(wmodes)
	if num_drones() < 4:
		return -1
	x0, y0 = ((1, 0), (3, 2), (3, 10), (8, 5))[i]
	c_pre = 0
	rm1 = R - 1
	for r in range(R):
		if r == rm1 and chain_sun:
			cr0 = num_items(ITEM_CARROT)
			if cr0 < 140:
				chain_sun = False
		if r > 0:
			if i != 0:
				_dl12 = get_time() + 6.0
				while num_items(ITEM_CACTUS) == c_pre:
					if num_drones() < 4 or get_time() > _dl12:
						return -1
		wm = wmodes[r]
		gt = 0.0
		if i == 0:
			if r == 0:
				go_n(1, 0, n)
			b3_12_c3(West, East, North, False)
			b3_fm_nn(True, False, True, True)
			b3_mv2(West)
			b3_mv2(South)
			b3_12_c3(North, West, South, True)
			b3_fm_nn(True, True, False, True)
			b3_mv3(West)
			move(South)
			b3_p2_12(East, South)
			plant(ENTITY_CACTUS)
			move(West)
			move(North)
			gt = b3_jc_fast_hi(East, West, South, North, gt, False, True)
			go_n(8, 9, n)
			b3_fm_nn(True, True, True, False)
			b3_mv4(East)
			plant(ENTITY_CACTUS)
			gt = b3_wg0(gt)
			v4 = measure()
			v4, v3, gt = b3_12_gw(North, v4, South, 0, gt)
			v3, v2, gt = b3_12_gw(North, v3, South, 0.30, gt)
			v2, v1, gt = b3_12_gw(East, v2, West, 0.15, gt)
			v1, v0, gt = b3_12_gw(East, v1, West, 0.22, gt)
			V = [v0, v1, v2, v3, v4, -1, 10, -1, 10]
			wl = [False, True, True, True, True]
			b3_cj_fix_r0(0, f0_0, f0_1, f0_2, f0_3, f0_4, f0_5, f0_6, f0_7, f0_8, f0_9, 5, V, wl)
			b3_wl12_fn(5, f0, ks0, V, wl, 0, True)
		elif i == 1:
			if r == 0:
				go_n(3, 2, n)
			b3_pk_f5(East, South, North)
			b3_fm2()
			move(West)
			b3_mv4(North)
			move(North)
			b3_p2_12(North, West)
			b3_p2_12(East, South)
			plant(ENTITY_CACTUS)
			h, w, s, e, nn = b3_f2w(West, South, East, North, measure(), measure(West), measure(South), measure(East), measure(North))
			for iter_idx in range(3):
				move(East)
				move(South)
				b3_p2_12(East, South)
				plant(ENTITY_CACTUS)
				w = s
				nn = e
				h = measure()
				s = measure(South)
				e = measure(East)
				h, w, s, e, nn = b3_f2w(West, South, East, North, h, w, s, e, nn)
				if iter_idx == 0 and wm:
					use_item(ITEM_WEIRD_SUBSTANCE)
			move(East)
			move(South)
			plant(ENTITY_CACTUS)
			gt = get_time() + 1.0
			move(East)
			move(South)
			gt = b3_jc_fast_hi(East, West, North, South, gt, False)
			go_n(7, 2, n)
			b3_fm_nn(True, False, True, True)
			b3_mv4(West)
			b3_fm3()
		elif i == 2:
			if r == 0:
				go_n(3, 10, n)
			b3_p2_12(North, West)
			b3_pk_f5(East, South, North)
			b3_fm3()
			move(West)
			move(North)
			b3_fm3()
			if wm:
				use_item(ITEM_WEIRD_SUBSTANCE)
			move(West)
			b3_mv3(South)
			b3_pk_f5(North, West, East)
			b3_fm3()
			if wm:
				use_item(ITEM_WEIRD_SUBSTANCE)
			move(East)
			move(South)
			b3_fm3()
			b3_mv2(West)
			b3_mv2(South)
			plant(ENTITY_CACTUS)
			v8 = measure()
			swap(North)
			plant(ENTITY_CACTUS)
			v9 = measure()
			swap(East)
			plant(ENTITY_CACTUS)
			v0 = measure()
			v0, v8, v9 = b3_12_mn(v0, v8, v9, North, East)
			move(South)
			plant(ENTITY_CACTUS)
			v4 = measure()
			v4, v0 = b3_12_sw(v4, v0, North)
			move(East)
			plant(ENTITY_CACTUS)
			v10 = measure()
			swap(East)
			plant(ENTITY_CACTUS)
			v2 = measure()
			v4, v2 = b3_12_sw(v4, v2, West)
			v2, v9, v10 = b3_12_mn(v2, v9, v10, North, East)
			move(South)
			move(East)
			plant(ENTITY_CACTUS)
			v1 = measure()
			if v1 >= 5:
				v11 = v1
				swap(East)
				plant(ENTITY_CACTUS)
				v12 = measure()
				swap(South)
			else:
				v12 = v1
				swap(South)
				plant(ENTITY_CACTUS)
				v11 = measure()
				swap(East)
			plant(ENTITY_CACTUS)
			v1 = measure()
			gt = get_time() + 1.0
			v1, v12, v10, v11 = b3_1l2u_hi(South, North, East, v1, v12, v10, v11)
			move(West)
			plant(ENTITY_CACTUS)
			gt = b3_wg0(gt)
			v3 = measure()
			v3, v2, v1 = b3_12_mn(v3, v2, v1, North, East)
			move(West)
			plant(ENTITY_CACTUS)
			gt = b3_wg0(gt)
			v5 = measure()
			v5, v4, v3 = b3_12_mn(v5, v4, v3, North, East)
			move(South)
			plant(ENTITY_CACTUS)
			gt = b3_wg0(gt)
			v6 = measure()
			v6, v5 = b3_12_sw(v6, v5, North)
			move(South)
			plant(ENTITY_CACTUS)
			gt = b3_wg0(gt)
			v7 = measure()
			V = [v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, -1, -1]
			wl = [True, True, True, True, True, True, True, False]
			b3_cj_fix_r0(7, f0_0, f0_1, f0_2, f0_3, f0_4, f0_5, f0_6, f0_7, f0_8, f0_9, 8, V, wl)
			b3_wl12_fn(8, f0, ks0, V, wl, 7, True)
		else:
			if r == 0:
				go_n(8, 5, n)
			b3_p2_12(East, South)
			b3_p2_12(North, West)
			plant(ENTITY_CACTUS)
			b3_fm3()
			for _ii in (0, 1):
				move(West)
				move(North)
				b3_12_pf2(North, West)
			move(West)
			move(North)
			plant(ENTITY_CACTUS)
			b3_fm3()
			b3_mv4(East)
			b3_p2_12(East, South)
			plant(ENTITY_CACTUS)
			b3_fm3()
			move(East)
			move(South)
			b3_p2_12(East, South)
			plant(ENTITY_CACTUS)
			t = get_time() + 0.99
			if t > gt:
				gt = t
			b3_fm2()
			move(West)
			b3_mv3(South)
			v10 = measure(North)
			v12 = measure(West)
			plant(ENTITY_CACTUS)
			v11 = measure()
			swap(South)
			plant(ENTITY_CACTUS)
			v3 = measure()
			v3, v11, v12, v10 = b3_s3_12(v3, v11, v12, v10)
			move(East)
			plant(ENTITY_CACTUS)
			v4 = measure()
			v3, v4 = b3_12_sw(v3, v4, West)
			move(South)
			plant(ENTITY_CACTUS)
			v14 = measure()
			swap(South)
			plant(ENTITY_CACTUS)
			v7 = measure()
			v7, v14, v11, v4 = b3_s3_12(v7, v14, v11, v4)
			move(East)
			plant(ENTITY_CACTUS)
			v5 = measure()
			v7, v5 = b3_12_sw(v7, v5, West)
			gt = get_time() + 1.0
			move(South)
			w = get_water()
			plant(ENTITY_CACTUS)
			v13 = measure()
			swap(South)
			plant(ENTITY_CACTUS)
			gt = b3_gt1(w, gt)
			v6 = measure()
			v6, v13, v14, v5 = b3_s3_12(v6, v13, v14, v5)
			b3_mv2(North)
			plant(ENTITY_CACTUS)
			gt = b3_wg0(gt)
			v2 = measure()
			if v5 > v4:
				if v5 > v2:
					swap(South)
					t = v2
					v2 = v5
					v5 = t
			elif v4 > v2:
				swap(West)
				t = v2
				v2 = v4
				v4 = t
			v2, v1, gt = b3_12_gw(North, v2, South, 0, gt)
			move(North)
			v8 = measure(North)
			v9 = measure(West)
			plant(ENTITY_CACTUS)
			gt = b3_wgw(gt, 0.15)
			v0 = measure()
			v0, v1, v9, v8 = b3_s3_12(v0, v1, v9, v8)
			V = [v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14]
			wl = [False, True, True, True, True, True, True, True]
			b3_wl12_fn(8, f0, ks0, V, wl, 0, False)
		gt += 0.065
		if wm == 2 or wm == 1 and not (r == rm1 and (i == 1 or i == 3)):
			go_n(wf[0], wf[1], n)
			while get_entity_type() != ENTITY_CACTUS:
				if num_drones() < 4 or get_time() > gt + 6.0:
					return -1
			if i != 0 and (r < rm1 or chain_sun):
				while get_time() < gt:
					continue
				c_pre = num_items(ITEM_CACTUS)
			if num_items(ITEM_WEIRD_SUBSTANCE) >= 1:
				use_item(ITEM_WEIRD_SUBSTANCE)
		if r < rm1:
			if i == 0:
				go_n(x0, y0, n)
				while get_time() < gt:
					continue
				ws_drop = 6
				if wm:
					ws_drop = 7
				w_lim = w0 - ws_drop
				_dl12 = gt + 6.0
				while num_items(ITEM_WEIRD_SUBSTANCE) > w_lim:
					if num_drones() < 4 or get_time() > _dl12:
						return -1
				while not can_harvest():
					continue
				harvest()
				if buy_m2 and r == 0:
					unlock(Unlocks.Mazes)
				w0 = num_items(ITEM_WEIRD_SUBSTANCE)
			else:
				go_n(x0, y0, n)
		elif chain_sun:
			if i == 0:
				go_n(0, 0, n)
				while get_time() < gt:
					continue
				w_lim = w0 - (4, 5)[wm > 0]
				_tl = gt + 3.0
				while (num_items(ITEM_WEIRD_SUBSTANCE) > w_lim or num_items(ITEM_CARROT) > cr0 - 2) and get_time() < _tl:
					continue
				if num_items(ITEM_WEIRD_SUBSTANCE) <= w_lim and num_items(ITEM_CARROT) <= cr0 - 2:
					while not can_harvest():
						continue
					return 2
			else:
				if i == 2:
					go_n(6, 4, n)
				else:
					go_n((3, 10)[i == 3], (0, 5)[i == 3], n)
					while get_time() < gt:
						continue
					c_pre = num_items(ITEM_CACTUS)
					plant(ENTITY_SUNFLOWER)
					if i == 3:
						go_n(11, 5, n)
				_tl = gt + 4.0
				while num_items(ITEM_CACTUS) == c_pre and get_time() < _tl:
					continue
				if (num_items(ITEM_CACTUS) >= 72000 or num_unlocked(Unlocks.Mazes) >= 3) and num_items(ITEM_CARROT) >= 140 and num_items(ITEM_POWER) < 480:
					return sun_plant2(i, 4, [3, 3.0, 0, 0.0, 0], 0)
		else:
			while get_time() < gt:
				continue
	return 0
CACTUS_JUNCTION_DRONE_CONFIG = (
 (1, North, South, East, West),
 (1, East, West, North, South),
 (0, East, West, South, North),
 (0, North, South, West, East),
)
def b3_jc_plant_sort(med_nq, med_nq2, med_ni, med_np, med_fp, med_rp, own, d2mv, race, mr, n, t, m_cont, mwake):
	ad = MAZE_OPEN_NEIGHBORS
	xy = MIXED_GRID_ROUTE_CACHE[n]
	t1 = {t: 1}
	while med_nq:
		lpx1 = med_ni + 1
		past_mr = med_ni >= mr
		do_fp = med_ni < 7
		do_rp = med_ni < race
		while med_nq:
			loc_t3 = measure()
			if m_cont:
				if loc_t3 in mwake:
					return True, loc_t3, med_nq, med_nq2, med_ni
			elif loc_t3 not in t1:
				return True, loc_t3, med_nq, med_nq2, med_ni
			loc_x, loc_px, loc_rx, loc_fp, med_nq = med_nq
			if past_mr:
				if loc_x not in own:
					continue
			for loc_y in ad[loc_x]:
				if loc_y not in med_np:
					u_d, rd, fd1 = d2mv[loc_y - loc_x]
					py = loc_px + fd1
					ry = rd, loc_x, loc_rx
					fpy = loc_fp or u_d
					med_np[loc_y] = py, ry, lpx1, fpy
					if loc_y in own:
						if do_fp:
							med_fp[xy[loc_y]] = loc_y, py, ry
					elif do_rp:
						med_rp[xy[loc_y]] = py
					med_nq2 = loc_y, py, ry, fpy, med_nq2
		med_nq = med_nq2
		med_nq2 = None
		med_ni = lpx1
	return False, None, None, None, med_ni
def b3_cw(can_wat, thr, gt):
	w = get_water()
	if w < thr:
		if can_wat:
			st = num_items(ITEM_WATER)
			if st >= 16 and w < 0.58:
				w = b3_wt2(w, st)
			elif st >= 4:
				use_item(ITEM_WATER)
				w = get_water()
			elif w < 0.24 and st >= 1:
				use_item(ITEM_WATER)
				w = get_water()
	return max(gt, get_time() + 0.2631578947368421 / (0.2631578947368421 + w))
def b3_d12_run2(mode, is_wn, can_wat, end_type):
	if is_wn:
		dh0, dl0, dh1, dl1, d_hi, d_lo, d_bk, d1, d2 = North, West, East, South, East, South, North, West, North
	else:
		dh0, dl0, dh1, dl1, d_hi, d_lo, d_bk, d1, d2 = East, South, North, West, North, West, East, East, South
	if mode == 0:
		gt = b3_cw(can_wat, 0.25, 0.0)
		gt = b3_rl1_cross(dh0, dl0, dh1, dl1)
		if is_wn:
			gt = b3_s3(False, gt, d_hi, d_lo, d_bk, d1, d2)
		else:
			gt = b3_s3(False, gt, d_hi, d_lo, d_bk, d2, d1)
		b3_fm3()
		h = measure()
		w = measure(West)
		s = measure(South)
		e = measure(East)
		nn = measure(North)
		for _k in range(2):
			move(d1)
			move(d2)
			if is_wn:
				s = w
				e = nn
				h = measure()
				w = measure(West)
				nn = measure(North)
			else:
				w = s
				nn = e
				h = measure()
				s = measure(South)
				e = measure(East)
			h, w, s, e, nn = b3_f2w(West, South, East, North, h, w, s, e, nn)
		move(d1)
		move(d2)
		b3_fm3()
		return gt
	plant(ENTITY_CACTUS)
	if measure() >= 5:
		swap(d_hi)
		plant(ENTITY_CACTUS)
		move(d_lo)
		plant(ENTITY_CACTUS)
		gt = get_time() + 1.0
		move(d_hi)
	else:
		swap(d_lo)
		plant(ENTITY_CACTUS)
		move(d_hi)
		plant(ENTITY_CACTUS)
		gt = get_time() + 1.0
		move(d_lo)
	gt = b3_s3(False, gt, d_hi, d_lo, d_bk, d_lo, d_hi)
	plant(ENTITY_CACTUS)
	if can_wat:
		w = b3_s3_w34()
	else:
		w = get_water()
	gt = b3_gt1(w, gt)
	if end_type == 1:
		b3_fm_nn(True, False, True, True)
	else:
		b3_fm_nn(True, True, True, False)
	if is_wn:
		b3_srt3_wn(d1, d2)
	else:
		b3_srt3_wn(d1, d2, True)
	b3_fm3()
	return gt
def b3_wt2(water_level, water_stock):
	if water_level < 0.24:
		if water_stock >= 18:
			use_item(ITEM_WATER, 3)
			return get_water()
	if water_stock >= 14:
		use_item(ITEM_WATER, 2)
		return get_water()
	if water_stock:
		use_item(ITEM_WATER)
		return get_water()
	return water_level
def b3_w34(thi, tlo, shi, slo):
	w = get_water()
	if w < thi:
		st = num_items(ITEM_WATER)
		if st >= shi:
			nw = (0.72 - w) // 0.25 + 1
			if nw > 3:
				nw = 3
			use_item(ITEM_WATER, nw)
		elif w < tlo and st >= slo:
			use_item(ITEM_WATER)
def b3_s3_w34():
	w = get_water()
	if w < 0.26:
		st = num_items(ITEM_WATER)
		if st >= 14:
			use_item(ITEM_WATER, 3)
			return get_water()
		elif st >= 8:
			use_item(ITEM_WATER, 2)
			return get_water()
		elif st >= 2:
			use_item(ITEM_WATER)
			return get_water()
	return w
def b3_s3_st(pd, v, d_hi, d_lo, d_bk):
	if pd:
		if v <= 3:
			swap(d_lo)
			plant(ENTITY_CACTUS)
			swap(d_bk)
			plant(ENTITY_CACTUS)
			move(d_hi)
			plant(ENTITY_CACTUS)
			return d_lo, False
		swap(d_bk)
		plant(ENTITY_CACTUS)
		v = measure()
	if v >= 6:
		swap(d_hi)
		plant(ENTITY_CACTUS)
		move(d_lo)
		plant(ENTITY_CACTUS)
		return d_hi, False
	if v <= 3:
		swap(d_lo)
		plant(ENTITY_CACTUS)
		move(d_hi)
		plant(ENTITY_CACTUS)
		return d_lo, False
	move(d_lo)
	plant(ENTITY_CACTUS)
	return d_hi, True
def b3_s3(pd, gt, d_hi, d_lo, d_bk, d_e0, d_e1):
	plant(ENTITY_CACTUS)
	wm = get_water()
	end, pd = b3_s3_st(pd, measure(), d_hi, d_lo, d_bk)
	gt = b3_gt(get_water(), wm, gt)
	move(end)
	plant(ENTITY_CACTUS)
	wm = get_water()
	if wm < 0.14:
		st = num_items(ITEM_WATER)
		if st >= 16:
			wm = b3_wt2(wm, st)
	end, pd = b3_s3_st(pd, measure(), d_hi, d_lo, d_bk)
	w = get_water()
	if w < 0.14:
		st = num_items(ITEM_WATER)
		if st >= 16:
			w = b3_wt2(w, st)
	gt = b3_gt(w, wm, gt)
	move(end)
	plant(ENTITY_CACTUS)
	wm = b3_s3_w34()
	v = measure()
	if pd and v <= 3:
		swap(d_lo)
		plant(ENTITY_CACTUS)
		swap(d_bk)
		plant(ENTITY_CACTUS)
		move(d_hi)
		plant(ENTITY_CACTUS)
		end = d_e0
	else:
		if pd:
			swap(d_bk)
			plant(ENTITY_CACTUS)
			v = measure()
		if v >= 5:
			swap(d_hi)
			plant(ENTITY_CACTUS)
			move(d_lo)
			plant(ENTITY_CACTUS)
			end = d_e1
		else:
			swap(d_lo)
			plant(ENTITY_CACTUS)
			move(d_hi)
			plant(ENTITY_CACTUS)
			end = d_e0
	w = b3_s3_w34()
	gt = b3_gt(w, wm, gt)
	move(end)
	return gt
def b3_rl0_step(v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, vlo, vhi):
	cur = 0
	first0 = True
	while True:
		if cur >= 5:
			if cur <= 6:
				if cur == 5:
					v5, v2, v6, v9 = b3_1l2u_hi(West, North, East, v5, v2, v6, v9)
					if v8 > v9 or v9 > v10 or v9 > v11:
						move(East)
						cur = 9
					elif v3 > v6 or v6 > v7 or v6 > v10:
						move(North)
						cur = 6
					elif v1 > v2 or v2 > v3:
						move(West)
						cur = 2
					elif v0 > v1:
						move(West)
						move(South)
						cur = 1
					elif v4 > v7:
						b3_mv2(North)
						cur = 7
					elif v3 > v4:
						move(West)
						move(North)
						cur = 3
					elif vlo > v0 or v0 > vhi:
						move(West)
						b3_mv2(South)
						cur = 0
					else:
						return
				else:
					v6, v3, v5, v7, v10 = b3_f2w(West, South, North, East, v6, v3, v5, v7, v10)
					if v2 > v5 or v5 > v9:
						move(South)
						cur = 5
					elif v4 > v7:
						move(North)
						cur = 7
					elif v2 > v3 or v3 > v4:
						move(West)
						cur = 3
					elif v8 > v9 or v9 > v10 or v9 > v11:
						move(East)
						move(South)
						cur = 9
					elif v1 > v2:
						move(West)
						move(South)
						cur = 2
					elif v0 > v1:
						move(West)
						b3_mv2(South)
						cur = 1
					elif vlo > v0 or v0 > vhi:
						move(West)
						b3_mv3(South)
						cur = 0
					else:
						return
			elif cur == 7:
				if v4 > v7 and v4 >= v6:
					swap(West)
					t = v7
					v7 = v4
					v4 = t
				elif v6 > v7:
					swap(South)
					t = v7
					v7 = v6
					v6 = t
				if v3 > v6 or v5 > v6 or v6 > v10:
					move(South)
					cur = 6
				elif v2 > v5 or v5 > v9:
					b3_mv2(South)
					cur = 5
				elif v2 > v3 or v3 > v4:
					move(West)
					move(South)
					cur = 3
				elif v8 > v9 or v9 > v10 or v9 > v11:
					move(East)
					b3_mv2(South)
					cur = 9
				elif v1 > v2:
					move(West)
					b3_mv2(South)
					cur = 2
				elif v0 > v1:
					move(West)
					b3_mv3(South)
					cur = 1
				elif vlo > v0 or v0 > vhi:
					move(West)
					b3_mv4(South)
					cur = 0
				else:
					return
			else:
				v8 = measure(South)
				v11 = measure(East)
				v9, v5, v8, v10, v11 = b3_f2w(West, South, North, East, v9, v5, v8, v10, v11)
				v9 = measure()
				v5 = measure(West)
				v8 = measure(South)
				v10 = measure(North)
				v11 = measure(East)
				if v5 > v9 or v8 > v9 or v9 > v10 or v9 > v11:
					continue
				if v2 > v5 or v5 > v6:
					move(West)
					cur = 5
				elif v3 > v6 or v6 > v7 or v6 > v10:
					move(West)
					move(North)
					cur = 6
				elif v1 > v2 or v2 > v3:
					b3_mv2(West)
					cur = 2
				elif v0 > v1:
					b3_mv2(West)
					move(South)
					cur = 1
				elif v4 > v7:
					move(West)
					b3_mv2(North)
					cur = 7
				elif v3 > v4:
					b3_mv2(West)
					move(North)
					cur = 3
				elif vlo > v0 or v0 > vhi:
					b3_mv2(West)
					b3_mv2(South)
					cur = 0
				else:
					return
		elif cur >= 2:
			if cur == 2:
				v2, v1, v3, v5 = b3_1l2u_hi(South, North, East, v2, v1, v3, v5)
				if v5 > v6 or v5 > v9:
					move(East)
					cur = 5
				elif v0 > v1:
					move(South)
					cur = 1
				elif v3 > v4 or v3 > v6:
					move(North)
					cur = 3
				elif v8 > v9 or v9 > v10 or v9 > v11:
					b3_mv2(East)
					cur = 9
				elif vlo > v0 or v0 > vhi:
					b3_mv2(South)
					cur = 0
				elif v6 > v7 or v6 > v10:
					move(North)
					move(East)
					cur = 6
				elif v4 > v7:
					b3_mv2(North)
					move(East)
					cur = 7
				else:
					return
			else:
				v3, v2, v4, v6 = b3_1l2u_hi(South, North, East, v3, v2, v4, v6)
				if v5 > v6 or v6 > v7 or v6 > v10:
					move(East)
					cur = 6
				elif v1 > v2 or v2 > v5:
					move(South)
					cur = 2
				elif v5 > v9:
					move(South)
					move(East)
					cur = 5
				elif v4 > v7:
					move(North)
					move(East)
					cur = 7
				elif v0 > v1:
					b3_mv2(South)
					cur = 1
				elif v8 > v9 or v9 > v10 or v9 > v11:
					move(South)
					b3_mv2(East)
					cur = 9
				elif vlo > v0 or v0 > vhi:
					b3_mv3(South)
					cur = 0
				else:
					return
		elif cur:
			v1, v0, v2 = b3_w75(South, North, v1, v0, v2)
			if vlo > v0 or v0 > vhi:
				move(South)
				cur = 0
			elif v2 > v3 or v2 > v5:
				move(North)
				cur = 2
			elif v5 > v6 or v5 > v9:
				move(North)
				move(East)
				cur = 5
			elif v3 > v4 or v3 > v6:
				b3_mv2(North)
				cur = 3
			elif v8 > v9 or v9 > v10 or v9 > v11:
				move(North)
				b3_mv2(East)
				cur = 9
			elif v6 > v7 or v6 > v10:
				b3_mv2(North)
				move(East)
				cur = 6
			elif v4 > v7:
				b3_mv3(North)
				move(East)
				cur = 7
			else:
				return

		else:
			if first0:
				first0 = False
			else:
				vlo = measure(South)
				vhi = measure(East)
			v0, vlo, v1, vhi = b3_1l2u_hi(South, North, East, v0, vlo, v1, vhi)
			v0 = measure()
			vlo = measure(South)
			v1 = measure(North)
			vhi = measure(East)
			if vlo > v0 or v0 > v1 or v0 > vhi:
				continue
			if v1 > v2:
				move(North)
				cur = 1
			elif v2 > v3 or v2 > v5:
				b3_mv2(North)
				cur = 2
			elif v5 > v6 or v5 > v9:
				b3_mv2(North)
				move(East)
				cur = 5
			elif v3 > v4 or v3 > v6:
				b3_mv3(North)
				cur = 3
			elif v8 > v9 or v9 > v10 or v9 > v11:
				b3_mv2(North)
				b3_mv2(East)
				cur = 9
			elif v6 > v7 or v6 > v10:
				b3_mv3(North)
				move(East)
				cur = 6
			elif v4 > v7:
				b3_mv4(North)
				move(East)
				cur = 7
			else:
				return
def b3_rl1_cross(first_larger_dir, first_smaller_dir, second_larger_dir, second_smaller_dir):
	plant(ENTITY_CACTUS)
	if measure() >= 5:
		swap(first_larger_dir)
		plant(ENTITY_CACTUS)
		if measure() >= 5:
			swap(second_larger_dir)
			plant(ENTITY_CACTUS)
			swap(first_smaller_dir)
			plant(ENTITY_CACTUS)
			move(second_smaller_dir)
			plant(ENTITY_CACTUS)
			ready_time = get_time() + 1.0
			move(second_larger_dir)
			return ready_time
		swap(first_smaller_dir)
	else:
		swap(first_smaller_dir)
		plant(ENTITY_CACTUS)
		if measure() < 5:
			swap(second_smaller_dir)
			plant(ENTITY_CACTUS)
			swap(first_larger_dir)
			plant(ENTITY_CACTUS)
			move(second_larger_dir)
			plant(ENTITY_CACTUS)
			ready_time = get_time() + 1.0
			move(second_smaller_dir)
			return ready_time
		swap(first_larger_dir)
	plant(ENTITY_CACTUS)
	if measure() >= 5:
		swap(second_larger_dir)
		plant(ENTITY_CACTUS)
		move(second_smaller_dir)
		plant(ENTITY_CACTUS)
		ready_time = get_time() + 1.0
		move(second_larger_dir)
	else:
		swap(second_smaller_dir)
		plant(ENTITY_CACTUS)
		move(second_larger_dir)
		plant(ENTITY_CACTUS)
		ready_time = get_time() + 1.0
		move(second_smaller_dir)
	return ready_time
def b3_srt3_wn(d1, d2, is_se=False):
	move(d1)
	move(d2)
	h, w, s, e, nn = b3_f2w(West, South, East, North, measure(), measure(West), measure(South), measure(East), measure(North))
	for _i in (0, 1):
		move(d1)
		move(d2)
		if is_se:
			h, w, s, e, nn = b3_f2w(West, South, East, North, measure(), s, measure(South), measure(East), e)
		else:
			h, w, s, e, nn = b3_f2w(West, South, East, North, measure(), measure(West), w, nn, measure(North))
	move(d1)
	move(d2)
	if is_se:
		return s, e
	return w, nn
def _free_slot_21(src_c, dst_c, lim):
	if src_c == dst_c:
		return False
	adj = MAZE_OPEN_NEIGHBORS
	if src_c not in adj:
		return False
	vis = {src_c: 1}
	cur_l = [src_c]
	d = 0
	while cur_l and d < lim:
		d += 1
		nxt_l = []
		for u in cur_l:
			for v in adj[u]:
				if v == dst_c:
					return False
				if v not in vis:
					vis[v] = 1
					nxt_l.append(v)
		cur_l = nxt_l
	return True
def b3_init():
	global HEX_CHAR_TO_INT
	global DIR_CHAR_TO_DIRECTION
	HEX_CHAR_TO_INT = {}
	for _i in range(16):
		HEX_CHAR_TO_INT['0123456789abcdef'[_i]] = _i
	DIR_CHAR_TO_DIRECTION = {'N':North,'E':East,'S':South,'W':West}
def cactus_round(make_weird_harvest, total_rounds):
	global SUNFLOWER_CHAIN_MIXED_GOAL
	if SUNFLOWER_CHAIN_MIXED_GOAL != None:
		for _hx in SUNFLOWER_CHAIN_MIXED_GOAL[1:]:
			wait_for(_hx)
		SUNFLOWER_CHAIN_MIXED_GOAL = None
	b3_init()
	global LAST_CACTUS_12X12_TIME
	global LAST_CACTUS_16X16_TIME
	total_drones = drones()
	farm_size = get_world_size()
	if farm_size == 12 and total_drones == 4:
		if get_time() - LAST_CACTUS_12X12_TIME >= 1.0:
			fan(b3_r0_16, 0, total_drones, total_drones, 12)
		_ca = (0,), True, False
		if num_items(ITEM_WEIRD_SUBSTANCE) >= 60:
			if num_unlocked(UNLOCK_CACTUS) == 2 and num_items(ITEM_PUMPKIN) >= 16 * CACTUS_12X12_TILE_COUNT:
				weird_modes = 2, 1, 1, 1
				if num_unlocked(Unlocks.Mazes) >= 2:
					weird_modes = weird_modes[:total_rounds]
				_ca = weird_modes, True, True
			elif num_unlocked(Unlocks.Mazes) >= 2 and num_items(ITEM_PUMPKIN) >= 4 * CACTUS_12X12_TILE_COUNT * total_rounds:
				_ca = (2, 1, 1, 1)[:total_rounds], True, True
		fan(b3_job12, 0, total_drones, total_drones, _ca)
		if get_entity_type() != ENTITY_CACTUS:
			go_n(0, 0, farm_size)
		harvest()
		LAST_CACTUS_12X12_TIME = get_time()
		return
	if farm_size == 16 and total_drones == 16:
		while num_drones() > 1:
			continue
		can_water = num_unlocked(UNLOCK_CACTUS) >= 3
		if not (can_water and get_time() - LAST_CACTUS_16X16_TIME < 2.0):
			fan(b3_r0_16, 0, total_drones, total_drones, None)
		fan(b3_job16, 0, total_drones, total_drones, (make_weird_harvest, total_rounds, can_water, True, num_items(ITEM_WEIRD_SUBSTANCE) >= 480, 0.0))
		if get_entity_type() != ENTITY_CACTUS:
			go_n(0, 0, farm_size)
		harvest()
		LAST_CACTUS_16X16_TIME = get_time()
		return
DIR_TILE_INDEX_OFFSET = [0, 1, 0, -1]
def mz_walk(a, b, lim):
	pd = MAZE_PARENT_DIR
	dp = MAZE_TILE_DEPTH
	down = None
	dif = dp[a] - dp[b]
	if dif:
		if dif > 0:
			for iter_idx in range(dif):
				rd, fd, a = pd[a]
				move(rd)
		else:
			for iter_idx in range(-dif):
				rd, fd, b = pd[b]
				down = fd, down
	while a != b:
		rd, fd, a = pd[a]
		move(rd)
		rd, fd, b = pd[b]
		down = fd, down
	while down:
		d, down = down
		move(d)
	return True
def mz_seek(target_tile, stop_if_treasure_moves):
	# depth first toward cell tc, closer steps first; gives up once the treasure leaves tc.
	# Returns the moves made, a simple path from where it started.
	maze_size = MAZE_SIZE
	target_x = target_tile % maze_size
	target_y = target_tile // maze_size
	current_tile = get_pos_x() + get_pos_y() * maze_size
	visited_tiles = {current_tile: True}
	path_dirs = []
	while current_tile != target_tile:
		if stop_if_treasure_moves:
			treasure_pos = measure()
			if treasure_pos == None or treasure_pos[0] + treasure_pos[1] * maze_size != target_tile:
				return path_dirs
		current_x = current_tile % maze_size
		current_y = current_tile // maze_size
		best_dir_index = -1
		best_distance = 999
		for dir_index in range(4):
			neighbor_tile = current_tile + DIR_TILE_INDEX_OFFSET[dir_index]
			if neighbor_tile not in visited_tiles and can_move(ALL_DIRECTIONS[dir_index]):
				grid_distance = abs(current_x + DIR_STEP_X[dir_index] - target_x) + abs(current_y + DIR_STEP_Y[dir_index] - target_y)
				if grid_distance < best_distance:
					best_distance = grid_distance
					best_dir_index = dir_index
		if best_dir_index >= 0:
			move(ALL_DIRECTIONS[best_dir_index])
			path_dirs.append(best_dir_index)
			current_tile += DIR_TILE_INDEX_OFFSET[best_dir_index]
			visited_tiles[current_tile] = True
		else:
			if not path_dirs:
				return path_dirs
			dir_index = path_dirs.pop()
			move(OPPOSITE_DIRECTIONS[dir_index])
			current_tile -= DIR_TILE_INDEX_OFFSET[dir_index]
	return path_dirs
def mz_adopt(tile):
	own, adj = MAZE_TILE_OWNER, MAZE_OPEN_NEIGHBORS
	own[tile] = True
	q = [tile]
	for ct in q:
		if len(q) >= MAZE_ADOPT_NEIGHBOR_STEPS:
			break
		for nb in adj[ct]:
			if nb not in own and nb in adj and (MAZE_SIZE != 16 or nb not in MAZE_DRONE_START_TILES):
				own[nb] = True
				q.append(nb)
				if len(q) >= MAZE_ADOPT_NEIGHBOR_STEPS:
					break
def mz_prep(gold_goal):
	# what maze_round sets up, for a maze run by the drones of the power round before it
	global MAZE_KNOWN_MAX_DRONES
	if MAZE_MIDRUN_BUY_GOLD > 0:
		MAZE_KNOWN_MAX_DRONES = max_drones()
	else:
		MAZE_KNOWN_MAX_DRONES = 0
	stop_time = get_time() + MAZE_MAX_SECONDS
	maze_size = get_world_size()
	drone_count = min(max_drones(), maze_size * maze_size)
	start_tiles = mz_starts(maze_size, drone_count)
	return gold_goal, stop_time, start_tiles, drone_count >= MAZE_MIN_TILES_TO_REPARK
def mz_sun_exp(drone_id, gold_goal, stop_time, start_tiles, maze_start_time, should_park):
	global MAZE_STARTING_GOLD
	global MAZE_START_TIME
	global MAZE_SIZE
	maze_size = get_world_size()
	MAZE_SIZE = maze_size
	maze_multiplier = UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(Unlocks.Mazes)]
	substance_cost = maze_size * maze_multiplier
	start_tile_owners = mz_sto(start_tiles)
	root_tile = start_tiles[drone_id]
	go_n(root_tile % maze_size, root_tile // maze_size, maze_size)
	if drone_id == 0:
		tgt_ws = SUNFLOWER_WEIRD_START_STOCK - (len(start_tiles) - 1)
		et = get_entity_type()
		if et != ENTITY_SUNFLOWER:
			if et and et != ENTITY_GRASS:
				harvest()
			plant(ENTITY_BUSH)
		tw = maze_start_time + 2.0
		while num_items(ITEM_WEIRD_SUBSTANCE) > tgt_ws and get_time() < tw:
			continue
		et = get_entity_type()
		if et != ENTITY_BUSH:
			if et == ENTITY_SUNFLOWER:
				till()
			elif et and et != ENTITY_GRASS:
				harvest()
			plant(ENTITY_BUSH)
		use_item(ITEM_WEIRD_SUBSTANCE, substance_cost)
	else:
		et = get_entity_type()
		if et != ENTITY_HEDGE and et != ENTITY_TREASURE:
			if not et:
				plant(ENTITY_GRASS)
			use_item(ITEM_WEIRD_SUBSTANCE)
	entity_type = get_entity_type()
	while entity_type != ENTITY_HEDGE and entity_type != ENTITY_TREASURE:
		entity_type = get_entity_type()
	if drone_id == 0:
		MAZE_STARTING_GOLD = num_items(ITEM_GOLD)
		MAZE_START_TIME = get_time()
	if get_pos_x() + get_pos_y() * maze_size != root_tile:
		mz_seek(root_tile, False)
	return mz_explore_edges(drone_id, start_tile_owners, maze_size, substance_cost, gold_goal, drone_id == 0)
def mz_exp_worker(drone_id, start_tiles, maze_size, substance_cost, gold_goal):
	start_tile_owners = mz_sto(start_tiles)
	root_tile = start_tiles[drone_id]
	go_n(root_tile % maze_size, root_tile // maze_size, maze_size)
	entity_type = get_entity_type()
	while entity_type != ENTITY_HEDGE and entity_type != ENTITY_TREASURE:
		entity_type = get_entity_type()
	return mz_explore_edges(drone_id, start_tile_owners, maze_size, substance_cost, gold_goal, False)
def mz_merge_ext(adj, dp, pd, order, cnt, el, dk):
	if not el:
		return False
	c0 = el[0][0]
	if c0 not in adj:
		adj[c0] = []
	has_sc = False
	q = []
	oa = order.append
	qa = q.append
	for c, nc, rd, fd in el:
		ac = adj[c]
		if nc not in adj:
			adj[nc] = [c]
			ac.append(nc)
			if c in dp:
				dp[nc] = dp[c] + 1
				pd[nc] = rd, fd, c
				oa((nc, c))
				cnt[nc] = 1
		elif nc not in ac:
			ac.append(nc)
			adj[nc].append(c)
			has_sc = True
			if c in dp:
				if nc not in dp:
					dp[nc] = dp[c] + 1
					pd[nc] = rd, fd, c
					oa((nc, c))
					cnt[nc] = 1
					qa(nc)
			elif nc in dp:
				dp[c] = dp[nc] + 1
				pd[c] = fd, rd, nc
				oa((c, nc))
				cnt[c] = 1
				if len(ac) > 1:
					qa(c)
	if q:
		for x in q:
			dx = dp[x] + 1
			for y in adj[x]:
				if y not in dp:
					dp[y] = dx
					ry, fy = dk[y - x]
					pd[y] = ry, fy, x
					oa((y, x))
					cnt[y] = 1
					qa(y)
	return has_sc
def mz_wait_and_solve(r0, hs_sc, n, cost, goal):
	adj, dp, pd, order, cnt, cur, mh0 = r0
	dk = {n: (South, North), 1: (West, East), -n: (North, South), -1: (East, West)}
	has_sc = False
	pend = []
	for hp in hs_sc:
		pend.append(hp[0])
	pend += mh0
	lt1 = {}
	while pend:
		for h in pend:
			if has_finished(h):
				next_p = []
				for h2 in pend:
					if has_finished(h2):
						res = wait_for(h2)
						if res:
							el, mh = res
							if mz_merge_ext(adj, dp, pd, order, cnt, el, dk):
								has_sc = True
							if mh:
								next_p += mh
					else:
						next_p.append(h2)
				pend = next_p
				lt1 = {}
				break
		if not pend:
			break
		t = measure()
		if not t:
			continue
		if t in lt1:
			continue
		lt1 = {t: 1}
		tx, ty = t
		tc = tx + ty * n
		if tc in dp:
			a = cur
			b = tc
			df = dp[a] - dp[b]
			up = []
			dn = None
			if df > 0:
				for iter_idx in range(df):
					rd, fd, a = pd[a]
					up.append((rd, a))
			elif df < 0:
				for iter_idx in range(-df):
					rd, fd, pb = pd[b]
					dn = fd, b, dn
					b = pb
			while a != b:
				rd, fd, a = pd[a]
				up.append((rd, a))
				rd, fd, pb = pd[b]
				dn = fd, b, dn
				b = pb
			while dn:
				mv, nc, dn = dn
				up.append((mv, nc))
			rem_st = len(up)
			for mv, nc in up:
				if measure() not in lt1:
					break
				if rem_st > 3:
					abt = True
					for h0 in pend:
						if not has_finished(h0):
							abt = False
							break
					if abt:
						break
				rem_st -= 1
				move(mv)
				cur = nc
			if cur == tc and measure() in lt1 and num_items(ITEM_GOLD) < goal:
				use_item(ITEM_WEIRD_SUBSTANCE, cost)
	return adj, dp, pd, order, cnt, cur, has_sc
def mz_finalize_merged(st_m, n, cost, goal):
	global MAZE_SIZE
	global DIR_TILE_INDEX_OFFSET
	global MAZE_OPEN_NEIGHBORS
	global MAZE_TILE_OWNER
	global MAZE_HAS_SHORTCUT_WALL
	global MAZE_WALLS_TO_CHECK
	global MAZE_PATHS_NEED_REBUILD
	global MAZE_SHORTEST_PATHS
	global MAZE_PARENT_DIR
	global MAZE_TILE_DEPTH
	global MAZE_ROOT_TILE
	global MAZE_WAITING_TILE
	global MAZE_CURRENT_TILE
	global MAZE_BRANCH_SIZES
	global MAZE_TILE_VISIT_ORDER
	global MAZE_MAP_IS_COMPLETE
	adj, dp, pd, order, cnt, cur, has_sc = st_m
	MAZE_SIZE = n
	DIR_TILE_INDEX_OFFSET = [n, 1, -n, -1]
	root = order[0][0]
	for x, px in order[:0:-1]:
		cnt[px] += cnt[x]
	MAZE_OPEN_NEIGHBORS = adj
	MAZE_TILE_OWNER = dp
	MAZE_HAS_SHORTCUT_WALL = has_sc
	MAZE_WALLS_TO_CHECK = {}
	MAZE_PATHS_NEED_REBUILD = True
	MAZE_SHORTEST_PATHS = {}
	MAZE_PARENT_DIR = pd
	MAZE_TILE_DEPTH = dp
	MAZE_ROOT_TILE = root
	MAZE_WAITING_TILE = root
	MAZE_CURRENT_TILE = cur
	MAZE_BRANCH_SIZES = cnt
	global MAZE_INIT_ORD
	global MAZE_INIT_P4
	global MAZE_VOR8
	global MAZE_VOR8_ST
	global MAZE_VOR8_TMP
	MAZE_INIT_ORD = order
	MAZE_INIT_P4 = None
	MAZE_VOR8 = None
	MAZE_VOR8_ST = 0
	MAZE_VOR8_TMP = None
	MAZE_TILE_VISIT_ORDER = order
	MAZE_MAP_IS_COMPLETE = True
def mz_splitq_m(goal, per, cost, g0, park, q, keep_md):
	global MAZE_TILE_OWNER
	global MAZE_SPAWNED_HELPER_DRONE
	global MAZE_MIDRUN_BUY_GOLD
	global MAZE_MY_DRONE_ID
	global MAZE_KNOWN_MAX_DRONES
	global MAZE_ROOT_TILE
	global MAZE_TILE_VISIT_ORDER
	global MAZE_INIT_P4
	n = MAZE_SIZE
	pd = MAZE_PARENT_DIR
	root = MAZE_ROOT_TILE
	ord_l = MAZE_TILE_VISIT_ORDER
	own_ok = True
	while q > 1:
		f = max_drones() - num_drones() + 1
		if q > f:
			q = f
			if q <= 1:
				break
		if len(ord_l) < 2:
			break
		best, sub_ord, bj, root, rest_ord, sub = mz12_vcut(ord_l, MAZE_BRANCH_SIZES, pd, root, q, None, 0, n)
		if n == 12 and keep_md:
			_np4 = []
			_nstk = []
			if MAZE_INIT_P4 != None:
				_ip4, _istk = MAZE_INIT_P4
				_np4 = list(_ip4)
				for _sr, _sol, _sq in _istk:
					if _sr != root:
						_nstk.append((_sr, _sol, _sq))
			for _nr, _nol, _nq in ((best, sub_ord, bj), (root, rest_ord, q - bj)):
				if _nq == 1:
					_np4.append((_nr, _nol))
				else:
					_nstk.append((_nr, _nol, _nq))
			MAZE_INIT_P4 = _np4, _nstk
		side = True
		if q == 2:
			ts2 = measure()
			if ts2:
				t2x, t2y = ts2
				if t2x + t2y * n in sub:
					side = False
		elif MAZE_CURRENT_TILE in sub:
			side = False
		if side:
			if bj == 1:
				MAZE_TILE_OWNER = sub
			else:
				MAZE_TILE_OWNER = None
			MAZE_TILE_VISIT_ORDER = sub_ord
			MAZE_ROOT_TILE = best
			j_kid = bj
		else:
			MAZE_TILE_OWNER = None
			MAZE_TILE_VISIT_ORDER = rest_ord
			j_kid = q - bj
		k_buy = MAZE_MIDRUN_BUY_GOLD
		k_me = MAZE_MY_DRONE_ID
		k_md = MAZE_KNOWN_MAX_DRONES
		MAZE_MIDRUN_BUY_GOLD = 0
		MAZE_MY_DRONE_ID = 1
		if not keep_md:
			MAZE_KNOWN_MAX_DRONES = 0
		w = MAZE_SPAWNED_HELPER_DRONE
		MAZE_SPAWNED_HELPER_DRONE = None
		h = spawn_drone(mz_kidq_m, goal, per, cost, g0, park, j_kid, w, keep_md)
		MAZE_MIDRUN_BUY_GOLD = k_buy
		MAZE_MY_DRONE_ID = k_me
		MAZE_KNOWN_MAX_DRONES = k_md
		MAZE_ROOT_TILE = root
		if not h:
			MAZE_SPAWNED_HELPER_DRONE = w
			MAZE_TILE_VISIT_ORDER = ord_l
			own_ok = False
			break
		MAZE_SPAWNED_HELPER_DRONE = h
		if side:
			ord_l = rest_ord
			MAZE_TILE_VISIT_ORDER = rest_ord
			q -= bj
			own_ok = False
		else:
			MAZE_TILE_OWNER = sub
			ord_l = sub_ord
			MAZE_TILE_VISIT_ORDER = sub_ord
			MAZE_ROOT_TILE = best
			root = best
			q = bj
			own_ok = True
	if not own_ok:
		fo = {}
		for fx, loc_px in ord_l:
			fo[fx] = True
		MAZE_TILE_OWNER = fo
	mz_park()
def mz_serve_r(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park):
	global MAZE_KNOWN_MAX_DRONES
	global MAZE_RACE_DISTANCE
	global MAZE_WAITING_TILE
	global MAZE_SHORTEST_PATHS
	global MAZE_PATHS_NEED_REBUILD
	global MAZE_SPAWNED_HELPER_DRONE
	global MAZE_MIDRUN_BUY_GOLD
	global MAZE_MY_DRONE_ID
	serve_status = mz_serve3(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park)
	while serve_status >= 3:
		did_fast = False
		if serve_status == 3:
			if MAZE_SIZE == 12 and MAZE_VOR8 == None and MAZE_INIT_ORD:
				mz12_step_vor8(None, 0)
			spent_gold = MAZE_MIDRUN_SPENT_GOLD
			gold_goal -= spent_gold
			starting_gold -= spent_gold
			MAZE_KNOWN_MAX_DRONES = 0
			MAZE_RACE_DISTANCE = 4
			if MAZE_SIZE == 12 and MAZE_VOR8 != None and MAZE_ROOT_TILE in MAZE_VOR8[4] and num_drones() < max_drones():
				_h2i, _o8, _ot8, _os8, _p4p = MAZE_VOR8
				_ha, _hb = _p4p[MAZE_ROOT_TILE]
				_ts2 = measure()
				_myh = _ha
				_kh = _hb
				if _ts2 and _ts2 not in _ot8[_h2i[_ha]] and (_ts2 and _ts2 in _ot8[_h2i[_hb]] or MAZE_CURRENT_TILE == _hb):
					_myh = _hb
					_kh = _ha
				_kb = MAZE_MIDRUN_BUY_GOLD
				_km = MAZE_MY_DRONE_ID
				_w0 = MAZE_SPAWNED_HELPER_DRONE
				MAZE_MIDRUN_BUY_GOLD = 0
				MAZE_MY_DRONE_ID = 1
				MAZE_SPAWNED_HELPER_DRONE = None
				MAZE_WAITING_TILE = _kh
				MAZE_PATHS_NEED_REBUILD = True
				MAZE_SHORTEST_PATHS = {}
				_h0 = spawn_drone(mz_kidq_m, gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park, 0, _w0, False)
				MAZE_MIDRUN_BUY_GOLD = _kb
				MAZE_MY_DRONE_ID = _km
				if _h0:
					MAZE_SPAWNED_HELPER_DRONE = _h0
					MAZE_WAITING_TILE = _myh
					did_fast = True
				else:
					MAZE_SPAWNED_HELPER_DRONE = _w0
		if not did_fast:
			mz_splitq_m(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park, 2, False)
		serve_status = mz_serve3(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park)
	return serve_status, gold_goal
def mz_kidq_m(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park, remaining_drones, prev_helper_handle, keep_max_drones):
	global MAZE_KNOWN_MAX_DRONES
	global MAZE_TILE_OWNER
	if not keep_max_drones:
		MAZE_KNOWN_MAX_DRONES = 0
	if remaining_drones > 1:
		mz_splitq_m(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park, remaining_drones, keep_max_drones)
	elif remaining_drones == 1:
		if MAZE_TILE_OWNER == None:
			fo = {}
			for fx, loc_px in MAZE_TILE_VISIT_ORDER:
				fo[fx] = True
			MAZE_TILE_OWNER = fo
		mz_park()
	serve_status = mz_serve_r(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park)[0]
	if MAZE_SPAWNED_HELPER_DRONE:
		wait_for(MAZE_SPAWNED_HELPER_DRONE)
	if prev_helper_handle:
		wait_for(prev_helper_handle)
	return serve_status
def mz_explore3(si):
	global MAZE_PARENT_DIR
	global MAZE_TILE_DEPTH
	global MAZE_TILE_OWNER
	global MAZE_ROOT_TILE
	global MAZE_WAITING_TILE
	global MAZE_CURRENT_TILE
	global MAZE_SHORTEST_PATHS
	global MAZE_OPEN_NEIGHBORS
	global MAZE_WALLS_TO_CHECK
	global MAZE_HAS_SHORTCUT_WALL
	global MAZE_PATHS_NEED_REBUILD
	n = MAZE_SIZE
	global DIR_TILE_INDEX_OFFSET
	DIR_TILE_INDEX_OFFSET = [n, 1, -n, -1]
	c = get_pos_x() + get_pos_y() * n
	root = c
	rx0 = c % n
	rlo = c - rx0
	rhi = rlo + n
	rpar = (rx0 + c // n) % 2
	if get_entity_type() == ENTITY_TREASURE:
		if num_items(ITEM_GOLD) < MAZE_GOLD_GOAL:
			use_item(ITEM_WEIRD_SUBSTANCE, MAZE_SUBSTANCE_COST)
	pd = {c: (North, North, c)}
	dp = {}
	for sc in si:
		dp[sc] = -1
	dp[c] = 0
	own = {c: True}
	ac = []
	adj = {c: ac}
	ro = None
	cnt = {c: 1}
	stk = None
	os = [], [], [], []
	es = []
	for _k, _dk, _f, _r in ((0, n, North, South), (1, 1, East, West), (2, -n, South, North), (3, -1, West, East)):
		es.append((_f, _dk, _r, (_k, _dk, _f, _r, os[(_k + 2) % 4])))
	for _k in range(4):
		for _j in range(4):
			if _j != _k:
				os[_k].append(es[_j])
	ks = None
	pending = 0
	for fd, dk, rd, dt in es:
		if can_move(fd):
			nc = c + dk
			if nc in si or get_ground_type(fd) == GROUND_SOIL:
				pd[nc] = rd, fd, c
				dp[nc] = 1
				ac.append(nc)
				adj[nc] = [c]
			else:
				ks = dt, ks
				pending += 1
	nd = 0
	fk = 0
	cap16 = False
	def_e = []
	xlo = rx0 - 2
	xhi = rx0 + 2
	ylo = rlo - 2 * n
	yhi = rhi + 2 * n
	if len(si) == 16:
		fk = 1
		cap16 = True
	sk1 = {}
	loc_tc = -1
	cur_di = None
	cur_nc = 0
	while True:
		if cur_di:
			di = cur_di
			k, dk, fd, rd, b = di
			nc = cur_nc
			cur_di = None
		else:
			if not pending:
				if not def_e:
					break
				if cap16:
					cap16 = False
				fnd_d = False
				while def_e:
					du, ddi = def_e.pop()
					dnc = du + ddi[1]
					if dnc in dp:
						continue
					if c != du:
						_free_slot_15(c, du, dp, pd)
						c = du
						ac = adj[c]
						nd = dp[c]
					stk = None
					ks = None
					cur_di = ddi
					cur_nc = dnc
					fnd_d = True
					break
				if fnd_d:
					continue
				break
			if ks:
				di, ks = ks
				pending -= 1
				k, dk, fd, rd, b = di
				nc = c + dk
			else:
				rd, c, ac, ks, stk = stk
				move(rd)
				nd -= 1
				continue
		if nc in dp:
			continue
		if cap16:
			if ylo <= nc < yhi:
				if not xlo <= nc % n <= xhi:
					def_e.append((c, di))
					continue
			else:
				def_e.append((c, di))
				continue
		if get_ground_type(fd) == GROUND_SOIL:
			pd[nc] = rd, fd, c
			dp[nc] = nd + 1
			ac.append(nc)
			adj[nc] = [c]
			continue
		tm = measure()
		if tm not in sk1:
			sk1 = {tm: 1}
			if tm:
				tc = tm[0] + tm[1] * n
				loc_tc = tc
				if tc in own:
					if fk:
						cur_f = c
						while tc in own:
							x = cur_f
							y = tc
							up = []
							down = []
							df = dp[x] - dp[y]
							if df > 0:
								for iter_idx in range(df):
									rx, fx, x = pd[x]
									up.append((rx, x))
							elif df < 0:
								for iter_idx in range(-df):
									ny = y
									ry, fy, y = pd[y]
									down.append((fy, ny))
							while x != y:
								rx, fx, x = pd[x]
								up.append((rx, x))
								ny = y
								ry, fy, y = pd[y]
								down.append((fy, ny))
							abt_f = False
							for mv_f, nx_f in up:
								move(mv_f)
								cur_f = nx_f
								if measure() != tm:
									abt_f = True
									break
							if not abt_f:
								for mv_f, nx_f in down[::-1]:
									move(mv_f)
									cur_f = nx_f
									if measure() != tm:
										abt_f = True
										break
							if not abt_f and get_entity_type() == ENTITY_TREASURE:
								if num_items(ITEM_GOLD) < MAZE_GOLD_GOAL:
									use_item(ITEM_WEIRD_SUBSTANCE, MAZE_SUBSTANCE_COST)
							tm = measure()
							sk1 = {tm: 1}
							if not tm:
								loc_tc = -1
								break
							tc = tm[0] + tm[1] * n
							loc_tc = tc
						if cur_f != c:
							_free_slot_15(cur_f, c, dp, pd)
					elif tc == c:
						if get_entity_type() == ENTITY_TREASURE:
							if num_items(ITEM_GOLD) < MAZE_GOLD_GOAL:
								use_item(ITEM_WEIRD_SUBSTANCE, MAZE_SUBSTANCE_COST)
			else:
				loc_tc = -1
		move(fd)
		if nc == loc_tc:
			if get_entity_type() == ENTITY_TREASURE:
				if num_items(ITEM_GOLD) < MAZE_GOLD_GOAL:
					use_item(ITEM_WEIRD_SUBSTANCE, MAZE_SUBSTANCE_COST)
		if get_ground_type() == GROUND_SOIL:
			pd[nc] = rd, fd, c
			dp[nc] = nd + 1
			ac.append(nc)
			adj[nc] = [c]
			move(rd)
			continue
		stk = rd, c, ac, ks, stk
		nd += 1
		ac.append(nc)
		ac = [c]
		adj[nc] = ac
		own[nc] = True
		ro = nc, c, ro
		cnt[nc] = 1
		pd[nc] = rd, fd, c
		c = nc
		dp[c] = nd
		k1 = None
		k2 = None
		k3 = None
		for f0, dk0, r0, dt in b:
			if can_move(f0):
				nc0 = c + dk0
				if nc0 not in dp:
					if get_ground_type(f0) == GROUND_SOIL:
						pd[nc0] = r0, f0, c
						dp[nc0] = nd + 1
						ac.append(nc0)
						adj[nc0] = [c]
					elif k1:
						if k2:
							k3 = dt
						else:
							k2 = dt
					else:
						k1 = dt
						nc1 = nc0
				elif dp[nc0] < 0:
					pd[nc0] = r0, f0, c
					dp[nc0] = nd + 1
					ac.append(nc0)
					adj[nc0] = [c]
		if k1:
			if nd % 2 == rpar:
				if get_ground_type() != GROUND_SOIL:
					till()
			if k2:
				cx = c % n
				nks = None
				nks2 = None
				if k3:
					cl = k1, k2, k3
					pending += 3
				else:
					cl = k1, k2
					pending += 2
				for dt in cl:
					k0, dk0, f0, r0, b0 = dt
					if not k0:
						if c < rlo:
							nks2 = dt, nks2
						else:
							nks = dt, nks
					elif k0 == 1:
						if cx < rx0:
							nks2 = dt, nks2
						else:
							nks = dt, nks
					elif k0 == 2:
						if c >= rhi:
							nks2 = dt, nks2
						else:
							nks = dt, nks
					elif cx > rx0:
						nks2 = dt, nks2
					else:
						nks = dt, nks
				if nks2:
					if not nks:
						nks = nks2
					else:
						x0, r1 = nks2
						if r1:
							x1, r2 = r1
							nks = x0, (x1, nks)
						else:
							nks = x0, nks
				ks = nks
			else:
				ks = None
				cur_di = k1
				cur_nc = nc1
		elif pending:
			rd, c, ac, ks, stk = stk
			move(rd)
			nd -= 1
	for sc in si:
		if dp[sc] < 0:
			dp.pop(sc)
	half = len(own) // 2
	park = root
	while ro:
		x, px, ro = ro
		cx = cnt[x]
		if cx > half:
			park = x
			break
		cnt[px] += cx
	MAZE_OPEN_NEIGHBORS = adj
	MAZE_TILE_OWNER = own
	MAZE_HAS_SHORTCUT_WALL = False
	MAZE_WALLS_TO_CHECK = {}
	MAZE_PATHS_NEED_REBUILD = True
	MAZE_SHORTEST_PATHS = {}
	MAZE_PARENT_DIR = pd
	MAZE_TILE_DEPTH = dp
	MAZE_ROOT_TILE = root
	MAZE_WAITING_TILE = park
	MAZE_CURRENT_TILE = c
DM_ST = [-1, None, 0, ((0, 0), (0, 11), (11, 11), (11, 0)), None, None]
def _free_slot_14(wk, brk, paths, race, own_t, d2mv, fast_p, race_p, pend_wk, med_st, can_med):
	global MAZE_HAS_SHORTCUT_WALL
	if not med_st and can_med:
		med_st = 1
	if brk or measure() in own_t:
		pend_wk += wk
		MAZE_HAS_SHORTCUT_WALL = True
		return med_st, None, False
	pr = mz_relax_bfs(wk, paths, race, own_t, d2mv, fast_p, race_p)
	if pr:
		pend_wk += wk
	return med_st, pr, True
def _free_slot_15(xx, yy, dp, pd):
	dxx = dp[xx]
	dyy = dp[yy]
	ddn = []
	while dxx > dyy:
		rx, fx, xx = pd[xx]
		move(rx)
		dxx -= 1
	while dyy > dxx:
		ry_, fy, yy = pd[yy]
		ddn.append(fy)
		dyy -= 1
	while xx != yy:
		rx, fx, xx = pd[xx]
		move(rx)
		ry_, fy, yy = pd[yy]
		ddn.append(fy)
	for mv_d in ddn[::-1]:
		move(mv_d)
CACTUS_MIDBATCH_UNLOCKS = (Unlocks.Dinosaurs, 1), (Unlocks.Dinosaurs, 2), (Unlocks.Dinosaurs, 3), (Unlocks.Dinosaurs, 4), (Unlocks.Mazes, 4), (Unlocks.Dinosaurs, 5)
PUMPKIN_16_DRONE_TILE_ORDER = 15, 0, 11, 9, 2, 5, 6, 10, 13, 4, 1, 8, 3, 12, 7, 14

UNLOCK_PLAN = (
 (UNLOCK_PUMPKINS, 1),
 (UNLOCK_EXPAND, 5),
 (UNLOCK_TREES, 4),
 (UNLOCK_MEGAFARM, 2),
 (UNLOCK_CARROTS, 4),
 (UNLOCK_PUMPKINS, 2),
 (UNLOCK_POLYCULTURE, 1),
 (UNLOCK_GRASS, 5),
 (UNLOCK_TREES, 5),
 (Unlocks.Watering, 5),
 (UNLOCK_CARROTS, 5),
 (Unlocks.Watering, 6),
 (UNLOCK_PUMPKINS, 3),
 (UNLOCK_PUMPKINS, 4),
 (UNLOCK_EXPAND, 6),
 (UNLOCK_CACTUS, 1),
 (UNLOCK_CACTUS, 2),
 (Unlocks.Mazes, 2),
 (Unlocks.Mazes, 3),
 (UNLOCK_MEGAFARM, 3),
 (UNLOCK_MEGAFARM, 4),
)
ur_m_OFFSETS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
ur_m_DIRECTIONS = [North, East, South, West]
ur_m_BACKS = [South, West, North, East]
def ur_d_move_to(tx, ty, size):
    dx = (tx - get_pos_x()) % size
    dy = (ty - get_pos_y()) % size
    horizontal = East
    vertical = North
    if dx > size // 2:
        dx = size - dx
        horizontal = West
    if dy > size // 2:
        dy = size - dy
        vertical = South
    for _ in range(dx):
        if not move(horizontal):
            return False
    for _ in range(dy):
        if not move(vertical):
            return False
    return True
def ur_worker_block(group, groups, size):
    columns = 4
    rows = groups // columns
    x = group % columns
    y = group // columns
    return x * size // columns, (x + 1) * size // columns, y * size // rows, (y + 1) * size // rows
def ur_set_size(target_size):
    if get_world_size() != target_size:
        set_world_size(target_size)
def ur_power_stock(goal):
    if num_items(Items.Power) >= goal:
        return True
    ur_set_size(12)
    clear()
    size = get_world_size()
    global SUNFLOWER_POWER_TARGET
    for _ in range(4):
        if num_items(Items.Power) >= goal:
            return True
        SUNFLOWER_POWER_TARGET = goal
        power_round()
        SUNFLOWER_POWER_TARGET = 0
        if UR_TRACE:
            quick_print("ur_power_round_done", get_time(), num_items(Items.Power))
    return num_items(Items.Power) >= goal
def ur_gold_16(goal):
    if num_items(Items.Gold) >= goal:
        return True
    ur_set_size(12)
    clear()
    size = get_world_size()
    mult = 2 ** (num_unlocked(Unlocks.Mazes) - 1)
    treasure = size * size * mult
    for _ in range(4):
        cur = num_items(Items.Gold)
        if cur >= goal:
            return True
        count = min(300, (goal - cur + treasure - 1) // treasure)
        weird = (count + 2) * size * mult
        if num_items(Items.Weird_Substance) < weird:
            _wd = drones()
            fan(wsub_job, 0, _wd, _wd, weird)
        if num_items(Items.Power) < 160:
            if not ur_power_stock(420):
                return False
        maze_round(size, goal)
    return num_items(Items.Gold) >= goal
def ur_need(item, goal):
    if num_items(item) >= goal:
        return True
    if UR_TRACE:
        quick_print("underground_reset_collect", item, goal, get_time())
    if item == Items.Carrot:
        ur_set_size(12)
        clear()
        carrots_for(goal)
        return num_items(Items.Carrot) >= goal
    if item == Items.Pumpkin:
        ur_set_size(12)
        clear()
        farm(ITEM_PUMPKIN, goal)
        return num_items(Items.Pumpkin) >= goal
    if item == Items.Hay or item == Items.Wood:
        ur_set_size(12)
        clear()
        mixed_round(({item: goal}, {item: goal}, {item: goal}, 0))
        return num_items(item) >= goal
    if item == Items.Quartz:
        return ur_quartz_parallel_v7(goal)
    if item == Items.Iron and num_unlocked(Unlocks.Prospecting) > 0:
        return ur_iron_parallel_v6(goal)
    if item == Items.Coal:
        return ur_c_hour_coal(goal)
    if item == Items.Block or item == Items.Iron:
        return ur_mine_parallel(item, goal)
    if item == Items.Rice:
        ur_rice_stock_fast(goal)
    elif item == Items.Bamboo:
        ur_set_size(12)
        if goal <= 500:
            if ur_bamboo_small(goal):
                return True
        if num_unlocked(Unlocks.Bamboo) < 4:
            if num_items(Items.Mushroom) < 100:
                if not ur_need(Items.Mushroom, 100):
                    return False
            if not ur_need(Items.Rice, 1390):
                return False
            ur_bamboo_stock_late(goal, 12)
            return num_items(Items.Bamboo) >= goal
        factor = 2 ** (num_unlocked(Unlocks.Bamboo) - 1)
        reserve = 132 * factor
        if not ur_need(Items.Rice, reserve):
            return False
        ur_bamboo_stock(goal)
    elif item == Items.Gold:
        return ur_gold_16(goal)
    elif item == Items.Mushroom:
        if num_unlocked(Unlocks.Mining) >= 8 and num_unlocked(Unlocks.Dynamite) == 0:
            goal = max(goal, 580)
        ur_mushroom_stock_jh(goal)
    elif item == Items.Dynamite:
        ur_dynamite_stock_fast(goal)
    else:
        return False
    return num_items(item) >= goal
def ur_jh_shaft(tx, ty, target_z, stop_ground, allow_blast, deadline):
    workers = max_drones()
    return ur_jh_tree(0, workers, workers, tx, ty, target_z, stop_ground, allow_blast, deadline)
def ur_jh_tree(lo, hi, workers, tx, ty, target_z, stop_ground, allow_blast, deadline):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_jh_tree, mid, hi, workers, tx, ty, target_z, stop_ground, allow_blast, deadline)
        if h == None:
            break
        handles.append(h)
        hi = mid
    ok = ur_jh_shaft_worker(lo, workers, tx, ty, target_z, stop_ground, allow_blast, deadline)
    for h in handles:
        if not wait_for(h):
            ok = False
    return ok
def ur_jh_shaft_worker(w, workers, tx, ty, target_z, stop_ground, allow_blast, deadline):
    size = get_world_size()
    if not ur_d_move_to(tx, ty, size):
        return False
    fired = 0
    stall = 0
    last_z = 1
    seen_full = False
    while True:
        if get_time() >= deadline:
            return False
        nd = num_drones()
        if nd >= workers - 1:
            seen_full = True
        elif seen_full and nd < workers - 2:
            return True
        g = get_ground_type()
        if stop_ground != None and g == stop_ground:
            return True
        z = get_pos_z()
        if z <= target_z:
            return True
        h = get_hardness()
        if h >= 10000000:
            return True
        if stop_ground != None:
            use_ring = False
            if stop_ground == Grounds.Dynamite:
                off_r = (-z) % 112
                if (off_r >= 46 and off_r < 64) or (off_r >= 78 and off_r < 96):
                    use_ring = True
            elif stop_ground == Grounds.Mushroom:
                if z <= -30:
                    use_ring = True
            if use_ring:
                if (-z) % workers != w:
                    if z == last_z:
                        stall += 1
                        if stall < 240:
                            continue
                    else:
                        last_z = z
                        stall = 0
                        continue
                stall = 0
                last_z = z
        if allow_blast and fired < 400 and g != Grounds.Soot:
            if num_items(Items.Dynamite) > 400 and h >= 2:
                off = (-z) % 112
                do_b = False
                if (w % 4 == 0) and (off >= 97 or off < 26):
                    do_b = True
                elif w == 0 and ((off >= 26 and off < 35) or (off >= 64 and off < 67)):
                    do_b = True
                if do_b:
                    if use_item(Items.Dynamite):
                        fired += 1
                        continue
        if not dig():
            return False
def ur_blast_express(tx, ty, target_z, deadline):
    workers = min(12, max_drones())
    return ur_blast_tree(0, workers, tx, ty, target_z, deadline)
def ur_blast_tree(lo, hi, tx, ty, target_z, deadline):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_blast_tree, mid, hi, tx, ty, target_z, deadline)
        if h == None:
            break
        handles.append(h)
        hi = mid
    ok = ur_blast_worker(tx, ty, target_z, deadline)
    for h in handles:
        if not wait_for(h):
            ok = False
    return ok
def ur_blast_worker(tx, ty, target_z, deadline):
    size = get_world_size()
    if not ur_d_move_to(tx, ty, size):
        return False
    while True:
        if get_time() >= deadline:
            return False
        if get_pos_z() <= target_z or get_hardness() >= 10000000:
            return True
        if num_items(Items.Dynamite) < 500:
            return True
        if not use_item(Items.Dynamite):
            return False
def ur_mine_parallel(item, goal):
    ur_set_size(12)
    deadline = min(6900, get_time() + 1800)
    layers = 64
    workers = max_drones()
    for cycle in range(64):
        if num_items(item) >= goal:
            return True
        if get_time() > deadline:
            return False
        clear()
        if not ur_mine_tree(0, workers, workers, layers, item, goal, deadline):
            return False
    return num_items(item) >= goal
def ur_mine_tree(lo, hi, workers, layers, item, goal, deadline):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_mine_tree, mid, hi, workers, layers, item, goal, deadline)
        if h == None:
            break
        handles.append(h)
        hi = mid
    ok = ur_mine_block_worker(lo, workers, layers, item, goal, deadline)
    for h in handles:
        if not wait_for(h):
            ok = False
    return ok
def ur_mine_block_worker(w, workers, layers, item, goal, deadline):
    size = get_world_size()
    x0, x1, y0, y1 = ur_worker_block(w, workers, size)
    # Dig vertically in each cell of own 3x3 while ground is soft (hardness <= 2 and z > -16) -> ZERO move() overhead per block!
    for y in range(y0, y1):
        for offset in range(x1 - x0):
            if num_items(item) >= goal:
                return True
            if get_time() > deadline:
                return False
            x = x0 + offset
            if (y - y0) % 2 != 0:
                x = x1 - 1 - offset
            if not ur_d_move_to(x, y, size):
                return False
            while get_pos_z() > -16 and get_hardness() <= 2:
                if num_items(item) >= goal:
                    return True
                if get_time() > deadline:
                    return False
                if not dig():
                    return False
    # If still needed, dig deeper layers in own 3x3
    for y in range(y0, y1):
        for offset in range(x1 - x0):
            if num_items(item) >= goal:
                return True
            if get_time() > deadline:
                return False
            x = x0 + offset
            if (y - y0) % 2 != 0:
                x = x1 - 1 - offset
            if not ur_d_move_to(x, y, size):
                return False
            while get_pos_z() > -32 and get_hardness() < 10000000:
                if num_items(item) >= goal:
                    return True
                if get_time() > deadline:
                    return False
                if not dig():
                    return False
    return True
def ur_rice_stock_fast(goal):
    ur_set_size(12)
    size = get_world_size()
    workers = max_drones()
    deadline = min(6900, get_time() + 1800)
    rice_yield = 2 ** (num_unlocked(Unlocks.Rice) - 1)
    for batch in range(32):
        if num_items(Items.Rice) >= goal:
            if UR_TRACE:
                quick_print("rice_done", True, batch, get_time(), num_items(Items.Rice))
            return
        clear()
        need_cells = (goal - num_items(Items.Rice) + rice_yield - 1) // rice_yield
        per_drone = (need_cells + workers - 1) // workers + 1
        if not ur_rice_tree(0, workers, workers, size, goal, per_drone, deadline):
            return
def ur_rice_tree(lo, hi, workers, size, goal, per_drone, deadline):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_rice_tree, mid, hi, workers, size, goal, per_drone, deadline)
        if h == None:
            break
        handles.append(h)
        hi = mid
    ok = ur_r_clay_worker(lo, workers, size, goal, per_drone, deadline)
    for h in handles:
        if not wait_for(h):
            ok = False
    return ok
def ur_r_clay_worker(w, workers, size, goal, per_drone, deadline):
    x0, x1, y0, y1 = ur_worker_block(w, workers, size)
    ml = num_unlocked(Unlocks.Mining)
    if ml <= 3 or ml >= 5:
        qx = ((w % 4) // 2) * 6 + 2
        qy = ((w // 4) // 2) * 6 + 2
        role = (w % 2) + 2 * ((w // 4) % 2)
        if not ur_d_move_to(qx, qy, size):
            return False
        stall = 0
        lz = 1
        while True:
            g0 = get_ground_type()
            if g0 == Grounds.Clay or g0 == Grounds.Rock:
                break
            z = get_pos_z()
            if z <= -14 or get_time() > deadline:
                break
            if (-z) % 4 == role:
                if not dig():
                    return False
                stall = 0
                lz = z
            else:
                if z == lz:
                    stall += 1
                    if stall > 40:
                        if not dig():
                            return False
                        stall = 0
                else:
                    lz = z
                    stall = 0
    planted = []
    planted_total = 0
    layer1_cap = min((x1 - x0) * (y1 - y0), per_drone)
    if not ur_d_move_to(x0, y0, size):
        return False
    idx = 0
    for dy in range(y1 - y0):
        yy = y0 + dy
        rev = (dy % 2) != 0
        for ox in range(x1 - x0):
            if idx >= layer1_cap:
                break
            if num_items(Items.Rice) >= goal:
                return True
            if rev:
                xx = x1 - 1 - ox
            else:
                xx = x0 + ox
            idx += 1
            ground = get_ground_type()
            digs = 0
            while ground != Grounds.Clay and ground != Grounds.Rock and digs < 32:
                if get_time() > deadline or not dig():
                    return False
                ground = get_ground_type()
                digs += 1
            if ground == Grounds.Clay:
                if not plant(Entities.Rice):
                    return False
                w_lv = get_water()
                w_inv = num_items(Items.Water)
                if w_inv >= 160:
                    if w_lv < 0.75:
                        need_w = ((1.0 - w_lv) * 4) // 1
                        if need_w > 0:
                            use_item(Items.Water, need_w)
                elif w_inv >= 24:
                    if w_lv < 0.50:
                        use_item(Items.Water, 1)
                planted.append((xx, yy))
                planted_total += 1
            if idx < layer1_cap:
                if ox + 1 < x1 - x0:
                    if rev:
                        if not move(West):
                            return False
                    else:
                        if not move(East):
                            return False
                elif dy + 1 < y1 - y0:
                    if not move(North):
                        return False
    while planted and get_time() < deadline:
        retry = []
        for cx, cy in planted:
            if num_items(Items.Rice) >= goal:
                return True
            if not ur_d_move_to(cx, cy, size):
                return False
            if get_entity_type() != Entities.Rice:
                continue
            if can_harvest():
                if not harvest():
                    return False
                if num_items(Items.Rice) >= goal:
                    return True
                if planted_total < per_drone and get_pos_z() > -31:
                    if dig() and get_ground_type() == Grounds.Clay:
                        if plant(Entities.Rice):
                            w_lv = get_water()
                            if w_lv < 0.75:
                                need_w = ((1.0 - w_lv) * 4) // 1
                                if need_w > 0 and num_items(Items.Water) >= need_w + 12:
                                    use_item(Items.Water, need_w)
                            retry.append((cx, cy))
                            planted_total += 1
            else:
                w_lv = get_water()
                if w_lv < 0.6 and num_items(Items.Water) >= 16:
                    use_item(Items.Water, 2)
                retry.append((cx, cy))
        planted = retry
    return True
def ur_c_hour_coal(goal):
    sheets = num_unlocked(Unlocks.Coal)
    m_lvl = num_unlocked(Unlocks.Mining)
    workers = max_drones()
    deadline = min(6900, get_time() + 1200)
    for cycle in range(128):
        cur = num_items(Items.Coal)
        if cur >= goal:
            return True
        if get_time() >= deadline:
            return False
        use_12 = sheets >= 2 and m_lvl >= 5 and goal - cur >= 60
        if use_12:
            ur_set_size(12)
            per_cycle_gain = 1000
        else:
            ur_set_size(8)
            per_cycle_gain = sheets * 28
        if per_cycle_gain < 24:
            per_cycle_gain = 24
        size = get_world_size()
        clear()
        cycle_goal = cur + per_cycle_gain
        if cycle_goal > goal:
            cycle_goal = goal
        if use_12:
            cycle_end = min(deadline, get_time() + 2.6)
            ur_coal_tree12(0, workers, workers, size, cycle_goal, cycle_end)
        else:
            ur_coal_tree(0, workers, workers, cycle_goal, deadline)
    return num_items(Items.Coal) >= goal
def ur_coal_tree12(lo, hi, workers, size, cycle_goal, cycle_end):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_coal_tree12, mid, hi, workers, size, cycle_goal, cycle_end)
        if h == None:
            break
        handles.append(h)
        hi = mid
    ur_c_hour_coal_worker12(lo, workers, size, cycle_goal, cycle_end)
    for h in handles:
        wait_for(h)
def ur_c_hour_coal_worker12(worker, workers, size, goal, cycle_end):
    gc = Grounds.Coal
    ic = Items.Coal
    x0, x1, y0, y1 = ur_worker_block(worker, workers, size)
    cx = x0 + 1
    cy = y0 + 1
    if not ur_d_move_to(cx, cy, size):
        return False
    shaft_done = False
    for _ in range(160):
        if num_items(ic) >= goal or get_time() >= cycle_end:
            return True
        if get_ground_type() == gc:
            if not dig():
                return False
            continue
        x = get_pos_x()
        y = get_pos_y()
        sel = None
        if x + 1 < size and get_ground_type(East) == gc:
            sel = East
        elif y + 1 < size and get_ground_type(North) == gc:
            sel = North
        elif x > 0 and get_ground_type(West) == gc:
            sel = West
        elif y > 0 and get_ground_type(South) == gc:
            sel = South
        if sel != None:
            if not move(sel):
                return False
            continue
        if shaft_done:
            break
        if x == cx and y == cy:
            if get_pos_z() <= -15 or get_hardness() >= 10000000:
                shaft_done = True
                break
            if not dig():
                return False
        else:
            if not ur_d_move_to(cx, cy, size):
                return False
            if get_pos_z() <= -15 and get_ground_type() != gc:
                shaft_done = True
                break
    return True
def ur_coal_tree(lo, hi, workers, cycle_goal, deadline):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_coal_tree, mid, hi, workers, cycle_goal, deadline)
        if h == None:
            break
        handles.append(h)
        hi = mid
    ur_c_hour_coal_worker(lo, workers, cycle_goal, deadline)
    for h in handles:
        wait_for(h)
def ur_c_hour_coal_worker(worker, workers, goal, deadline):
    size = get_world_size()
    col = worker % size
    half = worker // size
    y_start = 0
    y_end = size
    if workers >= 2 * size:
        y_start = half * (size // 2)
        y_end = y_start + (size // 2)
    cursor = 0
    max_rows = y_end - y_start
    if max_rows > 4:
        max_rows = 4
    ur_d_move_to(col, y_start, size)
    for action in range(size * size * 16):
        if num_items(Items.Coal) >= goal:
            return True
        if get_time() > deadline:
            return False
        if get_ground_type() == Grounds.Coal:
            if not dig():
                return False
            continue
        x = get_pos_x()
        y = get_pos_y()
        selected = None
        if y + 1 < size and get_ground_type(North) == Grounds.Coal:
            selected = North
        elif x + 1 < size and get_ground_type(East) == Grounds.Coal:
            selected = East
        elif y > 0 and get_ground_type(South) == Grounds.Coal:
            selected = South
        elif x > 0 and get_ground_type(West) == Grounds.Coal:
            selected = West
        if selected != None:
            move(selected)
            continue
        if x == col and y_start <= y < y_end and get_pos_z() > -15:
            if not dig():
                return False
            continue
        found = False
        while cursor < max_rows:
            ty = y_start + cursor
            cursor += 1
            ur_d_move_to(col, ty, size)
            if get_ground_type() == Grounds.Coal or get_pos_z() > -15:
                found = True
                break
        if not found:
            return False
def ur_iron_harvest_adj2(size, goal, deadline):
    gi = Grounds.Iron
    ii = Items.Iron
    while get_ground_type() == gi and num_items(ii) < goal:
        if get_time() >= deadline:
            return True
        if not dig():
            return False
    if num_items(ii) >= goal:
        return True
    ox = get_pos_x()
    oy = get_pos_y()
    for d_dir, rev_dir, dx, dy in ((East, West, 1, 0), (West, East, -1, 0), (North, South, 0, 1), (South, North, 0, -1)):
        if num_items(ii) >= goal or get_time() >= deadline:
            break
        nx = ox + dx
        ny = oy + dy
        if nx < 0 or nx >= size or ny < 0 or ny >= size:
            continue
        if get_ground_type(d_dir) == gi:
            if not move(d_dir):
                return False
            while get_ground_type() == gi and num_items(ii) < goal and get_time() < deadline:
                if not dig():
                    return False
            hx = get_pos_x()
            hy = get_pos_y()
            for d2, r2, dx2, dy2 in ((East, West, 1, 0), (West, East, -1, 0), (North, South, 0, 1), (South, North, 0, -1)):
                if num_items(ii) >= goal or get_time() >= deadline:
                    break
                nx2 = hx + dx2
                ny2 = hy + dy2
                if nx2 < 0 or nx2 >= size or ny2 < 0 or ny2 >= size:
                    continue
                if get_ground_type(d2) == gi:
                    if not move(d2):
                        return False
                    while get_ground_type() == gi and num_items(ii) < goal and get_time() < deadline:
                        if not dig():
                            return False
                    if not move(r2):
                        return False
            if not move(rev_dir):
                return False
    return True
def ur_iron_sweep_here(size, goal, deadline):
    if num_items(Items.Iron) >= goal:
        return True
    gi = Grounds.Iron
    if get_ground_type() == gi:
        return ur_iron_harvest_adj2(size, goal, deadline)
    x = get_pos_x()
    y = get_pos_y()
    if x + 1 < size and get_ground_type(East) == gi:
        return ur_iron_harvest_adj2(size, goal, deadline)
    if x > 0 and get_ground_type(West) == gi:
        return ur_iron_harvest_adj2(size, goal, deadline)
    if y + 1 < size and get_ground_type(North) == gi:
        return ur_iron_harvest_adj2(size, goal, deadline)
    if y > 0 and get_ground_type(South) == gi:
        return ur_iron_harvest_adj2(size, goal, deadline)
    return True
def ur_iron_parallel_v6(goal):
    workers = max_drones()
    ur_set_size(12)
    size = get_world_size()
    deadline = min(6900, get_time() + 1800)
    iron_yield = 2 ** (num_unlocked(Unlocks.Iron) - 1)
    for cycle in range(64):
        cur = num_items(Items.Iron)
        if cur >= goal:
            return True
        if get_time() >= deadline:
            return False
        rem_blocks = (goal - cur + iron_yield - 1) // iron_yield
        if (cycle > 0 or rem_blocks > 14) and num_items(Items.Coal) < 16:
            fuel_need = min(48, max(28, rem_blocks + 16))
            if not ur_need(Items.Coal, fuel_need):
                return False
            ur_set_size(12)
        clear()
        cycle_end = min(deadline, get_time() + 4.9)
        if not ur_iron_v6_tree(0, workers, workers, size, goal, cycle_end):
            return False
    return num_items(Items.Iron) >= goal
def ur_iron_v6_tree(lo, hi, workers, size, goal, cycle_end):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_iron_v6_tree, mid, hi, workers, size, goal, cycle_end)
        if h == None:
            break
        handles.append(h)
        hi = mid
    ok = ur_iron_v6_worker(lo, workers, size, goal, cycle_end)
    for h in handles:
        if not wait_for(h):
            ok = False
    return ok
def ur_iron_v6_worker(w, workers, size, goal, cycle_end):
    gi = Grounds.Iron
    ii = Items.Iron
    ic = Items.Coal
    shafts = ((2, 2), (9, 2), (2, 9), (9, 9))
    sx, sy = shafts[w // 4]
    if not ur_d_move_to(sx, sy, size):
        return False

    while get_pos_z() > -32:
        if get_time() >= cycle_end:
            return True
        if not dig():
            return False
    branch = (West, East, East, West)[w // 2 % 4]
    if not move(branch):
        return False
    if w % 4 >= 2:
        if not move(branch):
            return False
    pdir = (North, South)[w % 2]
    if sy == 9:
        pdir = (South, North)[w % 2]

    for _ in range(46):
        if num_items(ii) >= goal or get_time() >= cycle_end:
            return True
        if get_pos_z() <= -44 or get_hardness() >= 10000000:
            break
        if get_ground_type() == gi:
            if not ur_iron_harvest_adj2(size, goal, cycle_end):
                return False
            continue
        if not dig():
            return False

    if not ur_iron_sweep_here(size, goal, cycle_end):
        return False
    for _ in range(3 - w % 2):
        if num_items(ii) >= goal or get_time() >= cycle_end:
            return True
        if not move(pdir):
            return False
        if not ur_iron_sweep_here(size, goal, cycle_end):
            return False

    coal_floor = workers + 2
    if w % 2 == 1:
        coal_floor = workers * 2 + 4
    dry = 0
    for vein in range(6):
        if num_items(ii) >= goal or get_time() >= cycle_end:
            return True
        if num_items(ic) < coal_floor:
            return True
        if get_pos_z() > -32:
            for _ in range(34):
                if get_pos_z() <= -32 or num_items(ii) >= goal or get_time() >= cycle_end:
                    break
                if get_ground_type() == gi:
                    ur_iron_harvest_adj2(size, goal, cycle_end)
                    break
                if not dig():
                    return False
        if num_items(ii) >= goal or get_time() >= cycle_end:
            return True
        steps = 0
        while steps < 10 and num_items(ic) >= coal_floor:
            if num_items(ii) >= goal or get_time() >= cycle_end:
                return True
            if get_ground_type() == gi:
                break
            d_dir = prospect_iron()
            if d_dir == None:
                break
            if not move(d_dir):
                return False
            steps += 1
        found = False
        hit_z = get_pos_z()
        for _ in range(44):
            if num_items(ii) >= goal or get_time() >= cycle_end:
                return True
            if get_ground_type() == gi:
                if not ur_iron_harvest_adj2(size, goal, cycle_end):
                    return False
                found = True
                hit_z = get_pos_z()
                break
            if get_pos_z() <= -63 or get_hardness() >= 10000000:
                break
            if not dig():
                return False
        if not found:
            dry += 1
            if dry >= 2:
                return True
        else:
            dry = 0
            bx = get_pos_x()
            by = get_pos_y()
            t_z = hit_z - 2
            if t_z < -63:
                t_z = -63
            for d_dir, r_dir, dx, dy in ((East, West, 1, 0), (West, East, -1, 0), (North, South, 0, 1), (South, North, 0, -1)):
                if num_items(ii) >= goal or get_time() >= cycle_end:
                    return True
                nx = bx + dx
                ny = by + dy
                if nx < 0 or nx >= size or ny < 0 or ny >= size:
                    continue
                if not move(d_dir):
                    return False
                for _ in range(36):
                    if num_items(ii) >= goal or get_time() >= cycle_end:
                        return True
                    if get_ground_type() == gi:
                        ur_iron_harvest_adj2(size, goal, cycle_end)
                        break
                    if get_pos_z() <= t_z or get_hardness() >= 10000000:
                        break
                    if not dig():
                        return False
                if not move(r_dir):
                    return False
    return True
def ur_ore_solve_l_shape(x0, y0, z0, r0, x1, z1, r1, y2, z2, r2, size, tried):
    dx1 = x1 - x0
    dy2 = y2 - y0
    sx_sum = x0 + x1
    sy_sum = y0 + y2
    drx = r0 - r1
    dry = r0 - r2
    z0_sq = z0 * z0
    bx2 = sx_sum + dx1 * (drx - z0_sq + z1 * z1)
    if bx2 % 2:
        return None
    by2 = sy_sum + dy2 * (dry - z0_sq + z2 * z2)
    if by2 % 2:
        return None
    bx = bx2 // 2
    by = by2 // 2
    mx = dx1 * (z0 - z1)
    my = dy2 * (z0 - z2)
    if not mx and not my:
        if bx < 0 or bx >= size or by < 0 or by >= size:
            return None
        dx = bx - x0
        dy = by - y0
        sq = r0 - dx * dx - dy * dy
        if sq < 0:
            return None
        dz = (sq ** 0.5 + 0.5) // 1
        if dz * dz != sq:
            return None
        for z in (z0 - dz, z0 + dz):
            if z <= -48 and z >= -80:
                if not ((bx, by) in tried and z >= tried[(bx, by)]):
                    return (bx, by, z)
        return None
    ux = bx + mx * z0 - x0
    uy = by + my * z0 - y0
    a = mx * mx + my * my + 1
    b = ux * mx + uy * my
    c = ux * ux + uy * uy - r0
    disc = b * b - a * c
    if disc < 0:
        return None
    root = (disc ** 0.5 + 0.5) // 1
    if root * root != disc:
        return None
    for num in (root - b, -root - b):
        if num % a:
            continue
        z = z0 + num // a
        if z > -48 or z < -80:
            continue
        x = bx + mx * z
        y = by + my * z
        if 0 <= x and x < size and 0 <= y and y < size:
            if not ((x, y) in tried and z >= tried[(x, y)]):
                return (x, y, z)
    return None
def ur_ore_voronoi_escape(x0, y0, r0, x1, y1, r1, x2, y2, r2, x3, y3, r3, size):
    bx = x0
    by = y0
    br = r0
    if r1 < br:
        bx = x1
        by = y1
        br = r1
    if r2 < br:
        bx = x2
        by = y2
        br = r2
    if r3 < br:
        bx = x3
        by = y3
        br = r3
    if bx == x0:
        tx = bx + 2 * (x0 - x1)
    else:
        tx = bx + 2 * (x1 - x0)
    if by == y0:
        ty = by + 2 * (y0 - y2)
    else:
        ty = by + 2 * (y2 - y0)
    if tx < 0:
        tx = 0
    if tx >= size:
        tx = size - 1
    if ty < 0:
        ty = 0
    if ty >= size:
        ty = size - 1
    return (-1, tx, ty)
def ur_ore_track_shift(x0, y0, z0, r0, size, iron_floor):
    gq = Grounds.Quartz
    ii = Items.Iron
    if r0 == 1:
        if x0 + 1 < size:
            dx_dir = East
            nx = x0 + 1
            ox = x0 - 1
        else:
            dx_dir = West
            nx = x0 - 1
            ox = x0 + 1
        if not move(dx_dir):
            return None
        if get_ground_type() == gq:
            return (nx, y0, get_pos_z())
        z1 = get_pos_z()
        if num_items(ii) < iron_floor:
            return None
        d1 = prospect_quartz()
        if d1 == None:
            return None
        r1 = (d1 * d1 + 0.5) // 1
        dz1 = z0 - z1
        if r1 <= dz1 * dz1:
            return (nx, y0, z0)
        if ox >= 0 and ox < size and (r1 == 4 + dz1 * dz1 or r1 == 4):
            return (ox, y0, z0)
        if y0 + 1 < size:
            dy_dir = North
            ny = y0 + 1
            oy = y0 - 1
        else:
            dy_dir = South
            ny = y0 - 1
            oy = y0 + 1
        if not move(dy_dir):
            return None
        z2 = get_pos_z()
        if num_items(ii) < iron_floor:
            return None
        d2 = prospect_quartz()
        if d2 == None:
            return None
        r2 = (d2 * d2 + 0.5) // 1
        dz2 = z0 - z2
        if r2 == 1 or r2 == 1 + dz2 * dz2:
            return (x0, ny, z0)
        if oy >= 0 and oy < size and (r2 == 5 or r2 == 5 + dz2 * dz2):
            return (x0, oy, z0)
        return None
    if r0 == 2:
        if x0 + 1 < size:
            dx_dir = East
            nx = x0 + 1
            ox = x0 - 1
        else:
            dx_dir = West
            nx = x0 - 1
            ox = x0 + 1
        if not move(dx_dir):
            return None
        z1 = get_pos_z()
        if num_items(ii) < iron_floor:
            return None
        d1 = prospect_quartz()
        if d1 == None:
            return None
        r1 = (d1 * d1 + 0.5) // 1
        dz1 = z0 - z1
        if r1 == 1 or r1 == 1 + dz1 * dz1:
            tx = nx
        elif ox >= 0 and ox < size and (r1 == 5 or r1 == 5 + dz1 * dz1):
            tx = ox
        else:
            return None
        if y0 + 1 < size:
            dy_dir = North
            ny = y0 + 1
            oy = y0 - 1
        else:
            dy_dir = South
            ny = y0 - 1
            oy = y0 + 1
        if not move(dy_dir):
            return None
        if get_ground_type() == gq:
            return (nx, ny, get_pos_z())
        z2 = get_pos_z()
        if num_items(ii) < iron_floor:
            return None
        d2 = prospect_quartz()
        if d2 == None:
            return None
        r2 = (d2 * d2 + 0.5) // 1
        dz2 = z0 - z2
        if tx == nx:
            if not r2 or r2 == dz2 * dz2:
                return (tx, ny, z0)
            if oy >= 0 and oy < size and (r2 == 4 or r2 == 4 + dz2 * dz2):
                return (tx, oy, z0)
            return None
        if r2 == 4 or r2 == 4 + dz2 * dz2:
            return (tx, ny, z0)
        if oy >= 0 and oy < size and (r2 == 8 or r2 == 8 + dz2 * dz2):
            return (tx, oy, z0)
        return None
    return None
def ur_ore_triangulate(x0, y0, z0, r0, size, tried, iron_floor):
    gq = Grounds.Quartz
    ii = Items.Iron
    if x0 + 1 < size:
        nx1 = x0 + 1
        dx_dir = East
        back_x = West
    else:
        nx1 = x0 - 1
        dx_dir = West
        back_x = East
    if y0 + 1 < size:
        ny2 = y0 + 1
        dy_dir = North
    else:
        ny2 = y0 - 1
        dy_dir = South

    if not move(dx_dir):
        return None
    if get_ground_type() == gq:
        return (nx1, y0, get_pos_z())
    z1 = get_pos_z()
    if num_items(ii) < iron_floor:
        return None
    d1 = prospect_quartz()
    if d1 == None:
        return None
    r1 = (d1 * d1 + 0.5) // 1

    if not move(dy_dir):
        return None
    z2 = get_pos_z()
    if get_ground_type() == gq:
        return (nx1, ny2, z2)
    if num_items(ii) < iron_floor:
        return None
    d2 = prospect_quartz()
    if d2 == None:
        return None
    r2 = (d2 * d2 + 0.5) // 1
    p = ur_ore_solve_l_shape(nx1, y0, z1, r1, x0, z0, r0, ny2, z2, r2, size, tried)
    if p != None:
        return p
    if not move(back_x):
        return None
    z3 = get_pos_z()
    if get_ground_type() == gq:
        return (x0, ny2, z3)
    if num_items(ii) < iron_floor:
        return None
    d3 = prospect_quartz()
    if d3 == None:
        return None
    r3 = (d3 * d3 + 0.5) // 1
    p = ur_ore_solve_l_shape(x0, y0, z0, r0, nx1, z1, r1, ny2, z3, r3, size, tried)
    if p != None:
        return p
    p = ur_ore_solve_l_shape(x0, ny2, z3, r3, nx1, z2, r2, y0, z0, r0, size, tried)
    if p != None:
        return p
    p = ur_ore_solve_l_shape(nx1, ny2, z2, r2, x0, z3, r3, y0, z1, r1, size, tried)
    if p != None:
        return p
    return ur_ore_voronoi_escape(x0, y0, r0, nx1, y0, r1, x0, ny2, r3, nx1, ny2, r2, size)
def ur_quartz_parallel_v7(goal):
    ur_set_size(12)
    size = get_world_size()
    deadline = min(6900, get_time() + 1800)
    for cycle in range(64):
        cur_q = num_items(Items.Quartz)
        if cur_q >= goal:
            return True
        if get_time() >= deadline:
            return False
        rem_q = goal - cur_q
        # Right-sized concurrency: NEVER launch 16 drones for Quartz 20 (which burns 64 Iron in 0.3s)!
        if rem_q <= 32:
            active_w = 10
        elif rem_q <= 80:
            active_w = 12
        else:
            active_w = 16
        if active_w > max_drones():
            active_w = max_drones()
        iron_floor = active_w + 2
        # Always ensure >= active_w * 5 usable Iron above floor so drones NEVER abort mid-triangulation!
        min_iron_start = iron_floor + active_w * 3
        if num_items(Items.Iron) < min_iron_start:
            need_iron = max(140, min_iron_start + 80)
            if not ur_need(Items.Iron, need_iron):
                return False
            ur_set_size(12)
        clear()
        cycle_end = min(deadline, get_time() + 9.0)
        if not ur_q_v6_tree(0, active_w, active_w, size, goal, iron_floor, cycle_end):
            return False
    return num_items(Items.Quartz) >= goal
def ur_q_v6_tree(lo, hi, workers, size, goal, iron_floor, cycle_end):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_q_v6_tree, mid, hi, workers, size, goal, iron_floor, cycle_end)
        if h == None:
            break
        handles.append(h)
        hi = mid
    ok = ur_q_v6_worker(lo, workers, size, goal, iron_floor, cycle_end)
    for h in handles:
        if not wait_for(h):
            ok = False
    return ok
def ur_q_v6_worker(w, workers, size, goal, iron_floor, cycle_end):
    gq = Grounds.Quartz
    gi = Grounds.Iron
    iq = Items.Quartz
    ii = Items.Iron
    shafts = ((2, 2), (10, 2), (2, 10), (10, 10), (6, 2), (6, 10), (2, 6), (10, 6))
    pid = (w // 2) % len(shafts)
    sx, sy = shafts[pid]
    if not ur_d_move_to(sx, sy, size):
        return False

    # Cooperative 2-drone Domino shaft down to z=-48 (Chunk 3 -> sees ALL Chunks 3 & 4 <= 32.0!)
    iron_cap = iron_floor + 80
    for _ in range(52):
        if num_items(iq) >= goal or get_time() >= cycle_end:
            return True
        if get_pos_z() <= -48 or get_hardness() >= 10000000:
            break
        g = get_ground_type()
        if not dig():
            return False
        if g == gi and num_items(ii) < iron_cap:
            ur_iron_harvest_adj2(size, iron_cap, cycle_end)

    if w % 2:
        for _ in range(2):
            if num_items(iq) >= goal or get_time() >= cycle_end:
                return True
            if not move(East):
                return False
            if get_ground_type() == gi and num_items(ii) < iron_cap:
                ur_iron_harvest_adj2(size, iron_cap, cycle_end)
        for _ in range(24):
            if get_pos_z() <= -48 or num_items(iq) >= goal or get_time() >= cycle_end:
                break
            if not dig():
                return False

    tried = {}
    just_mined = False
    fails = 0
    skips = 0
    for step in range(24):
        if num_items(iq) >= goal or get_time() >= cycle_end:
            return True
        if num_items(ii) < iron_floor:
            return True
        x0 = get_pos_x()
        y0 = get_pos_y()
        direction = None
        if x0 + 1 < size and get_ground_type(East) == gq:
            direction = East
        elif x0 > 0 and get_ground_type(West) == gq:
            direction = West
        elif y0 + 1 < size and get_ground_type(North) == gq:
            direction = North
        elif y0 > 0 and get_ground_type(South) == gq:
            direction = South
        if direction != None:
            if not move(direction):
                return False
            for _ in range(20):
                if get_ground_type() == gq:
                    if num_items(iq) >= goal or get_time() >= cycle_end:
                        return True
                    if not dig():
                        return False
                else:
                    break
            just_mined = True
            fails = 0
            skips = 0
            continue

        z0 = get_pos_z()
        if z0 > -44:
            for _ in range(36):
                if get_pos_z() <= -48 or num_items(iq) >= goal or get_time() >= cycle_end:
                    break
                if get_ground_type() == gq:
                    break
                if not dig():
                    return False
            z0 = get_pos_z()
            if get_ground_type() == gq:
                for _ in range(20):
                    if get_ground_type() == gq and num_items(iq) < goal:
                        if not dig():
                            return False
                    else:
                        break
                just_mined = True
                continue
        if num_items(ii) < iron_floor:
            return True
        d0 = prospect_quartz()
        if d0 == None:
            return True
        r0 = (d0 * d0 + 0.5) // 1
        target = None
        if just_mined and r0 <= 2:
            target = ur_ore_track_shift(x0, y0, z0, r0, size, iron_floor)
            just_mined = False
            if target == None:
                x0 = get_pos_x()
                y0 = get_pos_y()
                z0 = get_pos_z()
                if num_items(ii) < iron_floor:
                    return True
                d0 = prospect_quartz()
                if d0 == None:
                    return True
                r0 = (d0 * d0 + 0.5) // 1
        if target == None:
            res = ur_ore_triangulate(x0, y0, z0, r0, size, tried, iron_floor)
            if res == None:
                return True
            if res[0] == -1:
                fails += 1
                if fails >= 4:
                    return True
                if not ur_d_move_to(res[1], res[2], size):
                    return False
                just_mined = False
                continue
            target = res
        fails = 0
        tx, ty, tz = target
        if not ur_d_move_to(tx, ty, size):
            return False
        if get_pos_z() < tz and get_ground_type() != gq:
            tried[(tx, ty)] = get_pos_z()
            skips += 1
            just_mined = False
            if skips >= 4:
                return True
            jx = (tx + 3) % size
            jy = (ty + 3) % size
            if not ur_d_move_to(jx, jy, size):
                return False
            continue
        found = False
        last_dz = 1
        for _ in range(64):
            if num_items(iq) >= goal or get_time() >= cycle_end:
                return True
            g = get_ground_type()
            if g == gq:
                zp = get_pos_z()
                if not dig():
                    return False
                last_dz = zp - get_pos_z()
                found = True
                continue
            if found or get_pos_z() < tz - 1 or get_hardness() >= 10000000:
                break
            if not dig():
                return False
            if g == gi and num_items(ii) < iron_cap:
                ur_iron_harvest_adj2(size, iron_cap, cycle_end)
        if found:
            skips = 0
            if last_dz > 1:
                just_mined = False
                d_disp = (East, North, West, South)[(w + step) % 4]
                for _ in range(3):
                    if not move(d_disp):
                        return False
            else:
                just_mined = True
        else:
            tried[(tx, ty)] = get_pos_z()
            skips += 1
            just_mined = False
            if skips >= 4:
                return True
            jx = (tx + 3) % size
            jy = (ty + 3) % size
            if not ur_d_move_to(jx, jy, size):
                return False
    return True
def ur_mushroom_stock_jh(goal):
    ur_set_size(12)
    deadline = min(6900, get_time() + 1800)
    for batch in range(512):
        rem = goal - num_items(Items.Mushroom)
        if rem <= 0:
            if UR_TRACE:
                quick_print("mushrooms_done", True, get_time(), num_items(Items.Mushroom))
            return
        if get_time() > deadline:
            return
        clear()
        if not ur_jh_shaft(0, 0, -48, Grounds.Mushroom, False, deadline):
            continue
        if get_ground_type() != Grounds.Mushroom:
            continue
        top = get_pos_z()
        height = 0
        for sample in range(7):
            if get_ground_type() != Grounds.Mushroom:
                break
            if not dig():
                height = 0
                break
            height += 1
        if height < 3 or height > 6 or (height == 3 and rem > 360):
            continue
        blocks = ur_m_make_blocks()
        result = ur_m_run_patch(blocks, top, height, goal)
        if result == None:
            continue
        if UR_TRACE:
            quick_print("mushrooms_batch", batch, top, height, result[0], get_time(), num_items(Items.Mushroom))
def ur_m_make_blocks():
    size = get_world_size()
    capacity = max_drones()
    blocks = []
    for group in range(capacity):
        blocks.append(ur_worker_block(group, capacity, size))
    return blocks
def ur_m_run_patch(blocks, ceiling, levels, goal):
    return ur_m_patch_tree(0, len(blocks), blocks, ceiling, levels, goal)
def ur_m_patch_tree(lo, hi, blocks, ceiling, levels, goal):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_m_patch_tree, mid, hi, blocks, ceiling, levels, goal)
        if h == None:
            break
        handles.append(h)
        hi = mid
    res = ur_m_work_patch(blocks[lo], ceiling, levels, goal)
    ok = res != None
    pairs = 0
    digs = 0
    if ok:
        pairs = res[0]
        digs = res[1]
    for h in handles:
        r2 = wait_for(h)
        if r2 == None:
            ok = False
        else:
            pairs += r2[0]
            digs += r2[1]
    if not ok:
        return None
    return pairs, digs
def ur_m_work_patch(block, ceiling, levels, goal):
    x0, x1, y0, y1 = block
    size = get_world_size()
    for y in range(y0, y1):
        for offset in range(x1 - x0):
            if num_items(Items.Mushroom) >= goal:
                return 0, 0
            x = x0 + offset
            if (y - y0) % 2 != 0:
                x = x1 - 1 - offset
            if x == 0 and y == 0:
                continue
            if not ur_d_move_to(x, y, size):
                return None
            while get_pos_z() > ceiling:
                if not dig():
                    return None
    pairs = 0
    digs = 0
    for layer in range(levels):
        if num_items(Items.Mushroom) >= goal:
            break
        result = ur_m_work_layer(block, ceiling - layer, goal)
        if result == None:
            return None
        pairs += result[0]
        digs += result[1]
        if result[2] == 0:
            break
    return pairs, digs
def ur_m_work_layer(block, ceiling, goal):
    x0, x1, y0, y1 = block
    size = get_world_size()
    cache = {}
    floor = ceiling - 2
    pairs = 0
    digs = 0
    mushrooms = 0
    for y in range(y0, y1):
        for offset in range(x1 - x0):
            if num_items(Items.Mushroom) >= goal:
                return pairs, digs, mushrooms
            x = x0 + offset
            if (y - y0) % 2 != 0:
                x = x1 - 1 - offset
            if x == 0 and y == 0:
                continue
            if not ur_d_move_to(x, y, size):
                return None
            neighbors = []
            if y + 1 < y1:
                neighbors.append(0)
            if x + 1 < x1:
                neighbors.append(1)
            if y > y0 and (x != 0 or y != 1):
                neighbors.append(2)
            if x > x0 and (x != 1 or y != 0):
                neighbors.append(3)
            z = get_pos_z()
            if z < floor:
                continue
            mushroom = get_ground_type() == Grounds.Mushroom
            if mushroom:
                mushrooms += 1
            if z >= ceiling and mushroom:
                count = ur_m_carry_match(cache, x, y, neighbors, floor)
                if count == None:
                    return None
                pairs += count
                if count == 0:
                    if get_hardness() >= 10000000 or not dig():
                        return None
                    if get_pos_z() != z - 1:
                        return None
                    digs += 1
            count = ur_m_feed_column(neighbors, floor)
            if count == None:
                return None
            pairs += count
            ur_m_read_column(cache, x, y)
            for i in neighbors:
                dx, dy = ur_m_OFFSETS[i]
                ur_m_read_column(cache, x + dx, y + dy, ur_m_DIRECTIONS[i])
    return pairs, digs, mushrooms
def ur_m_push_match(neighbors, floor):
    if get_ground_type() != Grounds.Mushroom:
        return 0
    t = measure()
    z = get_pos_z()
    for i in neighbors:
        direction = ur_m_DIRECTIONS[i]
        if get_ground_type(direction) == Grounds.Mushroom:
            goal = get_pos_z(direction)
            if floor < goal and goal < z and measure(direction) == t:
                if not push(direction):
                    return None
                return 1
    return 0
def ur_m_push_neighbor(i):
    if not move(ur_m_DIRECTIONS[i]):
        return False
    pushed = push(ur_m_BACKS[i])
    if not move(ur_m_BACKS[i]):
        return False
    return pushed
def ur_m_feed_column(neighbors, floor):
    matched = 0
    while True:
        z = get_pos_z()
        if z < floor:
            return matched
        mushroom = get_ground_type() == Grounds.Mushroom
        t = -1
        if mushroom:
            t = measure()
        types = [-1, -1, -1, -1]
        heights = [0, 0, 0, 0]
        hit = -1
        for i in neighbors:
            direction = ur_m_DIRECTIONS[i]
            if get_ground_type(direction) == Grounds.Mushroom:
                types[i] = measure(direction)
                heights[i] = get_pos_z(direction)
                if mushroom and z > floor and types[i] == t and heights[i] > z:
                    hit = i
                    break
        if hit >= 0:
            if not ur_m_push_neighbor(hit):
                return None
            matched += 1
            continue
        goal = z
        if not mushroom:
            goal = floor
        pair_a = -1
        pair_b = -1
        for i in neighbors:
            if types[i] < 0 or types[i] == t or heights[i] < goal + 2:
                continue
            for j in neighbors:
                if j > i and types[j] == types[i] and heights[j] >= goal + 2:
                    pair_a = i
                    pair_b = j
                    break
            if pair_a >= 0:
                break
        if pair_a < 0:
            return matched
        if not mushroom:
            while get_pos_z() > floor:
                if get_ground_type() == Grounds.Mushroom:
                    return matched
                if get_hardness() >= 10000000 or not dig():
                    return None
            if get_pos_z() != floor:
                return None
            if get_ground_type() == Grounds.Mushroom:
                return matched
        if not ur_m_push_neighbor(pair_a):
            return None
        if not ur_m_push_neighbor(pair_b):
            return None
        matched += 1
def ur_m_read_column(cache, x, y, direction=None):
    if direction == None:
        z = get_pos_z()
        ground = get_ground_type()
        t = -1
        if ground == Grounds.Mushroom:
            t = measure()
    else:
        z = get_pos_z(direction)
        ground = get_ground_type(direction)
        t = -1
        if ground == Grounds.Mushroom:
            t = measure(direction)
    cache[(x, y)] = (z, t)
def ur_m_carry_match(cache, x, y, neighbors, floor):
    direct = ur_m_push_match(neighbors, floor)
    if direct != 0:
        return direct
    ur_m_read_column(cache, x, y)
    z, t = cache[(x, y)]
    if t < 0 or z - 1 <= floor:
        return 0
    for i in neighbors:
        dx, dy = ur_m_OFFSETS[i]
        ur_m_read_column(cache, x + dx, y + dy, ur_m_DIRECTIONS[i])
    for i in neighbors:
        dx, dy = ur_m_OFFSETS[i]
        mx = x + dx
        my = y + dy
        height = cache[(mx, my)][0]
        if height != z - 1 and height != z - 2:
            continue
        for j in range(4):
            ex, ey = ur_m_OFFSETS[j]
            end = (mx + ex, my + ey)
            if end not in cache:
                continue
            goal, color = cache[end]
            if goal != z - 1 or color != t:
                continue
            if height == z - 2:
                if num_items(Items.Block) < 1:
                    continue
                if not move(ur_m_DIRECTIONS[i]) or get_pos_z() != height:
                    return None
                if not place(Grounds.Dirt) or get_pos_z() != z - 1:
                    return None
                if not move(ur_m_BACKS[i]):
                    return None
            if not push(ur_m_DIRECTIONS[i]):
                return None
            ur_m_read_column(cache, x, y)
            if not move(ur_m_DIRECTIONS[i]) or not push(ur_m_DIRECTIONS[j]):
                return None
            ur_m_read_column(cache, mx, my)
            ur_m_read_column(cache, end[0], end[1], ur_m_DIRECTIONS[j])
            if not move(ur_m_BACKS[i]):
                return None
            return 1
    return ur_m_fixture_match(neighbors, floor)
def ur_m_fixture_match(neighbors, floor):
    if get_ground_type() != Grounds.Mushroom:
        return 0
    z = get_pos_z()
    if z - 2 < floor:
        return 0
    t = measure()
    for i in neighbors:
        source = ur_m_DIRECTIONS[i]
        if get_pos_z(source) != z or get_ground_type(source) != Grounds.Mushroom or measure(source) != t:
            continue
        for j in neighbors:
            if i == j or get_pos_z(ur_m_DIRECTIONS[j]) != z - 2:
                continue
            if not push(ur_m_DIRECTIONS[j]):
                return None
            if not move(source) or not push(ur_m_BACKS[i]):
                return None
            if not move(ur_m_BACKS[i]) or not push(ur_m_DIRECTIONS[j]):
                return None
            return 1
    return 0
def ur_dy_cell_near(c, size):
    x = c % size
    y = c // size
    if x > 0 and x + 1 < size and y > 0 and y + 1 < size:
        return (c - size - 1, c - size, c - size + 1, c - 1, c + 1, c + size - 1, c + size, c + size + 1)
    ns = []
    y0 = y - 1
    if y0 < 0:
        y0 = 0
    y1 = y + 2
    if y1 > size:
        y1 = size
    x0 = x - 1
    if x0 < 0:
        x0 = 0
    x1 = x + 2
    if x1 > size:
        x1 = size
    for j in range(y0, y1):
        row = j * size
        for i in range(x0, x1):
            n = row + i
            if n != c:
                ns.append(n)
    return ns
def ur_dy_geo_zone_worker(g, size, cols, rows, num_zones):
    cx = size // 2
    cy = size // 2
    center = cx + cy * size
    gx = g % cols
    gy = g // cols
    x0 = gx * size // cols
    x1 = (gx + 1) * size // cols
    y0 = gy * size // rows
    y1 = (gy + 1) * size // rows
    local = set()
    g_links = set()
    clues = {}
    dirs = {}
    scope = set()
    rim = set()
    g_bz = {}
    g_near = {}
    best_d = 999
    entry = center
    for y in range(y0, y1):
        row = y * size
        for x in range(x0, x1):
            c = row + x
            local.add(c)
            d = abs(x - cx) + abs(y - cy)
            if d < best_d:
                best_d = d
                entry = c
            nc = ur_dy_cell_near(c, size)
            g_near[c] = nc
            clues[c] = nc
            dx = -1
            dy = -size
            if x >= cx:
                dx = 1
            if y >= cy:
                dy = size
            steps = []
            for n in (c + dx, c + dy, c - dx, c - dy):
                if n in nc:
                    nx = n % size
                    ny = n // size
                    if nx >= x0 and nx < x1 and ny >= y0 and ny < y1:
                        steps.append(n)
            dirs[c] = steps
            other = set()
            for n in nc:
                nx = n % size
                ny = n // size
                k = (nx * cols // size) + (ny * rows // size) * cols
                if k >= num_zones:
                    k = num_zones - 1
                if k != g:
                    other.add(k)
                    g_links.add(k)
                    if n not in clues:
                        clues[n] = ur_dy_cell_near(n, size)
            if other:
                g_bz[c] = other
                rim.add(c)
    if center not in dirs:
        dirs[center] = []
    for c in clues:
        scope.add(c)
        for n in clues[c]:
            scope.add(n)
    return (g, (local, clues, dirs, scope, rim, entry), g_links, g_bz, g_near)
def ur_dy_geo_tree(lo, hi, size, cols, rows, num_zones):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_dy_geo_tree, mid, hi, size, cols, rows, num_zones)
        if h == None:
            break
        handles.append(h)
        hi = mid
    res = [ur_dy_geo_zone_worker(lo, size, cols, rows, num_zones)]
    for h in handles:
        part = wait_for(h)
        for item in part:
            res.append(item)
    return res
def ur_dy_build_geo(size, num_zones):
    count = size * size
    cx = size // 2
    cy = size // 2
    center = cx + cy * size
    cols = 4
    if num_zones == 6:
        cols = 3
    elif num_zones == 4:
        cols = 2
    elif num_zones < 4:
        cols = num_zones
    rows = num_zones // cols
    parts = ur_dy_geo_tree(0, num_zones, size, cols, rows, num_zones)
    maps = []
    links = []
    for _ in range(num_zones):
        maps.append(None)
        links.append(None)
    border_zones = {}
    near = []
    owner = []
    blank = []
    for _ in range(count):
        near.append(None)
        owner.append(0)
        blank.append(0)
    for g, zmap, g_links, g_bz, g_near in parts:
        maps[g] = zmap
        links[g] = g_links
        for c in g_bz:
            border_zones[c] = g_bz[c]
        for c in g_near:
            near[c] = g_near[c]
            owner[c] = g
    return (maps, links, border_zones, owner, blank, near, size, center)
def ur_dy_add_clue(c, state, near, live, watch, todo):
    left = state[c] - 3
    unknown = {}
    for n in near[c]:
        k = state[n]
        if not k:
            unknown[n] = 1
        elif k == 2:
            left -= 1
    if not unknown:
        return
    if not left:
        todo.append((unknown, 1))
    elif left == len(unknown):
        todo.append((unknown, 2))
    else:
        live[c] = (unknown, left)
        for n in unknown:
            if n in watch:
                watch[n].append(c)
            else:
                watch[n] = [c]
def ur_dy_resolve(n, value, live, watch, todo):
    if n not in watch:
        return
    for c in watch.pop(n):
        if c in live:
            u, left = live[c]
            u.pop(n)
            if value == 2:
                left -= 1
            if not left:
                live.pop(c)
                todo.append((u, 1))
            elif left == len(u):
                live.pop(c)
                todo.append((u, 2))
            elif value == 2:
                live[c] = (u, left)
def ur_dy_infer(todo, state, local, targets, delta, live, watch):
    outgoing = False
    mines = 0
    while todo:
        group, v = todo.pop()
        for n in group:
            if not state[n]:
                state[n] = v
                delta[n] = v
                if n in local:
                    if v == 1:
                        targets.append(n)
                    else:
                        mines += 1
                else:
                    outgoing = True
                ur_dy_resolve(n, v, live, watch, todo)
    return outgoing, mines
def ur_dy_difference(live, near, todo):
    for c in live:
        a, ra = live[c]
        for b in near[c]:
            if b <= c or b not in live:
                continue
            v, rv = live[b]
            ca = []
            cb = []
            for n in a:
                if n not in v:
                    ca.append(n)
            for n in v:
                if n not in a:
                    cb.append(n)
            if not ca and not cb:
                continue
            if ra - rv == len(ca):
                todo.append((ca, 2))
                todo.append((cb, 1))
                return True
            if rv - ra == len(cb):
                todo.append((cb, 2))
                todo.append((ca, 1))
                return True
    return False
def ur_dy_start_zone(g, zone, size, center, depth, goal, snapshot, feeds, first, deadline):
    local, near, dirs, scope, rim, entry = zone
    state = {}
    targets = []
    todo = []
    watch = {}
    live = {}
    for c in scope:
        state[c] = snapshot[c]
    rem_loc = len(local)
    for c in local:
        if state[c] == 1:
            targets.append(c)
        elif state[c] >= 2:
            rem_loc -= 1
    if not rem_loc:
        return {}, None, 0
    pos = center
    if first and not targets:
        pos = entry
        ur_d_move_to(pos % size, pos // size, size)
        px = pos % size
        py = pos // size
        if get_pos_z() == depth and get_ground_type() == Grounds.Dynamite:
            ok_p = True
            if px > 0 and get_pos_z(West) < depth:
                ok_p = False
            elif px + 1 < size and get_pos_z(East) < depth:
                ok_p = False
            elif py > 0 and get_pos_z(South) < depth:
                ok_p = False
            elif py + 1 < size and get_pos_z(North) < depth:
                ok_p = False
            if ok_p and not state[pos]:
                state[pos] = 1
                targets.append(pos)
    for c in near:
        if state[c] >= 4:
            ur_dy_add_clue(c, state, near, live, watch, todo)
    return ur_dy_run_zone(zone, size, depth, goal, state, feeds, pos, targets, todo, live, watch, deadline, rem_loc, False)
def ur_dy_run_zone(zone, size, depth, goal, state, feeds, pos, targets, todo, live, watch, deadline, rem_loc, started):
    local, near, dirs, scope, rim, entry = zone
    delta = {}
    count = 0
    signal = False
    diff_ok = True
    while True:
        if todo:
            while todo:
                group, v = todo.pop()
                for n in group:
                    if not state[n]:
                        state[n] = v
                        delta[n] = v
                        diff_ok = True
                        if n in local:
                            if v == 1:
                                targets.append(n)
                            else:
                                rem_loc -= 1
                        else:
                            signal = True
                        if n in watch:
                            for cw in watch.pop(n):
                                if cw in live:
                                    u, left = live[cw]
                                    u.pop(n)
                                    if v == 2:
                                        left -= 1
                                    if not left:
                                        live.pop(cw)
                                        todo.append((u, 1))
                                    elif left == len(u):
                                        live.pop(cw)
                                        todo.append((u, 2))
                                    elif v == 2:
                                        live[cw] = (u, left)
        if not rem_loc:
            return delta, None, 0
        c = -1
        for n in dirs[pos]:
            if state[n] == 1:
                c = n
                break
        if c < 0:
            best = 99
            px = pos % size
            py = pos // size
            i = 0
            nt = len(targets)
            while i < nt:
                n = targets[i]
                if state[n] != 1:
                    nt -= 1
                    targets[i] = targets[nt]
                    targets.pop()
                    continue
                d = abs(n % size - px) + abs(n // size - py)
                if d < best:
                    c = n
                    best = d
                    if d <= 2:
                        break
                i += 1
        if c < 0:
            if feeds:
                nf_q = len(feeds)
                iq = 0
                got_q = False
                while iq < nf_q:
                    h = feeds[iq]
                    if not has_finished(h):
                        iq += 1
                        continue
                    packet, nxt, flag = wait_for(h)
                    if flag == 1:
                        return delta, None, 1
                    if nxt == None:
                        nf_q -= 1
                        feeds[iq] = feeds[nf_q]
                        feeds.pop()
                    else:
                        feeds[iq] = nxt
                    for n in packet:
                        if n in state:
                            v = packet[n]
                            old = state[n]
                            if v > old:
                                got_q = True
                                state[n] = v
                                if not old and n in watch:
                                    ur_dy_resolve(n, v, live, watch, todo)
                                if n in local:
                                    if v == 1:
                                        targets.append(n)
                                    elif old < 2:
                                        rem_loc -= 1
                                        if not rem_loc:
                                            return delta, None, 0
                                if v >= 4 and n in near:
                                    ur_dy_add_clue(n, state, near, live, watch, todo)
                if got_q:
                    diff_ok = True
                    continue
            if diff_ok:
                diff_ok = False
                if ur_dy_difference(live, near, todo):
                    continue
            if num_items(Items.Dynamite) >= goal:
                return delta, None, 1
            if not feeds:
                return delta, None, 0
            if started:
                deadline = get_time() + 0.25
            elif get_time() >= deadline:
                return delta, None, 0
        if delta and (c < 0 or (signal and count >= 3)):
            h = spawn_drone(ur_dy_run_zone, zone, size, depth, goal, state, feeds, pos, targets, todo, live, watch, deadline, rem_loc, started)
            if h != None:
                return delta, h, 0
            count = 0
        if c < 0:
            received = False
            nf = len(feeds)
            while not received and nf and get_time() < deadline:
                if num_items(Items.Dynamite) >= goal:
                    return delta, None, 1
                i = 0
                while i < nf:
                    h = feeds[i]
                    if not has_finished(h):
                        i += 1
                        continue
                    packet, nxt, flag = wait_for(h)
                    if flag == 1:
                        return delta, None, 1
                    if nxt == None:
                        nf -= 1
                        feeds[i] = feeds[nf]
                        feeds.pop()
                    else:
                        feeds[i] = nxt
                    for n in packet:
                        if n in state:
                            v = packet[n]
                            old = state[n]
                            if v > old:
                                received = True
                                state[n] = v
                                if not old and n in watch:
                                    ur_dy_resolve(n, v, live, watch, todo)
                                if n in local:
                                    if v == 1:
                                        targets.append(n)
                                    elif old < 2:
                                        rem_loc -= 1
                                        if not rem_loc:
                                            return delta, None, 0
                                if v >= 4 and n in near:
                                    ur_dy_add_clue(n, state, near, live, watch, todo)
                if not received and nf:
                    for pause in range(2):
                        continue
            if not received:
                return delta, None, 0
            diff_ok = True
            continue
        rem_loc -= 1
        dm = c - pos
        if dm == 1:
            move(East)
        elif dm == -1:
            move(West)
        elif dm == size:
            move(North)
        elif dm == -size:
            move(South)
        elif dm == size + 1:
            move(East)
            move(North)
        elif dm == size - 1:
            move(West)
            move(North)
        elif dm == -size + 1:
            move(East)
            move(South)
        elif dm == -size - 1:
            move(West)
            move(South)
        else:
            if not ur_d_move_to(c % size, c // size, size):
                return delta, None, 2
        pos = c
        z = get_pos_z()
        if z < depth - 1:
            return delta, None, 1
        while z > depth:
            if get_hardness() >= 10000000 or not dig():
                return delta, None, 2
            z = get_pos_z()
        if z == depth:
            if get_ground_type() != Grounds.Dynamite:
                if z < depth - 1:
                    return delta, None, 1
                return delta, None, 2
            if not dig():
                if get_pos_z() < depth - 1:
                    return delta, None, 1
                return delta, None, 2
        if not (count % 4):
            if num_items(Items.Dynamite) >= goal:
                return delta, None, 1
        z = get_pos_z()
        if z < depth - 1:
            return delta, None, 1
        if get_entity_type() == Entities.Dynamite:
            return delta, None, 3
        number = measure()
        if number == None:
            return delta, None, 1
        state[c] = 3 + number
        delta[c] = 3 + number
        count += 1
        started = True
        diff_ok = True
        if c in rim:
            signal = True
        if number:
            ur_dy_add_clue(c, state, near, live, watch, todo)
        else:
            todo.append((near[c], 1))
def ur_dy_finish_pockets(state, maps, owner, near, remaining, dirty, num_zones):
    missing = set()
    clues = set()
    for g in range(num_zones):
        if remaining[g]:
            local, ns, dirs, scope, rim, entry = maps[g]
            for c in local:
                if state[c] < 2:
                    missing.add(c)
                    if not state[c]:
                        for b in near[c]:
                            if state[b] >= 4:
                                clues.add(b)
    if not missing:
        return 0
    live = {}
    watch = {}
    todo = []
    for c in clues:
        ur_dy_add_clue(c, state, near, live, watch, todo)
    pairs = {}
    for c in live:
        partners = set()
        u, left = live[c]
        for n in u:
            for b in watch[n]:
                if b > c:
                    partners.add(b)
        pairs[c] = partners
    targets = []
    delta = {}
    for step in range(16):
        if todo:
            ur_dy_infer(todo, state, missing, targets, delta, live, watch)
        if not ur_dy_difference(live, pairs, todo):
            break
    if todo:
        ur_dy_infer(todo, state, missing, targets, delta, live, watch)
    for c in delta:
        if state[c] == 2:
            remaining[owner[c]] -= 1
    for c in targets:
        dirty.add(owner[c])
    return len(targets)
def ur_dy_pick_guess(state, near, size):
    best = -1
    best_risk = 2.0
    for c in range(size * size):
        if state[c] != 0:
            continue
        risk = 0.0
        has_clue = False
        for nb in near[c]:
            v = state[nb]
            if v >= 4:
                has_clue = True
                rem = v - 3
                unk = 0
                for c2 in near[nb]:
                    v2 = state[c2]
                    if v2 == 2:
                        rem -= 1
                    elif v2 == 0:
                        unk += 1
                if unk > 0:
                    r = rem / unk
                    if r > risk:
                        risk = r
        if not has_clue:
            risk = 0.15
        if risk < best_risk:
            best_risk = risk
            best = c
    return best
def ur_dy_solve_board(geo, depth, num_zones, goal):
    maps, links, border_zones, owner, blank, all_near, size, center = geo
    state = list(blank)
    state[center] = 3
    for n in all_near[center]:
        state[n] = 1
    handles = []
    active = []
    remaining = []
    dirty = set()
    deadline = get_time() + 0.70
    guesses = 0
    revealed = 1
    mines_found = 0
    yield_f = 2 ** (num_unlocked(Unlocks.Dynamite) - 1)
    n_cells = size * size
    for g in range(num_zones):
        local, near, dirs, scope, rim, entry = maps[g]
        remaining.append(len(local))
        handles.append(None)
    remaining[owner[center]] -= 1
    for g in range(num_zones):
        feeds = []
        for k in links[g]:
            if k < g and handles[k] != None:
                feeds.append(handles[k])
        h = spawn_drone(ur_dy_start_zone, g, maps[g], size, center, depth, goal, state, feeds, True, deadline)
        if h != None:
            handles[g] = h
            active.append(g)
        else:
            dirty.add(g)
    ended = False
    exploded = False
    early_cashout = False
    for turn in range(2000):
        cur_dyn = num_items(Items.Dynamite)
        if cur_dyn >= goal:
            ended = True
            break
        i = 0
        changed = False
        nr = len(active)
        while i < nr:
            g = active[i]
            h = handles[g]
            if not has_finished(h):
                i += 1
                continue
            changed = True
            delta, nxt, flag = wait_for(h)
            if flag == 1:
                ended = True
            elif flag == 3:
                exploded = True
            handles[g] = nxt
            if nxt == None:
                nr -= 1
                active[i] = active[nr]
                active.pop()
            else:
                i += 1
            for c in delta:
                v = delta[c]
                old = state[c]
                if old < v:
                    state[c] = v
                    k = owner[c]
                    if v >= 2 and old < 2:
                        remaining[k] -= 1
                    if v >= 3 and old < 3:
                        revealed += 1
                    elif v == 2 and old < 2:
                        mines_found += 1
                    if k != g:
                        dirty.add(k)
                    if v != 3 and c in border_zones:
                        for k2 in border_zones[c]:
                            if k2 != g:
                                dirty.add(k2)
        cur_dyn = num_items(Items.Dynamite)
        if ended or exploded or cur_dyn >= goal:
            if cur_dyn >= goal:
                ended = True
            break
        if mines_found >= 4 and cur_dyn + yield_f * mines_found * mines_found >= goal:
            sm = 0
            for mc in range(n_cells):
                if state[mc] == 2:
                    ok_m = True
                    for mnb in all_near[mc]:
                        if state[mnb] < 2:
                            ok_m = False
                            break
                    if ok_m:
                        sm += 1
            if cur_dyn + yield_f * sm * sm >= goal:
                early_cashout = True
                break
        if not changed and active:
            for pause in range(2):
                continue
            continue
        ready = []
        for g in dirty:
            if handles[g] == None:
                ready.append(g)
        for g in ready:
            dirty.remove(g)
            if not remaining[g]:
                continue
            feeds = []
            for k in links[g]:
                if handles[k] != None:
                    feeds.append(handles[k])
            h = spawn_drone(ur_dy_start_zone, g, maps[g], size, center, depth, goal, state, feeds, False, get_time() + 0.35)
            if h != None:
                handles[g] = h
                active.append(g)
            else:
                dirty.add(g)
                break
        if not active:
            if ur_dy_finish_pockets(state, maps, owner, all_near, remaining, dirty, num_zones) > 0:
                continue
            cur_dyn = num_items(Items.Dynamite)
            if mines_found >= 4 and cur_dyn + yield_f * mines_found * mines_found >= goal:
                sm = 0
                for mc in range(n_cells):
                    if state[mc] == 2:
                        ok_m = True
                        for mnb in all_near[mc]:
                            if state[mnb] < 2:
                                ok_m = False
                                break
                        if ok_m:
                            sm += 1
                if cur_dyn + yield_f * sm * sm >= goal:
                    early_cashout = True
                    break
            ur_d_move_to(center % size, center // size, size)
            if get_pos_z() < depth - 1 or measure() == None:
                ended = True
                break
            guess = -1
            for c in range(n_cells):
                if state[c] == 1:
                    guess = c
                    break
            if guess < 0:
                if guesses >= 4:
                    break
                guess = ur_dy_pick_guess(state, all_near, size)
                guesses += 1
            if guess < 0:
                break
            ur_d_move_to(guess % size, guess // size, size)
            while get_pos_z() > depth:
                if get_hardness() >= 10000000 or not dig():
                    break
            if get_pos_z() == depth and get_ground_type() == Grounds.Dynamite:
                dig()
            if get_pos_z() < depth - 1 or num_items(Items.Dynamite) >= goal:
                ended = True
                break
            if get_entity_type() == Entities.Dynamite:
                exploded = True
                break
            gnum = measure()
            if gnum == None:
                ended = True
                break
            state[guess] = 3 + gnum
            revealed += 1
            remaining[owner[guess]] -= 1
            if gnum == 0:
                for nb in all_near[guess]:
                    if state[nb] == 0:
                        state[nb] = 1
                        dirty.add(owner[nb])
            dirty.add(owner[guess])
            if guess in border_zones:
                for k2 in border_zones[guess]:
                    dirty.add(k2)
    if early_cashout:
        ur_d_move_to(center % size, center // size, size)
        if get_ground_type() == Grounds.Soot and measure() != None:
            dig()
    for g in active:
        h = handles[g]
        while h != None:
            packet, h, ignored = wait_for(h)
    if early_cashout:
        return "cashout", True
    if exploded:
        ur_d_move_to(center % size, center // size, size)
        if get_ground_type() == Grounds.Soot and measure() != None:
            dig()
        return "mine", True
    if not ended:
        ur_d_move_to(center % size, center // size, size)
        if get_pos_z() < depth - 1 or measure() == None:
            return "ended", False
        if get_ground_type() == Grounds.Soot and measure() != None:
            dig()
        return "settled", True
    return "ended", False
def ur_dynamite_stock_fast(goal):
    ur_set_size(12)
    deadline = min(6900, get_time() + 3600)
    size = get_world_size()
    workers = max_drones()
    num_zones = 12
    if workers < 16:
        num_zones = 6
    geo = ur_dy_build_geo(size, num_zones)
    cx = size // 2
    cy = size // 2
    need_clear = True
    for cycle in range(512):
        cur_dyn = num_items(Items.Dynamite)
        if cur_dyn >= goal:
            if UR_TRACE:
                quick_print("dynamite_done", True, get_time(), cur_dyn)
            return
        if get_time() > deadline:
            return
        if need_clear:
            clear()
            need_clear = False
        if not ur_d_move_to(cx, cy, size):
            need_clear = True
            continue
        rem_dyn = goal - cur_dyn
        if cur_dyn < 1500:
            if not ur_jh_shaft(cx, cy, -96, Grounds.Dynamite, False, deadline):
                need_clear = True
                continue
            if get_ground_type() != Grounds.Dynamite:
                need_clear = True
                continue
        else:
            if rem_dyn > 4000 and get_pos_z() > -672:
                if not ur_blast_express(cx, cy, -672, deadline):
                    need_clear = True
                    continue
            cur_z = get_pos_z()
            target_z = cur_z - 224
            if not ur_jh_shaft(cx, cy, target_z, Grounds.Dynamite, True, deadline):
                need_clear = True
                continue
            if get_ground_type() != Grounds.Dynamite:
                if get_hardness() >= 10000000:
                    need_clear = True
                continue
        depth = get_pos_z()
        before = num_items(Items.Dynamite)
        if not dig():
            need_clear = True
            continue
        if get_pos_z() < depth - 1 or measure() == None:
            continue
        status, exploded = ur_dy_solve_board(geo, depth, num_zones, goal)
        gained = num_items(Items.Dynamite) - before
        if UR_TRACE:
            quick_print("underground_reset_sweeper_cycle", cycle, depth, status, exploded, gained, get_time(), num_items(Items.Dynamite))
        if num_items(Items.Dynamite) >= goal:
            if UR_TRACE:
                quick_print("dynamite_done", True, get_time(), num_items(Items.Dynamite))
            return
        if get_hardness() >= 10000000:
            need_clear = True
def ur_bamboo_small(goal):
    ur_set_size(12)
    size = get_world_size()
    workers = min(size, max_drones())
    factor = 2 ** (num_unlocked(Unlocks.Bamboo) - 1)
    stems_per_drone = 3
    reserve = (workers * stems_per_drone + 4) * factor
    if num_items(Items.Rice) < reserve:
        if not ur_need(Items.Rice, reserve):
            return False
    clear()
    deadline = min(6900, get_time() + 180)
    ok = ur_bamboo_small_tree(0, workers, size, stems_per_drone, goal, deadline)
    if UR_TRACE:
        quick_print("bamboo_small_done", ok, get_time(), num_items(Items.Bamboo), num_items(Items.Rice))
    return num_items(Items.Bamboo) >= goal
def ur_bamboo_small_tree(lo, hi, size, stems_per_drone, goal, deadline):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_bamboo_small_tree, mid, hi, size, stems_per_drone, goal, deadline)
        if h == None:
            break
        handles.append(h)
        hi = mid
    ok = ur_b_small_worker(lo, size, stems_per_drone, goal, deadline)
    for h in handles:
        if not wait_for(h):
            ok = False
    return ok
def ur_b_small_worker(y, size, stems_per_drone, goal, deadline):
    lowest = 1.0
    max_g1 = 4
    ur_d_move_to(0, y, size)
    for x in range(1, stems_per_drone + 1):
        move(East)
        if get_ground_type() != Grounds.Soil:
            till()
        if not plant(Entities.Bamboo):
            return False
        f1 = measure()
        if f1 != None and f1 > max_g1:
            max_g1 = f1
        lv = ur_b_water(0.95)
        if lv < lowest:
            lowest = lv
    ur_b_wait(get_time() + max_g1 / (1 + 4 * lowest) + 0.08, deadline)
    hover(18)
    ur_d_move_to(0, y, size)
    hover(0)
    for x in range(1, stems_per_drone + 1):
        move(East)
        if num_items(Items.Bamboo) >= goal:
            return True
    hover(18)
    return True
def ur_bamboo_stock_late(goal, b_size):
    ur_set_size(b_size)
    size = get_world_size()
    workers = max_drones()
    deadline = min(6900, get_time() + 900)
    clear()
    planted_data = ur_b_plant_tree(0, workers, workers, size)
    while num_unlocked(Unlocks.Bamboo) < 4:
        if not unlock(Unlocks.Bamboo):
            break
    if UR_TRACE:
        quick_print("bamboo_late_upgraded", num_unlocked(Unlocks.Bamboo), get_time(), num_items(Items.Rice))
    ur_b_cut_tree(0, workers, workers, size, goal, deadline, planted_data)
    if UR_TRACE:
        quick_print("bamboo_late_done", get_time(), num_items(Items.Bamboo), num_items(Items.Rice))
    if num_items(Items.Bamboo) < goal:
        if goal - num_items(Items.Bamboo) <= 28000:
            if ur_bamboo_small(goal):
                return
        ur_bamboo_stock(goal)
def ur_b_plant_tree(lo, hi, workers, size):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_b_plant_tree, mid, hi, workers, size)
        if h == None:
            break
        handles.append(h)
        hi = mid
    res = {lo: ur_b_plant_worker(lo, workers, size)}
    for h in handles:
        sub = wait_for(h)
        for k in sub:
            res[k] = sub[k]
    return res
def ur_b_plant_worker(w, workers, size):
    wells = []
    bs = size // 4
    for by in range(4):
        for bx in range(4):
            for wy in range(by * bs, by * bs + bs):
                for wx in range(bx * bs, bx * bs + bs):
                    if (wx + 2 * wy) % 4 == 0:
                        wells.append((wx, wy))
    total_w = len(wells)
    lo_w = (w * total_w) // workers
    hi_w = ((w + 1) * total_w) // workers
    my_wells = wells[lo_w:hi_w]
    n_my = len(my_wells)
    if n_my == 0:
        return ([], [], [])
    dirs3 = ((East, West), (West, East), (North, South))
    flowers = []
    for _ in range(n_my * 3):
        flowers.append(0)
    wt = []
    for _ in range(n_my):
        wt.append(0.0)
    for wi in range(n_my):
        wx, wy = my_wells[wi]
        ur_d_move_to(wx, wy, size)
        base_i = wi * 3
        w_tr = 0.0
        for k in range(3):
            fd, rd = dirs3[k]
            move(fd)
            if get_ground_type() != Grounds.Soil:
                till()
            if not plant(Entities.Bamboo):
                return (my_wells, flowers, wt)
            f1 = measure()
            if f1 == 2 and num_items(Items.Rice) >= 1245:
                harvest()
                if plant(Entities.Bamboo):
                    f1 = measure()
            flowers[base_i + k] = f1
            lv = ur_b_water(0.95)
            tr = get_time() + f1 / (1.0 + 4.0 * lv * 0.96) + 0.04
            if tr > w_tr:
                w_tr = tr
            move(rd)
        wt[wi] = w_tr
    return (my_wells, flowers, wt)
def ur_b_cut_tree(lo, hi, workers, size, goal, deadline, planted_data):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_b_cut_tree, mid, hi, workers, size, goal, deadline, planted_data)
        if h == None:
            break
        handles.append(h)
        hi = mid
    ok = ur_b_cut_worker(lo, size, goal, deadline, planted_data[lo])
    for h in handles:
        if not wait_for(h):
            ok = False
    return ok
def ur_b_cut_worker(w, size, goal, deadline, pdata):
    my_wells, flowers, wt = pdata
    n_my = len(my_wells)
    if n_my == 0:
        return True
    dirs3 = ((East, West), (West, East), (North, South))
    for cycle in range(16):
        if num_items(Items.Bamboo) >= goal:
            return True
        if get_time() >= deadline:
            return False
        if n_my == 2:
            if wt[1] < wt[0]:
                ord1 = (1, 0)
            else:
                ord1 = (0, 1)
        elif n_my == 3:
            a, b, c = 0, 1, 2
            if wt[b] < wt[a]:
                a, b = b, a
            if wt[c] < wt[b]:
                b, c = c, b
            if wt[b] < wt[a]:
                a, b = b, a
            ord1 = (a, b, c)
        else:
            ord1 = range(n_my)
        did_fin1 = False
        for wi in ord1:
            if num_items(Items.Bamboo) >= goal:
                hover(18)
                return True
            ur_b_wait(wt[wi], deadline)
            wx, wy = my_wells[wi]
            hover(18)
            ur_d_move_to(wx, wy, size)
            if did_fin1 or (cycle >= 2 and goal >= 100000 and num_items(Items.Bamboo) >= goal - 18000):
                did_fin1 = True
                hover(0)
                for k in range(3):
                    fd, rd = dirs3[k]
                    move(fd)
                    if num_items(Items.Bamboo) >= goal:
                        hover(18)
                        return True
                    move(rd)
                continue
            base_i = wi * 3
            w_tr = 0.0
            for k in range(3):
                fd, rd = dirs3[k]
                f1 = flowers[base_i + k]
                hover(f1)
                move(fd)
                f2 = measure()
                lv = get_water()
                if lv < 0.75 and num_items(Items.Water) >= 12:
                    if use_item(Items.Water, 1):
                        lv = get_water()
                move(rd)
                if f2 != None:
                    flowers[base_i + k] = f2
                    tr = get_time() + (f2 - f1) / (1.0 + 4.0 * lv * 0.96) + 0.04
                    if tr > w_tr:
                        w_tr = tr
            wt[wi] = w_tr
        if did_fin1:
            hover(18)
            return True
        if n_my == 2:
            if wt[1] < wt[0]:
                ord2 = (1, 0)
            else:
                ord2 = (0, 1)
        elif n_my == 3:
            a, b, c = 0, 1, 2
            if wt[b] < wt[a]:
                a, b = b, a
            if wt[c] < wt[b]:
                b, c = c, b
            if wt[b] < wt[a]:
                a, b = b, a
            ord2 = (a, b, c)
        else:
            ord2 = range(n_my)
        did_fin2 = False
        for wi in ord2:
            if num_items(Items.Bamboo) >= goal:
                hover(18)
                return True
            ur_b_wait(wt[wi], deadline)
            wx, wy = my_wells[wi]
            hover(18)
            ur_d_move_to(wx, wy, size)
            if did_fin2 or (cycle >= 2 and goal >= 100000 and num_items(Items.Bamboo) >= goal - 52000):
                did_fin2 = True
                hover(0)
                for k in range(3):
                    fd, rd = dirs3[k]
                    move(fd)
                    if num_items(Items.Bamboo) >= goal:
                        hover(18)
                        return True
                    move(rd)
                continue
            base_i = wi * 3
            w_tr = 0.0
            for k in range(3):
                fd, rd = dirs3[k]
                f2 = flowers[base_i + k]
                hover(f2)
                move(fd)
                f3 = measure()
                lv = get_water()
                move(rd)
                if f3 != None:
                    flowers[base_i + k] = f3
                    tr = get_time() + (f3 - f2) / (1.0 + 4.0 * lv * 0.96) + 0.04
                    if tr > w_tr:
                        w_tr = tr
            wt[wi] = w_tr
        if did_fin2:
            hover(18)
            return True
        if n_my == 2:
            if wt[1] < wt[0]:
                ord3 = (1, 0)
            else:
                ord3 = (0, 1)
        elif n_my == 3:
            a, b, c = 0, 1, 2
            if wt[b] < wt[a]:
                a, b = b, a
            if wt[c] < wt[b]:
                b, c = c, b
            if wt[b] < wt[a]:
                a, b = b, a
            ord3 = (a, b, c)
        else:
            ord3 = range(n_my)
        did_root = False
        for wi in ord3:
            if num_items(Items.Bamboo) >= goal:
                hover(18)
                return True
            ur_b_wait(wt[wi], deadline)
            wx, wy = my_wells[wi]
            hover(18)
            ur_d_move_to(wx, wy, size)
            if did_root or (cycle >= 1 and goal >= 100000 and num_items(Items.Bamboo) >= goal - 108000):
                did_root = True
                hover(0)
                for k in range(3):
                    fd, rd = dirs3[k]
                    move(fd)
                    if num_items(Items.Bamboo) >= goal:
                        hover(18)
                        return True
                    move(rd)
                continue
            hover(1)
            base_i = wi * 3
            w_tr = 0.0
            for k in range(3):
                fd, rd = dirs3[k]
                move(fd)
                if num_items(Items.Bamboo) >= goal:
                    hover(18)
                    return True
                f1 = measure()
                lv = ur_b_water(0.95)
                move(rd)
                if f1 != None:
                    flowers[base_i + k] = f1
                    tr = get_time() + (f1 - 1) / (1.0 + 4.0 * lv * 0.96) + 0.04
                    if tr > w_tr:
                        w_tr = tr
            wt[wi] = w_tr
        if did_root:
            hover(18)
            return True
    hover(18)
    return num_items(Items.Bamboo) >= goal
def ur_bamboo_stock(goal):
    ur_set_size(12)
    size = get_world_size()
    workers = max_drones()
    factor = 2 ** (num_unlocked(Unlocks.Bamboo) - 1)
    reserve = 132 * factor
    deadline = min(6900, get_time() + 900)
    for attempt in range(4):
        cur_b = num_items(Items.Bamboo)
        if cur_b >= goal:
            break
        if attempt > 0:
            if goal - cur_b <= 28000:
                if ur_bamboo_small(goal):
                    break
            if num_items(Items.Rice) < reserve:
                if not ur_need(Items.Rice, reserve):
                    break
        clear()
        ok = ur_bamboo_tree(0, workers, workers, size, goal, deadline)
        if UR_TRACE:
            quick_print("bamboo_done", ok, attempt, get_time(), num_items(Items.Bamboo), num_items(Items.Rice))
def ur_bamboo_tree(lo, hi, workers, size, goal, deadline):
    handles = []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h = spawn_drone(ur_bamboo_tree, mid, hi, workers, size, goal, deadline)
        if h == None:
            break
        handles.append(h)
        hi = mid
    ok = ur_b_worker(lo, workers, size, goal, deadline)
    for h in handles:
        if not wait_for(h):
            ok = False
    return ok
def ur_b_wait(target, deadline):
    while get_time() + 1.0 < target and get_time() < deadline:
        do_a_flip()
    while get_time() < target and get_time() < deadline:
        for _ in range(16):
            continue
def ur_b_water(target):
    lv = get_water()
    if lv < target:
        need = ((target - lv) * 4) // 1
        if need < 1:
            need = 1
        avail = num_items(Items.Water) - 10
        if avail < 0:
            avail = 0
        if need > avail:
            need = avail
        if need > 0 and use_item(Items.Water, need):
            lv = get_water()
    return lv
def ur_b_worker(w, workers, size, goal, deadline):
    wells = []
    for by in range(4):
        for bx in range(4):
            for wy in range(by * 3, by * 3 + 3):
                for wx in range(bx * 3, bx * 3 + 3):
                    if (wx + 2 * wy) % 4 == 0:
                        wells.append((wx, wy))
    total_w = len(wells)
    lo_w = (w * total_w) // workers
    hi_w = ((w + 1) * total_w) // workers
    my_wells = wells[lo_w:hi_w]
    n_my = len(my_wells)
    if n_my == 0:
        return True
    dirs3 = ((East, West), (West, East), (North, South))
    flowers = []
    for _ in range(n_my * 3):
        flowers.append(0)
    wt = []
    for _ in range(n_my):
        wt.append(0.0)
    factor = 2 ** (num_unlocked(Unlocks.Bamboo) - 1)
    for wi in range(n_my):
        wx, wy = my_wells[wi]
        ur_d_move_to(wx, wy, size)
        base_i = wi * 3
        w_tr = 0.0
        for k in range(3):
            fd, rd = dirs3[k]
            move(fd)
            if get_ground_type() != Grounds.Soil:
                till()
            if not plant(Entities.Bamboo):
                return False
            f1 = measure()
            if f1 == 2 and num_items(Items.Rice) >= factor * 16:
                harvest()
                if plant(Entities.Bamboo):
                    f1 = measure()
            flowers[base_i + k] = f1
            lv = ur_b_water(0.95)
            tr = get_time() + f1 / (1.0 + 4.0 * lv * 0.96) + 0.04
            if tr > w_tr:
                w_tr = tr
            move(rd)
        wt[wi] = w_tr

    for cycle in range(16):
        if num_items(Items.Bamboo) >= goal:
            return True
        if get_time() >= deadline:
            return False
        if n_my == 2:
            if wt[1] < wt[0]:
                ord1 = (1, 0)
            else:
                ord1 = (0, 1)
        elif n_my == 3:
            a, b, c = 0, 1, 2
            if wt[b] < wt[a]:
                a, b = b, a
            if wt[c] < wt[b]:
                b, c = c, b
            if wt[b] < wt[a]:
                a, b = b, a
            ord1 = (a, b, c)
        else:
            ord1 = range(n_my)
        did_fin1 = False
        for wi in ord1:
            if num_items(Items.Bamboo) >= goal:
                hover(18)
                return True
            ur_b_wait(wt[wi], deadline)
            wx, wy = my_wells[wi]
            hover(18)
            ur_d_move_to(wx, wy, size)
            if did_fin1 or (cycle >= 2 and goal >= 100000 and num_items(Items.Bamboo) >= goal - 18000):
                did_fin1 = True
                hover(0)
                for k in range(3):
                    fd, rd = dirs3[k]
                    move(fd)
                    if num_items(Items.Bamboo) >= goal:
                        hover(18)
                        return True
                    move(rd)
                continue
            base_i = wi * 3
            w_tr = 0.0
            for k in range(3):
                fd, rd = dirs3[k]
                f1 = flowers[base_i + k]
                hover(f1)
                move(fd)
                f2 = measure()
                lv = get_water()
                if lv < 0.75 and num_items(Items.Water) >= 12:
                    if use_item(Items.Water, 1):
                        lv = get_water()
                move(rd)
                if f2 != None:
                    flowers[base_i + k] = f2
                    tr = get_time() + (f2 - f1) / (1.0 + 4.0 * lv * 0.96) + 0.04
                    if tr > w_tr:
                        w_tr = tr
            wt[wi] = w_tr
        if did_fin1:
            hover(18)
            return True

        if n_my == 2:
            if wt[1] < wt[0]:
                ord2 = (1, 0)
            else:
                ord2 = (0, 1)
        elif n_my == 3:
            a, b, c = 0, 1, 2
            if wt[b] < wt[a]:
                a, b = b, a
            if wt[c] < wt[b]:
                b, c = c, b
            if wt[b] < wt[a]:
                a, b = b, a
            ord2 = (a, b, c)
        else:
            ord2 = range(n_my)
        did_fin2 = False
        for wi in ord2:
            if num_items(Items.Bamboo) >= goal:
                hover(18)
                return True
            ur_b_wait(wt[wi], deadline)
            wx, wy = my_wells[wi]
            hover(18)
            ur_d_move_to(wx, wy, size)
            if did_fin2 or (cycle >= 2 and goal >= 100000 and num_items(Items.Bamboo) >= goal - 52000):
                did_fin2 = True
                hover(0)
                for k in range(3):
                    fd, rd = dirs3[k]
                    move(fd)
                    if num_items(Items.Bamboo) >= goal:
                        hover(18)
                        return True
                    move(rd)
                continue
            base_i = wi * 3
            w_tr = 0.0
            for k in range(3):
                fd, rd = dirs3[k]
                f2 = flowers[base_i + k]
                hover(f2)
                move(fd)
                f3 = measure()
                lv = get_water()
                move(rd)
                if f3 != None:
                    flowers[base_i + k] = f3
                    tr = get_time() + (f3 - f2) / (1.0 + 4.0 * lv * 0.96) + 0.04
                    if tr > w_tr:
                        w_tr = tr
            wt[wi] = w_tr
        if did_fin2:
            hover(18)
            return True

        if n_my == 2:
            if wt[1] < wt[0]:
                ord3 = (1, 0)
            else:
                ord3 = (0, 1)
        elif n_my == 3:
            a, b, c = 0, 1, 2
            if wt[b] < wt[a]:
                a, b = b, a
            if wt[c] < wt[b]:
                b, c = c, b
            if wt[b] < wt[a]:
                a, b = b, a
            ord3 = (a, b, c)
        else:
            ord3 = range(n_my)
        did_root = False
        for wi in ord3:
            if num_items(Items.Bamboo) >= goal:
                hover(18)
                return True
            ur_b_wait(wt[wi], deadline)
            wx, wy = my_wells[wi]
            hover(18)
            ur_d_move_to(wx, wy, size)
            if did_root or (cycle >= 1 and goal >= 100000 and num_items(Items.Bamboo) >= goal - 108000):
                did_root = True
                hover(0)
                for k in range(3):
                    fd, rd = dirs3[k]
                    move(fd)
                    if num_items(Items.Bamboo) >= goal:
                        hover(18)
                        return True
                    move(rd)
                continue
            hover(1)
            base_i = wi * 3
            w_tr = 0.0
            for k in range(3):
                fd, rd = dirs3[k]
                move(fd)
                if num_items(Items.Bamboo) >= goal:
                    hover(18)
                    return True
                f1 = measure()
                lv = ur_b_water(0.95)
                move(rd)
                if f1 != None:
                    flowers[base_i + k] = f1
                    tr = get_time() + (f1 - 1) / (1.0 + 4.0 * lv * 0.96) + 0.04
                    if tr > w_tr:
                        w_tr = tr
            wt[wi] = w_tr
        if did_root:
            hover(18)
            return True
    hover(18)
    return num_items(Items.Bamboo) >= goal
if __name__ == "__main__":
	lb_fastest_underground_reset()
