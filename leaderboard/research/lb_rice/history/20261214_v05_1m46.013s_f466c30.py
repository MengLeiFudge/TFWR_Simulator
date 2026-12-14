from __builtins__ import *
# 完整轮时间：本生成版本尚无完整实机成绩。
# 生成自：leaderboard/research/lb_rice/lb_rice.py
# 生成配置：leaderboard/research/lb_rice/lb_rice.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


def lb_rice():
    rice_16(0)


def rice_16(lo):
    spawn_drone(rice_8, lo + 16)
    rice_8(lo)


def rice_8(lo):
    spawn_drone(rice_4, lo + 8)
    rice_4(lo)


def rice_4(lo):
    spawn_drone(rice_2, lo + 4)
    rice_2(lo)


def rice_2(lo):
    spawn_drone(rice_1, lo + 2)
    rice_1(lo)


def rice_1(lo):
    spawn_drone(rice_start, lo + 1)
    rice_start(lo)


def rice_start(lo):
    # 每四列共用第二列的井口。距最浅黏土不足四层时由各列自行找土。
    center = lo // 4 * 4 + 1
    if center <= 16:
        for _ in range(center):
            move(East)
    else:
        for _ in range(32 - center):
            move(West)
    for _ in range(4):
        if get_pos_z() > -13:
            dig()
    if lo < center:
        move(West)
    else:
        for _ in range(lo - center):
            move(East)
    rice_worker(lo)


def rice_wait(rank):
    if get_entity_type() != Entities.Rice:
        return False
    if get_water() < 0.4:
        if num_items(Items.Water) > rank // 4 + 2:
            use_item(Items.Water)
    while not can_harvest():
        if get_entity_type() != Entities.Rice:
            return False
        for _ in range(16):
            pass
    return harvest()


def rice_wait_tail(rank):
    if get_entity_type() != Entities.Rice:
        return False
    if get_water() < 0.65:
        if num_items(Items.Water) > rank // 4 + 2:
            use_item(Items.Water)
    while not can_harvest():
        if get_entity_type() != Entities.Rice:
            return False
        for _ in range(16):
            pass
    return harvest()


def rice_late(col):
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 0) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 1) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 2) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 3) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 4) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 5) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 6) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 7) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 8) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 9) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 10) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 11) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 12) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 13) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 14) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 15) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 16) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 17) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 18) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 19) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 20) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 21) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 22) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 23) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 24) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 25) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 26) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 27) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 28) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 29) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 30) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.3:
            if num_items(Items.Water) > (col + 31) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 0) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 0) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 1) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 1) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 2) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 2) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 3) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 3) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 4) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 4) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 5) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 5) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 6) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 6) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 7) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 7) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 8) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 8) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 9) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 9) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 10) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 10) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 11) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 11) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 12) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 12) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 13) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 13) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 14) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 14) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 15) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 15) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 16) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 16) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 17) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 17) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 18) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 18) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 19) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 19) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 20) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 20) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 21) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 21) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 22) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 22) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 23) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 23) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 24) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 24) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 25) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 25) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 26) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 26) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 27) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 27) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 28) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 28) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 29) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 29) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 30) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 30) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 31) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.3:
                    if num_items(Items.Water) > (col + 31) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 0) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 1) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 2) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 3) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 4) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 5) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 6) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 7) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 8) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 9) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 10) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 11) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 12) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 13) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 14) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 15) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 16) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 17) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 18) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 19) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 20) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 21) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 22) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 23) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 24) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 25) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 26) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 27) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 28) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 29) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 30) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 31) % 32)
    move(North)


