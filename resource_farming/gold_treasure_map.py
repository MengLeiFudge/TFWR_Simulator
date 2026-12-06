from __builtins__ import *
# 全科技功能版：单机在玄武岩上找藏宝图并沿公开路径取宝，来源 lb_treasure_map.py。
# 机制：jump 用一次定位到藏宝图区块，随后每轮 clear 重开、直下找玄武岩；玄武岩测量给出地图整数坐标，
# 走到该格再找地图本体，读出的 N/E/S/W/D 路径按坐标去环后逐层执行，同层只保留最后一次出口。
# 下探优先爆破钻头，炸药为空时退回采矿帽继续，只报告不中断。
# 连续多轮找不到玄武岩时报告后停止，其余失败一律就地停止并留下现场坐标。

SEARCH_LIMIT = 256
WORLD_LIMIT = 128
DRILL_TO = -64
EMPTY_LIMIT = 8
CYCLE_SECONDS = 7200.0


def gold_treasure_map():
    set_world_size(0)  # ty: ignore[invalid-argument-type]  原版以 0 解除临时边长限制，后续扩田恢复生效。
    clear()
    if num_unlocked(Unlocks.Mining) < 1:
        quick_print("藏宝图：需要采矿帽下探，请先解锁 Mining。")
        return
    if num_items(Items.Dynamite) < 1:
        quick_print("藏宝图：炸药为空，本轮只用采矿帽下探，挖掘会明显变慢")
    jump(Unlocks.Treasure_Map)
    size = get_world_size()
    offsets = {'N': size, 'E': 1, 'S': -size, 'W': -1, 'D': size * size}
    directions = {'N': North, 'E': East, 'S': South, 'W': West}
    cycle = 0
    empty = 0
    while True:
        deadline = get_time() + CYCLE_SECONDS
        cycle += 1
        # 首轮由 jump 完成重开，之后每轮就地重置整田。
        if cycle > 1:
            clear()
        if not treasure_map_find(Grounds.Basalt, -WORLD_LIMIT, DRILL_TO, deadline):
            empty += 1
            quick_print('treasure_map_skip', cycle, get_pos_z())
            if empty >= EMPTY_LIMIT:
                quick_print("藏宝图：连续多轮挖不到玄武岩，停止：", cycle, get_pos_z())
                return
            continue
        map_z = get_pos_z() - 1
        location = measure()
        if location == None or not treasure_map_move_to(location[0], location[1]):  # ty: ignore[not-subscriptable]
            quick_print("藏宝图：地图坐标不可达，停止：", cycle, get_pos_x(), get_pos_y(), map_z)
            return
        if not treasure_map_find(Grounds.Treasure_Map, map_z - 1, map_z + 16, deadline):
            quick_print("藏宝图：地图所在格未找到地图本体，停止：", cycle, map_z)
            return
        path = measure()
        if path == None:
            quick_print("藏宝图：地图没有给出路径字符串，停止：", cycle)
            return
        began = get_time()
        start = get_pos_x() + size * get_pos_y()
        point = start
        exits = {}
        for step in path:  # ty: ignore[not-iterable]
            exits[point] = step
            point += offsets[step]  # ty: ignore[invalid-argument-type]
        goal = point
        point = start
        planned = get_time()
        steps = 0
        while point != goal:
            if get_time() > deadline:
                quick_print("藏宝图：走路径超时，停止：", cycle, steps)
                return
            step = exits[point]
            if step == 'D':
                ok = dig()
            else:
                ok = move(directions[step])  # ty: ignore[invalid-argument-type]
            if not ok:
                quick_print("藏宝图：路径动作无法执行，停止：", cycle, step, steps)
                return
            point += offsets[step]  # ty: ignore[invalid-argument-type]
            steps += 1
        if get_entity_type() != Entities.Underground_Treasure or not harvest():
            quick_print("藏宝图：终点没有可取宝藏，停止：", cycle, get_pos_x(), get_pos_y(), get_pos_z())
            return
        empty = 0
        quick_print('treasure_map_cycle', cycle, len(path), steps, began, planned, get_time(), num_items(Items.Gold))  # ty: ignore[invalid-argument-type]


def treasure_map_find(kind, limit, drill_to, deadline):
    # 只负责在本格往下找目标地面类型；越界、超时、不可挖和挖不动都交回调用方。
    drilling = get_pos_z() > drill_to and num_items(Items.Dynamite) > 0
    if drilling:
        change_hat(Hats.Explosive_Drill)
    else:
        change_hat(Hats.Mining_Hat)
    for _ in range(SEARCH_LIMIT):
        if get_ground_type() == kind:
            change_hat(Hats.Mining_Hat)
            return True
        if get_pos_z() <= limit or get_time() > deadline or get_hardness() >= 10000000:
            change_hat(Hats.Mining_Hat)
            return False
        if drilling and (get_pos_z() <= drill_to or num_items(Items.Dynamite) < 1):
            change_hat(Hats.Mining_Hat)
            drilling = False
        if not dig():
            change_hat(Hats.Mining_Hat)
            return False
    change_hat(Hats.Mining_Hat)
    return False


def treasure_map_move_to(tx, ty):
    # 仅用于读图前定位；已激活地图内只能沿公开路径的有效坐标移动。
    size = get_world_size()
    dx = (tx - get_pos_x()) % size
    direction = East
    if dx > size // 2:
        direction = West
        dx = size - dx
    for _ in range(dx):
        if not move(direction):
            return False
    dy = (ty - get_pos_y()) % size
    direction = North
    if dy > size // 2:
        direction = South
        dy = size - dy
    for _ in range(dy):
        if not move(direction):
            return False
    return True


if __name__ == "__main__":
    gold_treasure_map()
