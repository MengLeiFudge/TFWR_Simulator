from __builtins__ import *
# 完整轮时间：尚无完整实机成绩（2026-12-16 41t 公共周期 P10/G10/H10/F2 新范式，原版 C# 游戏随机 30 轮均值 0:29.432）。
# 32 机重建。每 41 tick 重复同一时刻表，所有分支均补齐整周期。
# delay 和 pass 用于保持相位。先种再读灌木，同一代只允许一个驻点追宝。
GOAL = 9863168
BUSH = Entities.Bush
TREASURE = Entities.Treasure
GOLD = Items.Gold
WS = Items.Weird_Substance

def lb_maze():
    boot0(None)
    clear()

def make_keep():
    keep = {(0, 0), (1, 0), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0), (9, 0), (22, 0), (23, 0), (24, 0), (25, 0), (26, 0), (27, 0), (30, 0), (31, 0), (0, 1), (2, 1), (5, 1), (8, 1), (23, 1), (26, 1), (29, 1), (31, 1), (1, 2), (2, 2), (3, 2), (28, 2), (29, 2), (30, 2), (2, 3), (29, 3), (0, 4), (31, 4), (0, 5), (1, 5), (30, 5), (31, 5), (0, 6), (31, 6), (0, 7), (31, 7), (0, 8), (1, 8), (30, 8), (31, 8), (0, 9), (31, 9), (0, 22), (0, 23), (1, 23), (0, 24), (0, 25), (31, 25), (0, 26), (1, 26), (30, 26), (31, 26), (0, 27), (31, 27), (2, 28), (29, 28), (1, 29), (2, 29), (3, 29), (28, 29), (29, 29), (30, 29), (0, 30), (2, 30), (5, 30), (8, 30), (26, 30), (29, 30), (31, 30), (0, 31), (1, 31), (4, 31), (5, 31), (6, 31), (7, 31), (8, 31), (9, 31), (25, 31), (26, 31), (27, 31), (30, 31), (31, 31), None}
    return keep

def delay8():
    pass
    pass
    pass
    pass
    pass
    pass
    pass
    pass

def delay40():
    delay8()
    delay8()
    delay8()
    delay8()
    delay8()

def delay200():
    delay40()
    delay40()
    delay40()
    delay40()
    delay40()

# 返回检查始终在可能生成的下一 tick，移动前至少还剩三个 tick。

