"""
Generator for lb_mushrooms.py (v14) — Shared entry shafts — Interior-Gravity High-Z Stack + Ring-2/3 BF Recovery + Horizontal 12-Dig 5x6 + Strict K=7!

Inherited v13 upgrades over v12 (1:16.537 sim, K=8, 89,382 native AST):
  1. INTERIOR-GRAVITY HIGH-Z IDLE STACKING (`T42_ADJ` full distance/interior-weighted order, `w=1.2` + interior-sink `stk42` + max-z>=4 selection):
     - Replaces raster `scan_cur` with distance-and-interior-weighted `T42_ADJ[cur]` (prioritizing degree-4 interior core cells over dead borders/corners).
     - Orders `stk42` target directions toward interior hubs and returns `z{a}` so Step 5 preferentially stacks high (`z>=4`, else `z==3`, else `z==2`) interior cells, eliminating flat-plateau deadlocks.
     - Removes the 1-shot `not idle` cap on local `bda>=2` gamble stacks.
  2. RING-2/3 `bf` MATCH RECOVERY (`T42_BFR` + `exec_bf_at`) & `z >= 1` EMPTY-COLUMN FUSION:
     - After local `stk_fn[cur]()` misses when `ready`/`r1bf` are empty, scans Ring-2/3 cells for guaranteed `bf42` bridge/fusion matches before walking to blind stack, slashing blind stack pushes.
     - Relaxes `db42`/`r1bf42` guard from `z > 1` to `if z:` so late-game `z == 1` mushrooms can fuse across `z == 0` empty columns.
  3. HORIZONTAL 12-DIG `5x6` UNCOVER + COLUMN-2 READ DEDUP:
     - Rotates all 12 `5x6` blocks to horizontal dual-spines (`r0=1, r1=4`), cutting uncover cost from 13 digs + 12 moves down to 12 digs + 11 moves (-12 digs/-12 moves per field) and deduplicates shared column-2 reads on `5x7`.
  4. STRICT `K = 7` LIVE YIELD-GATED EXIT (`~34,286` mush/field, `idle_cap = 48`):
     - High late-field efficiency from (1)-(3) unlocks clean 7-field completion, saving a full field of probing, commuting, and uncovering while lowering worst-case variance and staying under ~88k native AST.
"""

SIZE = 32
W = 6
H = 7
NCELLS = W * H  # 42
DIRECTIONS = ("North", "East", "South", "West")
STEPS = ((0, 1), (1, 0), (0, -1), (-1, 0))
OPP_IDX = (2, 3, 0, 1)
NEAR_W_INT = 1.2
BF_MAX_RING = 3


def world_delta(v):
    return v if v <= SIZE // 2 else v - SIZE


def build_near_square_tiling():
    """Tiling C: 12x(6x5/6) + 20x(5x6/7) = 32 near-square blocks; 5x6 uses horizontal 12-dig spines!"""
    Y5 = ((0, 6), (6, 6), (12, 7), (19, 7), (26, 6))
    Y6 = ((0, 5), (5, 5), (10, 6), (16, 6), (22, 5), (27, 5))
    strips = [
        (0, 5, Y5),
        (5, 5, Y5),
        (10, 6, Y6),
        (16, 6, Y6),
        (22, 5, Y5),
        (27, 5, Y5),
    ]
    items = []
    cov = set()
    for bx, gw, ys_spec in strips:
        for by, gh in ys_spec:
            for dx in range(gw):
                for dy in range(gh):
                    pt = ((bx + dx) % SIZE, (by + dy) % SIZE)
                    if pt in cov:
                        raise ValueError(f"Overlap at {pt}")
                    cov.add(pt)
            if gw == 5 and gh == 6:
                best = (999, 1, 4, False)
                for ra, rb in ((1, 4), (4, 1)):
                    for st in (False, True):
                        ex_ = (bx + (gw - 1 if st else 0)) % SIZE
                        ey_ = (by + ra) % SIZE
                        cd = abs(world_delta(ex_)) + abs(world_delta(ey_))
                        if cd < best[0]:
                            best = (cd, ra, rb, st)
                cd, p0, p1, st = best
                ex = (bx + (gw - 1 if st else 0)) % SIZE
                ey = (by + p0) % SIZE
                items.append((cd, bx, by, gw, gh, ex, ey, p0, p1, st, True))
            else:
                cols = (1, 3) if gw == 5 else (1, 4)
                best = (999, cols[0], cols[1], False)
                for ca, cb in ((cols[0], cols[1]), (cols[1], cols[0])):
                    for st in (False, True):
                        ey_ = (by + (gh - 1 if st else 0)) % SIZE
                        cd = abs(world_delta((bx + ca) % SIZE)) + abs(world_delta(ey_))
                        if cd < best[0]:
                            best = (cd, ca, cb, st)
                cd, p0, p1, st = best
                ex = (bx + p0) % SIZE
                ey = (by + (gh - 1 if st else 0)) % SIZE
                items.append((cd, bx, by, gw, gh, ex, ey, p0, p1, st, False))
    if len(cov) != 1024 or len(items) != 32:
        raise ValueError(f"Covered {len(cov)} cells with {len(items)} blocks")
    items.sort()
    return items


