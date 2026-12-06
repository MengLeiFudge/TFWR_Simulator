from __builtins__ import *

# 建材深钻：唯一爆破钻连续向下爆破，全程只占一台无人机和一份一份的炸药。
# 采矿大师按 60 游戏秒滑动窗口核对实际 Block 净增，达到 1000000 才报告数量条件。
ACHIEVEMENT_SECONDS = 60
ACHIEVEMENT_BLOCKS = 1000000
SAMPLE_INTERVAL = 16


def block():
    set_world_size(0)
    clear()
    if num_unlocked(Unlocks.Dynamite) < 1 or num_unlocked(Unlocks.Jump) < 1:
        quick_print("建材深钻需要先解锁炸药与爆破跳转，停止。")
        return False
    if num_unlocked(Unlocks.Explosive_Drill) < 1:
        quick_print("建材深钻需要爆炸钻，停止。")
        return False
    if num_drones() != 1:
        quick_print("建材深钻只占一台无人机，请等其它无人机结束后再启动。")
        return False
    if num_items(Items.Dynamite) < 1:
        quick_print("建材深钻：请准备炸药。")
        return
    # 清场后记录初始库存，窗口计入首次跃层和挖掘。
    window = [(get_time(), num_items(Items.Block))]
    head = 0
    marked = False
    change_hat(Hats.Explosive_Drill)
    jump(Unlocks.Dynamite)
    steps = 0
    while True:
        if steps % SAMPLE_INTERVAL == 0 and get_hardness() >= 10000000:
            quick_print("建材深钻到达不可挖层，停止：z", get_pos_z(), "Block", num_items(Items.Block))
            return False
        # 原版炸药为 0 时仍可能普通手挖成功，不能把这种返回当持续爆破。
        if num_items(Items.Dynamite) < 1:
            quick_print("建材深钻炸药耗尽，停止：z", get_pos_z(), "Block", num_items(Items.Block))
            return False
        if not dig():
            quick_print("建材深钻挖掘失败，停止：z", get_pos_z(), "Block", num_items(Items.Block))
            return False
        steps += 1
        if steps % SAMPLE_INTERVAL != 0:
            continue
        now = get_time()
        stock = num_items(Items.Block)
        window.append((now, stock))
        while now - window[head][0] > ACHIEVEMENT_SECONDS:
            head += 1
        gained = stock - window[head][1]
        if not marked and gained >= ACHIEVEMENT_BLOCKS:
            quick_print("采矿大师数量条件已达到：窗口游戏秒", now - window[head][0], "实际净增", gained, "Block。")
            marked = True
        if (steps // SAMPLE_INTERVAL) % 16 == 0:
            quick_print("block_drill", steps, "z", get_pos_z(), "游戏时间", now, "窗口净增", gained)
        # 只按下标淘汰旧窗口，避免每次从列表头删除而反复搬移全部历史。
        if head >= 1024:
            window = window[head:]
            head = 0


if __name__ == "__main__":
    block()
