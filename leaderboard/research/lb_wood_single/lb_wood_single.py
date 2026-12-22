from __builtins__ import *
# 完整轮时间：4:00.363（Rust 随机 50 轮，SE 0.268s；原版 C# 随机 16 轮 4:00.374，SE 0.367s；留出 60 种子配对 -2.938s，2026-12-22）。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 8×8 边框折半多米诺（shift_x=1，8 格永久 k=0 核心）+ 分层无轮询浇水 + 首圈前向拒胡萝卜 + 布尔状态机与精确尾段配额。


def lb_wood_single():
    #@entry_globals
    global c_hay
    global c_wood
    global tail_need
    cost = get_cost(Entities.Carrot)
    c_hay = cost[Items.Hay]
    c_wood = cost[Items.Wood]
    tail_need = 500000000
    pass  #@main_body


#@common
def soak():
    while num_items(Items.Water) < 4:
        continue
    use_item(Items.Water, 4)
