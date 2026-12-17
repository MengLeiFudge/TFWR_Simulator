from __builtins__ import *
# 完整轮时间：4:03.578（原版 C# 游戏随机，40 轮，SE 0.350s，24 种子配对 -1.080s 23/24 胜，2026-12-17）。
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
    while num_items(Items.Wood) < 481649920:
        pass  #@walk_fast
    while True:
        pass  #@walk


#@common
def soak():
    while num_items(Items.Water) < 4:
        continue
    use_item(Items.Water, 4)


#@core_fast
def visit_core_fast():
    #@visit_globals
    c = wish
    e = entity
    if growing:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
        harvest()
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
        return
    if wet_due:
        soak()
        wet_due = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity = 1
    growing = True


#@core
def visit_core():
    #@visit_globals
    c = wish
    e = entity
    if growing:
        if not can_harvest():
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
            while not can_harvest():
                continue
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
        soak()
        wet_due = False
    plant(Entities.Tree)
    while REJECT_WISH[get_companion()]():
        harvest()
        plant(Entities.Tree)
    entity = 1
    growing = True
    return False


#@support
def visit_support():
    #@visit_globals
    c = wish
    needs_work = dirty
    #@release
    if needs_work:
        e = entity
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
