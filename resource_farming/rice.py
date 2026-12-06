from __builtins__ import *
# 全科技功能版：水稻两层粘土流水，单文件入口，来源 lb_rice.py。
# 机制：先沿列挖到粘土，在粘土上播稻；收掉首层后该格变干稻梯田，再挖回粘土种第二层并收起。
# 分工：按当前田宽隔列切给各机，机位不足时就地执行同一份；每批等全部份额回收后才开下一批，
# 避免半片田换工时丢掉已挖好的粘土面。

DIG_LIMIT = 128
BATCH_SECONDS = 3600.0
WATER_LEVEL = 0.75


def rice():
    set_world_size(0)  # ty: ignore[invalid-argument-type]  原版以 0 解除临时边长限制，后续扩田恢复生效。
    clear()
    if num_items(Items.Water) == 0:
        quick_print("水稻：水源为空，两层成熟等待会变长")
    batch = 0
    while True:
        size = get_world_size()
        workers = min(max_drones(), size)
        deadline = get_time() + BATCH_SECONDS
        ok = True
        handles = []
        for owner in range(workers - 1):
            handle = spawn_drone(rice_columns, owner, workers, size, deadline)
            if handle == None:
                ok = rice_columns(owner, workers, size, deadline) and ok
            else:
                handles.append(handle)
        # 主机取最后一份，余数并入，与前面的份额不重叠也不留空。
        ok = rice_columns(workers - 1, workers, size, deadline) and ok
        for handle in handles:
            ok = wait_for(handle) and ok
        quick_print("rice_batch", batch, ok, get_time(), num_items(Items.Rice))
        if not ok:
            quick_print("水稻：本批未完成，停止：检查机位、水量与地表情形。", batch)
            return
        batch += 1
        clear()  # 两层用完后回到地表，重新开梯田。


def rice_columns(first, stride, size, deadline):
    planted = []
    for x in range(first, size, stride):
        if not rice_move_to(x, 0, size):
            quick_print("水稻：无法移动到列首。", x)
            return False
        for y in range(size):
            ground = get_ground_type()
            digs = 0
            while ground != Grounds.Clay and ground != Grounds.Rock and digs < DIG_LIMIT:
                if get_time() > deadline or not dig():
                    quick_print("水稻：挖掘超时或受阻。", x, y, get_pos_z())
                    return False
                ground = get_ground_type()
                digs += 1
            if ground == Grounds.Clay:
                if not plant(Entities.Rice):
                    quick_print("水稻：粘土层无法播种。", x, y)
                    return False
                rice_water()
                planted.append((x, y))
            elif ground == Grounds.Rock:
                quick_print("水稻：本格挖到岩石层，跳过。", x, y)
            if not move(North):
                quick_print("水稻：无法沿列移动。", x, y)
                return False
    second = []
    for x, y in planted:
        if not rice_move_to(x, y, size):
            quick_print("水稻：无法回到首层格子。", x, y)
            return False
        if not rice_wait(deadline):
            quick_print("水稻：首层成熟超时。", x, y, get_time())
            return False
        if get_entity_type() == Entities.Rice:
            if not harvest():
                quick_print("水稻：首层收割失败。", x, y)
                return False
            if get_ground_type() == Grounds.Dry_Rice_Terrace:
                if get_time() > deadline or not dig():
                    quick_print("水稻：第二层挖掘超时或受阻。", x, y)
                    return False
                if get_ground_type() == Grounds.Clay:
                    if not plant(Entities.Rice):
                        quick_print("水稻：第二层无法播种。", x, y)
                        return False
                    rice_water()
                    second.append((x, y))
    for x, y in second:
        if not rice_move_to(x, y, size):
            quick_print("水稻：无法回到第二层格子。", x, y)
            return False
        if not rice_wait(deadline):
            quick_print("水稻：第二层成熟超时。", x, y, get_time())
            return False
        if get_entity_type() == Entities.Rice and not harvest():
            quick_print("水稻：第二层收割失败。", x, y)
            return False
    return True


def rice_wait(deadline):
    # 稻子只按成熟与否结算，等不到成熟就交给时限报告。
    while get_entity_type() == Entities.Rice and not can_harvest():
        if get_time() > deadline:
            return False
        do_a_flip()
    return True


def rice_water():
    # 缺水只影响成熟速度；库存不足时保持现状，由入口在空仓时报告。
    if get_water() < WATER_LEVEL and num_items(Items.Water) >= 4:
        use_item(Items.Water, 4)


def rice_move_to(tx, ty, size):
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
    rice()
