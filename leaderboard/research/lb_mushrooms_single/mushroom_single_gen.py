"""Mushrooms Single v14 generator: 0t scalar flags + 8-row summary + inline sh1 in db_a."""

SIZE = 8
CELLS = list(range(SIZE * SIZE))
DIRECTIONS = ("North", "East", "South", "West")
STEPS = ((0, 1), (1, 0), (0, -1), (-1, 0))
OPP_IDX = (2, 3, 0, 1)


def neighbors(cell):
    x, y = cell % SIZE, cell // SIZE
    return tuple(((y + dy) % SIZE) * SIZE + ((x + dx) % SIZE) for dx, dy in STEPS)


ADJ = [neighbors(c) for c in CELLS]
NW4 = [
    tuple((c // SIZE + dy) * SIZE + (c % SIZE + dx)
          for dx, dy in STEPS
          if 0 <= c % SIZE + dx < SIZE and 0 <= c // SIZE + dy < SIZE)
    for c in CELLS
]
DIST = [[0] * 64 for _ in range(64)]
for a in CELLS:
    ax, ay = a % SIZE, a // SIZE
    for b in CELLS:
        bx, by = b % SIZE, b // SIZE
        dx = abs(ax - bx)
        dy = abs(ay - by)
        DIST[a][b] = min(dx, SIZE - dx) + min(dy, SIZE - dy)

S25_WALK = (
    0, 1, 9, 17, 25, 33, 41, 49, 57,
    58, 59, 51, 43, 35, 27, 19, 11,
    12, 13, 14, 22, 30, 38, 46, 54, 62, 6,
)
S25_DIG = tuple(i >= 2 for i in range(len(S25_WALK)))
B1_END = 9
B2_END = 17


def uncovered_up_to(end_idx):
    cur_uncov = {0, 1, 8, 2, 9, 16}
    for i in range(end_idx):
        if S25_DIG[i]:
            cur_uncov.update(NW4[S25_WALK[i]])
    return cur_uncov


U1_RAW = uncovered_up_to(B1_END)
U2_RAW = uncovered_up_to(B2_END)
U3_RAW = uncovered_up_to(len(S25_WALK))
BRIDGE_B1 = 58
BRIDGE_B2 = 12
U1_ACTIVE = U1_RAW - {BRIDGE_B1}
U2_ACTIVE = U2_RAW - {BRIDGE_B2}


def compute_exact_s25_heights():
    dug_spine = set(S25_WALK[2:])
    res = {}
    for h in (5, 6):
        z = [h] * 64
        z[0] = -1 if h == 5 else 0
        z[1] = h - 3
        z[8] = h - 3
        for c in dug_spine:
            z[c] = h - 1
        res[h] = z
    z5 = res[5]
    cut_edges = []
    for a in range(1, 64):
        for d in (0, 1):
            b = ADJ[a][d]
            if b == 0:
                continue
            if z5[a] > z5[b]:
                cut_edges.append((a, d, b))
            elif z5[b] > z5[a]:
                cut_edges.append((b, OPP_IDX[d], a))
    return res[5], res[6], cut_edges


Z_H5, Z_H6, CUT_EDGES = compute_exact_s25_heights()


def compute_partial_heights(end_idx, active_set):
    dug_spine = set(S25_WALK[2:end_idx])
    res = {}
    for h in (5, 6):
        z = [99] * 64
        for c in active_set:
            z[c] = h
        z[0] = -1 if h == 5 else 0
        z[1] = h - 3
        z[8] = h - 3
        for c in dug_spine:
            z[c] = h - 1
        res[h] = z
    z5 = res[5]
    cut_edges = []
    for a in range(1, 64):
        if a not in active_set:
            continue
        for d in (0, 1):
            b = ADJ[a][d]
            if b == 0 or b not in active_set:
                continue
            if z5[a] > z5[b]:
                cut_edges.append((a, d, b))
            elif z5[b] > z5[a]:
                cut_edges.append((b, OPP_IDX[d], a))
    return res[5], res[6], cut_edges


Z_B1_H5, Z_B1_H6, CUT_B1 = compute_partial_heights(B1_END, U1_ACTIVE)
Z_B2_H5, Z_B2_H6, CUT_B2 = compute_partial_heights(B2_END, U2_ACTIVE)




def eid(c, d):
    return c * 4 + d


def move_axis(delta, pos_dir, neg_dir):
    if delta <= SIZE // 2:
        return [pos_dir] * delta
    return [neg_dir] * (SIZE - delta)


def rt_name(a, b):
    dx = (b % SIZE - a % SIZE) % SIZE
    dy = (b // SIZE - a // SIZE) % SIZE
    return f"rt_{dx}_{dy}"


def build_v4_r0(cfg):
    d_rock_lim = cfg.get("d_rock", 10)
    q5 = cfg.get("q5", 96)
    q6 = cfg.get("q6", 128)
    idle_lim = cfg.get("idle_lim", 2)
    sh1_before_bf = cfg.get("sh1_before_bf", True)
    use_sh3 = cfg.get("use_sh3", True)
    static_r1bf = cfg.get("static_r1bf", True)
    sh3_before_stk = cfg.get("sh3_before_stk", True)
    sh2_before_r1bf = cfg.get("sh2_before_r1bf", True)
    r1bf_fus = cfg.get("r1bf_fus", True)
    compact_stk = cfg.get("compact_stk", True)  # replaces stk_0..63 + S_0..255 -> frees ~9k py_ast!
    q_max = max(145, q6 + 2)
    blocks = []

    # 1. Globals & inits
    lines = ["c0 = -2"]
    for i in range(1, 64):
        lines.append(f"c{i} = {-(10 + i)}")
    for i in range(64):
        lines.append(f"z{i} = 0")
    for i in range(1, 64):
        lines.append(f"r{i} = False")
    for y in range(8):
        lines.append(f"row{y} = False")

    body = ["def clear_r():"]
    for i in range(1, 64):
        body.append(f"    global r{i}")
    for y in range(8):
        body.append(f"    global row{y}")
    for i in range(1, 64):
        body.append(f"    r{i} = False")
    for y in range(8):
        body.append(f"    row{y} = False")
    lines.append("\n".join(body))

    for name, zlist in (("init_z_h5", Z_H5), ("init_z_h6", Z_H6)):
        body = [f"def {name}():", "    global c0"]
        for i in range(64):
            body.append(f"    global z{i}")
        body.append("    c0 = -2")
        for i in range(64):
            body.append(f"    z{i} = {zlist[i]}")
        body.append("    clear_r()")
        lines.append("\n".join(body))

    for name, zlist, active in (
        ("init_z_b1_h5", Z_B1_H5, U1_ACTIVE),
        ("init_z_b1_h6", Z_B1_H6, U1_ACTIVE),
        ("init_z_b2_h5", Z_B2_H5, U2_ACTIVE),
        ("init_z_b2_h6", Z_B2_H6, U2_ACTIVE),
    ):
        body = [f"def {name}():", "    global c0"]
        for i in range(1, 64):
            if i not in active:
                body.append(f"    global c{i}")
        for i in range(64):
            body.append(f"    global z{i}")
        body.append("    c0 = -2")
        for i in range(1, 64):
            if i not in active:
                body.append(f"    c{i} = {-(10 + i)}")
        for i in range(64):
            body.append(f"    z{i} = {zlist[i]}")
        body.append("    clear_r()")
        lines.append("\n".join(body))

    for name, active in (("VIS_B1", U1_ACTIVE), ("VIS_B2", U2_ACTIVE)):
        vals = ["0"] + ["1" if c in active else "0" for c in CELLS]
        lines.append(f"{name} = (" + ", ".join(vals) + ")")
    lines.append("ACT_B1 = (" + ", ".join(str(c + 1) for c in sorted(U1_ACTIVE - {0})) + ")")
    lines.append("ACT_B2 = (" + ", ".join(str(c + 1) for c in sorted(U2_ACTIVE - {0})) + ")")
    lines.append("ADJ1 = (None, " + ", ".join("(" + ", ".join(str(b + 1) for b in ADJ[c]) + ")" for c in CELLS) + ")")
    lines.append("Q_0 = None")
    for k in range(1, q_max):
        lines.append(f"Q_{k} = (Q_{k - 1}, 0)")
    lines.append("Q_TUP = (" + ", ".join(f"Q_{k}" for k in range(q_max)) + ")")
    blocks.append("\n\n".join(lines))

    # 2. Compact 8x8 RT8 routes
    funcs = []
    for dx in range(SIZE):
        for dy in range(SIZE):
            steps = move_axis(dx, "East", "West") + move_axis(dy, "North", "South")
            body = [f"    move({d})" for d in steps] if steps else ["    return"]
            funcs.append("\n".join([f"def rt_{dx}_{dy}():", *body]))
    rt8_rows = ["RT8 = ("]
    for dx in range(SIZE):
        rt8_rows.append("    (" + ", ".join(f"rt_{dx}_{dy}" for dy in range(SIZE)) + "),")
    rt8_rows.append(")")
    x1 = "X1 = (0, " + ", ".join(str(c % SIZE) for c in CELLS) + ")"
    y1 = "Y1 = (0, " + ", ".join(str(c // SIZE) for c in CELLS) + ")"
    move_to = (
        "def move_to(a1, b1):\n"
        "    RT8[(X1[b1] - X1[a1]) % 8][(Y1[b1] - Y1[a1]) % 8]()"
    )
    blocks.append("\n\n".join([*funcs, "\n".join(rt8_rows), x1, y1, move_to]))

    # 3. Cell ops
    lines = []
    for i in range(4):
        lines.append(f"N{i} = (" + ", ".join(str(ADJ[c][i]) for c in CELLS) + ")")

    for a in CELLS:
        ev = -(10 + a)
        nbs = ADJ[a]
        rows_touched = sorted(set(([a // 8] if a > 0 else []) + [b // 8 for b in nbs if b > 0]))
        ur_b = [f"def ur_{a}():"]
        if a > 0:
            ur_b.append(f"    global r{a}")
        for b in nbs:
            if b > 0:
                ur_b.append(f"    global r{b}")
        for ry in rows_touched:
            ur_b.append(f"    global row{ry}")
        for b in nbs:
            ur_b.append(f"    if c{b} == c{a}:")
            if a > 0:
                ur_b.append(f"        if z{a} > z{b}:")
                ur_b.append(f"            r{a} = True")
                ur_b.append(f"            row{a // 8} = True")
                if b > 0:
                    ur_b.append(f"        elif z{b} > z{a}:")
                    ur_b.append(f"            r{b} = True")
                    ur_b.append(f"            row{b // 8} = True")
            else:
                if b > 0:
                    ur_b.append(f"        if z{b} > z{a}:")
                    ur_b.append(f"            r{b} = True")
                    ur_b.append(f"            row{b // 8} = True")
        lines.append("\n".join(ur_b))

        lines.append(
            f"def dae_{a}(d):\n"
            f"    global c{a}\n"
            f"    global z{a}\n"
            f"    z{a} -= 1\n"
            f"    if z{a}:\n"
            f"        c{a} = measure(d)\n"
            f"        ur_{a}()\n"
            f"    else:\n"
            f"        c{a} = {ev}"
        )
        lines.append(
            f"def dcur_{a}():\n"
            f"    global c{a}\n"
            f"    global z{a}\n"
            f"    oc = c{a}\n"
            f"    z{a} -= 1\n"
            f"    if z{a}:\n"
            f"        c{a} = measure()\n"
            f"    else:\n"
            f"        c{a} = {ev}\n"
            f"    return oc"
        )
        lines.append(
            f"def dcur_ur_{a}():\n"
            f"    global c{a}\n"
            f"    global z{a}\n"
            f"    z{a} -= 1\n"
            f"    if z{a}:\n"
            f"        c{a} = measure()\n"
            f"        ur_{a}()\n"
            f"    else:\n"
            f"        c{a} = {ev}"
        )
        lines.append(
            f"def inc_ur_{a}(col):\n"
            f"    global c{a}\n"
            f"    global z{a}\n"
            f"    z{a} += 1\n"
            f"    c{a} = col\n"
            f"    ur_{a}()"
        )
        if compact_stk or not static_r1bf:
            lines.append(f"def gz_{a}():\n    return z{a}")

        if a > 0:
            ex_b = [f"def exr_{a}(rt):", f"    global r{a}", f"    r{a} = False"]
            for i, b in enumerate(nbs):
                d = DIRECTIONS[i]
                ex_b.append(f"    if c{b} == c{a}:")
                ex_b.append(f"        if z{b} < z{a}:")
                ex_b.append("            rt()")
                ex_b.append(f"            push({d})")
                ex_b.append(f"            dcur_{a}()")
                ex_b.append(f"            dae_{b}({d})")
                ex_b.append("            return True")
            ex_b.append("    return False")
            lines.append("\n".join(ex_b))

    lines.append("DAE = (" + ", ".join(f"dae_{a}" for a in CELLS) + ")")
    lines.append("DCUR = (" + ", ".join(f"dcur_{a}" for a in CELLS) + ")")
    lines.append("DCUR_UR = (" + ", ".join(f"dcur_ur_{a}" for a in CELLS) + ")")
    if compact_stk:
        lines.append("INC_UR = (" + ", ".join(f"inc_ur_{a}" for a in CELLS) + ")")
        lines.append("GZ = (None, " + ", ".join(f"gz_{a}" for a in CELLS) + ")")
        lines.append("DIRS4 = (North, East, South, West)")

    for a in CELLS:
        for i, b in enumerate(ADJ[a]):
            k = eid(a, i)
            d = DIRECTIONS[i]
            opp = DIRECTIONS[OPP_IDX[i]]
            if not compact_stk:
                lines.append(f"S_{k} = ({a + 1}, {d}, dcur_{a}, inc_ur_{b})")
            lines.append(f"R_{k} = ({d}, {opp}, dcur_{b}, {b + 1})")

    for c in range(16):
        d1 = c // 4
        d2 = c % 4
        dx = (STEPS[d1][0] + STEPS[d2][0]) % SIZE
        dy = (STEPS[d1][1] + STEPS[d2][1]) % SIZE
        lines.append(f"B_{c} = (N{d1}, N{d2}, {DIRECTIONS[d1]}, {DIRECTIONS[d2]}, None)")
        lines.append(f"B_{16 + c} = (N{d1}, N{d2}, {DIRECTIONS[d1]}, {DIRECTIONS[OPP_IDX[d2]]}, rt_{dx}_{dy})")
    blocks.append("\n".join(lines))

    # 4. Shells: sh2 (+ optional sh3) & find_any_r (sh1 is INLINED inside db_a!)
    sh_lines = []
    shell_list = [("sh2", 2)] + ([("sh3", 3)] if use_sh3 else [])
    for name, dv in shell_list:
        for a in CELLS:
            body = [f"def {name}_{a}():"]
            cells_d = [u for u in range(1, 64) if DIST[a][u] == dv]
            for u in cells_d:
                rt = rt_name(a, u)
                body.append(f"    if r{u}:")
                body.append(f"        if exr_{u}({rt}):")
                body.append(f"            return {u + 1}")
            body.append("    return 0")
            sh_lines.append("\n".join(body))
        sh_lines.append(f"{name.upper()} = (None, " + ", ".join(f"{name}_{a}" for a in CELLS) + ")")

    far_b = ["def find_any_r(cur):"]
    for y in range(8):
        far_b.append(f"    global row{y}")
    far_b.append("    cx = X1[cur]")
    far_b.append("    cy = Y1[cur]")
    for y in range(8):
        far_b.append(f"    if row{y}:")
        for x in range(8):
            u = y * 8 + x
            if u == 0:
                continue
            far_b.append(f"        if r{u}:")
            far_b.append(f"            if exr_{u}(RT8[({x} - cx) % 8][({y} - cy) % 8]):")
            far_b.append(f"                return {u + 1}")
        far_b.append(f"        row{y} = False")
    far_b.append("    return 0")
    sh_lines.append("\n".join(far_b))
    blocks.append("\n\n".join(sh_lines))

    # 5. Uncover fields
    def _gen_walk_uncover(func_name, end_idx, active_set):
        walk = S25_WALK[:end_idx]
        cur_uncov = {0, 1, 8, 2, 9, 16}
        read_done = {0}
        reads = [[] for _ in walk]
        for i, sc in enumerate(walk):
            if S25_DIG[i]:
                cur_uncov.update(NW4[sc])
            if sc in active_set and sc not in read_done and sc in cur_uncov:
                read_done.add(sc)
            later_walk = set(walk[j] for j in range(i + 1, len(walk)))
            x, y = sc % SIZE, sc // SIZE
            for (dx, dy), dname in zip(STEPS, DIRECTIONS):
                nx, ny = x + dx, y + dy
                if 0 <= nx < SIZE and 0 <= ny < SIZE:
                    nb = ny * SIZE + nx
                    if nb in active_set and nb in cur_uncov and nb not in read_done and nb not in later_walk:
                        reads[i].append((nb, dname))
                        read_done.add(nb)
        step_dirs = [DIRECTIONS[ADJ[a].index(b)] for a, b in zip(walk, walk[1:])]
        body = [f"def {func_name}():"]
        for c in sorted(active_set - {0}):
            body.append(f"    global c{c}")
        for nb, dname in reads[0]:
            body.append(f"    c{nb} = measure({dname})")
        for i in range(1, len(walk)):
            sc = walk[i]
            body.append(f"    move({step_dirs[i - 1]})")
            if S25_DIG[i]:
                body.append("    dig()")
            body.append(f"    c{sc} = measure()")
            for nb, dname in reads[i]:
                body.append(f"    c{nb} = measure({dname})")
        return "\n".join(body)

    def _gen_expand_band(func_name, start_idx, end_idx, prev_active, next_active, border_dep):
        walk = S25_WALK[start_idx:end_idx]
        new_cells = next_active - prev_active
        cur_uncov = set(prev_active) | {walk[0]}
        read_done = set(prev_active)
        reads = [[] for _ in walk]
        for i, sc in enumerate(walk):
            cur_uncov.update(NW4[sc])
            if sc in new_cells and sc not in read_done:
                read_done.add(sc)
            later_walk = set(walk[j] for j in range(i + 1, len(walk)))
            x, y = sc % SIZE, sc // SIZE
            for (dx, dy), dname in zip(STEPS, DIRECTIONS):
                nx, ny = x + dx, y + dy
                if 0 <= nx < SIZE and 0 <= ny < SIZE:
                    nb = ny * SIZE + nx
                    if nb in new_cells and nb in cur_uncov and nb not in read_done and nb not in later_walk:
                        reads[i].append((nb, dname))
                        read_done.add(nb)
        step_dirs = [DIRECTIONS[ADJ[a].index(b)] for a, b in zip(walk, walk[1:])]
        body = [f"def {func_name}(bottom_z, h):"]
        for c in sorted(new_cells):
            body.append(f"    global c{c}")
            body.append(f"    global z{c}")
        for i, sc in enumerate(walk):
            if i > 0:
                body.append(f"    move({step_dirs[i - 1]})")
            body.append("    dig()")
            body.append(f"    z{sc} = bottom_z - get_pos_z()")
            body.append(f"    c{sc} = measure()")
            for nb, dname in reads[i]:
                body.append(f"    c{nb} = measure({dname})")
                deps = border_dep.get(nb)
                if deps:
                    body.append(f"    z{nb} = h")
                    for dep in deps:
                        body.append(f"    if z{dep} + 3 < z{nb}:")
                        body.append(f"        z{nb} = z{dep} + 3")
                else:
                    body.append(f"    z{nb} = h")
        for c in sorted(new_cells):
            body.append(f"    ur_{c}()")
        return "\n".join(body)

    dep_b2 = {3: (2,)}
    dep_b3 = {4: (3,)}
    for y in range(2, 8):
        dep_b3[y * 8 + 5] = (y * 8 + 4,)
    blocks.append("\n\n".join([
        _gen_walk_uncover("uncover_field", len(S25_WALK), U3_RAW),
        _gen_walk_uncover("uncover_b1", B1_END, U1_ACTIVE),
        _gen_walk_uncover("uncover_b12", B2_END, U2_ACTIVE),
        _gen_expand_band("expand_b2", B1_END, B2_END, U1_ACTIVE, U2_ACTIVE, dep_b2),
        _gen_expand_band("expand_b3", B2_END, len(S25_WALK), U2_ACTIVE, U3_RAW, dep_b3),
    ]))

    # 6. Init readies
    parts = []
    for name, edges in (("init_ready", CUT_EDGES), ("init_ready_b1", CUT_B1), ("init_ready_b2", CUT_B2)):
        highs = sorted(set(h for h, _, _ in edges))
        rows_h = sorted(set(h // 8 for h in highs))
        body = [f"def {name}():"]
        for h in highs:
            body.append(f"    global r{h}")
        for ry in rows_h:
            body.append(f"    global row{ry}")
        for high, d, low in edges:
            body.append(f"    if c{high} == c{low}:")
            body.append(f"        r{high} = True")
            body.append(f"        row{high // 8} = True")
        parts.append("\n".join(body))
    blocks.append("\n\n".join(parts))

    # 7. bf, exec_bf, exec_r1bf, db (with inline sh1!), r1bf
    funcs = []
    for a in CELLS:
        by_w = {}
        for d1, m in enumerate(ADJ[a]):
            for d2, w in enumerate(ADJ[m]):
                if w == a:
                    continue
                by_w.setdefault(w, []).append((d1, m, d2))
        diags = [(w, paths) for w, paths in by_w.items() if len(paths) == 2]
        strs = [(w, paths) for w, paths in by_w.items() if len(paths) == 1]
        body = [f"def bf_{a}():", "    fus = None"]
        for w, paths in diags + strs:
            body.append(f"    if c{w} == c{a}:")
            for d1, m, d2 in paths:
                code = d1 * 4 + d2
                body.append(f"        if z{m} < z{a}:")
                body.append(f"            if z{w} <= z{m}:")
                body.append(f"                return B_{code}")
                body.append("            if not fus:")
                body.append(f"                if z{w} >= z{m} + 2:")
                body.append(f"                    fus = B_{16 + code}")
        body.append("    return fus")
        funcs.append("\n".join(body))

    funcs.append(
        "def exec_bf(a, r, dcaef):\n"
        "    n1a, n2a, d1_dir, d2_dir, rtf = r\n"
        "    bm = n1a[a]\n"
        "    bw = n2a[bm]\n"
        "    push(d1_dir)\n"
        "    dcaef()\n"
        "    if rtf:\n"
        "        rtf()\n"
        "        push(d2_dir)\n"
        "        DCUR[bw]()\n"
        "        return bw + 1\n"
        "    move(d1_dir)\n"
        "    push(d2_dir)\n"
        "    DAE[bw](d2_dir)\n"
        "    return bm + 1"
    )
    funcs.append(
        "def exec_r1bf(r1):\n"
        "    r1u, r1md, r1b = r1\n"
        "    n1a, n2a, d1_dir, d2_dir, rtf = r1b\n"
        "    bm = n1a[r1u]\n"
        "    move(r1md)\n"
        "    bw = n2a[bm]\n"
        "    push(d1_dir)\n"
        "    DCUR_UR[r1u]()\n"
        "    if rtf:\n"
        "        rtf()\n"
        "        push(d2_dir)\n"
        "        DCUR[bw]()\n"
        "        return bw + 1\n"
        "    move(d1_dir)\n"
        "    push(d2_dir)\n"
        "    DAE[bw](d2_dir)\n"
        "    return bm + 1"
    )

    for a in CELLS:
        body = [f"def db_{a}():"]
        if a > 0:
            body.append(f"    global r{a}")
        body.append("    rev = None")
        for i, b in enumerate(ADJ[a]):
            d = DIRECTIONS[i]
            body.append(f"    if c{b} == c{a}:")
            body.append(f"        if z{b} < z{a}:")
            body.append(f"            push({d})")
            body.append(f"            dcur_{a}()")
            body.append(f"            dae_{b}({d})")
            body.append(f"            return {a + 1}")
            body.append("        if not rev:")
            body.append(f"            if z{b} > z{a}:")
            body.append(f"                rev = R_{eid(a, i)}")
        if a > 0:
            body.append(f"    r{a} = False")
        body.append("    if rev:")
        body.append("        rd, rbd, dcb, b1 = rev")
        body.append("        move(rd)")
        body.append("        push(rbd)")
        body.append("        dcb()")
        body.append(f"        dae_{a}(rbd)")
        body.append("        return b1")
        sh1_lines = []
        for i, u in enumerate(ADJ[a]):
            if u == 0:
                continue
            rt = rt_name(a, u)
            sh1_lines.append(f"    if r{u}:")
            sh1_lines.append(f"        if exr_{u}({rt}):")
            sh1_lines.append(f"            return {u + 1}")
        bf_lines = [
            f"    if z{a} > 1:",
            f"        r = bf_{a}()",
            "        if r:",
            f"            return exec_bf({a}, r, dcur_ur_{a})",
        ]
        if sh1_before_bf:
            body.extend(sh1_lines)
            body.extend(bf_lines)
        else:
            body.extend(bf_lines)
            body.extend(sh1_lines)
        body.append("    return 0")
        funcs.append("\n".join(body))

    if static_r1bf:
        for a in CELLS:
            if r1bf_fus:
                body = [f"def r1bf_{a}():", "    rf = None"]
                for i, nb in enumerate(ADJ[a]):
                    dname = DIRECTIONS[i]
                    body.append(f"    if z{nb} > 1:")
                    body.append(f"        r = bf_{nb}()")
                    body.append("        if r:")
                    body.append("            if not r[4]:")
                    body.append(f"                return ({nb}, {dname}, r)")
                    body.append("            if not rf:")
                    body.append(f"                rf = ({nb}, {dname}, r)")
                body.append("    return rf")
            else:
                body = [f"def r1bf_{a}():"]
                for i, nb in enumerate(ADJ[a]):
                    dname = DIRECTIONS[i]
                    body.append(f"    if z{nb} > 1:")
                    body.append(f"        r = bf_{nb}()")
                    body.append("        if r:")
                    body.append("            if not r[4]:")
                    body.append(f"                return ({nb}, {dname}, r)")
                body.append("    return None")
            funcs.append("\n".join(body))
        funcs.append("R1BF = (None, " + ", ".join(f"r1bf_{a}" for a in CELLS) + ")")
    else:
        funcs.append(
            "ADJ_BF = (None, "
            + ", ".join(
                "(" + ", ".join(f"({nb}, {DIRECTIONS[i]}, gz_{nb}, bf_{nb})" for i, nb in enumerate(ADJ[a])) + ")"
                for a in CELLS
            )
            + ")"
        )
        funcs.append(
            "def r1bf_scan(cur):\n"
            "    rf = None\n"
            "    for nb, dname, gzf, bfn in ADJ_BF[cur]:\n"
            "        if gzf() > 1:\n"
            "            r = bfn()\n"
            "            if r:\n"
            "                if not r[4]:\n"
            "                    return (nb, dname, r)\n"
            "                if not rf:\n"
            "                    rf = (nb, dname, r)\n"
            "    return rf"
        )

    funcs.append("DB = (None, " + ", ".join(f"db_{a}" for a in CELLS) + ")")
    blocks.append("\n\n".join(funcs))

    # 8. Compact stk (saves ~9k py_ast so static r1bf + sh2 + sh3 ALL fit!)
    funcs = []
    if compact_stk:
        funcs.append(
            "def stk_at(a1):\n"
            "    za = GZ[a1]()\n"
            "    if za < 2:\n"
            "        return None\n"
            "    bz = za\n"
            "    bd = -1\n"
            "    bb1 = 0\n"
            "    nbs = ADJ1[a1]\n"
            "    for i in (0, 1, 2, 3):\n"
            "        b1 = nbs[i]\n"
            "        zb = GZ[b1]()\n"
            "        if zb < bz:\n"
            "            if b1 > 1 or zb >= 0:\n"
            "                bz = zb\n"
            "                bd = i\n"
            "                bb1 = b1\n"
            "    if bd < 0:\n"
            "        return None\n"
            "    return (a1, DIRS4[bd], DCUR[a1 - 1], INC_UR[bb1 - 1])\n"
            "\n"
            "def find_r1stk(cur):\n"
            "    for nb1 in ADJ1[cur]:\n"
            "        r = stk_at(nb1)\n"
            "        if r:\n"
            "            return r\n"
            "    return None\n"
            "\n"
            "def find_stk_partial(cur, vis, acts):\n"
            "    for nb1 in ADJ1[cur]:\n"
            "        if vis[nb1]:\n"
            "            r = stk_at(nb1)\n"
            "            if r:\n"
            "                return r\n"
            "    for a1 in acts:\n"
            "        r = stk_at(a1)\n"
            "        if r:\n"
            "            return r\n"
            "    return None"
        )
    else:
        for a in CELLS:
            body = [f"def stk_{a}():", f"    if z{a} < 2:", "        return None", f"    bz = z{a}", "    be = None"]
            for i, b in enumerate(ADJ[a]):
                body.append(f"    if z{b} < bz:")
                if b == 0:
                    body.append("        if z0 >= 0:")
                    body.append("            bz = z0")
                    body.append(f"            be = S_{eid(a, i)}")
                else:
                    body.append(f"        bz = z{b}")
                    body.append(f"        be = S_{eid(a, i)}")
            body.append("    return be")
            funcs.append("\n".join(body))
        funcs.append(
            "def find_r1stk(cur):\n"
            "    for nb1 in ADJ1[cur]:\n"
            "        r = STK[nb1]()\n"
            "        if r:\n"
            "            return r\n"
            "    return None"
        )
        funcs.append(
            "def find_stk_partial(cur, vis, acts):\n"
            "    for nb1 in ADJ1[cur]:\n"
            "        if vis[nb1]:\n"
            "            r = STK[nb1]()\n"
            "            if r:\n"
            "                return r\n"
            "    for a1 in acts:\n"
            "        r = STK[a1]()\n"
            "        if r:\n"
            "            return r\n"
            "    return None"
        )
        funcs.append("STK = (None, " + ", ".join(f"stk_{a}" for a in CELLS) + ")")
    blocks.append("\n\n".join(funcs))

    stk_call_cur = "stk_at(cur)" if compact_stk else "stk_fn[cur]()"
    stk_call_a1 = "stk_at(a1)" if compact_stk else "stk_fn[a1]()"
    r1_call = "r1bf_fn[cur]()" if static_r1bf else "r1bf_scan(cur)"

    step_db = """            nxt = db_fn[cur]()
            if nxt:
                cur = nxt
                q, _ = q
                idle = 0
                continue"""
    step_sh2 = """            nxt = sh2_fn[cur]()
            if nxt:
                cur = nxt
                q, _ = q
                idle = 0
                continue"""
    step_sh3 = """            nxt = sh3_fn[cur]()
            if nxt:
                cur = nxt
                q, _ = q
                idle = 0
                continue""" if use_sh3 else ""
    step_r1bf = f"""            r1 = {r1_call}
            if r1:
                nxt = exec_r1bf(r1)
                if nxt:
                    cur = nxt
                    q, _ = q
                    idle = 0
                    continue"""
    step_stk0 = f"""            if not idle:
                se = {stk_call_cur}
                if se:
                    _, sd, sdcf, siaf = se
                    push(sd)
                    oc = sdcf()
                    siaf(oc)
                    idle = 1
                    continue"""
    step_any = """            nxt = find_any_r(cur)
            if nxt:
                cur = nxt
                q, _ = q
                idle = 0
                continue"""

    mid = [step_db, step_sh2]
    if sh3_before_stk and use_sh3:
        mid.extend([step_r1bf, step_sh3, step_stk0, step_any])
    else:
        mid.extend([step_r1bf, step_stk0, step_sh3, step_any])
    mid_code = "\n\n".join(x for x in mid if x)

    extra_locals = []
    if use_sh3:
        extra_locals.append("    sh3_fn = SH3")
    if static_r1bf:
        extra_locals.append("    r1bf_fn = R1BF")
    if not compact_stk:
        extra_locals.append("    stk_fn = STK")
    extra_locals_str = "\n".join(extra_locals)

    tpl = f"""from __builtins__ import *
# 完整轮时间：4:04.526（2026-12-29 v14 零列表 0t 标量标志 + 8 行汇总 + db 内联 sh1 + 尾场收紧 q=96/128 idle=2，Rust 固定 8 种子配对 248.997→244.526s 7/8 胜均省 -4.472s，C# seed 1 248.818→242.652s 省 -6.166s，零警告）

def lb_mushrooms_single():
    db_fn = DB
    sh2_fn = SH2
{extra_locals_str}
    q_tup = Q_TUP

    for batch in range(512):
        cur_mush = num_items(Items.Mushroom)
        if cur_mush >= 30000:
            return
        rem_matches = (30000 - cur_mush + 15) // 16

        clear()
        d_rock = 0
        aborted = False
        while get_ground_type() != Grounds.Mushroom:
            if d_rock >= {d_rock_lim}:
                aborted = True
                break
            if not dig():
                return
            d_rock += 1
        if aborted:
            continue

        h = 0
        while get_ground_type() == Grounds.Mushroom:
            dig()
            h += 1
        if h < 5:
            continue

        stage = 3
        if h == 5:
            dig()
            if rem_matches >= {q5}:
                init_z_h5()
                uncover_field()
                init_ready()
                field_quota = {q5}
                cur = 7
            elif rem_matches <= 24:
                bottom_z = get_pos_z() - 1
                init_z_b1_h5()
                uncover_b1()
                init_ready_b1()
                field_quota = rem_matches
                cur = 58
                stage = 1
                vis = VIS_B1
                acts = ACT_B1
            elif rem_matches <= 52:
                bottom_z = get_pos_z() - 1
                init_z_b2_h5()
                uncover_b12()
                init_ready_b2()
                field_quota = rem_matches
                cur = 12
                stage = 2
                vis = VIS_B2
                acts = ACT_B2
            else:
                init_z_h5()
                uncover_field()
                init_ready()
                field_quota = rem_matches
                cur = 7
        else:
            if rem_matches >= {q6}:
                init_z_h6()
                uncover_field()
                init_ready()
                field_quota = {q6}
                cur = 7
            elif rem_matches <= 32:
                bottom_z = get_pos_z() - 1
                init_z_b1_h6()
                uncover_b1()
                init_ready_b1()
                field_quota = rem_matches
                cur = 58
                stage = 1
                vis = VIS_B1
                acts = ACT_B1
            elif rem_matches <= 68:
                bottom_z = get_pos_z() - 1
                init_z_b2_h6()
                uncover_b12()
                init_ready_b2()
                field_quota = rem_matches
                cur = 12
                stage = 2
                vis = VIS_B2
                acts = ACT_B2
            else:
                init_z_h6()
                uncover_field()
                init_ready()
                field_quota = rem_matches
                cur = 7

        idle = 0
        scan_cur = 1
        q = q_tup[field_quota]

        while q:
{mid_code}

            if idle >= {idle_lim}:
                if stage == 1:
                    move_to(cur, 59)
                    expand_b2(bottom_z, h)
                    cur = 12
                    stage = 2
                    vis = VIS_B2
                    acts = ACT_B2
                    idle = 0
                    continue
                if stage == 2:
                    move_to(cur, 13)
                    expand_b3(bottom_z, h)
                    cur = 7
                    stage = 3
                    idle = 0
                    continue
                break
            se = {stk_call_cur}
            if se:
                _, sd, sdcf, siaf = se
                push(sd)
                oc = sdcf()
                siaf(oc)
                idle += 1
                continue

            if stage == 3:
                se = find_r1stk(cur)
                if not se:
                    tries = 64
                    while tries:
                        tries -= 1
                        a1 = scan_cur
                        scan_cur = (scan_cur % 64) + 1
                        se = {stk_call_a1}
                        if se:
                            break
            else:
                se = find_stk_partial(cur, vis, acts)
            if not se:
                if stage == 1:
                    move_to(cur, 59)
                    expand_b2(bottom_z, h)
                    cur = 12
                    stage = 2
                    vis = VIS_B2
                    acts = ACT_B2
                    idle = 0
                    continue
                if stage == 2:
                    move_to(cur, 13)
                    expand_b3(bottom_z, h)
                    cur = 7
                    stage = 3
                    idle = 0
                    continue
                break
            sa1, sd, sdcf, siaf = se
            move_to(cur, sa1)
            cur = sa1
            push(sd)
            oc = sdcf()
            siaf(oc)
            idle += 1


{chr(10).join(blocks)}


if __name__ == "__main__":
    lb_mushrooms_single()
"""
    return tpl



def generate(params, source):
    if source is not None:
        raise ValueError("蘑菇单机 v14 独立生成器不使用母版")
    return build_v4_r0(params)
