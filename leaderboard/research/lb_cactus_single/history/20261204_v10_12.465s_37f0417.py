from __builtins__ import *
# 完整轮时间：0:12.465（2026-12-04，C# 原版场景游戏随机 600 轮）。
# 纯边比较与尾修时钟移植自 u9g/the-farmer-was-replaced@18e47e6。

def lb_cactus_single():
    set_world_size(8)
    clear()
    round_a()
    round_b()


def round_a():
    v = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    go(0, 0)
    till()
    plant(Entities.Cactus)
    v[0] = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    v[56] = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    v[48] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[49] = measure()
    move(North)
    till()
    plant(Entities.Cactus)
    v[57] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[58] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[59] = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    v[51] = measure()
    cas_here(v, 51, 59, North)
    move(East)
    till()
    plant(Entities.Cactus)
    v[52] = measure()
    cas_here(v, 51, 52, West)
    move(South)
    till()
    plant(Entities.Cactus)
    v[44] = measure()
    cas_here(v, 44, 52, North)
    move(East)
    till()
    plant(Entities.Cactus)
    v[45] = measure()
    cas_here(v, 44, 45, West)
    move(South)
    till()
    plant(Entities.Cactus)
    v[37] = measure()
    cas_here(v, 37, 45, North)
    move(East)
    till()
    plant(Entities.Cactus)
    v[38] = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    v[30] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[31] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[24] = measure()
    move(North)
    till()
    plant(Entities.Cactus)
    v[32] = measure()
    move(East)
    move(North)
    till()
    plant(Entities.Cactus)
    v[41] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[42] = measure()
    cas_here(v, 41, 42, West)
    move(South)
    till()
    plant(Entities.Cactus)
    v[34] = measure()
    cas_here(v, 34, 42, North)
    move(East)
    till()
    plant(Entities.Cactus)
    v[35] = measure()
    cas_here(v, 34, 35, West)
    move(South)
    till()
    plant(Entities.Cactus)
    v[27] = measure()
    cas_here(v, 27, 35, North)
    move(East)
    till()
    plant(Entities.Cactus)
    v[28] = measure()
    cas_here(v, 27, 28, West)
    move(South)
    till()
    plant(Entities.Cactus)
    v[20] = measure()
    cas_here(v, 20, 28, North)
    move(East)
    till()
    plant(Entities.Cactus)
    v[21] = measure()
    cas_here(v, 20, 21, West)
    move(South)
    till()
    plant(Entities.Cactus)
    v[13] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[14] = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    v[6] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[7] = measure()
    move(East)
    move(East)
    till()
    plant(Entities.Cactus)
    v[1] = measure()
    cas_here(v, 0, 1, West)
    move(West)
    move(North)
    till()
    plant(Entities.Cactus)
    v[8] = measure()
    move(North)
    till()
    plant(Entities.Cactus)
    v[16] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[17] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[18] = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    v[10] = measure()
    cas_here(v, 10, 18, North)
    move(East)
    till()
    plant(Entities.Cactus)
    v[11] = measure()
    cas_here(v, 10, 11, West)
    move(South)
    till()
    plant(Entities.Cactus)
    v[3] = measure()
    cas_here(v, 3, 11, North)
    move(East)
    till()
    plant(Entities.Cactus)
    v[4] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[5] = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    v[61] = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v[62] = measure()
    cas_here(v, 61, 62, West)
    move(South)
    till()
    plant(Entities.Cactus)
    v[54] = measure()
    cas_here(v, 54, 62, North)
    move(East)
    till()
    plant(Entities.Cactus)
    v[55] = measure()
    cas_here(v, 54, 55, West)
    move(South)
    till()
    plant(Entities.Cactus)
    v[47] = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    v[39] = measure()
    move(South)
    move(South)
    till()
    plant(Entities.Cactus)
    dry_until = get_time() + 0.9676
    v[23] = measure()
    while True:
        changed = False
        if cas(v, 37, 38, East, West):
            changed = True
        if cas(v, 30, 31, East, West):
            changed = True
        if cas(v, 30, 38, North, South):
            changed = True
        if cas(v, 38, 39, East, West):
            changed = True
        if cas(v, 23, 31, North, South):
            changed = True
        if cas(v, 31, 39, North, South):
            changed = True
        if cas(v, 39, 47, North, South):
            changed = True
        if cas(v, 47, 55, North, South):
            changed = True
        if not changed:
            break
    while True:
        changed = False
        if cas(v, 0, 8, North, South):
            changed = True
        if cas(v, 8, 16, North, South):
            changed = True
        if cas(v, 16, 17, East, West):
            changed = True
        if cas(v, 16, 24, North, South):
            changed = True
        if cas(v, 24, 32, North, South):
            changed = True
        if cas(v, 17, 18, East, West):
            changed = True
        if not changed:
            break
    while True:
        changed = False
        if cas(v, 48, 49, East, West):
            changed = True
        if cas(v, 48, 56, North, South):
            changed = True
        if cas(v, 56, 57, East, West):
            changed = True
        if cas(v, 41, 49, North, South):
            changed = True
        if cas(v, 49, 57, North, South):
            changed = True
        if cas(v, 57, 58, East, West):
            changed = True
        if cas(v, 58, 59, East, West):
            changed = True
        if not changed:
            break
    while True:
        changed = False
        if cas(v, 3, 4, East, West):
            changed = True
        if cas(v, 4, 5, East, West):
            changed = True
        if cas(v, 5, 6, East, West):
            changed = True
        if cas(v, 5, 13, North, South):
            changed = True
        if cas(v, 13, 14, East, West):
            changed = True
        if cas(v, 13, 21, North, South):
            changed = True
        if cas(v, 6, 7, East, West):
            changed = True
        if cas(v, 6, 14, North, South):
            changed = True
        if not changed:
            break
    wait_until(dry_until)
    harvest()

