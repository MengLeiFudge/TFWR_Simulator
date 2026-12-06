from __builtins__ import *
# 完整轮时间：2:50.581（原版干草单机场景游戏随机 200/200 轮，95% CI ±0.410 秒，实机待验证）。

def lb_hay_single():
    set_world_size(5)

    # 草格为 (4,3) 和 (4,4)，(1,1) 和 (2,1) 超出两个草格的伴生范围。
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(West)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(South)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)

    # 先看原生草的伴生，满足时直接留到生产收割。
    prepare_grass(4)
    use_item(Items.Water, 4)
    move(North)
    prepare_grass(3)
    use_item(Items.Water, 4)
    move(South)

    # 1,221 次满伴生收获共 100,024,320 干草。最后一趟从北格只回南格。
    for _ in range(609):
        harvest()
        prepare_grass(4)
        water_grass()
        move(North)
        harvest()
        prepare_grass(3)
        water_grass()
        move(South)

    harvest()
    prepare_grass(4)
    water_grass()
    move(North)
    harvest()
    move(South)
    harvest()


def prepare_grass(other_y):
    kind, (x, y) = get_companion()
    while kind != Entities.Bush:
        harvest()
        kind, (x, y) = get_companion()
    if y == other_y:
        if x == 4:
            other = (4, other_y)
            harvest()
            kind, pos = get_companion()
            while kind != Entities.Bush or pos == other:
                harvest()
                kind, pos = get_companion()


def water_grass():
    # 再生到下次收获至少 800t。取水位时已过 200t，余下 600t 内至多衰减一次。
    # 0.71 × 0.99 的水位已够。若灌满，浇水动作和随后往返也给足 800t。
    if get_water() < 0.71:
        use_item(Items.Water, 4)


if __name__ == "__main__":
    lb_hay_single()
