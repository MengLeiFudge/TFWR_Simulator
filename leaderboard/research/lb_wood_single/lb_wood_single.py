from __builtins__ import *
# 完整轮时间：4:12.347（原版游戏随机 29/29 轮，自适应 95% CI ±1.655 秒，实机待验证）。
# Copyright (c) 2026 enihsyou；MIT许可见enihsyou_LICENSE.txt。
# 实体码：1 草，2 灌木，3 胡萝卜。生产树由 growing 单独记录。


def lb_wood_single():
    #@entry_globals
    global c_hay
    global c_wood
    global finish_sweep
    cost = get_cost(Entities.Carrot)
    c_hay = cost[Items.Hay]
    c_wood = cost[Items.Wood]
    lap = 0
    finish_sweep = False
    while True:
        pass  #@walk


#@even
def visit_even():
    #@visit_globals
    c = wish
    e = entity
    if growing:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                pass
        harvest()
        if num_items(Items.Wood) >= 500000000:
            return True
        e = 1
    elif not c:
        if e == 1:
            if num_items(Items.Hay) < 4096 and can_harvest():
                harvest()
        elif e == 2:
            harvest()
            e = 1
    if c:
        #@release
        if c == 2:
            if e != 2:
                plant(Entities.Bush)
        elif e == 2:
            harvest()
        entity = c
        growing = False
        return False
    if finish_sweep:
        growing = False
        entity = e
        return False
    if wet_due:
        amount = min(num_items(Items.Water), 4)
        if not amount:
            while not num_items(Items.Water):
                pass
            amount = 1
        use_item(Items.Water, amount)
        wet_due = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity = 1
    growing = True
    return False


#@odd
def visit_odd():
    #@visit_globals
    c = wish
    if c:
        #@release
        e = entity
        if e == c:
            return
        if c == 3:
            if num_items(Items.Hay) >= c_hay and num_items(Items.Wood) >= c_wood:
                if not soil:
                    till()
                    soil = True
                elif e:
                    harvest()
                plant(Entities.Carrot)
                entity = 3
                return
            c = 2
            if e == 2:
                return
        if c == 1 and soil:
            till()
            soil = False
        else:
            if e > 1:
                harvest()
            if c == 2:
                plant(Entities.Bush)
        entity = c