def rice_worker(col):
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 0) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 1) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 2) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 3) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 4) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 5) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 6) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 7) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 8) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 9) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 10) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 11) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 12) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 13) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 14) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 15) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 16) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 17) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 18) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 19) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 20) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 21) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 22) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 23) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 24) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 25) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 26) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 27) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 28) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 29) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 30) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 31) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 0) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 1) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 2) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 3) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 4) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 5) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 6) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 7) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 8) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 9) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 10) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 11) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 12) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 13) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 14) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 15) % 32)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    slot = col % 4
    if slot == 0:
        move(East)
    elif slot == 2:
        move(West)
    elif slot == 3:
        move(West)
        move(West)
    stop = -32 + slot
    while get_pos_z() > stop:
        if not dig():
            return
    if slot == 0:
        move(West)
    elif slot == 2:
        move(East)
    elif slot == 3:
        move(East)
        move(East)
    resume = 10
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 0) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 1) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 2) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -39:
                resume = 3
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 3) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -38:
                resume = 4
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 4) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -37:
                resume = 5
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 5) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -36:
                resume = 6
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 6) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -35:
                resume = 7
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 7) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -34:
                resume = 8
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 8) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -33:
                resume = 9
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 9) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 16) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 17) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 18) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 19) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 20) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 21) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 22) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 23) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 24) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 25) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 26) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 27) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 28) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 29) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 30) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 31) % 32)
    move(North)
    move(North)
    move(North)
    move(North)
    if resume <= 3:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15 and get_time() >= 20:
                if num_items(Items.Water) > (col + 3) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    if resume <= 4:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15 and get_time() >= 20:
                if num_items(Items.Water) > (col + 4) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    if resume <= 5:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15 and get_time() >= 20:
                if num_items(Items.Water) > (col + 5) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    if resume <= 6:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15 and get_time() >= 20:
                if num_items(Items.Water) > (col + 6) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    if resume <= 7:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15 and get_time() >= 20:
                if num_items(Items.Water) > (col + 7) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    if resume <= 8:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15 and get_time() >= 20:
                if num_items(Items.Water) > (col + 8) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    if resume <= 9:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15 and get_time() >= 20:
                if num_items(Items.Water) > (col + 9) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 10) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 11) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 12) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 13) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 14) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 15) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 16) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 17) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 18) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 19) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 20) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 21) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 22) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 23) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 24) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 25) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 26) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 27) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 28) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 29) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 30) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15 and get_time() >= 20:
            if num_items(Items.Water) > (col + 31) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 0) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 0) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 1) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 1) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 2) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 2) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 3) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 3) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 4) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 4) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 5) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 5) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 6) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 6) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 7) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 7) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 8) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 8) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 9) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 9) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 10) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 10) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 11) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 11) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 12) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 12) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 13) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 13) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 14) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 14) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 15) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 15) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 16) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 16) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 17) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 17) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 18) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 18) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 19) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 19) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 20) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 20) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 21) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 21) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 22) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 22) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 23) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 23) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 24) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 24) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 25) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 25) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 26) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 26) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 27) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 27) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 28) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 28) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 29) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 29) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 30) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 30) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 31) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15 and get_time() >= 20:
                    if num_items(Items.Water) > (col + 31) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 0) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 1) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 2) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 3) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 4) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 5) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 6) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 7) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 8) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 9) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 10) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 11) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 12) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 13) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 14) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 15) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 16) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 17) % 32)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    slot = col % 4
    if slot == 0:
        move(East)
    elif slot == 2:
        move(West)
    elif slot == 3:
        move(West)
        move(West)
    stop = -48 + slot
    while get_pos_z() > stop:
        if not dig():
            return
    if slot == 0:
        move(West)
    elif slot == 2:
        move(East)
    elif slot == 3:
        move(East)
        move(East)
    resume = 10
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 0) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 1) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 2) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 3) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 4) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -55:
                resume = 5
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 5) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -54:
                resume = 6
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 6) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -53:
                resume = 7
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 7) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -52:
                resume = 8
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 8) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if resume == 10:
        while get_ground_type() != Grounds.Clay:
            if get_pos_z() <= -51:
                resume = 9
                break
            if not dig():
                return
        if resume == 10:
            if plant(Entities.Rice):
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 9) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 18) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 19) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 20) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 21) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 22) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 23) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 24) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 25) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 26) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 27) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 28) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 29) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 30) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 31) % 32)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    if resume <= 5:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15:
                if num_items(Items.Water) > (col + 5) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    if resume <= 6:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15:
                if num_items(Items.Water) > (col + 6) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    if resume <= 7:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15:
                if num_items(Items.Water) > (col + 7) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    if resume <= 8:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15:
                if num_items(Items.Water) > (col + 8) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    if resume <= 9:
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.15:
                if num_items(Items.Water) > (col + 9) % 32 // 4 + 2:
                    use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 10) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 11) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 12) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 13) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 14) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 15) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 16) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 17) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 18) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 19) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 20) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 21) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 22) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 23) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 24) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 25) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 26) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 27) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 28) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 29) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 30) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 31) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 0) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 0) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 1) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 1) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 2) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 2) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 3) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 3) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 4) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 4) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 5) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 5) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 6) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 6) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 7) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 7) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 8) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 8) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 9) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 9) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 10) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 10) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 11) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 11) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 12) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 12) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 13) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 13) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 14) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 14) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 15) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 15) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 16) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 16) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 17) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 17) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 18) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 18) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 19) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 19) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 20) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 20) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 21) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 21) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 22) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 22) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 23) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 23) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 24) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 24) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 25) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 25) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 26) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 26) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 27) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 27) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 28) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 28) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 29) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 29) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 30) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 30) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 31) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 31) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 0) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 1) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 2) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 3) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 4) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 5) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 6) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 7) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 8) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 9) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 10) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 11) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 12) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 13) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 14) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 15) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 16) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 17) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 18) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 19) % 32)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    slot = col % 4
    if slot == 0:
        move(East)
    elif slot == 2:
        move(West)
    elif slot == 3:
        move(West)
        move(West)
    stop = -64 + slot
    while get_pos_z() > stop:
        if not dig():
            return
    if slot == 0:
        move(West)
    elif slot == 2:
        move(East)
    elif slot == 3:
        move(East)
        move(East)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 0) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 1) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 2) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 3) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 4) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 5) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 6) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 7) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 20) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 21) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 22) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 23) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 24) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 25) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 26) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 27) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 28) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 29) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 30) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 31) % 32)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 8) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 9) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 10) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 11) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 12) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 13) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 14) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 15) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 16) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 17) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 18) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 19) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 20) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 21) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 22) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 23) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 24) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 25) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 26) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 27) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 28) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 29) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 30) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    while get_ground_type() != Grounds.Clay:
        if not dig():
            return
    if plant(Entities.Rice):
        if get_water() < 0.15:
            if num_items(Items.Water) > (col + 31) % 32 // 4 + 2:
                use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 0) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 0) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 1) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 1) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 2) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 2) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 3) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 3) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 4) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 4) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 5) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 5) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 6) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 6) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 7) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 7) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 8) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 8) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 9) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 9) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 10) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 10) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 11) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 11) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 12) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 12) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 13) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 13) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 14) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 14) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 15) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 15) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 16) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 16) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait((col + 17) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 17) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 18) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 18) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 19) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 19) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 20) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 20) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 21) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 21) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 22) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 22) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 23) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 23) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 24) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 24) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 25) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 25) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 26) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 26) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 27) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 27) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 28) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 28) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 29) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 29) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 30) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 30) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        picked = harvest()
    else:
        picked = rice_wait_tail((col + 31) % 32)
    if picked:
        if get_ground_type() == Grounds.Dry_Rice_Terrace:
            dig()
            if get_ground_type() == Grounds.Clay:
                plant(Entities.Rice)
                if get_water() < 0.15:
                    if num_items(Items.Water) > (col + 31) % 32 // 4 + 2:
                        use_item(Items.Water)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 0) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 1) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 2) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 3) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 4) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 5) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 6) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 7) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 8) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 9) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 10) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 11) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 12) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 13) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 14) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 15) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 16) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait((col + 17) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 18) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 19) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 20) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 21) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 22) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 23) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 24) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 25) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 26) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 27) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 28) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 29) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 30) % 32)
    move(North)
    if can_harvest():
        harvest()
    else:
        rice_wait_tail((col + 31) % 32)
    move(North)
    slot = col % 4
    if slot == 0:
        move(East)
    elif slot == 2:
        move(West)
    elif slot == 3:
        move(West)
        move(West)
    stop = -80 + slot
    while get_pos_z() > stop:
        if not dig():
            return
    if slot == 0:
        move(West)
    elif slot == 2:
        move(East)
    elif slot == 3:
        move(East)
        move(East)
    rice_late(col)
    slot = col % 4
    if slot == 0:
        move(East)
    elif slot == 2:
        move(West)
    elif slot == 3:
        move(West)
        move(West)
    stop = -96 + slot
    while get_pos_z() > stop:
        if not dig():
            return
    if slot == 0:
        move(West)
    elif slot == 2:
        move(East)
    elif slot == 3:
        move(East)
        move(East)
    rice_late(col)
    slot = col % 4
    if slot == 0:
        move(East)
    elif slot == 2:
        move(West)
    elif slot == 3:
        move(West)
        move(West)
    stop = -112 + slot
    while get_pos_z() > stop:
        if not dig():
            return
    if slot == 0:
        move(West)
    elif slot == 2:
        move(East)
    elif slot == 3:
        move(East)
        move(East)
    rice_late(col)
    slot = col % 4
    if slot == 0:
        move(East)
    elif slot == 2:
        move(West)
    elif slot == 3:
        move(West)
        move(West)
    stop = -128 + slot
    while get_pos_z() > stop:
        if not dig():
            return
    if slot == 0:
        move(West)
    elif slot == 2:
        move(East)
    elif slot == 3:
        move(East)
        move(East)
    for band in range(7, 20):
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 0) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 1) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 2) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 3) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 4) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 5) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 6) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 7) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 8) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 9) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 10) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 11) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 12) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 13) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 14) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 15) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 16) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 17) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 18) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 19) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 20) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 21) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 22) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 23) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 24) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 25) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 26) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 27) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 28) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 29) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 30) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        while get_ground_type() != Grounds.Clay:
            if not dig():
                return
        if plant(Entities.Rice):
            if get_water() < 0.3:
                if num_items(Items.Water) > (col + 31) % 32 // 4 + 2:
                    use_item(Items.Water)
        move(North)
        replant = 32
        remaining = 2000000 - num_items(Items.Rice) - 131072
        if remaining < 131072:
            replant = min(32, max(0, remaining // 4096 + 4))
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 0) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 0 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 0) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 1) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 1 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 1) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 2) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 2 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 2) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 3) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 3 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 3) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 4) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 4 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 4) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 5) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 5 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 5) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 6) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 6 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 6) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 7) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 7 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 7) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 8) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 8 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 8) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 9) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 9 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 9) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 10) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 10 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 10) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 11) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 11 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 11) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 12) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 12 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 12) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 13) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 13 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 13) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 14) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 14 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 14) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 15) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 15 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 15) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 16) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 16 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 16) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait((col + 17) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 17 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 17) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 18) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 18 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 18) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 19) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 19 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 19) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 20) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 20 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 20) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 21) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 21 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 21) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 22) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 22 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 22) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 23) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 23 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 23) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 24) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 24 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 24) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 25) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 25 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 25) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 26) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 26 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 26) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 27) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 27 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 27) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 28) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 28 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 28) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 29) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 29 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 29) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 30) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 30 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 30) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            picked = harvest()
        else:
            picked = rice_wait_tail((col + 31) % 32)
        if picked:
            if num_items(Items.Rice) >= 2000000:
                clear()
                return
            if 31 < replant and get_ground_type() == Grounds.Dry_Rice_Terrace:
                dig()
                if get_ground_type() == Grounds.Clay:
                    plant(Entities.Rice)
                    if get_water() < 0.65:
                        stock = num_items(Items.Water)
                        if stock >= 64:
                            use_item(Items.Water, 2)
                        elif stock > (col + 31) % 32 // 4 + 2:
                            use_item(Items.Water)
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 0) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 1) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 2) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 3) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 4) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 5) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 6) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 7) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 8) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 9) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 10) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 11) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 12) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 13) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 14) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 15) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 16) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait((col + 17) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 18) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 19) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 20) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 21) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 22) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 23) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 24) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 25) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 26) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 27) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 28) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 29) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 30) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)
        if can_harvest():
            harvest()
        else:
            rice_wait_tail((col + 31) % 32)
        if num_items(Items.Rice) >= 2000000:
            clear()
            return
        move(North)


if __name__ == "__main__":
    lb_rice()
