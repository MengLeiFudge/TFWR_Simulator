from __builtins__ import *

# 五个普通岩层入口沿用同一策略：单机连续深钻，按目标资源的入库量停止。
def pumpkin_petrified(target=-1):
    if target != -1 and num_items(Items.Pumpkin) >= target:
        return
    if num_drones() != 1:
        quick_print("请等待其他无人机结束，再开始连续深钻。")
        return
    clear()
    change_hat(Hats.Explosive_Drill)
    jump(Unlocks.Dynamite)
    while target == -1 or num_items(Items.Pumpkin) < target:
        if get_hardness() >= 10000000 or num_items(Items.Dynamite) < 1 or not dig():
            quick_print("深钻停止：硬度达上限、炸药不足或挖掘失败。深度", get_pos_z())
            return


if __name__ == "__main__":
    pumpkin_petrified()
