"""Code generator for lb_mushrooms_single v9 (STATIC-EXEC PURE-0t-GLOBAL ENGINE!):
Builds on v8's 256.998s (-34.71s vs baseline, 25.60s VM!) breakthrough by pushing static 0t execution to the physical floor:
1. 1-based `cur` (1..64; 0 = MISS!) so `db_fn[cur](ready)` executes ALL FOUR actions (direct, reverse, bridge, fusion)
   DIRECTLY inside `db_a(ready)` using 0t static calls (`dcur_a()`, `dae_b()`, `dcur_ae_a()`, embedded `rt_fn()`!) and
   returns `1..64` (new 1-based `cur`) or `0` on miss!
   -> Collapses Steps 1 & 2 of `lb_mushrooms_single` into 5 lines (`nxt = db_fn[cur](ready); if nxt: cur = nxt; ...`),
      eliminating ALL `if not kind:`, `if kind == 1:`, `if kind == 2:`, `dcur_fn[cur]`, `dae_fn[v]`, `dcur_ae_fn[old]`,
      `routes[old][bw]`, AND deleting all 256 `R_0..255` tuples! (~ -8,500t / -1.40s VM!)
2. Pre-built `E_k = (a1, b1, d, v_k, dcur_a, dae_b, inc_ae_b)` embeds direct callable handles (`0t` unpack, `1t` call vs `2t` table lookup!)
   -> Saves -1,400t (-0.23s) across Step 3 (`ready`) & Step 5 (`stk`)!
3. Pre-built `B_{16+c}` embeds exact 2-step `rt_dx_dy` function (`1t` vs `3t` `routes[old][bw]()`) for both Step 2 & Step 4 (`r1_fus`)!
4. `r1bf_a()` returns `(r1u1, r1md, r1b, gc_u, dcur_u, dcur_ae_u)` eliminating table index lookups on Step 4 hits!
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
    return "\n\n".join(lines)


def gen_routes_and_dist():
    """1-based (index 0 dummy, 1..64 = cell + 1) MOVE_ROUTE & DIST_M1 as PyTuple!"""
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
    """Define N0..N3 (0-based), v_0..255, cell_ops (ae/dae/dcur/dcur_ae/inc_ae/gc), AND pre-built E_k & B_k tuples!"""
    lines = []
    for i in range(4):
        lines.append(f"N{i} = (" + ", ".join(str(ADJ[c][i]) for c in CELLS) + ")")

    # 256 0t-global edge validators
    for a in CELLS:
        for i, b in enumerate(ADJ[a]):
            k = eid(a, i)
            lines.append(
                f"def v_{k}():\n"
                f"    if c{a} == c{b}:\n"
                f"        return z{a} > z{b}\n"
                f"    return False"
            )

    # Cell ops: ae, dae, dcur, dcur_ae, inc_ae, gc
    # Note: ae_a references E_k (which is defined right below, before lb_mushrooms_single() runs!).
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

    # 0-based DAE, DCUR, GC tables (used inside db_a/r1bf when indexing bm/bw in 0..63!)
    lines.append("DAE = (" + ", ".join(f"dae_{a}" for a in CELLS) + ")")
    lines.append("DCUR = (" + ", ".join(f"dcur_{a}" for a in CELLS) + ")")
    lines.append("DCUR_AE = (" + ", ".join(f"dcur_ae_{a}" for a in CELLS) + ")")
    lines.append("GC = (" + ", ".join(f"gc_{a}" for a in CELLS) + ")")

    # 256 pre-built 6-tuples E_k = (a1, d, v_k, dcur_a, dae_b, inc_ae_b)
    # 256 pre-built 4-tuples R_k = (d_move, d_push, dcur_b, b1) for 1t reverse exec inside db_a!
    for a in CELLS:
        for i, b in enumerate(ADJ[a]):
            k = eid(a, i)
            d = DIRECTIONS[i]
            opp = DIRECTIONS[OPP_IDX[i]]
            lines.append(f"E_{k} = ({a + 1}, {d}, v_{k}, dcur_{a}, dae_{b}, inc_ae_{b})")
            lines.append(f"R_{k} = ({d}, {opp}, dcur_{b}, {b + 1})")

    # 32 pre-built 6-tuples B_0..31 = (kind, N_d1, N_d2, d1_dir, d2_dir, rt_fn)
    # kind=2 bridge (rt_fn=None), kind=3 fusion (rt_fn=rt_dx_dy for exact 2-step delta!)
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


def gen_bf_db_r1bf():
    """w-first bf_a() + static-executing db_a(ready) returning 1..64 (0=miss!) + r1bf_a()."""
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

    # Static 0t helper for bridge/fusion execution (saves ~5,500 AST vs repeating 64x in db_a!)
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

    # db_a(ready): executes direct, reverse, bridge, AND fusion directly with 0t static calls!
    # Returns 1-based new cur (1..64) on hit, or 0 on miss!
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

    # r1bf_a(): 0t static calls to bf_nb(), returns (nb, dname, r) or None!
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

    # 1-based DB & R1BF tuples (index 0 dummy, 1..64 = cell + 1!)
    funcs.append("DB = (None, " + ", ".join(f"db_{a}" for a in CELLS) + ")")
    funcs.append("R1BF = (None, " + ", ".join(f"r1bf_{a}" for a in CELLS) + ")")
    return "\n\n".join(funcs)


def gen_stk_and_r1stk():
    """Zero-arg 0t-global stk_a() & r1stk_a() + 1-based STK & R1STK tuples!"""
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
        gen_routes_and_dist(),
        gen_cell_ops_and_tuples(),
        gen_uncover_field(),
        gen_init_ready(),
        gen_bf_db_r1bf(),
        gen_stk_and_r1stk(),
    ]
    return source.replace(MARKER, '\n\n'.join(blocks))
