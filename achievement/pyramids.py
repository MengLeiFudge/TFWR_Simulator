from __builtins__ import *
# 普通田单塔持续修补；施工组织来自lb_pyramids.py。


# 库存目标与 Jump 额度由本文件维护，入口不依赖其他脚本。
JUMP_USED = False


# 在可正常结算的位置检查最终库存；-1 表示持续生产。
def active(item, target):
    return target == -1 or num_items(item) < target


# Jump 每次执行只能成功一次；本文件独立记录，重复调用直接跳过。
def jump_once(unlock):
    global JUMP_USED
    if JUMP_USED:
        return
    jump(unlock)
    JUMP_USED = True


def pyramids(target=-1):
    set_world_size(0)
    clear()
    if not active(Items.Power, target):
        return
    if get_world_size() < 6:
        # 原生最小金字塔底边5格，6格田才放得下；先放大再跳，避免跳进放不下塔的田。
        set_world_size(6)
        if get_world_size() < 6:
            quick_print("金字塔需要至少 6 格田边。")
            return
    jump_once(Unlocks.Pyramid)
    first = True
    cycle = -1
    while active(Items.Power, target):
        cycle += 1
        if first:
            first = False
        else:
            clear()
        start = get_time()
        before = num_items(Items.Power)
        point = pyramid_find(get_time() + 600)
        if point == None:
            continue
        if point == False or not pyramid_move_to(point[0], point[1]):
            return
        for _ in range(32):
            if get_ground_type() == Grounds.Limestone:
                break
            if not dig():
                return
        if get_ground_type() != Grounds.Limestone:
            return
        bounds = pyramid_edge_bounds(point[0], point[1], get_pos_z())
        if bounds == None:
            return
        x0, x1, y0, y1, floor = bounds
        cx = (x0 + x1) // 2
        cy = (y0 + y1) // 2
        height = (x1 - x0 + 2) // 2
        if not pyramid_move_to(cx, cy):
            return
        top = floor + height
        for _ in range(17):
            if get_pos_z() < top:
                break
            if not dig():
                return
        if get_pos_z() >= top:
            return
        located = get_time()
        attempts = pyramid_dispatch(pyramid_clean_fill, bounds)
        if attempts == None:
            quick_print("pyramids_failed", "clean_fill", cycle)
            return
        wasted = 0
        for count in attempts:
            wasted += count
        cleaned = get_time()
        jobs = pyramid_missing(bounds)
        if jobs == None:
            return
        needed = 0
        for column in jobs:
            for x, y, z, top in column:
                needed += top - z
        counted = get_time()
        if not pyramid_materials(bounds, needed):
            continue
        if not pyramid_repair(jobs, bounds, height):
            quick_print("pyramids_failed", "repair", cycle)
            return
        if not pyramid_move_to(cx, cy) or get_pos_z() != floor + height - 1:
            return
        if not place(Grounds.Sand) or get_entity_type() != Entities.Sunflower or not harvest():
            quick_print("pyramids_failed", "sunflower", cycle)
            return
        quick_print("pyramid_fill_cycle", cycle, x1 - x0 + 1, needed, wasted,
                    located - start, cleaned - located, counted - cleaned,
                    get_time() - counted, get_time(), num_items(Items.Power),
                    num_items(Items.Power) - before)


def pyramid_find(deadline):
    # 普通田金字塔最早位于第4区块；仅在深度48以上爆破，接近塔区换采矿帽。
    size = get_world_size()
    x = size // 2
    y = x
    if not pyramid_move_to(x, y):
        return False
    drilling = num_items(Items.Dynamite) > 0 and get_pos_z() > -48
    if drilling:
        change_hat(Hats.Explosive_Drill)
    else:
        change_hat(Hats.Mining_Hat)
    for _ in range(129):
        if drilling and (get_pos_z() <= -48 or num_items(Items.Dynamite) < 1):
            change_hat(Hats.Mining_Hat)
            drilling = False
        ground = get_ground_type()
        if ground == Grounds.Sand or ground == Grounds.Limestone:
            break
        if get_pos_z() <= -128:
            change_hat(Hats.Mining_Hat)
            return None
        if get_time() > deadline or get_hardness() >= 10000000 or not dig():
            change_hat(Hats.Mining_Hat)
            return False
    change_hat(Hats.Mining_Hat)
    if get_ground_type() == Grounds.Limestone:
        return x, y
    if get_ground_type() != Grounds.Sand:
        return None
    # 完好塔面相邻高度差至多1；遇缺口或足印外格便回到上一沙柱读基座。
    # 多数样本在外圈只挖1块沙，避免在塔心钻深孔诱发大面积塌方。
    for tx in range(x - 1, -1, -1):
        limit = get_pos_z() - 1
        if not move(West):
            return False
        while get_pos_z() > limit:
            ground = get_ground_type()
            if ground == Grounds.Sand or ground == Grounds.Limestone:
                break
            if not dig():
                return False
        ground = get_ground_type()
        if ground == Grounds.Limestone:
            return tx, y
        if ground != Grounds.Sand:
            if not move(East):
                return False
            return tx + 1, y
    return 0, y


