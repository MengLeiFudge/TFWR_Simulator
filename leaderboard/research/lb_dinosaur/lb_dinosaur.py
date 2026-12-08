from __builtins__ import *
# 完整轮时间：见单榜文档。

def lb_dinosaur():
    set_world_size(32)
    clear()
    helper = spawn_drone(half_tables)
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
    if helper == None:
        tables = half_tables()
    else:
        tables = wait_for(helper)
    follows, walks, positions, best, numbers, run_codes, local_tiles = tables
    ac, eaten = join_halves(c, ac, eaten, follows)
    if ac >= 0 and eaten < 1023:
        walk_halves(ac, eaten, walks, positions, best, numbers, run_codes, local_tiles)
    change_hat(Hats.Brown_Hat)


def join_halves(c, ac, eaten, follows):
    # 连续走过整段蛇身后，身体已经排在双半场闭环上。
    unwound = 0
    while not (unwound >= eaten + 2 and c == 17):
        if c == ac:
            eaten += 1
            if eaten == 1023:
                direction, _, fallback, _ = follows[c]
                if not move(direction):
                    move(fallback)
                return ac, eaten
            ax, ay = measure()
            ac = ax + 32 * ay
        direction, stride, fallback, alternate = follows[c]
        if move(direction):
            c += stride
            unwound += 1
        elif move(fallback):
            c += alternate
            unwound = 0
        else:
            return -1, eaten
    return ac, eaten


def walk_halves(ac, eaten, walks, positions, best, numbers, run_codes, local_tiles):
    sizes = []
    selected = []
    for side in range(2):
        sizes.append([2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])
        selected.append([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    runs = [run_00, run_01, run_02, run_03, run_04, run_05, run_06, run_07, run_08, run_09, run_10, run_11, run_12, run_13, run_14, run_15, run_16, run_17, run_18, run_19, run_20, run_21, run_22, run_23, run_24, run_25, run_26, run_27, run_28, run_29, run_30, run_31, run_32]
    while eaten < 1023:
        for side in range(2):
            local = local_tiles[side]
            prior = sizes[side]
            variants = selected[side]
            codes = run_codes[side]
            tooth = 0
            while tooth < 16:
                anchor = 32 * tooth
                height = prior[tooth]
                free = 1023 - eaten
                # 旧分带覆盖的每一格都落在前向空弧内时，才允许换路径。
                if height * 15 - 1 <= free:
                    target = local[ac] - anchor
                    if target == 1 and eaten < 1022:
                        ax, ay = measure()
                        target = local[ax + 32 * ay] - anchor
                    limit = min(MAX_BAND_HEIGHT, 32 - 2 * tooth)
                    limit = min(limit, 2 * ((free + 1) // 30))
                    wanted = 2
                    if target >= 0 and target < limit * 16 and target % 16 != 0:
                        wanted = 2 * (target // 32 + 1)
                    span = height
                    while span < wanted:
                        span += prior[tooth + span // 2]
                    if span <= limit:
                        for offset in range(span // 2):
                            prior[tooth + offset] = 2
                            variants[tooth + offset] = 0
                        height = wanted
                        prior[tooth] = height
                        if target >= 0 and target < height * 16 and target % 16 != 0:
                            variants[tooth] = numbers[best[height // 2 - 1][target]]
                family = height // 2 - 1
                choice = variants[tooth]
                tooth += height // 2
                closing = 0
                if tooth == 16:
                    closing = 1
                ac, eaten = walk_band(walks[family][choice][closing], positions[family][choice], ac, eaten, codes, anchor, height, local, numbers, runs)
                if eaten == 1023:
                    return
            ac, eaten = cross_halves(side, ac, eaten, runs)
            if eaten == 1023:
                return


def cross_halves(side, ac, eaten, runs):
    ax = ac % 32
    ay = ac // 32
    if side == 0:
        # 沿 x=16 下行，再转入 x=15 向上，接到左半场首格 (14, 31)。
        ax, ay, eaten = walk_south(31, 1, 16, ax, ay, eaten, runs)
        if eaten == 1023:
            return ac, eaten
        ax, ay, eaten = walk_west(16, 15, 1, ax, ay, eaten, runs)
        if eaten == 1023:
            return ac, eaten
        ax, ay, eaten = walk_north(1, 31, 15, ax, ay, eaten, runs)
        if eaten == 1023:
            return ac, eaten
        ax, ay, eaten = walk_west(15, 14, 31, ax, ay, eaten, runs)
    else:
        ax, ay, eaten = walk_east(15, 17, 0, ax, ay, eaten, runs)
    return ax + 32 * ay, eaten


def apple_offset(ac, local, anchor, height, positions, numbers):
    index = local[ac] - anchor
    if index >= 0 and index < height * 16 and index % 16 != 0:
        return numbers[positions[index]]
    return height * 15


def walk_band(walk, positions, ac, eaten, codes, anchor, height, local, numbers, runs):
    end = height * 15
    stop = apple_offset(ac, local, anchor, height, positions, numbers)
    if stop == end:
        for code in walk:
            runner, direction, steps = codes[code]
            runner(direction)
        return ac, eaten
    at = 0
    for code in walk:
        runner, direction, steps = codes[code]
        edge = at + steps
        if edge <= stop:
            runner(direction)
        else:
            while stop < edge:
                runs[stop - at](direction)
                at = stop
                eaten += 1
                if eaten == 1023:
                    move(direction)
                    return ac, eaten
                ax, ay = measure()
                ac = ax + 32 * ay
                stop = apple_offset(ac, local, anchor, height, positions, numbers)
                if stop <= at:
                    stop = end
            runs[edge - at](direction)
        at = edge
    return ac, eaten


def run_00(direction):
    return 0


#@straight_runs


#@bridge_runs


def half_tables():
    #@band_tables
    return follows, walks, positions, best, numbers, run_codes, local_tiles



def direction_policy():
    #@direction_policy


if __name__ == "__main__":
    lb_dinosaur()
