from __builtins__ import *
# 分区种树，留白保留自然长草。树请求的伴生物恰好是留白处的草时，
# 先施肥感染，再收割，就能把一部分加成后的木材转成怪异物质。


def weird_substance():
    set_world_size(0)
    clear()
    size = get_world_size()
    if num_items(Items.Fertilizer) < 1:
        quick_print("怪异物质：请准备肥料。")
        return
    width = (size + 1) // 2
    workers = min(max_drones(), width * width)
    while num_items(Items.Fertilizer) > 0:
        handles = []
        healthy = True
        for worker in range(1, workers):
            handle = spawn_drone(infect_strip, worker, workers, size, width)
            if handle == None:
                healthy = False
                break
            handles.append(handle)
        if not infect_strip(0, workers, size, width):
            healthy = False
        for handle in handles:
            if not wait_for(handle):
                healthy = False
        if not healthy:
            if num_items(Items.Fertilizer) > 0:
                quick_print("怪异物质：施肥或收割失败。")
                return
            break
    quick_print("怪异物质：肥料用完。")


def infect_strip(worker, workers, size, width):
    count = width * width
    if size % 2 != 0 and size > 1:
        # 奇数边长两端在地表相接，末行末列留草，避免首末两棵树相邻。
        count = (width - 1) ** 2
    row_width = width
    if size % 2 != 0 and size > 1:
        row_width -= 1
    for slot in range(worker * count // workers, (worker + 1) * count // workers):
        if num_items(Items.Fertilizer) < 1:
            return False
        move_to(2 * (slot % row_width), 2 * (slot // row_width), size)
        if get_entity_type() == Entities.Tree and can_harvest():
            if not use_item(Items.Fertilizer) or not harvest():
                return False
        if get_entity_type() != Entities.Tree:
            # 先留住自然草地上的伴生请求；抽不到也保留最后一棵树正常生产。
            for attempt in range(12):
                if get_entity_type() != None:
                    harvest()
                if not plant(Entities.Tree):
                    return False
                companion = get_companion()
                if companion != None and companion[0] == Entities.Grass:
                    x, y = companion[1]
                    if x % 2 != 0 or y % 2 != 0 or x >= 2 * row_width or y >= 2 * row_width:
                        break
        if get_water() < 0.5 and num_items(Items.Water) >= 2:
            use_item(Items.Water, 2)
    return True


def move_to(x, y, size):
    for delta, forward, backward in [((x - get_pos_x()) % size, East, West), ((y - get_pos_y()) % size, North, South)]:
        if delta <= size // 2:
            for _ in range(delta):
                move(forward)
        else:
            for _ in range(size - delta):
                move(backward)


if __name__ == "__main__":
    weird_substance()