def pyramid_floor_at(x, y, floor):
    # 遇到沙柱已能证明在足印内，找边界无需把整条轴钻穿到基座。
    if not pyramid_move_to(x, y):
        return False
    while get_pos_z() > floor:
        if get_ground_type() == Grounds.Sand:
            return True
        if not dig():
            return False
    return get_pos_z() == floor and get_ground_type() == Grounds.Limestone


def pyramid_edge_bounds(x, y, floor):
    # 同深度石灰岩的连续区间给出基边；探查产生的单层缺口留给统一修补。
    west = pyramid_boundary((x, y), floor, (-1, 0))
    if west == None:
        return None
    x0 = west[0]
    size = get_world_size()
    handle = spawn_drone(pyramid_edge_samples, 0, size - 1, x0, floor, y)
    if handle == None:
        samples = pyramid_edge_samples(0, size - 1, x0, floor, y)
    else:
        samples = wait_for(handle)
    samples.append(y)
    y0 = min(samples)
    y1 = max(samples)
    length = y1 - y0 + 1
    if length != len(samples) or length < 5 or length % 2 != 1 or x0 + length > size:
        quick_print("edge_failed", x0, floor, samples)
        return None
    return x0, x0 + length - 1, y0, y1, floor


def pyramid_edge_samples(lo, hi, x, floor, skip):
    if hi - lo == 1:
        y = lo
        if y >= skip:
            y += 1
        if not pyramid_move_to(x, y):
            return []
        while get_pos_z() > floor:
            if not dig():
                return []
        if get_pos_z() == floor and get_ground_type() == Grounds.Limestone:
            return [y]
        return []
    middle = (lo + hi) // 2
    handle = spawn_drone(pyramid_edge_samples, middle, hi, x, floor, skip)
    samples = pyramid_edge_samples(lo, middle, x, floor, skip)
    if handle == None:
        other = pyramid_edge_samples(middle, hi, x, floor, skip)
    else:
        other = wait_for(handle)
    for y in other:
        samples.append(y)
    return samples


def pyramid_boundary(point, floor, delta):
    # 从已知塔内格沿单轴探查，首个不属于塔的格子只是终止点。
    size = get_world_size()
    x, y = point
    dx, dy = delta
    for _ in range(size):
        nx = x + dx
        ny = y + dy
        if nx < 0 or nx >= size or ny < 0 or ny >= size:
            return x, y
        if not pyramid_floor_at(nx, ny, floor):
            return x, y
        x = nx
        y = ny
    return None


def pyramid_dispatch(job, bounds, layer=0):
    x0, x1, y0, y1, floor = bounds
    handles = []
    results = []
    inset = max(0, layer - 1)
    for x in range(x0 + inset, x1 - inset):
        if num_drones() < max_drones():
            handle = spawn_drone(job, x, bounds, layer)
            if handle != None:
                handles.append(handle)
                continue
        results.append(job(x, bounds, layer))
    results.append(job(x1 - inset, bounds, layer))
    for handle in handles:
        results.append(wait_for(handle))
    for result in results:
        if result == None:
            return None
    return results


def pyramid_clean_fill(x, bounds, _layer):
    # 本列独占，清土后直接尝试补到公式高度；中心始终预留顶块。
    x0, x1, y0, y1, floor = bounds
    cx = (x0 + x1) // 2
    cy = (y0 + y1) // 2
    wasted = 0
    for y in range(y0, y1 + 1):
        if not pyramid_move_to(x, y):
            return None
        target = floor + 1 + min(x - x0, x1 - x, y - y0, y1 - y)
        while get_pos_z() > floor:
            ground = get_ground_type()
            # 高于几何顶面的Sand也须清除，不能仅凭地面类型结束清理。
            if get_pos_z() <= target and (ground == Grounds.Sand or ground == Grounds.Limestone):
                break
            if not dig():
                return None
        if get_pos_z() < floor:
            return None
        if x == cx and y == cy:
            target -= 1
        z = get_pos_z()
        while z < target and num_items(Items.Block) > 0:
            if not place(Grounds.Sand):
                return None
            after = get_pos_z()
            if after != z + 1:
                # 落沙或并发塌方均可能阻止增高，留给清理后的实际缺口修补。
                wasted += 1
                break
            z = after
    return wasted


