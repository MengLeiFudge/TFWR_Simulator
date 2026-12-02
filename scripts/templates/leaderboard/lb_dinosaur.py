from __builtins__ import *
# 完整轮时间：见单榜文档。

def lb_dinosaur():
    set_world_size(32)
    clear()
    change_hat(Hats.Dinosaur_Hat)
    policy = direction_policy()
    pairs = DIRECTION_PAIRS
    c = 0
    eaten = 0
    ac = 0

    while True:
        if c == ac:
            eaten += 1
            ax, ay = measure()
            ac = ax + 32 * ay
            row = policy[ac]
            if eaten == SWITCH_APPLES:
                break
        direction, stride, fallback, alternate = pairs[row[c]]

        if move(direction):
            c += stride
        elif move(fallback):
            c += alternate
        else:
            change_hat(Hats.Brown_Hat)
            return
    hx = c % 32
    hy = c // 32
    rx = (hx % 2) == 1
    ry = (hy % 2) == 1
    unwound = 0
    while not (unwound >= eaten + 2 and c == 0):
        if c == ac:
            eaten += 1
            if eaten == 1023:
                break
            m = measure()
            if m == None:
                break
            ax, ay = m  # type: ignore
            ac = ay * 32 + ax  # type: ignore
        if ry:
            if rx:
                if hx == 1 and hy < 31:
                    if move(North):
                        hy += 1
                        c += 32
                        ry = False
                        unwound += 1
                    else:
                        move(West)
                        hx -= 1
                        c -= 1
                        rx = False
                        unwound = 0
                else:
                    if move(West):
                        hx -= 1
                        c -= 1
                        rx = False
                        unwound += 1
                    else:
                        move(North)
                        hy += 1
                        c += 32
                        ry = False
                        unwound = 0
            else:
                if hx > 0:
                    if move(West):
                        hx -= 1
                        c -= 1
                        rx = True
                        unwound += 1
                    else:
                        move(South)
                        hy -= 1
                        c -= 32
                        ry = False
                        unwound = 0
                else:
                    if move(South):
                        hy -= 1
                        c -= 32
                        ry = False
                        unwound += 1
                    else:
                        move(West)
                        hx -= 1
                        c -= 1
                        rx = True
                        unwound = 0
        else:
            if rx:
                if hx < 31:
                    if move(East):
                        hx += 1
                        c += 1
                        rx = False
                        unwound += 1
                    else:
                        move(North)
                        hy += 1
                        c += 32
                        ry = True
                        unwound = 0
                else:
                    if move(North):
                        hy += 1
                        c += 32
                        ry = True
                        unwound += 1
                    else:
                        move(East)
                        hx += 1
                        c += 1
                        rx = False
                        unwound = 0
            else:
                if hx == 0 and hy > 0:
                    if move(South):
                        hy -= 1
                        c -= 32
                        ry = True
                        unwound += 1
                    else:
                        move(East)
                        hx += 1
                        c += 1
                        rx = True
                        unwound = 0
                else:
                    if move(East):
                        hx += 1
                        c += 1
                        rx = True
                        unwound += 1
                    else:
                        move(South)
                        hy -= 1
                        c -= 32
                        ry = True
                        unwound = 0

    # 分带路径保持两个端点和全部格子。整段位于头尾之间的前向空弧时才重排。
    sizes = [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
    selected = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    walks, positions, best, numbers, run_codes = band_tables()
    rim = '兞儠'
    next_north = '儀'
    next_west = '兠'
    ac, eaten = walk_band(rim, "", 0, 0, ac, eaten, 31, numbers, run_codes)
    while eaten < 1023:
        tooth = 0
        while tooth < 16 and eaten < 1023:
            anchor = tooth * 64
            height = sizes[tooth]
            free = 1023 - eaten
            if height * 31 - 1 <= free:
                target = ac
                if ac == anchor + 1 and eaten < 1022:
                    ax, ay = measure()
                    target = ax + ay * 32
                wanted = 2
                if target % 32 != 0:
                    wanted = 2 * ((target - anchor) // 64 + 1)
                limit = (free + 1) // 62 * 2
                if limit > MAX_BAND_HEIGHT:
                    limit = MAX_BAND_HEIGHT
                if limit > (16 - tooth) * 2:
                    limit = (16 - tooth) * 2
                if wanted > limit or wanted <= 0:
                    wanted = 2
                span = height
                while span < wanted:
                    span += sizes[tooth + span // 2]
                if span <= limit:
                    offset = 0
                    while offset < span // 2:
                        sizes[tooth + offset] = 2
                        selected[tooth + offset] = 0
                        offset += 1
                    height = wanted
                    sizes[tooth] = height
                    local = target - anchor
                    if local >= 0 and local < height * 32:
                        selected[tooth] = numbers[best[height // 2 - 1][local]]
            index = height // 2 - 1
            choice = selected[tooth]
            tooth += height // 2
            closing = next_north
            if tooth == 16:
                closing = next_west
            ac, eaten = walk_band(walks[index][choice] + closing, positions[index][choice], anchor, height, ac, eaten, 0, numbers, run_codes)
        if eaten < 1023:
            ac, eaten = walk_band(rim, "", 0, 0, ac, eaten, 0, numbers, run_codes)
    change_hat(Hats.Brown_Hat)


def apple_offset(ac, anchor, height, positions, end, numbers):
    if height == 0:
        if ac % 32 == 0:
            return 31 - ac // 32
    else:
        local = ac - anchor
        if local >= 0 and local < height * 32 and ac % 32 != 0:
            return numbers[positions[local]]
    return end


def walk_band(walk, positions, anchor, height, ac, eaten, at, numbers, run_codes):
    end = height * 31
    if height == 0:
        end = 32
    stop = apple_offset(ac, anchor, height, positions, end, numbers)
    run_end = 0
    for code in walk:
        direction, steps = run_codes[code]
        run_end += steps
        if run_end <= at:
            continue
        while stop < run_end:
            walk_straight(direction, stop - at)
            at = stop
            eaten += 1
            if eaten == 1023:
                move(direction)
                return ac, eaten
            ax, ay = measure()
            ac = ax + ay * 32
            stop = apple_offset(ac, anchor, height, positions, end, numbers)
        walk_straight(direction, run_end - at)
        at = run_end
    return ac, eaten


def walk_straight(direction, steps):
    while steps >= 8:
        move(direction)
        move(direction)
        move(direction)
        move(direction)
        move(direction)
        move(direction)
        move(direction)
        move(direction)
        steps -= 8
    if steps >= 4:
        move(direction)
        move(direction)
        move(direction)
        move(direction)
        steps -= 4
    if steps >= 2:
        move(direction)
        move(direction)
        steps -= 2
    if steps == 1:
        move(direction)


def next_apple():
    return measure()


def band_tables():
    #@band_tables
    return walks, positions, best, numbers, run_codes



def direction_policy():
    #@direction_policy


if __name__ == "__main__":
    lb_dinosaur()
