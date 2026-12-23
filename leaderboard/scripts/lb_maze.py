from __builtins__ import *
# 完整轮时间：0:28.565（2026-12-23 V3.3 B=205 5×41 不相交边界驻点 + 无死锁 wait-change；Rust 100/100 零死锁 28.565s、Rust 40/40 -0.959s、C# 4/4 -0.874s）。
GOAL = 9863168
BUSH = Entities.Bush
HEDGE = Entities.Hedge
TREASURE = Entities.Treasure
GOLD = Items.Gold
WS = Items.Weird_Substance

def lb_maze():
    boot0(None)
    clear()

def make_keep():
    keep = {(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0), (30, 0), (31, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (31, 1), (0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (0, 5), (1, 5), (2, 5), (3, 5), (0, 6), (1, 6), (2, 6), (0, 7), (1, 7), (0, 8), (0, 30), (31, 30), (0, 31), (1, 31), (30, 31), (31, 31), None}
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

def home41_0(back, mine):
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
        if not z:
            move(back)
            delay8()
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_4(back, mine):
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
        if not z:
            move(back)
            delay8()
            delay8()
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_8(back, mine):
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
        if not z:
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_12(back, mine):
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
        if not z:
            move(back)
            delay8()
            delay8()
            delay8()
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_16(back, mine):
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
        if not z:
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_20(back, mine):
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
        if not z:
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_24(back, mine):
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
        if not z:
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
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_28(back, mine):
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
        if not z:
            move(back)
            delay40()
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_32(back, mine):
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
        if not z:
            move(back)
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_36(back, mine):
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
        if not z:
            move(back)
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_3(back, mine):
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
        if not z:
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
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_7(back, mine):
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
        if not z:
            move(back)
            delay8()
            delay8()
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_11(back, mine):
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
        if not z:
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
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_15(back, mine):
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
        if not z:
            move(back)
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_19(back, mine):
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
        if not z:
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
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_23(back, mine):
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
        if not z:
            move(back)
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_27(back, mine):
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
        if not z:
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
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home41_31(back, mine):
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
        if not z:
            move(back)
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home205_34(back, mine):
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            pass
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            pass
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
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
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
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
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
            delay40()
            delay40()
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
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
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
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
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
            delay40()
            delay40()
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
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay40()
            delay40()
            pass
            pass
            pass
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay8()
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            delay40()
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
            delay40()
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            delay40()
            delay8()
            pass
            pass
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay40()
            pass
            pass
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home205_38(back, mine):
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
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
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay8()
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
            delay200()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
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
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            return
        pass
        pass
        if not measure():
            move(back)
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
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
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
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
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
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
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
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
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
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
            delay40()
            delay40()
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
        if not z:
            move(back)
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay8()
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            delay40()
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
            delay40()
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
        if not z:
            move(back)
            delay40()
            delay8()
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home205_120(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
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
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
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
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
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
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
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
            delay40()
            delay40()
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
        if not z:
            move(back)
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            delay40()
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
            delay40()
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
        if not z:
            move(back)
            delay40()
            delay8()
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        delay8()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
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
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay8()
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
            delay200()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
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
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay8()
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            return
        pass
        pass
        if not measure():
            move(back)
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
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
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def home205_202(back, mine):
    while True:
        pass
        pass
        pass
        if not measure():
            move(back)
            delay200()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        if not measure():
            move(back)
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
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            pass
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay40()
            return
        pass
        pass
        if not measure():
            move(back)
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            delay8()
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
            delay40()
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
            delay40()
            delay40()
            delay40()
            delay8()
            delay8()
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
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
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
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
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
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
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
            delay40()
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
            delay40()
            delay40()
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
        if not z:
            move(back)
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay40()
            delay8()
            pass
            pass
            pass
            pass
            continue
        delay8()
        if not measure():
            move(back)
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
            delay40()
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
            delay40()
            delay8()
            delay8()
            pass
            pass
            return
        pass
        pass
        if not measure():
            move(back)
            delay40()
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
        if not z:
            move(back)
            delay40()
            delay8()
            pass
            pass
            return
        if z in mine:
            harvest()
            delay40()
            delay8()
            pass
            pass
            pass
            continue
        delay8()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
            delay8()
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
            return
        pass
        pass
        if not measure():
            move(back)
            delay8()
            delay8()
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
            return
        pass
        pass
        z = measure()
        if not z:
            move(back)
            delay8()
            pass
            return
        if z in mine:
            harvest()
            delay8()
            pass
            pass
            continue
        pass
        pass
        pass
        pass
        pass

def wc41_0(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay40()
        return 1
    return 0

def wait_clear41_0(z):
    s = {z}
    if wc41_0(s):
        return
    if wc41_0(s):
        return
    if wc41_0(s):
        return
    if wc41_0(s):
        return
    if wc41_0(s):
        return
    if wc41_0(s):
        return
    if wc41_0(s):
        return
    if wc41_0(s):
        return
    if wc41_0(s):
        return
    if wc41_0(s):
        return
    if wc41_0(s):
        return
    if wc41_0(s):
        return
    return

def wc41_4(s):
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_4(z):
    s = {z}
    if wc41_4(s):
        return
    if wc41_4(s):
        return
    if wc41_4(s):
        return
    if wc41_4(s):
        return
    if wc41_4(s):
        return
    if wc41_4(s):
        return
    if wc41_4(s):
        return
    if wc41_4(s):
        return
    if wc41_4(s):
        return
    if wc41_4(s):
        return
    if wc41_4(s):
        return
    if wc41_4(s):
        return
    pass
    pass
    pass
    pass
    return

def wc41_8(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_8(z):
    s = {z}
    if wc41_8(s):
        return
    if wc41_8(s):
        return
    if wc41_8(s):
        return
    if wc41_8(s):
        return
    if wc41_8(s):
        return
    if wc41_8(s):
        return
    if wc41_8(s):
        return
    if wc41_8(s):
        return
    if wc41_8(s):
        return
    if wc41_8(s):
        return
    if wc41_8(s):
        return
    if wc41_8(s):
        return
    delay8()
    return

def wc41_12(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_12(z):
    s = {z}
    if wc41_12(s):
        return
    if wc41_12(s):
        return
    if wc41_12(s):
        return
    if wc41_12(s):
        return
    if wc41_12(s):
        return
    if wc41_12(s):
        return
    if wc41_12(s):
        return
    if wc41_12(s):
        return
    if wc41_12(s):
        return
    if wc41_12(s):
        return
    if wc41_12(s):
        return
    if wc41_12(s):
        return
    delay8()
    pass
    pass
    pass
    pass
    return

def wc41_16(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_16(z):
    s = {z}
    if wc41_16(s):
        return
    if wc41_16(s):
        return
    if wc41_16(s):
        return
    if wc41_16(s):
        return
    if wc41_16(s):
        return
    if wc41_16(s):
        return
    if wc41_16(s):
        return
    if wc41_16(s):
        return
    if wc41_16(s):
        return
    if wc41_16(s):
        return
    if wc41_16(s):
        return
    if wc41_16(s):
        return
    delay8()
    delay8()
    return

def wc41_20(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_20(z):
    s = {z}
    if wc41_20(s):
        return
    if wc41_20(s):
        return
    if wc41_20(s):
        return
    if wc41_20(s):
        return
    if wc41_20(s):
        return
    if wc41_20(s):
        return
    if wc41_20(s):
        return
    if wc41_20(s):
        return
    if wc41_20(s):
        return
    if wc41_20(s):
        return
    if wc41_20(s):
        return
    if wc41_20(s):
        return
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    return

def wc41_24(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_24(z):
    s = {z}
    if wc41_24(s):
        return
    if wc41_24(s):
        return
    if wc41_24(s):
        return
    if wc41_24(s):
        return
    if wc41_24(s):
        return
    if wc41_24(s):
        return
    if wc41_24(s):
        return
    if wc41_24(s):
        return
    if wc41_24(s):
        return
    if wc41_24(s):
        return
    if wc41_24(s):
        return
    if wc41_24(s):
        return
    delay8()
    delay8()
    delay8()
    return

def wc41_28(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_28(z):
    s = {z}
    if wc41_28(s):
        return
    if wc41_28(s):
        return
    if wc41_28(s):
        return
    if wc41_28(s):
        return
    if wc41_28(s):
        return
    if wc41_28(s):
        return
    if wc41_28(s):
        return
    if wc41_28(s):
        return
    if wc41_28(s):
        return
    if wc41_28(s):
        return
    if wc41_28(s):
        return
    if wc41_28(s):
        return
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    return

def wc41_32(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    return 0

def wait_clear41_32(z):
    s = {z}
    if wc41_32(s):
        return
    if wc41_32(s):
        return
    if wc41_32(s):
        return
    if wc41_32(s):
        return
    if wc41_32(s):
        return
    if wc41_32(s):
        return
    if wc41_32(s):
        return
    if wc41_32(s):
        return
    if wc41_32(s):
        return
    if wc41_32(s):
        return
    if wc41_32(s):
        return
    if wc41_32(s):
        return
    delay8()
    delay8()
    delay8()
    delay8()
    return

def wc41_36(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_36(z):
    s = {z}
    if wc41_36(s):
        return
    if wc41_36(s):
        return
    if wc41_36(s):
        return
    if wc41_36(s):
        return
    if wc41_36(s):
        return
    if wc41_36(s):
        return
    if wc41_36(s):
        return
    if wc41_36(s):
        return
    if wc41_36(s):
        return
    if wc41_36(s):
        return
    if wc41_36(s):
        return
    if wc41_36(s):
        return
    delay8()
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    return

def wc41_3(s):
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        return 1
    return 0

def wait_clear41_3(z):
    s = {z}
    if wc41_3(s):
        return
    if wc41_3(s):
        return
    if wc41_3(s):
        return
    if wc41_3(s):
        return
    if wc41_3(s):
        return
    if wc41_3(s):
        return
    if wc41_3(s):
        return
    if wc41_3(s):
        return
    if wc41_3(s):
        return
    if wc41_3(s):
        return
    if wc41_3(s):
        return
    if wc41_3(s):
        return
    pass
    pass
    pass
    return

def wc41_7(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_7(z):
    s = {z}
    if wc41_7(s):
        return
    if wc41_7(s):
        return
    if wc41_7(s):
        return
    if wc41_7(s):
        return
    if wc41_7(s):
        return
    if wc41_7(s):
        return
    if wc41_7(s):
        return
    if wc41_7(s):
        return
    if wc41_7(s):
        return
    if wc41_7(s):
        return
    if wc41_7(s):
        return
    if wc41_7(s):
        return
    pass
    pass
    pass
    pass
    pass
    pass
    pass
    return

def wc41_11(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        return 1
    return 0

def wait_clear41_11(z):
    s = {z}
    if wc41_11(s):
        return
    if wc41_11(s):
        return
    if wc41_11(s):
        return
    if wc41_11(s):
        return
    if wc41_11(s):
        return
    if wc41_11(s):
        return
    if wc41_11(s):
        return
    if wc41_11(s):
        return
    if wc41_11(s):
        return
    if wc41_11(s):
        return
    if wc41_11(s):
        return
    if wc41_11(s):
        return
    delay8()
    pass
    pass
    pass
    return

def wc41_15(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_15(z):
    s = {z}
    if wc41_15(s):
        return
    if wc41_15(s):
        return
    if wc41_15(s):
        return
    if wc41_15(s):
        return
    if wc41_15(s):
        return
    if wc41_15(s):
        return
    if wc41_15(s):
        return
    if wc41_15(s):
        return
    if wc41_15(s):
        return
    if wc41_15(s):
        return
    if wc41_15(s):
        return
    if wc41_15(s):
        return
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    pass
    return

def wc41_19(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        return 1
    return 0

def wait_clear41_19(z):
    s = {z}
    if wc41_19(s):
        return
    if wc41_19(s):
        return
    if wc41_19(s):
        return
    if wc41_19(s):
        return
    if wc41_19(s):
        return
    if wc41_19(s):
        return
    if wc41_19(s):
        return
    if wc41_19(s):
        return
    if wc41_19(s):
        return
    if wc41_19(s):
        return
    if wc41_19(s):
        return
    if wc41_19(s):
        return
    delay8()
    delay8()
    pass
    pass
    pass
    return

def wc41_23(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_23(z):
    s = {z}
    if wc41_23(s):
        return
    if wc41_23(s):
        return
    if wc41_23(s):
        return
    if wc41_23(s):
        return
    if wc41_23(s):
        return
    if wc41_23(s):
        return
    if wc41_23(s):
        return
    if wc41_23(s):
        return
    if wc41_23(s):
        return
    if wc41_23(s):
        return
    if wc41_23(s):
        return
    if wc41_23(s):
        return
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

def wc41_27(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    return 0

def wait_clear41_27(z):
    s = {z}
    if wc41_27(s):
        return
    if wc41_27(s):
        return
    if wc41_27(s):
        return
    if wc41_27(s):
        return
    if wc41_27(s):
        return
    if wc41_27(s):
        return
    if wc41_27(s):
        return
    if wc41_27(s):
        return
    if wc41_27(s):
        return
    if wc41_27(s):
        return
    if wc41_27(s):
        return
    if wc41_27(s):
        return
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    return

def wc41_31(s):
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        pass
        pass
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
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
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        delay8()
        pass
        pass
        return 1
    m = measure()
    if m not in s:
        if not m:
            pass
        delay8()
        delay8()
        delay8()
        pass
        pass
        pass
        pass
        pass
        pass
        return 1
    return 0

def wait_clear41_31(z):
    s = {z}
    if wc41_31(s):
        return
    if wc41_31(s):
        return
    if wc41_31(s):
        return
    if wc41_31(s):
        return
    if wc41_31(s):
        return
    if wc41_31(s):
        return
    if wc41_31(s):
        return
    if wc41_31(s):
        return
    if wc41_31(s):
        return
    if wc41_31(s):
        return
    if wc41_31(s):
        return
    if wc41_31(s):
        return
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

def claim_base(z, near):
    go, back = near[z]
    if not go:
        harvest()
        pass
        pass
        return None
    if move(go):
        harvest()
        return back
    harvest()
    return None

def claim_full(z, near):
    go, back, fl = near[z]
    if not go:
        if get_entity_type() == TREASURE:
            harvest()
            pass
            pass
            pass
            return None
        delay200()
        pass
        pass
        pass
        return None
    if get_entity_type() == HEDGE:
        if move(go):
            if get_entity_type() == TREASURE:
                harvest()
                return back
            delay200()
            return back
        if fl:
            return 1
        harvest()
        return None
    return 2

def station0(mine, near):
    while True:
        if plant(BUSH):
            if num_items(GOLD) >= GOAL:
                return
            pass
            continue
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_0(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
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
                home41_0(r, mine)
                continue
            else:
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
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    wait_clear41_0(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                home41_0(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    wait_clear41_0(z)
                    continue
                if r == 2:
                    delay8()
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
                pass
                pass
                home41_0(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_0(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home41_0(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    wait_clear41_0(z)
                    continue
                if r == 2:
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                home41_0(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_0(z)
                    continue
                if r == 2:
                    delay40()
                    continue
                pass
                pass
                pass
                pass
                pass
                home41_0(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    wait_clear41_0(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                home41_0(r, mine)
                continue
            else:
                continue
        else:
            if not z:
                pass
        if num_items(GOLD) >= GOAL:
            return
        pass

def station1(mine, near):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    wait_clear41_4(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                home41_4(r, mine)
                continue
            else:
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
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_4(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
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
                home41_4(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_4(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                home41_4(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    wait_clear41_4(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                home41_4(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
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
                    wait_clear41_4(z)
                    continue
                if r == 2:
                    pass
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
                home41_4(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    wait_clear41_4(z)
                    continue
                if r == 2:
                    delay40()
                    continue
                pass
                home41_4(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_4(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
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
                home41_4(r, mine)
                continue
            else:
                continue
        else:
            if not z:
                pass
        pass
        pass
        pass
        pass

def station2(mine, near):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_8(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home41_8(r, mine)
                continue
            else:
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
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    wait_clear41_8(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                home41_8(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    wait_clear41_8(z)
                    continue
                if r == 2:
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
                pass
                pass
                pass
                home41_8(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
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
                    wait_clear41_8(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home41_8(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    wait_clear41_8(z)
                    continue
                if r == 2:
                    pass
                    pass
                    pass
                    pass
                    continue
                pass
                pass
                home41_8(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_8(z)
                    continue
                if r == 2:
                    delay40()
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
                home41_8(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    wait_clear41_8(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                home41_8(r, mine)
                continue
            else:
                continue
        else:
            if not z:
                pass
        pass
        pass
        pass
        pass

def station3(mine, near):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    wait_clear41_12(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                pass
                pass
                home41_12(r, mine)
                continue
            else:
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
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_12(z)
                    continue
                if r == 2:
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
                home41_12(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay40()
                    wait_clear41_12(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                home41_12(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    wait_clear41_12(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    continue
                pass
                pass
                pass
                home41_12(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_12(z)
                    continue
                if r == 2:
                    pass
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
                home41_12(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    wait_clear41_12(z)
                    continue
                if r == 2:
                    delay40()
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home41_12(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_12(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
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
                home41_12(r, mine)
                continue
            else:
                continue
        else:
            if not z:
                pass
        pass
        pass
        pass
        pass

def station4(mine, near):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_16(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home41_16(r, mine)
                continue
            else:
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
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    wait_clear41_16(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                home41_16(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_16(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                pass
                pass
                pass
                pass
                home41_16(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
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
                    wait_clear41_16(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    continue
                delay40()
                home41_16(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    wait_clear41_16(z)
                    continue
                if r == 2:
                    pass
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
                home41_16(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_16(z)
                    continue
                if r == 2:
                    delay40()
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
                home41_16(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    wait_clear41_16(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                pass
                home41_16(r, mine)
                continue
            else:
                continue
        else:
            if not z:
                pass
        pass
        pass
        pass
        pass

def station5(mine, near):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    wait_clear41_20(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                pass
                pass
                home41_20(r, mine)
                continue
            else:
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
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_20(z)
                    continue
                if r == 2:
                    delay8()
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
                home41_20(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    wait_clear41_20(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                home41_20(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    wait_clear41_20(z)
                    continue
                if r == 2:
                    delay8()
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
                home41_20(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_20(z)
                    continue
                if r == 2:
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
                home41_20(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    wait_clear41_20(z)
                    continue
                if r == 2:
                    delay40()
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                home41_20(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_20(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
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
                home41_20(r, mine)
                continue
            else:
                continue
        else:
            if not z:
                pass
        pass
        pass
        pass
        pass

def station6(mine, near):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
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
                    wait_clear41_24(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    continue
                pass
                pass
                pass
                pass
                pass
                pass
                home41_24(r, mine)
                continue
            else:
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
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    wait_clear41_24(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                pass
                home41_24(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_24(z)
                    continue
                if r == 2:
                    delay8()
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
                delay8()
                pass
                pass
                pass
                pass
                pass
                home41_24(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_24(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                home41_24(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    wait_clear41_24(z)
                    continue
                if r == 2:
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
                home41_24(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_24(z)
                    continue
                if r == 2:
                    delay40()
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home41_24(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    wait_clear41_24(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                home41_24(r, mine)
                continue
            else:
                continue
        else:
            if not z:
                pass
        pass
        pass
        pass
        pass

def station7(mine, near):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    wait_clear41_28(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    continue
                pass
                pass
                home41_28(r, mine)
                continue
            else:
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
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_28(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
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
                home41_28(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    wait_clear41_28(z)
                    continue
                if r == 2:
                    delay8()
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
                delay8()
                pass
                home41_28(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    wait_clear41_28(z)
                    continue
                if r == 2:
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
                home41_28(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_28(z)
                    continue
                if r == 2:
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
                home41_28(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    wait_clear41_28(z)
                    continue
                if r == 2:
                    delay40()
                    continue
                delay8()
                delay8()
                pass
                pass
                home41_28(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_28(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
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
                home41_28(r, mine)
                continue
            else:
                continue
        else:
            if not z:
                pass
        pass
        pass
        pass
        pass

def station8(mine, near):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_32(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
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
                home41_32(r, mine)
                continue
            else:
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
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    wait_clear41_32(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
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
                home41_32(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_32(z)
                    continue
                if r == 2:
                    delay8()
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
                pass
                pass
                pass
                home41_32(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_32(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                home41_32(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    wait_clear41_32(z)
                    continue
                if r == 2:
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
                home41_32(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_32(z)
                    continue
                if r == 2:
                    delay40()
                    continue
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home41_32(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    wait_clear41_32(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                home41_32(r, mine)
                continue
            else:
                continue
        else:
            if not z:
                pass
        pass
        pass
        pass
        pass

def station9(mine, near):
    while True:
        if plant(BUSH):
            pass
            pass
            pass
            pass
            continue
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    wait_clear41_36(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home41_36(r, mine)
                continue
            else:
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
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_36(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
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
                home41_36(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    wait_clear41_36(z)
                    continue
                if r == 2:
                    delay8()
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
                home41_36(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    wait_clear41_36(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home41_36(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_36(z)
                    continue
                if r == 2:
                    pass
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
                pass
                home41_36(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    wait_clear41_36(z)
                    continue
                if r == 2:
                    delay40()
                    continue
                delay8()
                pass
                pass
                home41_36(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_36(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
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
                home41_36(r, mine)
                continue
            else:
                continue
        else:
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
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    wait_clear41_3(z)
                    continue
                if r == 2:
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
                home41_3(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_3(z)
                    continue
                if r == 2:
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
                home41_3(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_3(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                home41_3(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    wait_clear41_3(z)
                    continue
                if r == 2:
                    delay8()
                    continue
                delay8()
                pass
                pass
                pass
                home41_3(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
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
                    wait_clear41_3(z)
                    continue
                if r == 2:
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
                home41_3(r, mine)
                continue
            else:
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    wait_clear41_3(z)
                    continue
                if r == 2:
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
                pass
                home41_3(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_3(z)
                    continue
                if r == 2:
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
                delay8()
                pass
                pass
                pass
                pass
                pass
                home41_3(r, mine)
                continue
            else:
                delay40()
                continue
        else:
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
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_7(z)
                    continue
                if r == 2:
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
                pass
                pass
                pass
                pass
                home41_7(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    wait_clear41_7(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                home41_7(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    wait_clear41_7(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                pass
                pass
                pass
                pass
                home41_7(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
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
                    wait_clear41_7(z)
                    continue
                if r == 2:
                    delay8()
                    continue
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home41_7(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    wait_clear41_7(z)
                    continue
                if r == 2:
                    pass
                    pass
                    pass
                    continue
                pass
                pass
                home41_7(r, mine)
                continue
            else:
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_7(z)
                    continue
                if r == 2:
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
                home41_7(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    wait_clear41_7(z)
                    continue
                if r == 2:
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
                delay8()
                pass
                home41_7(r, mine)
                continue
            else:
                delay40()
                continue
        else:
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
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    wait_clear41_11(z)
                    continue
                if r == 2:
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
                home41_11(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_11(z)
                    continue
                if r == 2:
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
                home41_11(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay40()
                    wait_clear41_11(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                delay8()
                home41_11(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    wait_clear41_11(z)
                    continue
                if r == 2:
                    delay8()
                    continue
                pass
                pass
                pass
                home41_11(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_11(z)
                    continue
                if r == 2:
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
                home41_11(r, mine)
                continue
            else:
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    wait_clear41_11(z)
                    continue
                if r == 2:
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
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home41_11(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_11(z)
                    continue
                if r == 2:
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
                home41_11(r, mine)
                continue
            else:
                delay40()
                continue
        else:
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
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_15(z)
                    continue
                if r == 2:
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
                pass
                pass
                pass
                pass
                pass
                pass
                home41_15(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    wait_clear41_15(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                home41_15(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_15(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                pass
                pass
                pass
                pass
                home41_15(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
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
                    wait_clear41_15(z)
                    continue
                if r == 2:
                    delay8()
                    continue
                delay40()
                home41_15(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    wait_clear41_15(z)
                    continue
                if r == 2:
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
                home41_15(r, mine)
                continue
            else:
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_15(z)
                    continue
                if r == 2:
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
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home41_15(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    wait_clear41_15(z)
                    continue
                if r == 2:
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
                home41_15(r, mine)
                continue
            else:
                delay40()
                continue
        else:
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
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    wait_clear41_19(z)
                    continue
                if r == 2:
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
                pass
                pass
                home41_19(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_19(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                pass
                pass
                pass
                pass
                pass
                home41_19(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    wait_clear41_19(z)
                    continue
                if r == 2:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    continue
                home41_19(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    wait_clear41_19(z)
                    continue
                if r == 2:
                    delay8()
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home41_19(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_19(z)
                    continue
                if r == 2:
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
                home41_19(r, mine)
                continue
            else:
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    wait_clear41_19(z)
                    continue
                if r == 2:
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
                delay8()
                delay8()
                delay8()
                pass
                pass
                home41_19(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_19(z)
                    continue
                if r == 2:
                    delay8()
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
                home41_19(r, mine)
                continue
            else:
                delay40()
                continue
        else:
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
            r = claim_full(z, near)
            if r:
                if r == 1:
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
                    wait_clear41_23(z)
                    continue
                if r == 2:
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
                pass
                pass
                pass
                pass
                pass
                pass
                home41_23(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    wait_clear41_23(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                pass
                home41_23(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_23(z)
                    continue
                if r == 2:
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
                delay8()
                pass
                pass
                pass
                pass
                pass
                home41_23(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_23(z)
                    continue
                if r == 2:
                    delay8()
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                home41_23(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    wait_clear41_23(z)
                    continue
                if r == 2:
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
                home41_23(r, mine)
                continue
            else:
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_23(z)
                    continue
                if r == 2:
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
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home41_23(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    wait_clear41_23(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                home41_23(r, mine)
                continue
            else:
                delay40()
                continue
        else:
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
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    wait_clear41_27(z)
                    continue
                if r == 2:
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
                pass
                pass
                home41_27(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_27(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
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
                home41_27(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    wait_clear41_27(z)
                    continue
                if r == 2:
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
                delay8()
                pass
                home41_27(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    wait_clear41_27(z)
                    continue
                if r == 2:
                    delay8()
                    continue
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home41_27(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_27(z)
                    continue
                if r == 2:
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
                home41_27(r, mine)
                continue
            else:
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    wait_clear41_27(z)
                    continue
                if r == 2:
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
                delay8()
                delay8()
                pass
                pass
                home41_27(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_27(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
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
                home41_27(r, mine)
                continue
            else:
                delay40()
                continue
        else:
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
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_31(z)
                    continue
                if r == 2:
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
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home41_31(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    delay8()
                    pass
                    wait_clear41_31(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home41_31(r, mine)
                continue
            else:
                delay8()
                delay8()
                delay8()
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_31(z)
                    continue
                if r == 2:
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
                pass
                pass
                pass
                pass
                pass
                home41_31(r, mine)
                continue
            else:
                delay8()
                delay8()
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_31(z)
                    continue
                if r == 2:
                    delay8()
                    continue
                delay8()
                delay8()
                delay8()
                home41_31(r, mine)
                continue
            else:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    delay8()
                    pass
                    pass
                    wait_clear41_31(z)
                    continue
                if r == 2:
                    pass
                    pass
                    pass
                    continue
                delay8()
                delay8()
                pass
                pass
                pass
                home41_31(r, mine)
                continue
            else:
                delay8()
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    pass
                    pass
                    pass
                    pass
                    pass
                    wait_clear41_31(z)
                    continue
                if r == 2:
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
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home41_31(r, mine)
                continue
            else:
                pass
                pass
                pass
                pass
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_full(z, near)
            if r:
                if r == 1:
                    wait_clear41_31(z)
                    continue
                if r == 2:
                    delay8()
                    delay8()
                    delay8()
                    delay8()
                    pass
                    pass
                    continue
                delay8()
                pass
                home41_31(r, mine)
                continue
            else:
                delay40()
                continue
        else:
            if not z:
                pass
        pass
        pass
        pass

def station18(mine, near, keep):
    while True:
        while True:
            z = measure()
            if z not in keep:
                harvest()
                pass
                continue
            break
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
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
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        pass
        pass
        while True:
            z = measure()
            if z not in keep:
                harvest()
                pass
                continue
            break
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                delay8()
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        pass
        pass
        while True:
            z = measure()
            if z not in keep:
                harvest()
                pass
                continue
            break
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                pass
                pass
                pass
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        pass
        pass
        while True:
            z = measure()
            if z not in keep:
                harvest()
                pass
                continue
            break
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                pass
                pass
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                delay8()
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                pass
                pass
                pass
                pass
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay200()
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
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
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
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
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_34(r, mine)
                continue
        else:
            if not z:
                pass
        pass
        pass
        pass

def station19(mine, near, keep):
    while True:
        while True:
            z = measure()
            if z not in keep:
                harvest()
                pass
                continue
            break
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        pass
        pass
        while True:
            z = measure()
            if z not in keep:
                harvest()
                pass
                continue
            break
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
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
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                pass
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        while True:
            z = measure()
            if z not in keep:
                harvest()
                pass
                continue
            break
        if z in mine:
            r = claim_base(z, near)
            if r:
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay200()
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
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
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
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
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home205_38(r, mine)
                continue
        else:
            if not z:
                pass
        pass

def station20(mine, near, keep):
    while True:
        while True:
            z = measure()
            if z not in keep:
                harvest()
                pass
                continue
            break
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                delay8()
                delay8()
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                pass
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        pass
        pass
        while True:
            z = measure()
            if z not in keep:
                harvest()
                pass
                continue
            break
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                delay8()
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                pass
                pass
                pass
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay200()
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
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
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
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
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                pass
                pass
                pass
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                pass
                pass
                pass
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                pass
                pass
                pass
                home205_120(r, mine)
                continue
        else:
            if not z:
                pass

def station21(mine, near, keep):
    while True:
        while True:
            z = measure()
            if z not in keep:
                harvest()
                pass
                continue
            break
        if z in mine:
            r = claim_base(z, near)
            if r:
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay200()
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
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
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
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
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                delay8()
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                pass
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay40()
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                delay8()
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                pass
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay40()
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                delay8()
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                pass
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay40()
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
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
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                delay8()
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                delay8()
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                pass
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay40()
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                delay8()
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                delay8()
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                pass
                pass
                pass
                pass
                pass
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        z = measure()
        if z in mine:
            r = claim_base(z, near)
            if r:
                delay8()
                pass
                pass
                home205_202(r, mine)
                continue
        else:
            if not z:
                pass
        pass

# 五层二分派机 (start=2556t, max_enter=2620t)

def boot0(keep):
    spawn_drone(boot1, keep)
    spawn_drone(boot2, keep)
    spawn_drone(boot4, keep)
    spawn_drone(boot8, keep)
    spawn_drone(boot16, keep)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    mine = {(1, 3), (0, 4), (1, 4), (2, 4), (1, 5)}
    near = {(1, 4): (None, None, 0), (1, 3): (South, North, 1), (0, 4): (West, East, 1), (2, 4): (East, West, 1), (1, 5): (North, South, 1)}
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    pass
    pass
    pass
    pass
    station0(mine, near)

def boot1(keep):
    spawn_drone(boot3, keep)
    spawn_drone(boot5, keep)
    spawn_drone(boot9, keep)
    spawn_drone(boot17, keep)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    mine = {(4, 0), (3, 1), (4, 1), (5, 1), (4, 2)}
    near = {(4, 1): (None, None, 0), (4, 0): (South, North, 1), (3, 1): (West, East, 1), (5, 1): (East, West, 1), (4, 2): (North, South, 1)}
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    delay8()
    station1(mine, near)

def boot2(keep):
    spawn_drone(boot6, keep)
    spawn_drone(boot10, keep)
    spawn_drone(boot18, keep)
    move(North)
    move(North)
    move(North)
    mine = {(0, 2), (0, 3), (1, 3), (0, 4)}
    near = {(0, 3): (None, None, 0), (0, 2): (South, North, 0), (1, 3): (East, West, 1), (0, 4): (North, South, 1)}
    delay200()
    delay200()
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    pass
    pass
    station2(mine, near)

def boot3(keep):
    spawn_drone(boot7, keep)
    spawn_drone(boot11, keep)
    spawn_drone(boot19, keep)
    move(East)
    move(East)
    move(East)
    mine = {(2, 0), (3, 0), (4, 0), (3, 1)}
    near = {(3, 0): (None, None, 0), (2, 0): (West, East, 0), (4, 0): (East, West, 1), (3, 1): (North, South, 1)}
    delay200()
    delay200()
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    station3(mine, near)

def boot4(keep):
    spawn_drone(boot12, keep)
    spawn_drone(boot20, keep)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    mine = {(4, 0), (5, 0), (6, 0), (5, 1)}
    near = {(5, 0): (None, None, 0), (4, 0): (West, East, 1), (6, 0): (East, West, 1), (5, 1): (North, South, 1)}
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
    station4(mine, near)

def boot5(keep):
    spawn_drone(boot13, keep)
    spawn_drone(boot21, keep)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    mine = {(0, 4), (0, 5), (1, 5), (0, 6)}
    near = {(0, 5): (None, None, 0), (0, 4): (South, North, 1), (1, 5): (East, West, 1), (0, 6): (North, South, 1)}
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
    station5(mine, near)

def boot6(keep):
    spawn_drone(boot14, keep)
    spawn_drone(boot22, keep)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    mine = {(2, 2), (1, 3), (2, 3), (3, 3), (2, 4)}
    near = {(2, 3): (None, None, 0), (2, 2): (South, North, 1), (1, 3): (West, East, 1), (3, 3): (East, West, 1), (2, 4): (North, South, 1)}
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
    station6(mine, near)

def boot7(keep):
    spawn_drone(boot15, keep)
    spawn_drone(boot23, keep)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    mine = {(3, 1), (2, 2), (3, 2), (4, 2), (3, 3)}
    near = {(3, 2): (None, None, 0), (3, 1): (South, North, 1), (2, 2): (West, East, 1), (4, 2): (East, West, 1), (3, 3): (North, South, 1)}
    delay200()
    delay200()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    delay8()
    delay8()
    station7(mine, near)

def boot8(keep):
    spawn_drone(boot24, keep)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    mine = {(6, 0), (7, 0), (8, 0)}
    near = {(7, 0): (None, None, 0), (6, 0): (West, East, 1), (8, 0): (East, West, 0)}
    delay40()
    delay40()
    delay40()
    delay40()
    delay8()
    station8(mine, near)

def boot9(keep):
    spawn_drone(boot25, keep)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    mine = {(0, 6), (0, 7), (0, 8)}
    near = {(0, 7): (None, None, 0), (0, 6): (South, North, 1), (0, 8): (North, South, 0)}
    delay40()
    delay40()
    delay40()
    delay40()
    delay8()
    pass
    pass
    pass
    pass
    station9(mine, near)

def boot10(keep):
    spawn_drone(boot26, keep)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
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
    generate_maze()

def boot11(keep):
    spawn_drone(boot27, keep)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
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
    pass
    generate_maze()

def boot12(keep):
    spawn_drone(boot28, keep)
    move(North)
    move(North)
    move(North)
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
    pass
    generate_maze()

def boot13(keep):
    spawn_drone(boot29, keep)
    move(East)
    move(East)
    move(East)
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
    pass
    pass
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
    generate_maze()

def boot15(keep):
    spawn_drone(boot31, keep)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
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
    pass
    pass
    pass
    generate_maze()

def boot16(keep):
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    delay200()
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
    generate_maze()

def boot17(keep):
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    delay200()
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
    pass
    pass
    pass
    generate_maze()

def boot18(keep):
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    delay40()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    delay8()
    pass
    pass
    pass
    generate_maze()

def boot19(keep):
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    delay40()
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
    pass
    generate_maze()

def boot20(keep):
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    mine = {(1, 5), (0, 6), (1, 6), (1, 7)}
    keep = make_keep()
    near = {(1, 6): (None, None, 0), (1, 5): (South, North, 1), (0, 6): (West, East, 1), (1, 7): (North, South, 0)}
    delay8()
    pass
    pass
    pass
    station10(mine, near, keep)

def boot21(keep):
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    mine = {(6, 0), (5, 1), (6, 1), (7, 1)}
    keep = make_keep()
    near = {(6, 1): (None, None, 0), (6, 0): (South, North, 1), (5, 1): (West, East, 1), (7, 1): (East, West, 0)}
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    pass
    station11(mine, near, keep)

def boot22(keep):
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    mine = {(3, 3), (2, 4), (3, 4)}
    keep = make_keep()
    near = {(3, 4): (None, None, 0), (3, 3): (South, North, 1), (2, 4): (West, East, 1)}
    delay8()
    delay8()
    delay8()
    pass
    station12(mine, near, keep)

def boot23(keep):
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    mine = {(4, 2), (3, 3), (4, 3), (4, 4)}
    keep = make_keep()
    near = {(4, 3): (None, None, 0), (4, 2): (South, North, 1), (3, 3): (West, East, 1), (4, 4): (North, South, 0)}
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    pass
    pass
    station13(mine, near, keep)

def boot24(keep):
    move(East)
    move(East)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    mine = {(2, 4), (1, 5), (2, 5), (3, 5), (2, 6)}
    keep = make_keep()
    near = {(2, 5): (None, None, 0), (2, 4): (South, North, 1), (1, 5): (West, East, 1), (3, 5): (East, West, 0), (2, 6): (North, South, 0)}
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    station14(mine, near, keep)

def boot25(keep):
    move(East)
    move(East)
    move(East)
    move(East)
    move(East)
    move(North)
    move(North)
    mine = {(5, 1), (4, 2), (5, 2), (6, 2), (5, 3)}
    keep = make_keep()
    near = {(5, 2): (None, None, 0), (5, 1): (South, North, 1), (4, 2): (West, East, 1), (6, 2): (East, West, 0), (5, 3): (North, South, 0)}
    delay8()
    delay8()
    delay8()
    pass
    station15(mine, near, keep)

def boot26(keep):
    move(East)
    move(East)
    move(North)
    mine = {(2, 1), (3, 1), (2, 2)}
    keep = make_keep()
    near = {(2, 1): (None, None, 0), (3, 1): (East, West, 1), (2, 2): (North, South, 1)}
    delay8()
    delay8()
    pass
    pass
    pass
    pass
    pass
    station16(mine, near, keep)

def boot27(keep):
    move(East)
    move(North)
    move(North)
    mine = {(1, 1), (1, 2), (2, 2), (1, 3)}
    keep = make_keep()
    near = {(1, 2): (None, None, 0), (1, 1): (South, North, 0), (2, 2): (East, West, 1), (1, 3): (North, South, 1)}
    delay8()
    delay8()
    pass
    pass
    pass
    station17(mine, near, keep)

def boot28(keep):
    mine = {(0, 0), (1, 0), (0, 1)}
    keep = make_keep()
    near = {(0, 0): (None, None), (1, 0): (East, West), (0, 1): (North, South)}
    delay40()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    pass
    station18(mine, near, keep)

def boot29(keep):
    move(South)
    mine = {(0, 30), (0, 31), (1, 31)}
    keep = make_keep()
    near = {(0, 31): (None, None), (0, 30): (South, North), (1, 31): (East, West)}
    delay40()
    delay40()
    delay40()
    delay40()
    delay8()
    delay8()
    delay8()
    pass
    pass
    station19(mine, near, keep)

def boot30(keep):
    move(West)
    mine = {(30, 0), (31, 0), (31, 1)}
    keep = make_keep()
    near = {(31, 0): (None, None), (30, 0): (West, East), (31, 1): (North, South)}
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
    station20(mine, near, keep)

def boot31(keep):
    move(West)
    move(South)
    mine = {(31, 30), (30, 31), (31, 31)}
    keep = make_keep()
    near = {(31, 31): (None, None), (31, 30): (South, North), (30, 31): (West, East)}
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
    station21(mine, near, keep)

if __name__ == "__main__":
    lb_maze()
