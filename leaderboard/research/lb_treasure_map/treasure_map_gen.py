"""生成藏宝图榜脚本：静态 9 层图节点 2t/字符解析、单标记零分配逐层 BFS、智能避浅坑塌方隧道与短图跳过。"""


def build_nodes_source():
    lines = ['def build_nodes():']
    for i in range(64):
        lines.append(f'    m9_{i} = {{0: 0}}')
    for z in range(8, 0, -1):
        for i in range(64):
            lines.append(f'    m{z}_{i} = {{0: 0, "D": m{z+1}_{i}}}')
        for y in range(8):
            row = y * 8
            nr = ((y + 1) % 8) * 8
            sr = ((y - 1) % 8) * 8
            for x in range(8):
                i = row + x
                lines.append(f'    m{z}_{i}["E"] = m{z}_{row + (x + 1) % 8}')
                lines.append(f'    m{z}_{i}["W"] = m{z}_{row + (x - 1) % 8}')
                lines.append(f'    m{z}_{i}["N"] = m{z}_{nr + x}')
                lines.append(f'    m{z}_{i}["S"] = m{z}_{sr + x}')
    starts = []
    for ty in range(2, 6):
        for tx in range(2, 6):
            lines.append(f'    s_{tx}_{ty} = {{"D": m1_{ty * 8 + tx}}}')
            starts.append(f's_{tx}_{ty}')
    lines.append('    return (' + ', '.join(starts) + ')')
    return '\n'.join(lines)


TEMPLATE = '''from __builtins__ import *
# 完整轮时间：{finish}


def lb_treasure_map():
    starts = build_nodes()
    mark = 0
    cycle = 0
    while True:
        if cycle == 0 or (-get_pos_z()) % 16 < {reuse_min_z} or abs(get_pos_x() - 3) + abs(get_pos_y() - 3) > {reuse_max_dist}:
            clear()
            move(East)
            move(North)
            move(East)
            move(North)
            move(East)
            move(North)
        cycle += 1
        while get_ground_type() != Grounds.Basalt:
            dig()
        tx, ty = measure()
        tunnel_smart(tx, ty)
        while get_ground_type() != Grounds.Treasure_Map:
            dig()
        path = measure()
        if len(path) < {min_path_len} and num_items(Items.Gold) + (len(path) + 1) * 16 < 115000:
            continue
        mark += 1
        node = starts[(ty - 2) * 4 + (tx - 2)]
        cur = node["D"]
        for letter in path:
            node = node[letter]
            node[0] = mark
        dig()
        for _ in range(8):
            below = cur["D"]
            if below[0] != mark:
                cur[0] = 0
                cur[2] = None
                queue = [cur]
                head = 0
                found = None
                while True:
                    p = queue[head]
                    head += 1
                    q = p["E"]
                    if q[0] == mark:
                        q[0] = 0
                        q[1] = p
                        q[2] = East
                        if q["D"][0] == mark:
                            found = q
                            break
                        queue.append(q)
                    q = p["W"]
                    if q[0] == mark:
                        q[0] = 0
                        q[1] = p
                        q[2] = West
                        if q["D"][0] == mark:
                            found = q
                            break
                        queue.append(q)
                    q = p["N"]
                    if q[0] == mark:
                        q[0] = 0
                        q[1] = p
                        q[2] = North
                        if q["D"][0] == mark:
                            found = q
                            break
                        queue.append(q)
                    q = p["S"]
                    if q[0] == mark:
                        q[0] = 0
                        q[1] = p
                        q[2] = South
                        if q["D"][0] == mark:
                            found = q
                            break
                        queue.append(q)
                route = []
                c = found
                while c[2] != None:
                    route.append(c[2])
                    c = c[1]
                while route:
                    move(route.pop())
                cur = found
                below = cur["D"]
            dig()
            cur = below
        harvest()
        if num_items(Items.Gold) >= 115000:
            return


def tunnel_smart(tx, ty):
    # 仅当当前层深超过剩余水平步数时在中间柱挖一格触发塌方，避免浅层（z<=left）触顶空挖。
    bz = (-get_pos_z()) % 16
    dx = tx - get_pos_x()
    dy = ty - get_pos_y()
    h = East
    if dx < 0:
        dx = -dx
        h = West
    v = North
    if dy < 0:
        dy = -dy
        v = South
    left = dx + dy
    for _ in range(dx):
        move(h)
        left -= 1
        if left and bz > left:
            dig()
    for _ in range(dy):
        move(v)
        left -= 1
        if left and bz > left:
            dig()


{builder}


if __name__ == "__main__":
    lb_treasure_map()
'''


def generate(params, template):
    if template is not None:
        raise ValueError('独立生成器不接受母版文件')
    return TEMPLATE.format(
        finish=params['finish'],
        reuse_min_z=int(params['reuse_min_z']),
        reuse_max_dist=int(params['reuse_max_dist']),
        min_path_len=int(params['min_path_len']),
        builder=build_nodes_source(),
    )
