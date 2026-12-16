import ast
import os

DIRS_NAME = ["North", "East", "South", "West"]
DELTAS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
BACK = [2, 3, 0, 1]
WEIGHTS = [1, 2, 4, 8]

def get_grid():
    grid = []
    for u in range(64):
        x, y = u % 8, u // 8
        row = []
        for d in range(4):
            nx, ny = x + DELTAS[d][0], y + DELTAS[d][1]
            row.append(nx + 8 * ny if 0 <= nx < 8 and 0 <= ny < 8 else -1)
        grid.append(tuple(row))
    return grid

def generate_ms_v3(out_path, scan_gap=5, mod1_until=0, mod2_until=255, ep_until=260, desc=""):
    grid = get_grid()
    lines = []
    w = lines.append

    w("from __builtins__ import *")
    w(f"# 完整轮时间：待C#筛选；{desc}")
    w("")
    w("TARGET_GOLD = 616448")
    w("REUSE_LIMIT = 300")
    w("DIRS = [North, East, South, West]")
    w("DIR_IDX = {North: 0, East: 1, South: 2, West: 3}")
    w("BACK = [2, 3, 0, 1]")
    w("WEIGHTS = [1, 2, 4, 8]")
    w("MULT = 2 ** (num_unlocked(Unlocks.Mazes) - 1)")
    w(f"SCAN_GAP = {scan_gap}")
    w(f"MOD1_UNTIL = {mod1_until}")
    w(f"MOD2_UNTIL = {mod2_until}")
    w(f"EP_UNTIL = {ep_until}")
    w("")
    w("GRID = " + repr(grid))
    w("")

    # First function MUST be lb_maze_single!
    w("def lb_maze_single():")
    w("    cost = 8 * MULT")
    w("    plant(Entities.Bush)")
    w("    use_item(Items.Weird_Substance, cost)")
    w("    solve_zt_astar(cost)")
    w("")

    # Global scalars
    for u in range(64):
        w(f"v{u} = True")
    for u in range(64):
        w(f"p{u} = None")
    for u in range(64):
        w(f"x{u} = None")
    for i in range(7):
        w(f"ny{i} = None")
    for i in range(1, 8):
        w(f"sy{i} = None")
    for i in range(7):
        w(f"ex{i} = None")
    for i in range(1, 8):
        w(f"wx{i} = None")
    w("q0 = []")
    w("q1 = []")
    w("found = False")
    w("target = -1")
    w("pos = 0")
    w("goal = 0")
    w("reloc = 0")
    w("next_reloc = 8")
    w("scan_on = False")
    w("saved_x = None")
    w("known_cnt = 1")
    w("sensed_cnt = 0")
    w("scanner = None")
    w("masks = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]")
    w("known = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]")
    w("sensed = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]")
    w("in_fr = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]")
    w("next_scan = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1]")
    w("frontier = []")
    w("walls_dir = []")
    w("linked = []")
    w("")

    # Stop & hit callbacks (ZERO q0.pop()!! `if found: return` exits immediately!)
    w("def stop_bfs():")
    w("    global found")
    w("    found = True")
    w("")
    w("def hit_goal():")
    w("    global pos")
    w("    pos = goal")
    w("")
    w("def noop_exp():")
    w("    return")
    w("")

    # 64 combined XY-binders bxy_{u}(a0, a1): ONE dynamic call instead of CX+CY+by+bx!
    for u in range(64):
        sx_v = u % 8
        sy_v = u // 8
        w(f"def bxy_{u}(a0, a1):")
        for y in range(7):
            w(f"    global ny{y}")
        for y in range(1, 8):
            w(f"    global sy{y}")
        for x in range(7):
            w(f"    global ex{x}")
        for x in range(1, 8):
            w(f"    global wx{x}")
        for y in range(7):
            w(f"    ny{y} = {'a0' if y < sy_v else 'a1'}")
        for y in range(1, 8):
            w(f"    sy{y} = {'a0' if y > sy_v else 'a1'}")
        for x in range(7):
            w(f"    ex{x} = {'a0' if x < sx_v else 'a1'}")
        for x in range(1, 8):
            w(f"    wx{x} = {'a0' if x > sx_v else 'a1'}")
    w("BIND_XY = [" + ", ".join(f"bxy_{u}" for u in range(64)) + "]")
    w("")

    # 64 frontier hit callbacks (ZERO q0.pop()!)
    for u in range(64):
        w(f"def hf_{u}():")
        w("    global found")
        w("    global target")
        w("    found = True")
        w(f"    target = {u}")
    w("HF_TBL = [" + ", ".join(f"hf_{u}" for u in range(64)) + "]")
    w("")

    # 0t reset_v()
    w("def reset_v():")
    for u in range(64):
        w(f"    global v{u}")
    for u in range(64):
        w(f"    v{u} = True")
    w("")

    # 224 directed step functions s_{u}_{v} (uses plain next_scan[nb] + scanner(nb)!)
    rev_entries = []
    for u in range(64):
        for d in range(4):
            nb = grid[u][d]
            if nb != -1:
                dname = DIRS_NAME[d]
                rev_dname = DIRS_NAME[BACK[d]]
                w(f"def s_{u}_{nb}():")
                w("    global pos")
                w(f"    move({dname})")
                w("    if scan_on:")
                w(f"        if reloc >= next_scan[{nb}]:")
                w(f"            if scanner({nb}):")
                w(f"                pos = {nb}")
                w("                return")
                w(f"    p{nb}()")
                rev_entries.append(f"s_{u}_{nb}: ({nb}, {rev_dname})")
    w("REV_STEP = {" + ", ".join(rev_entries) + "}")
    w("")

    # Mask-specialized Zero-Tick 2-Bucket Dial A* expansion functions e_{u}_{m}
    dispatch_rows = []
    for u in range(64):
        ux, uy = u % 8, u // 8
        valid_mask = 0
        for d in range(4):
            if grid[u][d] != -1:
                valid_mask |= WEIGHTS[d]
        row_fns = ["noop_exp"]
        for m in range(1, valid_mask + 1):
            if (m & ~valid_mask) != 0:
                row_fns.append("None")
                continue
            fn_name = f"e_{u}_{m}"
            row_fns.append(fn_name)
            dirs_in_m = [d for d in range(4) if (m & WEIGHTS[d]) != 0]
            w(f"def {fn_name}():")
            for d in dirs_in_m:
                nb = grid[u][d]
                w(f"    global v{nb}")
                w(f"    global p{nb}")
            for d in dirs_in_m:
                nb = grid[u][d]
                if d == 0:
                    push_fn = f"ny{uy}"
                elif d == 1:
                    push_fn = f"ex{ux}"
                elif d == 2:
                    push_fn = f"sy{uy}"
                else:
                    push_fn = f"wx{ux}"
                w(f"    if v{nb}:")
                w(f"        v{nb} = False")
                w(f"        p{nb} = s_{nb}_{u}")
                w(f"        {push_fn}(x{nb})")
        dispatch_rows.append("[" + ", ".join(row_fns) + "]")
    w("DISPATCH = [")
    for r in dispatch_rows:
        w("    " + r + ",")
    w("]")
    w("")

    # 64 tiny setter/getter/starter/armer helpers (NO SET_NS / GET_NS!)
    for u in range(64):
        w(f"def sd_{u}():")
        w(f"    global v{u}")
        w(f"    global p{u}")
        w(f"    v{u} = False")
        w(f"    p{u} = hit_goal")
        w(f"    q0.append(x{u})")
    w("START_DST = [" + ", ".join(f"sd_{u}" for u in range(64)) + "]")

    for u in range(64):
        w(f"def as_{u}():")
        w("    global saved_x")
        w(f"    global x{u}")
        w(f"    saved_x = x{u}")
        w(f"    x{u} = stop_bfs")
    w("ARM_SRC = [" + ", ".join(f"as_{u}" for u in range(64)) + "]")

    for u in range(64):
        w(f"def ds_{u}():")
        w(f"    global x{u}")
        w(f"    x{u} = saved_x")
    w("DISARM_SRC = [" + ", ".join(f"ds_{u}" for u in range(64)) + "]")

    for u in range(64):
        w(f"def sx_{u}(fn):")
        w(f"    global x{u}")
        w(f"    x{u} = fn")
    w("SET_X = [" + ", ".join(f"sx_{u}" for u in range(64)) + "]")

    for u in range(64):
        w(f"def wf_{u}():")
        w(f"    p{u}()")
    w("WALK_FROM = [" + ", ".join(f"wf_{u}" for u in range(64)) + "]")

    for u in range(64):
        w(f"def gp_{u}():")
        w(f"    return p{u}")
    w("GET_P = [" + ", ".join(f"gp_{u}" for u in range(64)) + "]")
    w("")

    # Core helpers: flat walls_dir + ultra-lean scan_post (zero item[0], zero opened==None, zero not sensed!)
    w("def open_edge(u, d, q, b):")
    w("    global known_cnt")
    w("    linked[u][d] = True")
    w("    linked[q][b] = True")
    w("    mu = masks[u] + WEIGHTS[d]")
    w("    masks[u] = mu")
    w("    SET_X[u](DISPATCH[u][mu])")
    w("    mq = masks[q] + WEIGHTS[b]")
    w("    masks[q] = mq")
    w("    SET_X[q](DISPATCH[q][mq])")
    w("    if not known[q]:")
    w("        known[q] = True")
    w("        known_cnt += 1")
    w("    if not sensed[q] and not in_fr[q]:")
    w("        frontier.append(q)")
    w("        in_fr[q] = True")
    w("")

    w("def sense_cell(u):")
    w("    global sensed_cnt")
    w("    global scanner")
    w("    sensed[u] = True")
    w("    sensed_cnt += 1")
    w("    if sensed_cnt == 64:")
    w("        scanner = scan_post")
    w("    in_fr[u] = False")
    w("    row = GRID[u]")
    w("    lnku = linked[u]")
    w("    wu = walls_dir[u]")
    w("    for d in range(4):")
    w("        q = row[d]")
    w("        if q == -1 or lnku[d]:")
    w("            continue")
    w("        dr = DIRS[d]")
    w("        b = BACK[d]")
    w("        if can_move(dr):")
    w("            if sensed[q]:")
    w("                wu.remove(dr)")
    w("                wq = walls_dir[q]")
    w("                wq.remove(DIRS[b])")
    w("                if not wq:")
    w("                    next_scan[q] = 999")
    w("            open_edge(u, d, q, b)")
    w("        else:")
    w("            if not sensed[q]:")
    w("                wu.append(dr)")
    w("                walls_dir[q].append(DIRS[b])")
    w("    if wu:")
    w("        ns = next_reloc")
    w("        if ns < 8:")
    w("            ns = 8")
    w("        next_scan[u] = ns")
    w("    else:")
    w("        next_scan[u] = 999")
    w("")

    w("def open_found(u, first_dr):")
    w("    wu = walls_dir[u]")
    w("    opened = [first_dr]")
    w("    for dr in wu:")
    w("        if dr != first_dr and can_move(dr):")
    w("            opened.append(dr)")
    w("    row = GRID[u]")
    w("    for dr in opened:")
    w("        d = DIR_IDX[dr]")
    w("        q = row[d]")
    w("        b = BACK[d]")
    w("        wu.remove(dr)")
    w("        wq = walls_dir[q]")
    w("        wq.remove(DIRS[b])")
    w("        if not wq:")
    w("            next_scan[q] = 999")
    w("        open_edge(u, d, q, b)")
    w("    if not wu:")
    w("        next_scan[u] = 999")
    w("    return True")
    w("")

    w("def scan_post(u):")
    w("    next_scan[u] = next_reloc")
    w("    for dr in walls_dir[u]:")
    w("        if can_move(dr):")
    w("            return open_found(u, dr)")
    w("    return False")
    w("")

    w("def scan_expl(u):")
    w("    if not sensed[u]:")
    w("        sense_cell(u)")
    w("        return True")
    w("    next_scan[u] = next_reloc")
    w("    for dr in walls_dir[u]:")
    w("        if can_move(dr):")
    w("            return open_found(u, dr)")
    w("    return False")
    w("")

    w("def run_astar(src, dst):")
    w("    global q0")
    w("    global q1")
    w("    global found")
    w("    reset_v()")
    w("    q0 = []")
    w("    q1 = []")
    w("    found = False")
    w("    ARM_SRC[src]()")
    w("    START_DST[dst]()")
    w("    bxy = BIND_XY[src]")
    w("    bxy(q0.append, q1.append)")
    w("    while True:")
    w("        for fn in q0:")
    w("            fn()")
    w("            if found:")
    w("                DISARM_SRC[src]()")
    w("                return")
    w("        q0 = q1")
    w("        q1 = []")
    w("        bxy(q0.append, q1.append)")
    w("")

    w("def solve_zt_astar(cost):")
    w("    global pos")
    w("    global goal")
    w("    global reloc")
    w("    global next_reloc")
    w("    global scan_on")
    w("    global found")
    w("    global target")
    w("    global q0")
    w("    global q1")
    w("    global known_cnt")
    w("    global sensed_cnt")
    w("    global scanner")
    w("    global frontier")
    w("    global walls_dir")
    w("    global linked")
    w("    pos = 0")
    w("    known_cnt = 1")
    w("    sensed_cnt = 0")
    w("    scanner = scan_expl")
    w("    frontier = []")
    w("    walls_dir = []")
    w("    linked = []")
    w("    for i in range(64):")
    w("        masks[i] = 0")
    w("        known[i] = False")
    w("        sensed[i] = False")
    w("        in_fr[i] = False")
    w("        next_scan[i] = -1")
    w("        walls_dir.append([])")
    w("        linked.append([False, False, False, False])")
    w("        SET_X[i](noop_exp)")
    w("    known[0] = True")
    w("    reloc = 0")
    w("    next_reloc = SCAN_GAP")
    w("    sense_cell(0)")
    w("    substance = Items.Weird_Substance")
    w("    even_flag = True")
    w("    for reloc in range(REUSE_LIMIT + 1):")
    w("        next_reloc = reloc + SCAN_GAP")
    w("        gx, gy = measure()")
    w("        goal = gy * 8 + gx")
    w("        if sensed_cnt == 64:")
    w("            if pos != goal:")
    w("                if reloc < EP_UNTIL and reloc >= next_scan[pos]:")
    w("                    scan_post(pos)")
    w("                if reloc < MOD1_UNTIL:")
    w("                    scan_on = True")
    w("                elif reloc < MOD2_UNTIL:")
    w("                    scan_on = even_flag")
    w("                else:")
    w("                    scan_on = False")
    w("                while pos != goal:")
    w("                    run_astar(pos, goal)")
    w("                    WALK_FROM[pos]()")
    w("        else:")
    w("            while pos != goal:")
    w("                if not sensed[pos]:")
    w("                    sense_cell(pos)")
    w("                if known[goal]:")
    w("                    if reloc < EP_UNTIL and reloc >= next_scan[pos]:")
    w("                        scan_post(pos)")
    w("                    scan_on = True")
    w("                    run_astar(pos, goal)")
    w("                    WALK_FROM[pos]()")
    w("                else:")
    w("                    nf = []")
    w("                    for f in frontier:")
    w("                        if not sensed[f]:")
    w("                            nf.append(f)")
    w("                            SET_X[f](HF_TBL[f])")
    w("                    frontier = nf")
    w("                    reset_v()")
    w("                    q0 = []")
    w("                    q1 = []")
    w("                    found = False")
    w("                    target = -1")
    w("                    START_DST[pos]()")
    w("                    bxy = BIND_XY[goal]")
    w("                    bxy(q0.append, q1.append)")
    w("                    while not found:")
    w("                        for fn in q0:")
    w("                            fn()")
    w("                            if found:")
    w("                                break")
    w("                        if not found:")
    w("                            q0 = q1")
    w("                            q1 = []")
    w("                            bxy(q0.append, q1.append)")
    w("                    for f in frontier:")
    w("                        SET_X[f](DISPATCH[f][masks[f]])")
    w("                    path = []")
    w("                    cur = target")
    w("                    while cur != pos:")
    w("                        par, dr = REV_STEP[GET_P[cur]()]")
    w("                        path.append((cur, dr))")
    w("                        cur = par")
    w("                    i = len(path) - 1")
    w("                    while i >= 0:")
    w("                        nv, dr = path[i]")
    w("                        move(dr)")
    w("                        pos = nv")
    w("                        if not sensed[pos]:")
    w("                            sense_cell(pos)")
    w("                            if known[goal]:")
    w("                                break")
    w("                        i -= 1")
    w("            if not sensed[pos]:")
    w("                sense_cell(pos)")
    w("        even_flag = not even_flag")
    w("        if reloc < REUSE_LIMIT:")
    w("            use_item(substance, cost)")
    w("        else:")
    w("            harvest()")
    w("")
    w('if __name__ == "__main__":')
    w("    lb_maze_single()")

    src = "\n".join(lines) + "\n"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(src)
    tree = ast.parse(src, filename=out_path)
    n_nodes = sum(1 for _ in ast.walk(tree))
    print(f"Generated {out_path}: {len(lines)} lines, {n_nodes} AST nodes")
    return out_path

if __name__ == "__main__":
    base = r"d:\project\other\TFWR_Simulator\.codex\tmp\subagent_wave4\maze_single"
    generate_ms_v3(
        os.path.join(base, "ms_v3.py"),
        scan_gap=5, mod1_until=0, mod2_until=255, ep_until=260,
        desc="ZeroTickA* v3: 零pop提前return + 64合一BIND_XY + 扁平walls_dir零分配scan_post (gap=5, mod2=255)。"
    )
    generate_ms_v3(
        os.path.join(base, "ms_v4.py"),
        scan_gap=6, mod1_until=0, mod2_until=240, ep_until=250,
        desc="ZeroTickA* v4: 零pop提前return + 64合一BIND_XY + 精简探墙 (gap=6, mod2=240)。"
    )
