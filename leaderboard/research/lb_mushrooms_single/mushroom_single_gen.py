"""Mushrooms Single v15 generator (0t Peano zc/z/g2 + static r1bf + SetNode sh2/sh3/find_any_r + inline db_a loop)."""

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
DIST2_FROM_0 = {u for u in range(1, 64) if DIST[0][u] == 2}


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


def build_v15(cfg):
    d_rock_lim = cfg.get("d_rock", 10)
    q5 = cfg.get("q5", 96)
    q6 = cfg.get("q6", 128)
    idle_lim = cfg.get("idle_lim", 2)
    set_guard_sh2 = cfg.get("set_guard_sh2", True)
    tail_db_sh1 = cfg.get("tail_db_sh1", False)
    q_max = max(145, q6 + 2)
    blocks = []

    # 1. Globals & single parameterized init_z
    lines = []
    lines.append("F8 = (False, False, False, False, False, False, False, False)")
    lines.append("Z8 = (0, 0, 0, 0, 0, 0, 0, 0)")
    lines.append("N8 = (None, None, None, None, None, None, None, None)")
    lines.append("M2_8 = (-2, -2, -2, -2, -2, -2, -2, -2)")
    lines.append("ZC_0 = (None, -1, 0)")
    lines.append("ZC_1 = (ZC_0, 0, 0)")
    lines.append("ZC_2 = (ZC_1, 1, 0)")
    for k in range(3, 18):
        lines.append(f"ZC_{k} = (ZC_{k - 1}, {k - 1}, 1)")
    lines.append("ZC_99 = (None, 98, 0)")
    lines.append("Z_CH = (" + ", ".join(f"ZC_{k}" for k in range(18)) + ")")

    lines.append("q, idle, cur = (None, 0, 1)")
    for r in range(8):
        lines.append(", ".join(f"c{r * 8 + x}" for x in range(8)) + " = M2_8")
    for r in range(8):
        lines.append(", ".join(f"z{r * 8 + x}" for x in range(8)) + " = Z8")
    for r in range(8):
        lines.append(", ".join(f"zc{r * 8 + x}" for x in range(8)) + " = N8")
    for r in range(8):
        lines.append(", ".join(f"g2_{r * 8 + x}" for x in range(8)) + " = Z8")
    for r in range(8):
        lines.append(", ".join(f"r{r * 8 + x}" for x in range(8)) + " = F8")
    lines.append(", ".join(f"row{y}" for y in range(8)) + " = F8")

    tup_cache = {}
    tup_defs = []

    def get_tup(prefix, vals):
        key = (prefix, vals)
        if key not in tup_cache:
            nm = f"T_{prefix}_{len(tup_cache)}"
            tup_cache[key] = nm
            tup_defs.append(f"{nm} = (" + ", ".join(str(v) for v in vals) + ")")
        return tup_cache[key]

    for nm, zlist in (
        ("IZ_H5", Z_H5), ("IZ_H6", Z_H6),
        ("IZ_B1_H5", Z_B1_H5), ("IZ_B1_H6", Z_B1_H6),
        ("IZ_B2_H5", Z_B2_H5), ("IZ_B2_H6", Z_B2_H6),
    ):
        z_rows, zc_rows, g2_rows = [], [], []
        for r in range(8):
            rz = tuple(zlist[r * 8 + x] for x in range(8))
            rzc = tuple(f"ZC_{v}" if 0 <= v < 18 else ("ZC_99" if v == 99 else "None") for v in rz)
            rg2 = tuple(1 if (2 <= v < 99) else 0 for v in rz)
            z_rows.append(get_tup("Z", rz))
            zc_rows.append(get_tup("ZC", rzc))
            g2_rows.append(get_tup("G2", rg2))
        tup_defs.append(f"{nm} = ((" + ", ".join(z_rows) + "), (" + ", ".join(zc_rows) + "), (" + ", ".join(g2_rows) + "))")

    lines.extend(tup_defs)

    body = ["def init_z(spec):"]
    for i in range(64):
        body.append(f"    global c{i}")
        body.append(f"    global z{i}")
        body.append(f"    global r{i}")
        body.append(f"    global zc{i}")
        body.append(f"    global g2_{i}")
    for y in range(8):
        body.append(f"    global row{y}")
    body.append("    zt, zct, g2t = spec")
    body.append("    z0r, z1r, z2r, z3r, z4r, z5r, z6r, z7r = zt")
    body.append("    zc0r, zc1r, zc2r, zc3r, zc4r, zc5r, zc6r, zc7r = zct")
    body.append("    g0r, g1r, g2r, g3r, g4r, g5r, g6r, g7r = g2t")
    for r in range(8):
        body.append("    " + ", ".join(f"c{r * 8 + x}" for x in range(8)) + " = M2_8")
        body.append("    " + ", ".join(f"z{r * 8 + x}" for x in range(8)) + f" = z{r}r")
        body.append("    " + ", ".join(f"r{r * 8 + x}" for x in range(8)) + " = F8")
        body.append("    " + ", ".join(f"zc{r * 8 + x}" for x in range(8)) + f" = zc{r}r")
        body.append("    " + ", ".join(f"g2_{r * 8 + x}" for x in range(8)) + f" = g{r}r")
    body.append("    " + ", ".join(f"row{y}" for y in range(8)) + " = F8")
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

        z_g = f"    global zc{a}\n    global z{a}\n    global g2_{a}\n"
        z_dec = f"    zc{a}, z{a}, g2_{a} = zc{a}\n"

        lines.append(
            f"def dae_{a}(d):\n"
            f"    global c{a}\n"
            f"{z_g}"
            f"{z_dec}"
            f"    if z{a}:\n"
            f"        c{a} = measure(d)\n"
            f"        ur_{a}()\n"
            f"    else:\n"
            f"        c{a} = -1"
        )
        if a in DIST2_FROM_0:
            lines.append(
                f"def dcur_{a}():\n"
                f"    global c{a}\n"
                f"{z_g}"
                f"    oc = c{a}\n"
                f"{z_dec}"
                f"    if z{a}:\n"
                f"        c{a} = measure()\n"
                f"    else:\n"
                f"        c{a} = -1\n"
                f"    return oc"
            )
        else:
            lines.append(
                f"def dcur_{a}():\n"
                f"    global c{a}\n"
                f"{z_g}"
                f"    oc = c{a}\n"
                f"{z_dec}"
                f"    c{a} = measure()\n"
                f"    return oc"
            )
        lines.append(
            f"def inc_ur_{a}(col):\n"
            f"    global c{a}\n"
            f"{z_g}"
            f"    z{a} += 1\n"
            f"    zc{a} = Z_CH[z{a}]\n"
            f"    g2_{a} = z{a} >= 2\n"
            f"    c{a} = col\n"
            f"    ur_{a}()"
        )
        lines.append(f"def gz_{a}():\n    return z{a}")
        if a > 0:
            lines.append(f"def gr_{a}():\n    return r{a}")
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
    lines.append("UR = (" + ", ".join(f"ur_{a}" for a in CELLS) + ")")
    lines.append("INC_UR = (" + ", ".join(f"inc_ur_{a}" for a in CELLS) + ")")
    lines.append("GZ = (None, " + ", ".join(f"gz_{a}" for a in CELLS) + ")")
    lines.append("DIRS4 = (North, East, South, West)")
    lines.append("GR = (None, " + ", ".join(f"gr_{a}" for a in range(1, 64)) + ")")
    lines.append("EXR = (None, " + ", ".join(f"exr_{a}" for a in range(1, 64)) + ")")
    # Flat SH3_TAB[a] = tuple of u (saves ~1,600 AST vs (u, rt) pairs!)
    sh3_rows = []
    for a in CELLS:
        cells_d = [u for u in range(1, 64) if DIST[a][u] == 3]
        sh3_rows.append("(" + ", ".join(str(u) for u in cells_d) + ")")
    lines.append("SH3_TAB = (" + ", ".join(sh3_rows) + ")")
    lines.append(
        "def sh3_scan(a):\n"
        "    ax = X1[a + 1]\n"
        "    ay = Y1[a + 1]\n"
        "    for u in SH3_TAB[a]:\n"
        "        if GR[u]():\n"
        "            if EXR[u](RT8[(X1[u + 1] - ax) % 8][(Y1[u + 1] - ay) % 8]):\n"
        "                return u + 1\n"
        "    return 0"
    )

    for a in CELLS:
        for i, b in enumerate(ADJ[a]):
            k = eid(a, i)
            d = DIRECTIONS[i]
            opp = DIRECTIONS[OPP_IDX[i]]
            lines.append(f"R_{k} = ({d}, {opp}, dcur_{b}, {b + 1})")

    for c in range(16):
        d1 = c // 4
        d2 = c % 4
        dx = (STEPS[d1][0] + STEPS[d2][0]) % SIZE
        dy = (STEPS[d1][1] + STEPS[d2][1]) % SIZE
        lines.append(f"B_{c} = (0, N{d1}, N{d2}, {DIRECTIONS[d1]}, {DIRECTIONS[d2]}, None)")
        lines.append(f"B_{16 + c} = (1, N{d1}, N{d2}, {DIRECTIONS[d1]}, {DIRECTIONS[OPP_IDX[d2]]}, rt_{dx}_{dy})")
    blocks.append("\n".join(lines))

    # 4. Shells: sh2 & find_any_r
    sh_lines = []
    for a in CELLS:
        body = [f"def sh2_{a}():"]
        cells_d = [u for u in range(1, 64) if DIST[a][u] == 2]
        if set_guard_sh2 and len(cells_d) >= 6:
            set_expr = "{" + ", ".join(f"r{u}" for u in cells_d) + "}"
            body.append(f"    if True in {set_expr}:")
            ind = "        "
        else:
            ind = "    "
        for u in cells_d:
            rt = rt_name(a, u)
            body.append(f"{ind}if r{u}:")
            body.append(f"{ind}    if exr_{u}({rt}):")
            body.append(f"{ind}        return {u + 1}")
        body.append("    return 0")
        sh_lines.append("\n".join(body))

    far_b = ["def find_any_r(cur):"]
    for y in range(8):
        far_b.append(f"    global row{y}")
    far_b.append("    if True not in {row0, row1, row2, row3, row4, row5, row6, row7}:")
    far_b.append("        return 0")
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
            body.append(f"    global zc{c}")
            body.append(f"    global g2_{c}")
        for i, sc in enumerate(walk):
            if i > 0:
                body.append(f"    move({step_dirs[i - 1]})")
            body.append("    dig()")
            body.append(f"    z{sc} = bottom_z - get_pos_z()")
            body.append(f"    zc{sc} = Z_CH[z{sc}]")
            body.append(f"    g2_{sc} = z{sc} >= 2")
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
                body.append(f"    zc{nb} = Z_CH[z{nb}]")
                body.append(f"    g2_{nb} = z{nb} >= 2")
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

    # 7. bf, exec_bf, exec_r1bf, r1bf, db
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
        "def exec_bf(a, r):\n"
        "    isf, n1a, n2a, d1_dir, d2_dir, rtf = r\n"
        "    bm = n1a[a]\n"
        "    bw = n2a[bm]\n"
        "    push(d1_dir)\n"
        "    DCUR[a]()\n"
        "    UR[a]()\n"
        "    if isf:\n"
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
        "def exec_r1bf_p(r1u, r1md, r1b):\n"
        "    isf, n1a, n2a, d1_dir, d2_dir, rtf = r1b\n"
        "    bm = n1a[r1u]\n"
        "    move(r1md)\n"
        "    bw = n2a[bm]\n"
        "    push(d1_dir)\n"
        "    DCUR[r1u]()\n"
        "    UR[r1u]()\n"
        "    if isf:\n"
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
        "def exec_r1bf_t(rf):\n"
        "    r1u, r1md, r1b = rf\n"
        "    return exec_r1bf_p(r1u, r1md, r1b)"
    )

    # Compact static r1bf with rf tuple (saves ~2,400 AST vs rf_u/rf_d/rf_r!)
    for a in CELLS:
        body = [f"def r1bf_{a}():", "    rf = None"]
        for i, nb in enumerate(ADJ[a]):
            dname = DIRECTIONS[i]
            body.append(f"    if g2_{nb}:")
            body.append(f"        r = bf_{nb}()")
            body.append("        if r:")
            body.append("            if not r[0]:")
            body.append(f"                return exec_r1bf_p({nb}, {dname}, r)")
            body.append("            if not rf:")
            body.append(f"                rf = ({nb}, {dname}, r)")
        body.append("    if rf:")
        body.append("        return exec_r1bf_t(rf)")
        body.append("    return 0")
        funcs.append("\n".join(body))

    for a in CELLS:
        body = [f"def db_{a}():"]
        if a > 0:
            body.append(f"    global r{a}")
        body.append("    global q")
        body.append("    global idle")
        body.append("    while True:")
        ind = "        "
        body.append(f"{ind}rev = None")
        for i, b in enumerate(ADJ[a]):
            d = DIRECTIONS[i]
            body.append(f"{ind}if c{b} == c{a}:")
            body.append(f"{ind}    if z{b} < z{a}:")
            body.append(f"{ind}        push({d})")
            body.append(f"{ind}        dcur_{a}()")
            body.append(f"{ind}        dae_{b}({d})")
            body.append(f"{ind}        q, _ = q")
            body.append(f"{ind}        idle = 0")
            body.append(f"{ind}        if not q:")
            body.append(f"{ind}            return 0")
            body.append(f"{ind}        continue")
            body.append(f"{ind}    if not rev:")
            body.append(f"{ind}        if z{b} > z{a}:")
            body.append(f"{ind}            rev = R_{eid(a, i)}")
        if a > 0:
            body.append(f"{ind}r{a} = False")
        body.append(f"{ind}if rev:")
        body.append(f"{ind}    rd, rbd, dcb, b1 = rev")
        body.append(f"{ind}    move(rd)")
        body.append(f"{ind}    push(rbd)")
        body.append(f"{ind}    dcb()")
        body.append(f"{ind}    dae_{a}(rbd)")
        body.append(f"{ind}    return b1")
        for i, u in enumerate(ADJ[a]):
            if u == 0:
                continue
            rt = rt_name(a, u)
            body.append(f"{ind}if r{u}:")
            body.append(f"{ind}    if exr_{u}({rt}):")
            if tail_db_sh1:
                body.append(f"{ind}        q, _ = q")
                body.append(f"{ind}        idle = 0")
                body.append(f"{ind}        if not q:")
                body.append(f"{ind}            return 0")
                body.append(f"{ind}        return db_{u}()")
            else:
                body.append(f"{ind}        return {u + 1}")
        body.append(f"{ind}if g2_{a}:")
        body.append(f"{ind}    r = bf_{a}()")
        body.append(f"{ind}    if r:")
        body.append(f"{ind}        return exec_bf({a}, r)")
        body.append(f"{ind}nxt = sh2_{a}()")
        body.append(f"{ind}if nxt:")
        body.append(f"{ind}    return nxt")
        body.append(f"{ind}nxt = r1bf_{a}()")
        body.append(f"{ind}if nxt:")
        body.append(f"{ind}    return nxt")
        cells_d3 = [u for u in range(1, 64) if DIST[a][u] == 3]
        set_expr = "{" + ", ".join(f"r{u}" for u in cells_d3) + "}"
        body.append(f"{ind}if True in {set_expr}:")
        body.append(f"{ind}    return sh3_scan({a})")
        body.append(f"{ind}return 0")
        funcs.append("\n".join(body))

    funcs.append("DB = (None, " + ", ".join(f"db_{a}" for a in CELLS) + ")")
    blocks.append("\n\n".join(funcs))

    # 8. Fast unrolled stk_at (0t unpack ADJ1, no loop, zb >= 0 check!)
    blocks.append(
        "def stk_at(a1):\n"
        "    za = GZ[a1]()\n"
        "    if za < 2:\n"
        "        return None\n"
        "    bz = za\n"
        "    bd = None\n"
        "    b0, b1, b2, b3 = ADJ1[a1]\n"
        "    zb = GZ[b0]()\n"
        "    if zb < bz:\n"
        "        if zb >= 0:\n"
        "            bz = zb\n"
        "            bd = North\n"
        "            bb1 = b0\n"
        "    zb = GZ[b1]()\n"
        "    if zb < bz:\n"
        "        if zb >= 0:\n"
        "            bz = zb\n"
        "            bd = East\n"
        "            bb1 = b1\n"
        "    zb = GZ[b2]()\n"
        "    if zb < bz:\n"
        "        if zb >= 0:\n"
        "            bz = zb\n"
        "            bd = South\n"
        "            bb1 = b2\n"
        "    zb = GZ[b3]()\n"
        "    if zb < bz:\n"
        "        if zb >= 0:\n"
        "            bd = West\n"
        "            bb1 = b3\n"
        "    if not bd:\n"
        "        return None\n"
        "    return (a1, bd, DCUR[a1 - 1], INC_UR[bb1 - 1])\n"
        "\n"
        "def find_r1stk(cur):\n"
        "    b0, b1, b2, b3 = ADJ1[cur]\n"
        "    r = stk_at(b0)\n"
        "    if r:\n"
        "        return r\n"
        "    r = stk_at(b1)\n"
        "    if r:\n"
        "        return r\n"
        "    r = stk_at(b2)\n"
        "    if r:\n"
        "        return r\n"
        "    return stk_at(b3)\n"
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

    tpl = f"""from __builtins__ import *
# 完整轮时间：4:03.110（2026-12-30 v15 Rust 固定 1–8 种子均值，8/8 全胜较 v14 省 1.416s；原版 C# seed 1 耗时 241.176s，省 1.476s）。

def lb_mushrooms_single():
    global q
    global idle
    global cur
    db_fn = DB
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
                init_z(IZ_H5)
                uncover_field()
                init_ready()
                field_quota = {q5}
                cur = 7
            elif rem_matches <= 24:
                bottom_z = get_pos_z() - 1
                init_z(IZ_B1_H5)
                uncover_b1()
                init_ready_b1()
                field_quota = rem_matches
                cur = 58
                stage = 1
                vis = VIS_B1
                acts = ACT_B1
            elif rem_matches <= 52:
                bottom_z = get_pos_z() - 1
                init_z(IZ_B2_H5)
                uncover_b12()
                init_ready_b2()
                field_quota = rem_matches
                cur = 12
                stage = 2
                vis = VIS_B2
                acts = ACT_B2
            else:
                init_z(IZ_H5)
                uncover_field()
                init_ready()
                field_quota = rem_matches
                cur = 7
        else:
            if rem_matches >= {q6}:
                init_z(IZ_H6)
                uncover_field()
                init_ready()
                field_quota = {q6}
                cur = 7
            elif rem_matches <= 32:
                bottom_z = get_pos_z() - 1
                init_z(IZ_B1_H6)
                uncover_b1()
                init_ready_b1()
                field_quota = rem_matches
                cur = 58
                stage = 1
                vis = VIS_B1
                acts = ACT_B1
            elif rem_matches <= 68:
                bottom_z = get_pos_z() - 1
                init_z(IZ_B2_H6)
                uncover_b12()
                init_ready_b2()
                field_quota = rem_matches
                cur = 12
                stage = 2
                vis = VIS_B2
                acts = ACT_B2
            else:
                init_z(IZ_H6)
                uncover_field()
                init_ready()
                field_quota = rem_matches
                cur = 7

        idle = 0
        scan_cur = 1
        q = q_tup[field_quota]

        while q:
            nxt = db_fn[cur]()
            if nxt:
                cur = nxt
                q, _ = q
                idle = 0
                continue
            if not q:
                break

            if not idle:
                se = stk_at(cur)
                if se:
                    _, sd, sdcf, siaf = se
                    push(sd)
                    oc = sdcf()
                    siaf(oc)
                    idle = 1
                    continue

            nxt = find_any_r(cur)
            if nxt:
                cur = nxt
                q, _ = q
                idle = 0
                continue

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
            se = stk_at(cur)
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
                        se = stk_at(a1)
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
        raise ValueError("蘑菇单机 v15 独立生成器不使用母版")
    return build_v15(params)
