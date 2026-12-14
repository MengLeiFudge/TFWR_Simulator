from __builtins__ import *
# 完整轮时间：本生成版本尚无完整实机成绩。
# 生成自：leaderboard/research/lb_rice/lb_rice.py
# 生成配置：leaderboard/research/lb_rice/lb_rice.codegen.json
# 修改策略请编辑母版并重新生成，勿直接修改本文件。


def lb_rice():
    clear()
    rice_launch(0, 32)


def rice_launch(lo, hi):
    while hi - lo > 1:
        mid = (lo + hi) // 2
        spawn_drone(rice_launch, mid, hi)
        hi = mid
    direction = East
    steps = lo
    if steps > 16:
        steps = 32 - steps
        direction = West
    for _ in range(steps):
        move(direction)
    rice_worker()


def rice_worker():
    goal = 2000000
    prepared = False
    for band in range(128):
        # 每带种两茬，收完后沿原田继续找下一带黏土。
        if not prepared:
            step = 0
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 1
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 2
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 3
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 4
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 5
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 6
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 7
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 8
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 9
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 10
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 11
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 12
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 13
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 14
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 15
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 16
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 17
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 18
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 19
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 20
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 21
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 22
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 23
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 24
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 25
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 26
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 27
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 28
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 29
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 30
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
            step = 31
            direction = North
            for _ in range(128):
                if get_ground_type() == Grounds.Clay:
                    break
                if not dig():
                    quick_print("rice_failed", "clay", band)
                    return
            if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
                rice_water()
            move(direction)
        prepared = False
        # 前七带的理论上限为 1,835,008 米。进入尾带后按每行 4,096 米估算补种量，留四行余量。
        replant = 32
        remaining = goal - num_items(Items.Rice) - 131072
        if band >= 7 and remaining < 131072:
            replant = min(32, max(0, remaining // 4096 + 4))
        step = 0
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 1
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 2
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 3
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 4
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 5
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 6
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 7
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 8
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 9
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 10
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 11
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 12
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 13
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 14
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 15
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 16
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 17
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 18
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 19
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 20
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 21
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 22
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 23
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 24
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 25
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 26
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 27
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 28
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 29
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 30
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        step = 31
        direction = North
        if rice_harvest():
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            if step < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    rice_water()
        move(direction)
        if band < 2:
            # 先收一段，再回到起点下挖六行，让余下的植株在这段时间继续长。
            for _ in range(18):
                rice_harvest()
                move(North)
            for _ in range(14):
                move(North)
            if not rice_sow_segment(6):
                return
            for _ in range(12):
                move(North)
            for _ in range(14):
                rice_harvest()
                move(North)
            for _ in range(6):
                move(North)
            if not rice_sow_segment(26):
                return
            prepared = True
        else:
            step = 0
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 1
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 2
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 3
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 4
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 5
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 6
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 7
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 8
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 9
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 10
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 11
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 12
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 13
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 14
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 15
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 16
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 17
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 18
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 19
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 20
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 21
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 22
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 23
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 24
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 25
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 26
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 27
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 28
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 29
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 30
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)
            step = 31
            direction = North
            rice_harvest()
            if band >= 7 and num_items(Items.Rice) >= goal:
                clear()
                return
            move(direction)


def rice_sow_segment(count):
    for _ in range(count):
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return False
        if get_ground_type() == Grounds.Clay and plant(Entities.Rice):
            rice_water()
        move(North)
    return True


def rice_harvest():
    if can_harvest():
        return harvest()
    if get_entity_type() != Entities.Rice:
        return False
    if get_water() < 0.30:
        # 库存门槛覆盖 32 台机同期提出的浇水量。
        stock = num_items(Items.Water)
        if stock >= 64:
            use_item(Items.Water, 2)
        elif stock >= 32:
            use_item(Items.Water)
    while not can_harvest():
        if get_entity_type() != Entities.Rice:
            return False
        for _ in range(16):
            pass
    return harvest()


def rice_water():
    # 开局优先给前六行浇水，其余库存留给实际遇到的未熟干田。
    water = get_water()
    if water < 0.15 and (get_time() > 20 or get_pos_y() < 6):
        if num_items(Items.Water) >= 64:
            use_item(Items.Water, 2)
        elif num_items(Items.Water) >= 32:
            use_item(Items.Water)


if __name__ == "__main__":
    lb_rice()