BLOCKS = build_near_square_tiling()
BLOCK0_IDX = [i for i, it in enumerate(BLOCKS) if it[1] == 0 and it[2] == 0][0]


def build_slot_block_pairs():
    """Match Recycled Jackhammer departure times to block commute (farthest -> earliest depart!)."""
    order_slots = [0, 10, 9, 8, 7, 6, 11, 12, 13, 14, 15, 5, 4, 3, 2, 1]
    blk_ranked = []
    for i, it in enumerate(BLOCKS):
        cd, _, _, gw, gh = it[:5]
        is_b0 = 1 if i == BLOCK0_IDX else 0
        blk_ranked.append((-is_b0, cd, gw * gh, i))
    blk_ranked.sort(reverse=True)
    ranked_ids = [x[3] for x in blk_ranked]
    assert ranked_ids[-1] == BLOCK0_IDX

    b1 = [0] * 16
    b2 = [0] * 16
    for rank, slot in enumerate(order_slots):
        b1[slot] = ranked_ids[rank * 2]
        b2[slot] = ranked_ids[rank * 2 + 1]
    assert sorted(b1 + b2) == list(range(32))
    return b1, b2


SLOT_B1, SLOT_B2 = build_slot_block_pairs()
def shared_entries():
    by_origin = {item[1:3]: i for i, item in enumerate(BLOCKS)}
    pairs = []
    for i, block in enumerate(BLOCKS):
        _, bx, by, gw, gh, ex, ey, p0, p1, _, horizontal = block
        if horizontal:
            if bx not in (0, 22) or (bx, by) == (0, 0):
                continue
            j = by_origin[bx + gw, by]
            first, second = (bx + gw - 1, ey), (bx + gw, ey)
        else:
            if by not in (0, 12, 22, 10):
                continue
            j = by_origin[bx, by + gh]
            first, second = (ex, by + gh - 1), (ex, by + gh)
        assert BLOCKS[j][3:5] == (gw, gh) and BLOCKS[j][7:9] == (p0, p1)
        assert sum(abs(a - b) for a, b in zip(first, second)) == 1
        choices = []
        for idx, point, st in ((i, first, True), (j, second, False)):
            assert (gw, gh, p0, p1, st, horizontal) in {b[3:5] + b[7:] for b in BLOCKS}
            choices.append((sum(abs(world_delta(k)) for k in point), idx, point, st))
        (dist, a, point, st_a), (_, b, _, st_b) = sorted(choices)
        direction = ('East' if horizontal else 'North') if a == i else ('West' if horizontal else 'South')
        depth = {(5, 6): 3, (6, 5): 3, (5, 7): 5, (6, 6): 6}[gw, gh]
        pairs.append((dist, gw * gh, a, b, point, st_a, st_b, direction, depth))
    assert sorted([v for pair in pairs for v in pair[2:4]] + [BLOCK0_IDX, by_origin[5, 0]]) == list(range(32))
    return sorted(pairs, reverse=True), by_origin[5, 0]


def shared_tables():
    pairs, partner = shared_entries()
    rows = [None] * 16
    rows[1] = f'({partner}, {BLOCK0_IDX}, -99, None, None, None, None)'
    routes = []
    for slot, pair in zip([0, 10, 9, 8, 7, 6, 11, 12, 13, 14, 15, 5, 4, 3, 2], pairs):
        dist, area, a, b, point, st_a, st_b, direction, depth = pair
        gw, gh = BLOCKS[a][3:5]
        p0, p1, _, horizontal = BLOCKS[a][7:]
        prefix = f"unc_{'h' if horizontal else 'v'}_{gw}x{gh}_{p0}_{p1}_"
        routes.append(route_fn(f'seam_{slot}', *map(world_delta, point)))
        rows[slot] = f'({a}, {b}, -{depth}, seam_{slot}, {direction}, {prefix}{int(st_a)}, {prefix}{int(st_b)})'
    return '\n\n'.join(routes) + '\n\nSEAMS = (\n    ' + ',\n    '.join(rows) + '\n)'