def round_b():
    v = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    go(7, 2)
    plant(Entities.Cactus)
    v[23] = measure()
    move(North)
    move(North)
    plant(Entities.Cactus)
    v[39] = measure()
    move(North)
    plant(Entities.Cactus)
    v[47] = measure()
    move(North)
    plant(Entities.Cactus)
    v[55] = measure()
    move(West)
    plant(Entities.Cactus)
    v[54] = measure()
    cas_here(v, 54, 55, East)
    move(North)
    plant(Entities.Cactus)
    v[62] = measure()
    cas_here(v, 54, 62, South)
    move(West)
    plant(Entities.Cactus)
    v[61] = measure()
    cas_here(v, 61, 62, East)
    move(North)
    plant(Entities.Cactus)
    v[5] = measure()
    move(North)
    plant(Entities.Cactus)
    v[13] = measure()
    move(North)
    plant(Entities.Cactus)
    v[21] = measure()
    move(West)
    plant(Entities.Cactus)
    v[20] = measure()
    cas_here(v, 20, 21, East)
    move(North)
    plant(Entities.Cactus)
    v[28] = measure()
    cas_here(v, 20, 28, South)
    move(West)
    plant(Entities.Cactus)
    v[27] = measure()
    cas_here(v, 27, 28, East)
    move(North)
    plant(Entities.Cactus)
    v[35] = measure()
    cas_here(v, 27, 35, South)
    move(West)
    plant(Entities.Cactus)
    v[34] = measure()
    cas_here(v, 34, 35, East)
    move(North)
    plant(Entities.Cactus)
    v[42] = measure()
    cas_here(v, 34, 42, South)
    move(West)
    plant(Entities.Cactus)
    v[41] = measure()
    cas_here(v, 41, 42, East)
    move(North)
    plant(Entities.Cactus)
    v[49] = measure()
    move(West)
    plant(Entities.Cactus)
    v[48] = measure()
    move(North)
    plant(Entities.Cactus)
    v[56] = measure()
    move(East)
    plant(Entities.Cactus)
    v[57] = measure()
    move(East)
    plant(Entities.Cactus)
    v[58] = measure()
    move(East)
    plant(Entities.Cactus)
    v[59] = measure()
    move(South)
    plant(Entities.Cactus)
    v[51] = measure()
    cas_here(v, 51, 59, North)
    move(East)
    plant(Entities.Cactus)
    v[52] = measure()
    cas_here(v, 51, 52, West)
    move(South)
    plant(Entities.Cactus)
    v[44] = measure()
    cas_here(v, 44, 52, North)
    move(East)
    plant(Entities.Cactus)
    v[45] = measure()
    cas_here(v, 44, 45, West)
    move(South)
    plant(Entities.Cactus)
    v[37] = measure()
    cas_here(v, 37, 45, North)
    move(East)
    plant(Entities.Cactus)
    v[38] = measure()
    move(South)
    plant(Entities.Cactus)
    v[30] = measure()
    move(East)
    plant(Entities.Cactus)
    v[31] = measure()
    move(East)
    plant(Entities.Cactus)
    v[24] = measure()
    move(South)
    plant(Entities.Cactus)
    v[16] = measure()
    move(South)
    plant(Entities.Cactus)
    v[8] = measure()
    move(South)
    plant(Entities.Cactus)
    v[0] = measure()
    move(East)
    plant(Entities.Cactus)
    v[1] = measure()
    cas_here(v, 0, 1, West)
    move(North)
    move(North)
    plant(Entities.Cactus)
    v[17] = measure()
    move(East)
    plant(Entities.Cactus)
    v[18] = measure()
    move(South)
    plant(Entities.Cactus)
    v[10] = measure()
    cas_here(v, 10, 18, North)
    move(East)
    plant(Entities.Cactus)
    v[11] = measure()
    cas_here(v, 10, 11, West)
    move(South)
    plant(Entities.Cactus)
    v[3] = measure()
    cas_here(v, 3, 11, North)
    move(East)
    plant(Entities.Cactus)
    v[4] = measure()
    move(East)
    move(East)
    plant(Entities.Cactus)
    v[6] = measure()
    move(North)
    plant(Entities.Cactus)
    v[14] = measure()
    move(East)
    move(South)
    plant(Entities.Cactus)
    dry_until = get_time() + 0.9676
    v[7] = measure()
    while True:
        changed = False
        if cas(v, 3, 4, East, West):
            changed = True
        if cas(v, 4, 5, East, West):
            changed = True
        if cas(v, 5, 6, East, West):
            changed = True
        if cas(v, 5, 13, North, South):
            changed = True
        if cas(v, 13, 14, East, West):
            changed = True
        if cas(v, 13, 21, North, South):
            changed = True
        if cas(v, 6, 7, East, West):
            changed = True
        if cas(v, 6, 14, North, South):
            changed = True
        if not changed:
            break
    while True:
        changed = False
        if cas(v, 48, 49, East, West):
            changed = True
        if cas(v, 48, 56, North, South):
            changed = True
        if cas(v, 56, 57, East, West):
            changed = True
        if cas(v, 41, 49, North, South):
            changed = True
        if cas(v, 49, 57, North, South):
            changed = True
        if cas(v, 57, 58, East, West):
            changed = True
        if cas(v, 58, 59, East, West):
            changed = True
        if not changed:
            break
    while True:
        changed = False
        if cas(v, 0, 8, North, South):
            changed = True
        if cas(v, 8, 16, North, South):
            changed = True
        if cas(v, 16, 17, East, West):
            changed = True
        if cas(v, 16, 24, North, South):
            changed = True
        if cas(v, 17, 18, East, West):
            changed = True
        if not changed:
            break
    while True:
        changed = False
        if cas(v, 37, 38, East, West):
            changed = True
        if cas(v, 30, 31, East, West):
            changed = True
        if cas(v, 30, 38, North, South):
            changed = True
        if cas(v, 38, 39, East, West):
            changed = True
        if cas(v, 23, 31, North, South):
            changed = True
        if cas(v, 31, 39, North, South):
            changed = True
        if cas(v, 39, 47, North, South):
            changed = True
        if cas(v, 47, 55, North, South):
            changed = True
        if not changed:
            break
    wait_until(dry_until)
    harvest()

