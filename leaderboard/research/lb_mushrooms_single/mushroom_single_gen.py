"""Route B v2 generator: zero non-final-field overhead + refined Band1/Band2 thresholds + safe band expansion."""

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


def eid(cell, d_idx):
    return cell * 4 + d_idx


def move_axis(delta, pos_dir, neg_dir):
    if delta <= SIZE // 2:
        return [pos_dir] * delta
    return [neg_dir] * (SIZE - delta)


def gen_globals_and_inits():
    lines = ["c0 = -2"]
    for i in range(1, 64):
        lines.append(f"c{i} = -1")
    for i in range(64):
        lines.append(f"z{i} = 0")

    for name, zlist in (("init_z_h5", Z_H5), ("init_z_h6", Z_H6)):
        body = [f"def {name}():", "    global c0"]
        for i in range(64):
            body.append(f"    global z{i}")
        body.append("    c0 = -2")
        for i in range(64):
            body.append(f"    z{i} = {zlist[i]}")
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
        lines.append("\n".join(body))

    # Partial-mode visibility masks and active cell tuples (1-based indices)
    for name, active in (("VIS_B1", U1_ACTIVE), ("VIS_B2", U2_ACTIVE)):
        vals = ["0"] + ["1" if c in active else "0" for c in CELLS]
        lines.append(f"{name} = (" + ", ".join(vals) + ")")
    lines.append("ACT_B1 = (" + ", ".join(str(c + 1) for c in sorted(U1_ACTIVE - {0})) + ")")
    lines.append("ACT_B2 = (" + ", ".join(str(c + 1) for c in sorted(U2_ACTIVE - {0})) + ")")
    lines.append("ADJ1 = (None, " + ", ".join("(" + ", ".join(str(b + 1) for b in ADJ[c]) + ")" for c in CELLS) + ")")

    lines.append("Q_0 = None")
    for k in range(1, 135):
        lines.append(f"Q_{k} = (Q_{k - 1}, 0)")
    lines.append("Q_TUP = (" + ", ".join(f"Q_{k}" for k in range(135)) + ")")
    return "\n\n".join(lines)