def build_adj_42():
    res = []
    for c in range(NCELLS):
        x, y = c % W, c // W
        row = []
        for d, (dx, dy) in enumerate(STEPS):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H:
                row.append((d, ny * W + nx))
        res.append(tuple(row))
    return res


ADJ42 = build_adj_42()


def cell_interior_rank(c):
    x, y = c % W, c // W
    ix = 2 if 1 <= x <= 3 else (1 if x == 4 else 0)
    iy = 2 if 1 <= y <= 3 else (1 if y == 4 else 0)
    in_core = 1 if (x < 5 and y < 5) else 0
    return (in_core, ix + iy)


def adj_interior_ordered(a):
    row = list(ADJ42[a])
    row.sort(key=lambda db: (-cell_interior_rank(db[1])[0], -cell_interior_rank(db[1])[1]))
    return row


def is_maskable(cell):
    return (cell % W == 5) or (cell // W >= 5)


def fmt_tuple_2d_expr(rows, indent="        ", pad_first=None):
    lines = ["("]
    if pad_first is not None:
        lines.append(f"{indent}{pad_first},")
    for row in rows:
        inner = ", ".join(map(str, row))
        lines.append(f"{indent}({inner})," if len(row) != 1 else f"{indent}({inner},),")
    lines.append(indent[:-4] + ")")
    return "\n".join(lines)


def fmt_tuple_1d_expr(items):
    return "(" + ", ".join(map(str, items)) + ")"


def route_fn(name, dx, dy):
    steps = ["East" if dx > 0 else "West"] * abs(dx) + ["North" if dy > 0 else "South"] * abs(dy)
    body = [f"    move({d})" for d in steps] or ["    return"]
    return "\n".join((f"def {name}():", *body))


def dname(dx, dy):
    nx = f"p{dx}" if dx >= 0 else f"m{-dx}"
    ny = f"p{dy}" if dy >= 0 else f"m{-dy}"
    return f"d_{nx}_{ny}"


def gen_globals_and_shared_ops():
    """85 native scalar globals (BOT, c0..c41, z0..z41) + dcur/gc/sc + fp + exec_bf + exec_r1bf + exec_bf_at!"""
    lines = ["BOT = 0"]
    for i in range(NCELLS):
        lines.append(f"c{i} = -1")
    for i in range(NCELLS):
        lines.append(f"z{i} = 0")
    for a in range(NCELLS):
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
        lines.append(f"def gc_{a}():\n    return c{a}")
        lines.append(
            f"def sc_{a}(rz, mc):\n"
            f"    global c{a}\n"
            f"    global z{a}\n"
            f"    z{a} = rz\n"
            f"    c{a} = mc"
        )

    lines.append(
        "def get_sc_table():\n"
        f"    return {fmt_tuple_1d_expr(['None'] + [f'sc_{i}' for i in range(NCELLS)])}"
    )
    lines.append(
        "def fix_nc(a1, rz):\n"
        "    sc_t = get_sc_table()\n"
        "    if rz > 0:\n"
        "        sc_t[a1](9999, -3 - a1)\n"
        "    else:\n"
        "        sc_t[a1](0, -1)"
    )
    lines.append(
        "def fp(a1, b1, d):\n"
        "    sc_t = get_sc_table()\n"
        "    rz = get_pos_z() - BOT\n"
        "    mc = None\n"
        "    if rz > 0:\n"
        "        mc = measure()\n"
        "    if mc != None:\n"
        "        sc_t[a1](rz, mc)\n"
        "    elif rz > 0:\n"
        "        sc_t[a1](9999, -3 - a1)\n"
        "    else:\n"
        "        sc_t[a1](0, -1)\n"
        "    rz = get_pos_z(d) - BOT\n"
        "    mc = None\n"
        "    if rz > 0:\n"
        "        mc = measure(d)\n"
        "    if mc != None:\n"
        "        sc_t[b1](rz, mc)\n"
        "    elif rz > 0:\n"
        "        sc_t[b1](9999, -3 - b1)\n"
        "    else:\n"
        "        sc_t[b1](0, -1)"
    )

    lines.append(
        "def exec_bf(a1, r, dcaef, ready):\n"
        "    kind, nxt1, oth1, d1_dir, d2_dir, fn2, aux, _ = r\n"
        "    if not push(d1_dir):\n"
        "        if kind == 2:\n"
        "            fp(a1, nxt1, d1_dir)\n"
        "        else:\n"
        "            fp(a1, oth1, d1_dir)\n"
        "        return a1\n"
        "    dcaef(ready)\n"
        "    if kind == 2:\n"
        "        move(d1_dir)\n"
        "        if push(d2_dir):\n"
        "            fn2(d2_dir, ready)\n"
        "        else:\n"
        "            fp(nxt1, oth1, d2_dir)\n"
        "        return nxt1\n"
        "    aux()\n"
        "    if push(d2_dir):\n"
        "        fn2()\n"
        "    else:\n"
        "        fp(nxt1, oth1, d2_dir)\n"
        "    return nxt1"
    )

    lines.append(
        "def exec_r1bf(r1, ready):\n"
        "    r1u1, r1md, r1b, gcu, dcu, dcaeu = r1\n"
        "    kind, nxt1, oth1, d1_dir, d2_dir, fn2, aux, aux2 = r1b\n"
        "    if kind == 2:\n"
        "        if aux() != gcu():\n"
        "            move(r1md)\n"
        "            if not push(d1_dir):\n"
        "                fp(r1u1, nxt1, d1_dir)\n"
        "                return r1u1\n"
        "            dcaeu(ready)\n"
        "            move(d1_dir)\n"
        "            if push(d2_dir):\n"
        "                fn2(d2_dir, ready)\n"
        "            else:\n"
        "                fp(nxt1, oth1, d2_dir)\n"
        "            return nxt1\n"
        "        move(r1md)\n"
        "        if push(d1_dir):\n"
        "            dcu()\n"
        "            aux2(d1_dir, ready)\n"
        "        else:\n"
        "            fp(r1u1, nxt1, d1_dir)\n"
        "        return r1u1\n"
        "    if aux2() != gcu():\n"
        "        move(r1md)\n"
        "        if not push(d1_dir):\n"
        "            fp(r1u1, oth1, d1_dir)\n"
        "            return r1u1\n"
        "        dcaeu(ready)\n"
        "        aux()\n"
        "        if push(d2_dir):\n"
        "            fn2()\n"
        "        else:\n"
        "            fp(nxt1, oth1, d2_dir)\n"
        "        return nxt1\n"
        "    return 0"
    )

    lines.append(
        "def exec_bf_at(cur, u1, r, routes, gcu, dcu, dcaeu, ready):\n"
        "    kind, nxt1, oth1, d1_dir, d2_dir, fn2, aux, aux2 = r\n"
        "    routes[cur][u1]()\n"
        "    if kind == 2:\n"
        "        if aux() != gcu():\n"
        "            if not push(d1_dir):\n"
        "                fp(u1, nxt1, d1_dir)\n"
        "                return u1\n"
        "            dcaeu(ready)\n"
        "            move(d1_dir)\n"
        "            if push(d2_dir):\n"
        "                fn2(d2_dir, ready)\n"
        "            else:\n"
        "                fp(nxt1, oth1, d2_dir)\n"
        "            return nxt1\n"
        "        if push(d1_dir):\n"
        "            dcu()\n"
        "            aux2(d1_dir, ready)\n"
        "        else:\n"
        "            fp(u1, nxt1, d1_dir)\n"
        "        return u1\n"
        "    if aux2() != gcu():\n"
        "        if not push(d1_dir):\n"
        "            fp(u1, oth1, d1_dir)\n"
        "            return u1\n"
        "        dcaeu(ready)\n"
        "        aux()\n"
        "        if push(d2_dir):\n"
        "            fn2()\n"
        "        else:\n"
        "            fp(nxt1, oth1, d2_dir)\n"
        "        return nxt1\n"
        "    return u1"
    )
    return "\n\n".join(lines)


def gen_route_defs():
    funcs = []
    for i, item in enumerate(BLOCKS):
        ex, ey = item[5], item[6]
        funcs.append(route_fn(f"w_{i}", world_delta(ex), world_delta(ey)))
    for dx in range(-(W - 1), W):
        for dy in range(-(H - 1), H):
            funcs.append(route_fn(dname(dx, dy), dx, dy))
    return "\n\n".join(funcs)


def gen_engine_42():
    funcs = []

    # 1. Edge validators v42_{a}_{d}()
    for a in range(NCELLS):
        for d, b in ADJ42[a]:
            funcs.append(
                f"def v42_{a}_{d}():\n"
                f"    if c{a} == c{b}:\n"
                f"        return z{a} > z{b}\n"
                f"    return False"
            )

    # 2. ae42 (6-tuple ready!), dae42, dcur_ae42, inc_ae42
    for a in range(NCELLS):
        ae_b = [f"def ae42_{a}(ready):"]
        for d, b in ADJ42[a]:
            opp = OPP_IDX[d]
            ae_b.append(f"    if c{b} == c{a}:")
            ae_b.append(f"        if z{a} > z{b}:")
            ae_b.append(f"            ready.append(({a + 1}, {b + 1}, {DIRECTIONS[d]}, v42_{a}_{d}, dcur_{a}, dae42_{b}))")
            ae_b.append(f"        elif z{b} > z{a}:")
            ae_b.append(f"            ready.append(({b + 1}, {a + 1}, {DIRECTIONS[opp]}, v42_{b}_{opp}, dcur_{b}, dae42_{a}))")
        funcs.append("\n".join(ae_b))

        funcs.append(
            f"def dae42_{a}(d, ready):\n"
            f"    global c{a}\n"
            f"    global z{a}\n"
            f"    z{a} -= 1\n"
            f"    if z{a}:\n"
            f"        c{a} = measure(d)\n"
            f"        ae42_{a}(ready)\n"
            f"    else:\n"
            f"        c{a} = -1"
        )
        funcs.append(
            f"def dcur_ae42_{a}(ready):\n"
            f"    global c{a}\n"
            f"    global z{a}\n"
            f"    z{a} -= 1\n"
            f"    if z{a}:\n"
            f"        c{a} = measure()\n"
            f"        ae42_{a}(ready)\n"
            f"    else:\n"
            f"        c{a} = -1"
        )
        funcs.append(
            f"def inc_ae42_{a}(col, ready):\n"
            f"    global c{a}\n"
            f"    global z{a}\n"
            f"    z{a} += 1\n"
            f"    c{a} = col\n"
            f"    ae42_{a}(ready)"
        )

    # 3. bf42 (w-first, diag-first!)
    for a in range(NCELLS):
        ax, ay = a % W, a // W
        by_w = {}
        for d1, m in ADJ42[a]:
            for d2, tw in ADJ42[m]:
                if tw == a:
                    continue
                by_w.setdefault(tw, []).append((d1, m, d2))
        diags = [(tw, ps) for tw, ps in by_w.items() if len(ps) == 2]
        strs = [(tw, ps) for tw, ps in by_w.items() if len(ps) == 1]
        body = [f"def bf42_{a}():", "    fus = None"]
        for tw, paths in diags + strs:
            wx, wy = tw % W, tw // W
            rtf = dname(wx - ax, wy - ay)
            body.append(f"    if c{tw} == c{a}:")
            for d1, m, d2 in paths:
                body.append(f"        if z{m} < z{a}:")
                body.append(f"            if z{tw} <= z{m}:")
                body.append(f"                return (2, {m + 1}, {tw + 1}, {DIRECTIONS[d1]}, {DIRECTIONS[d2]}, dae42_{tw}, gc_{m}, dae42_{m})")
                body.append("            if not fus:")
                body.append(f"                if z{tw} >= z{m} + 2:")
                body.append(f"                    fus = (3, {tw + 1}, {m + 1}, {DIRECTIONS[d1]}, {DIRECTIONS[OPP_IDX[d2]]}, dcur_{tw}, {rtf}, gc_{m})")
        body.append("    return fus")
        funcs.append("\n".join(body))

    # 4. 1-arg self-healing static-executing db42_{a}(ready) (z >= 1 fusion across empty columns!)
    for a in range(NCELLS):
        body = [f"def db42_{a}(ready):", "    rev = None"]
        for d, b in ADJ42[a]:
            opp = OPP_IDX[d]
            body.append(f"    if c{b} == c{a}:")
            body.append(f"        if z{b} < z{a}:")
            body.append(f"            if push({DIRECTIONS[d]}):")
            body.append(f"                dcur_{a}()")
            body.append(f"                dae42_{b}({DIRECTIONS[d]}, ready)")
            body.append("            else:")
            body.append(f"                fp({a + 1}, {b + 1}, {DIRECTIONS[d]})")
            body.append(f"            return {a + 1}")
            body.append("        if not rev:")
            body.append(f"            if z{b} > z{a}:")
            body.append(f"                rev = ({DIRECTIONS[d]}, {DIRECTIONS[opp]}, dcur_{b}, {b + 1})")
        body.append("    if rev:")
        body.append("        rd, rbd, dcb, b1 = rev")
        body.append("        move(rd)")
        body.append("        if push(rbd):")
        body.append("            dcb()")
        body.append(f"            dae42_{a}(rbd, ready)")
        body.append("        else:")
        body.append(f"            fp(b1, {a + 1}, rbd)")
        body.append("        return b1")
        body.append(f"    if z{a}:")
        body.append(f"        r = bf42_{a}()")
        body.append("        if r:")
        body.append(f"            return exec_bf({a + 1}, r, dcur_ae42_{a}, ready)")
        body.append("    return 0")
        funcs.append("\n".join(body))

    # 5. Static 0t r1bf42_{a}() (z >= 1 fusion, guards maskable col-5 / row-5..6 cells with `z < 99`)
    for a in range(NCELLS):
        body = [f"def r1bf42_{a}():", "    fus = None"]
        for d, nb in ADJ42[a]:
            if is_maskable(nb):
                body.append(f"    if z{nb}:")
                body.append(f"        if z{nb} < 99:")
                body.append(f"            r = bf42_{nb}()")
                body.append("            if r:")
                body.append(f"                t = ({nb + 1}, {DIRECTIONS[d]}, r, gc_{nb}, dcur_{nb}, dcur_ae42_{nb})")
                body.append("                if r[0] == 2:")
                body.append("                    return t")
                body.append("                if not fus:")
                body.append("                    fus = t")
            else:
                body.append(f"    if z{nb}:")
                body.append(f"        r = bf42_{nb}()")
                body.append("        if r:")
                body.append(f"            t = ({nb + 1}, {DIRECTIONS[d]}, r, gc_{nb}, dcur_{nb}, dcur_ae42_{nb})")
                body.append("            if r[0] == 2:")
                body.append("                return t")
                body.append("            if not fus:")
                body.append("                fus = t")
        body.append("    return fus")
        funcs.append("\n".join(body))

    # 6. stk42_{a}(): interior-sink tie-breaking + returns z{a} for high-z(>=4) idle selection!
    for a in range(NCELLS):
        body = [
            f"def stk42_{a}():",
            f"    if z{a} < 2:",
            "        return None",
            f"    if z{a} > 99:",
            "        return None",
            f"    bz = z{a}",
            "    be = None",
        ]
        for d, b in adj_interior_ordered(a):
            body.append(f"    if z{b} < bz:")
            body.append(f"        bz = z{b}")
            body.append(f"        be = ({a + 1}, {b + 1}, {DIRECTIONS[d]}, dcur_{a}, inc_ae42_{b}, z{a})")
        body.append("    return be")
        funcs.append("\n".join(body))

    return "\n\n".join(funcs)


def emit_uncover(fn_name, gw, gh, p0, p1, st, is_h):
    """Emit dual-spine bridge uncover (horizontal 12-dig for 5x6; vertical with col-2 dedup for 5x7/6x5/6x6)."""
    body = [f"def {fn_name}(top, bottom, ready):"]
    for i in range(NCELLS):
        body.append(f"    global c{i}")
    for i in range(NCELLS):
        body.append(f"    global z{i}")

    for idx in range(NCELLS):
        x, y = idx % W, idx // W
        if x >= gw or y >= gh:
            body.append(f"    z{idx} = 9999")
            body.append(f"    c{idx} = {-3 - (idx + 1)}")

    def emit_read_cell(cell_idx, d_str):
        body.append(f"    z{cell_idx} = get_pos_z({d_str}) - bottom" if d_str else f"    z{cell_idx} = get_pos_z() - bottom")
        body.append(f"    c{cell_idx} = measure({d_str})" if d_str else f"    c{cell_idx} = measure()")
        body.append(f"    if c{cell_idx} == None:")
        body.append(f"        fix_nc({cell_idx + 1}, z{cell_idx})")

    if is_h:
        xs = list(range(gw - 1, -1, -1)) if st else list(range(gw))
        hdir1 = "West" if st else "East"
        hdir2 = "East" if st else "West"
        vdir = "North" if p1 > p0 else "South"
        step_y = 1 if p1 > p0 else -1

        for idx, x in enumerate(xs):
            if idx > 0:
                body.append(f"    move({hdir1})")
                body.append("    dig()")
            body.append("    while get_pos_z() >= top:")
            body.append("        dig()")
            sc = p0 * W + x
            emit_read_cell(sc, "")
            emit_read_cell(sc - W, "South")
            emit_read_cell(sc + W, "North")

        x_turn = xs[-1]
        cy = p0
        while cy != p1:
            cy += step_y
            body.append(f"    move({vdir})")
            body.append("    dig()")
            body.append("    while get_pos_z() >= top:")
            body.append("        dig()")
            sc = cy * W + x_turn
            emit_read_cell(sc, "")
            if cy == p1:
                emit_read_cell(sc - W, "South")
                emit_read_cell(sc + W, "North")

        for idx, x in enumerate(reversed(xs)):
            if idx == 0:
                continue
            body.append(f"    move({hdir2})")
            body.append("    dig()")
            body.append("    while get_pos_z() >= top:")
            body.append("        dig()")
            sc = p1 * W + x
            emit_read_cell(sc, "")
            emit_read_cell(sc - W, "South")
            emit_read_cell(sc + W, "North")

        end_cell = p1 * W + xs[0]
    else:
        ys = list(range(gh - 1, -1, -1)) if st else list(range(gh))
        vdir1 = "South" if st else "North"
        vdir2 = "North" if st else "South"
        hdir = "East" if p1 > p0 else "West"
        step_x = 1 if p1 > p0 else -1

        for idx, y in enumerate(ys):
            if idx > 0:
                body.append(f"    move({vdir1})")
                body.append("    dig()")
            body.append("    while get_pos_z() >= top:")
            body.append("        dig()")
            sc = y * W + p0
            emit_read_cell(sc, "")
            if not (gw == 5 and p0 == 3):
                emit_read_cell(sc - 1, "West")
            if not (gw == 5 and p0 == 1):
                emit_read_cell(sc + 1, "East")

        y_turn = ys[-1]
        cx = p0
        while cx != p1:
            cx += step_x
            body.append(f"    move({hdir})")
            body.append("    dig()")
            body.append("    while get_pos_z() >= top:")
            body.append("        dig()")
            sc = y_turn * W + cx
            emit_read_cell(sc, "")
            if cx == p1:
                emit_read_cell(sc - 1, "West")
                emit_read_cell(sc + 1, "East")

        for idx, y in enumerate(reversed(ys)):
            if idx == 0:
                continue
            body.append(f"    move({vdir2})")
            body.append("    dig()")
            body.append("    while get_pos_z() >= top:")
            body.append("        dig()")
            sc = y * W + p1
            emit_read_cell(sc, "")
            emit_read_cell(sc - 1, "West")
            emit_read_cell(sc + 1, "East")

        end_cell = ys[0] * W + p1

    body.append("    init_ready_42(ready)")
    body.append(f"    return {end_cell + 1}")
    return "\n".join(body)


def gen_uncovers_and_init():
    funcs = []

    ir = ["def init_ready_42(ready):"]
    for a in range(NCELLS):
        for d, b in ADJ42[a]:
            if d in (0, 1):
                opp = OPP_IDX[d]
                ir.append(f"    if c{a} == c{b}:")
                ir.append(f"        if z{a} > z{b}:")
                ir.append(f"            ready.append(({a + 1}, {b + 1}, {DIRECTIONS[d]}, v42_{a}_{d}, dcur_{a}, dae42_{b}))")
                ir.append(f"        elif z{b} > z{a}:")
                ir.append(f"            ready.append(({b + 1}, {a + 1}, {DIRECTIONS[opp]}, v42_{b}_{opp}, dcur_{b}, dae42_{a}))")
    funcs.append("\n".join(ir))

    ori_map = {}
    blk_unc_fn = []
    for it in BLOCKS:
        _, bx, by, gw, gh, ex, ey, p0, p1, st, is_h = it
        key = (gw, gh, p0, p1, st, is_h)
        if key not in ori_map:
            fn = f"unc_{'h' if is_h else 'v'}_{gw}x{gh}_{p0}_{p1}_{1 if st else 0}"
            ori_map[key] = fn
            funcs.append(emit_uncover(fn, gw, gh, p0, p1, st, is_h))
        blk_unc_fn.append(ori_map[key])

    return "\n\n".join(funcs), blk_unc_fn, len(ori_map)


def build_table_getter_42():
    r_rows, d_rows, adj_rows, bfr_rows = [], [], [], []
    for a in range(NCELLS):
        ax, ay = a % W, a // W
        rr, dr = ["None"], ["0"]
        for b in range(NCELLS):
            bx, by = b % W, b // W
            dx, dy = bx - ax, by - ay
            rr.append(dname(dx, dy))
            dr.append(str(max(0, abs(dx) + abs(dy) - 1)))
        r_rows.append(rr)
        d_rows.append(dr)

        others = [b for b in range(NCELLS) if b != a]
        others.sort(key=lambda b: (
            abs(b % W - ax) + abs(b // W - ay) - NEAR_W_INT * (cell_interior_rank(b)[0] * 2 + cell_interior_rank(b)[1] * 0.5),
            abs(b % W - ax) + abs(b // W - ay),
            -cell_interior_rank(b)[1],
        ))
        adj_rows.append([b + 1 for b in others])

        bfr = [b for b in range(NCELLS) if 2 <= abs(b % W - ax) + abs(b // W - ay) <= BF_MAX_RING]
        bfr.sort(key=lambda b: (
            abs(b % W - ax) + abs(b // W - ay),
            -cell_interior_rank(b)[0],
            -cell_interior_rank(b)[1],
        ))
        bfr_rows.append([b + 1 for b in bfr])

    return "\n".join([
        f"T42_ROUTES = {fmt_tuple_2d_expr(r_rows, '    ', 'None')}",
        f"T42_DIST = {fmt_tuple_2d_expr(d_rows, '    ', 'None')}",
        f"T42_ADJ = {fmt_tuple_2d_expr(adj_rows, '    ', 'None')}",
        f"T42_DB = {fmt_tuple_1d_expr(['None'] + [f'db42_{i}' for i in range(NCELLS)])}",
        f"T42_R1 = {fmt_tuple_1d_expr(['None'] + [f'r1bf42_{i}' for i in range(NCELLS)])}",
        f"T42_STK = {fmt_tuple_1d_expr(['None'] + [f'stk42_{i}' for i in range(NCELLS)])}",
        f"T42_BFR = {fmt_tuple_2d_expr(bfr_rows, '    ', 'None')}",
        f"T42_BF = {fmt_tuple_1d_expr(['None'] + [f'bf42_{i}' for i in range(NCELLS)])}",
        f"T42_DCAE = {fmt_tuple_1d_expr(['None'] + [f'dcur_ae42_{i}' for i in range(NCELLS)])}",
        f"T42_GC = {fmt_tuple_1d_expr(['None'] + [f'gc_{i}' for i in range(NCELLS)])}",
        f"T42_DC = {fmt_tuple_1d_expr(['None'] + [f'dcur_{i}' for i in range(NCELLS)])}",
        "",
        "def get_tables_42():",
        "    return (T42_ROUTES, T42_DIST, T42_ADJ, T42_DB, T42_R1, T42_STK, T42_BFR, T42_BF, T42_DCAE, T42_GC, T42_DC)",
    ])


def build_world_getter(blk_unc_fn):
    mw = fmt_tuple_1d_expr([f"w_{i}" for i in range(32)])
    uf = fmt_tuple_1d_expr(blk_unc_fn)
    sb1 = fmt_tuple_1d_expr(SLOT_B1)
    sb2 = fmt_tuple_1d_expr(SLOT_B2)
    return "\n".join([
        "def get_world_tables():",
        "    return (",
        f"        {mw},",
        f"        {uf},",
        "    )",
        "",
        "def get_slot_blocks():",
        "    return (",
        f"        {sb1},",
        f"        {sb2},",
        "    )",
    ])


MARKER = "#@mushroom_tables"


def generate(params, source):
    if params or source is None or source.splitlines().count(MARKER) != 1:
        raise ValueError("蘑菇多机母版须有唯一的生成标记，配方参数须为空")
    unc_code, blk_unc_fn, _ = gen_uncovers_and_init()
    blocks = [
        gen_globals_and_shared_ops(),
        gen_route_defs(),
        gen_engine_42(),
        unc_code,
        build_world_getter(blk_unc_fn),
        shared_tables(),
        build_table_getter_42(),
    ]
    return source.replace(MARKER, "\n\n\n".join(blocks))
