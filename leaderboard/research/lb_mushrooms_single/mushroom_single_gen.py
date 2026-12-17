"""Code generator for lb_mushrooms_single wave5 prototypes:
- ms_single_v4a.py: World-#1 R1-intercept on `bda >= 2` + `pk=8` + 0t nested tuple counters (`pk`, `quota`) +
                    zero pop-reappend on `be` + static 0t `exec_r1bf(r1, ready)`.
- ms_single_v4b.py: v4a + Ring-2 bridge/fusion fallback when ready empty & r1 misses (`r2e=2`, cuts stk 264 -> 95!).
"""
import os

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

    # 0t nested tuple counter table Q_TUP[0..134] (135t startup total -> saves 1,875t of `quota -= 1`!)
    lines.append("Q_0 = None")
    for k in range(1, 135):
        lines.append(f"Q_{k} = (Q_{k - 1}, 0)")
    lines.append("Q_TUP = (" + ", ".join(f"Q_{k}" for k in range(135)) + ")")
    return "\n\n".join(lines)


def gen_routes_and_dist(include_ring2=False):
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
    r2_rows = ["RING2 = (", "    None,"]
    for a in CELLS:
        ax, ay = a % SIZE, a // SIZE
        deltas = [((b % SIZE - ax) % SIZE, (b // SIZE - ay) % SIZE) for b in CELLS]
        r_rows.append("    (None, " + ", ".join(f"rt_{dx}_{dy}" for dx, dy in deltas) + "),")
        d_rows.append("    (0, " + ", ".join(str(max(0, lengths[delta] - 1)) for delta in deltas) + "),")
        if include_ring2:
            # Prefer 4 diagonals first (higher hit prob), then 4 straight-2
            r2_cells = [b for b, delta in zip(CELLS, deltas) if lengths[delta] == 2]
            r2_rows.append("    (" + ", ".join(str(b) for b in r2_cells) + "),")
    r_rows.append(")")
    d_rows.append(")")
    out = [*funcs, "\n".join(r_rows), "\n".join(d_rows)]
    if include_ring2:
        r2_rows.append(")")
        out.append("\n".join(r2_rows))
    return "\n\n".join(out)


def gen_cell_ops_and_tuples(include_r2=False):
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
        if include_r2:
            lines.append(f"def gz_{a}():\n    return z{a}")

    lines.append("DAE = (" + ", ".join(f"dae_{a}" for a in CELLS) + ")")
    lines.append("DCUR = (" + ", ".join(f"dcur_{a}" for a in CELLS) + ")")
    lines.append("DCUR_AE = (" + ", ".join(f"dcur_ae_{a}" for a in CELLS) + ")")
    lines.append("GC = (" + ", ".join(f"gc_{a}" for a in CELLS) + ")")
    if include_r2:
        lines.append("GZ = (" + ", ".join(f"gz_{a}" for a in CELLS) + ")")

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


def gen_uncover_field():
    cur_uncov = {0, 1, 8, 2, 9, 16}
    read_done = {0}
    reads = [[] for _ in S25_WALK]
    for i, sc in enumerate(S25_WALK):
        if S25_DIG[i]:
            cur_uncov.update(NW4[sc])
        if sc not in read_done and sc in cur_uncov:
            read_done.add(sc)
        later_walk = set(S25_WALK[j] for j in range(i + 1, len(S25_WALK)))
        x, y = sc % SIZE, sc // SIZE
        for (dx, dy), dname in zip(STEPS, DIRECTIONS):
            nx, ny = x + dx, y + dy
            if 0 <= nx < SIZE and 0 <= ny < SIZE:
                nb = ny * SIZE + nx
                if nb in cur_uncov and nb not in read_done and nb not in later_walk:
                    reads[i].append((nb, dname))
                    read_done.add(nb)
    assert len(cur_uncov) == 64 and len(read_done) == 64

    step_dirs = [DIRECTIONS[ADJ[a].index(b)] for a, b in zip(S25_WALK, S25_WALK[1:])]
    body = ["def uncover_field():"]
    for i in range(1, 64):
        body.append(f"    global c{i}")
    for nb, dname in reads[0]:
        body.append(f"    c{nb} = measure({dname})")
    for i in range(1, len(S25_WALK)):
        sc = S25_WALK[i]
        body.append(f"    move({step_dirs[i - 1]})")
        if S25_DIG[i]:
            body.append("    dig()")
        body.append(f"    c{sc} = measure()")
        for nb, dname in reads[i]:
            body.append(f"    c{nb} = measure({dname})")
    return "\n".join(body)


def gen_init_ready():
    body = ["def init_ready(ready):"]
    for high, d, low in CUT_EDGES:
        body.append(f"    if c{high} == c{low}:")
        body.append(f"        ready.append(E_{eid(high, d)})")
    return "\n".join(body)


def gen_bf_db_r1bf(include_r2=False):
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

    if include_r2:
        funcs.append("BF = (" + ", ".join(f"bf_{a}" for a in CELLS) + ")")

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

    if include_r2:
        funcs.append(
            "def try_r2bf(cur, ready):\n"
            "    r2u = -1\n"
            "    rf_u = -1\n"
            "    for v in RING2[cur]:\n"
            "        if GZ[v]() > 1:\n"
            "            r = BF[v]()\n"
            "            if r:\n"
            "                if r[0] == 2:\n"
            "                    r2u = v\n"
            "                    r2b = r\n"
            "                    break\n"
            "                if rf_u < 0:\n"
            "                    rf_u = v\n"
            "                    rf_b = r\n"
            "    if r2u < 0:\n"
            "        if rf_u < 0:\n"
            "            return 0\n"
            "        r2u = rf_u\n"
            "        r2b = rf_b\n"
            "    kind, n1a, n2a, d1_dir, d2_dir, rtf = r2b\n"
            "    bm = n1a[r2u]\n"
            "    if GC[bm]() != GC[r2u]():\n"
            "        MOVE_ROUTE[cur][r2u + 1]()\n"
            "        bw = n2a[bm]\n"
            "        push(d1_dir)\n"
            "        DCUR_AE[r2u](ready)\n"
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
            "        MOVE_ROUTE[cur][r2u + 1]()\n"
            "        push(d1_dir)\n"
            "        DCUR[r2u]()\n"
            "        DAE[bm](d1_dir, ready)\n"
            "        return r2u + 1\n"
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

    funcs.append("STK = (None, " + ", ".join(f"stk_{a}" for a in CELLS) + ")")
    funcs.append("R1STK = (None, " + ", ".join(f"r1stk_{a}" for a in CELLS) + ")")
    return "\n\n".join(funcs)



MARKER = '#@mushroom_tables'


def generate(params, source):
    if params or source is None or source.splitlines().count(MARKER) != 1:
        raise ValueError('蘑菇单机母版须有唯一的生成标记，配方参数须为空')
    blocks = [
        gen_globals_and_inits(),
        gen_routes_and_dist(include_ring2=False),
        gen_cell_ops_and_tuples(include_r2=False),
        gen_uncover_field(),
        gen_init_ready(),
        gen_bf_db_r1bf(include_r2=False),
        gen_stk_and_r1stk(),
    ]
    return source.replace(MARKER, '\n\n'.join(blocks))