# 实际修复位置跟随成功交换，下一段固定路线从当前位置接回。
def go(x, y):
    cx = get_pos_x()
    cy = get_pos_y()
    dx = (x - cx) % 8
    dy = (y - cy) % 8
    if dx < 4:
        for i in range(dx):
            move(East)
    else:
        for i in range(8 - dx):
            move(West)
    if dy < 4:
        for i in range(dy):
            move(North)
    else:
        for i in range(8 - dy):
            move(South)


def cas_here(v, low, high, direction):
    a = v[low]
    b = v[high]
    if a > b:
        swap(direction)
        v[low] = b
        v[high] = a


def cas(v, low, high, forward, reverse):
    a = v[low]
    b = v[high]
    if a <= b:
        return False
    lx = low % 8
    ly = low // 8
    hx = high % 8
    hy = high // 8
    x = get_pos_x()
    y = get_pos_y()
    dlx = (lx - x) % 8
    drx = (hx - x) % 8
    dly = (ly - y) % 8
    dry = (hy - y) % 8
    dl = min(dlx, 8 - dlx) + min(dly, 8 - dly)
    dr = min(drx, 8 - drx) + min(dry, 8 - dry)
    if dl <= dr:
        if dl:
            go(lx, ly)
        swap(forward)
    else:
        if dr:
            go(hx, hy)
        swap(reverse)
    v[low] = b
    v[high] = a
    return True


def wait_until(deadline):
    while get_time() < deadline:
        q = 0


if __name__ == "__main__":
    lb_cactus_single()
