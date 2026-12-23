import math
import os
import sys

SIZE = 8
N_CELLS = 64

CX = [i % 8 for i in range(64)]
CY = [i // 8 for i in range(64)]
CORNER_DIST = [min(i % 8, 7 - i % 8) + min(i // 8, 7 - i // 8) for i in range(64)]
CW = [-math.atan2(CY[i] - 3.5, CX[i] - 3.5) for i in range(64)]

NEAR = [[] for _ in range(64)]
ORTHO = [[] for _ in range(64)]
DIAG = [[] for _ in range(64)]
WRAP_ORTHO = [[] for _ in range(64)]
JUMP2 = [[] for _ in range(64)]

SUB_K34 = [[] for _ in range(64)]
SUB_K2 = [[] for _ in range(64)]

DIRS = [
    (0, -1, "South"),
    (-1, 0, "West"),
    (1, 0, "East"),
    (0, 1, "North"),
]

JUMP2_DIRS = [
    (-1, -1, "West", "South"),
    (1, -1, "East", "South"),
    (-1, 1, "West", "North"),
    (1, 1, "East", "North"),
    (0, -2, "South", "South"),
    (-2, 0, "West", "West"),
    (2, 0, "East", "East"),
    (0, 2, "North", "North"),
]

for i in range(64):
    x, y = i % 8, i // 8
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            nx, ny = x + dx, y + dy
            if 0 <= nx < 8 and 0 <= ny < 8:
                NEAR[i].append(nx + ny * 8)

    non_wrap = []
    wrap = []
    for dx, dy, dname in DIRS:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 8 and 0 <= ny < 8:
            non_wrap.append((nx + ny * 8, dname))
        else:
            wx, wy = (x + dx) % 8, (y + dy) % 8
            wrap.append((wx + wy * 8, dname))
    non_wrap.sort(key=lambda t: (CORNER_DIST[t[0]], CW[t[0]], t[0]))
    ORTHO[i] = non_wrap
    ortho_set = {nb for nb, _ in non_wrap}
    DIAG[i] = [nb for nb in NEAR[i] if nb not in ortho_set]
    WRAP_ORTHO[i] = wrap

    j2 = []
    for ji, (dx, dy, d1, d2) in enumerate(JUMP2_DIRS):
        nx, ny = (x + dx) % 8, (y + dy) % 8
        is_diag = 0 if (d1 != d2) else 1
        j2.append((nx + ny * 8, ji, is_diag))
    j2.sort(key=lambda t: (t[2], CORNER_DIST[t[0]], CW[t[0]], t[0]))
    JUMP2[i] = [(nb, ji) for nb, ji, _ in j2]

for a in range(64):
    na = set(NEAR[a])
    for b in range(a + 1, 64):
        if abs(CX[a] - CX[b]) <= 2 and abs(CY[a] - CY[b]) <= 2:
            common = sorted(na & set(NEAR[b]))
            k = len(common)
            if k >= 3:
                SUB_K34[a].append((b, tuple(common)))
            elif k == 2:
                SUB_K2[a].append((b, common[0], common[1]))


def ortho_av_expr(cell, exclude=-1):
    terms = [f"av{nb}" for nb, _ in ORTHO[cell] if nb != exclude]
    if not terms:
        return "0"
    return " + ".join(terms)


def emit_globals(lines, names, indent="    "):
    seen = set()
    for n in names:
        if n not in seen:
            seen.add(n)
            lines.append(f"{indent}global {n}")


def generate_source(
    start_mode="box16",
    unex_pen=10,
    unex_p_pen=0.025,
    soot_bias=140,
    enable_soot_guess=True,
    enable_tail_soot=True,
    enable_fast_tail9=True,
    kill_pend=True,
    csp_nf_max=11,
    csp_budget=96,
    soot_min_us=8,
    self_disable_ms=False,
    j2_deg=False,
    enable_open9_ring=True,
):
    lines = []
    lines.append("from __builtins__ import *")
    lines.append("# 完整轮时间：2:28.168（2026-12-23 v11 Rust 自适应随机 49 轮均值；C# 4/4 胜 -2.098s；待实机）。")
    lines.append("")

    lines.append("def lb_dynamite_single():")
    g_main = [
        "depth",
        "rem_m",
        "rm_val",
        "rem_safe",
        "all_safe",
        "board_done",
        "cur",
        "active",
        "R8",
        "STEP_FNS",
        "MS_FNS",
        "MM_FNS",
        "CLR_FNS",
        "SUB_FNS",
        "GU_FNS",
        "EX_FNS",
        "CLUE_FNS",
        "RS_FNS",
        "ST_FNS",
        "AV_FNS",
        "NEAR_TAB",
    ]
    if enable_open9_ring and start_mode == "box16" and enable_fast_tail9:
        g_main.append("OP_FNS")
    if not kill_pend:
        g_main.extend(["pend", "PEND_FNS"])
    emit_globals(lines, g_main)

    lines.append("    dec55 = [None]")
    lines.append("    for _ in range(55):")
    lines.append("        dec55.append((dec55[-1], 0))")
    lines.append("    dec8 = [None]")
    lines.append("    for k in range(8):")
    lines.append("        dec8.append((dec8[-1], k))")
    lines.append("    R8 = dec8[8]")
    lines.append("    dec9 = [None]")
    lines.append("    for k in range(9):")
    lines.append("        dec9.append((dec9[-1], k))")
    lines.append("    R9 = dec9[9]")

    lines.append("    d8 = (")
    for a in range(8):
        row = tuple(min((a - b) % 8, (b - a) % 8) for b in range(8))
        lines.append(f"        {row},")
    lines.append("    )")
    lines.append("    cx_tab = (")
    for r in range(8):
        lines.append("        " + ", ".join(str(c) for c in range(8)) + ",")
    lines.append("    )")
    lines.append("    cy_tab = (")
    for r in range(8):
        lines.append("        " + ", ".join(str(r) for _ in range(8)) + ",")
    lines.append("    )")
    lines.append("    NEAR_TAB = (")
    for r in range(8):
        chunk = ", ".join(str(tuple(NEAR[r * 8 + c])) for c in range(8))
        lines.append(f"        {chunk},")
    lines.append("    )")

    lines.append("    p_fns = (")
    for dx in range(8):
        row_items = ", ".join(f"fm_{dx}_{dy}" for dy in range(8))
        lines.append(f"        ({row_items}),")
    lines.append("    )")

    dive_lo = tuple(1 if dz <= 21 else 0 for dz in range(48))
    dive_mid = tuple(1 if (dz <= 6 or dz == 9 or 13 <= dz <= 21) else 0 for dz in range(48))
    dive_hi = tuple(1 if dz <= 5 else 0 for dz in range(48))
    lines.append(f"    dive_lo = {dive_lo}")
    lines.append(f"    dive_mid = {dive_mid}")
    lines.append(f"    dive_hi = {dive_hi}")
    lines.append("    tail9_dirs = (East, North, West, West, South, South, East, East)")

    lines.append("    STEP_FNS = (" + ", ".join(f"step_{i}" for i in range(64)) + ")")
    if not kill_pend:
        lines.append("    PEND_FNS = (" + ", ".join(f"pend_{i}" for i in range(64)) + ")")
    lines.append("    MS_FNS = (" + ", ".join(f"ms_{i}" for i in range(64)) + ")")
    lines.append("    MM_FNS = (" + ", ".join(f"mm_{i}" for i in range(64)) + ")")
    lines.append("    CLR_FNS = (" + ", ".join(f"clr_{i}" for i in range(64)) + ")")
    lines.append("    SUB_FNS = (" + ", ".join(f"sub_{i}" for i in range(64)) + ")")
    lines.append("    GU_FNS = (" + ", ".join(f"gu_{i}" for i in range(64)) + ")")
    lines.append("    EX_FNS = (" + ", ".join(f"set_ex_{i}" for i in range(64)) + ")")
    lines.append("    CLUE_FNS = (" + ", ".join(f"set_clue_{i}" for i in range(64)) + ")")
    lines.append("    RS_FNS = (" + ", ".join(f"get_rs_{i}" for i in range(64)) + ")")
    lines.append("    ST_FNS = (" + ", ".join(f"get_st_{i}" for i in range(64)) + ")")
    lines.append("    AV_FNS = (" + ", ".join(f"get_av_{i}" for i in range(64)) + ")")
    use_open9 = enable_open9_ring and start_mode == "box16" and enable_fast_tail9
    if use_open9:
        op_items = []
        for i in range(64):
            if 1 <= CX[i] <= 6 and 1 <= CY[i] <= 6:
                op_items.append(f"op_{i}")
            else:
                op_items.append("0")
        lines.append("    OP_FNS = (" + ", ".join(op_items) + ")")

    lines.append("    ex_a = []")
    lines.append("    f_p = []")
    lines.append("    mark = []")
    lines.append("    for _ in range(64):")
    lines.append("        ex_a.append(0)")
    lines.append("        f_p.append(0.0)")
    lines.append("        mark.append(0)")
    lines.append("    tag = 0")
    lines.append("")

    lines.append("    prev_z = 0")
    lines.append("    has_board = False")
    lines.append("")
    lines.append("    for cycle in range(512):")
    lines.append("        dyn = num_items(Items.Dynamite)")
    lines.append("        if dyn >= 100000:")
    lines.append("            return")
    lines.append("        found = False")
    lines.append("        if not has_board or dyn < 20:")
    lines.append("            clear()")
    lines.append("            move(East)")
    lines.append("            move(North)")
    lines.append("            cur_x = 1")
    lines.append("            cur_y = 1")
    lines.append("            for _ in range(20):")
    lines.append("                if get_ground_type() == Grounds.Dynamite:")
    lines.append("                    found = True")
    lines.append("                    break")
    lines.append("                if not dig():")
    lines.append("                    break")
    lines.append("        else:")
    lines.append("            cur_x = cx_tab[cur]")
    lines.append("            cur_y = cy_tab[cur]")
    if start_mode == "box16":
        lines.append("            if not cur_x:")
        lines.append("                move(East)")
        lines.append("                cur_x = 1")
        lines.append("            elif cur_x == 7:")
        lines.append("                move(West)")
        lines.append("                cur_x = 6")
        lines.append("            if not cur_y:")
        lines.append("                move(North)")
        lines.append("                cur_y = 1")
        lines.append("            elif cur_y == 7:")
        lines.append("                move(South)")
        lines.append("                cur_y = 6")
    elif start_mode == "no_corner":
        lines.append("            if not cur_x or cur_x == 7:")
        lines.append("                if not cur_y:")
        lines.append("                    move(North)")
        lines.append("                    cur_y = 1")
        lines.append("                elif cur_y == 7:")
        lines.append("                    move(South)")
        lines.append("                    cur_y = 6")
    lines.append("            ref_z = prev_z")
    lines.append("            rk = (-ref_z) % 16")
    lines.append("            if rk <= 3:")
    lines.append("                d_row = dive_lo")
    lines.append("            elif rk == 4:")
    lines.append("                d_row = dive_mid")
    lines.append("            else:")
    lines.append("                d_row = dive_hi")
    lines.append("            cz = get_pos_z()")
    lines.append("            for _ in range(44):")
    lines.append("                if get_ground_type() == Grounds.Dynamite:")
    lines.append("                    found = True")
    lines.append("                    break")
    lines.append("                if d_row[ref_z - cz]:")
    lines.append("                    use_item(Items.Dynamite)")
    lines.append("                    dyn -= 1")
    lines.append("                    nz = get_pos_z()")
    lines.append("                    if cz - nz >= 5:")
    lines.append("                        ref_z = nz + 5")
    lines.append("                        rk = (-ref_z) % 16")
    lines.append("                        if rk <= 3:")
    lines.append("                            d_row = dive_lo")
    lines.append("                        elif rk == 4:")
    lines.append("                            d_row = dive_mid")
    lines.append("                        else:")
    lines.append("                            d_row = dive_hi")
    lines.append("                    cz = nz")
    lines.append("                    continue")
    lines.append("                if not dig():")
    lines.append("                    break")
    lines.append("                cz -= 1")
    lines.append("            if not found:")
    lines.append("                clear()")
    lines.append("                move(East)")
    lines.append("                move(North)")
    lines.append("                cur_x = 1")
    lines.append("                cur_y = 1")
    lines.append("                for _ in range(20):")
    lines.append("                    if get_ground_type() == Grounds.Dynamite:")
    lines.append("                        found = True")
    lines.append("                        break")
    lines.append("                    if not dig():")
    lines.append("                        break")
    lines.append("        if not found:")
    lines.append("            return")
    lines.append("")

    lines.append("        if dyn >= 97500:")
    lines.append("            need = 100000 - num_items(Items.Dynamite)")
    lines.append("            if need <= 0:")
    lines.append("                return")
    if enable_fast_tail9:
        lines.append("            if need <= 16:")
        lines.append("                dig()")
        lines.append("                return")
        lines.append("            if need <= 144:")
        lines.append("                if cur_x:")
        lines.append("                    if cur_x < 7:")
        lines.append("                        if cur_y:")
        lines.append("                            if cur_y < 7:")
        lines.append("                                dig()")
        lines.append("                                rem_t = (need - 1) // 16")
        lines.append("                                for ti in range(rem_t):")
        lines.append("                                    move(tail9_dirs[ti])")
        lines.append("                                    dig()")
        lines.append("                                return")
    lines.append("        else:")
    lines.append("            need = 100000 - dyn")
    lines.append("        rem_safe = dec55[55]")
    lines.append("        if need <= 880:")
    lines.append("            rem_safe = dec55[(need + 15) // 16]")
    lines.append("        is_tail = need <= 2176")
    lines.append("")

    lines.append("        start_cell = cur_x + cur_y * 8")
    lines.append("        depth = get_pos_z()")
    lines.append("        prev_z = depth")
    lines.append("        has_board = True")
    lines.append("        reset_board()")
    lines.append("        rem_m = R9")
    lines.append("        rm_val = 9")
    lines.append("        all_safe = 0")
    lines.append("        board_done = 0")
    if not kill_pend:
        lines.append("        pend = []")
    lines.append("        active = []")
    if use_open9:
        lines.append("        OP_FNS[start_cell]()")
    else:
        lines.append("        EX_FNS[start_cell]()")
        lines.append("        MS_FNS[start_cell]()")
        lines.append("        cur = start_cell")
        lines.append("        STEP_FNS[start_cell]()")
    lines.append("")

    lines.append("        for _ in range(256):")
    lines.append("            if board_done:")
    lines.append("                break")
    if enable_tail_soot:
        lines.append("            if is_tail:")
        lines.append("                if rm_val <= 6:")
        lines.append("                    rem_n = 100000 - num_items(Items.Dynamite)")
        lines.append("                    if rem_n <= 0:")
        lines.append("                        return")
        lines.append("                    if rem_n <= 1296:")
        lines.append("                        us = count_surr_av()")
        lines.append("                        if 16 * us * us >= rem_n:")
        lines.append("                            dig()")
        lines.append("                            return")
    lines.append("")

    lines.append("            cx = cx_tab[cur]")
    lines.append("            cy = cy_tab[cur]")
    lines.append("            dxr = d8[cx]")
    lines.append("            dyr = d8[cy]")
    lines.append("            nxt, bs = pick_best_safe(dxr, dyr)")
    lines.append("            if nxt >= 0:")
    lines.append("                p_fns[cx_tab[nxt] - cx][cy_tab[nxt] - cy]()")
    lines.append("                if bs >= 10:")
    lines.append("                    dig_to_depth()")
    lines.append("                    EX_FNS[nxt]()")
    lines.append("                cur = nxt")
    lines.append("                STEP_FNS[nxt]()")
    lines.append("                continue")
    lines.append("")

    lines.append("            if active:")
    lines.append("                if run_sub():")
    if not kill_pend:
        lines.append("                    drain_pend()")
    lines.append("                    continue")
    lines.append("            na = len(active)")
    lines.append("")

    lines.append("            unks = snap_unk_ex(ex_a)")
    lines.append("            unk_n = len(unks)")
    lines.append("            if not unk_n:")
    lines.append("                break")
    lines.append("            act_rm = []")
    lines.append("            act_sl = []")
    lines.append("            u_lists = []")
    lines.append("            for cl in active:")
    lines.append("                r_c, s_c = RS_FNS[cl]()")
    lines.append("                act_rm.append(r_c)")
    lines.append("                act_sl.append(s_c)")
    lines.append("                u_lists.append(GU_FNS[cl]())")
    lines.append("")

    lines.append("            guess = -1")
    lines.append("            guess_p = 1.0")
    lines.append("            facts = []")
    lines.append("            if na:")
    lines.append("                if rm_val <= 2:")
    lines.append("                    if na <= 24:")
    lines.append(f"                        guess, facts, guess_p = solve_few_mines(unks, act_rm, u_lists, rm_val, cur, cx_tab, cy_tab, d8, ex_a, {unex_p_pen})")
    lines.append("            if not facts:")
    lines.append("                if guess < 0:")
    lines.append("                    tag += 1")
    lines.append("                    tf = tag")
    lines.append("                    f_vars = []")
    lines.append("                    max_r = 0")
    lines.append("                    for ia in range(na):")
    lines.append("                        ra = act_rm[ia]")
    lines.append("                        if ra > max_r:")
    lines.append("                            max_r = ra")
    lines.append("                        ratio = ra / (ra + act_sl[ia])")
    lines.append("                        for nb in u_lists[ia]:")
    lines.append("                            if mark[nb] != tf:")
    lines.append("                                mark[nb] = tf")
    lines.append("                                f_vars.append(nb)")
    lines.append("                                f_p[nb] = ratio")
    lines.append("                            elif ratio > f_p[nb]:")
    lines.append("                                f_p[nb] = ratio")
    lines.append("                    nf_v = len(f_vars)")
    lines.append("                    outside = unk_n - nf_v")
    lines.append("                    if na:")
    lines.append(f"                        if nf_v <= {csp_nf_max}:")
    lines.append(f"                            if not outside or unk_n <= {csp_nf_max + 2}:")
    lines.append(f"                                guess, facts, guess_p = endgame_csp(f_vars, outside, unks, mark, tf, act_rm, u_lists, rm_val, cur, cx_tab, cy_tab, d8, ex_a, {unex_p_pen}, {csp_budget})")
    lines.append("                    if not facts:")
    lines.append("                        if guess < 0:")
    lines.append("                            best_p_lo = 1.999")
    lines.append("                            best_p_hi = 2.001")
    lines.append("                            best_d = 999")
    lines.append("                            for c in f_vars:")
    lines.append("                                e_c = ex_a[c]")
    lines.append("                                rp = f_p[c]")
    lines.append("                                p = rp")
    lines.append("                                if not e_c:")
    lines.append(f"                                    p += {unex_p_pen}")
    lines.append("                                if p <= best_p_hi:")
    lines.append("                                    d = dxr[cx_tab[c]] + dyr[cy_tab[c]]")
    lines.append("                                    if not e_c:")
    lines.append("                                        d += 4")
    lines.append("                                    if p < best_p_lo:")
    lines.append("                                        best_p_lo = p - 0.001")
    lines.append("                                        best_p_hi = p + 0.001")
    lines.append("                                        best_d = d")
    lines.append("                                        guess = c")
    lines.append("                                        guess_p = rp")
    lines.append("                                    elif d < best_d:")
    lines.append("                                        best_p_lo = p - 0.001")
    lines.append("                                        best_p_hi = p + 0.001")
    lines.append("                                        best_d = d")
    lines.append("                                        guess = c")
    lines.append("                                        guess_p = rp")
    lines.append("                            if outside > 0:")
    lines.append("                                est_m = rm_val - max_r")
    lines.append("                                if est_m < 0:")
    lines.append("                                    est_m = 0")
    lines.append("                                g_p = est_m / outside")
    lines.append("                                if g_p <= best_p_hi:")
    lines.append("                                    for c in unks:")
    lines.append("                                        if mark[c] != tf:")
    lines.append("                                            e_c = ex_a[c]")
    lines.append("                                            p = g_p")
    lines.append("                                            if not e_c:")
    lines.append(f"                                                p += {unex_p_pen}")
    lines.append("                                            if p <= best_p_hi:")
    lines.append("                                                d = dxr[cx_tab[c]] + dyr[cy_tab[c]]")
    lines.append("                                                if not e_c:")
    lines.append("                                                    d += 4")
    lines.append("                                                if p < best_p_lo:")
    lines.append("                                                    best_p_lo = p - 0.001")
    lines.append("                                                    best_p_hi = p + 0.001")
    lines.append("                                                    best_d = d")
    lines.append("                                                    guess = c")
    lines.append("                                                    guess_p = g_p")
    lines.append("                                                elif d < best_d:")
    lines.append("                                                    best_p_lo = p - 0.001")
    lines.append("                                                    best_p_hi = p + 0.001")
    lines.append("                                                    best_d = d")
    lines.append("                                                    guess = c")
    lines.append("                                                    guess_p = g_p")
    lines.append("")
    lines.append("            if facts:")
    lines.append("                for c, cv in facts:")
    lines.append("                    if all_safe:")
    lines.append("                        break")
    lines.append("                    if ST_FNS[c]() > 0:")
    lines.append("                        if cv == 1:")
    lines.append("                            MS_FNS[c]()")
    lines.append("                        else:")
    lines.append("                            MM_FNS[c]()")
    if not kill_pend:
        lines.append("                drain_pend()")
    lines.append("                continue")
    lines.append("")
    lines.append("            if guess < 0:")
    lines.append("                dig()")
    lines.append("                break")
    lines.append("")

    if enable_soot_guess:
        lines.append("            if rm_val <= 2:")
        lines.append("                if guess_p >= 0.48:")
        lines.append("                    us = count_surr_st()")
        lines.append(f"                    if us >= {soot_min_us}:")
        lines.append("                        dig()")
        lines.append("                        break")
        lines.append("")

    lines.append("            p_fns[cx_tab[guess] - cx][cy_tab[guess] - cy]()")
    lines.append("            cur = guess")
    lines.append("            if not ex_a[guess]:")
    lines.append("                dig_to_depth()")
    lines.append("                EX_FNS[guess]()")
    lines.append("            dig()")
    lines.append("            number = measure()")
    lines.append("            if number == None:")
    lines.append("                number = retry_dig()")
    lines.append("                if number == None:")
    lines.append("                    if get_entity_type() == Entities.Dynamite:")
    lines.append("                        for _ in range(300):")
    lines.append("                            if get_entity_type() != Entities.Dynamite:")
    lines.append("                                break")
    lines.append("                    break")
    lines.append("            rem_safe, _ = rem_safe")
    lines.append("            if not rem_safe:")
    lines.append("                break")
    lines.append("            MS_FNS[guess]()")
    lines.append("            CLR_FNS[guess]()")
    if not kill_pend:
        lines.append("            drain_pend()")
    lines.append("            if not all_safe:")
    lines.append("                recover_open(guess, number)")
    lines.append("")

    # Globals
    lines.append("depth = 0")
    lines.append("rem_m = None")
    lines.append("rm_val = 9")
    lines.append("rem_safe = None")
    lines.append("all_safe = 0")
    lines.append("board_done = 0")
    lines.append("cur = 0")
    lines.append("R8 = None")
    if not kill_pend:
        lines.append("pend = []")
    lines.append("active = []")
    lines.append("STEP_FNS = ()")
    if not kill_pend:
        lines.append("PEND_FNS = ()")
    lines.append("MS_FNS = ()")
    lines.append("MM_FNS = ()")
    lines.append("CLR_FNS = ()")
    lines.append("SUB_FNS = ()")
    lines.append("GU_FNS = ()")
    lines.append("EX_FNS = ()")
    lines.append("CLUE_FNS = ()")
    lines.append("RS_FNS = ()")
    lines.append("ST_FNS = ()")
    lines.append("AV_FNS = ()")
    lines.append("NEAR_TAB = ()")
    if use_open9:
        lines.append("OP_FNS = ()")
    for prefix, init_val in (("st", 1), ("un", 1), ("sf", 0), ("ex", 0), ("rm", 0), ("sl", 0), ("av", 1), ("w", 0)):
        for i in range(64):
            lines.append(f"{prefix}{i} = {init_val}")
    for r in range(8):
        lines.append(f"ra{r} = None")
        lines.append(f"rs{r} = None")
        lines.append(f"ia{r} = 8")
        lines.append(f"is{r} = 8")
    lines.append("")

    lines.append("def finish(c):")
    emit_globals(lines, ["cur", "board_done"])
    lines.append("    cur = c")
    lines.append("    board_done = 1")
    lines.append("")

    lines.append("def stop(c):")
    emit_globals(lines, ["cur"])
    lines.append("    cur = c")
    lines.append("")

    lines.append("def count_surr_st():")
    lines.append("    us = 0")
    lines.append("    for mc in range(64):")
    lines.append("        if ST_FNS[mc]() < 0:")
    lines.append("            ok = 1")
    lines.append("            for nb in NEAR_TAB[mc]:")
    lines.append("                if ST_FNS[nb]() > 0:")
    lines.append("                    ok = 0")
    lines.append("                    break")
    lines.append("            us += ok")
    lines.append("    return us")
    lines.append("")

    lines.append("def count_surr_av():")
    lines.append("    us = 0")
    lines.append("    for mc in range(64):")
    lines.append("        if ST_FNS[mc]() < 0:")
    lines.append("            ok = 1")
    lines.append("            for nb in NEAR_TAB[mc]:")
    lines.append("                if AV_FNS[nb]():")
    lines.append("                    ok = 0")
    lines.append("                    break")
    lines.append("            us += ok")
    lines.append("    return us")
    lines.append("")

    for ji, (_, _, d1, d2) in enumerate(JUMP2_DIRS):
        lines.append(f"def j2_{ji}():")
        lines.append(f"    move({d1})")
        lines.append(f"    move({d2})")
    lines.append("")

    for dx in range(8):
        for dy in range(8):
            seq = []
            if dx <= 4:
                seq.extend(["East"] * dx)
            else:
                seq.extend(["West"] * (8 - dx))
            if dy <= 4:
                seq.extend(["North"] * dy)
            else:
                seq.extend(["South"] * (8 - dy))
            lines.append(f"def fm_{dx}_{dy}():")
            if not seq:
                lines.append("    return")
            else:
                for dname in seq:
                    lines.append(f"    move({dname})")
    lines.append("")

    lines.append("def dig_to_depth():")
    lines.append("    while get_pos_z() > depth:")
    lines.append("        dig()")
    lines.append("")

    lines.append("def retry_dig():")
    lines.append("    if get_pos_z() >= depth:")
    lines.append("        while get_pos_z() > depth:")
    lines.append("            dig()")
    lines.append("        dig()")
    lines.append("        return measure()")
    lines.append("    return None")
    lines.append("")

    lines.append("def on_all_safe():")
    if kill_pend:
        emit_globals(lines, ["all_safe"])
        lines.append("    all_safe = 1")
        lines.append("    mark_all_unk_safe()")
    else:
        emit_globals(lines, ["all_safe", "pend"])
        lines.append("    all_safe = 1")
        lines.append("    pend = []")
        lines.append("    mark_all_unk_safe()")
    lines.append("")

    lines.append("def run_sub():")
    lines.append("    idx = len(active) - 1")
    lines.append("    while idx >= 0:")
    lines.append("        res = SUB_FNS[active[idx]]()")
    lines.append("        if res:")
    lines.append("            if res > 0:")
    lines.append("                return 1")
    lines.append("            last = active.pop()")
    lines.append("            if idx < len(active):")
    lines.append("                active[idx] = last")
    lines.append("        idx -= 1")
    lines.append("    return 0")
    lines.append("")

    lines.append("def reset_board():")
    all_cell_globals = []
    for prefix in ("st", "un", "sf", "ex", "rm", "sl", "av", "w"):
        for i in range(64):
            all_cell_globals.append(f"{prefix}{i}")
    for r in range(8):
        all_cell_globals.extend((f"ra{r}", f"rs{r}", f"ia{r}", f"is{r}"))
    if self_disable_ms:
        all_cell_globals.extend([f"ms_{i}" for i in range(64)] + ["MS_FNS"])
    emit_globals(lines, all_cell_globals)
    for prefix, init_val in (("st", 1), ("un", 1), ("sf", 0), ("ex", 0), ("rm", 0), ("sl", 0), ("av", 1), ("w", 0)):
        for i in range(64):
            lines.append(f"    {prefix}{i} = {init_val}")
    for r in range(8):
        lines.append(f"    ra{r} = R8")
        lines.append(f"    rs{r} = R8")
        lines.append(f"    ia{r} = 8")
        lines.append(f"    is{r} = 8")
    if self_disable_ms:
        for i in range(64):
            nbs = NEAR[i]
            r = CY[i]
            lines.append(f"    def ms_{i}():")
            g_ms = [f"ms_{i}", f"st{i}", f"un{i}", f"sf{i}", f"ra{r}", f"ia{r}"] + [f"sl{nb}" for nb in nbs]
            if kill_pend:
                g_ms += [f"rm{nb}" for nb in nbs]
            emit_globals(lines, g_ms, indent="        ")
            lines.append(f"        def ms_{i}():")
            lines.append(f"            return")
            lines.append(f"        st{i} = 0")
            lines.append(f"        un{i} = 0")
            lines.append(f"        sf{i} = 1")
            lines.append(f"        ra{r}, ia{r} = ra{r}")
            lines.append(f"        if w{i}:")
            lines.append(f"            if not all_safe:")
            for nb in nbs:
                lines.append(f"                if sl{nb}:")
                lines.append(f"                    sl{nb} -= 1")
                lines.append(f"                    if not sl{nb}:")
                if kill_pend:
                    lines.append(f"                        if rm{nb}:")
                    lines.append(f"                            rm{nb} = 0")
                    lines.append(f"                            mmn_{nb}()")
                    lines.append(f"                            if all_safe:")
                    lines.append(f"                                return")
                else:
                    lines.append(f"                        pend.append({nb})")
        lines.append("    MS_FNS = (" + ", ".join(f"ms_{i}" for i in range(64)) + ")")
    lines.append("")

    if not kill_pend:
        lines.append("def drain_pend():")
        lines.append("    while pend:")
        lines.append("        PEND_FNS[pend.pop()]()")
        lines.append("")

    lines.append("def mark_all_unk_safe():")
    if self_disable_ms:
        for i in range(64):
            lines.append(f"    ms_{i}()")
    else:
        emit_globals(
            lines,
            [f"st{i}" for i in range(64)]
            + [f"un{i}" for i in range(64)]
            + [f"sf{i}" for i in range(64)]
            + [f"ra{r}" for r in range(8)]
            + [f"ia{r}" for r in range(8)],
        )
        for i in range(64):
            r = CY[i]
            lines.append(f"    if un{i}:")
            lines.append(f"        un{i} = 0")
            lines.append(f"        st{i} = 0")
            lines.append(f"        sf{i} = 1")
            lines.append(f"        ra{r}, ia{r} = ra{r}")
    lines.append("")

    lines.append("def snap_unk_ex(ex_a):")
    lines.append("    unks = []")
    for i in range(64):
        lines.append(f"    if un{i}:")
        lines.append(f"        unks.append({i})")
        lines.append(f"        ex_a[{i}] = ex{i}")
    lines.append("    return unks")
    lines.append("")

    lines.append("def pick_best_safe(dxr, dyr):")
    lines.append("    best_c = -1")
    lines.append("    best_s = 999")
    lines.append("    best_d = 9")
    for ridx, r in enumerate((0, 7, 1, 6, 2, 5, 3, 4)):
        lines.append(f"    if ia{r} != is{r}:")
        lines.append(f"        sy = dyr[{r}]")
        ind = "        " if ridx == 0 else "            "
        if ridx > 0:
            lines.append(f"        if sy <= best_s:")
        for c in (0, 7, 1, 6, 2, 5, 3, 4):
            i = r * 8 + c
            deg_expr = ortho_av_expr(i)
            lines.append(f"{ind}if sf{i}:")
            lines.append(f"{ind}    s = dxr[{c}] + sy")
            lines.append(f"{ind}    if not ex{i}:")
            lines.append(f"{ind}        s += {unex_pen}")
            lines.append(f"{ind}    if s <= best_s:")
            lines.append(f"{ind}        d = {deg_expr}")
            lines.append(f"{ind}        if s < best_s:")
            lines.append(f"{ind}            best_s = s")
            lines.append(f"{ind}            best_d = d")
            lines.append(f"{ind}            best_c = {i}")
            lines.append(f"{ind}        elif d < best_d:")
            lines.append(f"{ind}            best_d = d")
            lines.append(f"{ind}            best_c = {i}")
    lines.append("    return (best_c, best_s)")
    lines.append("")

    lines.append("def sd(ca, cb, sh, ra, sa, rb, sb):")
    lines.append("    if sh == sa + rb:")
    lines.append("        if ra > rb or sb > sa:")
    lines.append("            apply_sd(ca, cb)")
    lines.append("            return 1")
    lines.append("    if sh == sb + ra:")
    lines.append("        if rb > ra or sa > sb:")
    lines.append("            apply_sd(cb, ca)")
    lines.append("            return 1")
    lines.append("    return 0")
    lines.append("")

    lines.append("def apply_sd(mc, sc):")
    lines.append("    ua = GU_FNS[mc]()")
    lines.append("    ub = GU_FNS[sc]()")
    lines.append("    for c in ua:")
    lines.append("        if c not in ub:")
    lines.append("            if ST_FNS[c]() > 0:")
    lines.append("                MM_FNS[c]()")
    lines.append("                if all_safe:")
    lines.append("                    return")
    lines.append("    for c in ub:")
    lines.append("        if c not in ua:")
    lines.append("            if ST_FNS[c]() > 0:")
    lines.append("                MS_FNS[c]()")
    lines.append("                if all_safe:")
    lines.append("                    return")
    lines.append("")

    lines.append("def recover_open(i, num):")
    lines.append("    nbs = NEAR_TAB[i]")
    lines.append("    if not num:")
    lines.append("        for nb in nbs:")
    lines.append("            EX_FNS[nb]()")
    lines.append("            if ST_FNS[nb]() > 0:")
    lines.append("                MS_FNS[nb]()")
    if not kill_pend:
        lines.append("        drain_pend()")
    lines.append("        return")
    lines.append("    rx = i % 8")
    lines.append("    if rx:")
    lines.append("        EX_FNS[i - 1]()")
    lines.append("    if rx < 7:")
    lines.append("        EX_FNS[i + 1]()")
    lines.append("    if i >= 8:")
    lines.append("        EX_FNS[i - 8]()")
    lines.append("    if i < 56:")
    lines.append("        EX_FNS[i + 8]()")
    lines.append("    u = 0")
    lines.append("    m = 0")
    lines.append("    for nb in nbs:")
    lines.append("        v = ST_FNS[nb]()")
    lines.append("        if v > 0:")
    lines.append("            u += 1")
    lines.append("        elif v < 0:")
    lines.append("            m += 1")
    lines.append("    if u:")
    lines.append("        r = num - m")
    lines.append("        if not r:")
    lines.append("            for nb in nbs:")
    lines.append("                if ST_FNS[nb]() > 0:")
    lines.append("                    MS_FNS[nb]()")
    if not kill_pend:
        lines.append("            drain_pend()")
    lines.append("        elif r == u:")
    lines.append("            for nb in nbs:")
    lines.append("                if ST_FNS[nb]() > 0:")
    lines.append("                    MM_FNS[nb]()")
    lines.append("                    if all_safe:")
    lines.append("                        return")
    if not kill_pend:
        lines.append("            drain_pend()")
    lines.append("        else:")
    lines.append("            CLUE_FNS[i](r, u - r)")
    lines.append("            active.append(i)")
    lines.append("")

    for i in range(64):
        lines.append(f"def gu_{i}():")
        lines.append(f"    u = []")
        for nb in NEAR[i]:
            lines.append(f"    if un{nb}:")
            lines.append(f"        u.append({nb})")
        lines.append(f"    return u")
    lines.append("")

    for i in range(64):
        r = CY[i]
        lines.append(f"def clr_{i}():")
        emit_globals(lines, [f"sf{i}", f"av{i}", f"rs{r}", f"is{r}"])
        lines.append(f"    sf{i} = 0")
        lines.append(f"    av{i} = 0")
        lines.append(f"    rs{r}, is{r} = rs{r}")
    lines.append("")
    for i in range(64):
        lines.append(f"def set_ex_{i}():")
        emit_globals(lines, [f"ex{i}"])
        lines.append(f"    ex{i} = 1")
    lines.append("")
    for i in range(64):
        nbs = NEAR[i]
        lines.append(f"def set_clue_{i}(r, s):")
        emit_globals(lines, [f"rm{i}", f"sl{i}"] + [f"w{nb}" for nb in nbs])
        lines.append(f"    rm{i} = r")
        lines.append(f"    sl{i} = s")
        for nb in nbs:
            lines.append(f"    w{nb} = 1")
    lines.append("")
    for i in range(64):
        lines.append(f"def get_rs_{i}():")
        lines.append(f"    return (rm{i}, sl{i})")
    lines.append("")
    for i in range(64):
        lines.append(f"def get_st_{i}():")
        lines.append(f"    return st{i}")
    lines.append("")
    for i in range(64):
        lines.append(f"def get_av_{i}():")
        lines.append(f"    return av{i}")
    lines.append("")

    for i in range(64):
        lines.append(f"def sub_{i}():")
        lines.append(f"    if not rm{i}:")
        lines.append(f"        return -1")
        if not kill_pend:
            lines.append(f"    if not sl{i}:")
            lines.append(f"        return -1")
        for cb, comm in SUB_K34[i]:
            sh_expr = " + ".join(f"un{c}" for c in comm)
            lines.append(f"    if rm{cb}:")
            if kill_pend:
                lines.append(f"        sh = {sh_expr}")
                lines.append(f"        if sh >= 2:")
                lines.append(f"            if sd({i}, {cb}, sh, rm{i}, sl{i}, rm{cb}, sl{cb}):")
                lines.append(f"                return 1")
            else:
                lines.append(f"        if sl{cb}:")
                lines.append(f"            sh = {sh_expr}")
                lines.append(f"            if sh >= 2:")
                lines.append(f"                if sd({i}, {cb}, sh, rm{i}, sl{i}, rm{cb}, sl{cb}):")
                lines.append(f"                    return 1")
        if SUB_K2[i]:
            lines.append(f"    if rm{i} == 1 or sl{i} == 1:")
            for cb, c1, c2 in SUB_K2[i]:
                lines.append(f"        if rm{cb}:")
                if kill_pend:
                    lines.append(f"            if un{c1}:")
                    lines.append(f"                if un{c2}:")
                    lines.append(f"                    if sd({i}, {cb}, 2, rm{i}, sl{i}, rm{cb}, sl{cb}):")
                    lines.append(f"                        return 1")
                else:
                    lines.append(f"            if sl{cb}:")
                    lines.append(f"                if un{c1}:")
                    lines.append(f"                    if un{c2}:")
                    lines.append(f"                        if sd({i}, {cb}, 2, rm{i}, sl{i}, rm{cb}, sl{cb}):")
                    lines.append(f"                            return 1")
        lines.append(f"    return 0")
    lines.append("")

    for i in range(64):
        nbs = NEAR[i]
        lines.append(f"def msn_{i}():")
        for nb in nbs:
            if self_disable_ms:
                lines.append(f"    ms_{nb}()")
            else:
                lines.append(f"    if un{nb}:")
                lines.append(f"        ms_{nb}()")
    lines.append("")
    for i in range(64):
        nbs = NEAR[i]
        lines.append(f"def mmn_{i}():")
        for nb in nbs:
            lines.append(f"    if un{nb}:")
            lines.append(f"        mm_{nb}()")
    lines.append("")

    for i in range(64):
        if self_disable_ms:
            lines.append(f"def ms_{i}():")
            lines.append("    return")
            continue
        nbs = NEAR[i]
        r = CY[i]
        lines.append(f"def ms_{i}():")
        g_ms = [f"st{i}", f"un{i}", f"sf{i}", f"ra{r}", f"ia{r}"] + [f"sl{nb}" for nb in nbs]
        if kill_pend:
            g_ms += [f"rm{nb}" for nb in nbs]
        emit_globals(lines, g_ms)
        lines.append(f"    st{i} = 0")
        lines.append(f"    un{i} = 0")
        lines.append(f"    sf{i} = 1")
        lines.append(f"    ra{r}, ia{r} = ra{r}")
        lines.append(f"    if w{i}:")
        for nb in nbs:
            lines.append(f"        if sl{nb}:")
            lines.append(f"            sl{nb} -= 1")
            lines.append(f"            if not sl{nb}:")
            if kill_pend:
                lines.append(f"                if rm{nb}:")
                lines.append(f"                    rm{nb} = 0")
                lines.append(f"                    mmn_{nb}()")
                lines.append(f"                    if all_safe:")
                lines.append(f"                        return")
            else:
                lines.append(f"                pend.append({nb})")
    lines.append("")

    for i in range(64):
        nbs = NEAR[i]
        lines.append(f"def mm_{i}():")
        g_mm = [f"st{i}", f"un{i}", f"av{i}", "rem_m", "rm_val"] + [f"rm{nb}" for nb in nbs]
        if kill_pend:
            g_mm += [f"sl{nb}" for nb in nbs]
        if self_disable_ms:
            g_mm.append(f"ms_{i}")
        emit_globals(lines, g_mm)
        if self_disable_ms:
            lines.append(f"    def ms_{i}():")
            lines.append(f"        return")
        lines.append(f"    st{i} = -16")
        lines.append(f"    un{i} = 0")
        lines.append(f"    av{i} = 0")
        lines.append(f"    rem_m, rm_val = rem_m")
        lines.append(f"    if not rm_val:")
        lines.append(f"        on_all_safe()")
        lines.append(f"        return")
        lines.append(f"    if w{i}:")
        for nb in nbs:
            lines.append(f"        if rm{nb}:")
            lines.append(f"            rm{nb} -= 1")
            lines.append(f"            if not rm{nb}:")
            if kill_pend:
                lines.append(f"                if sl{nb}:")
                lines.append(f"                    sl{nb} = 0")
                lines.append(f"                    msn_{nb}()")
                lines.append(f"                    if all_safe:")
                lines.append(f"                        return")
            else:
                lines.append(f"                pend.append({nb})")
    lines.append("")

    if not kill_pend:
        for i in range(64):
            lines.append(f"def pend_{i}():")
            emit_globals(lines, [f"rm{i}", f"sl{i}"])
            lines.append(f"    if not rm{i}:")
            lines.append(f"        if sl{i}:")
            lines.append(f"            sl{i} = 0")
            lines.append(f"            msn_{i}()")
            lines.append(f"    elif not sl{i}:")
            lines.append(f"        rm{i} = 0")
            lines.append(f"        mmn_{i}()")
        lines.append("")

    if use_open9:
        CORNERS = {0, 7, 56, 63}
        for i in range(64):
            if i in CORNERS:
                continue
            nbs = NEAR[i]
            onbs = ORTHO[i]
            dnbs = DIAG[i]
            lines.append(f"def clue_{i}():")
            emit_globals(lines, [f"ex{nb}" for nb in nbs])
            for nb, _ in onbs:
                lines.append(f"    ex{nb} = 1")
            lines.append(f"    if not all_safe:")
            lines.append(f"        num = measure()")
            lines.append(f"        if num:")
            tot_expr = " + ".join(f"st{nb}" for nb in nbs)
            lines.append(f"            tot = {tot_expr}")
            lines.append(f"            u = tot % 16")
            lines.append(f"            if u:")
            lines.append(f"                r = num + tot // 16")
            lines.append(f"                if not r:")
            lines.append(f"                    msn_{i}()")
            if not kill_pend:
                lines.append(f"                    drain_pend()")
            lines.append(f"                elif r == u:")
            lines.append(f"                    mmn_{i}()")
            if not kill_pend:
                lines.append(f"                    drain_pend()")
            lines.append(f"                else:")
            lines.append(f"                    set_clue_{i}(r, u - r)")
            lines.append(f"                    active.append({i})")
            lines.append(f"        else:")
            for nb in dnbs:
                lines.append(f"            ex{nb} = 1")
            lines.append(f"            msn_{i}()")
            if not kill_pend:
                lines.append(f"            drain_pend()")
        lines.append("")

        lines.append("def dec_rem8():")
        emit_globals(lines, ["rem_safe"])
        for _ in range(8):
            lines.append("    rem_safe, _ = rem_safe")
        lines.append("")

        RING_OFFS = (
            (0, -1), (-1, -1), (-1, 0), (-1, 1),
            (0, 1), (1, 1), (1, 0), (1, -1),
        )
        DIR_MAP = {
            (0, -1): "South",
            (0, 1): "North",
            (-1, 0): "West",
            (1, 0): "East",
        }
        for s in range(64):
            if not (1 <= CX[s] <= 6 and 1 <= CY[s] <= 6):
                continue
            sx, sy = CX[s], CY[s]
            box9 = set([s] + NEAR[s])
            ortho_order = [nb for nb, _ in ORTHO[s]]
            best_key = None
            ring = None
            for start_idx in (0, 2, 4, 6):
                for step_dir in (1, -1):
                    cells = [
                        (sx + RING_OFFS[(start_idx + step_dir * k) % 8][0])
                        + (sy + RING_OFFS[(start_idx + step_dir * k) % 8][1]) * 8
                        for k in range(8)
                    ]
                    r1, r2 = cells[0], cells[1]
                    key = (ortho_order.index(r1), CORNER_DIST[r2], CW[r2], r2)
                    if best_key is None or key < best_key:
                        best_key = key
                        ring = cells
            lines.append(f"def op_{s}():")
            lines.append(f"    dig()")
            lines.append(f"    ms_{s}()")
            lines.append(f"    clr_{s}()")
            lines.append(f"    msn_{s}()")
            for c in ring[:7]:
                lines.append(f"    clr_{c}()")
            lines.append(f"    dec_rem8()")
            prev = s
            for idx_r, c in enumerate(ring):
                dname = DIR_MAP[(CX[c] - CX[prev], CY[c] - CY[prev])]
                lines.append(f"    move({dname})")
                if idx_r < 7:
                    lines.append(f"    dig()")
                    if not (set(NEAR[c]) <= box9):
                        lines.append(f"    clue_{c}()")
                else:
                    lines.append(f"    step_{c}()")
                prev = c
        lines.append("")

    for i in range(64):
        nbs = NEAR[i]
        onbs = ORTHO[i]
        dnbs = DIAG[i]
        wnbs = WRAP_ORTHO[i]
        j2nbs = JUMP2[i]
        r = CY[i]
        use_clue_fn = (use_open9 and i not in {0, 7, 56, 63})
        lines.append(f"def step_{i}():")
        g_list = [f"sf{i}", f"av{i}", f"rs{r}", f"is{r}", "rem_safe"]
        if not use_clue_fn:
            g_list.extend(f"ex{nb}" for nb in nbs)
        emit_globals(lines, g_list)

        lines.append(f"    sf{i} = 0")
        lines.append(f"    av{i} = 0")
        lines.append(f"    rs{r}, is{r} = rs{r}")
        lines.append(f"    dig()")
        lines.append(f"    rem_safe, _ = rem_safe")
        lines.append(f"    if not rem_safe:")
        lines.append(f"        finish({i})")
        lines.append(f"        return")
        if use_clue_fn:
            lines.append(f"    clue_{i}()")
        else:
            for nb, _ in onbs:
                lines.append(f"    ex{nb} = 1")
            lines.append(f"    if not all_safe:")
            lines.append(f"        num = measure()")
            lines.append(f"        if num:")
            tot_expr = " + ".join(f"st{nb}" for nb in nbs)
            lines.append(f"            tot = {tot_expr}")
            lines.append(f"            u = tot % 16")
            lines.append(f"            if u:")
            lines.append(f"                r = num + tot // 16")
            lines.append(f"                if not r:")
            lines.append(f"                    msn_{i}()")
            if not kill_pend:
                lines.append(f"                    drain_pend()")
            lines.append(f"                elif r == u:")
            lines.append(f"                    mmn_{i}()")
            if not kill_pend:
                lines.append(f"                    drain_pend()")
            lines.append(f"                else:")
            lines.append(f"                    set_clue_{i}(r, u - r)")
            lines.append(f"                    active.append({i})")
            lines.append(f"        else:")
            for nb in dnbs:
                lines.append(f"            ex{nb} = 1")
            lines.append(f"            msn_{i}()")
            if not kill_pend:
                lines.append(f"            drain_pend()")

        lines.append(f"    bd = 9")
        has_wrap = len(wnbs) > 0
        for idx, (nb, dname) in enumerate(onbs):
            av_e = ortho_av_expr(nb, i)
            is_very_last = (idx == len(onbs) - 1) and not has_wrap
            lines.append(f"    if sf{nb}:")
            if idx == 0:
                lines.append(f"        bd = {av_e}")
                lines.append(f"        if not bd:")
                lines.append(f"            move({dname})")
                lines.append(f"            step_{nb}()")
                lines.append(f"            return")
                lines.append(f"        md = {dname}")
                lines.append(f"        nf = step_{nb}")
            elif is_very_last:
                lines.append(f"        if bd == 9:")
                lines.append(f"            move({dname})")
                lines.append(f"            step_{nb}()")
                lines.append(f"            return")
                lines.append(f"        if {av_e} < bd:")
                lines.append(f"            move({dname})")
                lines.append(f"            step_{nb}()")
                lines.append(f"            return")
            else:
                lines.append(f"        d = {av_e}")
                lines.append(f"        if d < bd:")
                lines.append(f"            if not d:")
                lines.append(f"                move({dname})")
                lines.append(f"                step_{nb}()")
                lines.append(f"                return")
                lines.append(f"            bd = d")
                lines.append(f"            md = {dname}")
                lines.append(f"            nf = step_{nb}")
        for widx, (wnb, wdname) in enumerate(wnbs):
            av_e = ortho_av_expr(wnb, i)
            is_last_w = (widx == len(wnbs) - 1)
            lines.append(f"    if sf{wnb}:")
            lines.append(f"        if ex{wnb}:")
            if is_last_w:
                lines.append(f"            if bd == 9:")
                lines.append(f"                move({wdname})")
                lines.append(f"                step_{wnb}()")
                lines.append(f"                return")
                lines.append(f"            if {av_e} < bd:")
                lines.append(f"                move({wdname})")
                lines.append(f"                step_{wnb}()")
                lines.append(f"                return")
            else:
                lines.append(f"            d = {av_e}")
                lines.append(f"            if d < bd:")
                lines.append(f"                bd = d")
                lines.append(f"                md = {wdname}")
                lines.append(f"                nf = step_{wnb}")
        lines.append(f"    if bd < 9:")
        lines.append(f"        move(md)")
        lines.append(f"        nf()")
        lines.append(f"        return")

        if j2_deg:
            lines.append(f"    jbd = 9")
            for dnb, ji in j2nbs:
                av_e = ortho_av_expr(dnb)
                lines.append(f"    if sf{dnb}:")
                lines.append(f"        if ex{dnb}:")
                lines.append(f"            jd = {av_e}")
                lines.append(f"            if not jd:")
                lines.append(f"                j2_{ji}()")
                lines.append(f"                step_{dnb}()")
                lines.append(f"                return")
                lines.append(f"            if jd < jbd:")
                lines.append(f"                jbd = jd")
                lines.append(f"                jj = j2_{ji}")
                lines.append(f"                jf = step_{dnb}")
            lines.append(f"    if jbd < 9:")
            lines.append(f"        jj()")
            lines.append(f"        jf()")
            lines.append(f"        return")
        else:
            for dnb, ji in j2nbs:
                lines.append(f"    if sf{dnb}:")
                lines.append(f"        if ex{dnb}:")
                lines.append(f"            j2_{ji}()")
                lines.append(f"            step_{dnb}()")
                lines.append(f"            return")

        lines.append(f"    stop({i})")
    lines.append("")

    lines.append("""def solve_few_mines(unks, act_rm, u_lists, mines, cur, cx_tab, cy_tab, d8, ex_a, unex_p):
    signatures = {}
    for c in unks:
        signatures[c] = 0
    target = 0
    weight = 1
    for i in range(len(act_rm)):
        target += weight * act_rm[i]
        for c in u_lists[i]:
            signatures[c] += weight
        weight *= 3

    hits = {}
    total = 0
    if mines == 1:
        for c in unks:
            hit = 0
            if signatures[c] == target:
                hit = 1
            hits[c] = hit
            total += hit
    else:
        sizes = {}
        for c in unks:
            code = signatures[c]
            if code in sizes:
                sizes[code] += 1
            else:
                sizes[code] = 1
        for c in unks:
            code = signatures[c]
            match = target - code
            hit = 0
            if match in sizes:
                hit = sizes[match]
                if match == code:
                    hit -= 1
            hits[c] = hit
            total += hit
        total //= 2

    facts = []
    if not total:
        return unks[0], facts, 0.5
    dx = d8[cx_tab[cur]]
    dy = d8[cy_tab[cur]]
    best = -1
    best_p_lo = 1.999
    best_p_hi = 2.001
    best_rp = 1.0
    nearest = 20
    for c in unks:
        hit = hits[c]
        if not hit:
            facts.append((c, 1))
        elif hit == total:
            facts.append((c, -1))
        else:
            e_c = ex_a[c]
            rp = hit / total
            p = rp
            if not e_c:
                p += unex_p
            if p <= best_p_hi:
                distance = dx[cx_tab[c]] + dy[cy_tab[c]]
                if not e_c:
                    distance += 4
                if p < best_p_lo or distance < nearest:
                    best_p_lo = p - 0.001
                    best_p_hi = p + 0.001
                    best_rp = rp
                    nearest = distance
                    best = c
    return best, facts, best_rp


def endgame_csp(f_vars, outside, unks, mark, tf, act_rm, u_lists, rem_mines, cur, cx_tab, cy_tab, d8, ex_a, unex_p, max_b):
    n_vars = len(f_vars)
    deg = {}
    for v in f_vars:
        deg[v] = 0
    for ua in u_lists:
        for v in ua:
            deg[v] += 1
    ord_vars = []
    for v in f_vars:
        ord_vars.append(v)
    for i in range(1, n_vars):
        kv = ord_vars[i]
        kd = deg[kv]
        j = i - 1
        while j >= 0:
            if deg[ord_vars[j]] >= kd:
                break
            ord_vars[j + 1] = ord_vars[j]
            j -= 1
        ord_vars[j + 1] = kv
    var_idx = {}
    for idx in range(n_vars):
        var_idx[ord_vars[idx]] = idx
    v_cons = []
    for _ in range(n_vars):
        v_cons.append([])
    c_rem = []
    c_unk = []
    for ci in range(len(act_rm)):
        c_rem.append(act_rm[ci])
        ua = u_lists[ci]
        c_unk.append(len(ua))
        for v in ua:
            v_cons[var_idx[v]].append(ci)
    assign = []
    hits = []
    for _ in range(n_vars):
        assign.append(0)
        hits.append(0)
    min_fm = rem_mines - outside
    if min_fm < 0:
        min_fm = 0
    sol_count = [0]
    out_m_sum = [0]
    budget = [max_b]

    def dfs(i, m_used):
        if budget[0] <= 0:
            return
        budget[0] -= 1
        if m_used > rem_mines:
            return
        if m_used + (n_vars - i) < min_fm:
            return
        if i == n_vars:
            sol_count[0] += 1
            out_m_sum[0] += rem_mines - m_used
            for j in range(n_vars):
                if assign[j]:
                    hits[j] += 1
            return
        cons = v_cons[i]
        ok = True
        for ci in cons:
            c_unk[ci] -= 1
            if c_rem[ci] > c_unk[ci]:
                ok = False
        if ok:
            assign[i] = 0
            dfs(i + 1, m_used)
        ok = True
        for ci in cons:
            c_rem[ci] -= 1
            if c_rem[ci] < 0:
                ok = False
        if ok:
            assign[i] = 1
            dfs(i + 1, m_used + 1)
        for ci in cons:
            c_unk[ci] += 1
            c_rem[ci] += 1

    dfs(0, 0)
    sc = sol_count[0]
    facts = []
    if sc > 0:
        if budget[0] > 0:
            for j in range(n_vars):
                if not hits[j]:
                    facts.append((ord_vars[j], 1))
                elif hits[j] == sc:
                    facts.append((ord_vars[j], -1))
            if outside > 0:
                if not out_m_sum[0]:
                    for c in unks:
                        if mark[c] != tf:
                            facts.append((c, 1))
                elif out_m_sum[0] == sc * outside:
                    for c in unks:
                        if mark[c] != tf:
                            facts.append((c, -1))
            if facts:
                return -1, facts, 0.0
            if not outside:
                dxrow = d8[cx_tab[cur]]
                dyrow = d8[cy_tab[cur]]
                best_cell = -1
                best_p_lo = 1.999
                best_p_hi = 2.001
                best_rp = 1.0
                best_d = 999
                for j in range(n_vars):
                    c = ord_vars[j]
                    e_c = ex_a[c]
                    rp = hits[j] / sc
                    p = rp
                    if not e_c:
                        p += unex_p
                    if p <= best_p_hi:
                        d = dxrow[cx_tab[c]] + dyrow[cy_tab[c]]
                        if not e_c:
                            d += 4
                        if p < best_p_lo or d < best_d:
                            best_p_lo = p - 0.001
                            best_p_hi = p + 0.001
                            best_rp = rp
                            best_d = d
                            best_cell = c
                return best_cell, facts, best_rp
    return -1, facts, 1.0


if __name__ == "__main__":
    lb_dynamite_single()
""")
    return "\n".join(lines) + "\n"


def generate(params, source):
    if source is not None:
        raise ValueError("炸药单机独立生成器不使用母版")
    return generate_source(
        start_mode=params.get("start_mode", "box16"),
        unex_pen=params.get("unex_pen", 10),
        unex_p_pen=params.get("unex_p_pen", 0.08),
        soot_bias=params.get("soot_bias", 140),
        enable_soot_guess=params.get("enable_soot_guess", False),
        enable_tail_soot=params.get("enable_tail_soot", True),
        enable_fast_tail9=params.get("enable_fast_tail9", True),
        kill_pend=params.get("kill_pend", True),
        self_disable_ms=params.get("self_disable_ms", True),
        j2_deg=params.get("j2_deg", False),
        enable_open9_ring=params.get("enable_open9_ring", True),
    )
