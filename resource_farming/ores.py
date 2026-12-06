from __builtins__ import *

# 地下矿物统一入口：同时高速获取建材、煤、铁和石英。
# 已解锁爆破钻且有炸药时，使用游戏机制允许的单机唯一爆破钻连续深钻，撞到硬度上限自动换新图续钻；
# 未解锁爆破钻或暂时缺炸药时，回退为多机戴采矿帽按列轮换下挖，保证随时可运行且持续不停。
ACHIEVEMENT_SECONDS = 60
ACHIEVEMENT_BLOCKS = 1000000
SAMPLE_INTERVAL = 16
FALLBACK_BOTTOM = -64
FALLBACK_STEPS = 72


def ores():
    set_world_size(0)
    clear()
    while True:
        if num_unlocked(Unlocks.Explosive_Drill) > 0 and num_items(Items.Dynamite) >= 1:
            if not drill_round():
                # 炸药耗尽时自动切到采矿帽回退，不再直接停机。
                if num_items(Items.Dynamite) < 1:
                    quick_print("炸药不足，暂时切换为多机采矿帽挖掘。")
                    fallback_round()
        else:
            fallback_round()


def drill_round():
    clear()
    if num_drones() != 1:
        quick_print("请等待其他无人机结束，再启用唯一爆破钻。")
        return False
    change_hat(Hats.Explosive_Drill)
    jump(Unlocks.Dynamite)
    history = [(get_time(), num_items(Items.Block))]
    head = 0
    reported = False
    dug = 0
    while num_items(Items.Dynamite) >= 1:
        if get_hardness() >= 10000000 or not dig():
            return True
        dug += 1
        if dug % SAMPLE_INTERVAL != 0:
            continue
        now = get_time()
        blocks = num_items(Items.Block)
        history.append((now, blocks))
        while head + 1 < len(history) and now - history[head + 1][0] >= ACHIEVEMENT_SECONDS:
            head += 1
        if not reported and blocks - history[head][1] >= ACHIEVEMENT_BLOCKS:
            quick_print("采矿大师窗口已达标：", blocks - history[head][1], "建材，用时", now - history[head][0])
            reported = True
    return False


def fallback_round():
    clear()
    size = get_world_size()
    workers = min(max_drones(), size * size)
    starts = fallback_starts(workers, size)
    handles = []
    for i in range(1, workers):
        handle = spawn_drone(fallback_worker, starts[i], size)
        if handle != None:
            handles.append(handle)
    fallback_worker(starts[0], size)
    for handle in handles:
        wait_for(handle)


def fallback_starts(workers, size):
    side = 1
    while side * side < workers:
        side += 1
    step = size // side
    if step < 1:
        step = 1
    starts = []
    for i in range(workers):
        sx = (i % side) * step + step // 2
        sy = (i // side) * step + step // 2
        if sx >= size:
            sx = size - 1
        if sy >= size:
            sy = size - 1
        starts.append((sx, sy))
    return starts


def fallback_worker(start, size):
    change_hat(Hats.Mining_Hat)
    move_to(start[0], start[1], size)
    for _ in range(FALLBACK_STEPS):
        if get_pos_z() <= FALLBACK_BOTTOM or not dig():
            return


def move_to(tx, ty, size):
    dx = (tx - get_pos_x()) % size
    if dx <= size // 2:
        for _ in range(dx):
            move(East)
    else:
        for _ in range(size - dx):
            move(West)
    dy = (ty - get_pos_y()) % size
    if dy <= size // 2:
        for _ in range(dy):
            move(North)
    else:
        for _ in range(size - dy):
            move(South)


if __name__ == "__main__":
    ores()