def pyramid_missing(bounds):
    # 清理结束后再采样；观测合并为三列，施工任务仍按原列独占。
    handles = []
    results = []
    for lo in range(bounds[0], bounds[1] + 1, 3):
        handle = spawn_drone(pyramid_missing_strip, lo, bounds)
        if handle == None:
            results.append(pyramid_missing_strip(lo, bounds))
        else:
            handles.append(handle)
    for handle in handles:
        results.append(wait_for(handle))
    columns = []
    for result in results:
        if result == None:
            return None
        for holes in result:
            columns.append(holes)
    return columns


def pyramid_missing_strip(lo, bounds):
    x0, x1, y0, y1, floor = bounds
    hi = min(lo + 2, x1)
    cx = min(lo + 1, hi)
    columns = []
    for x in range(lo, hi + 1):
        columns.append([])
    for y in range(y0, y1 + 1):
        if not pyramid_move_to(cx, y):
            return None
        for x in range(lo, hi + 1):
            direction = None
            if x < cx:
                direction = West
            elif x > cx:
                direction = East
            z = get_pos_z(direction)
            target = floor + 1 + min(x - x0, x1 - x, y - y0, y1 - y)
            if z < floor or z > target:
                return None
            if z < target:
                columns[x - lo].append((x, y, z, target))
    return columns


def pyramid_repair(columns, bounds, height):
    # 修补期间只有place消耗Block。准确计算每层耗材，库存到达阈值才进入下一层。
    # 这段期间禁止挖掘、补料或其他Block消费；顶块由全部工人返回后的主机放置。
    floor = bounds[4]
    counts = []
    for _ in range(height):
        counts.append(0)
    active = []
    for holes in columns:
        if len(holes) > 0:
            active.append(holes)
        for x, y, z, top in holes:
            for layer in range(z - floor + 1, min(top - floor, height - 1) + 1):
                counts[layer] += 1
    remaining = num_items(Items.Block)
    thresholds = []
    for layer in range(1, height):
        remaining -= counts[layer]
        thresholds.append(remaining)
    if len(active) == 0:
        return True
    jobs = []
    for _ in range(min(len(active), max(1, max_drones() - 1))):
        jobs.append([])
    for i in range(len(active)):
        for hole in active[i]:
            jobs[i % len(jobs)].append(hole)
    deadline = get_time() + 120
    if max_drones() == 1:
        return pyramid_patch_layers(jobs[0], floor, thresholds, deadline)
    handle = spawn_drone(pyramid_patch_group, jobs, 0, len(jobs), floor, thresholds, deadline)
    if handle == None:
        return False
    centered = pyramid_move_to((bounds[0] + bounds[1]) // 2, (bounds[2] + bounds[3]) // 2)
    ok = wait_for(handle)
    return centered and ok


def pyramid_patch_group(jobs, lo, hi, floor, thresholds, deadline):
    # 最多31个叶子，主机保留在中心。派发失败不串行执行依赖同层屏障的任务。
    if hi - lo == 1:
        return pyramid_patch_layers(jobs[lo], floor, thresholds, deadline)
    middle = (lo + hi) // 2
    handle = spawn_drone(pyramid_patch_group, jobs, middle, hi, floor, thresholds, deadline)
    if handle == None:
        return False
    left = pyramid_patch_group(jobs, lo, middle, floor, thresholds, deadline)
    right = wait_for(handle)
    return left and right


def pyramid_patch_layers(holes, floor, thresholds, deadline):
    # 每台机逐层完成自己的列。等待全局本层耗材用完，八邻底层才都已就绪。
    # 失败可能使其他机等待未发生的消费，统一deadline保证所有等待有界。
    for index in range(len(thresholds)):
        target = floor + index + 1
        for x, y, z, top in holes:
            if z >= target or top < target:
                continue
            if get_time() > deadline or not pyramid_move_to(x, y):
                return False
            if get_pos_z() != target - 1 or not place(Grounds.Sand):
                return False
            if get_pos_z() != target:
                return False
        while num_items(Items.Block) > thresholds[index]:
            if get_time() > deadline:
                return False
            # 所在格没有竹子；保持普通悬浮高度，仅用200t动作等待其他列。
            if not hover(1):
                return False
    return True


def pyramid_materials(bounds, needed):
    # 只补实际缺块；基座以外的矿柱也不挖到石灰岩以下。
    x0, x1, y0, y1, floor = bounds
    size = get_world_size()
    for x in range(size):
        for y in range(size):
            if num_items(Items.Block) >= needed:
                return True
            if x0 <= x and x <= x1 and y0 <= y and y <= y1:
                continue
            if not pyramid_move_to(x, y):
                return False
            while get_pos_z() > floor:
                if num_items(Items.Block) >= needed:
                    return True
                if not dig():
                    return False
    return num_items(Items.Block) >= needed


def pyramid_move_to(tx, ty):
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
    pyramids()
