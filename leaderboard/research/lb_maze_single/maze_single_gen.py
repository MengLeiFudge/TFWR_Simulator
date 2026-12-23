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


def build_r3(
    out_path,
    scan_gap=5,
    scan_mod=2,
    mod2_until=255,
    ep_until=260,
    desc="",
):
    grid = get_grid()
    lines = []
    w = lines.append

    w("from __builtins__ import *")
    w(f"# 完整轮时间：待验证；{desc}")
    w("")
    w("TARGET_GOLD = 616448")
    w("REUSE_LIMIT = 300")
    w("DIRS = (North, East, South, West)")
    w("DIR_IDX = {North: 0, East: 1, South: 2, West: 3}")
    w("BACK = (2, 3, 0, 1)")
    w("WEIGHTS = (1, 2, 4, 8)")
    w("MULT = 2 ** (num_unlocked(Unlocks.Mazes) - 1)")
    w(f"SCAN_GAP = {scan_gap}")
    w(f"MOD2_UNTIL = {mod2_until}")
    w(f"EP_UNTIL = {ep_until}")
    w("")
    w("GRID = " + repr(tuple(grid)))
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
        w(f"d{u} = False")
    for u in range(64):
        w(f"p{u} = None")
    for u in range(64):
        w(f"ns{u} = -1")
    for i in range(7):
        w(f"ny{i} = False")
    for i in range(1, 8):
        w(f"sy{i} = False")
    for i in range(7):
        w(f"ex{i} = False")
    for i in range(1, 8):
        w(f"wx{i} = False")
    w("q1 = []")
    w("found = False")
    w("target = -1")
    w("pos = 0")
    w("goal = 0")
    w("reloc = 0")
    w("next_reloc = 8")
    w("scan_active = False")
    w("known_cnt = 1")
    w("sensed_cnt = 0")
    w("masks = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]")
    w("known = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]")
    w("sensed = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]")
    w("in_fr = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]")
    w("next_scan = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1]")
    w("cur_upd = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]")
    w("frontier = []")
    w("walls_dir = []")
    w("linked = []")
    w("")

    # Static 0t helpers
    w("def hit_goal():")
    w("    global pos")
    w("    pos = goal")
    w("")
    w("def noop_exp():")
    w("    return")
    w("")
    w("def kill_v():")
    for u in range(64):
        w(f"    global v{u}")
    for u in range(64):
        w(f"    v{u} = False")
    w("")
    w("def reset_v():")
    for u in range(64):
        w(f"    global v{u}")
    for u in range(64):
        w(f"    v{u} = d{u}")
    w("")
    w("def stop_bfs():")
    w("    global found")
    w("    found = True")
    w("    kill_v()")
    w("")
    w("def scan_step(nb, ns):")
    w("    return")
    w("")

    # 64 combined XY-binders bxy_{u}()
    for u in range(64):
        sx_v = u % 8
        sy_v = u // 8
        w(f"def bxy_{u}():")
        for y in range(7):
            w(f"    global ny{y}")
        for y in range(1, 8):
            w(f"    global sy{y}")
        for x in range(7):
            w(f"    global ex{x}")
        for x in range(1, 8):
            w(f"    global wx{x}")
        for y in range(7):
            w(f"    ny{y} = {'True' if y < sy_v else 'False'}")
        for y in range(1, 8):
            w(f"    sy{y} = {'True' if y > sy_v else 'False'}")
        for x in range(7):
            w(f"    ex{x} = {'True' if x < sx_v else 'False'}")
        for x in range(1, 8):
            w(f"    wx{x} = {'True' if x > sx_v else 'False'}")
    w("BIND_XY = (" + ", ".join(f"bxy_{u}" for u in range(64)) + ")")
    w("")

    # 224 ultra-lean directed step functions s_{u}_{nb} passing 0t scalar ns{nb}!
    rev_entries = []
    for u in range(64):
        for d in range(4):
            nb = grid[u][d]
            if nb != -1:
                dname = DIRS_NAME[d]
                rev_dname = DIRS_NAME[BACK[d]]
                w(f"def s_{u}_{nb}():")
                w(f"    move({dname})")
                w(f"    scan_step({nb}, ns{nb})")
                w(f"    p{nb}()")
                rev_entries.append(f"s_{u}_{nb}: ({nb}, {rev_dname})")
    w("REV_STEP = {" + ", ".join(rev_entries) + "}")
    w("")

    # Static initial definitions of x{u} and x{u}_{fd}
    for u in range(64):
        w(f"def x{u}():")
        w("    return")
        for fd in range(4):
            if grid[u][fd] != -1:
                w(f"def x{u}_{fd}():")
                w("    return")
    w("")

    # 224 exact-optimal q1 deferral poppers q1_{nb}_{fd}()
    for u in range(64):
        for fd in range(4):
            if grid[u][fd] != -1:
                w(f"def q1_{u}_{fd}():")
                w(f"    global v{u}")
                w(f"    if v{u}:")
                w(f"        v{u} = False")
                w(f"        x{u}_{fd}()")
    w("")

    # Mask-specialized EXACT-OPTIMAL Zero-Tick Direct-DFS0 expansion functions e_{u}_{m}
    for u in range(64):
        ux, uy = u % 8, u // 8
        valid_mask = 0
        for d in range(4):
            if grid[u][d] != -1:
                valid_mask |= WEIGHTS[d]
        for m in range(1, valid_mask + 1):
            if (m & ~valid_mask) != 0:
                continue
            fn_name = f"e_{u}_{m}"
            dirs_in_m = [d for d in range(4) if (m & WEIGHTS[d]) != 0]
            w(f"def {fn_name}():")
            for d in dirs_in_m:
                nb = grid[u][d]
                w(f"    global v{nb}")
                w(f"    global p{nb}")
            for d in dirs_in_m:
                nb = grid[u][d]
                if d == 0:
                    cond = f"ny{uy}"
                elif d == 1:
                    cond = f"ex{ux}"
                elif d == 2:
                    cond = f"sy{uy}"
                else:
                    cond = f"wx{ux}"
                bd = BACK[d]
                w(f"    if v{nb}:")
                w(f"        p{nb} = s_{nb}_{u}")
                w(f"        if {cond}:")
                w(f"            v{nb} = False")
                w(f"            x{nb}_{bd}()")
                w("        else:")
                w(f"            q1.append(q1_{nb}_{bd})")
    w("")

    # UPD_U[u][m]
    upd_rows = []
    for u in range(64):
        valid_mask = 0
        for d in range(4):
            if grid[u][d] != -1:
                valid_mask |= WEIGHTS[d]
        row = []
        for m in range(0, valid_mask + 1):
            if (m & ~valid_mask) != 0:
                row.append("None")
                continue
            uname = f"up_{u}_{m}"
            row.append(uname)
            w(f"def {uname}():")
            w(f"    global x{u}")
            w(f"    global d{u}")
            open_fds = [fd for fd in range(4) if (m & WEIGHTS[fd]) != 0]
            for fd in open_fds:
                w(f"    global x{u}_{fd}")
            is_deg2 = len(open_fds) >= 2
            w(f"    d{u} = {'True' if is_deg2 else 'False'}")
            w(f"    def x{u}():")
            if m == 0:
                w("        return")
            else:
                w(f"        e_{u}_{m}()")
            for fd in open_fds:
                subm = m & ~WEIGHTS[fd]
                w(f"    def x{u}_{fd}():")
                if subm == 0:
                    w("        return")
                else:
                    w(f"        e_{u}_{subm}()")
        upd_rows.append("(" + ", ".join(row) + ")")
    w("UPD_U = (")
    for r in upd_rows:
        w("    " + r + ",")
    w(")")
    w("")

    for u in range(64):
        w(f"def sd_{u}():")
        w(f"    global v{u}")
        w(f"    global p{u}")
        w(f"    v{u} = False")
        w(f"    p{u} = hit_goal")
        w(f"    x{u}()")
    w("START_DST = (" + ", ".join(f"sd_{u}" for u in range(64)) + ")")

    for u in range(64):
        w(f"def ab_{u}():")
        w(f"    global v{u}")
        valid_fds = [fd for fd in range(4) if grid[u][fd] != -1]
        for fd in valid_fds:
            w(f"    global x{u}_{fd}")
        w(f"    v{u} = True")
        for fd in valid_fds:
            w(f"    def x{u}_{fd}():")
            w("        stop_bfs()")
        w(f"    bxy_{u}()")
    w("AB_SRC = (" + ", ".join(f"ab_{u}" for u in range(64)) + ")")

    for u in range(64):
        w(f"def af_{u}():")
        w(f"    global v{u}")
        valid_fds = [fd for fd in range(4) if grid[u][fd] != -1]
        for fd in valid_fds:
            w(f"    global x{u}_{fd}")
        w(f"    v{u} = True")
        for fd in valid_fds:
            w(f"    def x{u}_{fd}():")
            w("        global found")
            w("        global target")
            w("        found = True")
            w(f"        target = {u}")
            w("        kill_v()")
    w("ARM_FR = (" + ", ".join(f"af_{u}" for u in range(64)) + ")")

    for u in range(64):
        w(f"def sp_{u}(fn):")
        w(f"    global p{u}")
        w(f"    p{u} = fn")
    w("SET_P = (" + ", ".join(f"sp_{u}" for u in range(64)) + ")")

    # 64 SET_NS[u](val) updating BOTH 0t scalar ns{u} AND next_scan[u]!
    for u in range(64):
        w(f"def sn_{u}(val):")
        w(f"    global ns{u}")
        w(f"    ns{u} = val")
        w(f"    next_scan[{u}] = val")
    w("SET_NS = (" + ", ".join(f"sn_{u}" for u in range(64)) + ")")

    for u in range(64):
        w(f"def wf_{u}():")
        w(f"    p{u}()")
    w("WALK_FROM = (" + ", ".join(f"wf_{u}" for u in range(64)) + ")")

    for u in range(64):
        w(f"def gp_{u}():")
        w(f"    return p{u}")
    w("GET_P = (" + ", ".join(f"gp_{u}" for u in range(64)) + ")")
    w("")

    # Static scan_step hot-swappers (INLINED scanner + 0t scalar ns check!)
    w("def set_scan_off():")
    w("    global scan_step")
    w("    global scan_active")
    w("    scan_active = False")
    w("    def scan_step(nb, ns):")
    w("        return")
    w("")
    w("def set_scan_on_expl():")
    w("    global scan_step")
    w("    global scan_active")
    w("    scan_active = True")
    w("    def scan_step(nb, ns):")
    w("        if reloc >= ns:")
    w("            if not sensed[nb]:")
    w("                sense_cell(nb)")
    w("                global pos")
    w("                pos = nb")
    w("                SET_P[nb](noop_exp)")
    w("                return")
    w("            SET_NS[nb](next_reloc)")
    w("            for dr in walls_dir[nb]:")
    w("                if can_move(dr):")
    w("                    open_found(nb, dr)")
    w("                    global pos")
    w("                    pos = nb")
    w("                    SET_P[nb](noop_exp)")
    w("                    return")
    w("")
    w("def set_scan_on_post():")
    w("    global scan_step")
    w("    global scan_active")
    w("    scan_active = True")
    w("    def scan_step(nb, ns):")
    w("        if reloc >= ns:")
    w("            SET_NS[nb](next_reloc)")
    w("            for dr in walls_dir[nb]:")
    w("                if can_move(dr):")
    w("                    open_found_post(nb, dr)")
    w("                    global pos")
    w("                    pos = nb")
    w("                    SET_P[nb](noop_exp)")
    w("                    return")
    w("")

    # Core graph helpers: open_edge (expl) + open_edge_post (zero known/sensed/frontier checks!)
    w("def open_edge(u, d, q, b):")
    w("    global known_cnt")
    w("    linked[u][d] = True")
    w("    linked[q][b] = True")
    w("    mu = masks[u] + WEIGHTS[d]")
    w("    masks[u] = mu")
    w("    uu = UPD_U[u][mu]")
    w("    cur_upd[u] = uu")
    w("    uu()")
    w("    mq = masks[q] + WEIGHTS[b]")
    w("    masks[q] = mq")
    w("    uq = UPD_U[q][mq]")
    w("    cur_upd[q] = uq")
    w("    uq()")
    w("    if not known[q]:")
    w("        known[q] = True")
    w("        known_cnt += 1")
    w("    if not sensed[q]:")
    w("        if not in_fr[q]:")
    w("            frontier.append(q)")
    w("            in_fr[q] = True")
    w("")

    w("def open_edge_post(u, d, q, b):")
    w("    mu = masks[u] + WEIGHTS[d]")
    w("    masks[u] = mu")
    w("    uu = UPD_U[u][mu]")
    w("    cur_upd[u] = uu")
    w("    uu()")
    w("    mq = masks[q] + WEIGHTS[b]")
    w("    masks[q] = mq")
    w("    uq = UPD_U[q][mq]")
    w("    cur_upd[q] = uq")
    w("    uq()")
    w("")

    w("def sense_cell(u):")
    w("    global sensed_cnt")
    w("    sensed[u] = True")
    w("    sensed_cnt += 1")
    w("    in_fr[u] = False")
    w("    row = GRID[u]")
    w("    lnku = linked[u]")
    w("    wu = walls_dir[u]")
    w("    for d in range(4):")
    w("        q = row[d]")
    w("        if q == -1:")
    w("            continue")
    w("        if lnku[d]:")
    w("            continue")
    w("        dr = DIRS[d]")
    w("        b = BACK[d]")
    w("        if can_move(dr):")
    w("            if sensed[q]:")
    w("                wu.remove(dr)")
    w("                wq = walls_dir[q]")
    w("                wq.remove(DIRS[b])")
    w("                if not wq:")
    w("                    SET_NS[q](999)")
    w("            open_edge(u, d, q, b)")
    w("        else:")
    w("            if not sensed[q]:")
    w("                wu.append(dr)")
    w("                walls_dir[q].append(DIRS[b])")
    w("    if wu:")
    w("        ns = next_reloc")
    w("        if ns < 8:")
    w("            ns = 8")
    w("        SET_NS[u](ns)")
    w("    else:")
    w("        SET_NS[u](999)")
    w("    if sensed_cnt == 64:")
    w("        if scan_active:")
    w("            set_scan_on_post()")
    w("")

    w("def open_found(u, first_dr):")
    w("    wu = walls_dir[u]")
    w("    opened = [first_dr]")
    w("    for dr in wu:")
    w("        if dr != first_dr:")
    w("            if can_move(dr):")
    w("                opened.append(dr)")
    w("    row = GRID[u]")
    w("    for dr in opened:")
    w("        d = DIR_IDX[dr]")
    w("        q = row[d]")
    w("        b = BACK[d]")
    w("        wu.remove(dr)")
    w("        wq = walls_dir[q]")
    w("        wq.remove(DIRS[b])")
    w("        if not wq:")
    w("            SET_NS[q](999)")
    w("        open_edge(u, d, q, b)")
    w("    if not wu:")
    w("        SET_NS[u](999)")
    w("")

    w("def open_found_post(u, first_dr):")
    w("    wu = walls_dir[u]")
    w("    opened = [first_dr]")
    w("    for dr in wu:")
    w("        if dr != first_dr:")
    w("            if can_move(dr):")
    w("                opened.append(dr)")
    w("    row = GRID[u]")
    w("    for dr in opened:")
    w("        d = DIR_IDX[dr]")
    w("        q = row[d]")
    w("        b = BACK[d]")
    w("        wu.remove(dr)")
    w("        wq = walls_dir[q]")
    w("        wq.remove(DIRS[b])")
    w("        if not wq:")
    w("            SET_NS[q](999)")
    w("        open_edge_post(u, d, q, b)")
    w("    if not wu:")
    w("        SET_NS[u](999)")
    w("")

    w("def scan_pos_post(u):")
    w("    SET_NS[u](next_reloc)")
    w("    for dr in walls_dir[u]:")
    w("        if can_move(dr):")
    w("            open_found_post(u, dr)")
    w("            return")
    w("")

    w("def run_astar(src, dst):")
    w("    global q1")
    w("    global found")
    w("    reset_v()")
    w("    q1 = []")
    w("    found = False")
    w("    AB_SRC[src]()")
    w("    START_DST[dst]()")
    w("    if found:")
    w("        cur_upd[src]()")
    w("        return")
    w("    while True:")
    w("        q0 = q1")
    w("        q1 = []")
    w("        for fn in q0:")
    w("            fn()")
    w("            if found:")
    w("                cur_upd[src]()")
    w("                return")
    w("")

    w("def solve_zt_astar(cost):")
    w("    global pos")
    w("    global goal")
    w("    global reloc")
    w("    global next_reloc")
    w("    global found")
    w("    global target")
    w("    global q1")
    w("    global known_cnt")
    w("    global sensed_cnt")
    w("    global frontier")
    w("    global walls_dir")
    w("    global linked")
    w("    pos = 0")
    w("    known_cnt = 1")
    w("    sensed_cnt = 0")
    w("    set_scan_on_expl()")
    w("    frontier = []")
    w("    walls_dir = []")
    w("    linked = []")
    w("    for i in range(64):")
    w("        masks[i] = 0")
    w("        known[i] = False")
    w("        sensed[i] = False")
    w("        in_fr[i] = False")
    w("        SET_NS[i](-1)")
    w("        walls_dir.append([])")
    w("        linked.append([False, False, False, False])")
    w("        ui = UPD_U[i][0]")
    w("        cur_upd[i] = ui")
    w("        ui()")
    w("    known[0] = True")
    w("    reloc = 0")
    w("    next_reloc = SCAN_GAP")
    w("    sense_cell(0)")
    w("    substance = Items.Weird_Substance")
    w("    scan_ctr = 0")
    w("    # Phase 1: exploration until all 64 cells sensed")
    w("    while reloc <= REUSE_LIMIT:")
    w("        if sensed_cnt == 64:")
    w("            break")
    w("        next_reloc = reloc + SCAN_GAP")
    w("        gx, gy = measure()")
    w("        goal = gy * 8 + gx")
    w("        while pos != goal:")
    w("            if not sensed[pos]:")
    w("                sense_cell(pos)")
    w("            if known[goal]:")
    w("                if reloc < EP_UNTIL:")
    w("                    if reloc >= next_scan[pos]:")
    w("                        SET_NS[pos](next_reloc)")
    w("                        for dr in walls_dir[pos]:")
    w("                            if can_move(dr):")
    w("                                open_found(pos, dr)")
    w("                                break")
    w("                run_astar(pos, goal)")
    w("                WALK_FROM[pos]()")
    w("            else:")
    w("                nf = []")
    w("                for f in frontier:")
    w("                    if not sensed[f]:")
    w("                        nf.append(f)")
    w("                frontier = nf")
    w("                reset_v()")
    w("                for f in frontier:")
    w("                    ARM_FR[f]()")
    w("                q1 = []")
    w("                found = False")
    w("                target = -1")
    w("                BIND_XY[goal]()")
    w("                START_DST[pos]()")
    w("                while not found:")
    w("                    q0 = q1")
    w("                    q1 = []")
    w("                    for fn in q0:")
    w("                        fn()")
    w("                        if found:")
    w("                            break")
    w("                for f in frontier:")
    w("                    cur_upd[f]()")
    w("                path = []")
    w("                cur = target")
    w("                while cur != pos:")
    w("                    par, dr = REV_STEP[GET_P[cur]()]")
    w("                    path.append((cur, dr))")
    w("                    cur = par")
    w("                i = len(path) - 1")
    w("                while i >= 0:")
    w("                    nv, dr = path[i]")
    w("                    move(dr)")
    w("                    pos = nv")
    w("                    if not sensed[pos]:")
    w("                        sense_cell(pos)")
    w("                        if known[goal]:")
    w("                            break")
    w("                    i -= 1")
    w("        if not sensed[pos]:")
    w("            sense_cell(pos)")
    w("        if reloc < REUSE_LIMIT:")
    w("            use_item(substance, cost)")
    w("        else:")
    w("            harvest()")
    w("        reloc += 1")
    w("    # Phase 2: all 64 sensed, periodic scanning (reloc < MOD2_UNTIL)")
    if scan_mod == 1:
        w("    set_scan_on_post()")
    w("    while reloc < MOD2_UNTIL:")
    w("        next_reloc = reloc + SCAN_GAP")
    w("        gx, gy = measure()")
    w("        goal = gy * 8 + gx")
    w("        if pos != goal:")
    w("            if reloc >= next_scan[pos]:")
    w("                scan_pos_post(pos)")
    if scan_mod == 2:
        w("            if scan_ctr:")
        w("                set_scan_off()")
        w("                scan_ctr = 0")
        w("            else:")
        w("                set_scan_on_post()")
        w("                scan_ctr = 1")
    w("            while pos != goal:")
    w("                run_astar(pos, goal)")
    w("                WALK_FROM[pos]()")
    w("        use_item(substance, cost)")
    w("        reloc += 1")
    w("    # Phase 3: reloc >= MOD2_UNTIL, scan_step OFF (0t!)")
    w("    set_scan_off()")
    w("    while reloc < EP_UNTIL:")
    w("        next_reloc = reloc + SCAN_GAP")
    w("        gx, gy = measure()")
    w("        goal = gy * 8 + gx")
    w("        if pos != goal:")
    w("            if reloc >= next_scan[pos]:")
    w("                scan_pos_post(pos)")
    w("            run_astar(pos, goal)")
    w("            WALK_FROM[pos]()")
    w("        use_item(substance, cost)")
    w("        reloc += 1")
    w("    # Phase 4: reloc >= EP_UNTIL, ZERO scanning at all!")
    w("    while reloc < REUSE_LIMIT:")
    w("        gx, gy = measure()")
    w("        goal = gy * 8 + gx")
    w("        if pos != goal:")
    w("            run_astar(pos, goal)")
    w("            WALK_FROM[pos]()")
    w("        use_item(substance, cost)")
    w("        reloc += 1")
    w("    if reloc == REUSE_LIMIT:")
    w("        gx, gy = measure()")
    w("        goal = gy * 8 + gx")
    w("        if pos != goal:")
    w("            run_astar(pos, goal)")
    w("            WALK_FROM[pos]()")
    w("        harvest()")
    w("")
    w('if __name__ == "__main__":')
    w("    lb_maze_single()")

    src = "\n".join(lines) + "\n"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(src)
    tree = ast.parse(src, filename=out_path)
    n_nodes = sum(1 for _ in ast.walk(tree))
    print(f"Generated {out_path}: {len(lines)} lines, {n_nodes} CPython AST nodes")
    return out_path


if __name__ == "__main__":
    base = r"D:\project\tfwr\TFWR_Simulator\.codex\tests\lb_maze_single_10pct"
    build_r3(os.path.join(base, "cand_r3a.py"), scan_gap=5, scan_mod=2, mod2_until=255, ep_until=260,
             desc="R3a: R2a + inlined 2-arg ns scan_step + open_edge_post (gap=5, mod=2, mod2=255, ep=260)")
    build_r3(os.path.join(base, "cand_r3b.py"), scan_gap=3, scan_mod=1, mod2_until=275, ep_until=280,
             desc="R3b: R3a + denser always-on scanning (gap=3, mod=1, mod2=275, ep=280)")
    build_r3(os.path.join(base, "cand_r3c.py"), scan_gap=4, scan_mod=2, mod2_until=270, ep_until=275,
             desc="R3c: R3a + tighter mod=2 scanning (gap=4, mod=2, mod2=270, ep=275)")
    build_r3(os.path.join(base, "cand_r3d.py"), scan_gap=4, scan_mod=1, mod2_until=270, ep_until=275,
             desc="R3d: R3a + always-on scanning (gap=4, mod=1, mod2=270, ep=275)")