def home0(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay40()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home4(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home8(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home12(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home16(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home20(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home24(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home28(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home32(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home36(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home3(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home7(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home11(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home15(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home19(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home23(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home27(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home31(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home35(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

def home39(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if z:
            if z in mine:
                harvest()
                delay8()
                pass
                pass
                continue
        else:
            pass
            pass
            pass
        pass
        pass
        pass
        pass
        pass

# 生成机和同格种植机同时醒来，状态编号较大的生成机后读。
def generate_maze():
    while True:
        if get_entity_type() == BUSH:
            use_item(WS, 1024)
            pass
            pass
            continue
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass

def station0(mine, near, keep):
    while True:
        if plant(BUSH):
            if num_items(GOLD) >= GOAL:
                return
            pass
            continue
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                home0(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay40()
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        if num_items(GOLD) >= GOAL:
            return
        pass

def station1(mine, near, keep):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home4(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                home4(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home4(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home4(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                home4(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                home4(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay40()
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home4(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass
        pass

def station2(mine, near, keep):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                home8(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home8(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home8(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                home8(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home8(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                home8(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay40()
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                home8(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass
        pass

def station3(mine, near, keep):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home12(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                home12(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                home12(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home12(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                home12(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                home12(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay40()
                continue
            if move(go):
                harvest()
                delay40()
                home12(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass
        pass

def station4(mine, near, keep):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                home16(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home16(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home16(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                home16(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                pass
                home16(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                home16(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay40()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home16(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass
        pass

def station5(mine, near, keep):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home20(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                home20(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                home20(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                pass
                pass
                home20(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                continue
            if move(go):
                harvest()
                pass
                home20(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home20(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay40()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                home20(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass
        pass

def station6(mine, near, keep):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                home24(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                home24(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home24(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                home24(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home24(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                home24(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay40()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home24(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass
        pass

def station7(mine, near, keep):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home28(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                home28(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                home28(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home28(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home28(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home28(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay40()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                home28(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass
        pass

def station8(mine, near, keep):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                home32(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                home32(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay40()
                home32(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home32(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home32(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                home32(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay40()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home32(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass
        pass

def station9(mine, near, keep):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                pass
                home36(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                home36(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home36(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home36(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home36(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home36(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay40()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                home36(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass
        pass

def station10(mine, near, keep):
    while True:
        z = measure()
        if z not in keep:
            harvest()
            pass
            continue
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home3(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                home3(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home3(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home3(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                home3(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    continue
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                home3(back, mine)
                continue
            harvest()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home3(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass

def station11(mine, near, keep):
    while True:
        z = measure()
        if z not in keep:
            harvest()
            pass
            continue
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                home7(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home7(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home7(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                home7(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home7(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    continue
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                home7(back, mine)
                continue
            harvest()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                home7(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass

def station12(mine, near, keep):
    while True:
        z = measure()
        if z not in keep:
            harvest()
            pass
            continue
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home11(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                home11(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                home11(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home11(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                pass
                home11(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    continue
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                home11(back, mine)
                continue
            harvest()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay40()
                home11(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass

def station13(mine, near, keep):
    while True:
        z = measure()
        if z not in keep:
            harvest()
            pass
            continue
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                home15(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home15(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home15(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                home15(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                pass
                home15(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    continue
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                home15(back, mine)
                continue
            harvest()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home15(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass

def station14(mine, near, keep):
    while True:
        z = measure()
        if z not in keep:
            harvest()
            pass
            continue
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home19(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                home19(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                home19(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                pass
                pass
                home19(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                continue
            if move(go):
                harvest()
                pass
                home19(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    continue
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home19(back, mine)
                continue
            harvest()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                home19(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass

def station15(mine, near, keep):
    while True:
        z = measure()
        if z not in keep:
            harvest()
            pass
            continue
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                home23(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                home23(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home23(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                home23(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home23(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    continue
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                home23(back, mine)
                continue
            harvest()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home23(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass

def station16(mine, near, keep):
    while True:
        z = measure()
        if z not in keep:
            harvest()
            pass
            continue
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home27(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                home27(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                home27(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home27(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home27(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    continue
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home27(back, mine)
                continue
            harvest()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                home27(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass

def station17(mine, near, keep):
    while True:
        z = measure()
        if z not in keep:
            harvest()
            pass
            continue
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                home31(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                home31(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                delay40()
                home31(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home31(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home31(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    continue
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                home31(back, mine)
                continue
            harvest()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home31(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass

def station18(mine, near, keep):
    while True:
        z = measure()
        if z not in keep:
            harvest()
            pass
            continue
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                pass
                pass
                pass
                home35(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                home35(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home35(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home35(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home35(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    continue
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home35(back, mine)
                continue
            harvest()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                home35(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass

def station19(mine, near, keep):
    while True:
        z = measure()
        if z not in keep:
            harvest()
            pass
            continue
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                home39(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            continue
        if not z:
            pass
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home39(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                home39(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home39(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home39(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    continue
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                home39(back, mine)
                continue
            harvest()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                home39(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        pass
        pass
        pass

def station20(mine, near, keep):
    while True:
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    continue
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                home0(back, mine)
                continue
            harvest()
            pass
            pass
            continue
        if not z:
            pass
        pass

def station21(mine, near, keep):
    while True:
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            delay8()
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    delay8()
                    continue
                delay8()
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            delay8()
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                pass
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                delay8()
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            delay8()
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                pass
                continue
            if move(go):
                harvest()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home0(back, mine)
                continue
            harvest()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        if not z:
            pass
        z = measure()
        if z in mine:
            go, back = near[z]
            if not go:
                if get_entity_type() == TREASURE:
                    harvest()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
            if move(go):
                harvest()
                delay8()
                home0(back, mine)
                continue
            harvest()
            pass
            pass
            continue
        if not z:
            pass
        pass

# 五层二分派机。所有分支先到位、建本机小表，再按编号进入各自时隙。

def boot0(keep):
    spawn_drone(boot1, keep)
    spawn_drone(boot2, keep)
    spawn_drone(boot4, keep)
    spawn_drone(boot8, keep)
    spawn_drone(boot16, keep)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    mine = {(0, 25), (0, 26), (1, 26), (0, 27)}
    near = {(0, 26): (None, None), (0, 25): (South, North), (1, 26): (East, West), (0, 27): (North, South)}
    delay200()
    delay200()
    delay200()
    pass
    pass
    pass
    pass
    pass
    pass
    station0(mine, near, keep)

def boot1(keep):
    spawn_drone(boot3, keep)
    spawn_drone(boot5, keep)
    spawn_drone(boot9, keep)
    spawn_drone(boot17, keep)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    mine = {(5, 30), (4, 31), (5, 31), (6, 31)}
    near = {(5, 31): (None, None), (5, 30): (South, North), (4, 31): (West, East), (6, 31): (East, West)}
    delay200()
    delay200()
    delay200()
    delay8()
    pass
    pass
    station1(mine, near, keep)

def boot2(keep):
    spawn_drone(boot6, keep)
    spawn_drone(boot10, keep)
    spawn_drone(boot18, keep)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    mine = {(31, 25), (30, 26), (31, 26), (31, 27)}
    near = {(31, 26): (None, None), (31, 25): (South, North), (30, 26): (West, East), (31, 27): (North, South)}
    delay200()
    delay200()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    station2(mine, near, keep)

def boot3(keep):
    spawn_drone(boot7, keep)
    spawn_drone(boot11, keep)
    spawn_drone(boot19, keep)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    mine = {(26, 30), (25, 31), (26, 31), (27, 31)}
    near = {(26, 31): (None, None), (26, 30): (South, North), (25, 31): (West, East), (27, 31): (East, West)}
    delay200()
    delay200()
    delay8()
    delay8()
    pass
    pass
    station3(mine, near, keep)

def boot4(keep):
    spawn_drone(boot12, keep)
    spawn_drone(boot20, keep)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    mine = {(7, 0), (8, 0), (9, 0), (8, 1)}
    near = {(8, 0): (None, None), (7, 0): (West, East), (9, 0): (East, West), (8, 1): (North, South)}
    delay200()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    station4(mine, near, keep)

def boot5(keep):
    spawn_drone(boot13, keep)
    spawn_drone(boot21, keep)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    mine = {(0, 7), (0, 8), (1, 8), (0, 9)}
    near = {(0, 8): (None, None), (0, 7): (South, North), (1, 8): (East, West), (0, 9): (North, South)}
    delay200()
    delay8()
    delay8()
    delay8()
    pass
    pass
    station5(mine, near, keep)

def boot6(keep):
    spawn_drone(boot14, keep)
    spawn_drone(boot22, keep)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    mine = {(22, 0), (23, 0), (24, 0), (23, 1)}
    near = {(23, 0): (None, None), (22, 0): (West, East), (24, 0): (East, West), (23, 1): (North, South)}
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    station6(mine, near, keep)

def boot7(keep):
    spawn_drone(boot15, keep)
    spawn_drone(boot23, keep)
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    mine = {(31, 7), (30, 8), (31, 8), (31, 9)}
    near = {(31, 8): (None, None), (31, 7): (South, North), (30, 8): (West, East), (31, 9): (North, South)}
    delay8()
    delay8()
    delay8()
    delay8()
    pass
    pass
    station7(mine, near, keep)

def boot8(keep):
    spawn_drone(boot24, keep)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    mine = {(0, 22), (0, 23), (1, 23), (0, 24)}
    near = {(0, 23): (None, None), (0, 22): (South, North), (1, 23): (East, West), (0, 24): (North, South)}
    delay8()
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    station8(mine, near, keep)

def boot9(keep):
    spawn_drone(boot25, keep)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    mine = {(8, 30), (7, 31), (8, 31), (9, 31)}
    near = {(8, 31): (None, None), (8, 30): (South, North), (7, 31): (West, East), (9, 31): (East, West)}
    delay40()
    pass
    pass
    station9(mine, near, keep)

def boot10(keep):
    spawn_drone(boot26, keep)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    delay200()
    delay200()
    delay200()
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    pass
    generate_maze()

def boot11(keep):
    spawn_drone(boot27, keep)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    delay200()
    delay200()
    delay200()
    delay8()
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    generate_maze()

def boot12(keep):
    spawn_drone(boot28, keep)
    move(West)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    delay200()
    delay200()
    delay8()
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    pass
    generate_maze()

def boot13(keep):
    spawn_drone(boot29, keep)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(South)
    delay200()
    delay200()
    delay40()
    pass
    pass
    pass
    generate_maze()

def boot14(keep):
    spawn_drone(boot30, keep)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    delay200()
    delay40()
    pass
    pass
    pass
    pass
    pass
    pass
    pass
    generate_maze()

def boot15(keep):
    spawn_drone(boot31, keep)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    delay200()
    delay40()
    delay8()
    pass
    pass
    pass
    generate_maze()

def boot16(keep):
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    delay40()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    pass
    generate_maze()

def boot17(keep):
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    delay40()
    delay8()
    delay8()
    pass
    pass
    pass
    generate_maze()

def boot18(keep):
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    move(South)
    delay40()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    pass
    generate_maze()

def boot19(keep):
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(South)
    delay40()
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    generate_maze()

def boot20(keep):
    mine = {(0, 0), (1, 0), (0, 1)}
    keep = make_keep()
    near = {(0, 0): (None, None), (1, 0): (East, West), (0, 1): (North, South)}
    delay200()
    delay200()
    delay200()
    delay200()
    delay200()
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    station10(mine, near, keep)

def boot21(keep):
    move(West)
    mine = {(30, 0), (31, 0), (31, 1)}
    keep = make_keep()
    near = {(31, 0): (None, None), (30, 0): (West, East), (31, 1): (North, South)}
    delay200()
    delay200()
    delay200()
    delay200()
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    delay8()
    delay8()
    pass
    pass
    station11(mine, near, keep)

def boot22(keep):
    move(South)
    mine = {(0, 30), (0, 31), (1, 31)}
    keep = make_keep()
    near = {(0, 31): (None, None), (0, 30): (South, North), (1, 31): (East, West)}
    delay200()
    delay200()
    delay200()
    delay200()
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    station12(mine, near, keep)

def boot23(keep):
    move(West)
    move(South)
    mine = {(31, 30), (30, 31), (31, 31)}
    keep = make_keep()
    near = {(31, 31): (None, None), (31, 30): (South, North), (30, 31): (West, East)}
    delay200()
    delay200()
    delay200()
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    delay40()
    pass
    pass
    station13(mine, near, keep)

def boot24(keep):
    move(East)
    move(East)
    move(South)
    move(South)
    move(South)
    mine = {(2, 28), (1, 29), (2, 29), (3, 29), (2, 30)}
    keep = make_keep()
    near = {(2, 29): (None, None), (2, 28): (South, North), (1, 29): (West, East), (3, 29): (East, West), (2, 30): (North, South)}
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    delay8()
    delay8()
    pass
    pass
    station14(mine, near, keep)

def boot25(keep):
    move(West)
    move(West)
    move(West)
    move(South)
    move(South)
    move(South)
    mine = {(29, 28), (28, 29), (29, 29), (30, 29), (29, 30)}
    keep = make_keep()
    near = {(29, 29): (None, None), (29, 28): (South, North), (28, 29): (West, East), (30, 29): (East, West), (29, 30): (North, South)}
    delay200()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    station15(mine, near, keep)

def boot26(keep):
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    mine = {(4, 0), (5, 0), (6, 0), (5, 1)}
    keep = make_keep()
    near = {(5, 0): (None, None), (4, 0): (West, East), (6, 0): (East, West), (5, 1): (North, South)}
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    delay40()
    delay8()
    station16(mine, near, keep)

def boot27(keep):
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    mine = {(0, 4), (0, 5), (1, 5), (0, 6)}
    keep = make_keep()
    near = {(0, 5): (None, None), (0, 4): (South, North), (1, 5): (East, West), (0, 6): (North, South)}
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    delay40()
    delay8()
    pass
    pass
    pass
    pass
    station17(mine, near, keep)

def boot28(keep):
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    move(West)
    mine = {(25, 0), (26, 0), (27, 0), (26, 1)}
    keep = make_keep()
    near = {(26, 0): (None, None), (25, 0): (West, East), (27, 0): (East, West), (26, 1): (North, South)}
    delay200()
    delay40()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    station18(mine, near, keep)

def boot29(keep):
    move(West)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    mine = {(31, 4), (30, 5), (31, 5), (31, 6)}
    keep = make_keep()
    near = {(31, 5): (None, None), (31, 4): (South, North), (30, 5): (West, East), (31, 6): (North, South)}
    delay200()
    delay40()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    station19(mine, near, keep)

def boot30(keep):
    move(East)
    move(East)
    move(North)
    move(North)
    mine = {(2, 1), (1, 2), (2, 2), (3, 2), (2, 3)}
    near = {(2, 2): (None, None), (2, 1): (South, North), (1, 2): (West, East), (3, 2): (East, West), (2, 3): (North, South)}
    delay200()
    delay200()
    delay200()
    delay200()
    delay200()
    station20(mine, near, keep)

def boot31(keep):
    move(West)
    move(West)
    move(West)
    move(North)
    move(North)
    mine = {(29, 1), (28, 2), (29, 2), (30, 2), (29, 3)}
    near = {(29, 2): (None, None), (29, 1): (South, North), (28, 2): (West, East), (30, 2): (East, West), (29, 3): (North, South)}
    delay200()
    delay200()
    delay200()
    delay200()
    station21(mine, near, keep)

if __name__ == "__main__":
    lb_maze()
