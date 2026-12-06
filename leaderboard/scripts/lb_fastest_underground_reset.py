from __builtins__ import *
# 完整轮时间：30:19.157（原版地下重置场景游戏随机 12/12 轮，累计 21,829.890 游戏秒，95% CI ±46.787 秒，实机待验证）。

def lb_fastest_underground_reset():
    if not run_plan(UNLOCK_PLAN):
        return
    if get_world_size() != 8 or max_drones() != 4 or num_drones() != 1 or num_unlocked(Unlocks.Polyculture) != 1 or num_unlocked(Unlocks.Fertilizer) != 2:
        quick_print("underground_reset_failed", "surface_handoff", get_time())
        return
    if UR_TRACE:
        quick_print("underground_reset_prefix", get_time(), max_drones(), get_world_size(), num_items(Items.Power))

    if not ur_buy_eight():
        return

    # 地下科技链：按实际支付并按资源依赖倒序筹资（Quartz -> Iron -> Coal），一次筹齐 7600 金。
    stages = [
        (Unlocks.Mining, 2), (Unlocks.Coal, 1), (Unlocks.Rice, 1),
        (Unlocks.Mining, 3), (Unlocks.Rice, 3), (Unlocks.Coal, 2),
        (Unlocks.Iron, 1), (Unlocks.Mining, 4), (Unlocks.Bamboo, 1),
        (Unlocks.Mining, 5), (Unlocks.Prospecting, 1), (Unlocks.Iron, 2),
        (Unlocks.Mining, 6), (Unlocks.Rice, 4), (Unlocks.Coal, 3),
        (Unlocks.Iron, 4), (Unlocks.Quartz, 2), (Unlocks.Ore_Boost, 1), (Unlocks.Quartz, 3), (Unlocks.Bamboo, 3),
        (Unlocks.Mining, 7), (Unlocks.Mushrooms, 3), (Unlocks.Mining, 8),
        (Unlocks.Bamboo, 4), (Unlocks.Dynamite, 4), (Unlocks.Pumpkins, 3),
        (Unlocks.Expand, 6), (Unlocks.Underground_Leaderboard, 1),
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
                    if num_items(Items.Power) < 100:
                        power_goal = 900
                        if tech == Unlocks.Underground_Leaderboard:
                            power_goal = 500
                        if not ur_power_stock(power_goal):
                            quick_print("underground_reset_failed", "power", tech)
                            return
                    target_amt = cost[item]
                    # Mushrooms 2 时一次筹齐 7600 金（覆盖 Mushrooms 2/3 与 Dynamite 1）
                    if item == Items.Gold and tech == Unlocks.Mushrooms and num_unlocked(Unlocks.Mushrooms) == 1:
                        target_amt = max(target_amt, 7600)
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


def ur_buy_eight():
    goal = get_cost(Unlocks.Megafarm)[Items.Gold]
    if not ur_shared_maze_gold(goal) or not unlock(Unlocks.Megafarm):
        quick_print("underground_reset_failed", "buy_eight", get_time())
        return False
    clear()
    return True


def ur_shared_maze_gold(goal):
    size = get_world_size()
    multiplier = 2 ** (num_unlocked(Unlocks.Mazes) - 1)
    treasure = size * size * multiplier
    for _ in range(8):
        if num_items(Items.Gold) >= goal:
            return True
        count = min(300, (goal - num_items(Items.Gold) + treasure - 1) // treasure)
        weird = (count + 8) * size * multiplier
        if not ur_power_stock(max(240, (count // 4 + 12) * max_drones())):
            return False
        if not basic({Items.Weird_Substance: weird}):
            return False
        maze_round(size, goal)
    return num_items(Items.Gold) >= goal


def ur_guarded_use(item, amount=1):
    stock = num_items(item)
    if (item == Items.Water or item == Items.Fertilizer) and stock < amount * max_drones():
        return False
    return stock >= amount and use_item(item, amount)


def ur_guarded_carrot(crop):
    cost = get_cost(crop)
    return num_items(Items.Hay) >= cost[Items.Hay] and num_items(Items.Wood) >= cost[Items.Wood] and plant(crop)


# 地表前缀据 u9g/the-farmer-was-replaced@fa01a2a 适配。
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
	else:
		for d in (North, North, East, North, West):
			plant(e_bush)
			move(d)
		e_o_b(North)
		e_o_b(North)
		e_o_b(East)
		e_wh()
		if unlock(u_spd):
			y = -1
		e_o_pmw(North)
		if y >= 0:
			if unlock(u_spd):
				y = -1
		plant(e_bush)
		move(West)
	if y >= 0:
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

EARLY_3X3_COL0_CARROT_COUNT = 0

EARLY_3X3_COL0_ALL_CARROTS = False

EARLY_3X3_COL0_WATER_SKIP = False

EARLY_3X3_CAR5_NEW = True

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
	if num_items(ITEM_WATER):
		if get_water() < 0.7:
			ur_guarded_use(ITEM_WATER)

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
	ur_guarded_carrot(ENTITY_CARROT)
	if w3:
		if get_water() < w3:
			ur_guarded_use(ITEM_WATER)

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
					ur_guarded_use(ITEM_WATER)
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
		ur_guarded_carrot(ENTITY_CARROT)
	return False

def e_3_pl_cw():
	ur_guarded_carrot(ENTITY_CARROT)
	if num_items(ITEM_WATER):
		if get_water() < 0.25:
			ur_guarded_use(ITEM_WATER)

def e_3_pl_c(should_water):
	if not EARLY_3X3_COL0_ALL_CARROTS:
		if get_ground_type() != GROUND_SOIL:
			till()
	ur_guarded_carrot(ENTITY_CARROT)
	if should_water:
		if num_items(ITEM_WATER):
			if get_water() < 0.25:
				ur_guarded_use(ITEM_WATER)

def e_3_c2_c0():
	global EARLY_3X3_CAR5_NEW
	if can_harvest():
		if num_items(ITEM_CARROT) < 20:
			harvest()
			EARLY_3X3_CAR5_NEW = True
			if num_items(ITEM_CARROT) < 20:
				if num_items(ITEM_HAY) >= 4:
					if num_items(ITEM_WOOD) >= 4:
						e_3_pl_cw()
						EARLY_3X3_CAR5_NEW = False
			else:
				plant(ENTITY_BUSH)
				EARLY_3X3_CAR5_NEW = False
	elif EARLY_3X3_CAR5_NEW:
		if num_items(ITEM_CARROT) < 20:
			e = get_entity_type()
			if e == ENTITY_CARROT:
				EARLY_3X3_CAR5_NEW = False
			elif num_items(ITEM_HAY) >= 4:
				if num_items(ITEM_WOOD) >= 4:
					if e:
						harvest()
					ur_guarded_carrot(ENTITY_CARROT)
					EARLY_3X3_CAR5_NEW = False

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
							ur_guarded_carrot(ENTITY_CARROT)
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
		e_3_w7()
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
		ur_guarded_carrot(ENTITY_CARROT)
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

def e_3_wt():
	if get_water() >= 0.45:
		if get_entity_type() == ENTITY_TREE:
			while not can_harvest():
				pass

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
	m_nne = (North, North, East)
	m_sse = (South, South, East)
	t1 = num_unlocked(UNLOCK_TREES) >= 1
	if not t1:
		if x == 1:
			for mv in m_sse:
				if can_harvest():
					harvest()
					if not t1 and unlock(UNLOCK_TREES):
						t1 = True
					plant(ENTITY_BUSH)
				elif e_3_b_unr():
					if not t1 and unlock(UNLOCK_TREES):
						t1 = True
					plant(ENTITY_BUSH)
				move(mv)
			x = 2
		if not t1 and x == 2:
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
	c0b = False
	wlim = 50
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
					c0b = True
					wlim = 35
					if not EARLY_3X3_COL0_ALL_CARROTS:
						EARLY_3X3_COL0_CARROT_COUNT = 0
				else:
					e_3_pc0(w3)
					if get_water() >= 0.15:
						wcnt += 1
			else:
				if e_3_c0_unr(w3, clim):
					c0b = True
					wlim = 35
				elif get_water() >= 0.15:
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
		if ic < 49:
			if ic < 34:
				e_3_s3_lap()
			e_3_s3_lap()
			continue
		for mv in m_nne:
			rdy = can_harvest()
			if not rdy:
				rdy = e_3_c0_hi_unr(clim)
			if rdy:
				harvest()
				if num_items(ITEM_WOOD) >= 50:
					if unlock(UNLOCK_TREES):
						t1 = True
						break
				if num_items(ITEM_CARROT) >= clim and num_items(ITEM_WOOD) < 50:
					plant(ENTITY_BUSH)
					c0b = True
					wlim = 35
				else:
					ur_guarded_carrot(ENTITY_CARROT)
			move(mv)
		if t1:
			break
		chk_c1 = num_items(ITEM_CARROT) >= 88 and num_items(ITEM_WOOD) >= 35
		for mv in m_sse:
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
		if num_items(ITEM_HAY) < 55:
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
			if ur_guarded_use(ITEM_WATER):
				if get_water() < 0.55:
					ur_guarded_use(ITEM_WATER)
		move(North)
		if get_entity_type() != ENTITY_BUSH:
			if can_harvest():
				harvest()
			plant(ENTITY_BUSH)
		move(East)
	while not s3:
		for mv in (North, North, West):
			e = get_entity_type()
			if e == ENTITY_CARROT:
				e_wh()
				if unlock(Unlocks.Speed):
					plant(ENTITY_BUSH)
					s3 = True
					break
				if num_items(ITEM_CARROT) >= 50:
					# Speed 3's carrots are in hand and only its wood is missing: a bush (wood)
					# instead of another carrot (which costs wood)
					plant(ENTITY_BUSH)
				elif num_items(ITEM_WOOD) >= 1 and num_items(ITEM_HAY) >= 1:
					ur_guarded_carrot(ENTITY_CARROT)
					if get_water() < 0.2:
						ur_guarded_use(ITEM_WATER)
				elif num_items(ITEM_HAY) < 1:
					plant(ENTITY_GRASS)
				else:
					plant(ENTITY_BUSH)
			else:
				if can_harvest():
					harvest()
					if unlock(Unlocks.Speed):
						plant(ENTITY_BUSH)
						s3 = True
						break
				elif e:
					e_wh()
					if unlock(Unlocks.Speed):
						plant(ENTITY_BUSH)
						s3 = True
						break
				if get_ground_type() != GROUND_SOIL:
					till()
				if num_items(ITEM_CARROT) >= 50:
					# Speed 3's carrots are in hand and only its wood is missing: a bush (wood)
					# instead of another carrot (which costs wood)
					plant(ENTITY_BUSH)
				elif num_items(ITEM_WOOD) >= 1 and num_items(ITEM_HAY) >= 1:
					ur_guarded_carrot(ENTITY_CARROT)
					if get_water() < 0.2:
						ur_guarded_use(ITEM_WATER)
				elif num_items(ITEM_HAY) < 1:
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
		if get_water() < 0.55:
			ur_guarded_use(ITEM_WATER)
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
				if wv < 0.65:
					if ur_guarded_use(ITEM_WATER):
						wv += 0.25
						if wv < 0.65:
							if ur_guarded_use(ITEM_WATER):
								wv += 0.25
				if ih <= 250 and wv >= 0.65:
					e_o_h10()
				else:
					sk = (299 - ih) // 5
					if sk > 0:
						if wv >= 0.65:
							for iter_idx in range(sk):
								harvest()
						else:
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
				if wv < 0.65:
					if ur_guarded_use(ITEM_WATER):
						wv += 0.25
				if ih <= 200 and wv >= 0.65:
					e_o_h10()
				else:
					sk = (299 - ih) // 10
					if sk > 0:
						if wv >= 0.65:
							for iter_idx in range(sk):
								harvest()
						else:
							for iter_idx in range(sk):
								e_wh()
					else:
						e_wh()
	plant(ENTITY_TREE)
	e_3_w7()
	move(South)
	if can_harvest():
		harvest()
	move(West)
	nw2 = num_unlocked(Unlocks.Watering) < 2
	nc2 = num_unlocked(UNLOCK_CARROTS) < 2
	st = 0
	e_3_e3_u()
	move(West)
	e_3_c2_car(False)
	move(South)
	for mv, do_w in ((South, True), (West, False)):
		e_3_pt()
		if do_w:
			e_3_w7()
		move(mv)
	move(South)
	if can_harvest():
		harvest()
	move(West)
	if can_harvest():
		harvest()
		if nw2 and unlock(Unlocks.Watering):
			nw2 = False
		plant(ENTITY_TREE)
		e_3_w7()
	move(West)
	e_3_c2_car(False)
	move(South)
	ng3 = num_unlocked(UNLOCK_GRASS) < 3
	while ng3:
		e_3_wt()
		if can_harvest():
			harvest()
			if nw2:
				if unlock(Unlocks.Watering):
					nw2 = False
			elif unlock(UNLOCK_GRASS):
				ng3 = False
				plant(ENTITY_TREE)
				break
			plant(ENTITY_TREE)
		e_3_w7()
		move(South)
		if can_harvest():
			harvest()
			if nw2:
				if unlock(Unlocks.Watering):
					nw2 = False
			elif unlock(UNLOCK_GRASS):
				ng3 = False
				plant(ENTITY_TREE)
				break
			plant(ENTITY_TREE)
		move(West)
		e_3_wt()
		if can_harvest():
			harvest()
			if nw2:
				if unlock(Unlocks.Watering):
					nw2 = False
			elif unlock(UNLOCK_GRASS):
				ng3 = False
				break
			plant(ENTITY_TREE)
		e_3_w7()
		move(South)
		if can_harvest():
			harvest()
		move(West)
		e_3_wt()
		if can_harvest():
			harvest()
			if nw2:
				if unlock(Unlocks.Watering):
					nw2 = False
			elif unlock(UNLOCK_GRASS):
				ng3 = False
				plant(ENTITY_TREE)
				break
			plant(ENTITY_TREE)
		e_3_w7()
		move(West)
		if EARLY_3X3_COL0_ALL_CARROTS:
			e_3_c2_c0()
		else:
			e_3_c2_car(False)
		move(South)
	if num_unlocked(UNLOCK_TREES) < 3:
		e_3_go(2, 1)
		plant(ENTITY_BUSH)
		move(North)
		if get_entity_type() != ENTITY_GRASS:
			harvest()
		if get_ground_type() == GROUND_SOIL:
			till()
		while True:
			ih = num_items(ITEM_HAY)
			if ih >= 1200:
				break
			wv = get_water()
			if wv < 0.65:
				if ur_guarded_use(ITEM_WATER):
					wv += 0.25
			if ih <= 1000 and wv >= 0.65:
				e_o_h10()
			else:
				sk = (1199 - ih) // 20
				if sk > 0:
					if wv >= 0.65:
						for iter_idx in range(sk):
							harvest()
					else:
						for iter_idx in range(sk):
							e_wh()
				else:
					e_wh()
		unlock(UNLOCK_TREES)
		if unlock(UNLOCK_EXPAND):
			return
		# Standing at (2,2): (0,2) is 1 East (ripe Tree), (0,1) is 1 South of (0,2) (ripe Carrot)!
		move(East)
		if True:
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
		st = 0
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
		ur_guarded_use(ITEM_WATER)
		while not can_harvest():
			continue
	harvest()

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

def e_pm_p0(bk, c):
	harvest()
	if get_ground_type() != GROUND_SOIL:
		till()
	plant(ENTITY_SUNFLOWER)
	bk[measure()][c] = get_time() + 1.75 / (0.25 + get_water())

def e_pm4_p1(bk, c):
	harvest()
	plant(ENTITY_SUNFLOWER)
	bk[measure()][c] = get_time() + 1.75 / (0.25 + get_water())

def e_pm_pf1(bk, c):
	plant(ENTITY_SUNFLOWER)
	m = measure()
	wv = get_water()
	if wv:
		if m >= 12:
			if True:
				if ur_guarded_use(ITEM_WATER):
					wv += 0.25
		bk[m][c] = get_time() + 1.75 / (0.25 + wv)
	elif m >= 10:
		if ur_guarded_use(ITEM_WATER):
			bk[m][c] = get_time() + 3.5
		else:
			bk[m][c] = get_time() + 7.0
	else:
		bk[m][c] = get_time() + 7.0

def e_pm4_p2(bk, c):
	till()
	e_pm_pf1(bk, c)

def e_pm6_f1(bk, c):
	harvest()
	if get_ground_type() != GROUND_SOIL:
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

STEPS_EAST_1 = (East,)

STEPS_EAST_2 = (East, East)

STEPS_WEST_1 = (West,)

STEPS_NORTH_1 = (North,)

STEPS_NORTH_2 = (North, North)

STEPS_SOUTH_1 = (South,)

POWER_MINI_6X6_DONE = False

MINI_POWER_4X4_DIST_TABLE = (0, 1, 2, 1, 2, 3, 2, 1, 2, 3, 2, 3, 4, 3, 2, 3, 4, 3, 2, 3, 2, 1, 2, 3, 2, 2, 3, 2, 1, 2, 3, 2, 3, 4, 3, 2, 3, 4, 3, 2, 3, 2, 1, 2, 3, 2, 1, 2, 1)

MINI_POWER_CURRENT_FLOWERS = 0

def power_mini():
	global MINI_POWER_CURRENT_FLOWERS
	global POWER_MINI_6X6_DONE
	n = get_world_size()
	bk = (None, None, None, None, None, None, None, {}, {}, {}, {}, {}, {}, {}, {}, {})
	cnt = 0
	miss = []
	nw = n * n
	px = get_pos_x()
	py = get_pos_y()
	if n == 4 and EARLY_4X4_PM4_SOIL and num_items(ITEM_POWER) < 1 and num_items(ITEM_CARROT) >= 17:
		n4c = (1, 2, 3, 0, 0, 0, 0, 8, 9, 10, 7, 0, 0, 0, 15, 16, 17, 14, 0, 0, 0, 22, 23, 24, 21)
		s4c = (3, 0, 1, 2, 0, 0, 0, 10, 7, 8, 9, 0, 0, 0, 17, 14, 15, 16, 0, 0, 0, 24, 21, 22, 23)
		e4c = (7, 8, 9, 10, 0, 0, 0, 14, 15, 16, 17, 0, 0, 0, 21, 22, 23, 24, 0, 0, 0, 0, 1, 2, 3)
		w4c = (21, 22, 23, 24, 0, 0, 0, 0, 1, 2, 3, 0, 0, 0, 7, 8, 9, 10, 0, 0, 0, 14, 15, 16, 17)
		if get_entity_type():
			harvest()
		if get_ground_type() != GROUND_SOIL:
			till()
		plant(ENTITY_SUNFLOWER)
		if get_water() < 0.28:
			ur_guarded_use(ITEM_WATER)
		c = px * 7 + py
		if not (py - px) % 4:
			MINI_POWER_CURRENT_FLOWERS = e_pm4_walk(bk, c, North, East, South, West, n4c, e4c, s4c, w4c)
		else:
			MINI_POWER_CURRENT_FLOWERS = e_pm4_walk(bk, c, East, North, West, South, e4c, n4c, w4c, s4c)
		cnt = 16
	elif n == 6 and not POWER_MINI_6X6_DONE and num_items(ITEM_CARROT) >= 36:
		POWER_MINI_6X6_DONE = True
		n6c = (1, 2, 3, 4, 5, 0, 0, 0, 0, 0, 0, 12, 13, 14, 15, 16, 11, 0, 0, 0, 0, 0, 23, 24, 25, 26, 27, 22, 0, 0, 0, 0, 0, 34, 35, 36, 37, 38, 33, 0, 0, 0, 0, 0, 45, 46, 47, 48, 49, 44, 0, 0, 0, 0, 0, 56, 57, 58, 59, 60, 55)
		c = px * 11 + py
		r5 = (0, 1, 2, 3, 4)
		for iter_idx in (0, 1, 2):
			for iter_idx in r5:
				e_pm_p0(bk, c)
				move(North)
				c = n6c[c]
			e_pm_p0(bk, c)
			move(East)
			c = (c + 11) % 66
		for iter_idx in (0, 1, 2):
			e_pm_p0(bk, c)
			move(North)
			c = n6c[c]
		for iter_idx in (0, 1):
			e_pm6_f1(bk, c)
			move(North)
			c = n6c[c]
		e_pm6_f1(bk, c)
		move(East)
		c = (c + 11) % 66
		for col in (1, 0):
			for iter_idx in r5:
				e_pm6_f1(bk, c)
				move(North)
				c = n6c[c]
			e_pm6_f1(bk, c)
			if col:
				move(East)
				c = (c + 11) % 66
		MINI_POWER_CURRENT_FLOWERS = c
		cnt = 36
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
					if cnt >= nw - 14:
						e_pm6_f1(bk, cc)
					else:
						e_pm_p0(bk, cc)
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
		m4_11 = (East, North)
		m4_12 = (East, North, North)
		m4_13 = (East, South)
		m4_21 = (East, East, North)
		m4_22 = (East, East, North, North)
		m4_23 = (East, East, South)
		m4_31 = (West, North)
		m4_32 = (West, North, North)
		m4_33 = (West, South)
		mtab = ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_SOUTH_1, m4_11, m4_12, m4_13, STEPS_EAST_1, m4_11, m4_12, m4_13, m4_21, m4_22, m4_23, STEPS_EAST_2, m4_21, m4_22, m4_23, m4_31, m4_32, m4_33, STEPS_WEST_1, m4_31, m4_32, m4_33, m4_11, m4_12, m4_13, STEPS_EAST_1, m4_11, m4_12, m4_13, m4_21, m4_22, m4_23, STEPS_EAST_2, m4_21, m4_22, m4_23, m4_31, m4_32, m4_33, STEPS_WEST_1, m4_31, m4_32, m4_33, STEPS_NORTH_1, STEPS_NORTH_2, STEPS_SOUTH_1)
	else:
		dtab = MINI_POWER_6X6_DIST_TABLE
		rep = 3
		m6_11 = (East, North)
		m6_12 = (East, North, North)
		m6_13 = (East, North, North, North)
		m6_14 = (East, South, South)
		m6_15 = (East, South)
		m6_21 = (East, East, North)
		m6_22 = (East, East, North, North)
		m6_23 = (East, East, North, North, North)
		m6_24 = (East, East, South, South)
		m6_25 = (East, East, South)
		m6_31 = (East, East, East, North)
		m6_32 = (East, East, East, North, North)
		m6_33 = (East, East, East, North, North, North)
		m6_34 = (East, East, East, South, South)
		m6_35 = (East, East, East, South)
		m6_41 = (West, West, North)
		m6_42 = (West, West, North, North)
		m6_43 = (West, West, North, North, North)
		m6_44 = (West, West, South, South)
		m6_45 = (West, West, South)
		m6_51 = (West, North)
		m6_52 = (West, North, North)
		m6_53 = (West, North, North, North)
		m6_54 = (West, South, South)
		m6_55 = (West, South)
		mtab = ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1, m6_11, m6_12, m6_13, m6_14, m6_15, STEPS_EAST_1, m6_11, m6_12, m6_13, m6_14, m6_15, m6_21, m6_22, m6_23, m6_24, m6_25, STEPS_EAST_2, m6_21, m6_22, m6_23, m6_24, m6_25, m6_31, m6_32, m6_33, m6_34, m6_35, STEPS_EAST_3, m6_31, m6_32, m6_33, m6_34, m6_35, m6_41, m6_42, m6_43, m6_44, m6_45, STEPS_WEST_2, m6_41, m6_42, m6_43, m6_44, m6_45, m6_51, m6_52, m6_53, m6_54, m6_55, STEPS_WEST_1, m6_51, m6_52, m6_53, m6_54, m6_55, m6_11, m6_12, m6_13, m6_14, m6_15, STEPS_EAST_1, m6_11, m6_12, m6_13, m6_14, m6_15, m6_21, m6_22, m6_23, m6_24, m6_25, STEPS_EAST_2, m6_21, m6_22, m6_23, m6_24, m6_25, m6_31, m6_32, m6_33, m6_34, m6_35, STEPS_EAST_3, m6_31, m6_32, m6_33, m6_34, m6_35, m6_41, m6_42, m6_43, m6_44, m6_45, STEPS_WEST_2, m6_41, m6_42, m6_43, m6_44, m6_45, m6_51, m6_52, m6_53, m6_54, m6_55, STEPS_WEST_1, m6_51, m6_52, m6_53, m6_54, m6_55, STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1)
	for mc in miss:
		if cnt >= nw or not num_items(ITEM_CARROT):
			break
		for d in mtab[mc - MINI_POWER_CURRENT_FLOWERS]:
			move(d)
		MINI_POWER_CURRENT_FLOWERS = mc
		e_pm_p0(bk, mc)
		cnt += 1
	m = 15
	while rep:
		if cnt < MINI_POWER_MIN_FLOWERS:
			return
		b = bk[m]
		while not b:
			m -= 1
			b = bk[m]
		if len(b) == 1:
			e_pm_one(b, mtab)
		else:
			e_pm_chk(b, dtab, mtab)
		cnt -= 1
		if num_items(ITEM_CARROT) and plant(ENTITY_SUNFLOWER):
			rep -= 1
			m2 = measure()
			cnt += 1
			if m2 > m:
				m = m2
			wv2 = get_water()
			if m2 >= 12:
				if wv2 < 0.45:
					if ur_guarded_use(ITEM_WATER):
						wv2 += 0.25
			r2 = get_time() + 1.75 / (0.25 + wv2)
			bk[m2][MINI_POWER_CURRENT_FLOWERS] = r2
			if r2 > t_all:
				t_all = r2
		else:
			break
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
	if num_unlocked(Unlocks.Watering) < 3:
		return False
	ic = num_items(ITEM_CARROT)
	if ic >= 500:
		unlock(UNLOCK_SUNFLOWERS)
		EARLY_4X4_HAS_SUNFLOWERS = True
		return True
	return num_items(ITEM_WOOD) >= 350.0 - ic * 0.45

def e_4_m_hay(has_grass_3, hay_diag_cleared):
	mixed_phase_done = False
	for diag_step in (0, 1, 2, 3):
		if can_harvest():
			harvest()
			if not has_grass_3:
				if unlock(UNLOCK_GRASS):
					has_grass_3 = True
			if num_unlocked(Unlocks.Watering) < 3:
				unlock(Unlocks.Watering)
			if has_grass_3:
				if e_4_post_g3():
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
	return (has_grass_3, mixed_phase_done, hay_diag_cleared)

def e_4_m_fb(g3, d1a, d1pa):
	global EARLY_4X4_HAS_SUNFLOWERS
	done_m = False
	all1 = True
	for s4 in (0, 1, 2, 3):
		if can_harvest():
			harvest()
			if not g3:
				if unlock(UNLOCK_GRASS):
					g3 = True
			if num_unlocked(Unlocks.Watering) < 3:
				unlock(Unlocks.Watering)
			if g3:
				if e_4_post_g3():
					done_m = True
					break
			plant(ENTITY_TREE)
		move(North)
		if num_items(ITEM_HAY) >= 4:
			if num_items(ITEM_WOOD) >= 4:
				if can_harvest():
					harvest()
					if g3:
						if num_items(ITEM_CARROT) >= 540:
							unlock(UNLOCK_SUNFLOWERS)
							EARLY_4X4_HAS_SUNFLOWERS = True
							done_m = True
							break
					e_4_pc(d1a)
				elif not d1pa:
					e_4_d1_unr(d1a)
				if get_water() < 0.3:
					ur_guarded_use(ITEM_WATER)
			else:
				all1 = False
		else:
			all1 = False
		move(East)
	if not done_m and all1:
		d1a = True
		d1pa = True
	return (g3, done_m, d1a, d1pa)

def e_4_sun_unr():
	tile_crop = get_entity_type()
	if tile_crop != ENTITY_CARROT:
		if tile_crop:
			harvest()
		ur_guarded_carrot(ENTITY_CARROT)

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

def e_4_t_w55():
	if can_harvest():
		harvest()
		if num_unlocked(UNLOCK_CARROTS) < 2:
			unlock(UNLOCK_CARROTS)
		plant(ENTITY_TREE)
	if get_water() < 0.55:
		ur_guarded_use(ITEM_WATER)

def e_4_d3_w():
	e_4_t_w55()
	move(East)
	harvest()
	move(North)

def e_4_d3_4():
	e_4_d3_w()
	e_4_d3_w()
	e_4_d3_w()
	e_4_d3_w()

def e_4_c3_d1w():
	e_4_t_w55()
	move(North)
	if can_harvest():
		harvest()
		ur_guarded_carrot(ENTITY_CARROT)
	move(East)

def e_4_pc(da):
	if not da:
		if get_ground_type() != GROUND_SOIL:
			till()
	ur_guarded_carrot(ENTITY_CARROT)

def e_4_d1_unr(d1a):
	e = get_entity_type()
	if e != ENTITY_CARROT:
		if e:
			harvest()
		e_4_pc(d1a)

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
				ur_guarded_carrot(ENTITY_CARROT)
			if get_water() < 0.3:
				ur_guarded_use(ITEM_WATER)
		move(East)

def e_4_c3_t(d0a):
	if can_harvest():
		harvest()
		if num_unlocked(UNLOCK_CARROTS) < 2:
			unlock(UNLOCK_CARROTS)
		plant(ENTITY_TREE)
	elif not d0a:
		e_3_pt()
	if get_water() < 0.55:
		ur_guarded_use(ITEM_WATER)

def e_4_sc(mv):
	if can_harvest():
		harvest()
		ur_guarded_carrot(ENTITY_CARROT)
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
		ur_guarded_carrot(ENTITY_CARROT)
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
		gy4 = ((), (North,), (North, North), (South,))
		for d in gy4[(get_pos_x() + 2 - get_pos_y()) % 4]:
			move(d)
		for s in (0, 1, 2, 3):
			e = get_entity_type()
			if e != ENTITY_BUSH:
				if e:
					harvest()
				plant(ENTITY_BUSH)
			if s < 3:
				move(North)
				move(East)
		for d in gy4[(get_pos_x() - get_pos_y()) % 4]:
			move(d)
		c3 = num_unlocked(UNLOCK_CARROTS) >= 3
		g3 = num_unlocked(UNLOCK_GRASS) >= 3
		d0a = False
		d1a = False
		d1pa = False
		d3c = False
		last_d3 = True
		lim_h = 10
		r4s = (0, 1, 2, 3)
		while not c3:
			if num_unlocked(UNLOCK_CARROTS) < 2:
				if num_items(ITEM_WOOD) >= 250:
					unlock(UNLOCK_CARROTS)
			if d0a:
				if d3c:
					if d1pa:
						break
			if num_items(ITEM_HAY) < lim_h:
				lim_h = 220
				last_d3 = True
				if d0a:
					if d3c:
						e_4_d3_4()
						continue
				for s4 in r4s:
					e_4_c3_t(d0a)
					move(East)
					if d3c:
						harvest()
					else:
						e_4_d3_set()
					move(North)
				d0a = True
				d3c = True
			else:
				lim_h = 220
				last_d3 = False
				all1 = True
				for s4 in r4s:
					e_4_c3_t(d0a)
					move(North)
					if num_items(ITEM_HAY) >= 2:
						if num_items(ITEM_WOOD) >= 2:
							if can_harvest():
								harvest()
								e_4_pc(d1a)
							elif not d1pa:
								e_4_d1_unr(d1a)
						else:
							all1 = False
					else:
						all1 = False
					move(East)
				d0a = True
				if all1:
					d1a = True
					d1pa = True
		nc3 = not c3
		while nc3:
			if num_unlocked(UNLOCK_CARROTS) < 2:
				if num_items(ITEM_WOOD) >= 250:
					unlock(UNLOCK_CARROTS)
			ih = num_items(ITEM_HAY)
			if ih < 275:
				last_d3 = True
				iw = num_items(ITEM_WOOD)
				if iw < 850:
					if ih < 180:
						if iw < 500:
							e_4_d3_4()
					e_4_d3_4()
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
						if get_water() < 0.55:
							ur_guarded_use(ITEM_WATER)
						move(East)
						harvest()
						move(North)
			else:
				last_d3 = False
				iw = num_items(ITEM_WOOD)
				if 10 <= iw < 850:
					e_4_c3_d1w()
					e_4_c3_d1w()
					e_4_c3_d1w()
					e_4_c3_d1w()
				elif iw < 10:
					for s4 in r4s:
						e_4_t_w55()
						move(North)
						if num_items(ITEM_WOOD) >= 2:
							if can_harvest():
								harvest()
								ur_guarded_carrot(ENTITY_CARROT)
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
						if get_water() < 0.55:
							ur_guarded_use(ITEM_WATER)
						move(North)
						if can_harvest():
							harvest()
							ur_guarded_carrot(ENTITY_CARROT)
						move(East)
		done_m = False
		EARLY_4X4_HAS_SUNFLOWERS = False
		_mw3 = num_unlocked(Unlocks.Watering) < 3
		while not done_m:
			_mw3 = num_unlocked(Unlocks.Watering) < 3
			if last_d3:
				hlim = 12
			else:
				hlim = 80
			ih = num_items(ITEM_HAY)
			if ih < hlim:
				last_d3 = True
				g3, done_m, d3c = e_4_m_hay(True, d3c)
			else:
				last_d3 = False
				iw = num_items(ITEM_WOOD)
				if d1pa:
					if ih >= 20:
						if iw >= 20:
							ic = num_items(ITEM_CARROT)
							wneed = 350.0 - ic * 0.45
							if ic < 440:
								for s4 in (1, 1, 1, 0):
									if can_harvest():
										harvest()
										if _mw3:
											if unlock(Unlocks.Watering):
												_mw3 = False
										elif num_items(ITEM_WOOD) >= wneed:
											done_m = True
											break
										plant(ENTITY_TREE)
									move(North)
									if num_items(ITEM_WOOD) >= 4:
										if can_harvest():
											harvest()
											if s4:
												wneed = 350.0 - num_items(ITEM_CARROT) * 0.45
											ur_guarded_carrot(ENTITY_CARROT)
									if get_water() < 0.3:
										ur_guarded_use(ITEM_WATER)
									move(East)
								continue
				g3, done_m, d1a, d1pa = e_4_m_fb(True, d1a, d1pa)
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
									ur_guarded_carrot(ENTITY_CARROT)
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

def log(message):
	return

def lacking(target_unlock):
	unlock_cost = get_cost(target_unlock)
	for cost_item in unlock_cost:
		if num_items(cost_item) < unlock_cost[cost_item]:
			return cost_item
	return None

def buy(target_unlock):
	return unlock(target_unlock)

def lvl_mult(target_unlock):
	return UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(target_unlock)]

def go_n(tx, ty, n):
	for d in FAST_MOVE_X_STEPS[n][tx - get_pos_x()]:
		move(d)
	for d in FAST_MOVE_Y_STEPS[n][ty - get_pos_y()]:
		move(d)

UNLOCK_LEVEL_MULTIPLIERS = (1, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024)

STEPS_EAST_3 = (East, East, East)

STEPS_EAST_4 = (East, East, East, East)

STEPS_EAST_5 = (East, East, East, East, East)

STEPS_EAST_6 = (East, East, East, East, East, East)

STEPS_EAST_7 = (East, East, East, East, East, East, East)

STEPS_EAST_8 = (East, East, East, East, East, East, East, East)

STEPS_WEST_2 = (West, West)

STEPS_WEST_3 = (West, West, West)

STEPS_WEST_4 = (West, West, West, West)

STEPS_WEST_5 = (West, West, West, West, West)

STEPS_WEST_6 = (West, West, West, West, West, West)

STEPS_WEST_7 = (West, West, West, West, West, West, West)

STEPS_NORTH_3 = (North, North, North)

STEPS_NORTH_4 = (North, North, North, North)

STEPS_NORTH_5 = (North, North, North, North, North)

STEPS_NORTH_6 = (North, North, North, North, North, North)

STEPS_NORTH_7 = (North, North, North, North, North, North, North)

STEPS_NORTH_8 = (North, North, North, North, North, North, North, North)

STEPS_SOUTH_2 = (South, South)

STEPS_SOUTH_3 = (South, South, South)

STEPS_SOUTH_4 = (South, South, South, South)

STEPS_SOUTH_5 = (South, South, South, South, South)

STEPS_SOUTH_6 = (South, South, South, South, South, South)

STEPS_SOUTH_7 = (South, South, South, South, South, South, South)

FAST_MOVE_X_STEPS = {1: ((),), 3: ((), STEPS_EAST_1, STEPS_WEST_1), 4: ((), STEPS_EAST_1, STEPS_EAST_2, STEPS_WEST_1), 6: ((), STEPS_EAST_1, STEPS_EAST_2, STEPS_EAST_3, STEPS_WEST_2, STEPS_WEST_1), 8: ((), STEPS_EAST_1, STEPS_EAST_2, STEPS_EAST_3, STEPS_EAST_4, STEPS_WEST_3, STEPS_WEST_2, STEPS_WEST_1), 12: ((), STEPS_EAST_1, STEPS_EAST_2, STEPS_EAST_3, STEPS_EAST_4, STEPS_EAST_5, STEPS_EAST_6, STEPS_WEST_5, STEPS_WEST_4, STEPS_WEST_3, STEPS_WEST_2, STEPS_WEST_1), 16: ((), STEPS_EAST_1, STEPS_EAST_2, STEPS_EAST_3, STEPS_EAST_4, STEPS_EAST_5, STEPS_EAST_6, STEPS_EAST_7, STEPS_EAST_8, STEPS_WEST_7, STEPS_WEST_6, STEPS_WEST_5, STEPS_WEST_4, STEPS_WEST_3, STEPS_WEST_2, STEPS_WEST_1)}

FAST_MOVE_Y_STEPS = {1: ((),), 3: ((), STEPS_NORTH_1, STEPS_SOUTH_1), 4: ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_SOUTH_1), 6: ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1), 8: ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_NORTH_4, STEPS_SOUTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1), 12: ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_NORTH_4, STEPS_NORTH_5, STEPS_NORTH_6, STEPS_SOUTH_5, STEPS_SOUTH_4, STEPS_SOUTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1), 16: ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_NORTH_4, STEPS_NORTH_5, STEPS_NORTH_6, STEPS_NORTH_7, STEPS_NORTH_8, STEPS_SOUTH_7, STEPS_SOUTH_6, STEPS_SOUTH_5, STEPS_SOUTH_4, STEPS_SOUTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1)}

MINI_POWER_6X6_DIST_TABLE = (0, 1, 2, 3, 2, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 3, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 4, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 4, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 3, 4, 3, 2, 1, 2, 3, 4, 3, 2, 2, 3, 4, 3, 2, 1, 2, 3, 4, 3, 2, 3, 4, 5, 4, 3, 2, 3, 4, 5, 4, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 5, 4, 3, 4, 5, 4, 3, 2, 3, 4, 5, 4, 3, 2, 3, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 2, 3, 2, 1)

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

def spawn_node_v(start_drone_index, end_drone_index, total_drones, task_bundle):
	child_drones = []
	while end_drone_index - start_drone_index > 1:
		split_index = (start_drone_index + end_drone_index + 1) // 2
		child_drone = spawn_drone(spawn_node_v, split_index, end_drone_index, total_drones, task_bundle)
		if not child_drone:
			break
		child_drones.append(child_drone)
		end_drone_index = split_index
	worker_func, first_arg, second_arg = task_bundle
	worker_func(start_drone_index, total_drones, first_arg, second_arg)
	for child_drone in child_drones:
		wait_for(child_drone)

def all_drones_v(worker_func, first_arg, second_arg):
	total_drones = drones()
	if total_drones == 1:
		worker_func(0, 1, first_arg, second_arg)
		return
	spawn_node_v(0, total_drones, total_drones, (worker_func, first_arg, second_arg))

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

TREE_MIN_WATER_LEVEL = 0.12

SAVED_DRONE_LAPS = None

MIN_POWER_BEFORE_REFILL = 10

MIXED_CROP_MIN_WATER = 0.25

def pk_pl_c(companion_crop, wood_floor, hay_floor):
	if companion_crop == ENTITY_GRASS:
		if get_ground_type() == GROUND_SOIL:
			plant(ENTITY_GRASS)
	elif companion_crop != ENTITY_CARROT or (num_items(ITEM_WOOD) >= wood_floor and num_items(ITEM_HAY) >= hay_floor):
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
		return (block_index, block_col * farm_width // 4, (block_col + 1) * farm_width // 4, block_row * farm_height // 4, (block_row + 1) * farm_height // 4)
	grid_rows = 1
	while (grid_rows + 1) * (grid_rows + 1) <= total_drones:
		grid_rows += 1
	while total_drones % grid_rows != 0:
		grid_rows -= 1
	grid_cols = total_drones // grid_rows
	block_col = drone_index % grid_cols
	block_row = drone_index // grid_cols
	return (drone_index, block_col * farm_width // grid_cols, (block_col + 1) * farm_width // grid_cols, block_row * farm_height // grid_rows, (block_row + 1) * farm_height // grid_rows)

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
				return (0, True)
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
				cp = None
				for loc_r in (1, 1, 1, 1, 0):
					cp = get_companion()
					if not cp or ((cp[1][0] + cp[1][1]) % 2 == 1 and cp[0] != ENTITY_TREE):
						break
					if loc_r:
						plant(ENTITY_GRASS)
			else:
				plant(ENTITY_TREE)
				if num_items(ITEM_WATER) and get_water() < 0.25:
					ur_guarded_use(ITEM_WATER)
				cp = None
				for loc_r in (1, 1, 1, 1, 0):
					cp = get_companion()
					if not cp or (cp[1][0] + cp[1][1]) % 2 == 1:
						break
					if loc_r:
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
				return (0, True)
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
			if ur_guarded_carrot(ENTITY_CARROT):
				wv = get_water()
				if (wv < 0.25 and num_items(ITEM_WATER) >= 1) or (wv < 0.65 and num_items(ITEM_WATER) >= 45):
					ur_guarded_use(ITEM_WATER)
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
						if not ur_guarded_carrot(ENTITY_CARROT):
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
				return (0, True)
			if STOP_MIXED_ON_CARROT_GOAL and cn - 48 > cl:
				cl = cn - 48
			if comp:
				pk_mb_comp(comp, n)
			go_n(rx, ry, n)
			if get_entity_type() == ENTITY_CARROT:
				while not can_harvest():
					ic = num_items(ITEM_CARROT)
					if not (cl <= ic < v0):
						return (0, True)
				harvest()
				if STOP_MIXED_ON_CARROT_GOAL and n == 12 and num_items(ITEM_CARROT) >= 16:
					plant(ENTITY_PUMPKIN)
				if num_items(ITEM_CARROT) >= v0:
					return (0, True)
	return (0, True)

CROP_HARVEST_YIELDS = {}

ACTIVE_UNLOCK_PLAN = None

MIXED_ALL_CARROT_TILES_TILLED = False

MIXED_JOB_LAP1 = False

MIXED_JOB_ALL_CARROT = True

MIXED_JOB_HAS_WATER = False

MIXED_JOB_WATER_FLAG = False

def e_mj_c(move_dir):
	if can_harvest():
		harvest()
		ur_guarded_carrot(ENTITY_CARROT)
	else:
		tile_crop = get_entity_type()
		if tile_crop != ENTITY_CARROT:
			if not tile_crop or tile_crop == ENTITY_GRASS:
				if tile_crop:
					harvest()
				ur_guarded_carrot(ENTITY_CARROT)
	move(move_dir)

def e_mj_c_pl0():
	if MIXED_JOB_LAP1:
		till()
	elif not MIXED_ALL_CARROT_TILES_TILLED:
		if get_ground_type() != GROUND_SOIL:
			till()
	ur_guarded_carrot(ENTITY_CARROT)
	if get_water() < 0.01:
		ur_guarded_use(ITEM_WATER)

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
		if hw_ok or (num_items(ITEM_HAY) >= CARROT_SEED_HAY_COST and num_items(ITEM_WOOD) >= CARROT_SEED_WOOD_COST):
			if e:
				harvest()
			if not MIXED_ALL_CARROT_TILES_TILLED and get_ground_type() != GROUND_SOIL:
				till()
			ur_guarded_carrot(ENTITY_CARROT)
			return True
	return False

def e_mj_tu(dw):
	e = get_entity_type()
	if e != ENTITY_TREE:
		if not e or e == ENTITY_GRASS:
			if e:
				harvest()
			if plant(ENTITY_TREE) and dw:
				if get_water() < TREE_MIN_WATER_LEVEL:
					ur_guarded_use(ITEM_WATER)

def e_mj_t_nw(mv):
	if num_items(ITEM_WOOD) >= 400 and num_unlocked(Unlocks.Fertilizer):
		move(mv)
		return
	if can_harvest():
		harvest()
		if not num_unlocked(Unlocks.Fertilizer):
			if num_items(ITEM_WOOD) >= 500:
				unlock(Unlocks.Fertilizer)
		elif num_unlocked(Unlocks.Watering) < 3:
			if num_items(ITEM_WOOD) >= 800:
				unlock(Unlocks.Watering)
		plant(ENTITY_TREE)
	else:
		e_mj_tu(False)
	move(mv)

def e_mj_t_f1():
	if can_harvest():
		harvest()
		if unlock(Unlocks.Fertilizer):
			return True
		plant(ENTITY_TREE)
		if get_water() < TREE_MIN_WATER_LEVEL:
			ur_guarded_use(ITEM_WATER)
	else:
		e_mj_tu(True)
	return False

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
		if d >= 16 or (d == 4 and n == 8 and lp and len(goal) == 1 and ITEM_CARROT in goal):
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
				pass
				go_n(0, 0, 6)
				wk = ((0, 1, North, ENTITY_TREE, 1), (1, 0, North, ENTITY_BUSH, 2), (0, 1, North, ENTITY_TREE, 3), (1, 0, East, ENTITY_BUSH, 4), (0, 1, South, ENTITY_TREE, 5), (1, 0, South, ENTITY_BUSH, 6), (0, 1, South, ENTITY_TREE, 7), (1, 0, East, ENTITY_BUSH, 8), (0, 1, North, ENTITY_TREE, 9), (1, 0, North, ENTITY_BUSH, 10), (0, 0, North, ENTITY_TREE, 11), (1, 0, East, ENTITY_BUSH, 12), (0, 1, South, ENTITY_TREE, 13), (1, 0, South, ENTITY_BUSH, 14), (0, 0, South, ENTITY_TREE, 15), (1, 0, East, ENTITY_BUSH, 16), (0, 1, North, ENTITY_TREE, 17), (1, 0, North, ENTITY_BUSH, 18), (0, 0, North, ENTITY_TREE, 19), (1, 0, East, ENTITY_BUSH, 20), (0, 0, South, ENTITY_TREE, 21), (1, 0, South, ENTITY_BUSH, 22), (0, 0, South, ENTITY_TREE, 23), (1, 0, East, ENTITY_BUSH, 24))
				f1d = num_unlocked(Unlocks.Fertilizer) >= 1
				MIXED_ALL_CARROT_TILES_TILLED = False
				MIXED_JOB_LAP1 = not POWER_MINI_6X6_DONE
				s4d = False
				rem = wk
				fl5_12 = CARROT_SEED_HAY_COST * 12
				fl4_12 = CARROT_SEED_WOOD_COST * 12
				while not s4d:
					if not f1d:
						f1d = num_unlocked(Unlocks.Fertilizer) >= 1
						if not f1d and num_items(ITEM_WOOD) >= 500:
							f1d = unlock(Unlocks.Fertilizer)
					elif num_unlocked(Unlocks.Watering) < 3:
						if num_items(ITEM_WOOD) >= 800:
							unlock(Unlocks.Watering)
					MIXED_JOB_WATER_FLAG = num_items(ITEM_WOOD) >= fl4_12
					MIXED_JOB_HAS_WATER = MIXED_JOB_WATER_FLAG and num_items(ITEM_HAY) >= fl5_12
					ic = num_items(ITEM_CARROT)
					swk = wk
					if MIXED_ALL_CARROT_TILES_TILLED:
						if MIXED_JOB_HAS_WATER:
							if ic < 420:
								e_mj_q0_nw()
								if num_items(ITEM_CARROT) < 420:
									e_mj_q1()
									if num_items(ITEM_CARROT) < 420:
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
						for is_c, is_t, mv, pl, nx in swk:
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
										ur_guarded_carrot(ENTITY_CARROT)
									elif not e_mj_pl():
										all_c = False
								else:
									if not e_mj_c_unr(MIXED_JOB_HAS_WATER):
										all_c = False
								move(mv)
							elif is_t:
								e_mj_t_nw(mv)
							else:
								e_mj_g(mv)
						MIXED_JOB_LAP1 = False
						if not s4d:
							if all_c:
								MIXED_ALL_CARROT_TILES_TILLED = True
				while not f1d:
					for is_c, is_t, mv, pl, nx in rem:
						if is_c:
							if can_harvest():
								harvest()
								plant(pl)
						elif is_t:
							if e_mj_t_f1():
								f1d = True
								break
						else:
							if can_harvest():
								harvest()
						move(mv)
					rem = wk
				return 0
	if n != 6:
		# Expand 4 is still short of wood or carrots after the 4x4 sunflower round: grow only the
		# missing trees and carrots, well watered (trees on every other cell, so no two touch),
		# and buy the moment a harvest makes it affordable
		nc = (53 - num_items(ITEM_CARROT)) // 4
		if nc < 0:
			nc = 0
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
							ur_guarded_use(ITEM_WATER)
			if step % 2:
				move(East)
			else:
				move(North)
	elif ITEM_CARROT in goal:
		gc = goal[ITEM_CARROT]
		while num_items(ITEM_CARROT) < gc:
			if can_harvest():
				harvest()
				if num_items(ITEM_CARROT) >= gc:
					return 0
			if not (get_pos_x() + get_pos_y()) % 2:
				if get_ground_type() != GROUND_SOIL:
					till()
				ur_guarded_carrot(ENTITY_CARROT)
			move(North)
			if not get_pos_y():
				move(East)
		return 0
	cl = my_cols(0, 1)
	set_yld()
	return mixed_ham(cl, len(cl), n, 0, False, goal, False, -1, 0, 1)

LOOP_RANGE_9 = (1, 1, 1, 1, 1, 1, 1, 1, 1, 0)

LOOP_RANGE_10 = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)

MIXED_8X8_BLOCK_CACHE = {}

MIXED_12X12_STRIP_CACHE = {}

MIXED_GRID_ROUTE_CACHE = {}

ZERO_17_TILE_TEMPLATE = None

NONE_17_TILE_TEMPLATE = None

FALSE_17_TILE_TEMPLATE = None

ZERO_37_TILE_TEMPLATE = None

NONE_37_TILE_TEMPLATE = None

ROW_PARITY_8X8_EVEN = None

ROW_PARITY_8X8_ODD = None

ROW_PARITY_12X12_EVEN = None

ROW_PARITY_12X12_ODD = None

def mh_init_8(di):
	global NONE_17_TILE_TEMPLATE
	global ZERO_17_TILE_TEMPLATE
	global FALSE_17_TILE_TEMPLATE
	global ROW_PARITY_8X8_EVEN
	global ROW_PARITY_8X8_ODD
	if not ROW_PARITY_8X8_EVEN:
		ab = ((0, 0), (0, 1))
		ba = ((0, 1), (0, 0))
		ROW_PARITY_8X8_EVEN = ab + ab + ab + ab
		ROW_PARITY_8X8_ODD = ba + ba + ba + ba
		n4 = (None, None, None, None)
		NONE_17_TILE_TEMPLATE = (True,) + n4 + n4 + n4 + n4
		z4 = (0, 0, 0, 0)
		ZERO_17_TILE_TEMPLATE = (0,) + z4 + z4 + z4 + z4
		f4 = (False, False, False, False)
		FALSE_17_TILE_TEMPLATE = (False,) + f4 + f4 + f4 + f4
	bx0 = (di % 2) * 4
	by0 = (di // 2) * 4
	loc = [ROW_PARITY_8X8_EVEN, ROW_PARITY_8X8_ODD, ROW_PARITY_8X8_EVEN, ROW_PARITY_8X8_ODD, ROW_PARITY_8X8_EVEN, ROW_PARITY_8X8_ODD, ROW_PARITY_8X8_EVEN, ROW_PARITY_8X8_ODD]
	loc_o = list(loc)
	r1 = by0 + 1
	r2 = by0 + 2
	r3 = by0 + 3
	loc[by0] = list(ROW_PARITY_8X8_EVEN)
	loc[r1] = list(ROW_PARITY_8X8_ODD)
	loc[r2] = list(ROW_PARITY_8X8_EVEN)
	loc[r3] = list(ROW_PARITY_8X8_ODD)
	loc_o[by0] = list(ROW_PARITY_8X8_EVEN)
	loc_o[r1] = list(ROW_PARITY_8X8_ODD)
	loc_o[r2] = list(ROW_PARITY_8X8_EVEN)
	loc_o[r3] = list(ROW_PARITY_8X8_ODD)
	s0 = []
	s1 = []
	li = 1
	for dst, pts in (
	 (s0, ((0, 0, North, 0), (0, 1, North, 1), (0, 2, North, 0), (0, 3, East, 1), (1, 3, East, 0), (2, 3, East, 1), (3, 3, South, 0), (3, 2, West, 1))),
	 (s1, ((2, 2, West, 0), (1, 2, South, 1), (1, 1, East, 0), (2, 1, East, 1), (3, 1, South, 0), (3, 0, West, 1), (2, 0, West, 0), (1, 0, West, 1))),
	):
		for ox, oy, mv, pr in pts:
			gx = bx0 + ox
			gy = by0 + oy
			t = (li, pr)
			loc[gy][gx] = t
			if pr:
				loc_o[gy][gx] = t
			dst.append((li, gx, gy, mv, pr))
			li += 1
	MIXED_8X8_BLOCK_CACHE[di] = ((s0, s1), ((bx0, by0), (bx0 + 2, by0 + 2)), loc, loc_o, bx0, by0)

def mh_init_12(c0):
	global NONE_37_TILE_TEMPLATE
	global ZERO_37_TILE_TEMPLATE
	global ROW_PARITY_12X12_EVEN
	global ROW_PARITY_12X12_ODD
	if not ROW_PARITY_12X12_EVEN:
		ab = ((0, 0), (0, 1))
		ba = ((0, 1), (0, 0))
		ab4 = ab + ab
		ba4 = ba + ba
		ROW_PARITY_12X12_EVEN = ab4 + ab4 + ab4
		ROW_PARITY_12X12_ODD = ba4 + ba4 + ba4
		n4 = (None, None, None, None)
		n16 = n4 + n4 + n4 + n4
		NONE_37_TILE_TEMPLATE = (True,) + n16 + n16 + n4
		z4 = (0, 0, 0, 0)
		z16 = z4 + z4 + z4 + z4
		ZERO_37_TILE_TEMPLATE = (0,) + z16 + z16 + z4
	c1 = c0 + 1
	c2 = c0 + 2
	p0 = c0 % 2
	p1 = 1 - p0
	loc = [ROW_PARITY_12X12_EVEN, ROW_PARITY_12X12_ODD, ROW_PARITY_12X12_EVEN, ROW_PARITY_12X12_ODD, ROW_PARITY_12X12_EVEN, ROW_PARITY_12X12_ODD, ROW_PARITY_12X12_EVEN, ROW_PARITY_12X12_ODD, ROW_PARITY_12X12_EVEN, ROW_PARITY_12X12_ODD, ROW_PARITY_12X12_EVEN, ROW_PARITY_12X12_ODD]
	col0 = list(loc[c0])
	col1 = list(loc[c1])
	col2 = list(loc[c2])
	loc[c0] = col0
	loc[c1] = col1
	loc[c2] = col2
	li = 1
	s0 = []
	for y in (0, 2, 4, 6, 8):
		col0[y] = (li, p0)
		s0.append((li, North, p0))
		li += 1
		col0[y + 1] = (li, p1)
		s0.append((li, North, p1))
		li += 1
	col0[10] = (11, p0)
	s0.append((11, North, p0))
	col0[11] = (12, p1)
	s0.append((12, East, p1))
	li = 13
	s12 = ([], [])
	for si, rs in ((0, (11, 9, 7)), (1, (5, 3, 1))):
		sd = s12[si]
		for r in rs:
			col1[r] = (li, p0)
			sd.append((li, East, p0))
			li += 1
			col2[r] = (li, p1)
			sd.append((li, South, p1))
			li += 1
			r1 = r - 1
			col2[r1] = (li, p0)
			sd.append((li, West, p0))
			li += 1
			col1[r1] = (li, p1)
			sd.append((li, South, p1))
			li += 1
	s12[1][11] = (36, West, p1)
	MIXED_12X12_STRIP_CACHE[c0] = ((s0, s12[0], s12[1]), ((c0, 0), (c1, 11), (c1, 5)), loc)

REROLL_TWO_TRIES_TUPLE = (1, 0)

def mh_wat(water_target):
	tile_water = get_water()
	if tile_water < water_target:
		water_stock = num_items(ITEM_WATER)
		if water_stock:
			if water_stock >= 4:
				ur_guarded_use(ITEM_WATER)
			elif tile_water < TREE_MIN_WATER_LEVEL:
				ur_guarded_use(ITEM_WATER)

def mh_pt(tree_yield):
	global PENDING_WOOD_RESERVE
	if plant(ENTITY_TREE):
		PENDING_WOOD_RESERVE += tree_yield
		mh_wat(0.3)
		return True
	return False

def mh_pc(carrot_yield, carrot_water_target):
	global PENDING_CARROT_RESERVE
	if get_ground_type() != GROUND_SOIL:
		till()
	if ur_guarded_carrot(ENTITY_CARROT):
		PENDING_CARROT_RESERVE += carrot_yield
		mh_wat(carrot_water_target)
		return True
	return False

def mh_s2_tc_nc(seg, s2_t, y_tree, y_car, wc_c):
	global PENDING_WOOD_RESERVE
	global PENDING_CARROT_RESERVE
	for m0, m1 in seg:
		if can_harvest():
			harvest()
			plant(ENTITY_TREE)
			PENDING_WOOD_RESERVE += y_tree
			mh_wat(0.3)
		move(m0)
		if can_harvest():
			harvest()
			if ur_guarded_carrot(ENTITY_CARROT):
				PENDING_CARROT_RESERVE += y_car
				mh_wat(wc_c)
			else:
				s2_t = 1
		move(m1)
	return s2_t

def mh_s2_tc(seg, s2_t, m, chk1, g0, v0, y_tree, y_car, wc_c):
	global PENDING_WOOD_RESERVE
	global PENDING_CARROT_RESERVE
	if s2_t > m:
		if chk1:
			for m0, m1 in seg:
				if can_harvest():
					harvest()
					plant(ENTITY_TREE)
					PENDING_WOOD_RESERVE += y_tree
					mh_wat(0.3)
				move(m0)
				if can_harvest():
					harvest()
					if num_items(g0) >= v0:
						return 0
					if ur_guarded_carrot(ENTITY_CARROT):
						PENDING_CARROT_RESERVE += y_car
						mh_wat(wc_c)
					else:
						s2_t = 1
				move(m1)
			return s2_t
		return mh_s2_tc_nc(seg, s2_t, y_tree, y_car, wc_c)
	seg_ok = True
	for m0, m1 in seg:
		if can_harvest():
			harvest()
			if not mh_pt(y_tree):
				seg_ok = False
		else:
			e = get_entity_type()
			if e != ENTITY_TREE:
				if not e or e == ENTITY_GRASS:
					if not mh_pt(y_tree):
						seg_ok = False
				else:
					seg_ok = False
		move(m0)
		if can_harvest():
			harvest()
			if chk1:
				if num_items(g0) >= v0:
					return 0
			if not mh_pc(y_car, wc_c):
				seg_ok = False
		else:
			e = get_entity_type()
			if e != ENTITY_CARROT:
				if not e or e == ENTITY_GRASS:
					if not mh_pc(y_car, wc_c):
						seg_ok = False
				else:
					seg_ok = False
		move(m1)
	if seg_ok:
		return s2_t + 1
	return 1

def mh_upd(lp, gn, has_pi, g0, pf_v, n, fm, wc_off, is12_4, u0, u0_lvl, has_s2):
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
	wc_c = 0.25
	if g0 == ITEM_WOOD:
		wc_c = 0.15
	pk8_ok = False
	if pf_v > 100:
		if n == 8:
			if num_unlocked(UNLOCK_PUMPKINS) == 2:
				pk8_ok = True
	pf_v_100 = pf_v - 100
	need_h = NEEDS_ANY_HAY or NEEDS_ANY_CARROTS or hy_chk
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
	pk12_a = False
	pk12_any = False
	if is12_4:
		if pf_v >= 1000:
			pk12_a = True
			pk12_any = True
		elif u0 == UNLOCK_PUMPKINS:
			if u0_lvl == 5:
				pk12_any = True
	pf_v_m = pf_v - 1500
	nv6_pos = GOAL_CARROT_NOW > 0
	f_tc = False
	if has_s2:
		if not chk1:
			if not GOAL_HAY_NOW:
				if not GOAL_CARROT_NOW:
					if GOAL_WOOD_NOW > 0:
						if GOAL_CARROT_LOOKAHEAD > 0:
							if not GOAL_WOOD_LOOKAHEAD or GOAL_WOOD_LOOKAHEAD >= GOAL_WOOD_NOW:
								f_tc = True
	h_min = CARROT_SEED_HAY_COST
	if GOAL_HAY_LOOKAHEAD > h_min:
		h_min = GOAL_HAY_LOOKAHEAD
	return (hy_chk, chk1, chk1_c, wc_c, pk8_ok, pf_v_100, need_h, tw_iw, i1, i01, i3, i23, i7, i67, h_lim, w_cut_lim, pk12_a, pk12_any, pf_v_m, nv6_pos, f_tc, h_min)

def mh_kp(idx, req, reqc, wt):
	rc = req[idx]
	if not wt[rc]:
		wt[rc] = reqc[idx]

def mh_wat2(thr, lim):
	wv = get_water()
	if wv < thr:
		iw = num_items(ITEM_WATER)
		if iw:
			if iw >= lim:
				ur_guarded_use(ITEM_WATER)
			elif wv < MIXED_CROP_MIN_WATER:
				ur_guarded_use(ITEM_WATER)

def mh_wat1():
	if get_water() < MIXED_CROP_MIN_WATER:
		if num_items(ITEM_WATER):
			ur_guarded_use(ITEM_WATER)

def mh_g10():
	for rr in LOOP_RANGE_10:
		cmp = get_companion()
		if not cmp:
			break
		cc, (cx, cy) = cmp
		if cc == ENTITY_TREE:
			if not (cx + cy) % 2:
				break
		plant(ENTITY_GRASS)

def mh_done(gn, g0, v0, g1, v1, goal):
	if gn == 1:
		return num_items(g0) >= v0
	if gn == 2:
		return num_items(g0) >= v0 and num_items(g1) >= v1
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
	return (gn, g0, v0, g1, v1)

def mixed_ham(cl, m, n, k, lp, goal, fm, pi, di=0, dd=1):
	global PENDING_WOOD_RESERVE
	global PENDING_CARROT_RESERVE
	use_blk = fm and dd == 4 and n == 8
	segs2 = None
	segs2_f = None
	if use_blk:
		if di not in MIXED_8X8_BLOCK_CACHE:
			mh_init_8(di)
		segs, starts, loc, loc_o, bx0, by0 = MIXED_8X8_BLOCK_CACHE[di]
		m = 2
		if k >= 2:
			k = 0
	elif not fm and m == 3 and n == 6:
		c0 = cl[0]
		if not c0 % 2:
			segs2 = (
			 ((North, North), (North, North), (North, East)),
			 ((East, South), (West, South), (East, South)),
			 ((West, South), (East, South), (West, West)),
			)
			starts = ((c0, 0), (c0 + 1, 5), (c0 + 2, 2))
		else:
			segs2 = (
			 ((North, North), (North, North), (East, East)),
			 ((South, West), (South, East), (South, West)),
			 ((South, East), (South, West), (West, North)),
			)
			starts = ((c0, 1), (c0 + 2, 5), (c0 + 1, 2))
	elif not fm and m == 2 and n == 8:
		c0 = cl[0]
		segs2 = (
		 ((North, North), (North, North), (North, North), (North, East)),
		 ((South, South), (South, South), (South, South), (South, West)),
		)
		starts = ((c0, 0), (c0 + 1, 7))
	elif fm and m == 3 and n == 12:
		c0 = cl[0]
		if c0 not in MIXED_12X12_STRIP_CACHE:
			mh_init_12(c0)
		segs, starts, loc = MIXED_12X12_STRIP_CACHE[c0]
	else:
		c0 = cl[0]
		gk = (n, c0, m, fm)
		if gk in MIXED_GRID_ROUTE_CACHE:
			segs, starts, loc = MIXED_GRID_ROUTE_CACHE[gk]
		else:
			px = []
			py = []
			for y in range(n):
				px.append(c0)
				py.append(y)
			for r in range(n - 1, -1, -1):
				if (n - 1 - r) % 2 == 0:
					for x in range(c0 + 1, c0 + m):
						px.append(x)
						py.append(r)
				else:
					for x in range(c0 + m - 1, c0, -1):
						px.append(x)
						py.append(r)
			N = m * n
			segs = []
			starts = []
			for kk in range(m):
				seg = []
				t0 = kk * n
				starts.append((px[t0], py[t0]))
				for q in range(t0, t0 + n):
					u = (q + 1) % N
					qx = px[q]
					qy = py[q]
					if px[u] > qx:
						mv = East
					elif px[u] < qx:
						mv = West
					elif py[u] > qy:
						mv = North
					else:
						mv = South
					seg.append((qx + qy * n + 1, mv, (qx + qy) % 2))
				segs.append(seg)
			loc = None
			if fm:
				loc = []
				for loc_x in range(n):
					col = []
					for loc_y in range(n):
						if c0 <= loc_x < c0 + m:
							col.append((loc_x + loc_y * n + 1, (loc_x + loc_y) % 2))
						else:
							col.append((0, (loc_x + loc_y) % 2))
					loc.append(col)
			MIXED_GRID_ROUTE_CACHE[gk] = (segs, starts, loc)
	wc_off = 0
	if fm:
		m4 = m == 4 or use_blk
		if use_blk:
			wt = list(NONE_17_TILE_TEMPLATE)
			req = list(ZERO_17_TILE_TEMPLATE)
			reqc = list(NONE_17_TILE_TEMPLATE)
			det = list(FALSE_17_TILE_TEMPLATE)
		elif m == 3 and n == 12:
			wc_off = (1 - di) * 6000
			wt = list(NONE_37_TILE_TEMPLATE)
			req = list(ZERO_37_TILE_TEMPLATE)
			reqc = list(NONE_37_TILE_TEMPLATE)
		else:
			if n == 12:
				wc_off = (1 - di) * 6000
			nn = n * n + 1
			wt = [None]
			req = [0]
			while len(wt) < nn:
				wt += wt
				req += req
			wt[0] = True
			reqc = list(wt)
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
							return (0, COMPANION_REQUESTS)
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
							return (0, COMPANION_REQUESTS)
				else:
					if e:
						harvest()
						if num_items(g0) >= v0:
							return (0, COMPANION_REQUESTS)
					if get_ground_type() == GROUND_SOIL:
						till()
				move(East)
		while num_items(g0) < v0:
			harvest()
			move(East)
		return (0, COMPANION_REQUESTS)
	go_n(starts[k][0], starts[k][1], n)
	gx = FAST_MOVE_X_STEPS[n]
	gy = FAST_MOVE_Y_STEPS[n]
	has_s2 = segs2 != None
	s2_t = 1
	s2_cg = 0
	pk_c = 1
	pk_lap = 0
	s5 = n == 6 and num_unlocked(Unlocks.Speed) == 4
	is12_4 = n == 12 and dd == 4
	ks_src = segs2
	if not ks_src:
		ks_src = segs
	ks_full = []
	for qi in range(m):
		ks_full.append((qi, (qi + 1) % m, ks_src[qi]))
	ks = ks_full
	at_0 = True
	if k:
		ks = ks_full[k:]
		at_0 = False
	hy_chk, chk1, chk1_c, wc_c, pk8_ok, pf_v_100, need_h, tw_iw, i1, i01, i3, i23, i7, i67, h_lim, w_cut_lim, pk12_a, pk12_any, pf_v_m, nv6_pos, f_tc, h_min = mh_upd(lp, gn, has_pi, g0, pf_v, n, fm, wc_off, is12_4, u0, u0_lvl, has_s2)
	f_tc_go = f_tc and has_pi and gn == 1
	while True:
		trig = False
		did_b = False
		if fm:
			while True:
				did_b = False
				for k, nk, seg_k in ks:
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
					cs = (ce, co)
					co_g = co == ENTITY_GRASS
					ce_t = ce == ENTITY_TREE
					cw_ok = nv6_pos or not ce_t
					if use_blk:
						gr_q = False
						if NEEDS_ANY_HAY:
							gr_q = ce == ENTITY_GRASS
						if gr_q:
							if u0 == UNLOCK_TREES:
								loc_m4 = ((East, East), (North, North), (West, West), (South, South))
								go_n(bx0 + 1, by0, 8)
								for d0, d1 in loc_m4:
									e = get_entity_type()
									if e:
										if e != ENTITY_GRASS:
											harvest()
									if get_ground_type() == GROUND_SOIL:
										till()
									mh_g10()
									move(d0)
									move(d1)
								v0_2k = v0 + 2000
								while num_items(ITEM_HAY) < v0_2k and num_unlocked(UNLOCK_TREES) < 5:
									for d0, d1 in loc_m4:
										while not can_harvest():
											if num_items(ITEM_HAY) >= v0_2k or num_unlocked(UNLOCK_TREES) >= 5:
												break
										if num_items(ITEM_HAY) >= v0_2k or num_unlocked(UNLOCK_TREES) >= 5:
											break
										harvest()
										if num_items(ITEM_HAY) >= v0:
											if buy(UNLOCK_TREES):
												break
										if num_items(ITEM_HAY) >= v0_2k:
											break
										mh_g10()
										move(d0)
										move(d1)
								for seg_s in segs:
									for si, sx, sy, smv, spr in seg_s:
										if not spr:
											rs = req[si]
											if rs:
												if reqc[si] != ENTITY_GRASS:
													if rs == 6 or rs == 8 or rs == 10 or rs == 14 or rs == 16:
														det[si] = True
														req[si] = 0
										else:
											wt[si] = None
								go_n(starts[k][0], starts[k][1], 8)
								nk = k
								did_b = True
						if not did_b:
							car_q_all = ce == ENTITY_CARROT or co == ENTITY_CARROT
							car_wat = cw_ok and car_q_all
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
																ur_guarded_carrot(ENTITY_CARROT)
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
											return (k, COMPANION_REQUESTS)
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
												return (k, COMPANION_REQUESTS)
									if det[idx]:
										det[idx] = False
								if wc:
									wt[idx] = None
									c = wc
								else:
									c = cs[pr]
								if c == ENTITY_CARROT:
									if get_ground_type() != GROUND_SOIL:
										till()
									if ur_guarded_carrot(ENTITY_CARROT):
										PENDING_CARROT_RESERVE += y_car
										mc = False
										if car_q_all or not wc:
											for rr in REROLL_TWO_TRIES_TUPLE:
												cmp = get_companion()
												if not cmp:
													req[idx] = 0
													break
												cc, (cx, cy) = cmp
												li, pc = loc[cy][cx]
												if li:
													if not (pc and cc == ENTITY_TREE):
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
												if not ur_guarded_carrot(ENTITY_CARROT):
													req[idx] = 0
													break
										else:
											req[idx] = 0
										if mc:
											if car_wat:
												mh_wat2(0.5, 10)
									else:
										req[idx] = 0
								elif c == ENTITY_GRASS:
									if get_ground_type() == GROUND_SOIL:
										if co_g:
											till()
										else:
											plant(ENTITY_GRASS)
									if gr_q:
										for rr in LOOP_RANGE_9:
											cmp = get_companion()
											if not cmp:
												req[idx] = 0
												break
											cc, (cx, cy) = cmp
											li, pc = loc[cy][cx]
											if li:
												wci = wt[li]
												if not wci or wci == cc:
													if not pc or cc != ENTITY_TREE:
														wt[li] = cc
														req[idx] = li
														reqc[idx] = cc
														break
											elif cc == cs[pc]:
												req[idx] = 0
												break
											if not rr:
												req[idx] = 0
												break
											plant(ENTITY_GRASS)
									else:
										req[idx] = 0
								elif c == ENTITY_TREE:
									if plant(ENTITY_TREE):
										PENDING_WOOD_RESERVE += y_tree
										if ce_t:
											mh_wat2(0.35, tw_iw)
										for rr in LOOP_RANGE_9:
											cmp = get_companion()
											if not cmp:
												req[idx] = 0
												break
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
								else:
									req[idx] = 0
									if plant(c):
										PENDING_WOOD_RESERVE += y_bush
								move(mv)
					else:
						do_pk12 = False
						if pk12_any:
							if pk_c:
								if pk12_a:
									do_pk12 = True
								elif num_items(ITEM_CARROT) >= 59000:
									do_pk12 = True
						if do_pk12:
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
												ur_guarded_use(ITEM_WATER)
									if pf_v:
										if num_items(ITEM_CARROT) >= pf_v:
											return (k, COMPANION_REQUESTS)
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
											ur_guarded_use(ITEM_WATER)
								move(mv)
							if not pk_lap:
								if not nk:
									pk_c = 0
						else:
							if not nk:
								pk_c = 1
							cc_f = False
							if not m4:
								if ce == ENTITY_CARROT:
									if co == ENTITY_CARROT:
										cc_f = True
							if cc_f:
								for idx, mv, pr in seg_k:
									wc = wt[idx]
									if can_harvest():
										harvest()
										if pf_v:
											if num_items(ITEM_CARROT) >= pf_v:
												return (k, COMPANION_REQUESTS)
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
											if pf_v:
												if num_items(ITEM_CARROT) >= pf_v:
													return (k, COMPANION_REQUESTS)
									if wc:
										wt[idx] = None
										if wc == ENTITY_GRASS:
											if get_ground_type() == GROUND_SOIL:
												plant(ENTITY_GRASS)
											move(mv)
											continue
										if wc == ENTITY_TREE:
											req[idx] = 0
											if plant(ENTITY_TREE):
												PENDING_WOOD_RESERVE += y_tree
											move(mv)
											continue
										if wc != ENTITY_CARROT:
											req[idx] = 0
											if plant(wc):
												PENDING_WOOD_RESERVE += y_bush
											move(mv)
											continue
									if get_ground_type() != GROUND_SOIL:
										till()
									if ur_guarded_carrot(ENTITY_CARROT):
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
											mh_wat1()
										else:
											req[idx] = 0
									else:
										req[idx] = 0
									move(mv)
							else:
								tr_q = ce_t or m4
								for idx, mv, pr in seg_k:
									wc = wt[idx]
									if can_harvest():
										harvest()
										if pf_v:
											if num_items(ITEM_CARROT) >= pf_v:
												return (k, COMPANION_REQUESTS)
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
												if ce_t:
													if e == ENTITY_TREE:
														mh_kp(idx, req, reqc, wt)
														move(mv)
														continue
											harvest()
											if pf_v:
												if num_items(ITEM_CARROT) >= pf_v:
													return (k, COMPANION_REQUESTS)
									if wc:
										wt[idx] = None
										c = wc
									else:
										c = cs[pr]
									if c == ENTITY_TREE:
										req[idx] = 0
										if plant(ENTITY_TREE):
											PENDING_WOOD_RESERVE += y_tree
											if tr_q:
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
													mh_wat1()
									elif c == ENTITY_CARROT:
										if get_ground_type() != GROUND_SOIL:
											till()
										if ur_guarded_carrot(ENTITY_CARROT):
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
												if cc == ENTITY_TREE:
													if pc:
														if tr_q:
															req[idx] = 0
															move(mv)
															continue
												wt[li] = cc
												req[idx] = li
												reqc[idx] = cc
												if cw_ok:
													mh_wat1()
											else:
												req[idx] = 0
										else:
											req[idx] = 0
									elif c == ENTITY_GRASS:
										if get_ground_type() == GROUND_SOIL:
											if co_g:
												till()
											else:
												plant(ENTITY_GRASS)
									else:
										req[idx] = 0
										if plant(c):
											PENDING_WOOD_RESERVE += y_bush
									move(mv)
					if has_pi:
						if num_items(g0) >= v0:
							if gn == 1 or (gn == 2 and num_items(g1) >= v1) or (gn > 2 and lacking(u0) == None) or num_unlocked(u0) >= u0_lvl:
								trig = True
								break
						elif num_unlocked(u0) >= u0_lvl:
							trig = True
							break
					elif lp:
						if mh_done(gn, g0, v0, g1, v1, goal):
							return (nk, COMPANION_REQUESTS)
					if did_b:
						break
				if trig:
					break
				if did_b and nk:
					ks = ks_full[nk:]
				elif lp:
					ks = ks_full
					if num_items(ITEM_POWER) < MIN_POWER_BEFORE_REFILL:
						return (0, COMPANION_REQUESTS)
					PENDING_WOOD_RESERVE = 0
					PENDING_CARROT_RESERVE = 0
				else:
					return (0, COMPANION_REQUESTS)
		else:
			while True:
				if f_tc_go:
					if at_0:
						w_f = num_items(ITEM_WOOD)
						if w_f >= CARROT_SEED_WOOD_COST and w_f + PENDING_WOOD_RESERVE < GOAL_WOOD_NOW and num_items(ITEM_HAY) >= h_min and num_items(ITEM_CARROT) + PENDING_CARROT_RESERVE < GOAL_CARROT_LOOKAHEAD:
							s2_cg = 0
							lap_ok = True
							for k, nk, seg_k in ks_full:
								if s2_t > m and not chk1:
									s2_t = mh_s2_tc_nc(seg_k, s2_t, y_tree, y_car, wc_c)
								else:
									s2_t = mh_s2_tc(seg_k, s2_t, m, chk1, g0, v0, y_tree, y_car, wc_c)
									if not s2_t:
										return (k, COMPANION_REQUESTS)
								if s5:
									if num_items(ITEM_CARROT) >= 1000:
										unlock(Unlocks.Speed)
										s5 = False
								if num_items(g0) >= v0 or num_unlocked(u0) >= u0_lvl:
									trig = True
									break
								if nk:
									w_f = num_items(ITEM_WOOD)
									if w_f < CARROT_SEED_WOOD_COST or w_f + PENDING_WOOD_RESERVE >= GOAL_WOOD_NOW or num_items(ITEM_HAY) < h_min or num_items(ITEM_CARROT) + PENDING_CARROT_RESERVE >= GOAL_CARROT_LOOKAHEAD:
										ks = ks_full[nk:]
										at_0 = False
										lap_ok = False
										break
							if trig:
								break
							if lap_ok:
								if num_items(ITEM_POWER) < MIN_POWER_BEFORE_REFILL:
									return (0, COMPANION_REQUESTS)
								PENDING_WOOD_RESERVE = 0
								PENDING_CARROT_RESERVE = 0
								continue
				for k, nk, seg_k in ks:
					did_f = False
					if f_tc:
						wood = num_items(ITEM_WOOD)
						if wood >= CARROT_SEED_WOOD_COST:
							if wood + PENDING_WOOD_RESERVE < GOAL_WOOD_NOW:
								if num_items(ITEM_HAY) >= h_min:
									if num_items(ITEM_CARROT) + PENDING_CARROT_RESERVE < GOAL_CARROT_LOOKAHEAD:
										s2_cg = 0
										s2_t = mh_s2_tc(seg_k, s2_t, m, chk1, g0, v0, y_tree, y_car, wc_c)
										if not s2_t:
											return (k, COMPANION_REQUESTS)
										did_f = True
					if not did_f:
						ce = None
						if chk1_c:
							if num_items(ITEM_WOOD) >= CARROT_SEED_WOOD_COST:
								if num_items(ITEM_HAY) >= CARROT_SEED_HAY_COST:
									ce = ENTITY_CARROT
									co = ENTITY_GRASS
						if not ce:
							ce = ENTITY_TREE
							co = ENTITY_GRASS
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
												ce = ENTITY_CARROT
											elif s > so:
												co = ENTITY_CARROT
										elif GOAL_CARROT_LOOKAHEAD > chv:
											if bs < 1:
												s = 1 - chv * i7
												if s > bs:
													ce = ENTITY_CARROT
												elif s > so:
													co = ENTITY_CARROT
											elif not so:
												co = ENTITY_CARROT
											elif so < 1:
												if 1 - chv * i7 > so:
													co = ENTITY_CARROT
						did_s2 = False
						if segs2:
							if ce == ENTITY_TREE:
								if co == ENTITY_CARROT:
									did_s2 = True
									s2_cg = 0
									s2_t = mh_s2_tc(seg_k, s2_t, m, chk1, g0, v0, y_tree, y_car, wc_c)
									if not s2_t:
										return (k, COMPANION_REQUESTS)
							elif ce == ENTITY_CARROT:
								if co == ENTITY_GRASS:
									did_s2 = True
									s2_t = 1
									do_pk8 = False
									if pk8_ok:
										if pk_c:
											if num_items(ITEM_POWER) >= 180:
												if num_items(ITEM_CARROT) >= pf_v_100:
													do_pk8 = True
									if do_pk8:
										s2_cg = 0
										if not k:
											pk_lap = 0
										for m0, m1 in seg_k:
											e = get_entity_type()
											if e == ENTITY_CARROT:
												pk_lap += 1
												if can_harvest():
													harvest()
													plant(ENTITY_PUMPKIN)
													if num_items(g0) >= v0:
														return (k, COMPANION_REQUESTS)
											elif e == ENTITY_DEAD_PUMPKIN:
												plant(ENTITY_PUMPKIN)
											elif e != ENTITY_PUMPKIN:
												if e:
													if can_harvest():
														harvest()
												if not e or e == ENTITY_GRASS or not get_entity_type():
													if get_ground_type() != GROUND_SOIL:
														till()
													plant(ENTITY_PUMPKIN)
											move(m0)
											e = get_entity_type()
											if e != ENTITY_PUMPKIN:
												if e == ENTITY_DEAD_PUMPKIN:
													plant(ENTITY_PUMPKIN)
												elif e == ENTITY_GRASS or not e or can_harvest():
													if e:
														if can_harvest():
															harvest()
													if get_ground_type() != GROUND_SOIL:
														till()
													plant(ENTITY_PUMPKIN)
											move(m1)
										if not pk_lap:
											if not nk:
												pk_c = 0
									elif s2_cg >= m:
										for m0, m1 in seg_k:
											if can_harvest():
												harvest()
												if chk1:
													if num_items(g0) >= v0:
														return (k, COMPANION_REQUESTS)
												if ur_guarded_carrot(ENTITY_CARROT):
													PENDING_CARROT_RESERVE += y_car
													mh_wat(wc_c)
												else:
													s2_cg = 0
											move(m0)
											if can_harvest():
												harvest()
											move(m1)
									else:
										if not nk:
											pk_c = 1
										seg_ok = True
										for m0, m1 in seg_k:
											if can_harvest():
												harvest()
												if chk1:
													if num_items(g0) >= v0:
														return (k, COMPANION_REQUESTS)
												if not mh_pc(y_car, wc_c):
													seg_ok = False
											else:
												e = get_entity_type()
												if e != ENTITY_CARROT:
													if not e or e == ENTITY_GRASS:
														if not mh_pc(y_car, wc_c):
															seg_ok = False
													else:
														seg_ok = False
											move(m0)
											e = get_entity_type()
											if e == ENTITY_GRASS:
												if can_harvest():
													harvest()
											elif e:
												if not pk_c and e == ENTITY_PUMPKIN:
													seg_ok = False
												elif can_harvest():
													harvest()
													if chk1:
														if num_items(g0) >= v0:
															return (k, COMPANION_REQUESTS)
													if get_ground_type() == GROUND_SOIL:
														till()
												else:
													seg_ok = False
											elif get_ground_type() == GROUND_SOIL:
												till()
											move(m1)
										if seg_ok:
											s2_cg += 1
										else:
											s2_cg = 0
						if not did_s2:
							s2_t = 1
							s2_cg = 0
							cs = (ce, co)
							if segs2:
								if not segs2_f:
									segs2_f = []
									for ss in segs2:
										sf = []
										for loc_m0, loc_m1 in ss:
											sf.append((0, loc_m0, 0))
											sf.append((0, loc_m1, 1))
										segs2_f.append(sf)
								loc_seg = segs2_f[k]
							else:
								loc_seg = seg_k
							for idx, mv, pr in loc_seg:
								c = cs[pr]
								e = get_entity_type()
								if e == ENTITY_GRASS:
									if c == ENTITY_GRASS:
										if can_harvest():
											harvest()
										move(mv)
										continue
									if can_harvest():
										harvest()
								elif e:
									if not can_harvest():
										move(mv)
										continue
									harvest()
									if chk1:
										if num_items(g0) >= v0:
											return (k, COMPANION_REQUESTS)
								if c == ENTITY_GRASS:
									if get_ground_type() == GROUND_SOIL:
										till()
								else:
									if c == ENTITY_CARROT:
										if get_ground_type() != GROUND_SOIL:
											till()
									if plant(c):
										if c == ENTITY_CARROT:
											PENDING_CARROT_RESERVE += y_car
											loc_wc = wc_c
										elif c == ENTITY_TREE:
											PENDING_WOOD_RESERVE += y_tree
											loc_wc = 0.3
										else:
											PENDING_WOOD_RESERVE += y_bush
											loc_wc = wc_c
										mh_wat(loc_wc)
								move(mv)
					if has_pi:
						if s5:
							if num_items(ITEM_CARROT) >= 1000:
								unlock(Unlocks.Speed)
								s5 = False
						if num_items(g0) >= v0:
							if gn == 1 or (gn == 2 and num_items(g1) >= v1) or (gn > 2 and lacking(u0) == None) or num_unlocked(u0) >= u0_lvl:
								trig = True
								break
						elif num_unlocked(u0) >= u0_lvl:
							trig = True
							break
					elif lp:
						if mh_done(gn, g0, v0, g1, v1, goal):
							return (nk, COMPANION_REQUESTS)
				if trig:
					break
				if lp:
					ks = ks_full
					at_0 = True
					if num_items(ITEM_POWER) < MIN_POWER_BEFORE_REFILL:
						return (0, COMPANION_REQUESTS)
					PENDING_WOOD_RESERVE = 0
					PENDING_CARROT_RESERVE = 0
				else:
					return (0, COMPANION_REQUESTS)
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
				return (nk, COMPANION_REQUESTS)
			it0 = lacking(ACTIVE_UNLOCK_PLAN[pi][0])
			if it0 == ITEM_PUMPKIN and (num_unlocked(UNLOCK_PUMPKINS) == 1 or (num_unlocked(UNLOCK_PUMPKINS) == 4 or num_unlocked(UNLOCK_PUMPKINS) == 2) or (num_unlocked(UNLOCK_PUMPKINS) == 5 and m == 3)):
				u_pk = ACTIVE_UNLOCK_PLAN[pi][0]
				pk_amt = get_cost(u_pk)[ITEM_PUMPKIN]
				if not num_unlocked(UNLOCK_CACTUS) and num_unlocked(UNLOCK_PUMPKINS) >= 5:
					pk_amt += 20000
				pk_need = pk_amt - num_items(ITEM_PUMPKIN)
				per_pk = n * n * min(n, 6) * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_PUMPKINS)]
				r_pk = (pk_need + per_pk - 1) // per_pk
				if r_pk >= 2:
					pf_c = (r_pk * n * n * get_cost(ENTITY_PUMPKIN)[ITEM_CARROT] * PUMPKIN_CARROT_MULTIPLIER) // 1 + 16
					if n == 8 and num_unlocked(UNLOCK_PUMPKINS) == 2:
						pf_c -= 120
					elif n == 12 and num_unlocked(UNLOCK_PUMPKINS) == 5:
						pf_c = 4400
				else:
					pf_c = n * n * 2 * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_PUMPKINS)]
				if num_items(ITEM_CARROT) < pf_c:
					pi = -1
					has_pi = False
					goal = {ITEM_CARROT: pf_c}
					gn = 1
					g0 = ITEM_CARROT
					v0 = pf_c
					pf_v = pf_c
					global CURRENT_ITEM_GOALS
					CURRENT_ITEM_GOALS = ({ITEM_CARROT: pf_c * 2}, {ITEM_CARROT: pf_c * 2}, goal)
					need_vars()
					PENDING_WOOD_RESERVE = 0
					PENDING_CARROT_RESERVE = 0
					hy_chk, chk1, chk1_c, wc_c, pk8_ok, pf_v_100, need_h, tw_iw, i1, i01, i3, i23, i7, i67, h_lim, w_cut_lim, pk12_a, pk12_any, pf_v_m, nv6_pos, f_tc, h_min = mh_upd(lp, gn, has_pi, g0, pf_v, n, fm, wc_off, is12_4, u0, u0_lvl, has_s2)
					f_tc_go = f_tc and has_pi and gn == 1
				else:
					return (nk, COMPANION_REQUESTS)
			elif it0 not in MIXED_FARM_ITEM_SET:
				return (nk, COMPANION_REQUESTS)
			if has_pi:
				global CURRENT_ITEM_GOALS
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
				hy_chk, chk1, chk1_c, wc_c, pk8_ok, pf_v_100, need_h, tw_iw, i1, i01, i3, i23, i7, i67, h_lim, w_cut_lim, pk12_a, pk12_any, pf_v_m, nv6_pos, f_tc, h_min = mh_upd(lp, gn, has_pi, g0, pf_v, n, fm, wc_off, is12_4, u0, u0_lvl, has_s2)
				f_tc_go = f_tc and has_pi and gn == 1
		if nk:
			ks = ks_full[nk:]
			at_0 = False
		elif did_b:
			ks = ks_full
			at_0 = True
		elif lp:
			ks = ks_full
			at_0 = True
			if num_items(ITEM_POWER) < MIN_POWER_BEFORE_REFILL:
				return (0, COMPANION_REQUESTS)
			PENDING_WOOD_RESERVE = 0
			PENDING_CARROT_RESERVE = 0
		else:
			return (0, COMPANION_REQUESTS)

def need_vars():
	global GOAL_HAY_NOW
	global GOAL_HAY_LOOKAHEAD
	global GOAL_WOOD_NOW
	global GOAL_WOOD_LOOKAHEAD
	global GOAL_CARROT_NOW
	global GOAL_CARROT_LOOKAHEAD
	global HAS_TREES_UNLOCK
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
	HAS_TREES_UNLOCK = num_unlocked(UNLOCK_TREES) > 0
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
			if max_drones() <= 2:
				WOOD_EARLY_STOP_LIMIT = GOAL_WOOD_NOW - 28000
			else:
				WOOD_EARLY_STOP_LIMIT = GOAL_WOOD_NOW - 8000

CARROT_COMPANION_YIELD = 0

def mz_ph1d(current_tile, treasure_tile, unopened_walls, base_parent_tree, opened_tiles, wall_dir_info):
	reached_treasure = False
	opened_dirs = []
	unused_parent_node, unused_up_dir, unused_down_dir, unused_parent_tile, unused_self_tile, unused_parent_walls, unused_self_walls, unused_depth, current_passages = base_parent_tree[current_tile]
	for wall_dir in unopened_walls:
		if can_move(wall_dir):
			opposite_dir, tile_offset = wall_dir_info[wall_dir]
			neighbor_tile = current_tile + tile_offset
			unused_parent_node, unused_up_dir, unused_down_dir, unused_parent_tile, unused_self_tile, unused_parent_walls, neighbor_walls, unused_depth, neighbor_passages = base_parent_tree[neighbor_tile]
			current_passages.append((opposite_dir, wall_dir, neighbor_tile, unopened_walls, neighbor_walls, neighbor_passages))
			neighbor_passages.append((wall_dir, opposite_dir, current_tile, neighbor_walls, unopened_walls, current_passages))
			opened_tiles.append(current_tile)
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
	return reached_treasure

def mz_w1d(cur, c, da, db, has_lms, lms, ea0, eb0):
	ea = ea0
	eb = eb0
	dif = da - db
	dif2 = dif
	if has_lms:
		best_d = da + db
		got_lm = False
		for d2 in lms:
			ea2 = d2[cur]
			eb2 = d2[c]
			u0, u1, u2, u3, u4, u5, u6, da2, u8 = ea2
			u0, u1, u2, u3, u4, u5, u6, db2, u8 = eb2
			dv = da2 + db2
			if dv < best_d:
				best_d = dv
				ea = ea2
				eb = eb2
				got_lm = True
		if got_lm:
			u0, u1, u2, u3, u4, u5, u6, da2, u8 = ea
			u0, u1, u2, u3, u4, u5, u6, db2, u8 = eb
			dif2 = da2 - db2
			if dif > 0:
				rem = best_d - dif
			else:
				rem = best_d + dif
			if rem >= 0:
				a = cur
				b = c
				ta = ea0
				loc_tb = eb0
				up = []
				down = None
				if dif:
					if dif > 0:
						for iter_idx in range(dif):
							ta, rm, fm, a, x, pa, pb, dd, u8 = ta
							up.append(rm)
					else:
						for iter_idx in range(-dif):
							loc_tb, rm, fm, b, x, pa, pb, dd, u8 = loc_tb
							down = (fm, down)
				ok0 = False
				if a == b:
					ok0 = True
				elif rem >= 2:
					for iter_idx in range(rem // 2):
						ta, rm, fm, a, x, pa, pb, dd, u8 = ta
						up.append(rm)
						loc_tb, rm, fm, b, x, pa, pb, dd, u8 = loc_tb
						down = (fm, down)
						if a == b:
							ok0 = True
							break
				if ok0:
					for d in up:
						move(d)
					while down:
						mv, down = down
						move(mv)
					return
	down = None
	a = cur
	b = c
	if dif2:
		if dif2 > 0:
			for iter_idx in range(dif2):
				ea, rm, fm, a, x, pa, pb, dd, u8 = ea
				move(rm)
		else:
			for iter_idx in range(-dif2):
				eb, rm, fm, b, x, pa, pb, dd, u8 = eb
				down = (fm, down)
	while a != b:
		ea, rm, fm, a, x, pa, pb, dd, u8 = ea
		move(rm)
		eb, rm, fm, b, x, pa, pb, dd, u8 = eb
		down = (fm, down)
	while down:
		mv, down = down
		move(mv)

def mz_serve_1d(goal, per, cost, g0):
	global MAZE_CURRENT_TILE
	n = MAZE_SIZE
	pt = MAZE_PARENT_DIR
	lim = g0 + 300 * per
	cur = MAZE_CURRENT_TILE
	rem_s = max(1, (goal - num_items(ITEM_GOLD) + per - 1) // per)
	ea0 = pt[cur]
	u0, u1, u2, u3, u4, u5, u6, da, u8 = ea0
	lms = []
	has_lms = False
	rr_cnt = 0
	pm = {North: (South, n), East: (West, 1), South: (North, -n), West: (East, -1)}
	tot = rem_s - 1
	n1 = min(6, tot)
	ok_t = True
	for iter_idx in range(n1):
		t = measure()
		if not t:
			ok_t = False
			break
		tx, ty = t
		c = tx + ty * n
		eb0 = pt[c]
		u0, u1, u2, u3, u4, u5, u6, db, u8 = eb0
		mz_w1d(cur, c, da, db, False, lms, ea0, eb0)
		cur = c
		da = db
		ea0 = eb0
		if ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost):
			continue
		if mz_endh(lim, cost):
			MAZE_CURRENT_TILE = cur
			return 2
	rem2 = tot - n1
	np = min(rem2 // 2, 19)
	if ok_t:
		for iter_idx in range(np):
			t = measure()
			if not t:
				ok_t = False
				break
			tx, ty = t
			c = tx + ty * n
			eb0 = pt[c]
			u0, u1, u2, u3, u4, u5, u6, db, u8 = eb0
			use_g0 = False
			ea = ea0
			eb = eb0
			dif = da - db
			dif2 = dif
			if has_lms:
				best_d = da + db
				got_lm = False
				for d2 in lms:
					ea2 = d2[cur]
					eb2 = d2[c]
					u0, u1, u2, u3, u4, u5, u6, da2, u8 = ea2
					u0, u1, u2, u3, u4, u5, u6, db2, u8 = eb2
					dv = da2 + db2
					if dv < best_d:
						best_d = dv
						ea = ea2
						eb = eb2
						got_lm = True
				if got_lm:
					u0, u1, u2, u3, u4, u5, u6, da2, u8 = ea
					u0, u1, u2, u3, u4, u5, u6, db2, u8 = eb
					dif2 = da2 - db2
					if dif > 0:
						rem = best_d - dif
					else:
						rem = best_d + dif
					if rem >= 0:
						a = cur
						b = c
						ta = ea0
						loc_tb = eb0
						up = []
						down = None
						if dif:
							if dif > 0:
								for iter_idx in range(dif):
									up.append(ta)
									ta, rm, fm, a, x, pa, pb, dd, u8 = ta
							else:
								for iter_idx in range(-dif):
									down = (loc_tb, down)
									loc_tb, rm, fm, b, x, pa, pb, dd, u8 = loc_tb
						if a == b:
							use_g0 = True
						elif rem >= 2:
							for iter_idx in range(rem // 2):
								up.append(ta)
								ta, rm, fm, a, x, pa, pb, dd, u8 = ta
								down = (loc_tb, down)
								loc_tb, rm, fm, b, x, pa, pb, dd, u8 = loc_tb
								if a == b:
									use_g0 = True
									break
			new_us = []
			go = True
			if use_g0:
				for e0, mv, fm, cur, x, pa, pb, dd, u8 in up:
					move(mv)
					for d0 in pa:
						if can_move(d0):
							if mz_ph1d(cur, c, pa, pt, new_us, pm):
								go = False
							break
					if go:
						continue
					break
			else:
				down = None
				a = cur
				b = c
				if dif2:
					if dif2 > 0:
						for iter_idx in range(dif2):
							ea, rm, fm, a, x, pa, pb, dd, u8 = ea
							move(rm)
							for d0 in pa:
								if can_move(d0):
									if mz_ph1d(a, c, pa, pt, new_us, pm):
										go = False
									break
							if go:
								continue
							break
					else:
						for iter_idx in range(-dif2):
							down = (eb, down)
							eb, rm, fm, b, x, pa, pb, dd, u8 = eb
				if go:
					while a != b:
						ea, rm, fm, a, x, pa, pb, dd, u8 = ea
						move(rm)
						down = (eb, down)
						eb, rm2, fm2, b, x2, pa2, pb2, dd, u8 = eb
						for d0 in pa:
							if can_move(d0):
								if mz_ph1d(a, c, pa, pt, new_us, pm):
									go = False
									a = b
								break
			if go:
				while down:
					e, down = down
					e0, rm, mv, p0, cur, pa, pc, dd, u8 = e
					move(mv)
					for d0 in pc:
						if can_move(d0):
							if mz_ph1d(cur, c, pc, pt, new_us, pm):
								down = None
							break
			cur = c
			if new_us:
				for nu in new_us:
					if rr_cnt < 10:
						rr_cnt += 1
						u0, u1, u2, u3, u4, u5, rp0, u7, ac0 = pt[nu]
						rn = (None, North, North, nu, nu, rp0, rp0, 0, ac0)
						dp2 = {nu: rn}
						q = (rn, ac0, None)
						d1 = 1
						while q:
							nq = None
							while q:
								xn, ax, q = q
								u0, u1, u2, u3, xc, u5, u6, u7, u8 = xn
								for rd, fd, y, px, py, ay in ax:
									if y not in dp2:
										yn = (xn, rd, fd, xc, y, px, py, d1, ay)
										dp2[y] = yn
										nq = (yn, ay, nq)
							q = nq
							d1 += 1
						lms.append(dp2)
						has_lms = True
			da = db
			ea0 = eb0
			if not ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost):
				if mz_endh(lim, cost):
					MAZE_CURRENT_TILE = cur
					return 2
			t = measure()
			if not t:
				ok_t = False
				break
			tx, ty = t
			c = tx + ty * n
			eb0 = pt[c]
			u0, u1, u2, u3, u4, u5, u6, db, u8 = eb0
			mz_w1d(cur, c, da, db, has_lms, lms, ea0, eb0)
			cur = c
			da = db
			ea0 = eb0
			if ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost):
				continue
			if mz_endh(lim, cost):
				MAZE_CURRENT_TILE = cur
				return 2
	rem3 = tot - n1 - np * 2
	if ok_t and rem3 > 0:
		for iter_idx in range(rem3):
			t = measure()
			if not t:
				ok_t = False
				break
			tx, ty = t
			c = tx + ty * n
			eb0 = pt[c]
			u0, u1, u2, u3, u4, u5, u6, db, u8 = eb0
			mz_w1d(cur, c, da, db, has_lms, lms, ea0, eb0)
			cur = c
			da = db
			ea0 = eb0
			if ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost):
				continue
			if mz_endh(lim, cost):
				MAZE_CURRENT_TILE = cur
				return 2
	if ok_t:
		t = measure()
		if t:
			tx, ty = t
			c = tx + ty * n
			eb0 = pt[c]
			u0, u1, u2, u3, u4, u5, u6, db, u8 = eb0
			mz_w1d(cur, c, da, db, has_lms, lms, ea0, eb0)
			if get_entity_type() == ENTITY_TREASURE:
				harvest()
			return 0
	MAZE_CURRENT_TILE = cur
	if num_items(ITEM_GOLD) >= goal:
		return 0
	return 1

def mz_endh(max_maze_gold, substance_cost):
	gold_before = num_items(ITEM_GOLD)
	if (gold_before >= max_maze_gold or num_items(ITEM_WEIRD_SUBSTANCE) < substance_cost) and can_harvest() and get_entity_type() == ENTITY_TREASURE:
		harvest()
		return num_items(ITEM_GOLD) > gold_before
	return False

def mz_hclr():
	current_entity = get_entity_type()
	if current_entity == ENTITY_HEDGE or current_entity == ENTITY_TREASURE:
		harvest()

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
					MAZE_PARENT_DIR[y] = (bd, d, x)
				if x in MAZE_SHORTEST_PATHS:
					px, rx, lx = MAZE_SHORTEST_PATHS[x]
					if lx < MAZE_RACE_DISTANCE:
						MAZE_SHORTEST_PATHS[y] = (px + [d], (bd, x, rx), lx + 1)
		else:
			keep.append(d)
	prb[x] = keep
	return got

def mz_try_cell(x, prb, tm, n, n1, nn_n):
	adj = MAZE_OPEN_NEIGHBORS
	ax = adj[x]
	px = x % n
	keep = []
	opened = None
	if x < nn_n:
		if (x + n) not in ax:
			if can_move(North):
				opened = [North]
			else:
				keep.append(North)
	if px < n1:
		if (x + 1) not in ax:
			if can_move(East):
				if opened:
					opened.append(East)
				else:
					opened = [East]
			else:
				keep.append(East)
	if x >= n:
		if (x - n) not in ax:
			if can_move(South):
				if opened:
					opened.append(South)
				else:
					opened = [South]
			else:
				keep.append(South)
	if px:
		if (x - 1) not in ax:
			if can_move(West):
				if opened:
					opened.append(West)
				else:
					opened = [West]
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
	rlim2 = race
	if not MAZE_MAP_IS_COMPLETE and n != 8:
		rlim2 = 9999
	rlim = MAZE_RACE_DISTANCE
	has_fp = fast_p != None
	has_rp = race_p != None
	q = []
	for x2 in wk:
		if x2 in paths:
			px2, rx2, lx2 = paths[x2]
			lx1 = lx2 + 1
			lxm = lx2 - 1
			for y in adj[x2]:
				upd = False
				if y not in paths:
					if lx2 < rlim2:
						upd = True
				else:
					py0, ry0, ly = paths[y]
					if lx1 < ly:
						upd = True
					elif ly < lxm:
						u_d, rd, fd1 = d2mv[x2 - y]
						px2 = py0 + fd1
						rx2 = (rd, y, ry0)
						lx2 = ly + 1
						paths[x2] = (px2, rx2, lx2)
						lx1 = lx2 + 1
						lxm = ly
						if has_fp:
							if x2 in own:
								if lx2 <= 11:
									fast_p[(x2 % n, x2 // n)] = (x2, px2, rx2)
							elif has_rp:
								if lx2 <= rlim:
									race_p[(x2 % n, x2 // n)] = px2
						q.append(x2)
				if upd:
					u_d, rd, fd1 = d2mv[y - x2]
					py = px2 + fd1
					ry = (rd, x2, rx2)
					paths[y] = (py, ry, lx1)
					if has_fp:
						if y in own:
							if lx2 < 11:
								fast_p[(y % n, y // n)] = (y, py, ry)
						elif has_rp:
							if lx2 < rlim:
								race_p[(y % n, y // n)] = py
					q.append(y)
	pref = None
	mi = True
	if has_fp:
		for x2 in q:
			if mi:
				t3 = measure()
				if t3 in own_t:
					pref = t3
					break
			mi = not mi
			px, rx, lpx = paths[x2]
			L = lpx + 1
			for y in adj[x2]:
				if y in paths:
					p0, r0, loc_ly = paths[y]
					if L >= loc_ly:
						continue
				elif L > rlim2:
					continue
				u_d, rd, fd1 = d2mv[y - x2]
				py = px + fd1
				ry = (rd, x2, rx)
				paths[y] = (py, ry, L)
				if y in own:
					if L <= 11:
						fast_p[(y % n, y // n)] = (y, py, ry)
				elif L <= rlim:
					race_p[(y % n, y // n)] = py
				q.append(y)
	else:
		for x2 in q:
			if mi:
				t3 = measure()
				if t3 in own_t:
					pref = t3
					break
			mi = not mi
			px, rx, lpx = paths[x2]
			L = lpx + 1
			for y in adj[x2]:
				if y in paths:
					p0, r0, loc_ly = paths[y]
					if L >= loc_ly:
						continue
				elif L > rlim2:
					continue
				u_d, rd, fd1 = d2mv[y - x2]
				py = px + fd1
				ry = (rd, x2, rx)
				paths[y] = (py, ry, L)
				q.append(y)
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
			dn_w = (f0, b_w, dn_w)
			b_w = pb
	if dif > 0:
		for iter_idx in range(dif):
			r0, f0, a_w = pd_w[a_w]
			move(r0)
			t_w = measure()
			if t_w in own_t:
				return (a_w, t_w)
	while a_w != b_w:
		r0, f0, a_w = pd_w[a_w]
		move(r0)
		t_w = measure()
		if t_w in own_t:
			return (a_w, t_w)
		r0, f0, pb = pd_w[b_w]
		dn_w = (f0, b_w, dn_w)
		b_w = pb
	while dn_w:
		mv, a_w, dn_w = dn_w
		move(mv)
		t_w = measure()
		if t_w in own_t:
			return (a_w, t_w)
	return (a_w, None)

def mz_gprobe(cur, c, t, md, dx, dy, own_t, paths, tm, goal_h, goal, lim, cost, pend_wk):
	global MAZE_HAS_SHORTCUT_WALL
	n = MAZE_SIZE
	dd = DIR_TILE_INDEX_OFFSET
	dirs = ALL_DIRECTIONS
	rdirs = OPPOSITE_DIRECTIONS
	bk = OPPOSITE_DIR_INDEX
	adg = MAZE_OPEN_NEIGHBORS
	known = MAZE_TILE_DEPTH
	if dx >= 0:
		hx = East
		rhx = West
		dhx = 1
		khx = 1
	else:
		dx = -dx
		hx = West
		rhx = East
		dhx = -1
		khx = 3
	if dy >= 0:
		hy = North
		rhy = South
		dhy = n
		khy = 0
	else:
		dy = -dy
		hy = South
		rhy = North
		dhy = -n
		khy = 2
	gx = cur
	agx = adg[gx]
	gstk = None
	gab = False
	gat = None
	grem = md
	t1 = None
	while grem:
		if dx >= dy:
			if can_move(hx):
				mv = hx
				rd = rhx
				gy = gx + dhx
				gk = khx
				dx -= 1
			elif dy:
				if can_move(hy):
					mv = hy
					rd = rhy
					gy = gx + dhy
					gk = khy
					dy -= 1
				else:
					break
			else:
				break
		else:
			if can_move(hy):
				mv = hy
				rd = rhy
				gy = gx + dhy
				gk = khy
				dy -= 1
			elif dx:
				if can_move(hx):
					mv = hx
					rd = rhx
					gy = gx + dhx
					gk = khx
					dx -= 1
				else:
					break
			else:
				break
		if gstk:
			if t1 == None:
				t1 = {t: 1}
			gt2 = measure()
			if gt2 not in t1:
				gab = True
				gat = gt2
				break
		move(mv)
		if gy not in agx:
			agx.append(gy)
			if gx in paths:
				pgx, rgx, lgx = paths[gx]
				lgx1 = lgx + 1
				if gy in paths:
					p0, r0, lgy0 = paths[gy]
					if lgx1 < lgy0:
						paths[gy] = (pgx + [mv], (rd, gx, rgx), lgx1)
				else:
					paths[gy] = (pgx + [mv], (rd, gx, rgx), lgx1)
			if gy in adg:
				agy = adg[gy]
				agy.append(gx)
			else:
				bgk = bk[gk]
				agy = [gx]
				adg[gy] = agy
				if gy not in known:
					known[gy] = known[gx] + 1
					MAZE_PARENT_DIR[gy] = (rd, mv, gx)
				if gy in paths:
					pgy, rgy, lgy = paths[gy]
					lgy1 = lgy + 1
					if lgy1 <= MAZE_RACE_DISTANCE:
						for pk2 in (0, 1, 2, 3):
							if pk2 != bgk:
								d2 = dirs[pk2]
								if can_move(d2):
									gz = gy + dd[pk2]
									agy.append(gz)
									if gz in adg:
										if gy not in adg[gz]:
											adg[gz].append(gy)
									else:
										adg[gz] = [gy]
										if gz not in known:
											known[gz] = known[gy] + 1
											MAZE_PARENT_DIR[gz] = (rdirs[pk2], d2, gy)
									if gz in paths:
										p0, r0, lgz0 = paths[gz]
										if lgy1 < lgz0:
											paths[gz] = (pgy + [d2], (rdirs[pk2], gy, rgy), lgy1)
									else:
										paths[gz] = (pgy + [d2], (rdirs[pk2], gy, rgy), lgy1)
						pend_wk.append(gy)
			pend_wk.append(gx)
			MAZE_HAS_SHORTCUT_WALL = True
		else:
			agy = adg[gy]
		gstk = (rd, gx, agx, gstk)
		gx = gy
		agx = agy
		grem -= 1
	if not grem:
		if num_items(ITEM_GOLD) >= goal_h:
			if can_harvest() and get_entity_type() == ENTITY_TREASURE:
				harvest()
			if num_items(ITEM_GOLD) >= goal:
				return (c, None, 0)
		if ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost):
			nt2 = measure()
			if nt2:
				if nt2 in own_t:
					return (c, nt2, 10)
		else:
			g2 = num_items(ITEM_GOLD)
			if (g2 >= lim or num_items(ITEM_WEIRD_SUBSTANCE) < cost) and can_harvest() and get_entity_type() == ENTITY_TREASURE:
				harvest()
				if num_items(ITEM_GOLD) > g2:
					return (c, None, 2)
		rc = 10
	elif gstk:
		if gab:
			if gat:
				if gat in own_t:
					return (gx, gat, 11)
		rc = 11
	else:
		return (gx, None, -1)
	gpr = MAZE_WALLS_TO_CHECK
	gn1 = n - 1
	gnn = n * gn1
	while gstk:
		rd, pgx, pagx, gstk = gstk
		gt2 = measure()
		if gt2 in own_t:
			if gt2:
				return (gx, gt2, rc)
			break
		gg = False
		if gx in gpr:
			gp = gpr[gx]
			for gd in gp:
				if can_move(gd):
					mz_open_dirs(gx, gp, gpr, tm, adg, agx)
					gg = True
					break
		elif mz_try_cell(gx, gpr, tm, n, gn1, gnn):
			gg = True
		if gg:
			pend_wk.append(gx)
			MAZE_HAS_SHORTCUT_WALL = True
		move(rd)
		gx = pgx
		agx = pagx
	if rc == 10 or gab:
		return (gx, None, rc)
	return (gx, None, -1)

def mz_do_race(race_path_dirs, treasure_coords, substance_cost):
	race_aborted = False
	new_treasure_coords = None
	has_stepped = False
	target_treasure_set = {treasure_coords: 1}
	for step_dir in race_path_dirs:
		if has_stepped:
			measured_treasure = measure()
			if measured_treasure not in target_treasure_set:
				race_aborted = True
				new_treasure_coords = measured_treasure
				break
		move(step_dir)
		has_stepped = True
	if not race_aborted:
		return (False, None, ur_guarded_use(ITEM_WEIRD_SUBSTANCE, substance_cost))
	return (True, new_treasure_coords, False)

def mz_try_harv(harvest_gold_threshold, gold_goal):
	if num_items(ITEM_GOLD) >= harvest_gold_threshold:
		if can_harvest() and get_entity_type() == ENTITY_TREASURE:
			harvest()
		if num_items(ITEM_GOLD) >= gold_goal:
			return 0
		return 1
	return 2

def mz_wait_md(watched_treasure_set, wait_deadline, should_buy_megafarm, current_tile):
	global MAZE_CURRENT_TILE
	if should_buy_megafarm:
		while measure() in watched_treasure_set and get_time() < wait_deadline and num_items(ITEM_GOLD) < MAZE_MIDRUN_BUY_GOLD:
			continue
		if num_items(ITEM_GOLD) >= MAZE_MIDRUN_BUY_GOLD:
			unlock(UNLOCK_MEGAFARM)
			MAZE_CURRENT_TILE = current_tile
			return True
	else:
		while measure() in watched_treasure_set and get_time() < wait_deadline and max_drones() <= MAZE_KNOWN_MAX_DRONES:
			continue
		if max_drones() > MAZE_KNOWN_MAX_DRONES:
			MAZE_CURRENT_TILE = current_tile
			return True
	return False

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
	brk = False
	ow2 = None
	while rp:
		rd, x, rp = rp
		move(rd)
		t2 = measure()
		if t2 in own_s:
			brk = True
			ow2 = t2
			break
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
	return (x, wk, brk, ow2)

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
	return (x, wk, ow)

def mz_serve3(goal, per, cost, g0, park):
 # 0: done, 1: the maze's uses are spent, 2: I harvested the spent maze, 3: megafarm split
	if not park:
		return mz_serve_1d(goal, per, cost, g0)
	global MAZE_CURRENT_TILE
	global MAZE_PATHS_NEED_REBUILD
	global MAZE_SHORTEST_PATHS
	global MAZE_HAS_SHORTCUT_WALL
	global MAZE_WAITING_TILE
	n = MAZE_SIZE
	n1 = n - 1
	nn_n = n * n1
	dd = DIR_TILE_INDEX_OFFSET
	dirs = ALL_DIRECTIONS
	rdirs = OPPOSITE_DIRECTIONS
	bk = OPPOSITE_DIR_INDEX
	dmv = {n: North, 1: East, -n: South, -1: West}
	d2mv = {n: (North, South, [North]), 1: (East, West, [East]), -n: (South, North, [South]), -1: (West, East, [West])}
	tm = {North: (0, n, South), East: (1, 1, West), South: (2, -n, North), West: (3, -1, East)}
	up_e = MAZE_START_TIME + MAZE_EARLY_WINDOW_SECS
	up_35 = MAZE_START_TIME + 3.5
	up_75 = MAZE_START_TIME + 7.5
	own = MAZE_TILE_OWNER
	known = MAZE_TILE_DEPTH
	paths = MAZE_SHORTEST_PATHS
	home = MAZE_WAITING_TILE
	hx = home % n
	hy = home // n
	race = MAZE_RACE_DISTANCE
	prb = MAZE_WALLS_TO_CHECK
	lim = g0 + 300 * per
	gmin = goal
	if lim + 1 < gmin:
		gmin = lim + 1
	gmin4 = gmin - 4 * per
	cur = MAZE_CURRENT_TILE
	own_t = {}
	own_s = {None: -1}
	for ox_i in own:
		otk = (ox_i % n, ox_i // n)
		own_t[otk] = ox_i
		own_s[otk] = ox_i
	pref_t = None
	t = measure()
	if t == None or not (t in own_t):
		if cur != home:
			cur, pref_t = mz_walk_home(cur, home, own_s, None)
	last = -1
	seen = 0
	adopt = -1
	w2g_tried = -1
	pend_wk = []
	lp_q = None
	lp_i = 0
	lp_p = None
	lp_race = race
	is_m2 = n == 8
	is_m4 = n == 16
	goal_h = goal - per
	goal_h4 = goal_h - 4 * per
	goal_h8 = goal_h - 8 * per
	g_now = num_items(ITEM_GOLD)
	sx0 = 99
	sx1 = -1
	sy0 = 99
	sy1 = -1
	if MAZE_GRID_COLS > 0:
		mex = MAZE_MY_DRONE_ID % MAZE_GRID_COLS
		mey = MAZE_MY_DRONE_ID // MAZE_GRID_COLS
		sx0 = (mex * n + MAZE_GRID_COLS - 1) // MAZE_GRID_COLS
		sx1 = ((mex + 1) * n - 1) // MAZE_GRID_COLS
		sy0 = (mey * n + MAZE_GRID_ROWS - 1) // MAZE_GRID_ROWS
		sy1 = ((mey + 1) * n - 1) // MAZE_GRID_ROWS
	if is_m2:
		fast_p = None
		race_p = None
	else:
		fast_p = {(hx, hy): (home, [], None)}
		race_p = {}
	mwake = None
	lim_h4 = goal_h4
	if lim - 4 * per < lim_h4:
		lim_h4 = lim - 4 * per
	pno = None
	rbfs = race
	plim = 11
	if is_m2:
		rbfs = 7
		plim = 9999
	can_med = len(own) >= 4
	hp12 = n == 12 or is_m4
	g20 = goal - 20 * per
	chk_md = MAZE_KNOWN_MAX_DRONES > 0
	buy_md = chk_md and MAZE_MIDRUN_BUY_GOLD > 0 and MAZE_MY_DRONE_ID == 0
	sp_chk = False
	if is_m2:
		lm8 = []
		lm8_pend = []
		lm_cap = 12
		lm_rot = 0
		lm_q = None
		med_cnt = 0
		med_st = 0
		med_q = None
		med_best_v = home
		ap_p = {}
	else:
		if not chk_md and n == 12 and max_drones() == 8 and len(own) >= 24:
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
					log("MZ bought " + str(num_unlocked(UNLOCK_MEGAFARM)))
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
						pk, crp, lpk = paths[c]
						has_crp = True
						if lpk <= plim:
							for d in pk:
								move(d)
							cur = c
						else:
							st0 = 3
							t1 = {t: 1}
							oab = False
							for d in pk:
								if not st0:
									st0 = 3
									loc_t2 = measure()
									if loc_t2 not in t1:
										oab = True
										oat = loc_t2
										break
								move(d)
								st0 -= 1
							if oab:
								cur = get_pos_x() + get_pos_y() * n
								if oat in own_t:
									pref_t = oat
								elif cur != home and cur in paths:
									loc_x = cur
									p0, rp, l0 = paths[cur]
									while rp:
										loc_t2 = measure()
										if loc_t2 in own_s:
											if loc_t2:
												pref_t = loc_t2
											break
										rd, loc_x, rp = rp
										move(rd)
									cur = loc_x
								break
							cur = c
					else:
						mz_walk(cur, c, 9999)
						cur = c
				else:
					need_w = True
					if ap_p:
						if c in ap_p:
							ap = ap_p[c]
							if cur in ap:
								need_w = False
								z = cur
								while z != c:
									loc_p = ap[z]
									move(dmv[loc_p - z])
									z = loc_p
								cur = c
						if need_w:
							if cur in ap_p:
								ap = ap_p[cur]
								if c in ap:
									need_w = False
									st = None
									z = c
									while z != cur:
										loc_p = ap[z]
										st = (dmv[z - loc_p], st)
										z = loc_p
									while st:
										mv, st = st
										move(mv)
									cur = c
					if need_w:
						if cur in paths and c in paths:
							p, rp_cur, lp = paths[cur]
							q, crp, lq = paths[c]
							has_crp = True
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
							if j:
								via_d = lp + lq - j - j
							else:
								via_d = lp + lq
							best_ea8 = None
							if is_m2:
								if via_d > 3:
									if lm8:
										bd8 = via_d
										if cur in own:
											for d8 in lm8:
												ea8 = d8[cur]
												eb8 = d8[c]
												u0, u1, u2, u3, da8 = ea8
												u0, u1, u2, u3, db8 = eb8
												dv8 = da8 + db8
												if dv8 < bd8:
													bd8 = dv8
													best_ea8 = ea8
													best_eb8 = eb8
										else:
											for d8 in lm8:
												if cur in d8:
													ea8 = d8[cur]
													eb8 = d8[c]
													u0, u1, u2, u3, da8 = ea8
													u0, u1, u2, u3, db8 = eb8
													dv8 = da8 + db8
													if dv8 < bd8:
														bd8 = dv8
														best_ea8 = ea8
														best_eb8 = eb8
							if best_ea8:
								a8 = cur
								b8 = c
								dw8 = None
								u0, u1, u2, u3, da8 = best_ea8
								u0, u1, u2, u3, db8 = best_eb8
								dif8 = da8 - db8
								if dif8:
									if dif8 > 0:
										for iter_idx in range(dif8):
											best_ea8, rm, fm, a8, loc_dd = best_ea8
											move(rm)
									else:
										for iter_idx in range(-dif8):
											best_eb8, rm, fm, b8, loc_dd = best_eb8
											dw8 = (fm, dw8)
								while a8 != b8:
									best_ea8, rm, fm, a8, loc_dd = best_ea8
									move(rm)
									best_eb8, rm, fm, b8, loc_dd = best_eb8
									dw8 = (fm, dw8)
								while dw8:
									mv, dw8 = dw8
									move(mv)
								cur = c
							else:
								if via_d <= plim:
									if j < lp:
										rp = rp_cur
										if j:
											for iter_idx in range(lp - j):
												rd, nx, rp = rp
												move(rd)
										else:
											while rp:
												rd, nx, rp = rp
												move(rd)
									if j:
										for d in q[j:]:
											move(d)
									else:
										for d in q:
											move(d)
									cur = c
								else:
									oab = False
									st0 = 3
									t1 = {t: 1}
									rp = rp_cur
									for iter_idx in range(lp - j):
										if not st0:
											st0 = 3
											loc_t2 = measure()
											if loc_t2 not in t1:
												oab = True
												oat = loc_t2
												break
										rd, nx, rp = rp
										move(rd)
										st0 -= 1
									if not oab:
										for d in q[j:]:
											if not st0:
												st0 = 3
												loc_t2 = measure()
												if loc_t2 not in t1:
													oab = True
													oat = loc_t2
													break
											move(d)
											st0 -= 1
									if oab:
										cur = get_pos_x() + get_pos_y() * n
										if oat in own_t:
											pref_t = oat
										elif cur != home and cur in paths:
											loc_x = cur
											p0, rp, l0 = paths[cur]
											while rp:
												loc_t2 = measure()
												if loc_t2 in own_s:
													if loc_t2:
														pref_t = loc_t2
													break
												rd, loc_x, rp = rp
												move(rd)
											cur = loc_x
										break
									cur = c
						else:
							mz_walk(cur, c, 9999)
							cur = c
				if g_now >= goal_h8:
					hr = mz_try_harv(goal_h, goal)
					if hr < 2:
						if not hr:
							return 0
						break
				if ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost):
					g_now += per
					pno = None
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
							if is_m2:
								lm8_pend.append(c)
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
					if c in paths:
						p0, crp, l0 = paths[c]
						has_crp = True
				if has_crp:
					x, wk, brk, ow2 = mz_wh_prb(c, crp, nt, own_s, prb, tm, n, n1, nn_n)
					if wk:
						if not med_st and can_med:
							med_st = 1
						if is_m2:
							lm8_pend.append(wk[-1])
						if brk or (measure() in own_t):
							pend_wk += wk
							MAZE_HAS_SHORTCUT_WALL = True
						else:
							pr = mz_relax_bfs(wk, paths, rbfs, own_t, d2mv, fast_p, race_p)
							mwake = None
							if pr:
								pend_wk += wk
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
			w2g_tried = -1
			old_pno = pno
			pno = t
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
					adj = MAZE_OPEN_NEIGHBORS
					if lp_q == None:
						lp_race = rbfs
						if not MAZE_MAP_IS_COMPLETE and (not is_m2 or len(own) < MAZE_PRUNE_PATHS_MIN_TILES):
							lp_race = 999
						lp_p = {home: ([], None, 0)}
						if not is_m2:
							lp_fp = {(hx, hy): (home, [], None)}
							lp_rp = {}
						lp_q = [home]
						lp_i = 0
					intr_p = False
					if lp_i > 0:
						lp_q = lp_q[lp_i:]
						lp_i = 0
					lmi = True
					for x in lp_q:
						if lmi:
							t3 = measure()
							if t3 in own_t:
								pref_t = t3
								intr_p = True
								break
						lmi = not lmi
						lp_i += 1
						px, rx, lpx = lp_p[x]
						axl = adj[x]
						if x in own:
							if x not in prb:
								if len(axl) == 4:
									prb[x] = ()
								else:
									pr0 = []
									px0 = x % n
									if x < nn_n:
										if (x + n) not in axl:
											pr0.append(North)
									if px0 < n1:
										if (x + 1) not in axl:
											pr0.append(East)
									if x >= n:
										if (x - n) not in axl:
											pr0.append(South)
									if px0:
										if (x - 1) not in axl:
											pr0.append(West)
									if pr0:
										prb[x] = pr0
									else:
										prb[x] = ()
								lmi = True
						elif lpx >= lp_race:
							continue
						lpx1 = lpx + 1
						if is_m2:
							for y in axl:
								if y not in lp_p:
									u_d, rd, fd1 = d2mv[y - x]
									py = px + fd1
									ry = (rd, x, rx)
									lp_p[y] = (py, ry, lpx1)
									lp_q.append(y)
						else:
							for y in axl:
								if y not in lp_p:
									u_d, rd, fd1 = d2mv[y - x]
									py = px + fd1
									ry = (rd, x, rx)
									lp_p[y] = (py, ry, lpx1)
									if y in own:
										if lpx < 11:
											lp_fp[(y % n, y // n)] = (y, py, ry)
									elif lpx < race:
										lp_rp[(y % n, y // n)] = py
									lp_q.append(y)
					if intr_p:
						continue
					MAZE_PATHS_NEED_REBUILD = False
					MAZE_SHORTEST_PATHS = lp_p
					paths = lp_p
					if not is_m2:
						fast_p = lp_fp
						race_p = lp_rp
						mwake = None
					lp_q = None
				if pend_wk:
					pr = mz_relax_bfs(pend_wk, paths, rbfs, own_t, d2mv, fast_p, race_p)
					mwake = None
					if pr != None:
						pref_t = pr
						continue
					pend_wk = []
				if cur == home:
					if c in paths:
						p0, r0, loc_lp = paths[c]
						if loc_lp <= race:
							go_for = True
						elif is_m2:
							if old_pno:
								if loc_lp <= 7:
									ox, oy = old_pno
									if loc_lp < abs(tx - ox) + abs(ty - oy):
										go_for = True
					elif not MAZE_MAP_IS_COMPLETE:
						if not is_m2:
							gdx = tx - hx
							if gdx <= 4:
								if gdx >= -4:
									gdy = ty - hy
									if gdy <= 4:
										if gdy >= -4:
											gmd = abs(gdx) + abs(gdy)
											if gmd >= 2:
												if gmd <= 4:
													w2g_tried = c
													cur, gpt, gr = mz_gprobe(cur, c, t, gmd, gdx, gdy, own_s, paths, tm, goal_h, goal, lim, cost, pend_wk)
													if gr == 0:
														return 0
													if gr == 2:
														MAZE_CURRENT_TILE = cur
														return 2
													if gr >= 10:
														if gr == 10:
															last = -1
														pref_t = gpt
														continue
				if not go_for:
					do_med = True
					if is_m2:
						if lm_q or lm8_pend:
							adj8 = MAZE_OPEN_NEIGHBORS
							if not lm_q:
								src8 = lm8_pend.pop()
								if src8 in adj8:
									lm_src = src8
									r8 = (None, North, North, src8, 0)
									lm_d = {src8: r8}
									lm_q = (src8, r8, None)
									lm_i = 1
									lm_rem = len(own)
									if src8 in own:
										lm_rem -= 1
							if lm_q:
								intr8 = False
								t8_1 = {t: 1}
								while lm_q:
									t8 = measure()
									if t8 not in t8_1:
										pref_t = t8
										intr8 = True
										break
									ln8 = None
									while lm_q:
										x8, xn8, lm_q = lm_q
										for y8 in adj8[x8]:
											if y8 not in lm_d:
												fm8, rm8, u8 = d2mv[y8 - x8]
												yn8 = (xn8, rm8, fm8, x8, lm_i)
												lm_d[y8] = yn8
												ln8 = (y8, yn8, ln8)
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
								else:
									if not lm_rem:
										if len(lm8) < lm_cap:
											lm8.append(lm_d)
										else:
											lm8[lm_rot] = lm_d
											lm_rot = (lm_rot + 1) % lm_cap
									lm_q = None
						if lm_q or lm8_pend:
							do_med = False
					if do_med:
						if hp12:
							if cur == home:
								if not MAZE_PATHS_NEED_REBUILD:
									if not pend_wk:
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
											if not med_st and can_med:
												med_st = 1
											pr = mz_relax_bfs([home], paths, race, own_t, d2mv, fast_p, race_p)
											mwake = None
											if pr != None:
												pend_wk.append(home)
												pref_t = pr
												continue
						if sp_chk:
							if num_drones() >= 8:
								sp_chk = False
							elif get_time() >= sp_t:
								MAZE_CURRENT_TILE = cur
								return 4
						if med_st:
							if cur == home:
								if med_st < 2:
									if g_now >= g20:
										med_st = 0
								if med_st == 1:
									ad = MAZE_OPEN_NEIGHBORS
									med_home_s = 0
									ok_h = True
									mc_hi = []
									med_cands = []
									mc2 = []
									for v in own:
										if v in paths:
											p0, r0, lv = paths[v]
											med_home_s += lv
											if v != home:
												dv = len(ad[v])
												if dv >= 3:
													if lv <= 2:
														mc_hi.append(v)
													else:
														med_cands.append(v)
												elif not mc_hi:
													if not med_cands:
														if dv == 2:
															mc2.append(v)
										else:
											ok_h = False
											break
									if ok_h:
										if mc_hi:
											med_cands = mc_hi + med_cands
										elif not med_cands:
											med_cands = mc2
										min_g = len(own) // 5
										if not is_m2:
											min_g = len(own) // 10
										if min_g < 1:
											min_g = 1
										med_ci = 0
										med_q = None
										med_best_v = home
										med_best_s = med_home_s - min_g + 1
										med_st = 2
									else:
										med_st = 0
								if med_st == 2:
									ad = MAZE_OPEN_NEIGHBORS
									intr = False
									med_chg = False
									own_m1 = len(own) - 1
									mc_n = len(med_cands)
									t1 = {t: 1}
									m_cont = not is_m2 and MAZE_MAP_IS_COMPLETE and not chk_md and not sp_chk
									if m_cont:
										if not mwake:
											mwake = {None: 1}
											for wk0 in own_t:
												mwake[wk0] = 1
											for wk0 in race_p:
												mwake[wk0] = 1
									while med_ci < mc_n:
										pruned = False
										if not med_q:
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
													med_q = (loc_y, med_q)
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
											if is_m2:
												while med_q:
													loc_t3 = measure()
													if loc_t3 not in t1:
														pref_t = loc_t3
														intr = True
														break
													while med_q:
														loc_x, med_q = med_q
														for loc_y in ad[loc_x]:
															if loc_y not in med_par:
																med_par[loc_y] = loc_x
																med_nq2 = (loc_y, med_nq2)
																if loc_y in own:
																	med_rem -= 1
																	if not med_rem:
																		med_q = None
																		break
													if not med_rem:
														break
													med_lb += med_rem
													if med_lb >= med_best_s:
														pruned = True
														break
													med_q = med_nq2
													med_nq2 = None
											elif m_cont:
												while med_q:
													while med_q:
														loc_t3 = measure()
														if loc_t3 in mwake:
															pref_t = loc_t3
															intr = True
															break
														loc_x, med_q = med_q
														for loc_y in ad[loc_x]:
															if loc_y not in med_par:
																med_par[loc_y] = loc_x
																med_nq2 = (loc_y, med_nq2)
																if loc_y in own:
																	med_rem -= 1
																	if not med_rem:
																		med_q = None
																		break
													if intr:
														break
													if not med_rem:
														break
													med_lb += med_rem
													if med_lb >= med_best_s:
														pruned = True
														break
													med_q = med_nq2
													med_nq2 = None
											else:
												while med_q:
													while med_q:
														loc_t3 = measure()
														if loc_t3 not in t1:
															pref_t = loc_t3
															intr = True
															break
														loc_x, med_q = med_q
														for loc_y in ad[loc_x]:
															if loc_y not in med_par:
																med_par[loc_y] = loc_x
																med_nq2 = (loc_y, med_nq2)
																if loc_y in own:
																	med_rem -= 1
																	if not med_rem:
																		med_q = None
																		break
													if intr:
														break
													if not med_rem:
														break
													med_lb += med_rem
													if med_lb >= med_best_s:
														pruned = True
														break
													med_q = med_nq2
													med_nq2 = None
											if intr:
												break
										ap_p[med_v0] = med_par
										if not pruned:
											if not med_rem:
												if med_lb < med_best_s:
													med_best_s = med_lb
													med_best_v = med_v0
										med_q = None
										med_ci += 1
									if intr:
										if m_cont:
											t = pref_t
											pref_t = None
											cfr = True
											go_for = True
										else:
											continue
									else:
										if med_best_v != home and med_best_v in paths:
											med_np = {med_best_v: ([], None, 0)}
											if not is_m2:
												med_fp = {(med_best_v % n, med_best_v // n): (med_best_v, [], None)}
												med_rp = {}
											med_nq = (med_best_v, [], None, None)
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
									ad = MAZE_OPEN_NEIGHBORS
									mr = rbfs
									if not MAZE_MAP_IS_COMPLETE and (not is_m2 or len(own) < MAZE_PRUNE_PATHS_MIN_TILES):
										mr = 999
									intr = False
									t1 = {t: 1}
									m_cont = not is_m2 and MAZE_MAP_IS_COMPLETE and not chk_md and not sp_chk
									if m_cont:
										if not mwake:
											mwake = {None: 1}
											for wk0 in own_t:
												mwake[wk0] = 1
											for wk0 in race_p:
												mwake[wk0] = 1
									while med_nq:
										lpx1 = med_ni + 1
										past_mr = med_ni >= mr
										if is_m2:
											while med_nq:
												loc_t3 = measure()
												if loc_t3 not in t1:
													pref_t = loc_t3
													intr = True
													break
												loc_x, loc_px, loc_rx, med_nq = med_nq
												if past_mr:
													if loc_x not in own:
														continue
												for loc_y in ad[loc_x]:
													if loc_y not in med_np:
														u_d, rd, fd1 = d2mv[loc_y - loc_x]
														py = loc_px + fd1
														ry = (rd, loc_x, loc_rx)
														med_np[loc_y] = (py, ry, lpx1)
														med_nq2 = (loc_y, py, ry, med_nq2)
										else:
											do_fp = med_ni < 11
											do_rp = med_ni < race
											mchk = t1
											while med_nq:
												loc_t3 = measure()
												if m_cont:
													if loc_t3 in mwake:
														pref_t = loc_t3
														intr = True
														break
												elif loc_t3 not in mchk:
													pref_t = loc_t3
													intr = True
													break
												loc_x, loc_px, loc_rx, med_nq = med_nq
												if past_mr:
													if loc_x not in own:
														continue
												for loc_y in ad[loc_x]:
													if loc_y not in med_np:
														u_d, rd, fd1 = d2mv[loc_y - loc_x]
														py = loc_px + fd1
														ry = (rd, loc_x, loc_rx)
														med_np[loc_y] = (py, ry, lpx1)
														if loc_y in own:
															if do_fp:
																med_fp[(loc_y % n, loc_y // n)] = (loc_y, py, ry)
														elif do_rp:
															med_rp[(loc_y % n, loc_y // n)] = py
														med_nq2 = (loc_y, py, ry, med_nq2)
										if intr:
											break
										med_nq = med_nq2
										med_nq2 = None
										med_ni = lpx1
									if intr:
										if m_cont:
											t = pref_t
											pref_t = None
											cfr = True
											go_for = True
										else:
											continue
									else:
										med_st = 4
										if m_cont:
											loc_t3 = measure()
											if loc_t3 not in t1:
												pref_t = loc_t3
												continue
								if med_st == 4:
									if med_best_v in paths and measure() == t:
										wp, wr0, wl0 = paths[med_best_v]
										ab = False
										for d in wp:
											move(d)
											loc_t2 = measure()
											if loc_t2 == None or loc_t2 in own_t:
												if loc_t2 in own_t:
													pref_t = loc_t2
												ab = True
												break
											if chk_md and max_drones() > MAZE_KNOWN_MAX_DRONES:
												ab = True
												break
										if ab:
											cur = get_pos_x() + get_pos_y() * n
										else:
											cur = med_best_v
										home = med_best_v
										hx = home % n
										hy = home // n
										MAZE_WAITING_TILE = home
										paths = med_np
										MAZE_SHORTEST_PATHS = paths
										if not is_m2:
											fast_p = med_fp
											race_p = med_rp
											mwake = None
										med_st = 0
										med_cnt += 1
										if med_cnt >= 12:
											can_med = False
										continue
									elif not (med_best_v in paths):
										med_st = 0

		if not go_for:
			if MAZE_MAP_IS_COMPLETE:
				lt_p = t
				lt1 = {lt_p: 1}
				if chk_md:
					t = measure()
					if buy_md:
						while num_items(ITEM_GOLD) < MAZE_MIDRUN_BUY_GOLD:
							if t not in lt1:
								break
							t = measure()
							if t not in lt1:
								break
							t = measure()
						if num_items(ITEM_GOLD) >= MAZE_MIDRUN_BUY_GOLD:
							unlock(UNLOCK_MEGAFARM)
							MAZE_CURRENT_TILE = cur
							return 3
					else:
						while max_drones() <= MAZE_KNOWN_MAX_DRONES:
							if t not in lt1:
								break
							t = measure()
							if t not in lt1:
								break
							t = measure()
						if max_drones() > MAZE_KNOWN_MAX_DRONES:
							MAZE_CURRENT_TILE = cur
							return 3
					if cur == home:
						cfr = True
					else:
						pref_t = t
						continue
				elif cur == home:
					if is_m2:
						t = measure()
						while t in lt1:
							t = measure()
						if t in own_t:
							c0 = own_t[t]
							if c0 in paths:
								c = c0
								fpk, frp, fl0 = paths[c0]
								for d in fpk:
									move(d)
								if g_now >= goal_h4:
									hr = mz_try_harv(goal_h, goal)
									if hr < 2:
										cur = c
										if not hr:
											return 0
										continue
								fok = ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost)
								did_f = True
							else:
								pref_t = t
								continue
						else:
							pref_t = t
							continue
					else:
						can_stay = False
						if not sp_chk:
							if not MAZE_PATHS_NEED_REBUILD:
								if not pend_wk:
									if not med_st:
										if home in prb:
											hp0 = prb[home]
											all_fp = len(fast_p) == len(own)
											can_stay = True
						t = measure()
						while True:
							while t in lt1:
								t = measure()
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
										break
								fok = ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost)
								did_f = True
								break
							if t in race_p:
								if g_now < lim_h4:
									rab, rat, rok = mz_do_race(race_p[t], t, cost)
									did_r = True
									break
							if can_stay:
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
						if not did_f:
							if not did_r:
								continue
				else:
					t = measure()
					while t in lt1:
						t = measure()
					pref_t = t
					continue
			elif c in known:
				deadline = seen + MAZE_RESCUE_WAIT_SECS
				is_early = seen < up_e
				is_w2 = False
				if not is_m2 and cur == home and c in paths and w2g_tried != c:
					p0, r0, lp2 = paths[c]
					if lp2 <= race + 7:
						wd0 = 0.18
						if is_m4:
							wd0 = 0.16
						elif chk_md:
							wd0 = 0.28
						w2d = seen + wd0 + 0.03 * (lp2 - race)
						if w2d < deadline:
							deadline = w2d
							is_w2 = True
				if is_early:
					deadline = seen + MAZE_EARLY_RESCUE_SECS
				elif is_m4 and not is_w2:
					if c in paths:
						p0, r0, rd = paths[c]
					else:
						rd = abs(cur % n - tx) + abs(cur // n - ty)
					if rd > 12:
						rd = 12
					deadline = seen + 0.55 + 0.04 * rd
				lt_p = t
				lt1 = {lt_p: 1}
				if chk_md:
					if mz_wait_md(lt1, deadline, buy_md, cur):
						return 3
					go_for = measure() in lt1
					if go_for and not is_w2 and MAZE_ADOPT_NEIGHBOR_STEPS > 0 and not is_early and (not is_m4 or seen >= up_75) and c in MAZE_OPEN_NEIGHBORS:
						adopt = c
				elif cur == home:
					chg = False
					t = measure()
					while True:
						if t not in lt1:
							chg = True
							break
						t = measure()
						if t not in lt1:
							chg = True
							break
						if get_time() >= deadline:
							break
						t = measure()
					if chg:
						if not is_m2:
							cfr = True
						else:
							pref_t = t
							continue
					else:
						go_for = True
						if not is_w2 and MAZE_ADOPT_NEIGHBOR_STEPS > 0 and not is_early and (not is_m4 or seen >= up_75) and c in MAZE_OPEN_NEIGHBORS:
							adopt = c
				else:
					while measure() in lt1 and get_time() < deadline:
						continue
					go_for = measure() in lt1
					if go_for and not is_w2 and MAZE_ADOPT_NEIGHBOR_STEPS > 0 and not is_early and (not is_m4 or seen >= up_75) and c in MAZE_OPEN_NEIGHBORS:
						adopt = c
			else:
				do_lost = False
				in_sec = False
				if MAZE_LOST_WAIT_SECS > 0:
					if sx0 <= tx <= sx1:
						if sy0 <= ty <= sy1:
							in_sec = True
							do_lost = True
					if not do_lost:
						if is_m4:
							if seen >= up_35:
								if (c + n) in known:
									do_lost = True
								elif (c - n) in known:
									do_lost = True
								elif tx < n1:
									if (c + 1) in known:
										do_lost = True
								if not do_lost:
									if tx:
										if (c - 1) in known:
											do_lost = True
				if do_lost:
					lw = MAZE_LOST_WAIT_SECS
					if is_m4 and seen >= up_35:
						if in_sec:
							lw = 0.65
						else:
							lw = 1.1
					deadline = seen + lw
					lt_p = t
					lt1 = {lt_p: 1}
					lgo = False
					if chk_md:
						if mz_wait_md(lt1, deadline, buy_md, cur):
							return 3
						lgo = measure() in lt1
					elif cur == home:
						chg = False
						t = measure()
						while True:
							if t not in lt1:
								chg = True
								break
							t = measure()
							if t not in lt1:
								chg = True
								break
							if get_time() >= deadline:
								break
							t = measure()
						if chg:
							if not is_m2:
								cfr = True
							else:
								pref_t = t
								continue
						else:
							lgo = True
					else:
						while measure() in lt1 and get_time() < deadline:
							continue
						lgo = measure() in lt1
					if lgo:
						pre = None
						used_w = False
						bv = cur
						if is_m4:
							bd = abs(cur % n - tx) + abs(cur // n - ty)
							for kv in known:
								kd = abs(kv % n - tx) + abs(kv // n - ty)
								if kd < bd:
									bd = kd
									bv = kv
									if bd == 1:
										break
							if bv != cur:
								if cur == home and bv in paths:
									pre = None
									rp_m = {North: South, East: West, South: North, West: East}
									pbv, rbv, lbv = paths[bv]
									for pk in pbv:
										if measure() not in lt1:
											break
										move(pk)
										pre = (rp_m[pk], pre)
								else:
									mz_walk(cur, bv, 9999)
									used_w = True
						x = get_pos_x() + get_pos_y() * n
						p = mz_seek(c, True)
						if get_pos_x() + get_pos_y() * n == c:
							ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost)
							if x in known:
								pd = MAZE_PARENT_DIR
								adj = MAZE_OPEN_NEIGHBORS
								if not (x in adj):
									adj[x] = []
								for k in p:
									y = x + dd[k]
									if not (y in known):
										pd[y] = (rdirs[k], dirs[k], x)
										known[y] = known[x] + 1
									if not (y in adj):
										adj[y] = []
									if y not in adj[x]:
										adj[x].append(y)
										adj[y].append(x)
									own[y] = True
									otk = (y % n, y // n)
									own_t[otk] = y
									own_s[otk] = y
									if x in paths:
										px0, rx0, lx0 = paths[x]
										lx1 = lx0 + 1
										su = y not in paths
										if not su:
											p0, r0, ly0 = paths[y]
											su = lx1 < ly0
										if su:
											paths[y] = (px0 + [dirs[k]], (rdirs[k], x, rx0), lx1)
									x = y
								st2 = []
								todo = [[]]
								for k in range(4):
									if can_move(dirs[k]) and not ((x + dd[k]) in known):
										todo[0].append(k)
								left = MAZE_MAX_REPAIR_STEPS
								while len(todo) > 0:
									if len(todo[-1]) > 0 and left > 0:
										k = todo[-1].pop()
										y = x + dd[k]
										if y in known or not move(dirs[k]):
											continue
										left -= 1
										pd[y] = (rdirs[k], dirs[k], x)
										known[y] = known[x] + 1
										adj[x].append(y)
										adj[y] = [x]
										own[y] = True
										otk = (y % n, y // n)
										own_t[otk] = y
										own_s[otk] = y
										if x in paths:
											px0, rx0, lx0 = paths[x]
											paths[y] = (px0 + [dirs[k]], (rdirs[k], x, rx0), lx0 + 1)
										st2.append(k)
										x = y
										ks = []
										for k2 in range(4):
											if k2 != bk[k] and can_move(dirs[k2]) and not ((x + dd[k2]) in known):
												ks.append(k2)
										todo.append(ks)
									else:
										todo.pop()
										if len(st2) > 0 and len(todo) > 0:
											k = st2.pop()
											move(rdirs[k])
											x -= dd[k]
								MAZE_PATHS_NEED_REBUILD = True
								lp_q = None
								if not is_m2:
									race_p = {}
									mwake = None
								if not med_st and can_med:
									med_st = 1
						for loc_k in p[::-1]:
							move(rdirs[loc_k])
						if is_m4:
							if pre != None:
								while pre:
									mv, pre = pre
									move(mv)
							elif used_w:
								mz_walk(bv, cur, 9999)
				else:
					lt_p = t
					lt1 = {lt_p: 1}
					if chk_md:
						if buy_md:
							while measure() in lt1 and num_items(ITEM_GOLD) < MAZE_MIDRUN_BUY_GOLD:
								continue
						else:
							while measure() in lt1 and max_drones() <= MAZE_KNOWN_MAX_DRONES:
								continue
						continue
					elif cur == home:
						t = measure()
						while t in lt1:
							t = measure()
						if not is_m2:
							cfr = True
						else:
							pref_t = t
							continue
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
				fok = ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost)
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
		if did_r:
			cur = get_pos_x() + get_pos_y() * n
			if not rab:
				if rok:
					g_now += per
					pno = None
					last = -1
					rnt = measure()
					if rnt in own_t:
						pref_t = rnt
						continue
					rat = rnt
			if rat in own_t:
				pref_t = rat
			elif cur != home and cur in paths:
				p0, rrp, l0 = paths[cur]
				cur, rwk, ow0 = mz_wh_ab(cur, own_s, prb, tm, rrp, n, n1, nn_n)
				if ow0:
					pref_t = ow0
				if rwk:
					if not med_st and can_med:
						med_st = 1
					pend_wk += rwk
					MAZE_HAS_SHORTCUT_WALL = True
			continue
		if did_f or go_for:
			wh_r = None
			has_wh = False
			if did_f:
				cur = c
				if fok:
					g_now += per
					pno = None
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
						pref_t = nt
						continue
				else:
					nt = -1
					if mz_endh(lim, cost):
						MAZE_CURRENT_TILE = cur
						return 2
				wh_r = frp
				has_wh = True
			else:
				aborted = False
				abt_t = None
				if adj_k >= 0:
					move(dirs[adj_k])
					adj = MAZE_OPEN_NEIGHBORS
					if not (c in known):
						known[c] = known[cur] + 1
						MAZE_PARENT_DIR[c] = (rdirs[adj_k], dirs[adj_k], cur)
					if cur in adj and c not in adj[cur]:
						adj[cur].append(c)
						if c in adj:
							adj[c].append(cur)
						else:
							adj[c] = [cur]
						if cur in paths and not (c in paths):
							pc0, rc0, lc0 = paths[cur]
							if lc0 < race:
								paths[c] = (pc0 + [dirs[adj_k]], (rdirs[adj_k], cur, rc0), lc0 + 1)
					prev_cur = cur
					cur = c
				elif cur == home and c in paths:
					gms = False
					t1 = {t: 1}
					pc1, rc1, lc1 = paths[c]
					for d in pc1:
						if gms:
							t2 = measure()
							if t2 not in t1:
								aborted = True
								abt_t = t2
								break
						move(d)
						gms = True
					if aborted:
						cur = get_pos_x() + get_pos_y() * n
					else:
						cur = c
				else:
					mz_walk(cur, c, 9999)
					cur = c
				if aborted:
					if abt_t in own_t:
						pref_t = abt_t
					elif cur != home and cur in paths:
						p0, rrp, l0 = paths[cur]
						cur, wk, ow0 = mz_wh_ab(cur, own_s, prb, tm, rrp, n, n1, nn_n)
						if ow0:
							pref_t = ow0
						if wk:
							if not med_st and can_med:
								med_st = 1
							pend_wk += wk
							MAZE_HAS_SHORTCUT_WALL = True
					continue
				if g_now >= goal_h8:
					hr = mz_try_harv(goal_h, goal)
					if hr < 2:
						if not hr:
							return 0
						continue
				ok = ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost)
				if ok:
					g_now += per
					pno = None
					last = -1
				if ok and adopt >= 0:
					mz_adopt(adopt)
					can_med = len(own) >= 4 and med_cnt < 12
					MAZE_PATHS_NEED_REBUILD = True
					lp_q = None
					if not is_m2:
						race_p = {}
						mwake = None
					if not med_st and can_med:
						med_st = 1
					for ox_i in own:
						ot_k = (ox_i % n, ox_i // n)
						if not (ot_k in own_t):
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
				if adj_k >= 0 and not (c in paths):
					move(rdirs[adj_k])
					cur = prev_cur
				elif c in paths:
					p0, wh_r, l0 = paths[c]
					has_wh = True
				else:
					mz_walk(cur, home, 9999)
					cur = home
			if has_wh:
				x, wk, brk, ow2 = mz_wh_prb(c, wh_r, nt, own_s, prb, tm, n, n1, nn_n)
				if ow2:
					pref_t = ow2
				if wk:
					if not med_st and can_med:
						med_st = 1
					if is_m2:
						lm8_pend.append(wk[-1])
					if brk or (measure() in own_t):
						pend_wk += wk
						MAZE_HAS_SHORTCUT_WALL = True
					else:
						pr = mz_relax_bfs(wk, paths, rbfs, own_t, d2mv, fast_p, race_p)
						mwake = None
						if pr:
							pend_wk += wk
							pref_t = pr
				cur = x

def tc():
	global PENDING_CARROT_RESERVE
	if can_harvest():
		harvest()
	else:
		current_entity = get_entity_type()
		if current_entity:
			if current_entity != ENTITY_GRASS:
				return
			harvest()
	if get_ground_type() != GROUND_SOIL:
		till()
	if ur_guarded_carrot(ENTITY_CARROT):
		PENDING_CARROT_RESERVE += CARROT_COMPANION_YIELD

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

def mz_park():
	global MAZE_WAITING_TILE
	global MAZE_SHORTEST_PATHS
	global MAZE_PATHS_NEED_REBUILD
	own = MAZE_TILE_OWNER
	root = MAZE_ROOT_TILE
	cn = MAZE_BRANCH_SIZES
	pb = root
	no = len(own)
	if cn:
		if root in cn:
			if cn[root] == no:
				half = no // 2
				ord_l = MAZE_TILE_VISIT_ORDER
				if len(ord_l) == no:
					for x, px in ord_l:
						if cn[x] > half:
							pb = x
				else:
					dp = MAZE_TILE_DEPTH
					pdp = dp[root]
					for x in own:
						if cn[x] > half:
							dx = dp[x]
							if dx > pdp:
								pdp = dx
								pb = x
	MAZE_WAITING_TILE = pb
	MAZE_PATHS_NEED_REBUILD = True
	MAZE_SHORTEST_PATHS = {}

def e_ws_th(wst, idx):
	if wst[idx]:
		wst[idx] = 0
	elif not ur_guarded_use(ITEM_WEIRD_SUBSTANCE):
		ur_guarded_use(ITEM_FERTILIZER)
	harvest()

def e_ws_pt():
	plant(ENTITY_TREE)
	if get_water() < 0.01:
		ur_guarded_use(ITEM_WATER)

def e_ws_g0(wst, gc):
	gnb, gn4 = gc
	if gn4:
		t0, t1, t2, t3 = gnb
		ok = wst[t0] + wst[t1] + wst[t2] + wst[t3] <= 1
	else:
		t0, t1, t2 = gnb
		ok = not (wst[t0] + wst[t1] + wst[t2])
	if ok:
		e = get_entity_type()
		if not e:
			if get_ground_type() == GROUND_SOIL:
				till()
			e = get_entity_type()
		if e:
			if ur_guarded_use(ITEM_WEIRD_SUBSTANCE):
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
			if ur_guarded_use(ITEM_WEIRD_SUBSTANCE):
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
		if ur_guarded_use(ITEM_WEIRD_SUBSTANCE):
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

def e_ws_run_w3(wst, hf):
	w3 = True
	for idx, mv, gmv, gc in hf:
		if can_harvest():
			e_ws_th(wst, idx)
			if w3:
				if unlock(Unlocks.Watering):
					w3 = False
			plant(ENTITY_TREE)
		move(mv)
		if gc:
			e_ws_gtog(wst, gc)
		harvest()
		move(gmv)
	return w3

def wsub_job(i, d, goal, b):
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
			gctrs = (None, None, None, None, None, None, None, None, ((3, 4, 1, 7), 1), None, None, None, None, None, None, None, None, ((8, 5, 11), 0), None, None, None, None, None, None, None, ((12, 13, 9, 15), 1), None, None, None, None, None, None, None, None, ((16, 17, 14), 0), None)
		else:
			gctrs = (None, None, None, None, None, None, None, None, None, ((4, 5, 1, 7), 1), None, None, ((6, 3, 9), 0), None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, ((13, 14, 11, 17), 1), None, None, ((15, 16, 12), 0), None, None, None, None)
		wst = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
		wn = (6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 0, 1, 2, 3, 4, 5)
		we = (1, 2, 3, 4, 5, 0, 7, 8, 9, 10, 11, 6, 13, 14, 15, 16, 17, 12, 19, 20, 21, 22, 23, 18, 25, 26, 27, 28, 29, 24, 31, 32, 33, 34, 35, 30)
		w3_need = num_unlocked(Unlocks.Watering) < 3
		h0 = []
		h1 = []
		halves = (h0, h1)
		c = x + y * 6
		g0 = None
		if not st_t:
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
		for hf in halves:
			for iter_idx in (0, 1, 2):
				g1 = wn[c]
				hf.append((c // 2, North, North, gctrs[g1]))
				c = wn[g1]
				g2 = wn[c]
				hf.append((c // 2, North, North, gctrs[g2]))
				c = wn[g2]
				g3 = t3a[c]
				hf.append((c // 2, tm3, gm3, gctrs[g3]))
				c = t3b[g3]
		mg = (5 * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_GRASS)]) // 2
		mt = (25 * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_TREES)]) // 2
		step_m = mt + mg
		g_g = goal - mg
		g_half = goal - 9 * step_m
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
						if w3_need:
							if unlock(Unlocks.Watering):
								w3_need = False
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
						ur_guarded_use(ITEM_WATER)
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
					if w3_need:
						w3_need = e_ws_run_w3(wst, hf)
					else:
						e_ws_run_nw(wst, hf)
				else:
					sk = (goal - 1 - loc_ws) // step_m
					if sk > 0:
						if w3_need:
							w3_need = e_ws_run_w3(wst, hf[:sk])
						else:
							e_ws_run_nw(wst, hf[:sk])
						rem_hf = hf[sk:]
						loc_ws = num_items(ITEM_WEIRD_SUBSTANCE)
					else:
						rem_hf = hf
					chk_g = loc_ws >= g_g
					for idx, mv, gmv, gc in rem_hf:
						if can_harvest():
							e_ws_th(wst, idx)
							if w3_need:
								if unlock(Unlocks.Watering):
									w3_need = False
							loc_ws = num_items(ITEM_WEIRD_SUBSTANCE)
							if loc_ws >= g_g:
								if loc_ws >= goal:
									return 0
								chk_g = True
							pass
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
	mn = []
	for q in range(n - 1):
		mn.append(1)
	mn.append(0)
	lap = 0
	g16 = goal - 16
	while num_items(ITEM_WEIRD_SUBSTANCE) < goal:
		if WEIRD_FARM_ONE_LAP_ONLY and lap:
			return 0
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
				pl = lap and par
				if e:
					if can_harvest():
						if e == ENTITY_TREE or ws >= g16:
							if ws:
								ur_guarded_use(ITEM_WEIRD_SUBSTANCE)
							elif num_items(ITEM_FERTILIZER):
								ur_guarded_use(ITEM_FERTILIZER)
							harvest()
							if num_items(ITEM_WEIRD_SUBSTANCE) >= goal:
								return 0
						elif e == ENTITY_CARROT or e == ENTITY_GRASS or e == ENTITY_BUSH or pl:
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
	return 0

def weird_round(weird_goal):
	all_drones_v(wsub_job, weird_goal, 0)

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

def sun_get_dxt2(m):
	if m not in SUNFLOWER_DIST_TABLE_2D:
		dt = WRAP_DISTANCE_BY_SIZE[m]
		d2 = dt + dt
		tab = []
		for c in range(m):
			s = m - c
			tab.append(d2[s:s + m])
		SUNFLOWER_DIST_TABLE_2D[m] = tab
	return SUNFLOWER_DIST_TABLE_2D[m]

SUNFLOWER_DIST_TABLE_2D = {}

WEIRD_FARM_ONE_LAP_ONLY = False

SUNFLOWER_PREPLANT_TREES = None

SUNFLOWER_PREPLANT_TREE_SPOTS = (((1, 1), (1, 3), (1, 5), (3, 1), (3, 3), (3, 5), (0, 0), (0, 4), (2, 0), (2, 4), (1, 7), (3, 7)), ((5, 1), (5, 3), (5, 5), (4, 0), (4, 4), (7, 1), (7, 3), (7, 5), (6, 0), (6, 4), (5, 7), (7, 7)))

WRAP_DISTANCE_BY_SIZE = {4: (0, 1, 2, 1), 6: (0, 1, 2, 3, 2, 1), 8: (0, 1, 2, 3, 4, 3, 2, 1), 12: (0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1), 16: (0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 1)}

def sun_near(first_pos, second_pos, start_pos, farm_size):
	return min((first_pos - start_pos) % farm_size, (start_pos - first_pos) % farm_size) < min((second_pos - start_pos) % farm_size, (start_pos - second_pos) % farm_size)

def sun_plant2(i, d, wet, b):
	n = get_world_size()
	w = n
	by = (None, None, None, None, None, None, None, [], [], [], [], [], [], [], [], [])
	by_mt = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
	ready = 0
	need_rd = SUNFLOWER_POWER_TARGET > 0
	gm = 8.1
	c4 = n == 8 and d == 4 and num_unlocked(Unlocks.Carrots) < 4
	c3 = n == 16 and d == 16 and num_unlocked(UNLOCK_CACTUS) < 3
	pa = 1
	if c4 or c3:
		pa = 2
		gm = 8.4
	elif num_unlocked(Unlocks.Mazes) >= 4:
		gm = 8.4
	is_blk = d >= 16 or PUMPKIN_CHAIN_ROUNDS_LEFT > 0
	cl = []
	if is_blk:
		bi, x0, x1, y0, y1 = _blk_box(i, d, n, w)
		sx = get_pos_x()
		sy = get_pos_y()
		fx = i > 0 and sun_near(x1 - 1, x0, sx, w)
		fy = i > 0 and sun_near(y1 - 1, y0, sy, n)
		xr = range(x0, x1)
		dxm = East
		if fx:
			xr = range(x1 - 1, x0 - 1, -1)
			dxm = West
		k_col = 0
		loc_mv = None
		for x in xr:
			if (k_col % 2 == 0) != fy:
				for y in range(y0, y1):
					cl.append((x, y, loc_mv))
					loc_mv = North
			else:
				for y in range(y1 - 1, y0 - 1, -1):
					cl.append((x, y, loc_mv))
					loc_mv = South
			loc_mv = dxm
			k_col += 1
		if b > 0 and len(cl) > b:
			cl = cl[:b]
		if wet[0] == 3 and wet[4] and b <= 5:
		 # fertilized flowers on a plus inside the block: one weird substance at its centre
		 # turns them all back (a weird flower gives half its power)
			cl = []
			pc = ((1, 0), (1, 1), (1, 2), (2, 1), (0, 1))[:b]
			if b == 1:
				pc = ((1, 1),)
			for lx, ly in pc:
				if fx:
					lx = x1 - x0 - 1 - lx
				if fy:
					ly = y1 - y0 - 1 - ly
				cl.append((x0 + lx, y0 + ly, None))
			fc = cl[1 % len(cl)]
			fz_c = (fc[0], fc[1])
	elif d <= w:
		cs = my_cols(i, d)
		x0 = cs[0]
		x1 = cs[-1]
		sx = get_pos_x()
		sy = get_pos_y()
		fx = (d == 2 and n == 8 and i == 1) or (i > 0 and min((x1 - sx) % w, (sx - x1) % w) < min((x0 - sx) % w, (sx - x0) % w))
		xr = range(x0, x1 + 1)
		dxm = East
		if fx:
			xr = range(x1, x0 - 1, -1)
			dxm = West
		k_col = 0
		loc_mv = None
		if i > 0:
			for x in xr:
				if k_col % 2 == 0:
					for dy in range(n):
						cl.append((x, (sy + dy) % n, loc_mv))
						loc_mv = North
				else:
					for dy in range(n - 1, -1, -1):
						cl.append((x, (sy + dy) % n, loc_mv))
						loc_mv = South
				loc_mv = dxm
				k_col += 1
		elif d == 2 and n == 8:
			for y in range(7, -1, -1):
				if y % 2 == 1:
					for x in range(x0, x1 + 1):
						cl.append((x, y, loc_mv))
						loc_mv = East
				else:
					for x in range(x1, x0 - 1, -1):
						cl.append((x, y, loc_mv))
						loc_mv = West
				loc_mv = South
		else:
			for x in xr:
				if (x - x0) % 2 == 0:
					for y in range(n):
						cl.append((x, y, loc_mv))
						loc_mv = North
				else:
					for y in range(n - 1, -1, -1):
						cl.append((x, y, loc_mv))
						loc_mv = South
				loc_mv = dxm
		if b > 0 and len(cl) > b:
			cl = cl[:b]
	act_p = 200 / (400 * 1.5 ** num_unlocked(Unlocks.Speed))
	act_c = (act_p / 2) * 1.03
	if num_items(ITEM_POWER) > 0:
		act_p = act_p / 2
	act_pm = act_p * 1.03
	pa_t = pa * act_pm
	ci = len(cl)
	if d >= 16:
		step_p = act_p * (ci * 2 / 9 + 7)
		pl_per = act_p * 5.0
	else:
		step_p = act_p * (ci * 2 / 9 + 3)
		pl_per = act_p * 2.6
	w0 = wet[0]
	fz = False
	if w0 == 3:
		w1_15 = wet[1] + 15 * step_p
		w3 = wet[3]
		ci_t = w1_15 + ci * pl_per
		fz = 0
		if is_blk and b <= 5:
			fz = wet[4]
	mine = []
	rs = {}
	rl = []
	if SUNFLOWER_PREPLANT_TREES != None and d == 2:
		rl = SUNFLOWER_PREPLANT_TREES[i]
		for rx, ry in rl:
			rs[(rx, ry)] = True
			go_n(rx, ry, n)
			e = get_entity_type()
			if e:
				if e == ENTITY_TREE and can_harvest():
					ur_guarded_use(ITEM_WEIRD_SUBSTANCE)
				harvest()
			plant(ENTITY_TREE)
			ur_guarded_use(ITEM_WEIRD_SUBSTANCE)
			iw = num_items(ITEM_WATER)
			if iw and get_water() < 0.2:
				ur_guarded_use(ITEM_WATER, min(iw, 2))
	is_w3 = w0 == 3
	if is_w3:
		w3_p = w3 + 0.25
	gm4 = gm * 0.25
	if ci > 0:
		go_n(cl[0][0], cl[0][1], n)
	for x, y, mv in cl:
		if mv:
			move(mv)
		elif fz:
			go_n(x, y, n)
		if rs:
			if (x, y) in rs:
				continue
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
		w_cur = get_water()
		if m:
			if is_w3:
				ci_t -= pl_per
				w_raw = 2.025 / (ci_t - m * step_p)
				if w3:
					if w_raw < w3_p:
						w_raw = w3_p
				if w_raw > w_cur + 0.27:
					if w_cur < 0.98:
						if w_raw > 1.25:
							w_raw = 1.25
						k = (w_raw - w_cur - 0.01) // 0.25
						if num_items(ITEM_WATER) >= k:
							ur_guarded_use(ITEM_WATER, k)
							w_cur = get_water()
			elif w0 == 2:
				ci -= 1
				if ci < 17:
					if m >= 11:
						if w_cur < 0.2:
							if num_items(ITEM_WATER):
								ur_guarded_use(ITEM_WATER, 1)
								w_cur = get_water()
			if fz:
				if fz == 2:
					while m != None and m > 7 and m in mine:
						harvest()
						plant(ENTITY_SUNFLOWER)
						m = measure()
					mine.append(m)
				if m:
					ur_guarded_use(ITEM_FERTILIZER)
					by[m].append((x, y, 0))
			else:
				t = get_time() + gm4 / (0.25 + w_cur)
				if need_rd:
					if t > ready:
						ready = t
				by[m].append((x, y, t))
				if t > by_mt[m]:
					by_mt[m] = t
		else:
			if fz == 2:
				mine.append(m)
			t = get_time() + gm4 / (0.25 + w_cur)
			if t > ready:
				ready = t
	if fz:
		go_n(fz_c[0], fz_c[1], n)
		ur_guarded_use(ITEM_WEIRD_SUBSTANCE)
		t = get_time()
		ready = t
		for v in range(7, 16):
			bv = by[v]
			by_mt[v] = t
			for j in range(len(bv)):
				bx, loc_by, bt = bv[j]
				bv[j] = (bx, loc_by, t)
		cl.append((fz_c[0], fz_c[1], None))
		if fz == 2:
		 # every drone cuts its own flowers, one petal level per slot after the last toggle
		 # (no plan, no new drones), then goes straight on to its start of the maze
			seq = []
			for v in range(15, 7, -1):
				for bx, loc_by, bt in by[v]:
					seq.append((v, bx, loc_by))
			if seq:
				go_n(seq[0][1], seq[0][2], n)
			tw = get_time() + 1.5
			while num_items(ITEM_WEIRD_SUBSTANCE) > SUNFLOWER_WEIRD_START_STOCK - d and get_time() < tw:
				continue
			t0 = get_time() + act_p * 1.5
			fd = act_p * 2.7
			for v, bx, loc_by in seq:
				if v < 9:
					break
				go_n(bx, loc_by, n)
				tv = t0 + (15 - v) * fd
				if get_time() > tv + fd - act_p * 0.6:
				 # too late for this level's slot: cutting it now could come after a lower level
					continue
				while get_time() < tv:
					continue
				harvest()
			mz_life(bi, SUNFLOWER_CHAIN_MAZE_DATA[0], SUNFLOWER_CHAIN_MAZE_DATA[1], SUNFLOWER_CHAIN_MAZE_DATA[2], t0 + 6 * fd + act_p * 5, SUNFLOWER_CHAIN_MAZE_DATA[3])
			return None
	cx, cy, mv0 = cl[-1]
	for rx, ry in rl:
		go_n(rx, ry, n)
		while get_entity_type() == ENTITY_TREE and not can_harvest():
			continue
		harvest()
		cx = rx
		cy = ry
	dxt2 = sun_get_dxt2(w)
	dyt2 = sun_get_dxt2(n)
	plan = []
	nz = []
	tot_i = 0
	last_xy = (0, 0)
	cur_est = get_time() + 0.1
	li = 0
	pa_c = pa * act_c
	for v in (15, 14, 13, 12, 11, 10, 9, 8, 7):
		left = by[v]
		nl = len(left)
		if not nl:
			plan.append(None)
		elif nl == 1:
			lx, ly, lt = left[0]
			dd = dxt2[cx][lx] + dyt2[cy][ly]
			arr = cur_est + dd * act_pm
			if lt > arr:
				arr = lt
			cur_est = arr + pa_t
			cx = lx
			cy = ly
			last_xy = (lx, ly)
			plan.append((last_xy,))
			nz.append((li, 1, (i, dd * act_c + pa_c, pa_c, lt + pa_t)))
			tot_i += 1
		else:
			route = []
			walk = 0
			work = nl * pa
			rend = 0
			tot_i += nl
			mt = by_mt[v]
			rem_l = nl - 1
			while rem_l:
				dxr = dxt2[cx]
				dyr = dyt2[cy]
				if cur_est >= mt:
					bj = 0
					bd = 999
					j = 0
					for lx, ly, loc_lt in left:
						dd = dxr[lx] + dyr[ly]
						if dd < bd:
							bd = dd
							bj = j
							if dd == 1:
								if route:
									break
						j += 1
					lx, ly, lt = left.pop(bj)
					bdt = bd * act_pm
					bf = cur_est + bdt
				else:
					bj = 0
					bd = 999
					bf = 999999999
					bf_lo = 999999998
					bf_hi = 999999999
					j = 0
					for lx, ly, loc_lt in left:
						dd = dxr[lx] + dyr[ly]
						arr = cur_est + dd * act_pm
						if loc_lt > arr:
							arr = loc_lt
						if arr < bf_hi:
							if arr < bf_lo or dd < bd:
								bf = arr
								bf_lo = arr - 0.001
								bf_hi = arr + 0.001
								bd = dd
								bj = j
						j += 1
					lx, ly, lt = left.pop(bj)
					bdt = bd * act_pm
				cur_est = bf + pa_t
				lt_p = lt + pa_t
				if route:
					work += bd
					rend = rend + bdt + pa_t
					if lt_p > rend:
						rend = lt_p
				else:
					walk = bd
					rend = lt_p
				route.append((lx, ly))
				cx = lx
				cy = ly
				rem_l -= 1
			lx, ly, lt = left[0]
			bd = dxt2[cx][lx] + dyt2[cy][ly]
			bdt = bd * act_pm
			bf = cur_est + bdt
			if lt > bf:
				bf = lt
			cur_est = bf + pa_t
			work += bd
			rend = rend + bdt + pa_t
			lt_p = lt + pa_t
			if lt_p > rend:
				rend = lt_p
			last_xy = (lx, ly)
			route.append(last_xy)
			cx = lx
			cy = ly
			plan.append(route)
			c2 = work * act_c
			nz.append((li, nl, (i, walk * act_c + c2, c2, rend)))
		li += 1
	return (plan, ready, nz, tot_i, last_xy)

def sun_wait(wait_deadline, power_threshold, power_burn_rate):
	now_time = get_time()
	while now_time < wait_deadline:
		if num_items(ITEM_POWER) + now_time * power_burn_rate >= power_threshold:
			break
		now_time = get_time()
	return now_time

def sun_wc(tile_states, companion_crop, companion_x, companion_y, farm_size):
	companion_pos = (companion_x, companion_y)
	if tile_states[companion_pos] != 2:
		return False
	if companion_crop == ENTITY_CARROT and (num_items(ITEM_HAY) < 32 or num_items(ITEM_WOOD) < 32):
		return False
	go_n(companion_x, companion_y, farm_size)
	if get_entity_type() == None and plant(companion_crop):
		tile_states[companion_pos] = companion_crop
	return True

def sun_wt_e():
	current_crop = get_entity_type()
	while current_crop == ENTITY_SUNFLOWER:
		if can_harvest():
			return True
		current_crop = get_entity_type()
	return False

def sun_cut2(drone_index, total_drones, cut_args):
	farm_size = get_world_size()
	all_cut_plans, level_start_times, levels_to_cut, maze_handoff, level_power_targets, burn_ref_time, power_burn_rate = cut_args
	drone_cut_plan = all_cut_plans[drone_index]
	burn_ref_offset = burn_ref_time * power_burn_rate
	power_deficit_offset = 0.0
	chain_carrot_round = SUNFLOWER_NEXT_CARROT_GOAL != None and maze_handoff == None
	is_plain_cut_mode = maze_handoff == None and SUNFLOWER_NEXT_CARROT_GOAL == None
	is_pre_carrot4_mode = is_plain_cut_mode and farm_size == 8 and total_drones == 4 and num_unlocked(Unlocks.Carrots) < 4
	is_pre_pumpkin_mode = is_plain_cut_mode and farm_size == 8 and total_drones == 4 and num_unlocked(UNLOCK_PUMPKINS) == 4 and num_unlocked(UNLOCK_EXPAND) == 5
	if is_pre_carrot4_mode:
		carrot_seed_cost = get_cost(ENTITY_CARROT)[ITEM_HAY]
	elif is_pre_pumpkin_mode:
		pumpkin_seed_cost = get_cost(ENTITY_PUMPKIN)[ITEM_CARROT]
		cut_pumpkin_tiles = []
	if chain_carrot_round:
		preplanted_carrots = []
		tile_states = {}
		wanted_companions = {}
		queued_companions = []
		for scan_level_idx in range(levels_to_cut):
			scan_route = drone_cut_plan[scan_level_idx]
			if scan_route != None:
				for scan_tile in scan_route:
					tile_states[scan_tile] = 1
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
		for target_x, target_y in level_route:
			for move_dir in x_step_table[target_x - cur_x]:
				move(move_dir)
			cur_x = target_x
			for move_dir in y_step_table[target_y - cur_y]:
				move(move_dir)
			cur_y = target_y
			if is_first_in_level:
				is_first_in_level = False
				if level_index > 0:
					now_time = sun_wait(level_start_time, level_power_target - power_deficit_offset + burn_ref_offset, power_burn_rate)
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
					cut_pumpkin_tiles.append((target_x, target_y))
				else:
					while not can_harvest():
						continue
					harvest()
					if is_pre_carrot4_mode:
						if (target_x + target_y) % 2 == 0:
							plant(ENTITY_TREE)
						elif num_items(ITEM_HAY) >= carrot_seed_cost and num_items(ITEM_WOOD) >= carrot_seed_cost:
							ur_guarded_carrot(ENTITY_CARROT)
			else:
				if sun_wt_e():
					harvest()
					if chain_carrot_round:
						current_tile = (target_x, target_y)
						tile_states[current_tile] = 2
						preplant_crop = None
						is_wanted_companion = current_tile in wanted_companions
						if is_wanted_companion:
							preplant_crop = wanted_companions[current_tile]
						elif len(preplanted_carrots) < 8:
							preplant_crop = ENTITY_CARROT
						if preplant_crop != None:
							if preplant_crop != ENTITY_CARROT or (num_items(ITEM_HAY) >= 32 and num_items(ITEM_WOOD) >= 32):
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
												companion_tile_state = tile_states[companion_pos]
												if companion_tile_state == 1:
													if companion_pos not in wanted_companions:
														wanted_companions[companion_pos] = companion_crop
												elif companion_tile_state == 2:
													queued_companions.append((companion_crop, companion_pos[0], companion_pos[1]))
		if is_pre_pumpkin_mode:
			if cut_pumpkin_tiles:
				replant_x, replant_y = cut_pumpkin_tiles.pop()
				if replant_x == target_x and replant_y == target_y:
					if num_items(ITEM_CARROT) >= pumpkin_seed_cost:
						plant(ENTITY_PUMPKIN)
				else:
					cut_pumpkin_tiles.append((replant_x, replant_y))
		if chain_carrot_round and queued_companions:
			next_level_idx = level_index + 1
			while next_level_idx < levels_to_cut and drone_cut_plan[next_level_idx] == None:
				next_level_idx += 1
			next_level_time = level_start_times[next_level_idx] - 0.14
			next_power_cutoff = level_power_targets[next_level_idx] - power_deficit_offset + burn_ref_offset - 16
			while queued_companions:
				check_time = get_time()
				if check_time >= next_level_time or num_items(ITEM_POWER) + check_time * power_burn_rate >= next_power_cutoff:
					break
				queued_crop, queued_x, queued_y = queued_companions.pop()
				if sun_wc(tile_states, queued_crop, queued_x, queued_y, farm_size):
					target_x = queued_x
					target_y = queued_y
					cur_x = queued_x
					cur_y = queued_y
	if chain_carrot_round:
		adj_power_target = level_power_targets[levels_to_cut] - power_deficit_offset + burn_ref_offset
		final_level_time = level_start_times[levels_to_cut]
		has_uncut_levels = False
		for level_index in range(levels_to_cut, 9):
			if drone_cut_plan[level_index] != None:
				has_uncut_levels = True
				break
		while queued_companions:
			queued_crop, queued_x, queued_y = queued_companions.pop()
			if sun_wc(tile_states, queued_crop, queued_x, queued_y, farm_size):
				cur_x = queued_x
				cur_y = queued_y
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
		return None
	if is_pre_carrot4_mode and SUNFLOWER_CHAIN_MIXED_GOAL != None:
		for level_index in range(levels_to_cut, 9):
			if drone_cut_plan[level_index] != None:
				sun_wait(level_start_times[levels_to_cut], level_power_targets[levels_to_cut] - power_deficit_offset + burn_ref_offset, power_burn_rate)
				break
		start_half = 0
		if cur_y >= 4:
			start_half = 1
		mixed_job(drone_index, total_drones, SUNFLOWER_CHAIN_MIXED_GOAL, (False, False, ((start_half, False), (start_half, False), (start_half, False), (start_half, False)), SUNFLOWER_CHAIN_PLAN_INDEX))
		if drone_index == 0:
			global SUNFLOWER_CHAIN_MIXED_DONE
			SUNFLOWER_CHAIN_MIXED_DONE = True
		return None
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
					replant_x, replant_y = cut_pumpkin_tiles.pop()
					go_n(replant_x, replant_y, farm_size)
					if num_items(ITEM_CARROT) >= pumpkin_seed_cost:
						plant(ENTITY_PUMPKIN)
			now_time = get_time()
		pk_job(drone_index, total_drones, PUMPKIN_CHAIN_ROUNDS_LEFT)
		if drone_index == 0:
			global PUMPKIN_ALREADY_CHAINED
			PUMPKIN_ALREADY_CHAINED = True
		return None
	if maze_handoff != None:
		if total_drones <= 4:
			return mz_sun_exp(maze_handoff[0][drone_index], maze_handoff[1], maze_handoff[2], maze_handoff[3], maze_handoff[4], maze_handoff[5])
		mz_life(maze_handoff[0][drone_index], maze_handoff[1], maze_handoff[2], maze_handoff[3], maze_handoff[4], maze_handoff[5])
	return None

def sun_wet(total_tiles, total_drones, farm_size):
	flower_budget = 0
	planned_flowers = total_tiles
	power_per_flower = 8 * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_SUNFLOWERS)]
	if SUNFLOWER_POWER_TARGET > 0:
		flowers_needed = (SUNFLOWER_POWER_TARGET - num_items(ITEM_POWER) + total_drones * 4) // power_per_flower + 10
		flower_budget = (flowers_needed + total_drones - 1) // total_drones
		planned_flowers = min(total_tiles, flower_budget * total_drones)
	water_stock = num_items(ITEM_WATER)
	if water_stock <= 32 and total_drones == 2 and farm_size != 6:
		water_config = [2]
	else:
		spendable_water = water_stock
		cactus_level = num_unlocked(UNLOCK_CACTUS)
		if farm_size == 8 and total_drones == 4:
			target_grow_time = 2.4
			if num_unlocked(Unlocks.Carrots) < 4:
				target_grow_time = 3.6
		elif farm_size == 12 and total_drones == 4 and cactus_level >= 2:
			target_grow_time = 3.0
		elif farm_size == 12 and total_drones == 4 and spendable_water >= 35:
			target_grow_time = 1.62
		elif spendable_water >= planned_flowers * 0.8:
			target_grow_time = 1.62
		elif spendable_water >= planned_flowers * 0.45:
			target_grow_time = 2.15
			if farm_size >= 16 and cactus_level < 3 and spendable_water < 190:
				target_grow_time = 2.75
		elif spendable_water >= planned_flowers * 0.2:
			target_grow_time = 2.9
		else:
			target_grow_time = 3.8
		if farm_size == 6 and total_drones == 2:
			target_grow_time = 2.9
		min_water_level = 0.0
		dino_level = num_unlocked(Unlocks.Dinosaurs)
		if dino_level >= 5 and spendable_water >= planned_flowers * 3.5:
			min_water_level = 1.0
		elif total_drones >= 16 and dino_level == 0 and farm_size < 16 and spendable_water >= planned_flowers * 2.2:
			min_water_level = 0.5
		fert_mode = 0
		if min_water_level == 1.0 and SUNFLOWER_POWER_TARGET > 0 and total_drones >= 16 and farm_size >= 16 and 0 < flower_budget and flower_budget <= 5 and num_items(ITEM_FERTILIZER) >= flower_budget * total_drones and num_items(ITEM_WEIRD_SUBSTANCE) >= total_drones:
			fert_mode = 1
			global SUNFLOWER_WEIRD_START_STOCK
			SUNFLOWER_WEIRD_START_STOCK = num_items(ITEM_WEIRD_SUBSTANCE)
			if SUNFLOWER_CHAIN_MAZE_DATA != None and len(SUNFLOWER_CHAIN_MAZE_DATA[2]) == total_drones and total_drones == MAZE_EXPECTED_GRID_SIDE * MAZE_EXPECTED_GRID_SIDE and total_drones >= 16:
				fert_mode = 2
		water_config = [3, target_grow_time, 0, min_water_level, fert_mode]
	return (water_config, flower_budget)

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
		return None
	pl, ready, nz, tot, lx = r0
	plans = [pl]
	lxs = [lx]
	cnt = [0, 0, 0, 0, 0, 0, 0, 0, 0]
	by_l = [[], [], [], [], [], [], [], [], []]
	for li, lc, rec in nz:
		cnt[li] = lc
		by_l[li].append(rec)
	k = len(hs) - 1
	while k >= 0:
		rp, rr, rc, qb, rt, rlx = wait_for(hs[k])
		plans += rp
		lxs += rlx
		if rr > ready:
			ready = rr
		tot += rt
		for loc_li in (0, 1, 2, 3, 4, 5, 6, 7, 8):
			cnt[loc_li] += rc[loc_li]
			by_l[loc_li] += qb[loc_li]
		k -= 1
	return (plans, ready, cnt, by_l, tot, lxs)

def power_round2(n):
	ws = get_world_size()
	w_cur = ws
	d = min(max_drones(), ws * ws)
	per_pw = 8 * UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(UNLOCK_SUNFLOWERS)]
	global SUNFLOWER_PREBUILT_ROUND
	if SUNFLOWER_PREBUILT_ROUND != None:
		res = SUNFLOWER_PREBUILT_ROUND
		SUNFLOWER_PREBUILT_ROUND = None
		plans = []
		lxs = []
		ready = 0
		cnt = [0, 0, 0, 0, 0, 0, 0, 0, 0]
		by_l = ([], [], [], [], [], [], [], [], [])
		tot = 0
		for pl, rd, nz, ti, loc_lx in res:
			plans.append(pl)
			lxs.append(loc_lx)
			if rd > ready:
				ready = rd
			tot += ti
			for li, lc, rec in nz:
				cnt[li] += lc
				by_l[li].append(rec)
	else:
		sun_get_dxt2(ws)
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
	act = (act0_b / 2) * 1.03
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
	mz_asg = None
	mz_last = None
	if SUNFLOWER_CHAIN_MAZE_DATA != None and d == len(SUNFLOWER_CHAIN_MAZE_DATA[2]) and (d == MAZE_EXPECTED_GRID_SIDE * MAZE_EXPECTED_GRID_SIDE or d == 4):
		global SUNFLOWER_CHAIN_MAZE_DONE
		SUNFLOWER_CHAIN_MAZE_DONE = True
		st = SUNFLOWER_CHAIN_MAZE_DATA[2]
		if L == 9:
			mz_last = lxs
		else:
			mz_last = []
			for i in range(d):
				c = (0, 0)
				pl = plans[i]
				li = L - 1
				while li >= 0:
					r = pl[li]
					if r != None:
						c = r[-1]
						break
					li -= 1
				mz_last.append(c)
		gx = MAZE_EXPECTED_GRID_SIDE
		if d == 4:
			gx = 2
		gy = d // gx
		mz_asg = []
		used = {}
		for i in range(d):
			lx, ly = mz_last[i]
			j = (lx * gx // ws) + (ly * gy // ws) * gx
			if j < d and j not in used:
				mz_asg.append(j)
				used[j] = True
			else:
				mz_asg.append(-1)
		j = 0
		for i in range(d):
			if mz_asg[i] < 0:
				while j in used:
					j += 1
				mz_asg[i] = j
				used[j] = True
		for i in range(d):
			if mz_asg[i] == 0:
				mz_asg[i] = mz_asg[0]
				mz_asg[0] = 0
				break
	est = 0.015 + d * 0.010
	if mz_asg != None:
		est += 0.03
	if d >= 16 and SUNFLOWER_POWER_TARGET > 0:
		est = 0.14
	if SNAKE_SETUP_WORKER_DRONES != None:
		dino_wait_setup()
	t_ref = get_time()
	T = [0]
	d_pad = 4
	if d <= 4:
		d_pad = 2
	now = t_ref + est + d_pad * act
	ts = []
	for iter_idx in range(d):
		ts.append(now)
	tv = 0
	if L > 0:
		bl0 = by_l[0]
		if bl0:
			for i, c12, c2, c3 in bl0:
				ts[i] = max(now + c12, c3)
			tv = max(ts)
		T.append(tv)
		for li in range(1, L):
			bl = by_l[li]
			if bl:
				for i, c12, c2, c3 in bl:
					ts[i] = max(ts[i] + c12, tv + c2, c3)
				tv = max(ts)
			T.append(tv)
	mz = None
	if mz_asg != None:
		start_at = 0
		act0 = act0_b / 2
		dxt = WRAP_DISTANCE_BY_SIZE[w_cur]
		dyt = WRAP_DISTANCE_BY_SIZE[ws]
		for i in range(d):
			x = st[mz_asg[i]]
			lx, ly = mz_last[i]
			t = ts[i] + act0 * (dxt[x % ws - lx] + dyt[x // ws - ly])
			if t > start_at:
				start_at = t
	rem = get_time() - (t_ref + est)
	if rem > 0:
		for li in range(1, len(T)):
			T[li] = T[li] + rem
		if mz_asg != None:
			start_at = start_at + rem
	if mz_asg != None:
		mz = (mz_asg, SUNFLOWER_CHAIN_MAZE_DATA[0], SUNFLOWER_CHAIN_MAZE_DATA[1], st, start_at, SUNFLOWER_CHAIN_MAZE_DATA[3])
	P = [0]
	t0_b = get_time()
	p_acc = num_items(ITEM_POWER) - 2.0
	if p0_zero and by_l[0]:
		m0 = by_l[0][0][3]
		for b0 in by_l[0]:
			if b0[3] < m0:
				m0 = b0[3]
		if m0 > t0_b:
			t0_b = m0
	br_b = d * spd_r / 3000.0
	for li in range(L):
		p_acc += cnt[li] * per_pw
		P.append(p_acc)
	if mz != None and d <= 4:
		a_sc = (plans, T, L, mz, P, t0_b, br_b)
		hs_sc = []
		for si in range(1, d):
			h = spawn_drone(sun_cut2, si, d, a_sc)
			if h != None:
				hs_sc.append((h, False))
		r0 = sun_cut2(0, d, a_sc)
		mz_after_exp_live(r0, hs_sc, mz[1], mz[2], d, mz[5])
	else:
		fan(sun_cut2, 0, d, d, (plans, T, L, mz, P, t0_b, br_b))

SUNFLOWER_POWER_TARGET = 0

SUNFLOWER_WEIRD_START_STOCK = 0

CARROTS_4_PLAN_INDEX = -1

def power_check():
	if not num_unlocked(UNLOCK_SUNFLOWERS):
		return
	farm_size = get_world_size()
	drone_cap = max_drones()
	if drone_cap == 1:
		if farm_size >= 4:
			if num_items(ITEM_POWER) < MINI_POWER_LOW_THRESHOLD:
				power_mini()
		return
	if farm_size < 6:
		return
	active_drones = drone_cap
	if farm_size < active_drones:
		active_drones = farm_size
	power_threshold = 50 * active_drones
	if active_drones <= 2:
		power_threshold = 20 * active_drones
	elif active_drones == 4:
		if farm_size == 8:
			power_threshold = 140
			pumpkin_level = num_unlocked(UNLOCK_PUMPKINS)
			if pumpkin_level == 2 or pumpkin_level >= 4:
				power_threshold = 180
			global PUMPKIN_CARROT_MULTIPLIER
			PUMPKIN_CARROT_MULTIPLIER = 1.26
			if pumpkin_level >= 4:
				if num_unlocked(Unlocks.Fertilizer) == 2:
					unlock(Unlocks.Fertilizer)
		elif farm_size == 12:
			power_threshold = 120
			global PUMPKIN_CARROT_MULTIPLIER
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
	if maze_level >= 5:
		if num_items(ITEM_BONE):
			power_threshold = 115
		else:
			power_threshold = 145
	if num_items(ITEM_POWER) < power_threshold:
		global SUNFLOWER_POWER_TARGET
		global SUNFLOWER_CHAIN_MIXED_GOAL
		global SUNFLOWER_CHAIN_PLAN_INDEX
		global PUMPKIN_CHAIN_ROUNDS_LEFT
		if maze_level >= 5:
			if num_items(ITEM_BONE):
				SUNFLOWER_POWER_TARGET = 1020
			else:
				SUNFLOWER_POWER_TARGET = 1160
		elif active_drones == 4 and farm_size == 8:
			if num_unlocked(UNLOCK_CARROTS) < 4 and ACTIVE_UNLOCK_PLAN != None:
				global CARROTS_4_PLAN_INDEX
				if CARROTS_4_PLAN_INDEX < 0:
					for plan_step_idx in range(len(ACTIVE_UNLOCK_PLAN)):
						if ACTIVE_UNLOCK_PLAN[plan_step_idx][0] == UNLOCK_CARROTS and ACTIVE_UNLOCK_PLAN[plan_step_idx][1] == 4:
							CARROTS_4_PLAN_INDEX = plan_step_idx
							break
				if CARROTS_4_PLAN_INDEX >= 0:
					SUNFLOWER_CHAIN_PLAN_INDEX = CARROTS_4_PLAN_INDEX
					SUNFLOWER_CHAIN_MIXED_GOAL = set_need(ACTIVE_UNLOCK_PLAN, CARROTS_4_PLAN_INDEX)
			elif num_unlocked(UNLOCK_PUMPKINS) == 4 and num_unlocked(UNLOCK_EXPAND) == 5 and PUMPKIN_CHAIN_ROUNDS_LEFT == 0:
				pumpkin_mult = UNLOCK_LEVEL_MULTIPLIERS[4]
				expand_pumpkin_cost = get_cost(Unlocks.Expand)[Items.Pumpkin]
				pumpkin_rounds_needed = (expand_pumpkin_cost - num_items(Items.Pumpkin) + 64 * 6 * pumpkin_mult - 1) // (64 * 6 * pumpkin_mult)
				carrots_needed = max(64 * 2 * pumpkin_mult, pumpkin_rounds_needed * 64 * pumpkin_mult * 1.26)
				if pumpkin_rounds_needed >= 2 and num_items(Items.Carrot) >= carrots_needed:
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

def pk_tab(table_kind):
	global PUMPKIN_SHORT_MOVE_TABLE
	if PUMPKIN_SHORT_MOVE_TABLE == None:
		PUMPKIN_SHORT_MOVE_TABLE = [None, None, None, None, None]
	table_entry = PUMPKIN_SHORT_MOVE_TABLE[table_kind]
	if table_entry != None:
		return table_entry
	if table_kind == 2:
		loop_dirs = (North, North, North, North, North, East, East, East, East, East, South, West, West, West, West, South, East, East, East, East, South, West, West, West, West, South, East, East, East, East, South, West, West, West, West, West)
		loop_steps = ((0, 0, North), (1, 1, North), (2, 2, North), (3, 3, North), (4, 4, North), (5, 5, East), (6, 13, East), (7, 21, East), (8, 29, East), (9, 37, East), (10, 45, South), (11, 44, West), (12, 36, West), (13, 28, West), (14, 20, West), (15, 12, South), (16, 11, East), (17, 19, East), (18, 27, East), (19, 35, East), (20, 43, South), (21, 42, West), (22, 34, West), (23, 26, West), (24, 18, West), (25, 10, South), (26, 9, East), (27, 17, East), (28, 25, East), (29, 33, East), (30, 41, South), (31, 40, West), (32, 32, West), (33, 24, West), (34, 16, West), (35, 8, West))
		table_entry = (36, 8, ((0, 1, 2, 3, 4, 5), (35, 26, 25, 16, 15, 6), (34, 27, 24, 17, 14, 7), (33, 28, 23, 18, 13, 8), (32, 29, 22, 19, 12, 9), (31, 30, 21, 20, 11, 10)), loop_dirs + loop_dirs, loop_steps + loop_steps, None, False)
	else:
		goto_tables = PUMPKIN_SHORT_MOVE_TABLE[4]
		if goto_tables == None:
			move_east_south2 = (East, South, South)
			move_east_south = (East, South)
			move_east_north = (East, North)
			move_east_north2 = (East, North, North)
			move_east_north3 = (East, North, North, North)
			move_east2_south2 = (East, East, South, South)
			move_east2_south = (East, East, South)
			move_east2_north = (East, East, North)
			move_east2_north2 = (East, East, North, North)
			move_east2_north3 = (East, East, North, North, North)
			move_west2_south2 = (West, West, South, South)
			move_west2_south = (West, West, South)
			move_west2_north = (West, West, North)
			move_west2_north2 = (West, West, North, North)
			move_west2_north3 = (West, West, North, North, North)
			move_west_south2 = (West, South, South)
			move_west_south = (West, South)
			move_west_north = (West, North)
			move_west_north2 = (West, North, North)
			move_west_north3 = (West, North, North, North)
			goto_paths_49 = ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, (East, South, South, South), move_east_south2, move_east_south, STEPS_EAST_1, move_east_north, move_east_north2, move_east_north3, (East, East, South, South, South), move_east2_south2, move_east2_south, STEPS_EAST_2, move_east2_north, move_east2_north2, move_east2_north3, (East, East, East, South, South, South), (East, East, East, South, South), (East, East, East, South), STEPS_EAST_3, (East, East, East, North), (East, East, East, North, North), (East, East, East, North, North, North), (West, West, West, South, South, South), (West, West, West, South, South), (West, West, West, South), STEPS_WEST_3, (West, West, West, North), (West, West, West, North, North), (West, West, West, North, North, North), (West, West, South, South, South), move_west2_south2, move_west2_south, STEPS_WEST_2, move_west2_north, move_west2_north2, move_west2_north3, (West, South, South, South), move_west_south2, move_west_south, STEPS_WEST_1, move_west_north, move_west_north2, move_west_north3, STEPS_SOUTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1)
			goto_paths_55 = ((), STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1, move_east_north, move_east_north2, move_east_north3, move_east_south2, move_east_south, STEPS_EAST_1, move_east_north, move_east_north2, move_east_north3, move_east_south2, move_east_south, move_east2_north, move_east2_north2, move_east2_north3, move_east2_south2, move_east2_south, STEPS_EAST_2, move_east2_north, move_east2_north2, move_east2_north3, move_east2_south2, move_east2_south, move_west2_north, move_west2_north2, move_west2_north3, move_west2_south2, move_west2_south, STEPS_WEST_2, move_west2_north, move_west2_north2, move_west2_north3, move_west2_south2, move_west2_south, move_west_north, move_west_north2, move_west_north3, move_west_south2, move_west_south, STEPS_WEST_1, move_west_north, move_west_north2, move_west_north3, move_west_south2, move_west_south, STEPS_NORTH_1, STEPS_NORTH_2, STEPS_NORTH_3, STEPS_SOUTH_2, STEPS_SOUTH_1)
			goto_tables = (goto_paths_49, goto_paths_55)
			PUMPKIN_SHORT_MOVE_TABLE[4] = goto_tables
		goto_paths_49, goto_paths_55 = goto_tables
		if table_kind == 0:
			loop_dirs = (North, North, North, North, North, East, East, South, West, South, East, South, West, South, East, South, West, West)
			loop_steps = ((0, 0, North), (1, 1, North), (2, 2, North), (3, 3, North), (4, 4, North), (5, 5, East), (6, 16, East), (7, 27, South), (8, 26, West), (9, 15, South), (10, 14, East), (11, 25, South), (12, 24, West), (13, 13, South), (14, 12, East), (15, 23, South), (16, 22, West), (17, 11, West))
			table_entry = (18, 11, ((0, 1, 2, 3, 4, 5), (17, 14, 13, 10, 9, 6), (16, 15, 12, 11, 8, 7)), loop_dirs + loop_dirs, loop_steps + loop_steps, goto_paths_55, False)
		elif table_kind == 1:
			loop_dirs = (North, North, North, East, East, East, South, West, West, South, East, East, South, West, West, West)
			loop_steps = ((0, 0, North), (1, 1, North), (2, 2, North), (3, 3, East), (4, 10, East), (5, 17, East), (6, 24, South), (7, 23, West), (8, 16, West), (9, 9, South), (10, 8, East), (11, 15, East), (12, 22, South), (13, 21, West), (14, 14, West), (15, 7, West))
			table_entry = (16, 7, ((0, 1, 2, 3), (15, 10, 9, 4), (14, 11, 8, 5), (13, 12, 7, 6)), loop_dirs + loop_dirs, loop_steps + loop_steps, goto_paths_49, False)
		else:
			table_entry = (
				(9, 7, None, (North, North, East, East, South, South, West, North), ((0, 0, North), (1, 1, North), (2, 2, East), (3, 9, East), (4, 16, South), (5, 15, South), (6, 14, West), (7, 7, North), (8, 8, None)), goto_paths_49, True),
				(9, 7, None, (South, South, East, East, North, North, West, South), ((0, 2, South), (1, 1, South), (2, 0, East), (3, 7, East), (4, 14, North), (5, 15, North), (6, 16, West), (7, 9, South), (8, 8, None)), goto_paths_49, True),
				(9, 7, None, (North, North, West, West, South, South, East, North), ((0, 14, North), (1, 15, North), (2, 16, West), (3, 9, West), (4, 2, South), (5, 1, South), (6, 0, East), (7, 7, North), (8, 8, None)), goto_paths_49, True),
				(9, 7, None, (South, South, West, West, North, North, East, South), ((0, 16, South), (1, 15, South), (2, 14, West), (3, 7, West), (4, 0, North), (5, 1, North), (6, 2, East), (7, 9, South), (8, 8, None)), goto_paths_49, True),
			)
	PUMPKIN_SHORT_MOVE_TABLE[table_kind] = table_entry
	return table_entry

def pk_wait(merge_check_dir, pumpkin_carrot_cost, wait_seconds, harvest_on_timeout):
	wait_deadline = get_time() + wait_seconds
	hard_deadline = wait_deadline + 25.0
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
			if not (initial_pumpkins <= current_pumpkins < max_expected_pumpkins):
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
						ur_guarded_use(ITEM_WATER)
				ur_guarded_use(ITEM_FERTILIZER)
				return 2
		if tile_water < replant_water_limit:
			if is_small_farm:
				if num_items(ITEM_WATER) >= min_water_stock:
					ur_guarded_use(ITEM_WATER)
			else:
				water_stock = num_items(ITEM_WATER)
				if water_stock >= 12:
					ur_guarded_use(ITEM_WATER)
				elif water_stock:
					if tile_water < 0.25:
						ur_guarded_use(ITEM_WATER)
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
		patch_tile_count, tile_coord_stride, tile_to_cycle_idx, cycle_step_dirs, cycle_tile_entries, local_move_table, skip_route_slice = pk_tab(0)
	elif total_drones == 4:
		if farm_size == 8:
			patch_width = 4
			patch_height = 4
			patch_tile_count, tile_coord_stride, tile_to_cycle_idx, cycle_step_dirs, cycle_tile_entries, local_move_table, skip_route_slice = pk_tab(1)
		else:
			patch_width = 6
			patch_height = 6
			patch_tile_count, tile_coord_stride, tile_to_cycle_idx, cycle_step_dirs, cycle_tile_entries, local_move_table, skip_route_slice = pk_tab(2)
		patch_origin_x = (drone_index % 2) * patch_width
		patch_origin_y = (drone_index // 2) * patch_height
	elif farm_size == 16:
		patch_width = 4
		patch_height = 4
		patch_slot_16 = PUMPKIN_16_DRONE_TILE_ORDER[drone_index]
		patch_origin_x = (patch_slot_16 % 4) * 4
		patch_origin_y = (patch_slot_16 // 4) * 4
		harvester_drone = 1
		patch_tile_count, tile_coord_stride, tile_to_cycle_idx, cycle_step_dirs, cycle_tile_entries, local_move_table, skip_route_slice = pk_tab(1)
	else:
		patch_slot_12 = drone_index
		if SUNFLOWER_DRONE_ORDER != None:
			patch_slot_12 = SUNFLOWER_DRONE_ORDER[drone_index]
			harvester_drone = 1
		patch_origin_x = (patch_slot_12 % 4) * 3
		patch_origin_y = (patch_slot_12 // 4) * 3
		start_x = get_pos_x()
		start_y = get_pos_y()
		orient_idx = 0
		if drone_index != harvester_drone:
			if sun_near(patch_origin_x + 2, patch_origin_x, start_x, 12):
				orient_idx = 2
			if sun_near(patch_origin_y + 2, patch_origin_y, start_y, 12):
				orient_idx += 1
		patch_tile_count, tile_coord_stride, tile_to_cycle_idx, cycle_step_dirs, cycle_tile_entries, local_move_table, skip_route_slice = pk_tab(3)[orient_idx]
		patch_loop_mode = 2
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
		else:
			if rel_start_y - patch_height + 1 <= farm_size - rel_start_y:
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
		end_cycle_idx = pk_pass(patch_tile_count, last_tile_idx, min_water_stock, pumpkin_seed_cost, drone_index, farm_size, rounds_left, is_first_round, cycle_step_dirs, cycle_tile_entries, cycle_start_idx, local_move_table, skip_route_slice)
		is_first_round = False
		if rounds_left <= 1:
			if PUMPKIN_TO_CACTUS_12X12_ARGS != None:
				cactus_12_plan = b3_d12(drone_index, True)
				if drone_index == 0:
					go_n(1, 0, farm_size)
					if not pk_wait(South, pumpkin_seed_cost, 4.0, False):
						return 0
					if not buy(UNLOCK_CACTUS):
						return 0
					if not buy(UNLOCK_CACTUS):
						return 0
				else:
					if drone_index == 1:
						go_n(3, 2, farm_size)
					elif drone_index == 2:
						go_n(3, 10, farm_size)
					else:
						go_n(8, 5, farm_size)
					wait_deadline = get_time() + 12.0
					while num_unlocked(UNLOCK_CACTUS) < 2:
						if get_time() > wait_deadline:
							return 0
				if b3_job12(drone_index, total_drones, (PUMPKIN_TO_CACTUS_12X12_ARGS[0], PUMPKIN_TO_CACTUS_12X12_ARGS[1], PUMPKIN_TO_CACTUS_12X12_ARGS[2], cactus_12_plan)) == 0 and drone_index == 0:
					PUMPKIN_TO_CACTUS_12X12_ARGS = 0
				return 0
			if PUMPKIN_TO_CACTUS_ARGS == None:
				return 0
			if drone_index == harvester_drone:
				go_n(3, 0, farm_size)
				if not pk_wait(South, pumpkin_seed_cost, 2.5, False):
					return 0
				if num_items(ITEM_PUMPKIN) < 121544 or not buy(UNLOCK_CACTUS):
					return 0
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
			while get_entity_type() == ENTITY_PUMPKIN:
				if get_time() > wait_deadline:
					if num_items(ITEM_CARROT) < pumpkin_seed_cost or get_time() > hard_deadline:
						return 0

def pk_mv(gxy, tc, ax, ay, gx, gy):
	if gxy != None:
		for d in gxy[tc - ax]:
			move(d)
		return (tc, ay)
	tx = tc // 8
	ty = tc % 8
	for d in gx[tx - ax]:
		move(d)
	for d in gy[ty - ay]:
		move(d)
	return (tx, ty)

def pk_pass(L, Lm1, wwg, seed, i, n, a, first, pdir_init, all_t2, start_at, gxy, nosl):
	p0 = num_items(ITEM_PUMPKIN)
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
			PUMPKIN_SLICE_CACHE[sk] = (ts, ps)
	if first:
		todo = []
		rem = Lm1
		for item in ts:
			e = get_entity_type()
			if e != ENTITY_PUMPKIN:
				if e == ENTITY_DEAD_PUMPKIN:
					if not plant(ENTITY_PUMPKIN):
						return -1
				else:
					if e and (not COMPANION_REQUESTS or e != ENTITY_GRASS):
						harvest()
					if num_items(ITEM_CARROT) < seed:
						return -1
					if get_ground_type() != GROUND_SOIL:
						till()
					if not plant(ENTITY_PUMPKIN):
						harvest()
						plant(ENTITY_PUMPKIN)
				if get_water() < PUMPKIN_MIN_WATER_LEVEL:
					if num_items(ITEM_WATER) >= wwg:
						ur_guarded_use(ITEM_WATER)
				todo.append(item)
			elif not can_harvest():
				todo.append(item)
			if rem:
				loc_a, b, dm = item
				move(dm)
				rem -= 1
	else:
		for d_m in ps:
			if not plant(ENTITY_PUMPKIN):
				return -1
			if get_water() < PUMPKIN_MIN_WATER_LEVEL:
				if num_items(ITEM_WATER) >= wwg:
					ur_guarded_use(ITEM_WATER)
			move(d_m)
		if not plant(ENTITY_PUMPKIN):
			return -1
		if get_water() < PUMPKIN_MIN_WATER_LEVEL:
			if num_items(ITEM_WATER) >= wwg:
				ur_guarded_use(ITEM_WATER)
		todo = ts
	at, ax, d_at = ts[Lm1]
	ay = 0
	gx = None
	gy = None
	if gxy == None:
		ay = ax % 8
		ax = ax // 8
		gx = FAST_MOVE_X_STEPS[n]
		gy = FAST_MOVE_Y_STEPS[n]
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
			ft = 3.0
			w_rep = 0.0
		else:
			r = a
			if r < 1:
				r = 1
			ft = 2.95 - min(1.1, max(0, num_items(ITEM_FERTILIZER) - 24) / (r * 4.0))
	elif n == 8:
		ft = 1.8
		if L == 16:
			ft = 2.2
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
	if gxy != None:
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
	else:
		while lt > 1:
			if lt <= 3:
				if get_time() >= tf:
					break
			nt = []
			for item in todo:
				at, loc_tc, d_at = item
				tx = loc_tc // 8
				ty = loc_tc % 8
				for d in gx[tx - ax]:
					move(d)
				for d in gy[ty - ay]:
					move(d)
				ax = tx
				ay = ty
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
		nt = []
		for item in todo:
			at, tc, d_at = item
			ax, ay = pk_mv(gxy, tc, ax, ay, gx, gy)
			while True:
				if can_harvest():
					break
				e = get_entity_type()
				if e == ENTITY_PUMPKIN:
					if num_items(ITEM_FERTILIZER):
						if get_water() < 0.225:
							if num_items(ITEM_WATER) >= wwg:
								ur_guarded_use(ITEM_WATER)
						ur_guarded_use(ITEM_FERTILIZER)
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
		pk_mv(gxy, tc, ax, ay, gx, gy)
		while True:
			if can_harvest():
				return at
			e = get_entity_type()
			if e == ENTITY_PUMPKIN:
				if get_time() >= tf:
					if num_items(ITEM_FERTILIZER):
						ur_guarded_use(ITEM_FERTILIZER)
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
	global SUNFLOWER_PREBUILT_ROUND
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
		sun_get_dxt2(16)
		pk_tab(1)
	else:
		pk_tab(3)
	r = 0
	if d >= 2 and n >= 6:
	 # several rounds with the same drones: drone 0 harvests once the field has merged and
	 # the others replant as soon as their cells are cut
		per = n * n * 6 * lvl_mult(UNLOCK_PUMPKINS)
		pc = PUMPKIN_CARROT_MULTIPLIER
		if n >= 16:
			pc = 0.92
		elif n == 8 and d == 4:
			pc = 1.26
		elif n == 8 and d == 2:
			pc = 1.26
		elif n == 6:
			pc = 1.50
		r = (goal - num_items(ITEM_PUMPKIN) + per - 1) // per
		rc = (num_items(ITEM_CARROT) + PUMPKIN_EXTRA_CARROT_CREDIT) // (n * n * get_cost(ENTITY_PUMPKIN)[ITEM_CARROT] * pc)
		if rc < r:
			r = rc
			PUMPKIN_TO_CACTUS_ARGS = None
			PUMPKIN_TO_CACTUS_12X12_ARGS = None
	if r < 2:
		PUMPKIN_TO_CACTUS_ARGS = None
		PUMPKIN_TO_CACTUS_12X12_ARGS = None
	if r >= 2:
		fan(pk_job, 0, d, d, r)
	else:
		fan(pk_job, 0, d, d, 0)
	if PUMPKIN_TO_CACTUS_12X12_ARGS == 0:
		if get_entity_type() != ENTITY_CACTUS:
			go_n(0, 0, n)
		harvest()
		LAST_CACTUS_12X12_TIME = get_time()
	elif PUMPKIN_TO_CACTUS_ARGS == 0:
	 # the cactus rounds ran on in pk_job: their last harvest, once every drone is back
		if get_entity_type() != ENTITY_CACTUS:
			go_n(0, 0, n)
		harvest()
		LAST_CACTUS_16X16_TIME = get_time()
	elif get_entity_type() == ENTITY_PUMPKIN:
		p0 = num_items(ITEM_PUMPKIN)
		harvest()
		if n == 16 and num_items(ITEM_PUMPKIN) - p0 >= 10000:
			LAST_CACTUS_16X16_TIME = get_time()
		elif n == 12 and num_items(ITEM_PUMPKIN) - p0 >= 5000:
			global LAST_CACTUS_12X12_TIME
			LAST_CACTUS_12X12_TIME = get_time()

ENTITY_CACTUS = Entities.Cactus

LAST_CACTUS_12X12_TIME = -99.0

LAST_CACTUS_16X16_TIME = -99.0

def b3_mk_fj(tile_count, encoded_layout, world_size):
	hex_to_int = HEX_CHAR_TO_INT
	char_to_dir = DIR_CHAR_TO_DIRECTION
	smaller_neighbor_1 = []
	smaller_neighbor_2 = []
	dir_to_smaller_1 = []
	dir_to_smaller_2 = []
	smaller_neighbor_count = []
	larger_neighbor_1 = []
	larger_neighbor_2 = []
	dir_to_larger_1 = []
	dir_to_larger_2 = []
	larger_neighbor_count = []
	tile_coords = []
	offset_dir_smaller_1 = tile_count + tile_count
	offset_dir_smaller_2 = offset_dir_smaller_1 + tile_count
	offset_smaller_count = offset_dir_smaller_2 + tile_count
	offset_larger_1 = offset_smaller_count + tile_count
	offset_larger_2 = offset_larger_1 + tile_count
	offset_dir_larger_1 = offset_larger_2 + tile_count
	offset_dir_larger_2 = offset_dir_larger_1 + tile_count
	offset_larger_count = offset_dir_larger_2 + tile_count
	offset_coords = offset_larger_count + tile_count
	for tile_idx in range(tile_count):
		smaller_neighbor_1.append(hex_to_int[encoded_layout[tile_idx]])
		smaller_neighbor_2.append(hex_to_int[encoded_layout[tile_count + tile_idx]])
		dir_to_smaller_1.append(char_to_dir[encoded_layout[offset_dir_smaller_1 + tile_idx]])
		dir_to_smaller_2.append(char_to_dir[encoded_layout[offset_dir_smaller_2 + tile_idx]])
		smaller_neighbor_count.append(hex_to_int[encoded_layout[offset_smaller_count + tile_idx]])
		larger_neighbor_1.append(hex_to_int[encoded_layout[offset_larger_1 + tile_idx]])
		larger_neighbor_2.append(hex_to_int[encoded_layout[offset_larger_2 + tile_idx]])
		dir_to_larger_1.append(char_to_dir[encoded_layout[offset_dir_larger_1 + tile_idx]])
		dir_to_larger_2.append(char_to_dir[encoded_layout[offset_dir_larger_2 + tile_idx]])
		larger_neighbor_count.append(hex_to_int[encoded_layout[offset_larger_count + tile_idx]])
		coord_char_idx = offset_coords + tile_idx + tile_idx
		tile_coords.append((hex_to_int[encoded_layout[coord_char_idx]] - 4, hex_to_int[encoded_layout[coord_char_idx + 1]] - 4))
	has_external_neighbor = None
	offset_external_flags = offset_coords + offset_dir_smaller_1
	if len(encoded_layout) > offset_external_flags:
		has_external_neighbor = []
		for tile_idx in range(tile_count):
			has_external_neighbor.append(encoded_layout[offset_external_flags + tile_idx] == '1')
	x_step_table = FAST_MOVE_X_STEPS[world_size]
	y_step_table = FAST_MOVE_Y_STEPS[world_size]
	step_distances = []
	step_paths = []
	for from_idx in range(tile_count):
		from_x, from_y = tile_coords[from_idx]
		dist_row = []
		path_row = []
		for to_idx in range(tile_count):
			to_x, to_y = tile_coords[to_idx]
			move_steps = x_step_table[to_x - from_x] + y_step_table[to_y - from_y]
			dist_row.append(len(move_steps))
			path_row.append(move_steps)
		step_distances.append(dist_row)
		step_paths.append(path_row)
	return (smaller_neighbor_1, smaller_neighbor_2, dir_to_smaller_1, dir_to_smaller_2, smaller_neighbor_count, larger_neighbor_1, larger_neighbor_2, dir_to_larger_1, dir_to_larger_2, larger_neighbor_count, step_distances, has_external_neighbor, step_paths)

def b3_d12(i, cl0):
	if i == 1:
		fjs = None
		if not cl0:
			fjs = (b3_mk_fj(6, '701233701233WWWWSWWWWWSW11111162348912359aNEENNNEEEEEE211222445464747584100011', 12),)
		wf = (3, 2, ())
		sx = 9
		sy = 0
	else:
		ws1 = (West, South)
		ws2 = (West, South, South)
		ws3 = (West, South, South, South)
		w2s = (West, West, South)
		w2s2 = (West, West, South, South)
		wn1 = (West, North)
		wn2 = (West, North, North)
		w2n = (West, West, North)
		w2n2 = (West, West, North, North)
		en1 = (East, North)
		en2 = (East, North, North)
		en3 = (East, North, North, North)
		e2n = (East, East, North)
		e2n2 = (East, East, North, North)
		es1 = (East, South)
		es2 = (East, South, South)
		e2s = (East, East, South)
		e2s2 = (East, East, South, South)
		if i == 0:
			fj0 = ((6, 2, 3, 4, 8), (1, 2, 3, 4, 8), (South, West, South, South, South), (West, West, South, South, South), (2, 1, 1, 1, 1), (5, 0, 1, 2, 3), (5, 0, 1, 2, 7), (East, East, East, North, North), (East, East, East, North, East), (1, 1, 1, 1, 2), ((0, 1, 2, 3, 4), (1, 0, 1, 2, 3), (2, 1, 0, 1, 2), (3, 2, 1, 0, 1), (4, 3, 2, 1, 0)), (True, False, False, False, True), (((), STEPS_WEST_1, STEPS_WEST_2, w2s, w2s2), (STEPS_EAST_1, (), STEPS_WEST_1, ws1, ws2), (STEPS_EAST_2, STEPS_EAST_1, (), STEPS_SOUTH_1, STEPS_SOUTH_2), (e2n, en1, STEPS_NORTH_1, (), STEPS_SOUTH_1), (e2n2, en2, STEPS_NORTH_2, STEPS_NORTH_1, ())))
			if cl0:
				fjs = (fj0,)
			else:
				fjs = (fj0, b3_mk_fj(6, '72358a123498SWWSSSWWWWWW211222601233601233EEEEENEEEEEN111111443424140413100011', 12))
			wf = (1, 11, (STEPS_NORTH_1,))
			sx = 7
			sy = 10
		elif i == 2:
			fjs = (((4, 12, 3, 5, 5, 6, 7, 14), (4, 3, 4, 5, 5, 6, 7, 14), (South, South, South, West, South, South, South, South), (South, West, West, West, South, South, South, South), (1, 2, 2, 1, 1, 1, 1, 1), (8, 10, 9, 2, 0, 4, 5, 6), (9, 11, 10, 1, 2, 3, 5, 13), (North, North, North, North, North, North, North, North), (East, East, East, East, East, East, North, East), (2, 2, 2, 2, 2, 2, 1, 2), ((0, 4, 2, 3, 1, 2, 3, 4), (4, 0, 2, 1, 3, 2, 3, 4), (2, 2, 0, 1, 1, 2, 3, 4), (3, 1, 1, 0, 2, 1, 2, 3), (1, 3, 1, 2, 0, 1, 2, 3), (2, 2, 2, 1, 1, 0, 1, 2), (3, 3, 3, 2, 2, 1, 0, 1), (4, 4, 4, 3, 3, 2, 1, 0)), (True, True, True, False, False, False, False, True), (((), e2s2, es1, es2, STEPS_SOUTH_1, STEPS_SOUTH_2, STEPS_SOUTH_3, STEPS_SOUTH_4), (w2n2, (), wn1, STEPS_WEST_1, w2n, STEPS_WEST_2, w2s, w2s2), (wn1, es1, (), STEPS_SOUTH_1, STEPS_WEST_1, ws1, ws2, ws3), (wn2, STEPS_EAST_1, STEPS_NORTH_1, (), wn1, STEPS_WEST_1, ws1, ws2), (STEPS_NORTH_1, e2s, STEPS_EAST_1, es1, (), STEPS_SOUTH_1, STEPS_SOUTH_2, STEPS_SOUTH_3), (STEPS_NORTH_2, STEPS_EAST_2, en1, STEPS_EAST_1, STEPS_NORTH_1, (), STEPS_SOUTH_1, STEPS_SOUTH_2), (STEPS_NORTH_3, e2n, en2, en1, STEPS_NORTH_2, STEPS_NORTH_1, (), STEPS_SOUTH_1), (STEPS_NORTH_4, e2n2, en3, en2, STEPS_NORTH_3, STEPS_NORTH_2, STEPS_NORTH_1, ()))),)
			wf = (1, 4, (STEPS_NORTH_4, e2n2))
			sx = 0
			sy = 1
		else:
			fjs = (((1, 2, 5, 11, 7, 6, 13, 14), (9, 2, 4, 12, 3, 7, 14, 11), (South, South, South, South, South, South, South, South), (West, South, West, West, West, West, West, West), (2, 1, 2, 2, 2, 2, 2, 2), (8, 0, 1, 10, 2, 2, 5, 4), (8, 0, 1, 4, 2, 2, 5, 5), (North, North, North, North, East, North, North, North), (North, North, North, East, East, North, North, East), (1, 1, 1, 2, 1, 1, 1, 2), ((0, 1, 2, 4, 3, 3, 4, 4), (1, 0, 1, 3, 2, 2, 3, 3), (2, 1, 0, 2, 1, 1, 2, 2), (4, 3, 2, 0, 1, 3, 4, 2), (3, 2, 1, 1, 0, 2, 3, 1), (3, 2, 1, 3, 2, 0, 1, 1), (4, 3, 2, 4, 3, 1, 0, 2), (4, 3, 2, 2, 1, 1, 2, 0)), (True, False, False, True, False, False, True, True), (((), STEPS_SOUTH_1, STEPS_SOUTH_2, w2s2, ws2, STEPS_SOUTH_3, STEPS_SOUTH_4, ws3), (STEPS_NORTH_1, (), STEPS_SOUTH_1, w2s, ws1, STEPS_SOUTH_2, STEPS_SOUTH_3, ws2), (STEPS_NORTH_2, STEPS_NORTH_1, (), STEPS_WEST_2, STEPS_WEST_1, STEPS_SOUTH_1, STEPS_SOUTH_2, ws1), (e2n2, e2n, STEPS_EAST_2, (), STEPS_EAST_1, e2s, e2s2, es1), (en2, en1, STEPS_EAST_1, STEPS_WEST_1, (), es1, es2, STEPS_SOUTH_1), (STEPS_NORTH_3, STEPS_NORTH_2, STEPS_NORTH_1, w2n, wn1, (), STEPS_SOUTH_1, STEPS_WEST_1), (STEPS_NORTH_4, STEPS_NORTH_3, STEPS_NORTH_2, w2n2, wn2, STEPS_NORTH_1, (), wn1), (en3, en2, en1, wn1, STEPS_NORTH_1, STEPS_EAST_1, es1, ()))),)
			wf = (8, 5, ())
			sx = 10
			sy = 3
	if cl0:
		return (None, None, None, fjs, sx, sy, wf, wf)
	ax, ay, acs, ms, jm = ((1, 1, 'SS,E,N,W,W,S,W,S,E,S,W,WN,N,W,W,W,WW,E,S,E,S,E,E,WS', '891011;981111ES;ba0111EENN;101110EENN', ((2, 11, 9, 5), (10, 11, 11, 6))), (7, 3, 'W,S,E,E,S,E,S,E,WW,W,W,WW,E,N,W,W,N,E,NN,ES,N,E,WN,W,W,N,E,WW,EN', '451111;541111ES;631111ES;721110ES;321111WWWW;411111ES', ((5, 0, 11, 6),)), (0, 1, 'N,EE,EN,W,N,WW,S,E,N,N,W,N,EN,E,N,WW,E,N,EN,EN,S,E,SS,EN,W,W', '491111;3a1111WN;181111WWSS;271111ES;361111ES', ((0, 5, 15, 8),)), (11, 1, 'WN,E,N,W,W,N,N,W,N,W,N,W,W,N,E,SS,ES,ES,EE,E,N,N,W,N,W,N,E,ES', 'a71111;671111WWWW;581111WN;761111EESS;851111ES', ((11, 6, 15, 8),)))[i]
	ac_l, mids = b3_dec(acs, ms)
	return ((ax, ay, ac_l), mids, jm, fjs, sx, sy, wf, wf)

def b3_dec(encoded_plant_moves, encoded_mid_stops):
	char_to_dir = DIR_CHAR_TO_DIRECTION
	hex_to_int = HEX_CHAR_TO_INT
	plant_move_groups = []
	current_moves = []
	for move_char in encoded_plant_moves:
		if move_char == ',':
			plant_move_groups.append(current_moves)
			current_moves = []
		else:
			current_moves.append(char_to_dir[move_char])
	plant_move_groups.append(current_moves)
	mid_sort_stops = []
	char_idx = 0
	mid_str_len = len(encoded_mid_stops)
	while char_idx < mid_str_len:
		stop_x = hex_to_int[encoded_mid_stops[char_idx]]
		stop_y = hex_to_int[encoded_mid_stops[char_idx + 1]]
		check_east = encoded_mid_stops[char_idx + 2] == '1'
		check_north = encoded_mid_stops[char_idx + 3] == '1'
		check_west = encoded_mid_stops[char_idx + 4] == '1'
		check_south = encoded_mid_stops[char_idx + 5] == '1'
		char_idx += 6
		moves_from_prev = []
		while char_idx < mid_str_len and encoded_mid_stops[char_idx] != ';':
			moves_from_prev.append(char_to_dir[encoded_mid_stops[char_idx]])
			char_idx += 1
		char_idx += 1
		mid_sort_stops.append((stop_x, stop_y, check_east, check_north, check_west, check_south, moves_from_prev))
	return (plant_move_groups, mid_sort_stops)

def b3_r0_16(drone_index):
	plant_start_x, plant_start_y, encoded_plant_moves, encoded_mid_stops, zone_header = ((14, 10, 'N,E,NN,N,N,WS,WS,W,S,E,E,WS', 'dc1111;cd1011WN;eb1111EESS;fe0111ENNN', None), (4, 1, 'E,WS,WW,W,W,EN,ENN,E,WS,E,E,WS', '321111;231101WN;411111EESS;101110WWWS;c11111WWWWWN', None), (1, 9, 'WS,E,E,WS,E,E,WS,E,E,WS,E,E,WS,E', '541111;451111WN;361111WN;271111WN;181111WN', None), (2, 11, 'E,WS,E,E,WS,E,E,WS,E,E,WS,E,E,WS', '671111;581111WN;491111WN;3a1111WN;2b1101WN', None), (11, 1, 'NE,W,W,NE,W,W,NE,W,W,NE,W,W,NE,W', '761111;851111ES;941111ES;a31111ES;b21111ES', None), (4, 13, 'E,WS,E,E,WS,E,E,WS,E,E,WS,E,E,WS', '891111;7a1111WN;6b1111WN;5c1111WN;4d1011WN', None), (13, 3, 'NE,WW,E,N,WW,E,N,WW,E,N,WW,E,N,W', '981111;a71111ES;b61111ES;c51111ES;d41111ES', None), (9, 13, 'WS,E,E,WS,E,E,WS,E,E,WS,E,E,WS,E', 'd80111;c91111WN;ba1111WN;ab1111WN;9c1111WN', None), (8, 13, 'W,EN,W,W,EN,NNN,W,EN,W,W,EN', '631111;721110ES;7e1111SSSS;8d1111ES', None), (0, 6, 'S,E,S,E,WW,S,S,S', '', (0, 1, 11, 6)), (10, 0, 'W,N,W,N,SS,W,W,W', '', (5, 0, 11, 6)), (0, 14, 'S,E,S,E,WW,S,S,S', '', (0, 9, 11, 6)), (14, 3, 'E,S,W,ES,S,W,W,WN,E,WS', 'e31111', (15, 2, 9, 5)), (1, 15, 'E,S,E,S,NN,E,E,E', '', (6, 15, 11, 6)), (15, 5, 'N,W,N,W,EE,N,N,N', '', (15, 10, 11, 6)), (9, 15, 'E,S,E,S,NN,E,E,E', '', (14, 15, 11, 6)))[drone_index]
	plant_move_groups, mid_sort_stops = b3_dec(encoded_plant_moves, encoded_mid_stops)
	return ((plant_start_x, plant_start_y, plant_move_groups), mid_sort_stops, zone_header)

def b3_wc_16(drone_index):
	hex_to_int = HEX_CHAR_TO_INT
	encoded_coords = ('dcfd', '3220', '183644', '3a58', '7694a2', '5c7a', '98b6c4', '9cbac8', '637e', '01042415', '50808291', '0c0a2c1d', 'c1e3e0f1', '2f3d5f', 'e7faf5', 'afefbd')[drone_index]
	weird_tiles = []
	char_idx = 0
	while char_idx < len(encoded_coords):
		weird_tiles.append((hex_to_int[encoded_coords[char_idx]], hex_to_int[encoded_coords[char_idx + 1]]))
		char_idx += 2
	return weird_tiles

def b3_fj16(zone_type):
	tile_count, encoded_layout = ((6, '701233701233SSSSWSSSSSWS11111112358a623498NNNNNNENNEEE211222444546475748'), (6, '701233701233WWWWSWWWWWSW11111162348912359aNEENNNEEEEEE211222445464747584'), (5, '1234862348SSWWWWSWWW211115012750123NNNENNNNEE111124443423222'), (6, '72358a123498SWWSSSWWWWWW211222601233601233EEEEENEEEEEN111111443424140413'), (6, '12348972359aSSSSSSWSSWWW211222601233601233NNNNNENNNNNE111111444342414031'))[zone_type]
	return b3_mk_fj(tile_count, encoded_layout, 16)

def b3_gtc(grow_seconds, latest_ready_time):
	ready_time = get_time() + grow_seconds
	if ready_time > latest_ready_time:
		return ready_time
	return latest_ready_time

def b3_gt1(water_level, latest_ready_time):
	ready_time = get_time() + 0.2631578947368421 / (0.2631578947368421 + water_level)
	if ready_time > latest_ready_time:
		return ready_time
	return latest_ready_time

def b3_gt(water_level, min_water_level, latest_ready_time):
	if water_level < min_water_level:
		min_water_level = water_level
	ready_time = get_time() + 0.2631578947368421 / (0.2631578947368421 + min_water_level)
	if ready_time > latest_ready_time:
		return ready_time
	return latest_ready_time

def b3_pk_gt(should_track_water, target_water, min_water_level, latest_ready_time):
	if should_track_water:
		water_level = get_water()
		if water_level < target_water:
			if num_items(ITEM_WATER):
				ur_guarded_use(ITEM_WATER)
				water_level = get_water()
		if water_level < min_water_level:
			min_water_level = water_level
		ready_time = get_time() + 0.2631578947368421 / (0.2631578947368421 + min_water_level)
	else:
		ready_time = get_time() + 1.0
	if ready_time > latest_ready_time:
		return ready_time
	return latest_ready_time

def b3_pk_wm(need_w, wm):
	if need_w:
		w = get_water()
		if w < wm:
			return w
	return wm

def b3_pk_mv(last, end_m, d1, d2):
	if not last or end_m == 2:
		move(d1)
	elif end_m == 1:
		move(d2)

def b3_pk(cnt, gt, can_wat, is_r0, d_hi, d_lo, d_bk):
	e_cac = ENTITY_CACTUS
	i_wat = ITEM_WATER
	end_m = 0
	d_hb = d_lo
	if cnt > 20:
		cnt -= 20
		end_m = 2
	elif cnt > 10:
		cnt -= 10
		end_m = 1
		if d_hi == East:
			d_hb = West
		else:
			d_hb = South
	pd = False
	wm = 0.0
	wt0 = 0.0
	if is_r0:
		if can_wat:
			wt0 = 0.14
	cm1 = cnt - 1
	cm2 = cnt - 2
	cm3 = cnt - 3
	for s in range(cnt):
		last = s == cm1
		need_w = is_r0 or cnt > 5 or s >= cm3
		wt = wt0
		if need_w:
			if can_wat:
				if last or (cnt <= 5 and s >= cm2):
					st = num_items(i_wat)
					if last:
						if st >= 15:
							wt = 0.55
						elif cnt == 2 and st >= 4:
							wt = 0.55
						elif st >= 3:
							wt = 0.25
					elif cnt == 2:
						if st >= 3:
							wt = 0.35
					elif st >= 20:
						wt = 0.28
		plant(e_cac)
		if need_w:
			w = get_water()
			if wt > 0.0:
				if w < wt:
					if num_items(i_wat) >= 1:
						use_item(i_wat)
						w = get_water()
			wm = w
		v = measure()
		if pd:
			if v <= 3:
				swap(d_lo)
				plant(e_cac)
				wm = b3_pk_wm(need_w, wm)
				swap(d_bk)
				plant(e_cac)
				wm = b3_pk_wm(need_w, wm)
				pd = False
				move(d_hi)
				plant(e_cac)
				gt = b3_pk_gt(need_w, wt, wm, gt)
				b3_pk_mv(last, end_m, d_lo, d_hb)
				continue
			else:
				swap(d_bk)
				plant(e_cac)
				wm = b3_pk_wm(need_w, wm)
				v = measure()
				pd = False
		if last:
			hi_t = 5
			lo_t = 9
		else:
			hi_t = 6
			lo_t = 3
		if v >= hi_t:
			swap(d_hi)
			plant(e_cac)
			wm = b3_pk_wm(need_w, wm)
			move(d_lo)
			plant(e_cac)
			gt = b3_pk_gt(need_w, wt, wm, gt)
			b3_pk_mv(last, end_m, d_hi, d_bk)
		elif v <= lo_t:
			swap(d_lo)
			plant(e_cac)
			wm = b3_pk_wm(need_w, wm)
			move(d_hi)
			plant(e_cac)
			gt = b3_pk_gt(need_w, wt, wm, gt)
			b3_pk_mv(last, end_m, d_lo, d_hb)
		else:
			move(d_lo)
			plant(e_cac)
			gt = b3_pk_gt(need_w, wt, wm, gt)
			move(d_hi)
			pd = True
	return gt

def b3_pk_f5(dir_toward_larger, dir_toward_smaller, step_back_dir):
	cactus_entity = ENTITY_CACTUS
	plant(cactus_entity)
	cactus_size = measure()
	has_pending_mid = False
	if cactus_size >= 6:
		swap(dir_toward_larger)
		plant(cactus_entity)
		move(dir_toward_smaller)
		plant(cactus_entity)
		move(dir_toward_larger)
	elif cactus_size <= 3:
		swap(dir_toward_smaller)
		plant(cactus_entity)
		move(dir_toward_larger)
		plant(cactus_entity)
		move(dir_toward_smaller)
	else:
		move(dir_toward_smaller)
		plant(cactus_entity)
		move(dir_toward_larger)
		has_pending_mid = True
	plant(cactus_entity)
	cactus_size = measure()
	already_placed_pair = False
	if has_pending_mid:
		if cactus_size <= 3:
			swap(dir_toward_smaller)
			plant(cactus_entity)
			swap(step_back_dir)
			plant(cactus_entity)
			swap(dir_toward_larger)
			plant(cactus_entity)
			already_placed_pair = True
		else:
			swap(step_back_dir)
			plant(cactus_entity)
			cactus_size = measure()
	if not already_placed_pair:
		if cactus_size >= 5:
			swap(dir_toward_larger)
			plant(cactus_entity)
			swap(dir_toward_smaller)
			plant(cactus_entity)
		else:
			swap(dir_toward_smaller)
			plant(cactus_entity)
			swap(dir_toward_larger)
			plant(cactus_entity)

def b3_f3_u2(t2, go_after, x0, y0):
	while get_time() < t2:
		continue
	c_pre = num_items(ITEM_CACTUS)
	ur_guarded_use(ITEM_WEIRD_SUBSTANCE, 2)
	if go_after:
		go_n(x0, y0, 16)
	return c_pre

def b3_pk_f3(r, rm1, gt, w0_r, wf_sh, rl, need_go, x0, y0):
	if r < rm1:
		go_after = need_go
		if need_go:
			if gt - get_time() >= 0.018:
				go_n(x0, y0, 16)
				go_after = False
		ws_now = num_items(ITEM_WEIRD_SUBSTANCE)
		t1 = gt + 0.015
		if ws_now < 102000:
			if get_time() > t1:
				dw = w0_r - ws_now
				if dw >= 28:
					return b3_f3_u2(gt + 0.048, go_after, x0, y0)
				if ws_now < 95000:
					if dw >= 27:
						return b3_f3_u2(gt + 0.048, go_after, x0, y0)
					if dw >= 25:
						if ws_now < 85000:
							if ws_now < 2500 * r + 12000:
								return b3_f3_u2(gt + 0.048, go_after, x0, y0)
			if ws_now < 95000:
				if rl < 2:
					if r < 9:
						if not wf_sh:
							return b3_f3_u2(gt + 0.048, go_after, x0, y0)
					elif r >= 34:
						if ws_now < 73000:
							return b3_f3_u2(gt + 0.048, go_after, x0, y0)
				elif r >= 37:
					if ws_now < 73000:
						return b3_f3_u2(gt + 0.048, go_after, x0, y0)
		while get_time() < t1:
			continue
		ur_guarded_use(ITEM_WEIRD_SUBSTANCE)
		t2 = gt + 0.048
		while get_time() < t2:
			continue
		c_pre = num_items(ITEM_CACTUS)
		ur_guarded_use(ITEM_WEIRD_SUBSTANCE)
		if go_after:
			go_n(x0, y0, 16)
		return c_pre
	t3 = gt + 0.062
	while get_time() < t3:
		continue
	return 0

def b3_f2w(target_water):
	water_level = get_water()
	if water_level < target_water:
		return b3_wt(water_level)
	return water_level

def b3_pk_f2(latest_ready_time, dir_toward_larger, dir_toward_smaller, step_back_dir, reverse_larger_dir):
	has_pending_mid = False
	target_water = 0.0
	if num_items(ITEM_WATER) >= 3:
		target_water = 0.25
	plant(ENTITY_CACTUS)
	min_water_level = b3_f2w(target_water)
	cactus_size = measure()
	if cactus_size >= 6:
		swap(dir_toward_larger)
		plant(ENTITY_CACTUS)
		move(dir_toward_smaller)
		plant(ENTITY_CACTUS)
		exit_move_dir = dir_toward_larger
	elif cactus_size <= 3:
		swap(dir_toward_smaller)
		plant(ENTITY_CACTUS)
		move(dir_toward_larger)
		plant(ENTITY_CACTUS)
		exit_move_dir = dir_toward_smaller
	else:
		move(dir_toward_smaller)
		plant(ENTITY_CACTUS)
		exit_move_dir = dir_toward_larger
		has_pending_mid = True
	latest_ready_time = b3_gt(b3_f2w(target_water), min_water_level, latest_ready_time)
	move(exit_move_dir)
	target_water = 0.0
	water_stock = num_items(ITEM_WATER)
	if water_stock >= 4:
		target_water = 0.44
	elif water_stock >= 3:
		target_water = 0.25
	plant(ENTITY_CACTUS)
	min_water_level = b3_f2w(target_water)
	cactus_size = measure()
	if has_pending_mid:
		if cactus_size <= 3:
			swap(dir_toward_smaller)
			plant(ENTITY_CACTUS)
			swap(step_back_dir)
			plant(ENTITY_CACTUS)
			move(dir_toward_larger)
			plant(ENTITY_CACTUS)
			latest_ready_time = b3_gt(b3_f2w(target_water), min_water_level, latest_ready_time)
			move(reverse_larger_dir)
			return latest_ready_time
		swap(step_back_dir)
		plant(ENTITY_CACTUS)
		cactus_size = measure()
	if cactus_size >= 5:
		swap(dir_toward_larger)
		plant(ENTITY_CACTUS)
		move(dir_toward_smaller)
		plant(ENTITY_CACTUS)
		exit_move_dir = step_back_dir
	else:
		swap(dir_toward_smaller)
		plant(ENTITY_CACTUS)
		move(dir_toward_larger)
		plant(ENTITY_CACTUS)
		exit_move_dir = reverse_larger_dir
	latest_ready_time = b3_gt(b3_f2w(target_water), min_water_level, latest_ready_time)
	move(exit_move_dir)
	return latest_ready_time

def b3_fix_mid(check_east, check_north, check_west, check_south):
	while True:
		center_size = measure()
		if center_size == None:
			plant(ENTITY_CACTUS)
			center_size = measure()
		while center_size == None or center_size > 9:
			center_size = measure()
		west_size = center_size
		if check_west:
			west_size = measure(West)
			while west_size == None or west_size > 9:
				west_size = measure(West)
		south_size = center_size
		if check_south:
			south_size = measure(South)
			while south_size == None or south_size > 9:
				south_size = measure(South)
		if west_size > south_size:
			if west_size > center_size:
				swap(West)
				continue
		elif south_size > center_size:
			swap(South)
			continue
		east_size = center_size
		if check_east:
			east_size = measure(East)
			while east_size == None or east_size > 9:
				east_size = measure(East)
		north_size = center_size
		if check_north:
			north_size = measure(North)
			while north_size == None or north_size > 9:
				north_size = measure(North)
		if east_size < north_size:
			if east_size < center_size:
				swap(East)
				continue
		elif north_size < center_size:
			swap(North)
			continue
		break

def b3_srt(center_size, west_size, south_size, east_size, north_size):
	if west_size > south_size:
		if west_size > center_size:
			swap(West)
			swap_temp = center_size
			center_size = west_size
			west_size = swap_temp
	elif south_size > center_size:
		swap(South)
		swap_temp = center_size
		center_size = south_size
		south_size = swap_temp
	if east_size < north_size:
		if east_size < center_size:
			swap(East)
			swap_temp = center_size
			center_size = east_size
			east_size = swap_temp
			if west_size > south_size:
				if west_size > center_size:
					swap(West)
					swap_temp = center_size
					center_size = west_size
					west_size = swap_temp
					if north_size < center_size:
						swap(North)
						swap_temp = center_size
						center_size = north_size
						north_size = swap_temp
						if south_size > center_size:
							swap(South)
							swap_temp = center_size
							center_size = south_size
							south_size = swap_temp
			elif south_size > center_size:
				swap(South)
				swap_temp = center_size
				center_size = south_size
				south_size = swap_temp
				if north_size < center_size:
					swap(North)
					swap_temp = center_size
					center_size = north_size
					north_size = swap_temp
					if west_size > center_size:
						swap(West)
						swap_temp = center_size
						center_size = west_size
						west_size = swap_temp
	elif north_size < center_size:
		swap(North)
		swap_temp = center_size
		center_size = north_size
		north_size = swap_temp
		if west_size > south_size:
			if west_size > center_size:
				swap(West)
				swap_temp = center_size
				center_size = west_size
				west_size = swap_temp
				if east_size < center_size:
					swap(East)
					swap_temp = center_size
					center_size = east_size
					east_size = swap_temp
					if south_size > center_size:
						swap(South)
						swap_temp = center_size
						center_size = south_size
						south_size = swap_temp
		elif south_size > center_size:
			swap(South)
			swap_temp = center_size
			center_size = south_size
			south_size = swap_temp
			if east_size < center_size:
				swap(East)
				swap_temp = center_size
				center_size = east_size
				east_size = swap_temp
				if west_size > center_size:
					swap(West)
					swap_temp = center_size
					center_size = west_size
					west_size = swap_temp
	return (center_size, west_size, south_size, east_size, north_size)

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
	b3_srt(center_size, west_size, south_size, east_size, north_size)

def b3_fm3():
	while True:
		center_size = measure()
		west_size = measure(West)
		while west_size == None:
			west_size = measure(West)
		south_size = measure(South)
		while south_size == None:
			south_size = measure(South)
		if west_size > south_size:
			if west_size > center_size:
				swap(West)
				continue
		elif south_size > center_size:
			swap(South)
			continue
		east_size = measure(East)
		while east_size == None:
			east_size = measure(East)
		north_size = measure(North)
		while north_size == None:
			north_size = measure(North)
		if east_size < north_size:
			if east_size < center_size:
				swap(East)
				continue
		elif north_size < center_size:
			swap(North)
			continue
		break

def b3_fm_nw():
	while True:
		center_size = measure()
		south_size = measure(South)
		while south_size == None:
			south_size = measure(South)
		if south_size > center_size:
			swap(South)
			continue
		east_size = measure(East)
		while east_size == None:
			east_size = measure(East)
		north_size = measure(North)
		while north_size == None:
			north_size = measure(North)
		if east_size < north_size:
			if east_size < center_size:
				swap(East)
				continue
		elif north_size < center_size:
			swap(North)
			continue
		break

def b3_fm_nn():
	while True:
		center_size = measure()
		west_size = measure(West)
		while west_size == None:
			west_size = measure(West)
		south_size = measure(South)
		while south_size == None:
			south_size = measure(South)
		if west_size > south_size:
			if west_size > center_size:
				swap(West)
				continue
		elif south_size > center_size:
			swap(South)
			continue
		east_size = measure(East)
		while east_size == None:
			east_size = measure(East)
		if east_size < center_size:
			swap(East)
			continue
		break

def b3_fm_ne():
	while True:
		center_size = measure()
		west_size = measure(West)
		while west_size == None:
			west_size = measure(West)
		south_size = measure(South)
		while south_size == None:
			south_size = measure(South)
		if west_size > south_size:
			if west_size > center_size:
				swap(West)
				continue
		elif south_size > center_size:
			swap(South)
			continue
		north_size = measure(North)
		while north_size == None:
			north_size = measure(North)
		if north_size < center_size:
			swap(North)
			continue
		break

def b3_fm_ns():
	while True:
		center_size = measure()
		west_size = measure(West)
		while west_size == None:
			west_size = measure(West)
		if west_size > center_size:
			swap(West)
			continue
		east_size = measure(East)
		while east_size == None:
			east_size = measure(East)
		north_size = measure(North)
		while north_size == None:
			north_size = measure(North)
		if east_size < north_size:
			if east_size < center_size:
				swap(East)
				continue
		elif north_size < center_size:
			swap(North)
			continue
		break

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
	return (c, l, u1, u2)

def b3_1l2u_lo(dl, du1, du2, c, l, u1, u2):
	if l < c:
		swap(dl)
		t = c
		c = l
		l = t
	if u1 >= u2:
		if u1 > c:
			swap(du1)
			t = c
			c = u1
			u1 = t
			if l < c:
				swap(dl)
				t = c
				c = l
				l = t
				if u2 > c:
					swap(du2)
					t = c
					c = u2
					u2 = t
	elif u2 > c:
		swap(du2)
		t = c
		c = u2
		u2 = t
		if l < c:
			swap(dl)
			t = c
			c = l
			l = t
			if u1 > c:
				swap(du1)
				t = c
				c = u1
				u1 = t
	return (c, l, u1, u2)

def b3_jcr_j5(d_hi, d_in, va, vb, vc, vd, ve, vf, zdx, mv0):
	if ve < vf:
		b3_mv2(d_hi)
		return 2
	if not (vb >= ve <= vd):
		b3_mv3(d_hi)
		return 0
	if not (vc >= vd <= zdx):
		b3_mv3(d_hi)
		move(d_in)
		return 3
	if not (va >= vb <= vc):
		b3_mv4(d_hi)
		return 4
	if mv0:
		return 5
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

def b3_jc_rep(d_hi, d_lo, d_in, d_out, mv0, va, vb, vc, vd, ve, vf, vg, vh, zdx, v6, v7, neg):
	if not (vh <= vg <= vf):
		move(d_hi)
		cur = 1
	else:
		cur = b3_jcr_j5(d_hi, d_in, va, vb, vc, vd, ve, vf, zdx, mv0)
		if cur < 0:
			return
	while True:
		if cur <= 1:
			if cur:
				if vh > vg:
					swap(d_lo)
					tmp = vg
					vg = vh
					vh = tmp
				if vf < vg:
					swap(d_hi)
					tmp = vg
					vg = vf
					vf = tmp
					if vh > vg:
						swap(d_lo)
						tmp = vg
						vg = vh
						vh = tmp
				if v7 > vh:
					move(d_lo)
					cur = 5
				elif ve < vf:
					move(d_hi)
					cur = 2
				elif not (vb >= ve <= vd):
					b3_mv2(d_hi)
					cur = 0
				elif not (vc >= vd <= zdx):
					b3_mv2(d_hi)
					move(d_in)
					cur = 3
				elif not (va >= vb <= vc):
					b3_mv3(d_hi)
					cur = 4
				elif mv0:
					move(d_lo)
					cur = 5
				else:
					return
			else:
				ve, vf, vb, vd = b3_1l2u_hi(d_lo, d_hi, d_in, ve, vf, vb, vd)
				if vg > vf:
					move(d_lo)
					cur = 2
				elif not (vc >= vd <= zdx):
					move(d_in)
					cur = 3
				elif not (va >= vb <= vc):
					move(d_hi)
					cur = 4
				elif vh > vg:
					b3_mv2(d_lo)
					cur = 1
				elif mv0:
					b3_mv3(d_lo)
					cur = 5
				else:
					return
		elif cur <= 3:
			if cur == 2:
				if vg > vf:
					swap(d_lo)
					tmp = vf
					vf = vg
					vg = tmp
				if ve < vf:
					swap(d_hi)
					tmp = vf
					vf = ve
					ve = tmp
					if vg > vf:
						swap(d_lo)
						tmp = vf
						vf = vg
						vg = tmp
				if vh > vg:
					move(d_lo)
					cur = 1
				elif not (vb >= ve <= vd):
					move(d_hi)
					cur = 0
				elif not (vc >= vd <= zdx):
					move(d_hi)
					move(d_in)
					cur = 3
				elif not (va >= vb <= vc):
					b3_mv2(d_hi)
					cur = 4
				elif mv0:
					b3_mv2(d_lo)
					cur = 5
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
						tmp = vd
						vd = zdx
						zdx = tmp
						continue
					break
				if not (vf <= ve <= vb):
					move(d_out)
					cur = 0
				elif vg > vf:
					move(d_out)
					move(d_lo)
					cur = 2
				elif not (va >= vb <= vc):
					move(d_out)
					move(d_hi)
					cur = 4
				elif vh > vg:
					move(d_out)
					b3_mv2(d_lo)
					cur = 1
				elif mv0:
					move(d_out)
					b3_mv3(d_lo)
					cur = 5
				else:
					return
		else:
			if cur == 4:
				vb, ve, va, vc = b3_1l2u_hi(d_lo, d_hi, d_in, vb, ve, va, vc)
				if not (vf <= ve <= vd):
					move(d_lo)
					cur = 0
				elif vg > vf:
					b3_mv2(d_lo)
					cur = 2
				elif not (vc >= vd <= zdx):
					move(d_lo)
					move(d_in)
					cur = 3
				elif vh > vg:
					b3_mv3(d_lo)
					cur = 1
				elif mv0:
					b3_mv4(d_lo)
					cur = 5
				else:
					return
			else:
				mv0 = False
				v7 = measure(d_lo)
				while v7 == None:
					v7 = measure(d_lo)
				v6 = measure(d_in)
				while v6 == None:
					v6 = measure(d_in)
				if neg:
					v7 = -v7
					v6 = -v6
				while True:
					if v7 > vh:
						swap(d_lo)
						vh = v7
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
						vh = v6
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
					cur = b3_jcr_j5(d_hi, d_in, va, vb, vc, vd, ve, vf, zdx, False)
					if cur < 0:
						return

def b3_jw1(can_water, latest_ready_time):
	water_level = get_water()
	if water_level < 0.12:
		if can_water:
			if num_items(ITEM_WATER) >= 14:
				ur_guarded_use(ITEM_WATER, 2)
				water_level = get_water()
	ready_time = get_time() + 0.2631578947368421 / (0.2631578947368421 + water_level)
	if ready_time > latest_ready_time:
		return ready_time
	return latest_ready_time

def b3_jw2(can_water, latest_ready_time):
	water_level = get_water()
	if water_level < 0.20:
		if can_water:
			if num_items(ITEM_WATER) >= 14:
				ur_guarded_use(ITEM_WATER, 2)
				water_level = get_water()
	if water_level > 0.30:
		ready_time = get_time() + 0.4672897196261682
	else:
		ready_time = get_time() + 0.2631578947368421 / (0.2631578947368421 + water_level)
	if ready_time > latest_ready_time:
		return ready_time
	return latest_ready_time

def b3_jw3(can_water, latest_ready_time):
	water_level = get_water()
	if water_level < 0.28:
		if can_water:
			if num_items(ITEM_WATER) >= 14:
				ur_guarded_use(ITEM_WATER, 2)
				water_level = get_water()
			elif water_level < 0.22:
				if num_items(ITEM_WATER) >= 3:
					ur_guarded_use(ITEM_WATER)
					water_level = get_water()
	if water_level > 0.22:
		ready_time = get_time() + 0.5446623093681917
	else:
		ready_time = get_time() + 0.2631578947368421 / (0.2631578947368421 + water_level)
	if ready_time > latest_ready_time:
		return ready_time
	return latest_ready_time

def b3_jc_fast_hi(d_hi, d_lo, d_in, d_out, gt, can_wat):
	f_done = False
	g_done = False
	plant(ENTITY_CACTUS)
	v1 = measure()
	if v1 <= 4:
		ve = v1
		swap(d_out)
		plant(ENTITY_CACTUS)
		v1 = measure()
		if v1 >= 5:
			zdx = v1
			swap(d_in)
			plant(ENTITY_CACTUS)
			vc = measure()
			swap(d_hi)
		else:
			vc = v1
			swap(d_hi)
			plant(ENTITY_CACTUS)
			zdx = measure()
			swap(d_in)
	else:
		zdx = v1
		swap(d_in)
		plant(ENTITY_CACTUS)
		v1 = measure()
		if v1 <= 4:
			ve = v1
			swap(d_out)
			plant(ENTITY_CACTUS)
			vc = measure()
			swap(d_hi)
		else:
			vc = v1
			swap(d_hi)
			plant(ENTITY_CACTUS)
			ve = measure()
			swap(d_out)
	t = get_time() + 1.0
	if t > gt:
		gt = t
	plant(ENTITY_CACTUS)
	vd = measure()
	vd, ve, vc, zdx = b3_1l2u_hi(d_out, d_hi, d_in, vd, ve, vc, zdx)
	move(d_out)
	if ve <= 3:
		vf = ve
		swap(d_lo)
		f_done = True
		plant(ENTITY_CACTUS)
		ve = measure()
	move(d_hi)
	plant(ENTITY_CACTUS)
	va = measure()
	swap(d_hi)
	plant(ENTITY_CACTUS)
	vb = measure()
	vb, ve, va, vc = b3_1l2u_hi(d_lo, d_hi, d_in, vb, ve, va, vc)
	move(d_lo)
	if f_done:
		ve, vf, vb, vd = b3_1l2u_hi(d_lo, d_hi, d_in, ve, vf, vb, vd)
	move(d_lo)
	if not f_done:
		plant(ENTITY_CACTUS)
		v1 = measure()
		if v1 <= 2:
			vg = v1
			swap(d_lo)
			g_done = True
			plant(ENTITY_CACTUS)
			vf = measure()
		else:
			vf = v1
	elif vf <= 2:
		vg = vf
		swap(d_lo)
		g_done = True
		plant(ENTITY_CACTUS)
		vf = measure()
	gt = b3_jw1(can_wat, gt)
	if vf > ve:
		swap(d_hi)
		tmp = ve
		ve = vf
		vf = tmp
	move(d_lo)
	if not g_done:
		plant(ENTITY_CACTUS)
		vg = measure()
	gt = b3_jw2(can_wat, gt)
	if vg > vf:
		swap(d_hi)
		tmp = vf
		vf = vg
		vg = tmp
	move(d_lo)
	plant(ENTITY_CACTUS)
	vh = measure()
	gt = b3_jw3(can_wat, gt)
	v7 = measure(d_lo)
	v6 = measure(d_in)
	mv0 = True
	if v7 != None:
		if v6 != None:
			mv0 = False
			while True:
				if v7 > vh:
					swap(d_lo)
					vh = v7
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
					vh = v6
				else:
					break
				v7 = measure(d_lo)
				v6 = measure(d_in)
	if mv0:
		v7 = -1
		v6 = 10
	b3_jc_rep(d_hi, d_lo, d_in, d_out, mv0, va, vb, vc, vd, ve, vf, vg, vh, zdx, v6, v7, False)
	return gt

def b3_jc_fast_lo(d_hi, d_lo, d_in, d_out, gt, can_wat):
	f_done = False
	g_done = False
	plant(ENTITY_CACTUS)
	v1 = measure()
	if v1 >= 5:
		ve = v1
		swap(d_out)
		plant(ENTITY_CACTUS)
		v1 = measure()
		if v1 <= 4:
			zdx = v1
			swap(d_in)
			plant(ENTITY_CACTUS)
			vc = measure()
			swap(d_lo)
		else:
			vc = v1
			swap(d_lo)
			plant(ENTITY_CACTUS)
			zdx = measure()
			swap(d_in)
	else:
		zdx = v1
		swap(d_in)
		plant(ENTITY_CACTUS)
		v1 = measure()
		if v1 >= 5:
			ve = v1
			swap(d_out)
			plant(ENTITY_CACTUS)
			vc = measure()
			swap(d_lo)
		else:
			vc = v1
			swap(d_lo)
			plant(ENTITY_CACTUS)
			ve = measure()
			swap(d_out)
	t = get_time() + 1.0
	if t > gt:
		gt = t
	plant(ENTITY_CACTUS)
	vd = measure()
	vd, ve, vc, zdx = b3_1l2u_lo(d_out, d_lo, d_in, vd, ve, vc, zdx)
	move(d_out)
	if ve >= 6:
		vf = ve
		swap(d_hi)
		f_done = True
		plant(ENTITY_CACTUS)
		ve = measure()
	move(d_lo)
	plant(ENTITY_CACTUS)
	va = measure()
	swap(d_lo)
	plant(ENTITY_CACTUS)
	vb = measure()
	vb, ve, va, vc = b3_1l2u_lo(d_hi, d_lo, d_in, vb, ve, va, vc)
	move(d_hi)
	if f_done:
		ve, vf, vb, vd = b3_1l2u_lo(d_hi, d_lo, d_in, ve, vf, vb, vd)
	move(d_hi)
	if not f_done:
		plant(ENTITY_CACTUS)
		v1 = measure()
		if v1 >= 7:
			vg = v1
			swap(d_hi)
			g_done = True
			plant(ENTITY_CACTUS)
			vf = measure()
		else:
			vf = v1
	elif vf >= 7:
		vg = vf
		swap(d_hi)
		g_done = True
		plant(ENTITY_CACTUS)
		vf = measure()
	gt = b3_jw1(can_wat, gt)
	if vf < ve:
		swap(d_lo)
		tmp = ve
		ve = vf
		vf = tmp
	move(d_hi)
	if not g_done:
		plant(ENTITY_CACTUS)
		vg = measure()
	gt = b3_jw2(can_wat, gt)
	if vg < vf:
		swap(d_lo)
		tmp = vf
		vf = vg
		vg = tmp
	move(d_hi)
	plant(ENTITY_CACTUS)
	vh = measure()
	gt = b3_jw3(can_wat, gt)
	v7 = measure(d_in)
	v6 = measure(d_hi)
	mv0 = True
	if v7 != None:
		if v6 != None:
			mv0 = False
			while True:
				if v7 >= vg:
					if v7 > vh:
						swap(d_in)
						vh = v7
					elif v6 < vh:
						swap(d_hi)
						vh = v6
					else:
						break
				elif vg > vh:
					swap(d_lo)
					tmp = vh
					vh = vg
					vg = tmp
				elif v6 < vh:
					swap(d_hi)
					vh = v6
				else:
					break
				v7 = measure(d_in)
				v6 = measure(d_hi)
	if mv0:
		v7 = -1
		v6 = 10
	b3_jc_rep(d_lo, d_hi, d_in, d_out, mv0, -va, -vb, -vc, -vd, -ve, -vf, -vg, -vh, -zdx, -v7, -v6, True)
	return gt

def b3_cj_sort_fj(zone_header, sort_zone_data, world_size):
	start_x, start_y, total_tracked_tiles, sortable_count = zone_header
	smaller_neighbor_1, smaller_neighbor_2, dir_to_smaller_1, dir_to_smaller_2, smaller_neighbor_count, larger_neighbor_1, larger_neighbor_2, dir_to_larger_1, dir_to_larger_2, larger_neighbor_count, step_distances, unused_external_flags, step_paths = sort_zone_data
	cactus_sizes = []
	needs_recheck = []
	for init_idx in range(total_tracked_tiles):
		cactus_sizes.append(-1)
	for init_idx in range(sortable_count):
		needs_recheck.append(False)
	go_n(start_x, start_y, world_size)
	b3_cj_fix_r0(0, smaller_neighbor_1, smaller_neighbor_2, dir_to_smaller_1, dir_to_smaller_2, smaller_neighbor_count, larger_neighbor_1, larger_neighbor_2, dir_to_larger_1, dir_to_larger_2, larger_neighbor_count, sortable_count, cactus_sizes, needs_recheck)
	current_idx = 0
	for tile_idx in range(1, sortable_count):
		for move_dir in step_paths[current_idx][tile_idx]:
			move(move_dir)
		current_idx = tile_idx
		b3_cj_fix_r0(tile_idx, smaller_neighbor_1, smaller_neighbor_2, dir_to_smaller_1, dir_to_smaller_2, smaller_neighbor_count, larger_neighbor_1, larger_neighbor_2, dir_to_larger_1, dir_to_larger_2, larger_neighbor_count, sortable_count, cactus_sizes, needs_recheck)
	while True:
		next_tile_idx = -1
		best_distance = 999
		distances_from_cur = step_distances[current_idx]
		for tile_idx in range(sortable_count):
			if needs_recheck[tile_idx]:
				candidate_distance = distances_from_cur[tile_idx]
				if candidate_distance < best_distance:
					center_size = cactus_sizes[tile_idx]
					if cactus_sizes[smaller_neighbor_1[tile_idx]] > center_size:
						best_distance = candidate_distance
						next_tile_idx = tile_idx
					elif cactus_sizes[smaller_neighbor_2[tile_idx]] > center_size:
						best_distance = candidate_distance
						next_tile_idx = tile_idx
					elif cactus_sizes[larger_neighbor_1[tile_idx]] < center_size:
						best_distance = candidate_distance
						next_tile_idx = tile_idx
					elif cactus_sizes[larger_neighbor_2[tile_idx]] < center_size:
						best_distance = candidate_distance
						next_tile_idx = tile_idx
					else:
						needs_recheck[tile_idx] = False
		if next_tile_idx < 0:
			break
		needs_recheck[next_tile_idx] = False
		for move_dir in step_paths[current_idx][next_tile_idx]:
			move(move_dir)
		current_idx = next_tile_idx
		b3_cj_fix_r0(next_tile_idx, smaller_neighbor_1, smaller_neighbor_2, dir_to_smaller_1, dir_to_smaller_2, smaller_neighbor_count, larger_neighbor_1, larger_neighbor_2, dir_to_larger_1, dir_to_larger_2, larger_neighbor_count, sortable_count, cactus_sizes, needs_recheck)

def b3_wg0(latest_ready_time):
	ready_time = get_time() + 0.2564102564102564 / (0.2564102564102564 + get_water())
	if ready_time > latest_ready_time:
		return ready_time
	return latest_ready_time

def b3_wgw(latest_ready_time, water_threshold):
	water_level = get_water()
	if water_level < water_threshold:
		if num_items(ITEM_WATER) >= 4:
			ur_guarded_use(ITEM_WATER)
			water_level = get_water()
	ready_time = get_time() + 0.2564102564102564 / (0.2564102564102564 + water_level)
	if ready_time > latest_ready_time:
		return ready_time
	return latest_ready_time

def b3_s3_12(center_size, south_size, west_size, north_size):
	if south_size > west_size:
		if south_size > center_size:
			swap(South)
			swap_temp = center_size
			center_size = south_size
			south_size = swap_temp
	elif west_size > center_size:
		swap(West)
		swap_temp = center_size
		center_size = west_size
		west_size = swap_temp
	if north_size < center_size:
		swap(North)
		swap_temp = center_size
		center_size = north_size
		north_size = swap_temp
		if south_size > west_size:
			if south_size > center_size:
				swap(South)
				swap_temp = center_size
				center_size = south_size
				south_size = swap_temp
		elif west_size > center_size:
			swap(West)
			swap_temp = center_size
			center_size = west_size
			west_size = swap_temp
	return (center_size, south_size, west_size, north_size)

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

def b3_run_mids(mids, n):
	m0 = mids[0]
	go_n(m0[0], m0[1], n)
	b3_fix_mid(m0[2], m0[3], m0[4], m0[5])
	for km in range(1, len(mids)):
		m = mids[km]
		for md in m[6]:
			move(md)
		b3_fix_mid(m[2], m[3], m[4], m[5])

def b3_do_wc16(i, n):
	for cx, cy in b3_wc_16(i):
		go_n(cx, cy, n)
		if num_items(ITEM_WEIRD_SUBSTANCE) >= 1:
			if get_entity_type() == ENTITY_CACTUS:
				ur_guarded_use(ITEM_WEIRD_SUBSTANCE)

def b3_w75(da, db):
	move(da)
	wx = get_water()
	if wx < 0.75:
		ur_guarded_use(ITEM_WATER, (0.75 - wx) // 0.25 + 1)
	move(db)

def b3_w14(x0, y0, n):
	go_n(x0, y0, n)
	move(West)
	ws_d14 = get_water()
	if ws_d14 < 0.85:
		if num_items(ITEM_WATER) >= 4:
			nw = (0.85 - ws_d14) // 0.25 + 1
			if nw > 3:
				nw = 3
			ur_guarded_use(ITEM_WATER, nw)

def b3_r4_mid(is_i0):
	if is_i0:
		b3_fm_ne()
		b3_mv3(West)
		move(South)
	else:
		b3_fm_ns()
		move(East)
		b3_mv3(North)

def b3_r4_end(is_i0):
	move(West)
	move(North)
	if is_i0:
		b3_fm_nn()
	else:
		b3_fm_nw()
	b3_mv2(East)
	b3_mv2(South)
	b3_fm3()

def b3_r5_tail():
	b3_fm3()
	move(East)
	move(South)
	b3_fm_ns()
	b3_mv4(South)
	b3_fm3()
	move(East)
	move(South)
	b3_fm3()

def b3_pl_cac():
	current_crop = get_entity_type()
	if current_crop != ENTITY_CACTUS:
		if get_ground_type() != GROUND_SOIL:
			till()
		elif current_crop != None:
			till()
			till()
		plant(ENTITY_CACTUS)

def b3_12_sw(smaller_side_size, larger_side_size, swap_dir):
	if smaller_side_size > larger_side_size:
		swap(swap_dir)
		return (larger_side_size, smaller_side_size)
	return (smaller_side_size, larger_side_size)

def b3_12_mn(center_size, neighbor_a_size, neighbor_b_size, neighbor_a_dir, neighbor_b_dir):
	if neighbor_a_size < neighbor_b_size:
		if neighbor_a_size < center_size:
			swap(neighbor_a_dir)
			return (neighbor_a_size, center_size, neighbor_b_size)
	elif neighbor_b_size < center_size:
		swap(neighbor_b_dir)
		return (neighbor_b_size, neighbor_a_size, center_size)
	return (center_size, neighbor_a_size, neighbor_b_size)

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
		elif not slot_b_filled and (fits_slot_b or (slot_a_filled and slot_c_filled)):
			swap(dir_slot_b)
			slot_b_filled = True
		elif not slot_c_filled:
			swap(dir_slot_c)
			slot_c_filled = True
		else:
			swap(dir_slot_a)
			slot_a_filled = True
	plant(ENTITY_CACTUS)

def b3_12_g0(d_mv, prev, d_sw, gt):
	move(d_mv)
	plant(ENTITY_CACTUS)
	gt = b3_wg0(gt)
	v = measure()
	prev, v = b3_12_sw(prev, v, d_sw)
	return (prev, v, gt)

def b3_12_gw(d_mv, prev, d_sw, thr, gt):
	move(d_mv)
	plant(ENTITY_CACTUS)
	gt = b3_wgw(gt, thr)
	v = measure()
	prev, v = b3_12_sw(prev, v, d_sw)
	return (prev, v, gt)

def b3_12_pf2(dh, dl):
	b3_p2_12(dh, dl)
	plant(ENTITY_CACTUS)
	b3_fm2()

def b3_12_pf3(dh, dl):
	b3_p2_12(dh, dl)
	plant(ENTITY_CACTUS)
	b3_fm3()

def b3_job12(i, d, a):
	n = 12
	if len(a) == 4:
		wmodes, cl0, buy_m2, pre12 = a
		ac, mids, jmeta, fjs, sx, sy, wf, wp = pre12
	else:
		wmodes, cl0, buy_m2 = a
		ac, mids, jmeta, fjs, sx, sy, wf, wp = b3_d12(i, cl0)
	ks0 = None
	if fjs:
		f0 = fjs[0]
		f0_0, f0_1, f0_2, f0_3, f0_4, f0_5, f0_6, f0_7, f0_8, f0_9 = f0[0], f0[1], f0[2], f0[3], f0[4], f0[5], f0[6], f0[7], f0[8], f0[9]
		ks0 = []
		for k in range(len(f0_0)):
			ks0.append((k, f0_0[k], f0_1[k], f0_5[k], f0_6[k]))
	R = len(wmodes)
	e_cac = ENTITY_CACTUS
	i_wat = ITEM_WATER
	i_ws = ITEM_WEIRD_SUBSTANCE
	i_cac = ITEM_CACTUS
	w0 = num_items(i_ws)
	x0, y0 = ((1, 0), (3, 2), (3, 10), (8, 5))[i]
	c_pre = 0
	rm1 = R - 1
	for r in range(R):
		if r > 0:
			if i != 0:
				while num_items(i_cac) == c_pre:
					continue
		wm = wmodes[r]
		gt = 0.0
		if cl0 or r > 0:
			if i == 0:
				if r == 0:
					go_n(1, 0, n)
				b3_12_c3(West, East, North, False)
				b3_fm_ns()
				b3_mv2(West)
				b3_mv2(South)
				b3_12_c3(North, West, South, True)
				b3_fm_ne()
				b3_mv3(West)
				move(South)
				b3_p2_12(East, South)
				plant(e_cac)
				move(West)
				move(North)
				gt = b3_jc_fast_lo(East, West, South, North, gt, False)
				go_n(8, 9, n)
				b3_fm_nn()
				b3_mv4(East)
				plant(e_cac)
				gt = b3_wg0(gt)
				v4 = measure()
				v4, v3, gt = b3_12_g0(North, v4, South, gt)
				v3, v2, gt = b3_12_g0(North, v3, South, gt)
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
				plant(e_cac)
				h = measure()
				w = measure(West)
				s = measure(South)
				e = measure(East)
				nn = measure(North)
				h, w, s, e, nn = b3_srt(h, w, s, e, nn)
				for iter_idx in range(3):
					move(East)
					move(South)
					b3_p2_12(East, South)
					plant(e_cac)
					w = s
					nn = e
					h = measure()
					s = measure(South)
					e = measure(East)
					h, w, s, e, nn = b3_srt(h, w, s, e, nn)
				move(East)
				move(South)
				plant(e_cac)
				gt = get_time() + 1.0
				move(East)
				move(South)
				gt = b3_jc_fast_hi(East, West, North, South, gt, False)
				go_n(7, 2, n)
				b3_fm_ns()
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
				move(West)
				b3_mv3(South)
				b3_pk_f5(North, West, East)
				b3_fm3()
				move(East)
				move(South)
				b3_fm3()
				b3_mv2(West)
				b3_mv2(South)
				plant(e_cac)
				v8 = measure()
				swap(North)
				plant(e_cac)
				v9 = measure()
				swap(East)
				plant(e_cac)
				v0 = measure()
				v0, v8, v9 = b3_12_mn(v0, v8, v9, North, East)
				move(South)
				plant(e_cac)
				v4 = measure()
				v4, v0 = b3_12_sw(v4, v0, North)
				move(East)
				plant(e_cac)
				v10 = measure()
				swap(East)
				plant(e_cac)
				v2 = measure()
				v4, v2 = b3_12_sw(v4, v2, West)
				v2, v9, v10 = b3_12_mn(v2, v9, v10, North, East)
				move(South)
				move(East)
				plant(e_cac)
				v1 = measure()
				if v1 >= 5:
					v11 = v1
					swap(East)
					plant(e_cac)
					v12 = measure()
					swap(South)
				else:
					v12 = v1
					swap(South)
					plant(e_cac)
					v11 = measure()
					swap(East)
				plant(e_cac)
				v1 = measure()
				gt = get_time() + 1.0
				v1, v12, v10, v11 = b3_1l2u_hi(South, North, East, v1, v12, v10, v11)
				move(West)
				plant(e_cac)
				gt = b3_wg0(gt)
				v3 = measure()
				v3, v2, v1 = b3_12_mn(v3, v2, v1, North, East)
				move(West)
				plant(e_cac)
				gt = b3_wg0(gt)
				v5 = measure()
				v5, v4, v3 = b3_12_mn(v5, v4, v3, North, East)
				move(South)
				plant(e_cac)
				gt = b3_wg0(gt)
				v6 = measure()
				v6, v5 = b3_12_sw(v6, v5, North)
				move(South)
				plant(e_cac)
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
				plant(e_cac)
				b3_fm3()
				move(West)
				move(North)
				b3_12_pf2(North, West)
				move(West)
				move(North)
				b3_12_pf2(North, West)
				move(West)
				move(North)
				plant(e_cac)
				b3_fm3()
				b3_mv4(East)
				b3_12_pf3(East, South)
				move(East)
				move(South)
				b3_p2_12(East, South)
				plant(e_cac)
				t = get_time() + 0.99
				if t > gt:
					gt = t
				b3_fm2()
				move(West)
				b3_mv3(South)
				v10 = measure(North)
				v12 = measure(West)
				plant(e_cac)
				v11 = measure()
				swap(South)
				plant(e_cac)
				v3 = measure()
				v3, v11, v12, v10 = b3_s3_12(v3, v11, v12, v10)
				move(East)
				plant(e_cac)
				v4 = measure()
				v3, v4 = b3_12_sw(v3, v4, West)
				move(South)
				plant(e_cac)
				v14 = measure()
				swap(South)
				plant(e_cac)
				v7 = measure()
				v7, v14, v11, v4 = b3_s3_12(v7, v14, v11, v4)
				move(East)
				plant(e_cac)
				v5 = measure()
				v7, v5 = b3_12_sw(v7, v5, West)
				gt = get_time() + 1.0
				move(South)
				w = get_water()
				plant(e_cac)
				v13 = measure()
				swap(South)
				plant(e_cac)
				gt = b3_gt1(w, gt)
				v6 = measure()
				v6, v13, v14, v5 = b3_s3_12(v6, v13, v14, v5)
				b3_mv2(North)
				plant(e_cac)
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
				v2, v1, gt = b3_12_g0(North, v2, South, gt)
				move(North)
				v8 = measure(North)
				v9 = measure(West)
				plant(e_cac)
				gt = b3_wgw(gt, 0.15)
				v0 = measure()
				v0, v1, v9, v8 = b3_s3_12(v0, v1, v9, v8)
				V = [v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14]
				wl = [False, True, True, True, True, True, True, True]
				b3_wl12_fn(8, fjs[0], ks0, V, wl, 0, False)
		else:
			go_n(ac[0], ac[1], n)
			b3_pl_cac()
			for mvs in ac[2]:
				for md in mvs:
					move(md)
				b3_pl_cac()
			gt = get_time() + 1.0
			b3_run_mids(mids, n)
			for kj in range(len(fjs)):
				b3_cj_sort_fj(jmeta[kj], fjs[kj], n)
		gt += 0.025
		wh = None
		if wm == 2:
			wh = wf
		elif wm == 1 and not (r == rm1 and i == 1):
			wh = wp
		if wh != None:
			go_n(wh[0], wh[1], n)
			while get_entity_type() != e_cac:
				continue
			mv_l = wh[2]
			n_mv = len(mv_l)
			if n_mv == 0 and r < rm1 and i != 0:
				while get_time() < gt:
					continue
				c_pre = num_items(i_cac)
			if num_items(i_ws) >= 1:
				use_item(i_ws)
			for ki in range(n_mv):
				for md in mv_l[ki]:
					move(md)
				while get_entity_type() != e_cac:
					continue
				if ki == n_mv - 1 and r < rm1 and i != 0:
					while get_time() < gt:
						continue
					c_pre = num_items(i_cac)
				if num_items(i_ws) >= 1:
					use_item(i_ws)
		if r < rm1:
			if i == 0:
				go_n(x0, y0, n)
				while get_time() < gt:
					continue
				ws_drop = 6
				if wm:
					ws_drop = 7
				w_lim = w0 - ws_drop
				while num_items(i_ws) > w_lim:
					continue
				while not can_harvest():
					continue
				harvest()
				if buy_m2:
					if r == 0:
						unlock(Unlocks.Mazes)
				w0 = num_items(i_ws)
			else:
				if wh != None:
					go_n(x0, y0, n)
				elif get_time() < gt + 0.002:
					go_n(x0, y0, n)
					while get_time() < gt:
						continue
					c_pre = num_items(i_cac)
					use_item(i_ws)
					use_item(i_ws)
				else:
					while get_time() < gt:
						continue
					c_pre = num_items(i_cac)
					if get_entity_type() != e_cac:
						go_n(sx, sy, n)
					use_item(i_ws)
					use_item(i_ws)
					go_n(x0, y0, n)
		else:
			gt3 = gt + 0.062
			while get_time() < gt3:
				continue
	return 0

CACTUS_JUNCTION_DRONE_CONFIG = {
 9: (1, North, South, East, West, 8, 4),
 10: (1, East, West, North, South, 9, 4),
 11: (1, North, South, East, West, 8, 4),
 13: (0, East, West, South, North, 8, 5),
 14: (0, North, South, West, East, 9, 5),
 15: (0, East, West, South, North, 8, 5),
}

def b3_jc_plant_sort(junction_config, sort_zone_data, latest_ready_time, can_water):
	is_high_side, dir_toward_larger, dir_toward_smaller, dir_inward, dir_outward, unused_cell_count, unused_node_count = junction_config
	if is_high_side:
		return b3_jc_fast_hi(dir_toward_larger, dir_toward_smaller, dir_inward, dir_outward, latest_ready_time, can_water)
	return b3_jc_fast_lo(dir_toward_larger, dir_toward_smaller, dir_inward, dir_outward, latest_ready_time, can_water)

def b3_cw(can_water, target_water_level, min_water_stock):
	water_level = get_water()
	if can_water:
		if water_level < 0.25 and num_items(ITEM_WATER) >= 3:
			ur_guarded_use(ITEM_WATER)
			water_level = get_water()
		elif water_level < target_water_level and num_items(ITEM_WATER) >= min_water_stock:
			ur_guarded_use(ITEM_WATER)
			water_level = get_water()
	return water_level

def b3_d12_run2(can_wat, is_r0, is_f):
	b3_p2_12(East, South)
	plant(ENTITY_CACTUS)
	gt = get_time() + 1.0
	b3_fm3()
	move(South)
	move(East)
	v8 = measure(West)
	v7 = measure(North)
	n3_done = False
	n2_done = False
	n1_done = False
	plant(ENTITY_CACTUS)
	v4 = measure()
	if v4 >= 8:
		v3 = v4
		swap(East)
		n3_done = True
		plant(ENTITY_CACTUS)
		v4 = measure()
	while True:
		if v8 > v4:
			swap(West)
			tmp = v8
			v8 = v4
			v4 = tmp
			continue
		if v7 < v4:
			swap(North)
			tmp = v7
			v7 = v4
			v4 = tmp
			continue
		break
	gt = get_time() + 1.0
	move(East)
	if not n3_done:
		plant(ENTITY_CACTUS)
		v3 = measure()
	if v3 >= 8:
		v2 = v3
		swap(East)
		n2_done = True
		plant(ENTITY_CACTUS)
		v3 = measure()
	if v4 > v3:
		swap(West)
		tmp = v4
		v4 = v3
		v3 = tmp
	move(East)
	if not n2_done:
		plant(ENTITY_CACTUS)
		v2 = measure()
	if v2 >= 8:
		v1 = v2
		swap(North)
		n1_done = True
		plant(ENTITY_CACTUS)
		v2 = measure()
	gt = b3_gt1(get_water(), gt)
	if v3 > v2:
		swap(West)
		tmp = v3
		v3 = v2
		v2 = tmp
	move(North)
	if not n1_done:
		plant(ENTITY_CACTUS)
		v1 = measure()
	gt = b3_gt1(get_water(), gt)
	if v2 > v1:
		swap(South)
		tmp = v2
		v2 = v1
		v1 = tmp
	move(North)
	plant(ENTITY_CACTUS)
	v0 = measure()
	if is_f:
		w = get_water()
		if w < 0.30:
			if w < 0.25:
				if num_items(ITEM_WATER) >= 3:
					ur_guarded_use(ITEM_WATER)
					w = get_water()
			elif num_items(ITEM_WATER) >= 14:
				ur_guarded_use(ITEM_WATER, 2)
				w = get_water()
	else:
		w = b3_cw(can_wat, 0.50, 15)
	gt = b3_gt1(w, gt)
	if v1 > v0:
		swap(South)
		tmp = v1
		v1 = v0
		v0 = tmp
	move(West)
	plant(ENTITY_CACTUS)
	if is_f:
		w6 = b3_w34()
	else:
		w6 = b3_cw(can_wat, 0.55, 15)
	gt = b3_gt1(w6, gt)
	move(North)
	plant(ENTITY_CACTUS)
	if is_f:
		w = b3_w34()
	else:
		w = b3_cw(can_wat, 0.55, 15)
	swap(East)
	plant(ENTITY_CACTUS)
	t_p = get_time()
	wc = w
	if w6 < wc:
		wc = w6
	if is_f:
		if wc > 0.4:
			t = t_p + 0.3968253968253968
		else:
			t = t_p + 0.2631578947368421 / (0.2631578947368421 + wc)
	else:
		if is_r0:
			if wc > 0.28:
				wc = 0.28
		elif wc > 0.4:
			wc = 0.4
		t = t_p + 0.2631578947368421 / (0.2631578947368421 + wc)
	if t > gt:
		gt = t
	b3_fm3()
	v6 = measure(South)
	move(East)
	if is_f:
		w = b3_w34()
	else:
		w = b3_cw(can_wat, 0.55, 15)
	t = t_p + 0.2631578947368421 / (0.2631578947368421 + w)
	if t > gt:
		gt = t
	v5 = measure()
	move(South)
	cur = 0
	while True:
		if cur == 0:
			if v1 >= v6:
				if v1 > v0:
					swap(South)
					tmp = v0
					v0 = v1
					v1 = tmp
			elif v6 > v0:
				swap(West)
				tmp = v0
				v0 = v6
				v6 = tmp
			if v5 < v0:
				swap(North)
				tmp = v0
				v0 = v5
				v5 = tmp
				if v1 >= v6:
					if v1 > v0:
						swap(South)
						tmp = v0
						v0 = v1
						v1 = tmp
				elif v6 > v0:
					swap(West)
					tmp = v0
					v0 = v6
					v6 = tmp
			if v2 > v1:
				move(South)
				cur = 1
			elif v3 > v2:
				b3_mv2(South)
				cur = 2
			elif v4 > v3:
				b3_mv2(South)
				move(West)
				cur = 3
			elif not (v8 <= v4 <= v7):
				b3_mv2(South)
				b3_mv2(West)
				cur = 4
			else:
				return gt
		elif cur == 1:
			if v2 > v1:
				swap(South)
				tmp = v1
				v1 = v2
				v2 = tmp
			if v0 < v1:
				swap(North)
				tmp = v1
				v1 = v0
				v0 = tmp
				if v2 > v1:
					swap(South)
					tmp = v1
					v1 = v2
					v2 = tmp
			if not (v6 <= v0 <= v5):
				move(North)
				cur = 0
			elif v3 > v2:
				move(South)
				cur = 2
			elif v4 > v3:
				move(South)
				move(West)
				cur = 3
			elif not (v8 <= v4 <= v7):
				move(South)
				b3_mv2(West)
				cur = 4
			else:
				return gt
		elif cur == 2:
			if v3 > v2:
				swap(West)
				tmp = v2
				v2 = v3
				v3 = tmp
			if v1 < v2:
				swap(North)
				tmp = v2
				v2 = v1
				v1 = tmp
				if v3 > v2:
					swap(West)
					tmp = v2
					v2 = v3
					v3 = tmp
			if v0 < v1:
				move(North)
				cur = 1
			elif v4 > v3:
				move(West)
				cur = 3
			elif not (v6 <= v0 <= v5):
				b3_mv2(North)
				cur = 0
			elif not (v8 <= v4 <= v7):
				b3_mv2(West)
				cur = 4
			else:
				return gt
		elif cur == 3:
			if v4 > v3:
				swap(West)
				tmp = v3
				v3 = v4
				v4 = tmp
			if v2 < v3:
				swap(East)
				tmp = v3
				v3 = v2
				v2 = tmp
				if v4 > v3:
					swap(West)
					tmp = v3
					v3 = v4
					v4 = tmp
			if v1 < v2:
				move(East)
				cur = 2
			elif not (v8 <= v4 <= v7):
				move(West)
				cur = 4
			elif v0 < v1:
				move(East)
				move(North)
				cur = 1
			elif not (v6 <= v0 <= v5):
				move(East)
				b3_mv2(North)
				cur = 0
			else:
				return gt
		elif cur == 4:
			v4, v8, v7, v3 = b3_1l2u_hi(West, North, East, v4, v8, v7, v3)
			if v2 < v3:
				move(East)
				cur = 3
			elif v1 < v2:
				b3_mv2(East)
				cur = 2
			elif v0 < v1:
				b3_mv2(East)
				move(North)
				cur = 1
			elif not (v6 <= v0 <= v5):
				b3_mv2(East)
				b3_mv2(North)
				cur = 0
			else:
				return gt

def b3_wt(water_level):
	return b3_wt2(water_level, num_items(ITEM_WATER))

def b3_wt2(water_level, water_stock):
	if water_level < 0.24:
		if water_stock >= 18:
			ur_guarded_use(ITEM_WATER, 3)
			return get_water()
	if water_stock >= 14:
		ur_guarded_use(ITEM_WATER, 2)
		return get_water()
	if water_stock:
		ur_guarded_use(ITEM_WATER)
		return get_water()
	return water_level

def b3_w34():
	water_level = get_water()
	if water_level < 0.34:
		if water_level < 0.25:
			if num_items(ITEM_WATER) >= 3:
				ur_guarded_use(ITEM_WATER)
				return get_water()
		elif num_items(ITEM_WATER) >= 14:
			ur_guarded_use(ITEM_WATER, 2)
			return get_water()
	return water_level

def b3_s3_w34():
	w = get_water()
	if w < 0.34:
		st = num_items(ITEM_WATER)
		if st >= 12:
			return b3_wt2(w, st)
		elif w < 0.22:
			if st >= 3:
				return b3_wt2(w, st)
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
			return (d_lo, False)
		swap(d_bk)
		plant(ENTITY_CACTUS)
		v = measure()
	if v >= 6:
		swap(d_hi)
		plant(ENTITY_CACTUS)
		move(d_lo)
		plant(ENTITY_CACTUS)
		return (d_hi, False)
	if v <= 3:
		swap(d_lo)
		plant(ENTITY_CACTUS)
		move(d_hi)
		plant(ENTITY_CACTUS)
		return (d_lo, False)
	move(d_lo)
	plant(ENTITY_CACTUS)
	return (d_hi, True)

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
	end = None
	if pd:
		if v <= 3:
			swap(d_lo)
			plant(ENTITY_CACTUS)
			swap(d_bk)
			plant(ENTITY_CACTUS)
			move(d_hi)
			plant(ENTITY_CACTUS)
			end = d_e0
		else:
			swap(d_bk)
			plant(ENTITY_CACTUS)
			v = measure()
	if not end:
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

def b3_rl0_step(cactus_size):
	if cactus_size >= 6:
		swap(East)
		plant(ENTITY_CACTUS)
		move(South)
		plant(ENTITY_CACTUS)
		move(East)
		return False
	if cactus_size <= 3:
		swap(South)
		plant(ENTITY_CACTUS)
		move(East)
		plant(ENTITY_CACTUS)
		move(South)
		return False
	move(South)
	plant(ENTITY_CACTUS)
	move(East)
	return True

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

def b3_srt3_wn(d1, d2):
	move(d1)
	move(d2)
	h = measure()
	w = measure(West)
	s = measure(South)
	e = measure(East)
	nn = measure(North)
	h, w, s, e, nn = b3_srt(h, w, s, e, nn)
	move(d1)
	move(d2)
	s = w
	e = nn
	h = measure()
	w = measure(West)
	nn = measure(North)
	h, w, s, e, nn = b3_srt(h, w, s, e, nn)
	move(d1)
	move(d2)
	s = w
	e = nn
	h = measure()
	w = measure(West)
	nn = measure(North)
	b3_srt(h, w, s, e, nn)
	move(d1)
	move(d2)

def b3_srt3_se(d1, d2):
	move(d1)
	move(d2)
	h = measure()
	w = measure(West)
	s = measure(South)
	e = measure(East)
	nn = measure(North)
	h, w, s, e, nn = b3_srt(h, w, s, e, nn)
	move(d1)
	move(d2)
	w = s
	nn = e
	h = measure()
	s = measure(South)
	e = measure(East)
	h, w, s, e, nn = b3_srt(h, w, s, e, nn)
	move(d1)
	move(d2)
	w = s
	nn = e
	h = measure()
	s = measure(South)
	e = measure(East)
	b3_srt(h, w, s, e, nn)
	move(d1)
	move(d2)

def b3_job16(i, d, a):
	n = 16
	wd, R, can_wat, cl0, wf_sh, t_r0 = a
	w0 = num_items(ITEM_WEIRD_SUBSTANCE)
	w_fast = wd and R >= 7
	need_go = i > 8
	fj = None
	if i == 3 or i == 5:
		rl = 0
		if i == 3:
			x0, y0 = 2, 11
		else:
			x0, y0 = 4, 13
		sx, sy = x0, y0
		d_hi, d_lo, d_bk, d_hb, d1, d2 = East, South, North, West, West, North
	elif i == 7 or i == 2 or i == 4 or i == 6:
		rl = 1
		if i == 7 or i == 2:
			if i == 7:
				x0, y0 = 9, 12
			else:
				x0, y0 = 1, 8
			dh0, dl0, dh1, dl1 = North, West, East, South
			d_hi, d_lo, d_bk, d1, d2 = East, South, North, West, North
		else:
			if i == 4:
				x0, y0 = 11, 2
			else:
				x0, y0 = 13, 4
			dh0, dl0, dh1, dl1 = East, South, North, West
			d_hi, d_lo, d_bk, d1, d2 = North, West, East, East, South
		sx, sy = x0, y0
	elif i in CACTUS_JUNCTION_DRONE_CONFIG:
		rl = 2
		x0, y0, sx, sy, loc_fj = {9: (1, 4, 0, 5, 0), 10: (8, 1, 9, 0, 1), 11: (1, 12, 0, 13, 0), 13: (3, 14, 3, 14, 3), 14: (14, 7, 14, 7, 4), 15: (11, 14, 11, 14, 3)}[i]
		jc_cfg = CACTUS_JUNCTION_DRONE_CONFIG[i]
		if not cl0:
			fj = b3_fj16(loc_fj)
	elif i == 12:
		rl = 3
		x0, y0, sx, sy = 12, 1, 13, 0
		if not cl0:
			fj = b3_fj16(2)
	elif i == 0 or i == 1:
		rl = 4
		if i == 0:
			x0, y0, op1_x, op1_y, op2_d = 14, 11, 15, 13, North
		else:
			x0, y0, op1_x, op1_y, op2_d = 4, 1, 2, 0, West
		sx, sy = x0, y0
	else:
		rl = 5
		x0, y0, sx, sy = 8, 13, 8, 13
	c_pre = 0
	rm1 = R - 1
	r_start = 0
	if not cl0:
		ac, mids, jmeta = b3_r0_16(i)
		gt = 0.0
		t0_r0 = get_time()
		go_n(ac[0], ac[1], n)
		amvs = ac[2]
		nac = len(amvs) + 1
		for ci in range(nac):
			if ci > 0:
				for md in amvs[ci - 1]:
					move(md)
			b3_pl_cac()
			w = get_water()
			if can_wat:
				st = num_items(ITEM_WATER)
				wt0 = 0.0
				if i == 4 and ci < 3:
					wt0 = 0.72
				elif (rl == 4 and ci >= 7) or (rl == 1 and ci >= nac - 3) or ((rl == 0 or i == 8) and ci >= nac - 2):
					wt0 = 0.50
				if w < wt0 and st >= 2:
					nw = (wt0 - w) // 0.25 + 1
					if nw > st - 1:
						nw = st - 1
					if nw >= 1:
						ur_guarded_use(ITEM_WATER, nw)
						w = get_water()
				elif w < 0.12 and st >= 1:
					ur_guarded_use(ITEM_WATER)
					w = get_water()
				elif w < 0.25 and st > 18:
					ur_guarded_use(ITEM_WATER)
					w = get_water()
			gt = b3_gt1(w, gt)
		if jmeta != None:
			if not wd:
				while get_time() < t0_r0 + 0.85:
					continue
		if len(mids) > 0:
			b3_run_mids(mids, n)
		if jmeta != None:
			if wd:
				while get_time() < t0_r0 + 0.85:
					continue
			b3_cj_sort_fj(jmeta, fj, n)
		gt += 0.132
		if wd:
			if not w_fast:
				b3_do_wc16(i, n)
		if rm1 > 0:
			if i == 0:
				go_n(x0, y0, n)
				while get_time() < gt:
					continue
				w_drop = 30
				if not w_fast and wd:
					w_drop = 77
				w_lim = w0 - w_drop
				while num_items(ITEM_WEIRD_SUBSTANCE) > w_lim:
					continue
				while not can_harvest():
					continue
				harvest()
				w0 = num_items(ITEM_WEIRD_SUBSTANCE)
			else:
				go_after = True
				if get_time() < gt + 0.002:
					go_n(x0, y0, n)
					go_after = False
				elif get_entity_type() != ENTITY_CACTUS:
					go_n(sx, sy, n)
				while get_time() < gt + 0.007:
					continue
				wf1 = w_fast and (not wf_sh and rl <= 1 or num_items(ITEM_WEIRD_SUBSTANCE) <= w0 - 26)
				if not wf1:
					ur_guarded_use(ITEM_WEIRD_SUBSTANCE)
				while get_time() < gt:
					continue
				c_pre = num_items(ITEM_CACTUS)
				if wf1:
					ur_guarded_use(ITEM_WEIRD_SUBSTANCE, 2)
				else:
					ur_guarded_use(ITEM_WEIRD_SUBSTANCE)
				if go_after:
					go_n(x0, y0, n)
		else:
			while get_time() < gt:
				continue
		r_start = 1
	r_end = R
	if can_wat and w_fast:
		r_end = 1
	for r in range(r_start, r_end):
		if r > 0:
			if i != 0:
				while num_items(ITEM_CACTUS) == c_pre:
					continue
				w0_r = num_items(ITEM_WEIRD_SUBSTANCE)
		else:
			go_n(x0, y0, n)
			if PUMPKIN_TO_CACTUS_ARGS != None:
				tw = get_time() + 30.0
				# (out of carrots: the harvester has given up on the last pumpkin)
				tc = get_time() + 6.0
				sc = get_cost(ENTITY_PUMPKIN)[ITEM_CARROT]
				while num_unlocked(UNLOCK_CACTUS) < 3:
					tq = get_time()
					if tq > tw or (tq > tc and num_items(ITEM_CARROT) < sc):
						return -1
				w0 = num_items(ITEM_WEIRD_SUBSTANCE)
			w0_r = num_items(ITEM_WEIRD_SUBSTANCE)
		if rl == 0:
			gt = b3_pk(15, 0.0, can_wat, r == 0, d_hi, d_lo, d_bk)
			b3_fm3()
			for iter_idx in range(3):
				move(d1)
				move(d2)
				b3_fm2()
			move(d1)
			move(d2)
			if i == 3:
				b3_fm_nw()
			else:
				b3_fm_nn()
		elif rl == 1:
			gt = b3_rl1_cross(dh0, dl0, dh1, dl1)
			gt = b3_pk(23, gt, can_wat, r == 0, d_hi, d_lo, d_bk)
			plant(ENTITY_CACTUS)
			w = b3_cw(can_wat, 0.55, 12)
			wc = w
			if r >= 2:
				if num_items(ITEM_WATER) >= 8:
					if wc > 0.42:
						wc = 0.42
				elif wc > 0.36:
					wc = 0.36
			elif wc > 0.28:
				wc = 0.28
			t = get_time() + 0.2631578947368421 / (0.2631578947368421 + wc)
			if t > gt:
				gt = t
			if i == 7:
				b3_fm_ne()
			else:
				b3_fm3()
			for iter_idx in range(3):
				move(d1)
				move(d2)
				b3_fm2()
			move(d1)
			move(d2)
			b3_fm3()
			if can_wat and i == 6 and num_items(ITEM_WATER) >= 5:
				if r == 1 or r == 14 or r == 28:
					b3_w75(dh0, dl1)
				elif r == 2 or r == 15 or r == 29:
					b3_w75(dl0, dh1)
		elif rl == 2:
			gt = b3_jc_plant_sort(jc_cfg, fj, 0.0, can_wat)
			if can_wat and i == 14 and r % 10 == 1:
				b3_w14(x0, y0, n)
		elif rl == 3:
			gt = b3_d12_run2(can_wat, r == 0, False)
		elif rl == 4:
			if r == 0:
				gt = b3_pk(1, 0.0, can_wat, True, East, South, North)
			elif r % 12 == 0:
				gt = b3_pk(1, 0.0, can_wat, False, East, South, North)
			else:
				b3_p2_12(East, South)
				plant(ENTITY_CACTUS)
				gt = get_time() + 1.0
			go_n(op1_x, op1_y, n)
			plant(ENTITY_CACTUS)
			w = get_water()
			gt = b3_gt1(w, gt)
			move(op2_d)
			b3_p2_12(North, West)
			plant(ENTITY_CACTUS)
			w = get_water()
			if w > 0.18:
				w = 0.18
			gt = b3_gt1(w, gt)
			b3_r4_mid(i == 0)
			if r > 0 and can_wat:
				gt = b3_pk_f2(gt, East, South, North, West)
			else:
				gt = b3_pk(12, gt, can_wat, r == 0, East, South, North)
			b3_fm2()
			b3_r4_end(i == 0)
		else:
			gt = b3_pk(2, 0.0, False, r == 0, North, West, East)
			go_n(7, 2, n)
			if r > 0 and can_wat:
				gt = b3_pk_f2(gt, North, West, East, South)
			else:
				gt = b3_pk(12, gt, can_wat, r == 0, North, West, East)
			b3_r5_tail()
		if r == 0:
			if wd:
				if not w_fast:
					b3_do_wc16(i, n)
					if R > 1:
						go_n(x0, y0, n)
		if r < rm1:
			if i == 0:
				gt16 = gt + 0.048
				while get_time() < gt16:
					continue
				w_drop = 30
				if not w_fast and wd and r == 0:
					w_drop = 77
				w_lim = w0 - w_drop
				while num_items(ITEM_WEIRD_SUBSTANCE) > w_lim:
					continue
				while not can_harvest():
					continue
				if r == 0:
					R = min(R, 1 + num_items(ITEM_PUMPKIN) // 1544)
					rm1 = R - 1
				harvest()
				w0 = num_items(ITEM_WEIRD_SUBSTANCE)
			else:
				go_after = need_go
				if need_go and gt - get_time() >= 0.05:
					go_n(x0, y0, n)
					go_after = False
				ws_now = num_items(ITEM_WEIRD_SUBSTANCE)
				want_1 = False
				if w_fast and ws_now < 95000:
					if (get_time() > gt + 0.015 and (ws_now <= w0_r - 28 or (ws_now <= w0_r - 26 and ws_now < 2500 * r + 12000))) or (not wf_sh and r < 9 and rl <= 1) or (r >= 34 and ws_now < 73000 and rl <= 1) or (r >= 37 and ws_now < 73000):
						want_1 = True
				if not want_1:
					gt17 = gt + 0.015
					while get_time() < gt17:
						continue
					ur_guarded_use(ITEM_WEIRD_SUBSTANCE)
				gt16 = gt + 0.048
				while get_time() < gt16:
					continue
				if r == 0:
					R = min(R, 1 + num_items(ITEM_PUMPKIN) // 1544)
					rm1 = R - 1
				c_pre = num_items(ITEM_CACTUS)
				if want_1:
					ur_guarded_use(ITEM_WEIRD_SUBSTANCE, 2)
				else:
					ur_guarded_use(ITEM_WEIRD_SUBSTANCE)
				if go_after:
					go_n(x0, y0, n)
		else:
			gt3 = gt + 0.062
			while get_time() < gt3:
				continue
	if can_wat and w_fast and R > 1:
		if rl == 0:
			is_i3 = i == 3
			for r in range(1, R):
				while num_items(ITEM_CACTUS) == c_pre:
					continue
				w0_r = num_items(ITEM_WEIRD_SUBSTANCE)
				plant(ENTITY_CACTUS)
				pd = b3_rl0_step(measure())
				plant(ENTITY_CACTUS)
				v = measure()
				if pd:
					if v <= 3:
						swap(South)
						plant(ENTITY_CACTUS)
						swap(North)
						plant(ENTITY_CACTUS)
						pd = False
						move(East)
						plant(ENTITY_CACTUS)
						move(South)
					else:
						swap(North)
						plant(ENTITY_CACTUS)
						pd = b3_rl0_step(measure())
				else:
					pd = b3_rl0_step(v)
				gt = get_time() + 0.99
				gt = b3_s3(pd, gt, d_hi, d_lo, d_bk, d_hb, d_bk)
				b3_fm3()
				b3_srt3_wn(d1, d2)
				if is_i3:
					b3_fm_nw()
				else:
					b3_fm_nn()
				c_pre = b3_pk_f3(r, rm1, gt, w0_r, wf_sh, 0, False, x0, y0)
		elif rl == 1:
			is_i7 = i == 7
			is_i6 = i == 6
			is_wn = d1 == West
			i6w = (0, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
			for r in range(1, R):
				while num_items(ITEM_CACTUS) == c_pre:
					continue
				w0_r = num_items(ITEM_WEIRD_SUBSTANCE)
				gt = b3_rl1_cross(dh0, dl0, dh1, dl1)
				gt = b3_s3(False, gt, d_hi, d_lo, d_bk, d_lo, d_hi)
				plant(ENTITY_CACTUS)
				w = get_water()
				if w < 0.36:
					st_w = num_items(ITEM_WATER)
					if w < 0.24:
						if st_w >= 18:
							ur_guarded_use(ITEM_WATER, 3)
							w = get_water()
						elif st_w >= 12:
							ur_guarded_use(ITEM_WATER, 2)
							w = get_water()
						elif w < 0.22:
							if st_w >= 3:
								ur_guarded_use(ITEM_WATER)
								w = get_water()
					elif st_w >= 12:
						ur_guarded_use(ITEM_WATER, 2)
						w = get_water()
				if w > 0.42:
					if r >= 2:
						if num_items(ITEM_WATER) >= 8:
							gt = b3_gtc(0.3852080123266564, gt)
						else:
							gt = b3_gtc(0.4222972972972973, gt)
					else:
						gt = b3_gtc(0.4844961240310078, gt)
				elif w <= 0.28:
					gt = b3_gt1(w, gt)
				elif r >= 2:
					if w <= 0.36:
						gt = b3_gt1(w, gt)
					elif num_items(ITEM_WATER) >= 8:
						gt = b3_gt1(w, gt)
					else:
						gt = b3_gtc(0.4222972972972973, gt)
				else:
					gt = b3_gtc(0.4844961240310078, gt)
				if is_i7:
					b3_fm_ne()
				else:
					b3_fm3()
				if is_wn:
					b3_srt3_wn(d1, d2)
				else:
					b3_srt3_se(d1, d2)
				b3_fm3()
				if is_i6:
					iw6 = i6w[r]
					if iw6:
						if num_items(ITEM_WATER) >= 5:
							if iw6 == 1:
								b3_w75(dh0, dl1)
							else:
								b3_w75(dl0, dh1)
				c_pre = b3_pk_f3(r, rm1, gt, w0_r, wf_sh, 0, False, x0, y0)
		elif rl == 2:
			is_i14 = i == 14
			hi_mode, d_hi, d_lo, d_in, d_out, ic, loc_id = jc_cfg
			if hi_mode:
				for r in range(1, R):
					while num_items(ITEM_CACTUS) == c_pre:
						continue
					w0_r = num_items(ITEM_WEIRD_SUBSTANCE)
					gt = b3_jc_fast_hi(d_hi, d_lo, d_in, d_out, 0.0, True)
					c_pre = b3_pk_f3(r, rm1, gt, w0_r, wf_sh, 5, True, x0, y0)
			else:
				for r in range(1, R):
					while num_items(ITEM_CACTUS) == c_pre:
						continue
					w0_r = num_items(ITEM_WEIRD_SUBSTANCE)
					gt = b3_jc_fast_lo(d_hi, d_lo, d_in, d_out, 0.0, True)
					if is_i14:
						if r == 1 or r == 21:
							b3_w14(x0, y0, n)
					c_pre = b3_pk_f3(r, rm1, gt, w0_r, wf_sh, 5, True, x0, y0)
		elif rl == 3:
			for r in range(1, R):
				while num_items(ITEM_CACTUS) == c_pre:
					continue
				w0_r = num_items(ITEM_WEIRD_SUBSTANCE)
				gt = b3_d12_run2(True, False, True)
				c_pre = b3_pk_f3(r, rm1, gt, w0_r, wf_sh, 5, True, x0, y0)
		elif rl == 4:
			is_i0 = i == 0
			bi = 0
			bn = len(CACTUS_MIDBATCH_UNLOCKS)
			for r in range(1, R):
				if not is_i0:
					while num_items(ITEM_CACTUS) == c_pre:
						continue
					w0_r = num_items(ITEM_WEIRD_SUBSTANCE)
					while bi < bn:
						bu, bl = CACTUS_MIDBATCH_UNLOCKS[bi]
						if num_unlocked(bu) < bl:
							if buy(bu):
								if num_unlocked(bu) >= bl:
									bi += 1
							break
						bi += 1
				if r % 12 == 0:
					gt = b3_pk(1, 0.0, True, False, East, South, North)
					go_n(op1_x, op1_y, 16)
				else:
					b3_p2_12(East, South)
					plant(ENTITY_CACTUS)
					gt = get_time() + 1.0
					if is_i0:
						move(East)
						b3_mv2(North)
					else:
						b3_mv2(West)
						move(South)
				plant(ENTITY_CACTUS)
				w = get_water()
				gt = b3_gt1(w, gt)
				move(op2_d)
				b3_p2_12(North, West)
				plant(ENTITY_CACTUS)
				w = get_water()
				if w > 0.18:
					gt = b3_gtc(0.5938242280285036, gt)
				else:
					gt = b3_gt1(w, gt)
				b3_r4_mid(is_i0)
				gt = b3_pk_f2(gt, East, South, North, West)
				h = measure()
				w = measure(West)
				s = measure(South)
				e = measure(East)
				nn = measure(North)
				b3_srt(h, w, s, e, nn)
				b3_r4_end(is_i0)
				if is_i0:
					if r < rm1:
						gt16 = gt + 0.072
						while get_time() < gt16:
							continue
						w30 = w0 - 30
						while num_items(ITEM_WEIRD_SUBSTANCE) > w30:
							continue
						while not can_harvest():
							continue
						harvest()
						w0 = num_items(ITEM_WEIRD_SUBSTANCE)
					else:
						gt3 = gt + 0.062
						while get_time() < gt3:
							continue
				else:
					c_pre = b3_pk_f3(r, rm1, gt, w0_r, wf_sh, 5, False, x0, y0)
		else:
			for r in range(1, R):
				while num_items(ITEM_CACTUS) == c_pre:
					continue
				w0_r = num_items(ITEM_WEIRD_SUBSTANCE)
				gt = b3_pk(2, 0.0, False, False, North, West, East)
				go_n(7, 2, n)
				gt = b3_pk_f2(gt, North, West, East, South)
				b3_r5_tail()
				c_pre = b3_pk_f3(r, rm1, gt, w0_r, wf_sh, 5, False, x0, y0)
	return 0

ALL_DIRECTIONS = [North, East, South, West]

DIR_STEP_X = [0, 1, 0, -1]

DIR_STEP_Y = [1, 0, -1, 0]

OPPOSITE_DIR_INDEX = [2, 3, 0, 1]

OPPOSITE_DIRECTIONS = [South, West, North, East]

DIR_TILE_INDEX_OFFSET = [0, 1, 0, -1]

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

MAZE_LOST_WAIT_SECS = 3.0

MAZE_GRID_COLS = 1

MAZE_GRID_ROWS = 1

MAZE_RESCUE_WAIT_SECS = 1.0

MAZE_MIN_TILES_TO_REPARK = 2

MAZE_SUBSTANCE_COST = 0

MAZE_GOLD_GOAL = 0

MAZE_START_TIME = 0

MAZE_EARLY_WINDOW_SECS = 4

MAZE_EARLY_RESCUE_SECS = 0.2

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

MAZE_PRUNE_PATHS_MIN_TILES = 24

def mz_starts(maze_size, drone_count):
	grid_rows = 1
	while (grid_rows + 1) * (grid_rows + 1) <= drone_count:
		grid_rows += 1
	while drone_count % grid_rows != 0:
		grid_rows -= 1
	grid_cols = drone_count // grid_rows
	start_tiles = []
	for row_index in range(grid_rows):
		for col_index in range(grid_cols):
			start_tiles.append((2 * col_index + 1) * maze_size // (2 * grid_cols) + ((2 * row_index + 1) * maze_size // (2 * grid_rows)) * maze_size)
	return start_tiles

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
				down = (fd, down)
	while a != b:
		rd, fd, a = pd[a]
		move(rd)
		rd, fd, b = pd[b]
		down = (fd, down)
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
			neighbor_tile = current_tile + DIR_STEP_X[dir_index] + DIR_STEP_Y[dir_index] * maze_size
			if neighbor_tile not in visited_tiles and can_move(ALL_DIRECTIONS[dir_index]):
				grid_distance = abs(current_x + DIR_STEP_X[dir_index] - target_x) + abs(current_y + DIR_STEP_Y[dir_index] - target_y)
				if grid_distance < best_distance:
					best_distance = grid_distance
					best_dir_index = dir_index
		if best_dir_index >= 0:
			move(ALL_DIRECTIONS[best_dir_index])
			path_dirs.append(best_dir_index)
			current_tile = current_tile + DIR_STEP_X[best_dir_index] + DIR_STEP_Y[best_dir_index] * maze_size
			visited_tiles[current_tile] = True
		else:
			if len(path_dirs) == 0:
				return path_dirs
			dir_index = path_dirs.pop()
			move(OPPOSITE_DIRECTIONS[dir_index])
			current_tile = current_tile - DIR_STEP_X[dir_index] - DIR_STEP_Y[dir_index] * maze_size
	return path_dirs

def mz_adopt(tile):
	# nobody came for spot c on my map: the maps disagree there (a wall that came down while
	# the drones mapped gives two of them different ways round), so c and up to MZ_ADOPT cells
	# joined to it that are not mine become mine
	maze_size = MAZE_SIZE
	owned_tiles = MAZE_TILE_OWNER
	open_neighbors = MAZE_OPEN_NEIGHBORS
	owned_tiles[tile] = True
	tile_queue = [tile]
	queue_index = 0
	while queue_index < len(tile_queue) and len(tile_queue) < MAZE_ADOPT_NEIGHBOR_STEPS:
		current_tile = tile_queue[queue_index]
		queue_index += 1
		for neighbor_tile in open_neighbors[current_tile]:
			if neighbor_tile not in owned_tiles and neighbor_tile in open_neighbors and (maze_size != 16 or neighbor_tile not in MAZE_DRONE_START_TILES):
				owned_tiles[neighbor_tile] = True
				tile_queue.append(neighbor_tile)

def mz_life(drone_id, gold_goal, stop_time, start_tiles, maze_start_time, should_park):
	result = mz_life2(drone_id, gold_goal, stop_time, start_tiles, maze_start_time, should_park)
	if MAZE_SPAWNED_HELPER_DRONE != None:
		wait_for(MAZE_SPAWNED_HELPER_DRONE)
	return result

def mz_life2(drone_id, gold_goal, stop_time, start_tiles, maze_start_time, should_park):
	global MAZE_MAP_IS_COMPLETE
	global MAZE_LOST_WAIT_SECS
	MAZE_MAP_IS_COMPLETE = False
	MAZE_LOST_WAIT_SECS = 3.0
	global MAZE_RESCUE_WAIT_SECS
	global MAZE_RACE_DISTANCE
	global MAZE_ADOPT_NEIGHBOR_STEPS
	global MAZE_KNOWN_MAX_DRONES
	global MAZE_MIDRUN_BUY_GOLD
	global MAZE_SIZE
	global MAZE_MY_DRONE_ID
	global MAZE_GRID_COLS
	global MAZE_GRID_ROWS
	maze_size = get_world_size()
	grid_rows = 1
	while (grid_rows + 1) * (grid_rows + 1) <= len(start_tiles):
		grid_rows += 1
	while len(start_tiles) % grid_rows != 0:
		grid_rows -= 1
	MAZE_GRID_ROWS = grid_rows
	MAZE_GRID_COLS = len(start_tiles) // grid_rows
	global MAZE_SUBSTANCE_COST
	global MAZE_GOLD_GOAL
	MAZE_SIZE = maze_size
	MAZE_MY_DRONE_ID = drone_id
	start_tile_owners = {}
	for start_index in range(len(start_tiles)):
		start_tile_owners[start_tiles[start_index]] = start_index
	if len(start_tiles) < 16:
		MAZE_RESCUE_WAIT_SECS = 2.0
		MAZE_ADOPT_NEIGHBOR_STEPS = 4
	else:
		global MAZE_DRONE_START_TILES
		MAZE_DRONE_START_TILES = start_tile_owners
		MAZE_RESCUE_WAIT_SECS = 1.0
		MAZE_ADOPT_NEIGHBOR_STEPS = 12
		MAZE_RACE_DISTANCE = 7
	if max_drones() == 2:
		MAZE_RACE_DISTANCE = 4
	elif max_drones() == 4 or max_drones() == 8:
		MAZE_RACE_DISTANCE = 5
	maze_multiplier = UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(Unlocks.Mazes)]
	substance_cost = maze_size * maze_multiplier
	MAZE_SUBSTANCE_COST = substance_cost
	MAZE_GOLD_GOAL = gold_goal
	gold_per_treasure = maze_size * maze_size * maze_multiplier
	if len(start_tiles) == 1:
		root_tile = get_pos_x() + get_pos_y() * maze_size
		plant(Entities.Bush)
		ur_guarded_use(Items.Weird_Substance, substance_cost)
	else:
		root_tile = start_tiles[drone_id]
		go_n(root_tile % maze_size, root_tile // maze_size, maze_size)
		if drone_id == 0:
			if get_entity_type() != Entities.Grass:
				harvest()
			plant(Entities.Bush)
			while get_time() < maze_start_time:
				pass
			ur_guarded_use(Items.Weird_Substance, substance_cost)
	while True:
		# wait for the maze on my start cell
		entity_type = get_entity_type()
		while entity_type != Entities.Hedge and entity_type != Entities.Treasure:
			entity_type = get_entity_type()
		starting_gold = num_items(Items.Gold)
		global MAZE_START_TIME
		MAZE_START_TIME = get_time()
		if get_pos_x() + get_pos_y() * maze_size != root_tile:
			mz_seek(root_tile, False)
		mz_explore3(start_tile_owners)
		mz_serve3(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park)
		return 0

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
	should_park = drone_count >= MAZE_MIN_TILES_TO_REPARK
	return (gold_goal, stop_time, start_tiles, should_park)

MAZE_STARTING_GOLD = 0

MAZE_MAP_IS_COMPLETE = False

MAZE_FETCH_WHILE_MAPPING_DIST = 8

MAZE_UNMAPPED_DOORS = []

def mz_explore_edges4(me, si, n, cost, goal, ret_state):
	global DIR_TILE_INDEX_OFFSET
	dd = [n, 1, -n, -1]
	DIR_TILE_INDEX_OFFSET = dd
	c = get_pos_x() + get_pos_y() * n
	till()
	if get_entity_type() == ENTITY_TREASURE:
		if num_items(ITEM_GOLD) < goal:
			ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost)
	h2 = n // 2
	x0 = (me % 2) * h2
	y0 = (me // 2) * h2
	in_q = {}
	for r in range(y0 * n + x0, (y0 + h2) * n + x0, n):
		for loc_c in range(r, r + h2):
			in_q[loc_c] = True
	dp = {}
	for sc in si:
		dp[sc] = -1
	dp[c] = 0
	o0 = []
	o1 = []
	o2 = []
	o3 = []
	d0 = (0, n, North, South, o2)
	d1 = (1, 1, East, West, o3)
	d2 = (2, -n, South, North, o0)
	d3 = (3, -1, West, East, o1)
	o0 += [d1, d2, d3]
	o1 += [d0, d2, d3]
	o2 += [d0, d1, d3]
	o3 += [d0, d1, d2]
	if ret_state:
		pd = {c: (North, North, c)}
		order = [(c, c)]
		ac = []
		adj = {c: ac}
	else:
		edges = []
	stk = None
	nodes = [c]
	ks = None
	ks3 = None
	pending = 0
	for dt in (d0, d1, d2, d3):
		k, dk, fd, rd, on = dt
		if can_move(fd):
			nc = c + dk
			if nc in si or get_ground_type(fd) == GROUND_SOIL:
				dp[nc] = 1
				if ret_state:
					pd[nc] = (rd, fd, c)
					order.append((nc, c))
					ac.append(nc)
					adj[nc] = [c]
				else:
					edges.append((c, nc, rd, fd))
			else:
				pending += 1
				if nc in in_q:
					ks3 = (dt, ks3)
				else:
					ks = (dt, ks)
	kids_prev = None
	nd = 0
	cur_di = None
	cur_nc = 0
	while True:
		if cur_di:
			k, dk, fd, rd, on = cur_di
			nc = cur_nc
			cur_di = None
			if nc in dp or get_ground_type(fd) == GROUND_SOIL:
				if nc not in dp:
					if ret_state:
						dp[nc] = nd + 1
						pd[nc] = (rd, fd, c)
						order.append((nc, c))
						ac.append(nc)
						adj[nc] = [c]
					else:
						dp[nc] = 1
						edges.append((c, nc, rd, fd))
				if pending:
					u_t = nodes[-1]
					while c != u_t:
						rd, c, ac, stk = stk
						move(rd)
						nd -= 1
				continue
		else:
			if not pending:
				break
			if ks3:
				di, ks3 = ks3
			elif ks:
				di, ks = ks
			else:
				ks3, ks, kids_prev = kids_prev
				nodes.pop()
				u_t = nodes[-1]
				while c != u_t:
					rd, c, ac, stk = stk
					move(rd)
					nd -= 1
				continue
			pending -= 1
			k, dk, fd, rd, on = di
			nc = c + dk
			if nc in dp:
				continue
			if get_ground_type(fd) == GROUND_SOIL:
				if ret_state:
					dp[nc] = nd + 1
					pd[nc] = (rd, fd, c)
					order.append((nc, c))
					ac.append(nc)
					adj[nc] = [c]
				else:
					dp[nc] = 1
					edges.append((c, nc, rd, fd))
				continue
		move(fd)
		if get_entity_type() == ENTITY_TREASURE:
			if num_items(ITEM_GOLD) < goal:
				ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost)
		if ret_state:
			oac = ac
			ac.append(nc)
			ac = [c]
			adj[nc] = ac
			pd[nc] = (rd, fd, c)
			order.append((nc, c))
			nd += 1
			dp[nc] = nd
			stk = (rd, c, oac, stk)
		else:
			edges.append((c, nc, rd, fd))
			nd += 1
			dp[nc] = 1
			stk = (rd, c, None, stk)
		c = nc
		if get_ground_type() == GROUND_SOIL:
			if pending:
				u_t = nodes[-1]
				while c != u_t:
					rd, c, ac, stk = stk
					move(rd)
					nd -= 1
			continue
		k1 = None
		k2 = None
		k3 = None
		for dt in on:
			k0, dk0, f0, r0, on0 = dt
			if can_move(f0):
				nc0 = c + dk0
				if nc0 not in dp:
					if get_ground_type(f0) == GROUND_SOIL:
						if ret_state:
							dp[nc0] = nd + 1
							pd[nc0] = (r0, f0, c)
							order.append((nc0, c))
							ac.append(nc0)
							adj[nc0] = [c]
						else:
							dp[nc0] = 1
							edges.append((c, nc0, r0, f0))
					elif k1:
						if k2:
							k3 = dt
							nc3 = nc0
						else:
							k2 = dt
							nc2 = nc0
					else:
						k1 = dt
						nc1 = nc0
				elif dp[nc0] < 0:
					if ret_state:
						dp[nc0] = nd + 1
						pd[nc0] = (r0, f0, c)
						order.append((nc0, c))
						ac.append(nc0)
						adj[nc0] = [c]
					else:
						dp[nc0] = 1
						edges.append((c, nc0, r0, f0))
		if k1 and (k2 or nd % 4 == 0):
			if get_ground_type() != GROUND_SOIL:
				till()
		if k1:
			if k2:
				nks = None
				nks3 = None
				if k3:
					cl = ((k1, nc1), (k2, nc2), (k3, nc3))
					pending += 3
				else:
					cl = ((k1, nc1), (k2, nc2))
					pending += 2
				for dt, ncx in cl:
					if ncx in in_q:
						nks3 = (dt, nks3)
					else:
						nks = (dt, nks)
				kids_prev = (ks3, ks, kids_prev)
				nodes.append(c)
				ks3 = nks3
				ks = nks
			else:
				cur_di = k1
				cur_nc = nc1
		elif pending:
			u_t = nodes[-1]
			while c != u_t:
				rd, c, ac, stk = stk
				move(rd)
				nd -= 1
	if ret_state:
		for sc in si:
			if dp[sc] < 0:
				dp.pop(sc)
		return (adj, dp, pd, order, c, [])
	return (edges, [])

def mz_explore_edges(me, si, n, cost, goal, ret_state):
	if len(si) == 4:
		return mz_explore_edges4(me, si, n, cost, goal, ret_state)
	global DIR_TILE_INDEX_OFFSET
	dd = [n, 1, -n, -1]
	DIR_TILE_INDEX_OFFSET = dd
	c = get_pos_x() + get_pos_y() * n
	till()
	if get_entity_type() == ENTITY_TREASURE:
		if num_items(ITEM_GOLD) < goal:
			ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost)
	dp = {}
	for sc in si:
		dp[sc] = -1
	dp[c] = 0
	if ret_state:
		pd = {c: (North, North, c)}
		order = [(c, c)]
		ac = []
		adj = {c: ac}
	else:
		edges = []
	stk = None
	kids = []
	o0 = []
	o1 = []
	o2 = []
	o3 = []
	d0 = (0, n, North, South, 2, o2)
	d1 = (1, 1, East, West, 3, o3)
	d2 = (2, -n, South, North, 0, o0)
	d3 = (3, -1, West, East, 1, o1)
	o0 += [d1, d2, d3]
	o1 += [d0, d2, d3]
	o2 += [d0, d1, d3]
	o3 += [d0, d1, d2]
	ks = None
	pending = 0
	for dt in (d0, d1, d2, d3):
		k, dk, fd, rd, b, on = dt
		if can_move(fd):
			nc = c + dk
			if nc in si or get_ground_type(fd) == GROUND_SOIL:
				dp[nc] = 1
				if ret_state:
					pd[nc] = (rd, fd, c)
					order.append((nc, c))
					ac.append(nc)
					adj[nc] = [c]
				else:
					edges.append((c, nc, rd, fd))
			else:
				ks = (dt, ks)
				pending += 1
	kids.append(ks)
	nd = 0
	cur_di = None
	cur_nc = 0
	while True:
		if cur_di:
			k, dk, fd, rd, b, on = cur_di
			nc = cur_nc
			cur_di = None
			if nc in dp:
				continue
			if get_ground_type(fd) == GROUND_SOIL:
				if ret_state:
					if nc not in adj:
						dp[nc] = nd + 1
						pd[nc] = (rd, fd, c)
						order.append((nc, c))
						ac.append(nc)
						adj[nc] = [c]
				else:
					dp[nc] = 1
					edges.append((c, nc, rd, fd))
				continue
		else:
			if not pending:
				break
			if ks:
				di, ks = ks
				pending -= 1
				k, dk, fd, rd, b, on = di
				nc = c + dk
				if nc in dp:
					continue
				if get_ground_type(fd) == GROUND_SOIL:
					if ret_state:
						if nc not in adj:
							dp[nc] = nd + 1
							pd[nc] = (rd, fd, c)
							order.append((nc, c))
							ac.append(nc)
							adj[nc] = [c]
					else:
						dp[nc] = 1
						edges.append((c, nc, rd, fd))
					continue
			else:
				kids.pop()
				ks = kids[-1]
				rd, c, ac, stk = stk
				move(rd)
				nd -= 1
				continue
		move(fd)
		if get_entity_type() == ENTITY_TREASURE:
			if num_items(ITEM_GOLD) < goal:
				ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost)
		if ret_state:
			oac = ac
			ac.append(nc)
			ac = [c]
			adj[nc] = ac
			pd[nc] = (rd, fd, c)
			order.append((nc, c))
			stk = (rd, c, oac, stk)
		else:
			edges.append((c, nc, rd, fd))
			stk = (rd, c, None, stk)
		nd0 = nd
		nd += 1
		c = nc
		dp[c] = nd
		if get_ground_type() == GROUND_SOIL:
			if pending:
				rd, c, ac, stk = stk
				move(rd)
				nd -= 1
			continue
		k1 = None
		k2 = None
		k3 = None
		for dt in on:
			loc_k, loc_dk, f2, r2, b2, on2 = dt
			if can_move(f2):
				nc0 = c + loc_dk
				if nc0 not in dp:
					if get_ground_type(f2) == GROUND_SOIL:
						if ret_state:
							dp[nc0] = nd + 1
							pd[nc0] = (r2, f2, c)
							order.append((nc0, c))
							ac.append(nc0)
							adj[nc0] = [c]
						else:
							dp[nc0] = 1
							edges.append((c, nc0, r2, f2))
					elif k1:
						if k2:
							k3 = dt
						else:
							k2 = dt
					else:
						k1 = dt
						nc1 = nc0
				elif dp[nc0] < 0:
					dp[nc0] = nd + 1
					if ret_state:
						pd[nc0] = (r2, f2, c)
						order.append((nc0, c))
						ac.append(nc0)
						adj[nc0] = [c]
					else:
						edges.append((c, nc0, r2, f2))
		if k2:
			if get_ground_type() != GROUND_SOIL:
				till()
		if k1:
			if k2:
				if k3:
					nks = (k3, (k2, (k1, None)))
					pending += 3
				else:
					nks = (k2, (k1, None))
					pending += 2
				kids[nd0] = ks
				kids.append(nks)
				ks = nks
			else:
				kids[nd0] = ks
				kids.append(None)
				ks = None
				cur_di = k1
				cur_nc = nc1
		elif pending:
			rd, c, ac, stk = stk
			move(rd)
			nd -= 1
	if ret_state:
		for sc in si:
			if dp[sc] < 0:
				dp.pop(sc)
		return (adj, dp, pd, order, c, [])
	return (edges, [])

def mz_sun_exp(drone_id, gold_goal, stop_time, start_tiles, maze_start_time, should_park):
	global MAZE_STARTING_GOLD
	global MAZE_START_TIME
	global MAZE_SIZE
	maze_size = get_world_size()
	MAZE_SIZE = maze_size
	maze_multiplier = UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(Unlocks.Mazes)]
	substance_cost = maze_size * maze_multiplier
	start_tile_owners = {}
	for start_index in range(len(start_tiles)):
		start_tile_owners[start_tiles[start_index]] = start_index
	root_tile = start_tiles[drone_id]
	go_n(root_tile % maze_size, root_tile // maze_size, maze_size)
	if drone_id == 0:
		if get_entity_type() != Entities.Grass:
			harvest()
		plant(Entities.Bush)
		while get_time() < maze_start_time:
			pass
		ur_guarded_use(Items.Weird_Substance, substance_cost)
	entity_type = get_entity_type()
	while entity_type != Entities.Hedge and entity_type != Entities.Treasure:
		entity_type = get_entity_type()
	if drone_id == 0:
		MAZE_STARTING_GOLD = num_items(Items.Gold)
		MAZE_START_TIME = get_time()
	if get_pos_x() + get_pos_y() * maze_size != root_tile:
		mz_seek(root_tile, False)
	return mz_explore_edges(drone_id, start_tile_owners, maze_size, substance_cost, gold_goal, drone_id == 0)

def mz_exp_worker(drone_id, start_tiles, maze_size, substance_cost, gold_goal):
	start_tile_owners = {}
	for start_index in range(len(start_tiles)):
		start_tile_owners[start_tiles[start_index]] = start_index
	root_tile = start_tiles[drone_id]
	go_n(root_tile % maze_size, root_tile // maze_size, maze_size)
	entity_type = get_entity_type()
	while entity_type != Entities.Hedge and entity_type != Entities.Treasure:
		entity_type = get_entity_type()
	return mz_explore_edges(drone_id, start_tile_owners, maze_size, substance_cost, gold_goal, False)

def mz_merge_ext(adj, dp, pd, order, el, dd):
	if not el:
		return False
	c0 = el[0][0]
	if c0 not in adj:
		adj[c0] = []
	has_sc = False
	q = []
	for c, nc, rd, fd in el:
		ac = adj[c]
		if nc not in adj:
			adj[nc] = [c]
			ac.append(nc)
			if c in dp:
				dp[nc] = dp[c] + 1
				pd[nc] = (rd, fd, c)
				order.append((nc, c))
		elif nc not in ac:
			ac.append(nc)
			adj[nc].append(c)
			has_sc = True
			if c in dp:
				if nc not in dp:
					dp[nc] = dp[c] + 1
					pd[nc] = (rd, fd, c)
					order.append((nc, c))
					q.append(nc)
			elif nc in dp:
				dp[c] = dp[nc] + 1
				pd[c] = (fd, rd, nc)
				order.append((c, nc))
				if len(ac) > 1:
					q.append(c)
	if q:
		n0 = dd[0]
		dk = {n0: (South, North), 1: (West, East), -n0: (North, South), -1: (East, West)}
		for x in q:
			dx = dp[x] + 1
			for y in adj[x]:
				if y not in dp:
					dp[y] = dx
					ry, fy = dk[y - x]
					pd[y] = (ry, fy, x)
					order.append((y, x))
					q.append(y)
	return has_sc

def mz_dfs_pocket(cur, u, k0, adj, dp, pd, order, own, cnt, cost, goal, flood):
	dd = DIR_TILE_INDEX_OFFSET
	dirs = ALL_DIRECTIONS
	rdirs = OPPOSITE_DIRECTIONS
	bk = OPPOSITE_DIR_INDEX
	mz_walk(cur, u, 9999)
	stk = []
	if k0 >= 0:
		todo = [[k0]]
	else:
		ks0 = []
		for k in (0, 1, 2, 3):
			if can_move(dirs[k]):
				if (u + dd[k]) not in dp:
					ks0.append(k)
		todo = [ks0]
	pend_n = len(todo[0])
	x = u
	added = 0
	n0 = dd[0]
	dts = ((0, n0, North), (1, 1, East), (2, -n0, South), (3, -1, West))
	dk_p = None
	while pend_n:
		tk = todo[-1]
		if tk:
			k = tk.pop()
			pend_n -= 1
			y = x + dd[k]
			if y in dp:
				continue
			if not move(dirs[k]):
				continue
			if get_entity_type() == ENTITY_TREASURE:
				if num_items(ITEM_GOLD) < goal:
					ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost)
			if x in adj:
				ax = adj[x]
			else:
				ax = []
				adj[x] = ax
			if y in adj:
				ay = adj[y]
				if y not in ax:
					ax.append(y)
					ay.append(x)
			else:
				ax.append(y)
				ay = [x]
				adj[y] = ay
			dp[y] = dp[x] + 1
			pd[y] = (rdirs[k], dirs[k], x)
			order.append((y, x))
			if own:
				own[y] = True
			if cnt:
				cnt[y] = 1
			added += 1
			if flood:
				if len(ay) > 1:
					if not dk_p:
						dk_p = {n0: (South, North), 1: (West, East), -n0: (North, South), -1: (East, West)}
					q = [y]
					for qx in q:
						qdx = dp[qx] + 1
						for qy in adj[qx]:
							if qy not in dp:
								dp[qy] = qdx
								rq, fq = dk_p[qy - qx]
								pd[qy] = (rq, fq, qx)
								order.append((qy, qx))
								q.append(qy)
			stk.append(k)
			x = y
			loc_bk = bk[k]
			ks = []
			for k2, dk2, fd2 in dts:
				if k2 != loc_bk:
					if can_move(fd2):
						if (x + dk2) not in dp:
							ks.append(k2)
			if ks:
				todo.append(ks)
				pend_n += len(ks)
			elif pend_n:
				k = stk.pop()
				move(rdirs[k])
				x -= dd[k]
		else:
			todo.pop()
			k = stk.pop()
			move(rdirs[k])
			x -= dd[k]
	return (x, added)

def mz_finish_my_doors(cost, goal):
	global MAZE_CURRENT_TILE
	global MAZE_UNMAPPED_DOORS
	if not MAZE_UNMAPPED_DOORS:
		return
	own = MAZE_TILE_OWNER
	dp = MAZE_TILE_DEPTH
	my_d = []
	for u, k, y, b in MAZE_UNMAPPED_DOORS:
		if u in own:
			if y not in dp:
				my_d.append((u, k, y))
	MAZE_UNMAPPED_DOORS = []
	if not my_d:
		return
	n = MAZE_SIZE
	ord_l = MAZE_TILE_VISIT_ORDER
	cnt = MAZE_BRANCH_SIZES
	cur = MAZE_CURRENT_TILE
	added_any = 0
	while my_d:
		best_i = -1
		best_dist = 999999
		cx0 = cur % n
		cy0 = cur // n
		for i in range(len(my_d)):
			u, k, y = my_d[i]
			if y not in dp:
				d = abs(u % n - cx0) + abs(u // n - cy0)
				if d < best_dist:
					best_dist = d
					best_i = i
		if best_i < 0:
			break
		u, k0, y0 = my_d.pop(best_i)
		if y0 in dp:
			continue
		cur, a = mz_dfs_pocket(cur, u, k0, MAZE_OPEN_NEIGHBORS, dp, MAZE_PARENT_DIR, ord_l, own, cnt, cost, goal, False)
		added_any += a
	MAZE_CURRENT_TILE = cur
	if added_any:
		for cx, px in ord_l:
			cnt[cx] = 1
		for cx, px in ord_l[:0:-1]:
			if px in cnt:
				cnt[px] += cnt[cx]
		mz_park()

def mz_wait_and_solve(r0, hs_sc, n, cost, goal):
	adj, dp, pd, order, cur, doors = r0
	dd = DIR_TILE_INDEX_OFFSET
	has_sc = False
	all_doors = doors[:]
	pend = []
	for hp in hs_sc:
		pend.append(hp[0])
	lt1 = {}
	while pend:
		for h in pend:
			if has_finished(h):
				next_p = []
				for h2 in pend:
					if has_finished(h2):
						res = wait_for(h2)
						if res:
							el, drs = res
							if mz_merge_ext(adj, dp, pd, order, el, dd):
								has_sc = True
							if drs:
								all_doors += drs
					else:
						next_p.append(h2)
				pend = next_p
				lt1 = {}
				break
		if not pend:
			break
		t = measure()
		if not t:
			for h in pend:
				res = wait_for(h)
				if res:
					el, drs = res
					if mz_merge_ext(adj, dp, pd, order, el, dd):
							has_sc = True
					if drs:
						all_doors += drs
			break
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
					dn = (fd, b, dn)
					b = pb
			while a != b:
				rd, fd, a = pd[a]
				up.append((rd, a))
				rd, fd, pb = pd[b]
				dn = (fd, b, dn)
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
			if cur == tc:
				if measure() in lt1:
					if num_items(ITEM_GOLD) < goal:
						ur_guarded_use(ITEM_WEIRD_SUBSTANCE, cost)
	bridges = []
	open_d = []
	dirs = ALL_DIRECTIONS
	rdirs = OPPOSITE_DIRECTIONS
	for dr in all_doors:
		u, k, y, b = dr
		if u in adj and y in adj:
			bridges.append((u, y, rdirs[k], dirs[k]))
		else:
			open_d.append(dr)
	if bridges:
		if mz_merge_ext(adj, dp, pd, order, bridges, dd):
			has_sc = True
	return (adj, dp, pd, order, cur, has_sc, open_d)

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
	global MAZE_PARENT_TILE
	global MAZE_TILE_VISIT_ORDER
	global MAZE_LOST_WAIT_SECS
	global MAZE_MAP_IS_COMPLETE
	global MAZE_UNMAPPED_DOORS
	adj, dp, pd, order, cur, has_sc, open_d = st_m
	MAZE_SIZE = n
	DIR_TILE_INDEX_OFFSET = [n, 1, -n, -1]
	nn = n * n
	root = order[0][0]
	tlen = len(adj)
	rem_d = None
	if n == 8:
		tlen = nn
	else:
		rem_d = []
		sd0 = {}
		for dr in open_d:
			u0, k0, y0, b0 = dr
			if y0 not in dp:
				if u0 in dp:
					if y0 not in sd0:
						sd0[y0] = True
						rem_d.append(dr)
		dc = len(rem_d)
		if dc < 1:
			need_t = nn
		else:
			need_t = nn - 14 * dc
			if need_t > 128:
				need_t = 128
		if tlen < need_t:
			tlen = need_t
	if len(order) < tlen:
		rem_d = None
		MAZE_PARENT_DIR = pd
		MAZE_TILE_DEPTH = dp
		while len(order) < tlen:
			best_u = -1
			best_k = -1
			best_d = 999999
			cx0 = cur % n
			cy0 = cur // n
			for u, k, y, b in open_d:
				if y not in dp:
					if u in dp:
						d = abs(u % n - cx0) + abs(u // n - cy0)
						if d < best_d:
							best_d = d
							best_u = u
							best_k = k
			if best_u < 0:
				break
			cur, a = mz_dfs_pocket(cur, best_u, best_k, adj, dp, pd, order, None, None, cost, goal, True)
		if len(order) < tlen:
			tried = {}
			repaired = True
			while repaired:
				if len(order) >= tlen:
					break
				repaired = False
				for u, pu in order:
					if u in tried:
						continue
					ux = u % n
					uy = u // n
					if (uy < n - 1 and (u + n) not in dp) or (ux < n - 1 and (u + 1) not in dp) or (uy > 0 and (u - n) not in dp) or (ux > 0 and (u - 1) not in dp):
						tried[u] = True
						cur, a = mz_dfs_pocket(cur, u, -1, adj, dp, pd, order, None, None, cost, goal, True)
						if a > 0:
											repaired = True
						if len(order) >= tlen:
							break
	if rem_d == None:
		rem_d = []
		seen_d = {}
		for dr in open_d:
			u, k, y, b = dr
			if y not in dp:
				if u in dp:
					if y not in seen_d:
						seen_d[y] = True
						rem_d.append(dr)
	cnt = {}
	for x, px in order:
		cnt[x] = 1
	for x, px in order[:0:-1]:
		cnt[px] += cnt[x]
	MAZE_UNMAPPED_DOORS = rem_d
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
	MAZE_TILE_VISIT_ORDER = order
	MAZE_LOST_WAIT_SECS = 0
	MAZE_MAP_IS_COMPLETE = True

def mz_splitq_m(goal, per, cost, g0, park, q, keep_md):
	global MAZE_TILE_OWNER
	global MAZE_SPAWNED_HELPER_DRONE
	global MAZE_MIDRUN_BUY_GOLD
	global MAZE_MY_DRONE_ID
	global MAZE_KNOWN_MAX_DRONES
	global MAZE_LOST_WAIT_SECS
	global MAZE_ROOT_TILE
	global MAZE_BRANCH_SIZES
	global MAZE_TILE_VISIT_ORDER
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
		cn = MAZE_BRANCH_SIZES
		tot = len(ord_l)
		if tot < 2:
			break
		j0 = q // 2
		targ = j0 * tot // q
		if n == 12:
			bi = tot // 2
			s0 = 1
		else:
			bi = 1
			s0 = 2
		best = ord_l[bi][0]
		bc = cn[best]
		bv = abs(bc - targ)
		if bv:
			lo = targ - bv
			hi = targ + bv
			for oi in range(s0, tot):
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
		bj = j0
		if q > 2:
			if bv * 10 > tot:
				q2 = 2 * q
				t2 = 2 * tot
				qm = q - 1
				bv2 = abs(q * bc - j0 * tot) * 32 + abs(2 * j0 - q) + 1
				c_min = (tot - bv2 // 32) // q
				for oi in range(1, tot):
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
		ts = bc
		rest_ord = ord_l[:bi]
		if ts == 1:
			sub = {best: True}
			sub_ord = [ord_l[bi]]
			rest_ord += ord_l[bi + 1:]
		elif bi + ts == tot:
			sub_ord = ord_l[bi:]
			sub = {}
			for x, loc_px in sub_ord:
				sub[x] = True
		else:
			sub = {best: True}
			sub_ord = [ord_l[bi]]
			rem_s = ts - 1
			for oi in range(bi + 1, tot):
				e = ord_l[oi]
				x, px = e
				if px in sub:
					sub[x] = True
					sub_ord.append(e)
					rem_s -= 1
					if rem_s:
						continue
					rest_ord += ord_l[oi + 1:]
					break
				else:
					rest_ord.append(e)
		u0, u1, y = pd[best]
		while y != root:
			cn[y] -= ts
			u0, u1, y = pd[y]
		cn[root] -= ts
		side = True
		if q == 2:
			ts2 = measure()
			if ts2:
				t2x, t2y = ts2
				if (t2x + t2y * n) in sub:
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
			if q - bj == 1:
				rest = {}
				for rx, loc_px in rest_ord:
					rest[rx] = True
				MAZE_TILE_OWNER = rest
			else:
				MAZE_TILE_OWNER = None
			MAZE_TILE_VISIT_ORDER = rest_ord
			j_kid = q - bj
		k_buy = MAZE_MIDRUN_BUY_GOLD
		k_me = MAZE_MY_DRONE_ID
		k_md = MAZE_KNOWN_MAX_DRONES
		MAZE_MIDRUN_BUY_GOLD = 0
		MAZE_MY_DRONE_ID = 1
		MAZE_LOST_WAIT_SECS = 0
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
	mz_finish_my_doors(substance_cost, gold_goal)
	serve_status = mz_serve3(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park)
	while serve_status >= 3:
		if serve_status == 3:
			spent_gold = MAZE_MIDRUN_SPENT_GOLD
			gold_goal -= spent_gold
			starting_gold -= spent_gold
			MAZE_KNOWN_MAX_DRONES = 0
			MAZE_RACE_DISTANCE = 4
		mz_splitq_m(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park, 2, False)
		serve_status = mz_serve3(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park)
	return (serve_status, gold_goal)

def mz_kidq_m(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park, remaining_drones, prev_helper_handle, keep_max_drones):
	global MAZE_KNOWN_MAX_DRONES
	if not keep_max_drones:
		MAZE_KNOWN_MAX_DRONES = 0
	if remaining_drones > 1:
		mz_splitq_m(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park, remaining_drones, keep_max_drones)
	else:
		mz_park()
	serve_status = mz_serve_r(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park)[0]
	if MAZE_SPAWNED_HELPER_DRONE:
		wait_for(MAZE_SPAWNED_HELPER_DRONE)
	if prev_helper_handle:
		wait_for(prev_helper_handle)
	return serve_status

def mz_after_exp_live(main_explore_result, worker_handles, gold_goal, stop_time, drone_count, should_park):
	global MAZE_MAP_IS_COMPLETE
	global MAZE_LOST_WAIT_SECS
	global MAZE_RESCUE_WAIT_SECS
	global MAZE_RACE_DISTANCE
	global MAZE_ADOPT_NEIGHBOR_STEPS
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
	if drone_count < 16:
		MAZE_RESCUE_WAIT_SECS = 2.0
		MAZE_ADOPT_NEIGHBOR_STEPS = 0
	else:
		MAZE_RESCUE_WAIT_SECS = 1.2
		MAZE_ADOPT_NEIGHBOR_STEPS = 0
	if max_drones() == 2:
		MAZE_RACE_DISTANCE = 4
	elif max_drones() == 4:
		MAZE_RACE_DISTANCE = 7
	elif max_drones() == 8:
		MAZE_RACE_DISTANCE = 4
	else:
		MAZE_RACE_DISTANCE = 5
	starting_gold = MAZE_STARTING_GOLD
	merged_map_state = mz_wait_and_solve(main_explore_result, worker_handles, maze_size, substance_cost, gold_goal)
	if num_items(ITEM_GOLD) >= gold_goal:
		mz_hclr()
		return 0
	mz_finalize_merged(merged_map_state, maze_size, substance_cost, gold_goal)
	keep_max_drones = MAZE_MIDRUN_BUY_GOLD > 0
	if keep_max_drones:
		MAZE_KNOWN_MAX_DRONES = max_drones()
	else:
		MAZE_KNOWN_MAX_DRONES = 0
	mz_splitq_m(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park, drone_count, keep_max_drones)
	serve_status, gold_goal = mz_serve_r(gold_goal, gold_per_treasure, substance_cost, starting_gold, should_park)
	if MAZE_SPAWNED_HELPER_DRONE:
		wait_for(MAZE_SPAWNED_HELPER_DRONE)
		MAZE_SPAWNED_HELPER_DRONE = None
	mz_hclr()
	MAZE_MAP_IS_COMPLETE = False
	MAZE_LOST_WAIT_SECS = 3.0
	if serve_status:
		if num_items(ITEM_GOLD) < gold_goal:
			if get_time() < stop_time:
				treasures_needed = (gold_goal - num_items(ITEM_GOLD)) // gold_per_treasure + 1
				if num_items(ITEM_WEIRD_SUBSTANCE) >= substance_cost * (min(treasures_needed, 300) + 1):
					maze_round(maze_size, gold_goal)
	return serve_status

def maze_round(requested_size, gold_goal):
	global MAZE_KNOWN_MAX_DRONES
	global MAZE_STARTING_GOLD
	global MAZE_START_TIME
	global MAZE_MAP_IS_COMPLETE
	stop_time = get_time() + MAZE_MAX_SECONDS
	maze_size = get_world_size()
	drone_count = min(max_drones(), maze_size * maze_size)
	should_park = drone_count >= 2
	start_tiles = mz_starts(maze_size, drone_count)
	start_distances = []
	for drone_index in range(len(start_tiles)):
		start_x = start_tiles[drone_index] % maze_size
		start_y = start_tiles[drone_index] // maze_size
		start_distances.append(min(start_x, maze_size - start_x) + min(start_y, maze_size - start_y))
	spawn_order = []
	for drone_index in range(1, len(start_tiles)):
		spawn_order.append(drone_index)
	for outer_index in range(len(spawn_order)):
		for inner_index in range(outer_index + 1, len(spawn_order)):
			if start_distances[spawn_order[inner_index]] > start_distances[spawn_order[outer_index]]:
				swap_index = spawn_order[outer_index]
				spawn_order[outer_index] = spawn_order[inner_index]
				spawn_order[inner_index] = swap_index
	step_seconds = 200 / (400 * 1.5 ** num_unlocked(Unlocks.Speed))
	if drone_count == 1 or drone_count > 4:
		MAZE_MAP_IS_COMPLETE = False
		MAZE_KNOWN_MAX_DRONES = 0
		if MAZE_MIDRUN_BUY_GOLD > 0:
			MAZE_KNOWN_MAX_DRONES = max_drones()
		clear()
		if num_items(Items.Power) > 0:
			step_seconds = step_seconds * 0.55
		spawn_start_time = get_time()
		maze_ready_time = spawn_start_time
		worker_handles = []
		for order_index in range(len(spawn_order)):
			if not order_index:
				if num_items(Items.Power) > 0:
					step_seconds = step_seconds * 0.927
			drone_index = spawn_order[order_index]
			worker_handle = spawn_drone(mz_life, drone_index, gold_goal, stop_time, start_tiles, 0, should_park)
			if worker_handle:
				worker_handles.append(worker_handle)
			maze_ready_time = max(maze_ready_time, spawn_start_time + step_seconds * (order_index + 1.5 + start_distances[drone_index]))
		maze_ready_time = max(maze_ready_time, get_time() + step_seconds * (start_distances[0] + 2))
		mz_life(0, gold_goal, stop_time, start_tiles, maze_ready_time, should_park)
		for worker_handle in worker_handles:
			wait_for(worker_handle)
		mz_hclr()
		return
	maze_multiplier = UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(Unlocks.Mazes)]
	substance_cost = maze_size * maze_multiplier
	start_tile_owners = {}
	for drone_index in range(len(start_tiles)):
		start_tile_owners[start_tiles[drone_index]] = drone_index
	clear()
	if num_items(Items.Power) > 0:
		step_seconds = step_seconds * 0.50
	spawn_start_time = get_time()
	maze_ready_time = spawn_start_time
	worker_handles = []
	for order_index in range(len(spawn_order)):
		drone_index = spawn_order[order_index]
		worker_handle = spawn_drone(mz_exp_worker, drone_index, start_tiles, maze_size, substance_cost, gold_goal)
		if worker_handle:
			worker_handles.append((worker_handle, False))
		maze_ready_time = max(maze_ready_time, spawn_start_time + step_seconds * (order_index + 0.5 + start_distances[drone_index]))
	maze_ready_time = max(maze_ready_time, get_time() + step_seconds * start_distances[0])
	root_tile = start_tiles[0]
	go_n(root_tile % maze_size, root_tile // maze_size, maze_size)
	plant(Entities.Bush)
	while get_time() < maze_ready_time:
		pass
	ur_guarded_use(Items.Weird_Substance, substance_cost)
	MAZE_STARTING_GOLD = num_items(Items.Gold)
	MAZE_START_TIME = get_time()
	main_explore_result = mz_explore_edges(0, start_tile_owners, maze_size, substance_cost, gold_goal, True)
	mz_after_exp_live(main_explore_result, worker_handles, gold_goal, stop_time, drone_count, should_park)

SNAKE_BOARD_SIZE = 0

SNAKE_TOTAL_TILES = 0

SNAKE_LOOP_INDEX_GRID = []

SNAKE_TILE_X_LIST = []

SNAKE_TILE_Y_LIST = []

SNAKE_TILE_NEIGHBORS = []

SNAKE_TILE_OCCUPIED_UNTIL = []

SNAKE_VISITED_HISTORY = []

SNAKE_NEIGHBORS_PADDED = []

SNAKE_CORNER_NEIGHBORS = []

SNAKE_DIR_PRIORITY_ORDERS = []

SNAKE_FLOOD_VISITED_STAMP = []

SNAKE_BLOCKED_TILE_STAMP = []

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
	dd = [n, 1, -n, -1]
	DIR_TILE_INDEX_OFFSET = dd
	dirs = ALL_DIRECTIONS
	rdirs = OPPOSITE_DIRECTIONS
	me = MAZE_MY_DRONE_ID
	c = get_pos_x() + get_pos_y() * n
	root = c
	if len(si) == 1:
		if max_drones() == 1:
			nn = n * n
			nn_n = nn - n
			n1 = n - 1
			ac = []
			pr = []
			pnd = (None, North, North, c, c, pr, pr, 0, ac)
			pd = {c: pnd}
			d0 = (n, North, South, nn_n, n1, 0, 1)
			d1 = (1, East, West, nn_n, n1, 1, 0)
			d2 = (-n, South, North, -1, n1, 1, 1)
			d3 = (-1, West, East, nn_n, -1, 1, 1)
			t0 = measure()
			tc0 = -1
			tx0 = -1
			ty0 = -1
			used = False
			if t0:
				tx0, ty0 = t0
				tc0 = tx0 + ty0 * n
				if c == tc0:
					ur_guarded_use(ITEM_WEIRD_SUBSTANCE, MAZE_SUBSTANCE_COST)
					used = True
					t0 = measure()
					if t0:
						tx0, ty0 = t0
						tc0 = tx0 + ty0 * n
					else:
						tc0 = -1
			ks = None
			ks2 = None
			cx = c % n
			cy = c // n
			for ok0, f0, loc_d0, p0 in ((c < nn_n, North, d0, cy < ty0), (cx < n1, East, d1, cx < tx0), (cy, South, d2, cy > ty0), (cx, West, d3, cx > tx0)):
				if ok0:
					if can_move(f0):
						if p0:
							ks2 = (loc_d0, ks2)
						else:
							ks = (loc_d0, ks)
					else:
						pr.append(f0)
			rem = nn - 1
			nd = 0
			loc_stk = None
			while True:
				if ks2:
					di, ks2 = ks2
				elif ks:
					di, ks = ks
				else:
					ks2, ks, c, rd, ac, pr, pnd, loc_stk = loc_stk
					move(rd)
					nd -= 1
					continue
				dk, fd, rd, bn, be, bs, bw = di
				nc = c + dk
				if used:
					if nc in pd:
						continue
				move(fd)
				if nc == tc0:
					ur_guarded_use(ITEM_WEIRD_SUBSTANCE, MAZE_SUBSTANCE_COST)
					used = True
					t0 = measure()
					if t0:
						tx0, ty0 = t0
						tc0 = tx0 + ty0 * n
					else:
						tc0 = -1
						tx0 = -1
				nd += 1
				npr = []
				oac = ac
				oc = c
				opr = pr
				opnd = pnd
				ac = [(fd, rd, c, npr, pr, oac)]
				oac.append((rd, fd, nc, pr, npr, ac))
				pnd = (opnd, rd, fd, c, nc, pr, npr, nd, ac)
				pd[nc] = pnd
				c = nc
				pr = npr
				rem -= 1
				if not rem:
					break
				nks = None
				nks2 = None
				cx = c % n
				cy = c // n
				if c < bn:
					if can_move(North):
						if used and (c + n) in pd:
							pr.append(North)
						elif cy < ty0:
							nks2 = (d0, nks2)
						else:
							nks = (d0, nks)
					else:
						pr.append(North)
				if cx < be:
					if can_move(East):
						if used and (c + 1) in pd:
							pr.append(East)
						elif cx < tx0:
							nks2 = (d1, nks2)
						else:
							nks = (d1, nks)
					else:
						pr.append(East)
				if bs:
					if cy:
						if can_move(South):
							if used and c - n in pd:
								pr.append(South)
							elif cy > ty0:
								nks2 = (d2, nks2)
							else:
								nks = (d2, nks)
						else:
							pr.append(South)
				if bw:
					if cx:
						if can_move(West):
							if used and c - 1 in pd:
								pr.append(West)
							elif cx > tx0:
								nks2 = (d3, nks2)
							else:
								nks = (d3, nks)
						else:
							pr.append(West)
				if nks2:
					loc_stk = (ks2, ks, oc, rd, oac, opr, opnd, loc_stk)
					ks2 = nks2
					ks = nks
				elif nks:
					loc_stk = (ks2, ks, oc, rd, oac, opr, opnd, loc_stk)
					ks2 = None
					ks = nks
				else:
					move(rd)
					c = oc
					ac = oac
					pr = opr
					pnd = opnd
					nd -= 1
			MAZE_PARENT_DIR = pd
			MAZE_CURRENT_TILE = c
			MAZE_ROOT_TILE = root
			MAZE_WAITING_TILE = root
			return
	rx0 = c % n
	rlo = c - rx0
	rhi = rlo + n
	till()
	if get_entity_type() == ENTITY_TREASURE:
		if num_items(ITEM_GOLD) < MAZE_GOLD_GOAL:
			ur_guarded_use(ITEM_WEIRD_SUBSTANCE, MAZE_SUBSTANCE_COST)
	pd = {c: (North, North, c)}
	dp = {}
	for sc in si:
		dp[sc] = -1
	dp[c] = 0
	own = {c: True}
	ac = []
	adj = {c: ac}
	order = []
	stk = None
	kids = []
	o0 = []
	o1 = []
	o2 = []
	o3 = []
	d0 = (0, n, North, South, o2)
	d1 = (1, 1, East, West, o3)
	d2 = (2, -n, South, North, o0)
	d3 = (3, -1, West, East, o1)
	o0 += [d1, d2, d3]
	o1 += [d0, d2, d3]
	o2 += [d0, d1, d3]
	o3 += [d0, d1, d2]
	ks = None
	pending = 0
	for dt in (d0, d1, d2, d3):
		k, dk, fd, rd, loc_b = dt
		if can_move(fd):
			nc = c + dk
			if nc in si or get_ground_type(fd) == GROUND_SOIL:
				pd[nc] = (rd, fd, c)
				dp[nc] = 1
				ac.append(nc)
				adj[nc] = [c]
			else:
				ks = (dt, ks)
				pending += 1
	kids.append(ks)
	nd = 0
	fk = 0
	if len(si) == 16:
		fk = MAZE_FETCH_WHILE_MAPPING_DIST
	sk1 = {}
	loc_tc = -1
	cur_di = None
	cur_nc = 0
	while True:
		if cur_di:
			k, dk, fd, rd, b = cur_di
			nc = cur_nc
			cur_di = None
			if nc in dp:
				continue
			if get_ground_type(fd) == GROUND_SOIL:
				if nc not in adj:
					pd[nc] = (rd, fd, c)
					dp[nc] = nd + 1
					ac.append(nc)
					adj[nc] = [c]
				elif nc not in ac:
					ac.append(nc)
					adj[nc].append(c)
				continue
		else:
			if not pending:
				break
			if ks:
				di, ks = ks
				pending -= 1
				k, dk, fd, rd, b = di
				nc = c + dk
				if nc in dp:
					continue
				if get_ground_type(fd) == GROUND_SOIL:
					if nc not in adj:
						pd[nc] = (rd, fd, c)
						dp[nc] = nd + 1
						ac.append(nc)
						adj[nc] = [c]
					elif nc not in ac:
						ac.append(nc)
						adj[nc].append(c)
					continue
			else:
				kids.pop()
				ks = kids[-1]
				rd, c, ac, stk = stk
				move(rd)
				nd -= 1
				continue
		tm = measure()
		if tm not in sk1:
			sk1 = {tm: 1}
			if tm:
				tmx, tmy = tm
				tc = tmx + tmy * n
				loc_tc = tc
				if tc in own:
					x = c
					y = tc
					dxx = dp[x]
					dyy = dp[y]
					up = []
					down = []
					df = dxx - dyy
					if df > 0:
						for iter_idx in range(df):
							rx, fx, x = pd[x]
							up.append((rx, fx))
					elif df < 0:
						for iter_idx in range(-df):
							ry, fy, y = pd[y]
							down.append((ry, fy))
					rem_f = fk - len(up) - len(down)
					if x != y and rem_f >= 2:
						for iter_idx in range(rem_f // 2):
							rx, fx, x = pd[x]
							up.append((rx, fx))
							ry, fy, y = pd[y]
							down.append((ry, fy))
							if x == y:
								break
					if x == y and len(up) + len(down) <= fk:
						for rx, fx in up:
							move(rx)
						for ry, fy in down[::-1]:
							move(fy)
						if get_entity_type() == ENTITY_TREASURE:
							if num_items(ITEM_GOLD) < MAZE_GOLD_GOAL:
								ur_guarded_use(ITEM_WEIRD_SUBSTANCE, MAZE_SUBSTANCE_COST)
						for ry, fy in down:
							move(ry)
						for rx, fx in up[::-1]:
							move(fx)
			else:
				loc_tc = -1
		move(fd)
		if nc == loc_tc:
			if get_entity_type() == ENTITY_TREASURE:
				if num_items(ITEM_GOLD) < MAZE_GOLD_GOAL:
					ur_guarded_use(ITEM_WEIRD_SUBSTANCE, MAZE_SUBSTANCE_COST)
		if get_ground_type() == GROUND_SOIL:
			if nc not in adj:
				pd[nc] = (rd, fd, c)
				dp[nc] = nd + 1
				ac.append(nc)
				adj[nc] = [c]
			elif nc not in ac:
				ac.append(nc)
				adj[nc].append(c)
			move(rd)
			continue
		stk = (rd, c, ac, stk)
		nd0 = nd
		nd += 1
		ac.append(nc)
		ac = [c]
		adj[nc] = ac
		own[nc] = True
		order.append((nc, c))
		pd[nc] = (rd, fd, c)
		c = nc
		dp[c] = nd
		k1 = None
		k2 = None
		k3 = None
		for dt in b:
			k0, dk0, f0, r0, b0 = dt
			if can_move(f0):
				nc0 = c + dk0
				if nc0 not in dp:
					if get_ground_type(f0) == GROUND_SOIL:
						pd[nc0] = (r0, f0, c)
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
					pd[nc0] = (r0, f0, c)
					dp[nc0] = nd + 1
					ac.append(nc0)
					adj[nc0] = [c]
		if k1 and (c % n + c // n) % 2 == 0:
			if get_ground_type() != GROUND_SOIL:
				till()
		if k1:
			if k2:
				cx = c % n
				nks = None
				nks2 = None
				if k3:
					cl = (k1, k2, k3)
					pending += 3
				else:
					cl = (k1, k2)
					pending += 2
				for dt in cl:
					k0, dk0, f0, r0, b0 = dt
					if k0 < 2:
						if (k0 == 0 and c < rlo) or (k0 == 1 and cx < rx0):
							nks2 = (dt, nks2)
						else:
							nks = (dt, nks)
					elif (k0 == 2 and c >= rhi) or (k0 == 3 and cx > rx0):
						nks2 = (dt, nks2)
					else:
						nks = (dt, nks)
				if nks2:
					if not nks:
						nks = nks2
					else:
						x0, r1 = nks2
						if r1:
							x1, r2 = r1
							nks = (x0, (x1, nks))
						else:
							nks = (x0, nks)
				kids[nd0] = ks
				kids.append(nks)
				ks = nks
			else:
				kids[nd0] = ks
				kids.append(None)
				ks = None
				cur_di = k1
				cur_nc = nc1
		elif pending:
			rd, c, ac, stk = stk
			move(rd)
			nd -= 1
	for sc in si:
		if dp[sc] < 0:
			dp.pop(sc)
	cnt = {root: 1}
	ro = None
	for x, px in order:
		cnt[x] = 1
		ro = (x, px, ro)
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

SNAKE_BACKGROUND_TABLES_DRONE = None

def cyc_rep(base_list):
	repeated_list = base_list + base_list
	repeated_list += repeated_list
	repeated_list += repeated_list
	repeated_list += repeated_list
	repeated_list += repeated_list
	return repeated_list

def cyc_chunk(start_tile, end_tile):
	total_tiles = SNAKE_TOTAL_TILES
	neighbor_table = SNAKE_NEIGHBORS_PADDED
	corner_table = SNAKE_CORNER_NEIGHBORS
	all_dirs = ALL_DIRECTIONS
	turn_dir_indices = ((3, 0, 1), (0, 1, 2), (1, 2, 3), (2, 3, 0))
	edges_per_tile = []
	next_loop_dirs = []
	longest_jump_dists = []
	longest_jump_dirs = []
	shortest_jump_dists = []
	shortest_jump_dirs = []
	for tile_index in range(start_tile, end_tile):
		tile_neighbors = neighbor_table[tile_index]
		sorted_moves = []
		for dir_index in range(4):
			neighbor_tile = tile_neighbors[dir_index]
			if neighbor_tile < 256:
				loop_jump = neighbor_tile - tile_index
				if loop_jump < 0:
					loop_jump += total_tiles
				insert_pos = len(sorted_moves)
				sorted_moves.append((loop_jump, all_dirs[dir_index], neighbor_tile, dir_index))
				while insert_pos > 0 and sorted_moves[insert_pos][0] > sorted_moves[insert_pos - 1][0]:
					prev_pos = insert_pos - 1
					sorted_moves[insert_pos], sorted_moves[prev_pos] = sorted_moves[prev_pos], sorted_moves[insert_pos]
					insert_pos = prev_pos
				if loop_jump == 1:
					next_loop_dirs.append(all_dirs[dir_index])
		tile_edges = []
		max_jump_dist = 1000000
		max_jump_dir = 0
		min_jump_dist = 1000000
		min_jump_dir = 0
		for jump_dist, move_dir, target_tile, move_dir_index in sorted_moves:
			left_dir_index, straight_dir_index, right_dir_index = turn_dir_indices[move_dir_index]
			target_neighbors = neighbor_table[target_tile]
			target_corners = corner_table[target_tile]
			tile_edges.append((jump_dist, target_tile, move_dir, target_neighbors[left_dir_index], target_neighbors[straight_dir_index], target_neighbors[right_dir_index], target_corners[left_dir_index], target_corners[straight_dir_index]))
			if jump_dist != 1 and jump_dist != total_tiles - 1:
				if max_jump_dist == 1000000:
					max_jump_dist = jump_dist
					max_jump_dir = move_dir
				min_jump_dist = jump_dist
				min_jump_dir = move_dir
		edges_per_tile.append(tile_edges)
		if max_jump_dist == min_jump_dist:
			max_jump_dist = 256
		longest_jump_dists.append(max_jump_dist)
		longest_jump_dirs.append(max_jump_dir)
		shortest_jump_dists.append(min_jump_dist)
		shortest_jump_dirs.append(min_jump_dir)
	return [next_loop_dirs, longest_jump_dists, longest_jump_dirs, shortest_jump_dists, shortest_jump_dirs, edges_per_tile]

def cyc_tables(a, b):
	if a >= 5:
		dg = a - 5
		hp = None
		if not dg:
			hp = spawn_drone(dino_mk_pxy, 0)
		h1 = spawn_drone(dino_mk_tbl, 1, dg, 1)
		h0b = spawn_drone(dino_mk_tbl, 0, dg, 2)
		t0 = dino_mk_tbl(0, dg, 0)
		if h0b != None:
			t0 += wait_for(h0b)
		else:
			t0 += dino_mk_tbl(0, dg, 2)
		if h1 != None:
			t0 += wait_for(h1)
		else:
			t0 += dino_mk_tbl(1, dg, 1)
		if not dg:
			if hp != None:
				return (t0, wait_for(hp))
			return (t0, dino_mk_pxy(0))
		return t0
	if a >= 3:
		lo_lp, n_lp, base_r = b
		hi_lp = lo_lp + n_lp
		base_u = lo_lp * 256
		n = [None]
		for iter_idx in range(8):
			n += n
		out = n + n
		for iter_idx in range(n_lp):
			out += n
		out.append(None)
		nm = SNAKE_EMPTY_DIR_LIST
		d_off = 2 * (a - 3)
		nxt_e = None
		if a == 3:
			for lp in range(hi_lp, lo_lp - 1, -1):
				b0 = lp * 256
				off = b0 - base_u
				for ii, d_nx, u1, sd2, swm, d_sw2, st2, sd1, d_sw1, st1, kg2, ksw2, i2, i3 in base_r:
					nxt_e = (nm, d_nx, u1 + b0, sd2 + b0, swm + b0, d_sw2, st2 + b0, sd1 + b0, d_sw1, st1 + b0, kg2 + b0, ksw2 + b0, nxt_e, out[off + i2], out[off + i3])
					out[off + ii] = nxt_e
		else:
			for lp in range(hi_lp, lo_lp - 1, -1):
				b0 = lp * 256
				b2 = b0 + 2
				off = b0 - base_u
				for ii, d_nx, u1, sd2, swm, d_sw2, st2, sd1, d_sw1, st1, kg2, ksw2, i2, i3 in base_r:
					nxt_e = (nm, d_nx, u1 + b0, sd2 + b2, swm + b2, d_sw2, st2 + b0, sd1 + b2, d_sw1, st1 + b0, 0, 0, nxt_e, out[off + i2], out[off + i3])
					out[off + ii] = nxt_e
		return out[:n_lp * 256]
	if a == 2:
		nbd = ([], [], [], [])
		nv = []
		anv = nv.append
		a0, a1, a2, a3 = nbd[0].append, nbd[1].append, nbd[2].append, nbd[3].append
		for e0, e1, e2, e3 in SNAKE_NEIGHBORS_PADDED:
			a0(e0)
			a1(e1)
			a2(e2)
			a3(e3)
			loc_r = []
			if e0 < 256:
				loc_r.append(e0)
			if e1 < 256:
				loc_r.append(e1)
			if e2 < 256:
				loc_r.append(e2)
			if e3 < 256:
				loc_r.append(e3)
			anv(loc_r)
		pxy = []
		apxy = pxy.append
		px = SNAKE_TILE_X_LIST
		py = SNAKE_TILE_Y_LIST
		for loc_i in range(256):
			apxy((px[loc_i], py[loc_i]))
		return (nv, nbd, pxy)
	S = SNAKE_TOTAL_TILES
	q = S // 8
	hcs = []
	for a0, b0 in ((q, 2 * q), (2 * q, 3 * q), (3 * q, 4 * q), (4 * q, 5 * q), (5 * q, 6 * q), (6 * q, 7 * q), (7 * q, S)):
		hcs.append((spawn_drone(cyc_chunk, a0, b0), a0, b0))
	cs = [cyc_chunk(0, q)]
	for hc, a0, b0 in hcs:
		if hc != None:
			cs.append(wait_for(hc))
		else:
			cs.append(cyc_chunk(a0, b0))
	nx, d1, w1, d2, w2, ed = [], [], [], [], [], []
	for c in cs:
		nx += c[0]
		d1 += c[1]
		w1 += c[2]
		d2 += c[3]
		w2 += c[4]
		ed += c[5]
	g = [0]
	for iter_idx in range(8):
		g += g
	m = 1000000
	for q in range(2 * S - 1, -1, -1):
		i = q % S
		m += 1
		if d2[i] < m:
			m = d2[i]
		g[i] = m
	s8 = [256]
	for iter_idx in range(3):
		s8 += s8
	sw = s8 + []
	for r in range(7):
		b0 = 231 - 32 * r
		sw += (b0, b0 - 1, b0 - 2, b0 - 3, b0 - 4, b0 - 5, b0 - 6, 241, b0 - 8, 247, 246, 245, 244, 243, 242, 256)
	sw += s8
	swm = sw + sw
	base_r = []
	br_a = base_r.append
	for loc_i in range(255, -1, -1):
		st2 = loc_i + d2[loc_i]
		i2 = st2
		if i2 >= 512:
			i2 = 512
		st1 = loc_i + d1[loc_i]
		i3 = st1
		if i3 >= 512:
			i3 = 512
		swi = loc_i + swm[loc_i]
		br_a((loc_i, nx[loc_i], loc_i + 1, st2 - 256, swi - 256, w2[loc_i], st2, st1 - 256, w1[loc_i], st1, loc_i + g[loc_i], swi, i2, i3))
	z0 = [None]
	for iter_idx in range(8):
		z0 += z0
	ut = [z0, z0 + []]
	hs = []
	for k in (3, 4):
		for a0, nl in ((1, 4), (5, 4), (9, 3)):
			if k == 3 and a0 == 1:
				continue
			hs.append((k, a0, nl, spawn_drone(cyc_tables, k, (a0, nl, base_r))))
	ut[0] += cyc_tables(3, (1, 4, base_r))
	nx_m = cyc_rep([nx[255]] + nx[:255])
	nx_m.append(nx[255])
	for k, a0, nl, h in hs:
		if h:
			ut[k - 3] += wait_for(h)
		else:
			ut[k - 3] += cyc_tables(k, (a0, nl, base_r))
	u_tab, u_tab_d = ut
	o = [-1]
	s = [-258]
	loc_b = [-5]
	for iter_idx in range(8):
		o += o
		s += s
		loc_b += loc_b
	o2 = o + [1000000000]
	o.append(1000000000)
	s.append(1000000000)
	loc_b.append(-5)
	dre = []
	idx = SNAKE_LOOP_INDEX_GRID
	for y in range(16):
		loc_r = []
		for x in range(16):
			loc_r.append(idx[x][y])
		dre.append(loc_r)
	dch = []
	dca = []
	ach = dch.append
	aca = dca.append
	loc_px = SNAKE_TILE_X_LIST
	loc_py = SNAKE_TILE_Y_LIST
	nb2 = SNAKE_NEIGHBORS_PADDED
	for loc_i in range(256):
		x = loc_px[loc_i]
		y = loc_py[loc_i]
		dhy = dre[y]
		if loc_i < 128:
			ry = y + 1
			ryo = ry <= 15
			dry = None
			ihr = 0
			if ryo:
				dry = dre[ry]
				ihr = dry[x]
			ach((x, y, 0, ry, ryo, 2, 0, 0, 7, ihr, nb2[loc_i], loc_i + 8, dhy, dry))
			aca((x, y, 0, 8 * y, y > 0))
		else:
			ry = y - 1
			ryo = ry >= 0
			dry = None
			ihr = 0
			if ryo:
				dry = dre[ry]
				ihr = dry[x]
			ach((x, y, 1, ry, ryo, 0, 2, 8, 15, ihr, nb2[loc_i], loc_i + 8, dhy, dry))
			aca((x, y, 1, 248 - 8 * y, y < 15))
	return [u_tab, nx_m, None, None, ed, u_tab_d, [[o, o2], [s, loc_b], dch, dca]]

SNAKE_BACKGROUND_STARTED_FLAG = [False]

SNAKE_SETUP_WORKER_DRONES = None

def dino_mk_tbl(half, diag, part):
	h2 = None
	if part == 1:
		h2 = spawn_drone(dino_mk_tbl, half, diag, 2)
	p = SNAKE_LOOP_INDEX_GRID
	c0 = []
	if half:
		for x in (15, 14, 13, 12, 11, 10, 9, 8):
			c0.append((p[x], p[x + 1], p[x - 1]))
		if part == 2:
			ys = range(7, -1, -1)
		else:
			ys = range(15, 7, -1)
	else:
		for x in (7, 6, 5, 4, 3, 2, 1, 0):
			c0.append((p[x], p[x + 1], p[x - 1]))
		if part == 2:
			ys = range(8, 16)
		else:
			ys = range(8)
	c1 = (c0[7], c0[6], c0[5], c0[4], c0[3], c0[2], c0[1], c0[0])
	out = []
	ap = out.append
	if diag:
		for y in ys:
			cs = c0
			if y % 2:
				cs = c1
			yp = y + 1
			ym = y - 1
			for px, pp, pm in cs:
				ap((pp[yp], pp[ym], pm[ym], pm[yp]))
	else:
		for y in ys:
			cs = c0
			if y % 2:
				cs = c1
			yp = y + 1
			ym = y - 1
			for px, pp, pm in cs:
				ap((px[yp], pp[y], px[ym], pm[y]))
	if part == 1:
		if h2 != None:
			out += wait_for(h2)
		else:
			out += dino_mk_tbl(half, diag, 2)
	return out

def dino_mk_pxy(mode=0):
	if mode == 0:
		hz = spawn_drone(dino_mk_pxy, 1)
		a = [7, 6, 5, 4, 3, 2, 1, 0, 0, 1, 2, 3, 4, 5, 6, 7]
		c = [8, 9, 10, 11, 12, 13, 14, 15, 15, 14, 13, 12, 11, 10, 9, 8]
		for iter_idx in range(3):
			a += a
			c += c
		a += c
		PY = []
		for y in range(16):
			PY += (y, y, y, y, y, y, y, y)
		for y in range(15, -1, -1):
			PY += (y, y, y, y, y, y, y, y)
		if hz != None:
			o, z, b = wait_for(hz)
		else:
			o, z, b = dino_mk_pxy(1)
		return (a, PY, o, SNAKE_EMPTY_DIR_LIST, z, b)
	z = [0, 0, 0, 0, 0, 0, 0, 0]
	o = [-258, -258, -258, -258, -258, -258, -258, -258]
	b = [-5, -5, -5, -5, -5, -5, -5, -5]
	for iter_idx in range(5):
		z += z
		o += o
		b += b
	o.append(1000000000)
	z.append(0)
	b.append(-5)
	return (o, z, b)

def dino_wait_setup():
	global SNAKE_SETUP_WORKER_DRONES
	global SNAKE_NEIGHBORS_PADDED
	global SNAKE_CORNER_NEIGHBORS
	global SNAKE_TILE_X_LIST
	global SNAKE_TILE_Y_LIST
	global SNAKE_TILE_OCCUPIED_UNTIL
	global SNAKE_VISITED_HISTORY
	global SNAKE_FLOOD_VISITED_STAMP
	global SNAKE_BLOCKED_TILE_STAMP
	if SNAKE_SETUP_WORKER_DRONES != None:
		neighbor_setup_drone, corner_setup_drone = SNAKE_SETUP_WORKER_DRONES
		SNAKE_SETUP_WORKER_DRONES = None
		if neighbor_setup_drone != None:
			SNAKE_NEIGHBORS_PADDED, coord_and_state_tables = wait_for(neighbor_setup_drone)
		else:
			SNAKE_NEIGHBORS_PADDED, coord_and_state_tables = cyc_tables(5, 0)
		SNAKE_TILE_X_LIST, SNAKE_TILE_Y_LIST, SNAKE_TILE_OCCUPIED_UNTIL, SNAKE_VISITED_HISTORY, SNAKE_FLOOD_VISITED_STAMP, SNAKE_BLOCKED_TILE_STAMP = coord_and_state_tables
		if corner_setup_drone != None:
			SNAKE_CORNER_NEIGHBORS = wait_for(corner_setup_drone)
		else:
			SNAKE_CORNER_NEIGHBORS = cyc_tables(6, 0)

def dino_setup():
	global SNAKE_BOARD_SIZE
	global SNAKE_TOTAL_TILES
	global SNAKE_LOOP_INDEX_GRID
	global SNAKE_TILE_X_LIST
	global SNAKE_TILE_Y_LIST
	global SNAKE_TILE_OCCUPIED_UNTIL
	global SNAKE_VISITED_HISTORY
	global SNAKE_NEIGHBORS_PADDED
	global SNAKE_CORNER_NEIGHBORS
	global SNAKE_DIR_PRIORITY_ORDERS
	global SNAKE_FLOOD_VISITED_STAMP
	global SNAKE_BLOCKED_TILE_STAMP
	global SNAKE_BACKGROUND_TABLES_DRONE
	SNAKE_BOARD_SIZE = get_world_size()
	SNAKE_TOTAL_TILES = SNAKE_BOARD_SIZE * SNAKE_BOARD_SIZE
	# the tables below for 16x16, written out (the loops cost ~1.4 s of the main drone)
	global SNAKE_SETUP_WORKER_DRONES
	SNAKE_LOOP_INDEX_GRID = ((7,8,23,24,39,40,55,56,71,72,87,88,103,104,119,120,256),(6,9,22,25,38,41,54,57,70,73,86,89,102,105,118,121,256),(5,10,21,26,37,42,53,58,69,74,85,90,101,106,117,122,256),(4,11,20,27,36,43,52,59,68,75,84,91,100,107,116,123,256),(3,12,19,28,35,44,51,60,67,76,83,92,99,108,115,124,256),(2,13,18,29,34,45,50,61,66,77,82,93,98,109,114,125,256),(1,14,17,30,33,46,49,62,65,78,81,94,97,110,113,126,256),(0,15,16,31,32,47,48,63,64,79,80,95,96,111,112,127,256),(255,240,239,224,223,208,207,192,191,176,175,160,159,144,143,128,256),(254,241,238,225,222,209,206,193,190,177,174,161,158,145,142,129,256),(253,242,237,226,221,210,205,194,189,178,173,162,157,146,141,130,256),(252,243,236,227,220,211,204,195,188,179,172,163,156,147,140,131,256),(251,244,235,228,219,212,203,196,187,180,171,164,155,148,139,132,256),(250,245,234,229,218,213,202,197,186,181,170,165,154,149,138,133,256),(249,246,233,230,217,214,201,198,185,182,169,166,153,150,137,134,256),(248,247,232,231,216,215,200,199,184,183,168,167,152,151,136,135,256),(256,256,256,256,256,256,256,256,256,256,256,256,256,256,256,256,256))
	SNAKE_SETUP_WORKER_DRONES = (spawn_drone(cyc_tables, 5, 0), spawn_drone(cyc_tables, 6, 0))
	SNAKE_DIR_PRIORITY_ORDERS = ((1,0,2,3),(0,1,3,2),(1,2,0,3),(2,1,3,0),(1,0,2,3),(1,0,2,3),(3,0,2,1),(0,3,1,2),(3,2,0,1),(2,3,1,0),(3,0,2,1),(3,0,2,1),(0,1,3,2),(0,1,3,2),(2,1,3,0),(2,1,3,0),(0,1,2,3),(0,1,2,3))
	SNAKE_BACKGROUND_STARTED_FLAG[0] = False

SNAKE_EMPTY_DIR_LIST = []

def a1(head_tile, first_open_tile, tail_free_step, needed_free_tiles):
	return alive_f({head_tile, first_open_tile}, [first_open_tile], tail_free_step, needed_free_tiles, 1)

def a2(head_tile, first_open_tile, second_open_tile, tail_free_step, needed_free_tiles):
	return alive_f({head_tile, first_open_tile, second_open_tile}, [first_open_tile, second_open_tile], tail_free_step, needed_free_tiles, 2)

def a3(head_tile, first_open_tile, second_open_tile, third_open_tile, tail_free_step, needed_free_tiles):
	return alive_f({head_tile, first_open_tile, second_open_tile, third_open_tile}, [first_open_tile, second_open_tile, third_open_tile], tail_free_step, needed_free_tiles, 3)

def chk(head_tile, tail_free_step, needed_free_tiles):
	head_neighbors = SNAKE_NEIGHBORS_PADDED[head_tile]
	north_tile, east_tile, south_tile, west_tile = head_neighbors
	body_step_table = SNAKE_TILE_OCCUPIED_UNTIL
	if body_step_table[north_tile] >= tail_free_step:
		if body_step_table[east_tile] >= tail_free_step:
			if body_step_table[south_tile] >= tail_free_step:
				if body_step_table[west_tile] < tail_free_step:
					return a1(head_tile, west_tile, tail_free_step, needed_free_tiles)
			elif body_step_table[west_tile] >= tail_free_step:
				return a1(head_tile, south_tile, tail_free_step, needed_free_tiles)
			else:
				northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
				if body_step_table[southwest_tile] < tail_free_step:
					return SNAKE_EMPTY_DIR_LIST
				return sides2(head_tile, south_tile, west_tile, tail_free_step, needed_free_tiles)
		elif body_step_table[south_tile] >= tail_free_step:
			if body_step_table[west_tile] >= tail_free_step:
				return a1(head_tile, east_tile, tail_free_step, needed_free_tiles)
			return sides2(head_tile, east_tile, west_tile, tail_free_step, needed_free_tiles)
		elif body_step_table[west_tile] >= tail_free_step:
			northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
			if body_step_table[southeast_tile] < tail_free_step:
				return SNAKE_EMPTY_DIR_LIST
			return sides2(head_tile, east_tile, south_tile, tail_free_step, needed_free_tiles)
		else:
			northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
			if body_step_table[southeast_tile] < tail_free_step:
				if body_step_table[southwest_tile] < tail_free_step:
					return SNAKE_EMPTY_DIR_LIST
	elif body_step_table[east_tile] >= tail_free_step:
		if body_step_table[south_tile] >= tail_free_step:
			if body_step_table[west_tile] >= tail_free_step:
				return a1(head_tile, north_tile, tail_free_step, needed_free_tiles)
			northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
			if body_step_table[northwest_tile] < tail_free_step:
				return SNAKE_EMPTY_DIR_LIST
			return sides2(head_tile, north_tile, west_tile, tail_free_step, needed_free_tiles)
		if body_step_table[west_tile] >= tail_free_step:
			return sides2(head_tile, north_tile, south_tile, tail_free_step, needed_free_tiles)
		northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
		if body_step_table[southwest_tile] < tail_free_step:
			if body_step_table[northwest_tile] < tail_free_step:
				return SNAKE_EMPTY_DIR_LIST
	elif body_step_table[south_tile] >= tail_free_step:
		if body_step_table[west_tile] >= tail_free_step:
			northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
			if body_step_table[northeast_tile] < tail_free_step:
				return SNAKE_EMPTY_DIR_LIST
			return sides2(head_tile, north_tile, east_tile, tail_free_step, needed_free_tiles)
		northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
		if body_step_table[northwest_tile] < tail_free_step:
			if body_step_table[northeast_tile] < tail_free_step:
				return SNAKE_EMPTY_DIR_LIST
	elif body_step_table[west_tile] >= tail_free_step:
		northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
		if body_step_table[northeast_tile] < tail_free_step:
			if body_step_table[southeast_tile] < tail_free_step:
				return SNAKE_EMPTY_DIR_LIST
	return sides(head_tile, head_neighbors, tail_free_step, needed_free_tiles)

def chk_plan(head_tile, tail_free_step, needed_free_tiles):
	head_neighbors = SNAKE_NEIGHBORS_PADDED[head_tile]
	north_tile, east_tile, south_tile, west_tile = head_neighbors
	body_step_table = SNAKE_TILE_OCCUPIED_UNTIL
	if body_step_table[north_tile] >= tail_free_step:
		if body_step_table[east_tile] >= tail_free_step:
			if body_step_table[south_tile] >= tail_free_step:
				if body_step_table[west_tile] < tail_free_step:
					return a1(head_tile, west_tile, tail_free_step, needed_free_tiles)
			elif body_step_table[west_tile] >= tail_free_step:
				return a1(head_tile, south_tile, tail_free_step, needed_free_tiles)
			else:
				northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
				if body_step_table[southwest_tile] < tail_free_step:
					return a2(head_tile, south_tile, west_tile, tail_free_step, needed_free_tiles)
				return sides2(head_tile, south_tile, west_tile, tail_free_step, needed_free_tiles)
		elif body_step_table[south_tile] >= tail_free_step:
			if body_step_table[west_tile] >= tail_free_step:
				return a1(head_tile, east_tile, tail_free_step, needed_free_tiles)
			return sides2(head_tile, east_tile, west_tile, tail_free_step, needed_free_tiles)
		elif body_step_table[west_tile] >= tail_free_step:
			northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
			if body_step_table[southeast_tile] < tail_free_step:
				return a2(head_tile, east_tile, south_tile, tail_free_step, needed_free_tiles)
			return sides2(head_tile, east_tile, south_tile, tail_free_step, needed_free_tiles)
		else:
			northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
			if body_step_table[southeast_tile] < tail_free_step:
				if body_step_table[southwest_tile] < tail_free_step:
					return a3(head_tile, east_tile, south_tile, west_tile, tail_free_step, needed_free_tiles)
	elif body_step_table[east_tile] >= tail_free_step:
		if body_step_table[south_tile] >= tail_free_step:
			if body_step_table[west_tile] >= tail_free_step:
				return a1(head_tile, north_tile, tail_free_step, needed_free_tiles)
			northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
			if body_step_table[northwest_tile] < tail_free_step:
				return a2(head_tile, north_tile, west_tile, tail_free_step, needed_free_tiles)
			return sides2(head_tile, north_tile, west_tile, tail_free_step, needed_free_tiles)
		if body_step_table[west_tile] >= tail_free_step:
			return sides2(head_tile, north_tile, south_tile, tail_free_step, needed_free_tiles)
		northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
		if body_step_table[southwest_tile] < tail_free_step:
			if body_step_table[northwest_tile] < tail_free_step:
				return a3(head_tile, north_tile, south_tile, west_tile, tail_free_step, needed_free_tiles)
	elif body_step_table[south_tile] >= tail_free_step:
		if body_step_table[west_tile] >= tail_free_step:
			northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
			if body_step_table[northeast_tile] < tail_free_step:
				return a2(head_tile, north_tile, east_tile, tail_free_step, needed_free_tiles)
			return sides2(head_tile, north_tile, east_tile, tail_free_step, needed_free_tiles)
		northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
		if body_step_table[northwest_tile] < tail_free_step:
			if body_step_table[northeast_tile] < tail_free_step:
				return a3(head_tile, north_tile, east_tile, west_tile, tail_free_step, needed_free_tiles)
	elif body_step_table[west_tile] >= tail_free_step:
		northeast_tile, southeast_tile, southwest_tile, northwest_tile = SNAKE_CORNER_NEIGHBORS[head_tile]
		if body_step_table[northeast_tile] < tail_free_step:
			if body_step_table[southeast_tile] < tail_free_step:
				return a3(head_tile, north_tile, east_tile, south_tile, tail_free_step, needed_free_tiles)
	return sides(head_tile, head_neighbors, tail_free_step, needed_free_tiles)

SNAKE_FLOOD_STAMP_STEP = 0

def alive_f(visited_tiles, search_frontier, tail_free_step, needed_free_tiles, initial_open_count):
	is_narrow_check = needed_free_tiles < 0
	if is_narrow_check:
		needed_free_tiles = -needed_free_tiles
	neighbor_lists = SNAKE_TILE_NEIGHBORS
	body_step_table = SNAKE_TILE_OCCUPIED_UNTIL
	mark_visited = visited_tiles.add
	remaining_needed = needed_free_tiles - initial_open_count
	vacated_step_limit = tail_free_step
	while search_frontier:
		vacated_step_limit += 1
		next_frontier = []
		append_next = next_frontier.append
		for current_tile in search_frontier:
			for neighbor_tile in neighbor_lists[current_tile]:
				if neighbor_tile not in visited_tiles:
					tile_body_step = body_step_table[neighbor_tile]
					if tile_body_step < tail_free_step:
						mark_visited(neighbor_tile)
						remaining_needed -= 1
						if not remaining_needed:
							if not is_narrow_check:
								return SNAKE_EMPTY_DIR_LIST
							if len(search_frontier) > 2:
								return SNAKE_EMPTY_DIR_LIST
							if needed_free_tiles >= 24:
								return SNAKE_EMPTY_DIR_LIST
							remaining_needed = 24 - needed_free_tiles
							needed_free_tiles = 24
						append_next(neighbor_tile)
					elif tile_body_step < vacated_step_limit:
						return SNAKE_EMPTY_DIR_LIST
		search_frontier = next_frontier
	return None

def sides2(head_tile, first_side_tile, second_side_tile, tail_free_step, needed_free_tiles):
	is_narrow_check = needed_free_tiles < 0
	if is_narrow_check:
		needed_free_tiles = -needed_free_tiles
	neighbor_lists = SNAKE_TILE_NEIGHBORS
	body_step_table = SNAKE_TILE_OCCUPIED_UNTIL
	side0_visited = {head_tile, first_side_tile}
	side1_visited = {head_tile, second_side_tile}
	mark_side0_visited = side0_visited.add
	mark_side1_visited = side1_visited.add
	side0_frontier = [first_side_tile]
	side1_frontier = [second_side_tile]
	side0_area = 1
	side1_area = 1
	side0_state = 0
	side1_state = 0
	vacated_step_limit = tail_free_step - 1
	while True:
		vacated_step_limit += 1
		if not side0_state:
			next_frontier = []
			append_next = next_frontier.append
			side0_target_area = needed_free_tiles
			if is_narrow_check:
				if len(side0_frontier) <= 2:
					side0_target_area = 24
			side0_remaining = side0_target_area - side0_area
			for current_tile in side0_frontier:
				for neighbor_tile in neighbor_lists[current_tile]:
					if neighbor_tile not in side0_visited:
						tile_body_step = body_step_table[neighbor_tile]
						if tile_body_step < tail_free_step:
							if neighbor_tile not in side1_visited:
								mark_side0_visited(neighbor_tile)
								side0_remaining -= 1
								if not side0_remaining:
									side0_state = 1
									if side1_state:
										if side1_state == 1:
											return SNAKE_EMPTY_DIR_LIST
										return (second_side_tile,)
									break
								append_next(neighbor_tile)
							else:
								if side1_state == 1:
									return SNAKE_EMPTY_DIR_LIST
								if side0_target_area - side0_remaining + side1_area >= needed_free_tiles:
									return SNAKE_EMPTY_DIR_LIST
								if is_narrow_check:
									return a2(head_tile, first_side_tile, second_side_tile, tail_free_step, -needed_free_tiles)
								return a2(head_tile, first_side_tile, second_side_tile, tail_free_step, needed_free_tiles)
						elif tile_body_step < vacated_step_limit:
							side0_state = 1
							if side1_state:
								if side1_state == 1:
									return SNAKE_EMPTY_DIR_LIST
								return (second_side_tile,)
							break
				if side0_state:
					break
			if not side0_state:
				if not next_frontier:
					side0_state = 2
					if side1_state:
						if side1_state == 1:
							return (first_side_tile,)
						return None
				else:
					side0_area = side0_target_area - side0_remaining
					side0_frontier = next_frontier
					if is_narrow_check:
						if side0_area >= needed_free_tiles:
							if len(next_frontier) > 2:
								side0_state = 1
								if side1_state:
									if side1_state == 1:
										return SNAKE_EMPTY_DIR_LIST
									return (second_side_tile,)
		if not side1_state:
			next_frontier = []
			append_next = next_frontier.append
			side1_target_area = needed_free_tiles
			if is_narrow_check:
				if len(side1_frontier) <= 2:
					side1_target_area = 24
			side1_remaining = side1_target_area - side1_area
			for current_tile in side1_frontier:
				for neighbor_tile in neighbor_lists[current_tile]:
					if neighbor_tile not in side1_visited:
						tile_body_step = body_step_table[neighbor_tile]
						if tile_body_step < tail_free_step:
							if neighbor_tile not in side0_visited:
								mark_side1_visited(neighbor_tile)
								side1_remaining -= 1
								if not side1_remaining:
									side1_state = 1
									if side0_state:
										if side0_state == 1:
											return SNAKE_EMPTY_DIR_LIST
										return (first_side_tile,)
									break
								append_next(neighbor_tile)
							else:
								if side0_state == 1:
									return SNAKE_EMPTY_DIR_LIST
								if side0_area + side1_target_area - side1_remaining >= needed_free_tiles:
									return SNAKE_EMPTY_DIR_LIST
								if is_narrow_check:
									return a2(head_tile, first_side_tile, second_side_tile, tail_free_step, -needed_free_tiles)
								return a2(head_tile, first_side_tile, second_side_tile, tail_free_step, needed_free_tiles)
						elif tile_body_step < vacated_step_limit:
							side1_state = 1
							if side0_state:
								if side0_state == 1:
									return SNAKE_EMPTY_DIR_LIST
								return (first_side_tile,)
							break
				if side1_state:
					break
			if not side1_state:
				if not next_frontier:
					side1_state = 2
					if side0_state:
						if side0_state == 1:
							return (second_side_tile,)
						return None
				else:
					side1_area = side1_target_area - side1_remaining
					side1_frontier = next_frontier
					if is_narrow_check:
						if side1_area >= needed_free_tiles:
							if len(next_frontier) > 2:
								side1_state = 1
								if side0_state:
									if side0_state == 1:
										return SNAKE_EMPTY_DIR_LIST
									return (first_side_tile,)

def sides(head_tile, head_neighbors, tail_free_step, needed_free_tiles):
	neighbor_lists = SNAKE_TILE_NEIGHBORS
	body_step_table = SNAKE_TILE_OCCUPIED_UNTIL
	open_sides = []
	append_open_side = open_sides.append
	for neighbor_tile in head_neighbors:
		if body_step_table[neighbor_tile] < tail_free_step:
			append_open_side(neighbor_tile)
	open_side_count = len(open_sides)
	if not open_side_count:
		for neighbor_tile in head_neighbors:
			if body_step_table[neighbor_tile] < tail_free_step + 1:
				return SNAKE_EMPTY_DIR_LIST
		return None
	if open_side_count == 2:
		first_side_tile, second_side_tile = open_sides
		return sides2(head_tile, first_side_tile, second_side_tile, tail_free_step, needed_free_tiles)
	is_narrow_check = needed_free_tiles < 0
	if is_narrow_check:
		needed_free_tiles = -needed_free_tiles
	global SNAKE_FLOOD_STAMP_STEP
	SNAKE_FLOOD_STAMP_STEP += 4
	visit_stamp = SNAKE_FLOOD_STAMP_STEP
	visited_table = SNAKE_FLOOD_VISITED_STAMP
	visited_table[head_tile] = visit_stamp
	side_frontiers = []
	side_stamps = []
	side_groups = []
	group_area_counts = []
	group_states = []
	append_frontier = side_frontiers.append
	append_stamp = side_stamps.append
	append_group = side_groups.append
	append_area_count = group_area_counts.append
	append_group_state = group_states.append
	for side_index in range(open_side_count):
		neighbor_tile = open_sides[side_index]
		visited_table[neighbor_tile] = visit_stamp + side_index + 1
		append_frontier([neighbor_tile])
		append_stamp(visit_stamp + side_index + 1)
		append_group(side_index)
		append_area_count(1)
		append_group_state(0)
	active_group_count = open_side_count
	vacated_step_limit = tail_free_step - 1
	has_active_group = True
	while has_active_group:
		vacated_step_limit += 1
		for side_index in range(open_side_count):
			group_id = side_groups[side_index]
			if not group_states[group_id]:
				side_frontier = side_frontiers[side_index]
				if side_frontier:
					own_stamp = side_stamps[side_index]
					next_frontier = []
					append_next = next_frontier.append
					for current_tile in side_frontier:
						for neighbor_tile in neighbor_lists[current_tile]:
							seen_stamp = visited_table[neighbor_tile]
							if seen_stamp != own_stamp:
								if seen_stamp < visit_stamp:
									tile_body_step = body_step_table[neighbor_tile]
									if tile_body_step < tail_free_step:
										visited_table[neighbor_tile] = own_stamp
										append_next(neighbor_tile)
									elif tile_body_step < vacated_step_limit:
										group_states[group_id] = 1
										if active_group_count == 1:
											return SNAKE_EMPTY_DIR_LIST
								elif seen_stamp != visit_stamp:
									other_group_id = side_groups[seen_stamp - visit_stamp - 1]
									if other_group_id != group_id:
										for merge_index in range(open_side_count):
											if side_groups[merge_index] == other_group_id:
												side_groups[merge_index] = group_id
										group_area_counts[group_id] += group_area_counts[other_group_id]
										if group_states[other_group_id] == 1:
											group_states[group_id] = 1
										active_group_count -= 1
										if active_group_count == 1:
											if group_states[group_id] == 1:
												return SNAKE_EMPTY_DIR_LIST
											if group_area_counts[group_id] + len(next_frontier) >= needed_free_tiles:
												return SNAKE_EMPTY_DIR_LIST
					group_area_counts[group_id] += len(next_frontier)
					if active_group_count == 1:
						if group_area_counts[group_id] >= needed_free_tiles:
							return SNAKE_EMPTY_DIR_LIST
					side_frontiers[side_index] = next_frontier
		has_active_group = False
		for group_id in range(open_side_count):
			if not group_states[group_id]:
				if side_groups[group_id] == group_id:
					group_is_safe = False
					if group_area_counts[group_id] >= needed_free_tiles:
						if not is_narrow_check:
							group_is_safe = True
						elif group_area_counts[group_id] >= 24:
							group_is_safe = True
						elif len(side_frontiers[group_id]) > 2:
							group_is_safe = True
					if group_is_safe:
						group_states[group_id] = 1
					else:
						group_has_frontier = False
						for merge_index in range(open_side_count):
							if side_groups[merge_index] == group_id:
								if side_frontiers[merge_index]:
									group_has_frontier = True
									break
						if group_has_frontier:
							has_active_group = True
						else:
							group_states[group_id] = 2
	has_safe_side = False
	dead_end_tiles = []
	append_dead_end = dead_end_tiles.append
	for side_index in range(open_side_count):
		if group_states[side_groups[side_index]] == 2:
			append_dead_end(open_sides[side_index])
		else:
			has_safe_side = True
	if has_safe_side:
		return dead_end_tiles
	return None

def plan(head_tile, apple_x, apple_y, step_count, tail_free_step, needed_free_tiles, is_fast_mode=False):
	delta_x = apple_x - SNAKE_TILE_X_LIST[head_tile]
	delta_y = apple_y - SNAKE_TILE_Y_LIST[head_tile]
	horiz_dir_index = 1
	if delta_x < 0:
		horiz_dir_index = 3
		delta_x = -delta_x
	vert_dir_index = 0
	if delta_y < 0:
		vert_dir_index = 2
		delta_y = -delta_y
	if delta_x:
		if delta_y:
			if is_fast_mode:
				candidate_routes = [(horiz_dir_index, delta_x, vert_dir_index, delta_y, 0, 0), (vert_dir_index, delta_y, horiz_dir_index, delta_x, 0, 0)]
				append_route = candidate_routes.append
				if delta_y > 1:
					half_dist = delta_y // 2
					append_route((vert_dir_index, half_dist, horiz_dir_index, delta_x, vert_dir_index, delta_y - half_dist))
				if delta_x > 1:
					half_dist = delta_x // 2
					append_route((horiz_dir_index, half_dist, vert_dir_index, delta_y, horiz_dir_index, delta_x - half_dist))
				if delta_y > 2:
					append_route((vert_dir_index, 1, horiz_dir_index, delta_x, vert_dir_index, delta_y - 1))
				if delta_x > 2:
					append_route((horiz_dir_index, 1, vert_dir_index, delta_y, horiz_dir_index, delta_x - 1))
			else:
				candidate_routes = ((horiz_dir_index, delta_x, vert_dir_index, delta_y, 0, 0), (vert_dir_index, delta_y, horiz_dir_index, delta_x, 0, 0))
		else:
			candidate_routes = ((horiz_dir_index, delta_x, vert_dir_index, delta_y, 0, 0),)
	else:
		candidate_routes = ((vert_dir_index, delta_y, 0, 0, 0, 0),)
	neighbor_table = SNAKE_NEIGHBORS_PADDED
	head_neighbors = neighbor_table[head_tile]
	neighbors_by_dir = SNAKE_NEIGHBOR_DIRS
	body_step_table = SNAKE_TILE_OCCUPIED_UNTIL
	bad_tile_step = SNAKE_BLOCKED_TILE_STAMP
	all_dirs = ALL_DIRECTIONS
	check_room = needed_free_tiles
	if check_room > 14:
		if is_fast_mode:
			check_room = -14
		else:
			check_room = 14
	use_simple_check = 0 <= check_room <= 10
	next_tail_free_step = tail_free_step + 1
	extra_routes_built = is_fast_mode
	while True:
		for part1_dir, part1_steps, part2_dir, part2_steps, part3_dir, part3_steps in candidate_routes:
			first_tile = head_neighbors[part1_dir]
			if body_step_table[first_tile] >= tail_free_step:
				continue
			if bad_tile_step[first_tile] == step_count:
				continue
			sim_tile = first_tile
			sim_tail_limit = next_tail_free_step
			path_tiles = [first_tile]
			append_tile = path_tiles.append
			saved_body_steps = None
			route_clear = True
			if neighbors_by_dir:
				if part1_steps > 1:
					dir_or_dead_tiles = neighbors_by_dir[part1_dir]
					part_end_limit = tail_free_step + part1_steps
					for step_tail_limit in range(sim_tail_limit, part_end_limit):
						sim_tile = dir_or_dead_tiles[sim_tile]
						tile_body_step = body_step_table[sim_tile]
						if tile_body_step >= tail_free_step:
							if tile_body_step >= step_tail_limit:
								route_clear = False
								break
							if not saved_body_steps:
								saved_body_steps = []
							saved_body_steps.append((sim_tile, tile_body_step))
						append_tile(sim_tile)
					if not route_clear:
						continue
					sim_tail_limit = part_end_limit
				if part2_steps:
					dir_or_dead_tiles = neighbors_by_dir[part2_dir]
					part_end_limit = sim_tail_limit + part2_steps
					for step_tail_limit in range(sim_tail_limit, part_end_limit):
						sim_tile = dir_or_dead_tiles[sim_tile]
						tile_body_step = body_step_table[sim_tile]
						if tile_body_step >= tail_free_step:
							if tile_body_step >= step_tail_limit:
								route_clear = False
								break
							if not saved_body_steps:
								saved_body_steps = []
							saved_body_steps.append((sim_tile, tile_body_step))
						append_tile(sim_tile)
					if not route_clear:
						continue
					sim_tail_limit = part_end_limit
				if part3_steps:
					dir_or_dead_tiles = neighbors_by_dir[part3_dir]
					part_end_limit = sim_tail_limit + part3_steps
					for step_tail_limit in range(sim_tail_limit, part_end_limit):
						sim_tile = dir_or_dead_tiles[sim_tile]
						tile_body_step = body_step_table[sim_tile]
						if tile_body_step >= tail_free_step:
							if tile_body_step >= step_tail_limit:
								route_clear = False
								break
							if not saved_body_steps:
								saved_body_steps = []
							saved_body_steps.append((sim_tile, tile_body_step))
						append_tile(sim_tile)
					if not route_clear:
						continue
					sim_tail_limit = part_end_limit
			else:
				if part1_steps > 1:
					part_end_limit = tail_free_step + part1_steps
					for step_tail_limit in range(sim_tail_limit, part_end_limit):
						sim_tile = neighbor_table[sim_tile][part1_dir]
						tile_body_step = body_step_table[sim_tile]
						if tile_body_step >= tail_free_step:
							if tile_body_step >= step_tail_limit:
								route_clear = False
								break
							if not saved_body_steps:
								saved_body_steps = []
							saved_body_steps.append((sim_tile, tile_body_step))
						append_tile(sim_tile)
					if not route_clear:
						continue
					sim_tail_limit = part_end_limit
				if part2_steps:
					part_end_limit = sim_tail_limit + part2_steps
					for step_tail_limit in range(sim_tail_limit, part_end_limit):
						sim_tile = neighbor_table[sim_tile][part2_dir]
						tile_body_step = body_step_table[sim_tile]
						if tile_body_step >= tail_free_step:
							if tile_body_step >= step_tail_limit:
								route_clear = False
								break
							if not saved_body_steps:
								saved_body_steps = []
							saved_body_steps.append((sim_tile, tile_body_step))
						append_tile(sim_tile)
					if not route_clear:
						continue
					sim_tail_limit = part_end_limit
				if part3_steps:
					part_end_limit = sim_tail_limit + part3_steps
					for step_tail_limit in range(sim_tail_limit, part_end_limit):
						sim_tile = neighbor_table[sim_tile][part3_dir]
						tile_body_step = body_step_table[sim_tile]
						if tile_body_step >= tail_free_step:
							if tile_body_step >= step_tail_limit:
								route_clear = False
								break
							if not saved_body_steps:
								saved_body_steps = []
							saved_body_steps.append((sim_tile, tile_body_step))
						append_tile(sim_tile)
					if not route_clear:
						continue
					sim_tail_limit = part_end_limit
			sim_tail_limit -= 1
			sim_step = step_count
			for visited_tile in path_tiles:
				sim_step += 1
				body_step_table[visited_tile] = sim_step
			if use_simple_check:
				dir_or_dead_tiles = chk(sim_tile, sim_tail_limit, check_room)
			else:
				dir_or_dead_tiles = chk_plan(sim_tile, sim_tail_limit, check_room)
			if dir_or_dead_tiles != None:
				if dir_or_dead_tiles:
					arrival_step = sim_step
					for dead_tile in dir_or_dead_tiles:
						bad_tile_step[dead_tile] = arrival_step
				if is_fast_mode:
					return (path_tiles, all_dirs[part1_dir], part1_steps, all_dirs[part2_dir], part2_steps, all_dirs[part3_dir], part3_steps)
				path_dirs = []
				append_dir = path_dirs.append
				segment_dir = all_dirs[part1_dir]
				for step_index in range(part1_steps):
					append_dir(segment_dir)
				if part2_steps:
					segment_dir = all_dirs[part2_dir]
					for step_index in range(part2_steps):
						append_dir(segment_dir)
				if part3_steps:
					segment_dir = all_dirs[part3_dir]
					for step_index in range(part3_steps):
						append_dir(segment_dir)
				return (path_tiles, path_dirs)
			for visited_tile in path_tiles:
				body_step_table[visited_tile] = -258
			if saved_body_steps:
				for saved_tile, saved_step in saved_body_steps:
					body_step_table[saved_tile] = saved_step

		if extra_routes_built:
			return None
		extra_routes_built = True
		candidate_routes = []
		append_route = candidate_routes.append
		if delta_x:
			if delta_y:
				for split_steps in range(1, min(delta_y, 5)):
					append_route((vert_dir_index, split_steps, horiz_dir_index, delta_x, vert_dir_index, delta_y - split_steps))
				for split_steps in range(1, min(delta_x, 5)):
					append_route((horiz_dir_index, split_steps, vert_dir_index, delta_y, horiz_dir_index, delta_x - split_steps))
				opposite_vert_dir_index = (vert_dir_index + 2) % 4
				opposite_horiz_dir_index = (horiz_dir_index + 2) % 4
				for detour_steps in (1, 2):
					append_route((opposite_vert_dir_index, detour_steps, horiz_dir_index, delta_x, vert_dir_index, delta_y + detour_steps))
					append_route((vert_dir_index, delta_y + detour_steps, horiz_dir_index, delta_x, opposite_vert_dir_index, detour_steps))
					append_route((opposite_horiz_dir_index, detour_steps, vert_dir_index, delta_y, horiz_dir_index, delta_x + detour_steps))
					append_route((horiz_dir_index, delta_x + detour_steps, vert_dir_index, delta_y, opposite_horiz_dir_index, detour_steps))
			else:
				for detour_steps in (1, 2):
					append_route((0, detour_steps, horiz_dir_index, delta_x, 2, detour_steps))
					append_route((2, detour_steps, horiz_dir_index, delta_x, 0, detour_steps))
		elif delta_y:
			for detour_steps in (1, 2):
				append_route((1, detour_steps, vert_dir_index, delta_y, 3, detour_steps))
				append_route((3, detour_steps, vert_dir_index, delta_y, 1, detour_steps))

def carrots_for(carrot_goal):
	# make sure n carrots are on hand (seeds for pumpkins / sunflowers)
	while num_items(ITEM_CARROT) < carrot_goal:
		carrot_overshoot_mult = 2
		if num_unlocked(UNLOCK_CARROTS) >= 6:
			carrot_overshoot_mult = 1.4
			if get_world_size() >= 16:
				carrot_overshoot_mult = 1.0
		crop_goals = with_seeds({ITEM_CARROT: carrot_goal * carrot_overshoot_mult})
		world_size = get_world_size()
		if num_unlocked(UNLOCK_POLYCULTURE) and max_drones() > world_size:
			carrots_before = num_items(ITEM_CARROT)
			total_drones = min(max_drones(), world_size * world_size)
			spawn_node_v(0, total_drones, total_drones, (mixed_job, (crop_goals, crop_goals, {ITEM_CARROT: carrot_goal}), (False, False)))
			if num_items(ITEM_CARROT) == carrots_before and num_items(ITEM_POWER) < MIN_POWER_BEFORE_REFILL:
				power_check()
		else:
			mixed_round((crop_goals, crop_goals, {ITEM_CARROT: carrot_goal}, 0))

PUMPKIN_TO_CACTUS_ARGS = None

PUMPKIN_TO_CACTUS_12X12_ARGS = None

PUMPKIN_CHAIN_ROUNDS_LEFT = 0

PUMPKIN_ALREADY_CHAINED = False

SUNFLOWER_DRONE_ORDER = None

SUNFLOWER_PREBUILT_ROUND = None

STOP_MIXED_ON_CARROT_GOAL = False

SUNFLOWER_NEXT_CARROT_GOAL = None

SUNFLOWER_CHAIN_MIXED_GOAL = None

SUNFLOWER_CHAIN_PLAN_INDEX = -1

SUNFLOWER_CHAIN_MIXED_DONE = False

CACTUS_MIDBATCH_UNLOCKS = [(Unlocks.Dinosaurs, 1), (Unlocks.Dinosaurs, 2), (Unlocks.Dinosaurs, 3), (Unlocks.Dinosaurs, 4), (Unlocks.Mazes, 4), (Unlocks.Dinosaurs, 5)]

PUMPKIN_16_DRONE_TILE_ORDER = [15, 0, 11, 9, 2, 5, 6, 10, 13, 4, 1, 8, 3, 12, 7, 14]

MIXED_FARM_ITEM_SET = {ITEM_HAY, ITEM_WOOD, ITEM_CARROT}

def farm(target_item, target_amount):
	if target_item == ITEM_PUMPKIN:
		power_check()
		size = get_world_size()
		tiles = size * size
		level = num_unlocked(UNLOCK_PUMPKINS)
		multiplier = UNLOCK_LEVEL_MULTIPLIERS[level]
		seed_goal = tiles * 2 * multiplier
		if num_items(ITEM_CARROT) < seed_goal:
			rounds = (target_amount - num_items(ITEM_PUMPKIN)) // (tiles * min(size, 6) * multiplier) + 1
			factor = 1.1
			if size == 8 and level == 2:
				factor = 0.88
			seed_goal = max(seed_goal, rounds * tiles * multiplier * factor)
		carrots_for(seed_goal)
		global PUMPKIN_EXTRA_CARROT_CREDIT
		if size == 8 and level == 2:
			PUMPKIN_EXTRA_CARROT_CREDIT = 220
		pumpkin_round(target_amount)
		PUMPKIN_EXTRA_CARROT_CREDIT = 0
	elif target_item == ITEM_WEIRD_SUBSTANCE:
		power_check()
		weird_round(target_amount)
	elif target_item == ITEM_GOLD:
		global SUNFLOWER_CHAIN_MAZE_DONE
		goal_or_size = get_world_size()
		unlock_multiplier = UNLOCK_LEVEL_MULTIPLIERS[num_unlocked(Unlocks.Mazes)]
		maze_weird_cost = goal_or_size * unlock_multiplier
		treasures_needed = (target_amount - num_items(ITEM_GOLD) + goal_or_size * goal_or_size * unlock_multiplier - 1) // (goal_or_size * goal_or_size * unlock_multiplier)
		if max_drones() > 1:
			treasures_needed += 1
		weird_needed = min(treasures_needed, 300) * maze_weird_cost
		if max_drones() == 1 and num_unlocked(UNLOCK_SUNFLOWERS) > 0 and num_items(ITEM_POWER) < 25:
			power_round()
		if num_items(ITEM_WEIRD_SUBSTANCE) < weird_needed:
			if goal_or_size == 8 and max_drones() == 2 and num_unlocked(UNLOCK_SUNFLOWERS) > 0 and num_items(ITEM_POWER) < 2 * (min(treasures_needed, 600) * 0.22 + 12):
				# one weird lap only; what it leaves short is made by the power round
				global WEIRD_FARM_ONE_LAP_ONLY
				global SUNFLOWER_PREPLANT_TREES
				WEIRD_FARM_ONE_LAP_ONLY = True
				farm(ITEM_WEIRD_SUBSTANCE, weird_needed)
				WEIRD_FARM_ONE_LAP_ONLY = False
				rounds_needed = weird_needed - num_items(ITEM_WEIRD_SUBSTANCE)
				if rounds_needed > 0:
					rounds_needed = (rounds_needed + 24) // 25 + 0
					SUNFLOWER_PREPLANT_TREES = (SUNFLOWER_PREPLANT_TREE_SPOTS[0][:min(12, (rounds_needed + 1) // 2)], SUNFLOWER_PREPLANT_TREE_SPOTS[1][:min(12, rounds_needed // 2)])
					power_round()
					SUNFLOWER_PREPLANT_TREES = None
			else:
				farm(ITEM_WEIRD_SUBSTANCE, weird_needed)
		else:
			# the maze drones spend about one power a second each: make sure it lasts the round
			power_needed = min(max_drones(), goal_or_size * goal_or_size) * (min(treasures_needed, 600) * 0.22 + 12)
			if MAZE_MIDRUN_BUY_GOLD > 0:
				pre_buy_treasures = (MAZE_MIDRUN_BUY_GOLD - num_items(ITEM_GOLD)) // (goal_or_size * goal_or_size * unlock_multiplier) + 1
				power_needed = min(max_drones(), goal_or_size * goal_or_size) * (pre_buy_treasures * 0.22 + 12) + 2 * min(max_drones(), goal_or_size * goal_or_size) * ((treasures_needed - pre_buy_treasures) * 0.22 + 12)
			if max_drones() == 1:
				power_needed = max(power_needed, 25)
			min_power_threshold = power_needed
			if num_unlocked(Unlocks.Mazes) >= 4:
				global MAZE_RACE_DISTANCE
				MAZE_RACE_DISTANCE = 9
				min_power_threshold = power_needed * 0.7
			if goal_or_size == 8 and max_drones() == 2:
				min_power_threshold = 25
			if num_unlocked(UNLOCK_SUNFLOWERS) and num_items(ITEM_POWER) < min_power_threshold:
				global SUNFLOWER_POWER_TARGET
				global SUNFLOWER_CHAIN_MAZE_DATA
				if num_unlocked(Unlocks.Mazes) >= 4:
					SUNFLOWER_POWER_TARGET = power_needed * 0.7
					if not MAZE_MIDRUN_BUY_GOLD:
						SUNFLOWER_CHAIN_MAZE_DATA = mz_prep(target_amount)
				elif goal_or_size == 12 and max_drones() == 4:
					SUNFLOWER_CHAIN_MAZE_DATA = mz_prep(target_amount)
				power_round()
				SUNFLOWER_POWER_TARGET = 0
				SUNFLOWER_CHAIN_MAZE_DATA = None
			if SUNFLOWER_CHAIN_MAZE_DONE:
				SUNFLOWER_CHAIN_MAZE_DONE = False
			else:
				maze_round(goal_or_size, target_amount)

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
		return (next_unlock_cost, lookahead_need, next_unlock_cost)
	current_need = {}
	for cost_item in next_unlock_cost:
		current_need[cost_item] = next_unlock_cost[cost_item]
	return (with_seeds(current_need), with_seeds(lookahead_need), next_unlock_cost)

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

def run_plan(unlock_plan):
	global ACTIVE_UNLOCK_PLAN
	ACTIVE_UNLOCK_PLAN = unlock_plan
	start_step_index = 0
	if num_unlocked(UNLOCK_SUNFLOWERS):
		start_step_index = 16
	for step_index in range(start_step_index, len(unlock_plan)):
		unlock_item, target_level = unlock_plan[step_index]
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
					if unlock_item == Unlocks.Mazes:
						if not num_unlocked(unlock_item):
							if step_index + 2 < len(unlock_plan):
								if UNLOCK_MEGAFARM in (unlock_plan[step_index + 1][0], unlock_plan[step_index + 2][0]):
									world_size = get_world_size()
									weird_goal += ((get_cost(UNLOCK_MEGAFARM)[ITEM_GOLD] - num_items(ITEM_GOLD) + world_size * world_size - 1) // (world_size * world_size)) * world_size + 0
					weird_round(weird_goal)
				else:
					farm(target_item, missing_amount)
			elif target_item == ITEM_GOLD or target_item == ITEM_PUMPKIN:
				farm(target_item, missing_amount)
			else:
				quick_print("underground_reset_failed", "surface_resource", unlock_item, target_item)
				return False
		if unlock_item in (UNLOCK_SUNFLOWERS, UNLOCK_MEGAFARM, UNLOCK_POLYCULTURE, UNLOCK_CARROTS, Unlocks.Fertilizer):
			if UR_TRACE:
				quick_print("underground_reset_surface", unlock_item, target_level, get_time(), num_items(ITEM_POWER))
	return True

UNLOCK_PLAN = (
 (Unlocks.Speed, 1),
 (Unlocks.Plant, 1),
 (Unlocks.Expand, 1),
 (Unlocks.Speed, 2),
 (Unlocks.Expand, 2),
 (Unlocks.Carrots, 1),
 (Unlocks.Speed, 3),
 (Unlocks.Grass, 2),
 (Unlocks.Trees, 1),
 (Unlocks.Trees, 2),
 (Unlocks.Watering, 2),
 (Unlocks.Carrots, 2),
 (Unlocks.Expand, 3),
 (Unlocks.Carrots, 3),
 (Unlocks.Grass, 3),
 (Unlocks.Sunflowers, 1),
 (Unlocks.Expand, 4),
 (Unlocks.Speed, 4),
 (Unlocks.Fertilizer, 1),
 (Unlocks.Trees, 3),
 (Unlocks.Mazes, 1),
 (Unlocks.Watering, 3),
 (Unlocks.Megafarm, 1),
 (Unlocks.Watering, 4),
 (Unlocks.Grass, 4),
 (Unlocks.Speed, 5),
 (Unlocks.Pumpkins, 1),
 (Unlocks.Expand, 5),
 (Unlocks.Trees, 4),
 (Unlocks.Megafarm, 2),
 (Unlocks.Carrots, 4),
 (Unlocks.Pumpkins, 2),
 (Unlocks.Polyculture, 1),
 (Unlocks.Fertilizer, 2),
)


# 地下筹资与生产。
ur_m_OFFSETS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

ur_m_DIRECTIONS = [North, East, South, West]

ur_m_BACKS = [South, West, North, East]

UR_D_UNKNOWN = -2

UR_D_MINE = -1

UR_D_SAFE = -3

UR_D_DONE = 9

UR_D_DIG_LIMIT = 768

UR_D_PHASE_LIMIT = 256

ur_d_WORK_LAYOUTS = {}

def ur_power_stock(goal):
    if num_items(Items.Power) >= goal:
        return True
    clear()
    size = get_world_size()
    for _ in range(8):
        if num_items(Items.Power) >= goal:
            return True
        if not basic({Items.Carrot: size * size}):
            return False
        if not parallel_solar_reserve(size, goal):
            return False
    return num_items(Items.Power) >= goal

def ur_need(item, goal):
    if num_items(item) >= goal:
        return True
    if UR_TRACE:
        quick_print("underground_reset_collect", item, goal, get_time())
    if item == Items.Hay or item == Items.Wood or item == Items.Carrot or item == Items.Pumpkin:
        clear()
        if item == Items.Pumpkin:
            return pumpkin_stock(goal)
        return basic({item: goal})
    if item == Items.Quartz:
        return ur_parallel_ore_stock(Items.Quartz, goal)
    if item == Items.Iron and num_unlocked(Unlocks.Prospecting) > 0:
        return ur_parallel_ore_stock(Items.Iron, goal)
    if item == Items.Coal:
        return ur_c_hour_coal(goal)
    if item == Items.Block or item == Items.Iron:
        return ur_c_ur_mine_parallel(item, goal)
    if item == Items.Rice:
        ur_rice_stock(goal)
    elif item == Items.Bamboo:
        size = get_world_size()
        factor = 2 ** (num_unlocked(Unlocks.Bamboo) - 1)
        workers, rows = ur_bamboo_shape(size, goal)
        stems = rows * (size - 1)
        reserve = (stems + 8) * factor
        if not ur_need(Items.Rice, reserve):
            return False
        ur_bamboo_stock(goal)
    elif item == Items.Gold:
        if not ur_power_stock(240):
            return False
        clear()
        return small_maze_gold(goal, 4)
    elif item == Items.Mushroom:
        if num_unlocked(Unlocks.Mining) >= 8 and num_unlocked(Unlocks.Dynamite) == 0:
            goal = max(goal, 580)
        ur_mushroom_stock(goal)
    elif item == Items.Dynamite:
        ur_dynamite_stock(goal)
    else:
        return False
    return num_items(item) >= goal

def ur_c_ur_mine_parallel(item, goal, deadline=None):
    if deadline == None:
        deadline = min(6900, get_time() + 1800)
    layers = 256
    if item == Items.Coal and num_unlocked(Unlocks.Rice) > 0:
        layers = 16
    elif item == Items.Iron:
        layers = 64
    workers = min(get_world_size(), max_drones())
    for cycle in range(128):
        if num_items(item) >= goal:
            return True
        if get_time() > deadline:
            return False
        clear()
        handles = []
        passed = True
        for worker in range(1, workers):
            handle = spawn_drone(ur_c_ur_mine_parallel_worker, worker, workers, layers, item, goal, deadline)
            if handle == None:
                passed = False
                break
            handles.append(handle)
        if passed:
            passed = ur_c_ur_mine_parallel_worker(0, workers, layers, item, goal, deadline)
        for handle in handles:
            if not wait_for(handle):
                passed = False
        if not passed:
            return False
        if num_items(item) >= goal:
            return True
    return num_items(item) >= goal

def ur_c_ur_mine_parallel_worker(first, stride, layers, item, goal, deadline):
    size = get_world_size()
    for layer in range(layers):
        if get_time() > deadline:
            return False
        for x in range(first, size, stride):
            if not ur_c_ur_d_move_to(x, 0, size):
                return False
            for y in range(size):
                if num_items(item) >= goal:
                    return True
                if get_time() > deadline:
                    return False
                if get_pos_z() >= -layer and get_hardness() < 10000000:
                    if not dig():
                        return False
                if y + 1 < size:
                    if not move(North):
                        return False
    return True

def ur_worker_block(group, groups, size):
    columns = 4
    rows = groups // columns
    x = group % columns
    y = group // columns
    return x * size // columns, (x + 1) * size // columns, y * size // rows, (y + 1) * size // rows


def ur_bamboo_shape(size, goal):
    workers = min(size, max_drones())
    rows = workers
    if goal >= 10000:
        rows = size
    return workers, rows


def ur_parallel_ore_stock(item, goal):
    is_iron = item == Items.Iron
    fuel = Items.Iron
    floor = 16
    refill = 48
    task = ur_quartz_team
    if is_iron:
        fuel = Items.Coal
        floor = 24
        refill = 64
        task = ur_iron_team
    deadline = min(6900, get_time() + 1800)
    size = get_world_size()
    teams = max_drones() // 4
    dry = 0
    for cycle in range(128):
        before = num_items(item)
        if before >= goal:
            return True
        if get_time() >= deadline:
            return False
        if num_items(fuel) < floor and not ur_need(fuel, refill):
            return False
        clear()
        # 每队独占列带和等额探费。队内可临时派三架挖矿机。
        quota = num_items(fuel) // teams
        handles = []
        passed = True
        for index in range(1, teams):
            h = spawn_drone(task, index, teams, size, quota, goal, deadline)
            if h == None:
                passed = False
                break
            handles.append(h)
        if passed:
            passed = task(0, teams, size, quota, goal, deadline)
        for h in handles:
            if not wait_for(h):
                passed = False
        if not passed:
            return False
        gained = num_items(item) - before
        if UR_TRACE:
            quick_print("underground_reset_ore_wave", item, cycle, teams, gained, get_time(), num_items(Items.Power))
        if gained > 0:
            dry = 0
        else:
            dry += 1
            if dry >= 2:
                # 最近矿可能总在相邻列带。清场与补费由主机接回原勘探路径。
                if is_iron:
                    return ur_i_stock_single(goal)
                return ur_q_stock_single(goal)
    return num_items(item) >= goal


def ur_iron_team(index, teams, size, quota, goal, deadline):
    left = index * size // teams
    right = (index + 1) * size // teams
    if not ur_d_move_to((left + right) // 2, index * size // teams, size):
        return False
    drilling = 0
    dry = 0
    for _ in range(384):
        if num_items(Items.Iron) >= goal:
            return True
        if get_time() >= deadline:
            break
        x, y, z = get_pos_x(), get_pos_y(), get_pos_z()
        if get_ground_type() == Grounds.Iron:
            if not ur_ore_cluster(ur_i_dig_col, (x, y, z), (left, right), size, goal, deadline):
                return False
            drilling = 0
            dry = 0
            continue
        direction = None
        for d, nx in [(North, x), (East, x + 1), (South, x), (West, x - 1)]:
            if left <= nx < right and get_ground_type(d) == Grounds.Iron:
                direction = d
                break
        if direction == None and drilling <= 0:
            if quota < 1:
                break
            quota -= 1
            direction = prospect_iron()
            if (direction == West and x == left) or (direction == East and x + 1 == right):
                direction = None
            if direction == None:
                drilling = 16
        if direction != None:
            if not move(direction):
                return False
            drilling = 0
            continue
        if z < -80 or get_hardness() >= 10000000:
            break
        if not dig():
            return False
        drilling -= 1
        dry += 1
        if dry >= 64:
            break
    return True


def ur_quartz_team(index, teams, size, quota, goal, deadline):
    left = index * size // teams
    right = (index + 1) * size // teams
    y = index * size // teams
    anchors = [(left + 1, y), (left, y + 1)]
    for layer in range(0, 129, 16):
        if not ur_q_prepare(left, y, -layer, deadline, size):
            break
        for _ in range(3):
            if num_items(Items.Quartz) >= goal or quota < 3 or get_time() >= deadline:
                return True
            if not ur_d_move_to(left, y, size):
                return False
            z = get_pos_z()
            near = prospect_quartz()
            quota -= 1
            if near == None:
                break
            target = (left, y, z)
            if near > 0:
                samples = [(left, y, z, near)]
                for sx, sy in anchors:
                    if not ur_d_move_to(sx, sy, size):
                        return False
                    distance = prospect_quartz()
                    quota -= 1
                    if distance == None:
                        break
                    samples.append((sx, sy, get_pos_z(), distance))
                if len(samples) < 3:
                    break
                target = ur_q_locate(samples, size, left, right)
                if target == None:
                    break
            before = num_items(Items.Quartz)
            if not ur_ore_cluster(ur_q_dig_col, target, (left, right), size, goal, deadline):
                return False
            if num_items(Items.Quartz) == before:
                break
    return True


def ur_ore_cluster(worker, target, band, size, goal, deadline):
    tx, ty, tz = target
    left, right = band
    handles = []
    ok = True
    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        x, y = tx + dx, ty + dy
        if left <= x < right and 0 <= y < size:
            h = spawn_drone(worker, x, y, tz, size, goal, deadline)
            if h == None:
                ok = False
                break
            handles.append(h)
            if len(handles) == 3:
                break
    if ok:
        ok = worker(tx, ty, tz, size, goal, deadline)
    for h in handles:
        if not wait_for(h):
            ok = False
    return ok


def ur_i_stock_single(goal):
    # 主机用 prospect_iron 定位铁矿脉，命中后派 4 机并行掘目标柱及相邻三柱。
    deadline = min(6900, get_time() + 1800)
    size = get_world_size()
    workers = min(4, max_drones())
    for cycle in range(128):
        if num_items(Items.Iron) >= goal:
            return True
        if get_time() > deadline:
            return False
        if num_items(Items.Coal) < 24 and not ur_need(Items.Coal, 64):
            return False
        clear()
        dry = 0
        drilling = 0
        for action in range(384):
            if num_items(Items.Iron) >= goal:
                return True
            if get_time() > deadline:
                return False
            if get_ground_type() == Grounds.Iron:
                ix, iy, iz = get_pos_x(), get_pos_y(), get_pos_z()
                cols = [(ix, iy)]
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nx, ny = ix + dx, iy + dy
                    if 0 <= nx < size and 0 <= ny < size and len(cols) < workers:
                        cols.append((nx, ny))
                handles = []
                ok = True
                for k in range(1, len(cols)):
                    h = spawn_drone(ur_i_dig_col, cols[k][0], cols[k][1], iz, size, goal, deadline)
                    if h == None:
                        ok = False
                        break
                    handles.append(h)
                if ok:
                    ok = ur_i_dig_col(cols[0][0], cols[0][1], iz, size, goal, deadline)
                for h in handles:
                    if not wait_for(h):
                        ok = False
                if not ok:
                    return False
                dry = 0
                drilling = 0
                continue
            direction = None
            for nearby in [North, East, South, West]:
                if get_ground_type(nearby) == Grounds.Iron:
                    direction = nearby
                    break
            if direction == None and drilling <= 0:
                if num_items(Items.Coal) < 1:
                    break
                direction = prospect_iron()
                if direction == None:
                    drilling = 16
            if direction != None:
                if not move(direction):
                    return False
                drilling = 0
                continue
            if get_pos_z() < -80 or get_hardness() >= 10000000:
                break
            drilling -= 1
            previous = num_items(Items.Iron)
            if not dig():
                return False
            if num_items(Items.Iron) > previous:
                dry = 0
            else:
                dry += 1
                if dry >= 56:
                    break
    return num_items(Items.Iron) >= goal

def ur_i_dig_col(tx, ty, tz, size, goal, deadline):
    if not ur_d_move_to(tx, ty, size):
        return False
    found = False
    for _ in range(96):
        if num_items(Items.Iron) >= goal:
            return True
        if get_time() > deadline:
            return False
        if get_ground_type() == Grounds.Iron:
            if not dig():
                return False
            found = True
            continue
        if found:
            break
        if get_pos_z() < tz - 3 or get_hardness() >= 10000000:
            break
        if not dig():
            return False
    return True

def ur_q_stock_single(goal):
    # 浅表三角定位 + 4 机并行掘邻柱（借坍塌降覆土并同时揭露矿团）。
    deadline = min(6900, get_time() + 1800)
    size = get_world_size()
    anchors = [(1, 0), (0, 1)]
    for cycle in range(128):
        if num_items(Items.Quartz) >= goal:
            return True
        if get_time() > deadline:
            return False
        if num_items(Items.Iron) < 16 and not ur_need(Items.Iron, 48):
            return False
        clear()
        for layer in range(0, 129, 16):
            if not ur_q_prepare(0, 0, -layer, deadline, size):
                break
            # 先吃完这口井还能定位的针脉，再向下探。
            for _ in range(3):
                if num_items(Items.Quartz) >= goal:
                    return True
                if num_items(Items.Iron) < 4:
                    break
                if not ur_d_move_to(0, 0, size):
                    return False
                before = num_items(Items.Quartz)
                first = prospect_quartz()
                if first == None:
                    break
                samples = [(0, 0, get_pos_z(), first)]
                for point in anchors:
                    if not ur_d_move_to(point[0], point[1], size):
                        return False
                    distance = prospect_quartz()
                    if distance == None:
                        break
                    samples.append((get_pos_x(), get_pos_y(), get_pos_z(), distance))
                if len(samples) != 3:
                    break
                target = ur_q_locate(samples, size)
                if target == None:
                    break
                tx, ty, tz = target
                # 最多 4 机并行下挖目标柱及其相邻柱，利用邻柱坍塌并同步开采整团石英。
                cols = [(tx, ty)]
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nx, ny = tx + dx, ty + dy
                    if 0 <= nx < size and 0 <= ny < size and len(cols) < min(4, max_drones()):
                        cols.append((nx, ny))
                handles = []
                ok = True
                for idx in range(1, len(cols)):
                    h = spawn_drone(ur_q_dig_col, cols[idx][0], cols[idx][1], tz, size, goal, deadline)
                    if h == None:
                        ok = False
                        break
                    handles.append(h)
                if ok:
                    ok = ur_q_dig_col(cols[0][0], cols[0][1], tz, size, goal, deadline)
                for h in handles:
                    if not wait_for(h):
                        ok = False
                if not ok:
                    return False
                if num_items(Items.Quartz) >= goal:
                    return True
                if num_items(Items.Quartz) == before:
                    break
    return num_items(Items.Quartz) >= goal

def ur_q_dig_col(tx, ty, tz, size, goal, deadline):
    if not ur_d_move_to(tx, ty, size):
        return False
    found = False
    for _ in range(192):
        if num_items(Items.Quartz) >= goal:
            return True
        if get_time() > deadline:
            return False
        if get_ground_type() == Grounds.Quartz:
            if not dig():
                return False
            found = True
            continue
        if found:
            break
        if get_pos_z() < tz - 2 or get_hardness() >= 10000000:
            break
        if not dig():
            return False
    return True

def ur_q_prepare(x, y, target, deadline, size):
    if not ur_d_move_to(x, y, size):
        return False
    for _ in range(192):
        if get_pos_z() <= target:
            return True
        if get_time() > deadline or get_hardness() >= 10000000 or not dig():
            return False
    return False

def ur_rice_stock(goal):
    size = get_world_size()
    workers = min(size, max_drones())
    deadline = min(6900, get_time() + 1800)
    for batch in range(128):
        if num_items(Items.Rice) >= goal:
            if UR_TRACE:
                quick_print("rice_done", True, batch, get_time(), num_items(Items.Rice))
            return
        clear()
        handles = []
        local = True
        for column in range(1, workers):
            handle = spawn_drone(ur_r_rice_columns, column, workers, size, goal, deadline)
            if handle == None:
                local = False
                break
            handles.append(handle)
        if not ur_r_rice_columns(0, workers, size, goal, deadline):
            local = False
        for handle in handles:
            if not wait_for(handle):
                local = False
        if not local:
            return

def ur_r_rice_columns(first, stride, size, goal, deadline):
    for layer in range(2):
        planted = []
        for x in range(first, size, stride):
            if not ur_d_move_to(x, 0, size):
                return False
            for y in range(size):
                if num_items(Items.Rice) >= goal:
                    return True
                ground = get_ground_type()
                digs = 0
                while ground != Grounds.Clay and ground != Grounds.Rock and digs < 128:
                    if get_time() > deadline or not dig():
                        return False
                    ground = get_ground_type()
                    digs += 1
                if ground == Grounds.Clay:
                    if not plant(Entities.Rice):
                        return False
                    if get_water() < 0.6 and num_items(Items.Water) >= 2 * max_drones():
                        ur_guarded_use(Items.Water)
                    planted.append((x, y))
                if not move(North):
                    return False
        # 轮询收割已成熟格，不用 do_a_flip 整秒空等。
        while planted and get_time() < deadline:
            retry = []
            for x, y in planted:
                if num_items(Items.Rice) >= goal:
                    return True
                if not ur_d_move_to(x, y, size):
                    return False
                if get_entity_type() != Entities.Rice:
                    continue
                if can_harvest():
                    if not harvest():
                        return False
                else:
                    if get_water() < 0.5 and num_items(Items.Water) >= 2 * max_drones():
                        ur_guarded_use(Items.Water)
                    retry.append((x, y))
            planted = retry
    return True

def ur_mushroom_stock(goal):
    # 连续下探查层（不设 8 连空退出），利用 112 层循环硬度重置。
    deadline = min(6900, get_time() + 1800)
    need_clear = True
    for batch in range(256):
        if num_items(Items.Mushroom) >= goal:
            if UR_TRACE:
                quick_print("mushrooms_done", True, get_time(), num_items(Items.Mushroom))
            return
        if get_time() > deadline:
            return
        if need_clear:
            clear()
            need_clear = False
        if not ur_m_move_to(0, 0):
            need_clear = True
            continue
        covers = 0
        while get_ground_type() != Grounds.Mushroom and covers < 112:
            if get_time() > deadline or get_hardness() >= 10000000 or not dig():
                break
            covers += 1
        if get_ground_type() != Grounds.Mushroom:
            need_clear = True
            continue
        top = get_pos_z()
        height = 0
        for sample in range(7):
            if get_ground_type() != Grounds.Mushroom:
                break
            if not dig():
                need_clear = True
                break
            height += 1
        if height < 1 or height > 6:
            need_clear = True
            continue
        if not ur_m_dig_layer(top):
            need_clear = True
            continue
        blocks = ur_m_make_blocks()
        result = ur_m_run_patch(blocks, top, max(1, height - 1), goal)
        if result == None:
            need_clear = True
            continue
        if UR_TRACE:
            quick_print("mushrooms_batch", batch, top, height, result[0], get_time(), num_items(Items.Mushroom))
        # 挖完当前蘑菇层后直接从该层底部继续下探，免 clear 重来。
        if not ur_m_move_to(0, 0):
            need_clear = True
            continue
        while get_ground_type() == Grounds.Mushroom and get_pos_z() > top - 8:
            if not dig():
                need_clear = True
                break

def ur_dynamite_stock(goal):
    # 连续深探扫雷（利用 GetMineRatio(z) 随深度爬升 + 112 层硬度重置）+ 差集推理 + 零下行风险猜格。
    global ur_d_WORK_LAYOUTS
    ur_d_WORK_LAYOUTS = {}

    def ur_d_make_near(size):
        workers = max_drones()
        handles = []
        for group in range(1, workers):
            handle = spawn_drone(ur_d_plan_strip, group, workers, size)
            result = None
            if handle == None:
                result = ur_d_plan_strip(group, workers, size)
            handles.append((handle, result))
        near, first = ur_d_plan_strip(0, workers, size)
        layouts = [first]
        for handle, result in handles:
            if handle != None:
                result = wait_for(handle)
            near = near + result[0]
            layouts.append(result[1])
        ur_d_WORK_LAYOUTS[(size, workers)] = layouts
        return near

    def ur_d_plan_strip(group, groups, size):
        near = []
        count = size * size
        for cell in range(group * count // groups, (group + 1) * count // groups):
            near.append(ur_d_neighbors(cell, size))
        return near, ur_d_work_layout(group, groups, size)

    def ur_d_work_layout(group, groups, size):
        left, right, bottom, top = ur_worker_block(group, groups, size)
        owned = []
        for y in range(bottom, top):
            if (y - bottom) % 2 == 0:
                for x in range(left, right):
                    owned.append(x + y * size)
            else:
                for x in range(right - 1, left - 1, -1):
                    owned.append(x + y * size)
        clue_cells = []
        for y in range(max(0, bottom - 2), min(size, top + 2)):
            for x in range(max(0, left - 2), min(size, right + 2)):
                clue_cells.append(x + y * size)
        return owned, set(owned), clue_cells

    deadline = min(6900, get_time() + 3600)
    size = get_world_size()
    near = ur_d_make_near(size)
    need_clear = True
    for cycle in range(512):
        if num_items(Items.Dynamite) >= goal:
            if UR_TRACE:
                quick_print("dynamite_done", True, get_time(), num_items(Items.Dynamite))
            return
        if get_time() > deadline:
            return
        if need_clear:
            clear()
            need_clear = False
        if not ur_d_move_to(size // 2, size // 2, size):
            need_clear = True
            continue
        covers = 0
        fired = 0
        cover_limit = 224
        if get_pos_z() <= -250:
            cover_limit = 420
        while get_ground_type() != Grounds.Dynamite and covers < cover_limit:
            hardness = get_hardness()
            if get_time() > deadline or hardness >= 10000000:
                break
            depth = -get_pos_z()
            offset = depth % 112
            if fired < 30 and num_items(Items.Dynamite) > 20 and hardness >= 5 and (offset < 30 or offset >= 96) and get_ground_type() != Grounds.Soot:
                if use_item(Items.Dynamite):
                    fired += 1
                    if -get_pos_z() > depth:
                        covers += -get_pos_z() - depth
                        continue
            if not dig():
                break
            covers += 1
        if get_ground_type() != Grounds.Dynamite:
            need_clear = True
            continue
        depth = get_pos_z()
        before = num_items(Items.Dynamite)
        status, number = ur_d_open_ground(depth)
        phases = 0
        exploded = False
        if status == "number":
            status, phases, exploded = ur_d_solve(size, depth, near, number)
        if status == "mine":
            exploded = True
            status = ur_d_settle(size, depth)
        gained = num_items(Items.Dynamite) - before
        if exploded:
            quick_print("Warning: underground_reset_sweeper_cycle", cycle, depth, status, exploded, phases, gained,
                    get_time(), num_items(Items.Dynamite))
        elif UR_TRACE:
            quick_print("underground_reset_sweeper_cycle", cycle, depth, status, exploded, phases, gained,
                    get_time(), num_items(Items.Dynamite))
        if status != "ended" or exploded or gained < 1000:
            need_clear = True

def ur_d_solve(size, depth, near, number):
    known = []
    for cell in range(size * size):
        known.append(UR_D_UNKNOWN)
    known[(size // 2) * (size + 1)] = number
    groups = max_drones()
    rounds = 0
    exploded = False
    for phase in range(UR_D_PHASE_LIMIT):
        results = ur_d_dispatch(0, groups, groups, known, near, size, depth)
        changed = False
        status = "running"
        for state, updates in results:
            if len(updates) > 0:
                changed = True
            # 结算终态优先于并发竞态触发的 error
            if state == "ended":
                status = "ended"
            elif state == "mine" and status != "ended":
                status = "mine"
            elif state == "error" and status == "running":
                status = "error"
            for cell in updates:
                value = updates[cell]
                old = known[cell]
                if old == value or (old >= 0 and value == UR_D_SAFE) or (old == UR_D_DONE and value >= 0):
                    continue
                if old == UR_D_UNKNOWN or (old == UR_D_SAFE and value >= 0) or (old >= 0 and value == UR_D_DONE):
                    known[cell] = value
                else:
                    return "error", rounds, True
        rounds += 1
        if status != "running":
            break
        if not changed:
            # 差集推理无法继续时，挑选风险最低未知格主动破局（零额外下行风险）。
            guess = ur_d_pick_guess(known, near, size)
            if guess < 0:
                break
            if not ur_d_move_to(guess % size, guess // size, size):
                return "error", rounds, True
            g_status, g_num = ur_d_open_ground(depth)
            if g_status == "ended":
                status = "ended"
                break
            if g_status == "mine":
                status = "mine"
                exploded = True
                break
            if g_status != "number":
                return "error", rounds, True
            known[guess] = g_num
            if g_num == 0:
                known[guess] = UR_D_DONE
                for other in near[guess]:
                    if known[other] == UR_D_UNKNOWN:
                        known[other] = UR_D_SAFE
    if status == "running":
        exploded = True
        status = ur_d_settle(size, depth)
    elif status == "mine":
        exploded = True
    return status, rounds, exploded

def ur_d_pick_guess(known, near, size):
    # 估算每个未知格的风险：无相邻线索的内部未知格按基础雷率 0.15；前沿格按最大局部剩余雷比例。
    best = -1
    best_risk = 2.0
    for cell in range(size * size):
        if known[cell] != UR_D_UNKNOWN:
            continue
        risk = 0.0
        has_clue = False
        for nb in near[cell]:
            v = known[nb]
            if v >= 0 and v != UR_D_DONE:
                has_clue = True
                rem = v
                unk = 0
                for c2 in near[nb]:
                    v2 = known[c2]
                    if v2 == UR_D_MINE:
                        rem -= 1
                    elif v2 == UR_D_UNKNOWN:
                        unk += 1
                if unk > 0:
                    r = rem / unk
                    if r > risk:
                        risk = r
        if not has_clue:
            risk = 0.15
        if risk < best_risk:
            best_risk = risk
            best = cell
    return best

def ur_d_dispatch(lo, hi, groups, known, near, size, depth):
    if hi - lo == 1:
        return [ur_d_work(lo, groups, known, near, size, depth)]
    mid = (lo + hi) // 2
    handle = spawn_drone(ur_d_dispatch, mid, hi, groups, known, near, size, depth)
    results = ur_d_dispatch(lo, mid, groups, known, near, size, depth)
    if handle == None:
        right = ur_d_dispatch(mid, hi, groups, known, near, size, depth)
    else:
        right = wait_for(handle)
    for result in right:
        results.append(result)
    return results

def ur_d_work(group, groups, known, near, size, depth):
    owned, owned_set, clue_cells = ur_d_WORK_LAYOUTS[(size, groups)][group]
    clues = set()
    for cell in clue_cells:
        if known[cell] >= 0 and known[cell] != UR_D_DONE:
            clues.add(cell)
    updates = {}
    for step in range(UR_D_PHASE_LIMIT):
        if not ur_d_propagate(known, clues, near, updates):
            return "error", updates
        targets = []
        for cell in owned:
            if known[cell] == UR_D_SAFE:
                targets.append(cell)
        if len(targets) == 0:
            found = ur_d_propagate_diff(known, clues, near, updates)
            if found < 0:
                return "error", updates
            if found > 0:
                continue
            return "running", updates
        while len(targets) > 0:
            cell = targets.pop()
            if not ur_d_move_to(cell % size, cell // size, size):
                return "error", updates
            status, number = ur_d_open_ground(depth)
            if status != "number":
                return status, updates
            known[cell] = number
            updates[cell] = number
            if number == 0:
                known[cell] = UR_D_DONE
                updates[cell] = UR_D_DONE
                for other in near[cell]:
                    if known[other] == UR_D_UNKNOWN:
                        known[other] = UR_D_SAFE
                        updates[other] = UR_D_SAFE
                        if other in owned_set:
                            targets.append(other)
            else:
                clues.add(cell)
    return "error", updates

def ur_d_propagate_diff(known, active, near, updates):
    constraints = {}
    for clue in active:
        remaining = known[clue]
        cells = set()
        for cell in near[clue]:
            v = known[cell]
            if v == UR_D_MINE:
                remaining -= 1
            elif v == UR_D_UNKNOWN:
                cells.add(cell)
        if remaining < 0 or remaining > len(cells):
            return -1
        if len(cells) > 0:
            constraints[clue] = (remaining, cells)
    changed = 0
    clue_list = list(constraints)
    for i in range(len(clue_list)):
        c1 = clue_list[i]
        r1, s1 = constraints[c1]
        for j in range(i + 1, len(clue_list)):
            c2 = clue_list[j]
            r2, s2 = constraints[c2]
            if len(s1) == len(s2):
                continue
            if len(s1) < len(s2):
                small_r, small_s, big_r, big_s = r1, s1, r2, s2
            else:
                small_r, small_s, big_r, big_s = r2, s2, r1, s1
            subset = True
            for x in small_s:
                if x not in big_s:
                    subset = False
                    break
            if not subset:
                continue
            diff = []
            for x in big_s:
                if x not in small_s:
                    diff.append(x)
            dr = big_r - small_r
            if dr < 0 or dr > len(diff):
                return -1
            if dr == 0 or dr == len(diff):
                val = UR_D_SAFE
                if dr == len(diff):
                    val = UR_D_MINE
                for x in diff:
                    if known[x] == UR_D_UNKNOWN:
                        known[x] = val
                        updates[x] = val
                        changed += 1
    return changed

def ur_d_read_ground(depth):
    z = get_pos_z()
    if z >= depth:
        return "closed", None
    if z < depth - 1:
        return "ended", None
    if get_ground_type() != Grounds.Soot:
        return "error", None
    if get_entity_type() == Entities.Dynamite:
        return "mine", None
    number = measure()
    if number == None:
        return "ended", None
    if number not in range(9):
        return "error", None
    return "number", number

def ur_d_open_ground(depth):
    for _ in range(UR_D_DIG_LIMIT):
        if get_pos_z() <= depth:
            break
        if get_hardness() >= 10000000 or not dig():
            return ur_d_read_ground(depth)
    z = get_pos_z()
    if z > depth:
        return "error", None
    if z == depth:
        if get_ground_type() != Grounds.Dynamite:
            return ur_d_read_ground(depth)
        if not dig():
            return ur_d_read_ground(depth)
    return ur_d_read_ground(depth)

def ur_d_settle(size, depth):
    if not ur_d_move_to(size // 2, size // 2, size):
        return "error"
    status, number = ur_d_read_ground(depth)
    if status == "ended":
        return status
    if status != "number" or not dig():
        return "error"
    status, number = ur_d_read_ground(depth)
    if status != "ended":
        return "error"
    return status

def tend(crop, water, infect):
    kind = get_entity_type()
    if kind != None and can_harvest():
        if kind == Entities.Tree and infect:
            if num_items(Items.Fertilizer) > 0:
                ur_guarded_use(Items.Fertilizer)
            elif num_items(Items.Weird_Substance) > 0:
                ur_guarded_use(Items.Weird_Substance)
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
        ur_guarded_use(Items.Water)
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
                if not tend(crop, wet and crop != Entities.Grass, num_items(Items.Weird_Substance) < infect_at):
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
                    ur_guarded_use(Items.Water, min(3, num_items(Items.Water)))  # ty: ignore[invalid-argument-type]  水箱库存按整箱增减。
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
    if UR_TRACE:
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
        if UR_TRACE:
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
                        ur_guarded_use(Items.Water, 2)
                    elif num_items(Items.Water) >= workers:
                        ur_guarded_use(Items.Water)
                if not first and len(pending) <= 3 and num_items(Items.Fertilizer) > 1:
                    ur_guarded_use(Items.Fertilizer)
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
                ur_guarded_use(Items.Water)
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
            if UR_TRACE:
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
    if UR_TRACE:
        quick_print("directed_parallel_solar", get_time(), workers, get_time() - started, num_items(Items.Power))
    return True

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
    DRONES = min(DRONES, cols * cols)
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
            ur_guarded_use(Items.Weird_Substance, cost)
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
                    ur_guarded_use(Items.Water, 2)
            for rank in range(15,8,-1):
                for x,y in buckets[rank]:
                    if num_items(Items.Gold) >= TARGET_GOLD:
                        if UR_TRACE:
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
            ur_guarded_use(Items.Weird_Substance, 1)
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
            ur_guarded_use(Items.Weird_Substance, n * MULT)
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
    if UR_TRACE:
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
                ur_guarded_use(Items.Water, 2)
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
                if not ur_guarded_use(Items.Weird_Substance, 1):
                    return False
            elif num_items(Items.Fertilizer) > 0:
                if not ur_guarded_use(Items.Fertilizer):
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
                    ur_guarded_use(Items.Water, 2)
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
                        ur_guarded_use(Items.Water, 2)
                    elif num_items(Items.Water) >= rows:
                        ur_guarded_use(Items.Water)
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
        if not ur_guarded_carrot(Entities.Carrot):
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

def orchard_lane(cost, stage, deadline):
    size = get_world_size()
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
                    ur_guarded_use(Items.Water, 2)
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

def ur_c_ur_d_move_to(tx, ty, size):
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

def ur_c_hour_coal(goal):
    size = get_world_size()
    workers = min(max_drones(), size)
    deadline = get_time() + 1200
    for cycle in range(64):
        if num_items(Items.Coal) >= goal:
            return True
        if get_time() > deadline:
            return False
        clear()
        handles = []
        for worker in range(1, workers):
            handle = spawn_drone(ur_c_hour_coal_worker, worker, workers, goal, deadline)
            if handle != None:
                handles.append(handle)
        ur_c_hour_coal_worker(0, workers, goal, deadline)
        for handle in handles:
            wait_for(handle)
    return num_items(Items.Coal) >= goal

def ur_c_hour_coal_worker(worker, workers, goal, deadline):
    size = get_world_size()
    left = worker * size // workers
    right = (worker + 1) * size // workers
    cursor = 0
    ur_c_ur_d_move_to(left, 0, size)
    for action in range(size * size * 32):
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
        for direction, nx, ny in [(North, x, y + 1), (East, x + 1, y),
                                  (South, x, y - 1), (West, x - 1, y)]:
            if left <= nx < right and 0 <= ny < size and get_ground_type(direction) == Grounds.Coal:
                selected = direction
                break
        if selected != None:
            move(selected)
            continue
        if get_pos_z() > -16:
            if not dig():
                return False
            continue
        found = False
        while cursor < (right - left) * size:
            tx = left + cursor // size
            ty = cursor % size
            cursor += 1
            ur_c_ur_d_move_to(tx, ty, size)
            if get_pos_z() > -16 or get_ground_type() == Grounds.Coal:
                found = True
                break
        if not found:
            return False
    return False

def ur_q_locate(samples, size, left=0, right=None):
    # 只枚举公开距离允许的整数坐标；三点的最近矿可能变化，失配就放弃定位。
    x0, y0, z0, d0 = samples[0]
    best = None
    if right == None:
        right = size
    for x in range(left, right):
        for y in range(size):
            square = d0 * d0 - (x - x0) ** 2 - (y - y0) ** 2
            if square < 0:
                continue
            dz = (square ** 0.5 + 0.5) // 1
            for z in [z0 - dz, z0 + dz]:
                if z > 0 or z < -256:
                    continue
                valid = True
                for sx, sy, sz, distance in samples:
                    residual = (x - sx) ** 2 + (y - sy) ** 2 + (z - sz) ** 2 - distance * distance
                    if abs(residual) > 0.01:
                        valid = False
                        break
                    if x == sx and y == sy and z > sz:
                        valid = False
                        break
                if valid and (best == None or z < best[2]):
                    best = (x, y, z)
    return best

def ur_bamboo_stock(goal):
    clear()
    size = get_world_size()
    workers, rows = ur_bamboo_shape(size, goal)
    deadline = min(6900, get_time() + 900)
    handles = []
    for w in range(1, workers):
        h = spawn_drone(ur_b_worker, w, workers, rows, size, goal, deadline)
        if h != None:
            handles.append(h)
    ok = ur_b_worker(0, workers, rows, size, goal, deadline)
    for h in handles:
        if not wait_for(h):
            ok = False
    if UR_TRACE:
        quick_print("bamboo_done", ok, get_time(), num_items(Items.Bamboo), num_items(Items.Rice))

def ur_b_wait(target, deadline):
    while get_time() + 1.0 < target and get_time() < deadline:
        do_a_flip()
    while get_time() < target and get_time() < deadline:
        for _ in range(16):
            pass

def ur_b_water(target):
    lv = get_water()
    if lv < target:
        need = ((target - lv) * 4) // 1
        if need < 1:
            need = 1
        avail = (num_items(Items.Water) // max_drones()) - 1
        if need > avail:
            need = avail
        if need > 0 and ur_guarded_use(Items.Water, need):
            lv = get_water()
    return lv

def ur_b_worker(w, workers, row_count, size, goal, deadline):
    rows = range(w * row_count // workers, (w + 1) * row_count // workers)
    flowers = {}
    lowest = 1.0
    max_g1 = 4
    for y in rows:
        ur_d_move_to(0, y, size)
        for x in range(1, size):
            move(East)
            if get_ground_type() != Grounds.Soil:
                till()
            if not plant(Entities.Bamboo):
                return False
            f1 = measure()
            flowers[(x, y)] = f1
            if f1 > max_g1:
                max_g1 = f1
            lv = ur_b_water(0.85)
            if lv < lowest:
                lowest = lv
        move(East)
    began = get_time()
    growth = max_g1
    for cycle in range(128):
        if num_items(Items.Bamboo) >= goal:
            return True
        if get_time() > deadline:
            return False
        # 第 1 次切花
        ur_b_wait(began + growth / (1 + 4 * lowest) + 0.08, deadline)
        max_g2 = 4
        for y in rows:
            hover(18)
            ur_d_move_to(0, y, size)
            for x in range(1, size):
                f1 = flowers[(x, y)]
                hover(f1)
                move(East)
                f2 = measure()
                if f2 != None:
                    flowers[(x, y)] = f2
                    if f2 - f1 > max_g2:
                        max_g2 = f2 - f1
            hover(18)
            move(East)
        began = get_time()
        # 第 2 次切花
        ur_b_wait(began + max_g2 / (1 + 4 * lowest) + 0.08, deadline)
        max_g3 = 4
        for y in rows:
            hover(18)
            ur_d_move_to(0, y, size)
            for x in range(1, size):
                f2 = flowers[(x, y)]
                hover(f2)
                move(East)
                f3 = measure()
                if f3 != None:
                    flowers[(x, y)] = f3
                    if f3 - f2 > max_g3:
                        max_g3 = f3 - f2
            hover(18)
            move(East)
        began = get_time()
        # 第 3 次花熟后 hover(1) 齐根切收保桩，零米耗进入下一轮
        ur_b_wait(began + max_g3 / (1 + 4 * lowest) + 0.08, deadline)
        new_lowest = 1.0
        max_g1 = 4
        for y in rows:
            hover(18)
            ur_d_move_to(0, y, size)
            hover(1)
            for x in range(1, size):
                move(East)
                if num_items(Items.Bamboo) >= goal:
                    return True
                f1 = measure()
                if f1 != None:
                    flowers[(x, y)] = f1
                    if f1 - 1 > max_g1:
                        max_g1 = f1 - 1
                lv = ur_b_water(0.85)
                if lv < new_lowest:
                    new_lowest = lv
            hover(18)
            move(East)
        began = get_time()
        lowest = new_lowest * 0.97
        growth = max_g1
    return num_items(Items.Bamboo) >= goal

def ur_m_dig_layer(target):
    size = get_world_size()
    workers = min(size, max_drones())
    handles = []
    ok = True
    for x in range(workers - 1):
        if not ur_m_move_to(x, 0):
            ok = False
            break
        handle = spawn_drone(ur_m_dig_columns, x, workers, size, target)
        if handle == None:
            if not ur_m_dig_columns(x, workers, size, target):
                ok = False
        else:
            handles.append(handle)
    if ok and not ur_m_dig_columns(workers - 1, workers, size, target):
        ok = False
    for handle in handles:
        if not wait_for(handle):
            ok = False
    return ok

def ur_m_dig_columns(first_x, stride, size, target):
    for x in range(first_x, size, stride):
        if not ur_m_move_to(x, 0):
            return False
        for y in range(size):
            while get_pos_z() > target:
                if not dig():
                    return False
            if get_pos_z() > target:
                return False
            if not move(North):
                return False
    return True

def ur_m_make_blocks():
    size = get_world_size()
    capacity = max_drones()
    if capacity > 4:
        blocks = []
        for group in range(capacity):
            blocks.append(ur_worker_block(group, capacity, size))
        return blocks
    limit = max(1, size // 4)
    gx = 1
    gy = 1
    best = 1
    for ty in range(1, limit + 1):
        tx = min(limit, capacity // ty)
        if tx * ty > best:
            best = tx * ty
            gx = tx
            gy = ty
    blocks = []
    for k in range(best):
        bx = k % gx
        by = k // gx
        blocks.append((bx * size // gx, (bx + 1) * size // gx,
                       by * size // gy, (by + 1) * size // gy))
    return blocks

def ur_m_run_patch(blocks, ceiling, levels, goal):
    # 每区只派工一次，全部工人结束后才返回或允许换田。
    handles = []
    results = []
    for k in range(1, len(blocks)):
        handle = spawn_drone(ur_m_work_patch, blocks[k], ceiling, levels, goal)
        if handle == None:
            results.append(ur_m_work_patch(blocks[k], ceiling, levels, goal))
        else:
            handles.append(handle)
    results.append(ur_m_work_patch(blocks[0], ceiling, levels, goal))
    for handle in handles:
        results.append(wait_for(handle))
    pairs = 0
    digs = 0
    for result in results:
        if result == None:
            return None
        pairs += result[0]
        digs += result[1]
    return pairs, digs

def ur_m_work_patch(block, ceiling, levels, goal):
    # 层末检查真实库存，已开始的配对先兑现；各区自行连续推进。
    pairs = 0
    digs = 0
    for layer in range(levels):
        if num_items(Items.Mushroom) >= goal:
            break
        result = ur_m_work_layer(block, ceiling - layer)
        if result == None:
            return None
        pairs += result[0]
        digs += result[1]
        if result[2] == 0:
            break
    return pairs, digs

def ur_m_work_layer(block, ceiling):
    x0, x1, y0, y1 = block
    cache = {}
    floor = ceiling - 2
    pairs = 0
    digs = 0
    mushrooms = 0
    for y in range(y0, y1):
        for offset in range(x1 - x0):
            x = x0 + offset
            if (y - y0) % 2 != 0:
                x = x1 - 1 - offset
            if x == 0 and y == 0:
                continue
            if not ur_m_move_to(x, y):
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

def ur_m_move_to(tx, ty):
    size = get_world_size()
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


# 缓存仅保存本分区公开柱顶，搬运后更新全部受影响的柱。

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
    # 实测相邻低台搬运同色块；缺建材时保留其他可支付路径。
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
    # 相邻同高同色A/B借低两格的C完成B→C、A→B、B→C。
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

def ur_d_neighbors(cell, size):
    x = cell % size
    y = cell // size
    result = []
    if y > 0:
        if x > 0:
            result.append(cell - size - 1)
        result.append(cell - size)
        if x + 1 < size:
            result.append(cell - size + 1)
    if x > 0:
        result.append(cell - 1)
    if x + 1 < size:
        result.append(cell + 1)
    if y + 1 < size:
        if x > 0:
            result.append(cell + size - 1)
        result.append(cell + size)
        if x + 1 < size:
            result.append(cell + size + 1)
    return result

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

def ur_d_propagate(known, active, near, updates):
    pending = []
    queued = set()
    for clue in active:
        pending.append(clue)
        queued.add(clue)
    while len(pending) > 0:
        clue = pending.pop()
        queued.remove(clue)
        if clue not in active:
            continue
        remaining = known[clue]
        unknown = []
        for cell in near[clue]:
            value = known[cell]
            if value == UR_D_MINE:
                remaining -= 1
            elif value == UR_D_UNKNOWN:
                unknown.append(cell)
        if remaining < 0 or remaining > len(unknown):
            return False
        if remaining != 0 and remaining != len(unknown):
            continue
        active.remove(clue)
        known[clue] = UR_D_DONE
        updates[clue] = UR_D_DONE
        value = UR_D_MINE
        if remaining == 0:
            value = UR_D_SAFE
        for cell in unknown:
            known[cell] = value
            updates[cell] = value
            for other in near[cell]:
                if other in active and other not in queued:
                    pending.append(other)
                    queued.add(other)
    return True


if __name__ == "__main__":
    lb_fastest_underground_reset()