def gen_routes_and_dist():
    funcs = []
    lengths = {}
    for dx in range(SIZE):
        for dy in range(SIZE):
            steps = move_axis(dx, "East", "West") + move_axis(dy, "North", "South")
            lengths[dx, dy] = len(steps)
            body = [f"    move({d})" for d in steps] if steps else ["    return"]
            funcs.append("\n".join([f"def rt_{dx}_{dy}():", *body]))
    r_rows = ["MOVE_ROUTE = (", "    None,"]
    d_rows = ["DIST_M1 = (", "    None,"]
    for a in CELLS:
        ax, ay = a % SIZE, a // SIZE
        deltas = [((b % SIZE - ax) % SIZE, (b // SIZE - ay) % SIZE) for b in CELLS]
        r_rows.append("    (None, " + ", ".join(f"rt_{dx}_{dy}" for dx, dy in deltas) + "),")
        d_rows.append("    (0, " + ", ".join(str(max(0, lengths[delta] - 1)) for delta in deltas) + "),")
    r_rows.append(")")
    d_rows.append(")")
    return "\n\n".join([*funcs, "\n".join(r_rows), "\n".join(d_rows)])


def gen_cell_ops_and_tuples():
    lines = []
    for i in range(4):
        lines.append(f"N{i} = (" + ", ".join(str(ADJ[c][i]) for c in CELLS) + ")")

    for a in CELLS:
        for i, b in enumerate(ADJ[a]):
            k = eid(a, i)
            lines.append(
                f"def v_{k}():\n"
                f"    if c{a} == c{b}:\n"
                f"        return z{a} > z{b}\n"
                f"    return False"
            )

    for a in CELLS:
        ae_b = [f"def ae_{a}(ready):"]
        for i, b in enumerate(ADJ[a]):
            opp = OPP_IDX[i]
            ae_b.append(f"    if c{b} == c{a}:")
            ae_b.append(f"        if z{a} > z{b}:")
            ae_b.append(f"            ready.append(E_{eid(a, i)})")
            ae_b.append(f"        elif z{b} > z{a}:")
            ae_b.append(f"            ready.append(E_{eid(b, opp)})")
        lines.append("\n".join(ae_b))

        lines.append(
            f"def dae_{a}(d, ready):\n"
            f"    global c{a}\n"
            f"    global z{a}\n"
            f"    z{a} -= 1\n"
            f"    if z{a}:\n"
            f"        c{a} = measure(d)\n"
            f"        ae_{a}(ready)\n"
            f"    else:\n"
            f"        c{a} = -1"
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
            f"        c{a} = -1\n"
            f"    return oc"
        )

        lines.append(
            f"def dcur_ae_{a}(ready):\n"
            f"    global c{a}\n"
            f"    global z{a}\n"
            f"    z{a} -= 1\n"
            f"    if z{a}:\n"
            f"        c{a} = measure()\n"
            f"        ae_{a}(ready)\n"
            f"    else:\n"
            f"        c{a} = -1"
        )

        lines.append(
            f"def inc_ae_{a}(col, ready):\n"
            f"    global c{a}\n"
            f"    global z{a}\n"
            f"    z{a} += 1\n"
            f"    c{a} = col\n"
            f"    ae_{a}(ready)"
        )

        lines.append(f"def gc_{a}():\n    return c{a}")

    lines.append("DAE = (" + ", ".join(f"dae_{a}" for a in CELLS) + ")")
    lines.append("DCUR = (" + ", ".join(f"dcur_{a}" for a in CELLS) + ")")
    lines.append("DCUR_AE = (" + ", ".join(f"dcur_ae_{a}" for a in CELLS) + ")")
    lines.append("GC = (" + ", ".join(f"gc_{a}" for a in CELLS) + ")")

    for a in CELLS:
        for i, b in enumerate(ADJ[a]):
            k = eid(a, i)
            d = DIRECTIONS[i]
            opp = DIRECTIONS[OPP_IDX[i]]
            lines.append(f"E_{k} = ({a + 1}, {d}, v_{k}, dcur_{a}, dae_{b}, inc_ae_{b})")
            lines.append(f"R_{k} = ({d}, {opp}, dcur_{b}, {b + 1})")

    for c in range(16):
        d1 = c // 4
        d2 = c % 4
        dx = (STEPS[d1][0] + STEPS[d2][0]) % SIZE
        dy = (STEPS[d1][1] + STEPS[d2][1]) % SIZE
        lines.append(f"B_{c} = (2, N{d1}, N{d2}, {DIRECTIONS[d1]}, {DIRECTIONS[d2]}, None)")
        lines.append(f"B_{16 + c} = (3, N{d1}, N{d2}, {DIRECTIONS[d1]}, {DIRECTIONS[OPP_IDX[d2]]}, rt_{dx}_{dy})")
    return "\n".join(lines)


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
    assert read_done == active_set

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
    assert read_done == next_active

    step_dirs = [DIRECTIONS[ADJ[a].index(b)] for a, b in zip(walk, walk[1:])]
    body = [f"def {func_name}(bottom_z, h, ready):"]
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
        body.append(f"    ae_{c}(ready)")
    return "\n".join(body)


def gen_uncover_fields():
    f_full = _gen_walk_uncover("uncover_field", len(S25_WALK), U3_RAW)
    f_b1 = _gen_walk_uncover("uncover_b1", B1_END, U1_ACTIVE)
    f_b12 = _gen_walk_uncover("uncover_b12", B2_END, U2_ACTIVE)
    dep_b2 = {3: (2,)}
    dep_b3 = {4: (3,)}
    for y in range(2, 8):
        dep_b3[y * 8 + 5] = (y * 8 + 4,)
    e_b2 = _gen_expand_band("expand_b2", B1_END, B2_END, U1_ACTIVE, U2_ACTIVE, dep_b2)
    e_b3 = _gen_expand_band("expand_b3", B2_END, len(S25_WALK), U2_ACTIVE, U3_RAW, dep_b3)
    return "\n\n".join([f_full, f_b1, f_b12, e_b2, e_b3])


def gen_init_readies():
    parts = []
    for name, edges in (("init_ready", CUT_EDGES), ("init_ready_b1", CUT_B1), ("init_ready_b2", CUT_B2)):
        body = [f"def {name}(ready):"]
        for high, d, low in edges:
            body.append(f"    if c{high} == c{low}:")
            body.append(f"        ready.append(E_{eid(high, d)})")
        parts.append("\n".join(body))
    return "\n\n".join(parts)


def gen_bf_db_r1bf():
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
        "def exec_bf(a, r, dcaef, ready):\n"
        "    kind, n1a, n2a, d1_dir, d2_dir, rtf = r\n"
        "    bm = n1a[a]\n"
        "    bw = n2a[bm]\n"
        "    push(d1_dir)\n"
        "    dcaef(ready)\n"
        "    if kind == 2:\n"
        "        move(d1_dir)\n"
        "        push(d2_dir)\n"
        "        DAE[bw](d2_dir, ready)\n"
        "        return bm + 1\n"
        "    rtf()\n"
        "    push(d2_dir)\n"
        "    DCUR[bw]()\n"
        "    return bw + 1"
    )

    funcs.append(
        "def exec_r1bf(r1, ready):\n"
        "    r1u, r1md, r1b = r1\n"
        "    kind, n1a, n2a, d1_dir, d2_dir, rtf = r1b\n"
        "    bm = n1a[r1u]\n"
        "    if GC[bm]() != GC[r1u]():\n"
        "        move(r1md)\n"
        "        bw = n2a[bm]\n"
        "        push(d1_dir)\n"
        "        DCUR_AE[r1u](ready)\n"
        "        if kind == 2:\n"
        "            move(d1_dir)\n"
        "            push(d2_dir)\n"
        "            DAE[bw](d2_dir, ready)\n"
        "            return bm + 1\n"
        "        rtf()\n"
        "        push(d2_dir)\n"
        "        DCUR[bw]()\n"
        "        return bw + 1\n"
        "    if kind == 2:\n"
        "        move(r1md)\n"
        "        push(d1_dir)\n"
        "        DCUR[r1u]()\n"
        "        DAE[bm](d1_dir, ready)\n"
        "        return r1u + 1\n"
        "    return 0"
    )

    for a in CELLS:
        body = [f"def db_{a}(ready):", "    rev = None"]
        for i, b in enumerate(ADJ[a]):
            d = DIRECTIONS[i]
            body.append(f"    if c{b} == c{a}:")
            body.append(f"        if z{b} < z{a}:")
            body.append(f"            push({d})")
            body.append(f"            dcur_{a}()")
            body.append(f"            dae_{b}({d}, ready)")
            body.append(f"            return {a + 1}")
            body.append("        if not rev:")
            body.append(f"            if z{b} > z{a}:")
            body.append(f"                rev = R_{eid(a, i)}")
        body.append("    if rev:")
        body.append("        rd, rbd, dcb, b1 = rev")
        body.append("        move(rd)")
        body.append("        push(rbd)")
        body.append("        dcb()")
        body.append(f"        dae_{a}(rbd, ready)")
        body.append("        return b1")
        body.append(f"    if z{a} > 1:")
        body.append(f"        r = bf_{a}()")
        body.append("        if r:")
        body.append(f"            return exec_bf({a}, r, dcur_ae_{a}, ready)")
        body.append("    return 0")
        funcs.append("\n".join(body))

    for a in CELLS:
        body = [f"def r1bf_{a}():", "    rf = None"]
        for i, nb in enumerate(ADJ[a]):
            dname = DIRECTIONS[i]
            body.append(f"    if z{nb} > 1:")
            body.append(f"        r = bf_{nb}()")
            body.append("        if r:")
            body.append("            if r[0] == 2:")
            body.append(f"                return ({nb}, {dname}, r)")
            body.append("            if not rf:")
            body.append(f"                rf = ({nb}, {dname}, r)")
        body.append("    return rf")
        funcs.append("\n".join(body))

    funcs.append("DB = (None, " + ", ".join(f"db_{a}" for a in CELLS) + ")")
    funcs.append("R1BF = (None, " + ", ".join(f"r1bf_{a}" for a in CELLS) + ")")
    return "\n\n".join(funcs)


def gen_stk_and_r1stk():
    funcs = []
    # ZERO overhead on stk_a() — identical to baseline!
    for a in CELLS:
        body = [f"def stk_{a}():", f"    if z{a} < 2:", "        return None", f"    bz = z{a}", "    be = None"]
        for i, b in enumerate(ADJ[a]):
            body.append(f"    if z{b} < bz:")
            if b == 0:
                body.append("        if z0 >= 0:")
                body.append("            bz = z0")
                body.append(f"            be = E_{eid(a, i)}")
            else:
                body.append(f"        bz = z{b}")
                body.append(f"        be = E_{eid(a, i)}")
        body.append("    return be")
        funcs.append("\n".join(body))

    for a in CELLS:
        body = [f"def r1stk_{a}():"]
        for nb in ADJ[a]:
            body.append(f"    r = stk_{nb}()")
            body.append("    if r:")
            body.append("        return r")
        body.append("    return None")
        funcs.append("\n".join(body))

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
    funcs.append("R1STK = (None, " + ", ".join(f"r1stk_{a}" for a in CELLS) + ")")
    return "\n\n".join(funcs)


MARKER = "#@mushroom_tables"


def generate(params, source):
    if params or source is None or source.splitlines().count(MARKER) != 1:
        raise ValueError("template requires unique marker and empty params")
    blocks = [
        gen_globals_and_inits(),
        gen_routes_and_dist(),
        gen_cell_ops_and_tuples(),
        gen_uncover_fields(),
        gen_init_readies(),
        gen_bf_db_r1bf(),
        gen_stk_and_r1stk(),
    ]
    return source.replace(MARKER, "\n\n".join(blocks))


if __name__ == "__main__":
    import pathlib
    base_dir = pathlib.Path(__file__).resolve().parent
    src = (base_dir / "tpl_b2.py").read_text(encoding="utf-8")
    out = generate({}, src)
    (base_dir / "cand_b2.py").write_text(out, encoding="utf-8", newline="\n")
    print("Generated cand_b2.py, lines:", len(out.splitlines()))
