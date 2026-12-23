"""Dynamic-Corridor Zero-Bridge FSM Generator v2 for lb_carrots_single.

Improvements over v1:
- Dynamic corridor skipping in sweep_tail (skips clean/idle corridor tiles -> saves ~32-48 moves!)
- Dynamic corridor skipping + on-demand watering on lap0/lap1 (or full lap0/lap1 option)
- Prefer Soil+Grass (st==2) when choosing which free corridor tile gets a Carrot
- Safe fast-harvest window (_set_fast / _set_safe) + tuned wet_laps
- Real-game safe: NEVER tests function objects as bool or with ==/!=.
"""

TARGET = 100000000
YIELD = 81920


def dir_step(a, b, N):
    dx = (b[0] - a[0]) % N
    dy = (b[1] - a[1]) % N
    if dx == 1 and dy == 0: return "East"
    if dx == N - 1 and dy == 0: return "West"
    if dx == 0 and dy == 1: return "North"
    if dx == 0 and dy == N - 1: return "South"
    raise ValueError(f"Not adjacent: {a} -> {b} on {N}x{N}")


def opp_dir(d):
    return {"North": "South", "South": "North", "East": "West", "West": "East"}[d]


def find_cycle(N, target_D, max_nodes=400000):
    if N == 8 and target_D == 16:
        used = {(0, 0)}
        path = []
        diags = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        orths = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        nodes = [0]
        def dfs2(pos, rem):
            nodes[0] += 1
            if nodes[0] > max_nodes: return False
            x, y = pos
            if rem == 0: return pos == (0, 0)
            for ox, oy in orths:
                b = ((x + ox) % N, (y + oy) % N)
                if b in used: continue
                for dx, dy in diags:
                    c1 = ((b[0] + dx) % N, b[1])
                    c2 = (b[0], (b[1] + dy) % N)
                    nxt = ((b[0] + dx) % N, (b[1] + dy) % N)
                    if c1 == pos or c2 == pos or c1 in used or c2 in used: continue
                    if rem == 1:
                        if nxt != (0, 0): continue
                        path.append(('O', pos, None, None, b))
                        path.append(('D', b, c1, c2, nxt))
                        return True
                    if nxt in used or nxt == b: continue
                    used.add(b); used.add(c1); used.add(c2); used.add(nxt)
                    path.append(('O', pos, None, None, b))
                    path.append(('D', b, c1, c2, nxt))
                    if dfs2(nxt, rem - 1): return True
                    path.pop(); path.pop()
                    used.remove(b); used.remove(c1); used.remove(c2); used.remove(nxt)
            return False
        assert dfs2((0, 0), 16)
        return path

    target_O = N * N - 3 * target_D
    used = {(0, 0)}
    path = []
    diags = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    orths = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    nodes = [0]

    def dfs(pos, rem_D, rem_O):
        nodes[0] += 1
        if nodes[0] > max_nodes: return False
        x, y = pos
        if rem_D == 0 and rem_O == 0:
            return pos == (0, 0)
        if rem_D > 0:
            last = (rem_D == 1 and rem_O == 0)
            for dx, dy in diags:
                c1 = ((x + dx) % N, y)
                c2 = (x, (y + dy) % N)
                nxt = ((x + dx) % N, (y + dy) % N)
                if c1 in used or c2 in used: continue
                if last:
                    if nxt == (0, 0):
                        path.append(('D', pos, c1, c2, nxt))
                        return True
                else:
                    if nxt in used: continue
                    used.add(c1); used.add(c2); used.add(nxt)
                    path.append(('D', pos, c1, c2, nxt))
                    if dfs(nxt, rem_D - 1, rem_O): return True
                    path.pop()
                    used.remove(c1); used.remove(c2); used.remove(nxt)
        if rem_O > 0:
            last = (rem_D == 0 and rem_O == 1)
            for ox, oy in orths:
                nxt = ((x + ox) % N, (y + oy) % N)
                if last:
                    if nxt == (0, 0):
                        path.append(('O', pos, None, None, nxt))
                        return True
                else:
                    if nxt in used: continue
                    used.add(nxt)
                    path.append(('O', pos, None, None, nxt))
                    if dfs(nxt, rem_D, rem_O - 1): return True
                    path.pop()
                    used.remove(nxt)
        return False

    ok = dfs((0, 0), target_D, target_O)
    assert ok, f"Could not find cycle N={N} D={target_D}"
    return path


def generate_corridor_fsm(size, target_D, wet_laps=(),
                          use_fast_harv=True, fast_safe_before=24, fast_safe_after=22,
                          tail_water_k=8, lap0_water=4,
                          prefer_sg_pick=True, dyn_tail=True, dyn_wet=False,
                          use_set_world_size=None, finish="本地验收中。"):
    if use_set_world_size is None:
        use_set_world_size = (size != 8)
    path = find_cycle(size, target_D)

    cells = []
    cell_idx = {}
    corridor_set = set()
    for kind, pos, c1, c2, nxt in path:
        if pos not in cell_idx:
            cell_idx[pos] = len(cells); cells.append(pos)
        if kind == 'D':
            cell_idx[c1] = len(cells); cells.append(c1); corridor_set.add(cell_idx[c1])
            cell_idx[c2] = len(cells); cells.append(c2); corridor_set.add(cell_idx[c2])
    n = len(cells)
    assert n == size * size

    tail_start = TARGET - 2 * n * YIELD
    safe_no_check_laps = max(0, (tail_start // YIELD) // n - 1)

    out = []
    out.append("from __builtins__ import *")
    out.append("# 完整轮时间：" + finish)
    out.append("")
    out.append("GRASS = Entities.Grass")
    out.append("BUSH = Entities.Bush")
    out.append("TREE = Entities.Tree")
    out.append("CARROT = Entities.Carrot")
    out.append("WATER = Items.Water")
    out.append("C_ITEM = Items.Carrot")
    out.append("")

    out.append("def _harv():")
    out.append("    while not can_harvest():")
    out.append("        continue")
    out.append("    harvest()")
    out.append("")
    if use_fast_harv:
        out.append("def _set_fast():")
        out.append("    global _harv")
        out.append("    def _harv():")
        out.append("        harvest()")
        out.append("")
        out.append("def _set_safe():")
        out.append("    global _harv")
        out.append("    def _harv():")
        out.append("        while not can_harvest():")
        out.append("            continue")
        out.append("        harvest()")
        out.append("")

    out.append("def _pc():")
    out.append("    plant(CARROT)")
    out.append("    while REJECT_WISH[get_companion()]():")
    out.append("        harvest()")
    out.append("        plant(CARROT)")
    out.append("")

    out.append("def _pct():")
    if tail_water_k > 0:
        out.append(f"    if remaining <= {tail_water_k}:")
        out.append("        use_item(WATER, 4)")
    out.append("    plant(CARROT)")
    out.append("    while REJECT_WISH[get_companion()]():")
    out.append("        harvest()")
    out.append("        plant(CARROT)")
    out.append("")

    out.append("def _w0():")
    out.append("    s = num_items(WATER)")
    out.append(f"    if s >= {lap0_water}:")
    out.append(f"        use_item(WATER, {lap0_water})")
    out.append("    elif s:")
    out.append("        use_item(WATER, s)")
    out.append("")

    out.append("def _vt_body(s, c):")
    out.append("    global remaining")
    out.append("    global to_harvest")
    out.append("    if s == 1:")
    out.append("        while not can_harvest():")
    out.append("            continue")
    out.append("        harvest()")
    out.append("        to_harvest -= 1")
    out.append("        if not to_harvest:")
    out.append("            return -1")
    out.append("        if c:")
    out.append("            plant(c)")
    out.append("            if c == GRASS:")
    out.append("                return 2")
    out.append("            if c == BUSH:")
    out.append("                return 3")
    out.append("            return 4")
    out.append("        if not remaining:")
    out.append("            return 7")
    out.append("        _pct()")
    out.append("        remaining -= 1")
    out.append("        return 1")
    out.append("    if c:")
    out.append("        if c == GRASS:")
    out.append("            if s == 3 or s == 4:")
    out.append("                till()")
    out.append("                return 0")
    out.append("            if s == 5 or s == 6:")
    out.append("                harvest()")
    out.append("                return 0")
    out.append("            if s == 7:")
    out.append("                plant(GRASS)")
    out.append("                return 2")
    out.append("            return s")
    out.append("        if c == BUSH:")
    out.append("            if s == 2 or s == 7:")
    out.append("                plant(BUSH)")
    out.append("                return 3")
    out.append("            if s == 4:")
    out.append("                harvest()")
    out.append("                plant(BUSH)")
    out.append("                return 3")
    out.append("            if s == 0:")
    out.append("                plant(BUSH)")
    out.append("                return 5")
    out.append("            if s == 6:")
    out.append("                harvest()")
    out.append("                plant(BUSH)")
    out.append("                return 5")
    out.append("            return s")
    out.append("        if s == 2 or s == 7:")
    out.append("            plant(TREE)")
    out.append("            return 4")
    out.append("        if s == 3:")
    out.append("            harvest()")
    out.append("            plant(TREE)")
    out.append("            return 4")
    out.append("        if s == 0:")
    out.append("            plant(TREE)")
    out.append("            return 6")
    out.append("        if s == 5:")
    out.append("            harvest()")
    out.append("            plant(TREE)")
    out.append("            return 6")
    out.append("        return s")
    out.append("    if not remaining:")
    out.append("        return s")
    out.append("    if s == 3 or s == 4:")
    out.append("        harvest()")
    out.append("    elif s == 0 or s == 5 or s == 6:")
    out.append("        till()")
    out.append("    _pct()")
    out.append("    remaining -= 1")
    out.append("    return 1")
    out.append("")

    # Entry point
    out.append("def lb_carrots_single():")
    out.append("    global remaining")
    out.append("    global to_harvest")
    if use_set_world_size:
        out.append(f"    set_world_size({size})")

    out.append("    sweep_lap0()")
    out.append("    sweep_lap1()")
    cur_lap = 2
    in_fast = False

    def emit_laps(count, need_fast, check_tail):
        nonlocal in_fast
        if count <= 0:
            return
        if use_fast_harv:
            if need_fast and not in_fast:
                out.append("    _set_fast()")
                in_fast = True
            elif (not need_fast) and in_fast:
                out.append("    _set_safe()")
                in_fast = False
        if check_tail:
            out.append(f"    for _ in range({count}):")
            out.append(f"        if num_items(C_ITEM) >= {tail_start}:")
            out.append("            break")
            out.append("        sweep()")
        else:
            out.append(f"    for _ in range({count}):")
            out.append("        sweep()")

    for idx_w, wl in enumerate(wet_laps):
        fast_end = min(wl - 1, fast_safe_before if idx_w == 0 else wet_laps[idx_w - 1] + fast_safe_after)
        pts = sorted({cur_lap, min(wl, max(cur_lap, fast_end + 1)), min(wl, max(cur_lap, safe_no_check_laps)), wl})
        for a, b in zip(pts, pts[1:]):
            if b > a:
                emit_laps(b - a, need_fast=(a <= fast_end), check_tail=(b > safe_no_check_laps))
        if use_fast_harv and in_fast:
            out.append("    _set_safe()")
            in_fast = False
        if wl >= safe_no_check_laps:
            out.append(f"    if num_items(C_ITEM) < {tail_start}:")
            out.append("        sweep_wet()")
        else:
            out.append("    sweep_wet()")
        cur_lap = wl + 1

    if wet_laps:
        fast_end = wet_laps[-1] + fast_safe_after
    else:
        fast_end = fast_safe_before
    if fast_end >= cur_lap:
        pts = sorted({cur_lap, min(fast_end + 1, max(cur_lap, safe_no_check_laps)), fast_end + 1})
        for a, b in zip(pts, pts[1:]):
            if b > a:
                emit_laps(b - a, need_fast=True, check_tail=(b > safe_no_check_laps))
        cur_lap = fast_end + 1

    if use_fast_harv and in_fast:
        out.append("    _set_safe()")
        in_fast = False

    out.append(f"    while num_items(C_ITEM) < {tail_start}:")
    out.append("        sweep()")
    out.append("    to_harvest = (100000000 - num_items(C_ITEM) + 81919) // 81920")
    out.append("    remaining = to_harvest - count_active()")
    out.append(f"    while remaining >= {n}:")
    out.append("        sweep()")
    out.append("        to_harvest = (100000000 - num_items(C_ITEM) + 81919) // 81920")
    out.append("        remaining = to_harvest - count_active()")
    out.append("    while not sweep_tail():")
    out.append("        continue")
    out.append("")

    def emit_skip_clear(j, indent="        "):
        return [
            f"{indent}v_{j} = dv_{j}",
            f"{indent}rg_{j} = False",
            f"{indent}rb_{j} = False",
            f"{indent}rt_{j} = False",
            f"{indent}w_{j} = None",
        ]

    corridor_globals = sorted(corridor_set)

    # Main dynamic sweep()!
    out.append("def sweep():")
    for j in corridor_globals:
        out.append(f"    global v_{j}")
        out.append(f"    global rg_{j}")
        out.append(f"    global rb_{j}")
        out.append(f"    global rt_{j}")
        out.append(f"    global w_{j}")
    for kind, pos, c1, c2, nxt in path:
        pi = cell_idx[pos]
        out.append(f"    v_{pi}()")
        if kind == 'O':
            out.append(f"    move({dir_step(pos, nxt, size)})")
        else:
            i1, i2 = cell_idx[c1], cell_idx[c2]
            d1, d2 = dir_step(pos, c1, size), dir_step(pos, c2, size)
            b1 = opp_dir(d1)
            out.append(f"    if act_{i1}:")
            out.append(f"        move({d1})")
            out.append(f"        v_{i1}()")
            out.append(f"        if act_{i2}:")
            out.append(f"            move({b1})")
            out.append(f"            move({d2})")
            out.append(f"            v_{i2}()")
            out.append(f"            move({d1})")
            out.append("        else:")
            out.extend(emit_skip_clear(i2, "            "))
            out.append(f"            move({d2})")
            out.append(f"    elif act_{i2}:")
            out.extend(emit_skip_clear(i1, "        "))
            out.append(f"        move({d2})")
            out.append(f"        v_{i2}()")
            out.append(f"        move({d1})")
            out.append(f"    elif w_{i1}:")
            out.extend(emit_skip_clear(i1, "        "))
            out.append(f"        if w_{i2}:")
            out.extend(emit_skip_clear(i2, "            "))
            out.append(f"            move({d1})")
            out.append(f"            move({d2})")
            out.append("        else:")
            out.append(f"            move({d2})")
            out.append(f"            v_{i2}()")
            out.append(f"            move({d1})")
            if prefer_sg_pick:
                # w_i1 is None! If st_i1 != 2 and not w_i2 and st_i2 == 2 -> prefer i2!
                out.append(f"    elif st_{i2} == 2 and st_{i1} != 2 and not w_{i2}:")
                out.append(f"        move({d2})")
                out.append(f"        v_{i2}()")
                out.append(f"        move({d1})")
            out.append("    else:")
            out.append(f"        move({d1})")
            out.append(f"        v_{i1}()")
            out.append(f"        if act_{i2}:")
            out.append(f"            move({b1})")
            out.append(f"            move({d2})")
            out.append(f"            v_{i2}()")
            out.append(f"            move({d1})")
            out.append("        else:")
            out.extend(emit_skip_clear(i2, "            "))
            out.append(f"            move({d2})")
    out.append("")

    # sweep_lap0: full-grid visit so every tile gets watered cleanly by lap1!
    out.append("def sweep_lap0():")
    for i in range(n):
        out.append(f"    global wd_{i}")
    for kind, pos, c1, c2, nxt in path:
        pi = cell_idx[pos]
        out.append(f"    v_{pi}()")
        out.append(f"    if st_{pi} == 1:")
        out.append("        _w0()")
        out.append(f"        wd_{pi} = True")
        if kind == 'O':
            out.append(f"    move({dir_step(pos, nxt, size)})")
        else:
            i1, i2 = cell_idx[c1], cell_idx[c2]
            d1, d2 = dir_step(pos, c1, size), dir_step(pos, c2, size)
            b1 = opp_dir(d1)
            out.append(f"    move({d1})")
            out.append(f"    v_{i1}()")
            out.append(f"    if st_{i1} == 1:")
            out.append("        _w0()")
            out.append(f"        wd_{i1} = True")
            out.append(f"    move({b1})")
            out.append(f"    move({d2})")
            out.append(f"    v_{i2}()")
            out.append(f"    if st_{i2} == 1:")
            out.append("        _w0()")
            out.append(f"        wd_{i2} = True")
            out.append(f"    move({d1})")
    out.append("")

    out.append("def sweep_lap1():")
    for kind, pos, c1, c2, nxt in path:
        pi = cell_idx[pos]
        out.append(f"    if not wd_{pi}:")
        out.append(f"        use_item(WATER, {lap0_water})")
        out.append(f"    v_{pi}()")
        if kind == 'O':
            out.append(f"    move({dir_step(pos, nxt, size)})")
        else:
            i1, i2 = cell_idx[c1], cell_idx[c2]
            d1, d2 = dir_step(pos, c1, size), dir_step(pos, c2, size)
            b1 = opp_dir(d1)
            out.append(f"    move({d1})")
            out.append(f"    if not wd_{i1}:")
            out.append(f"        use_item(WATER, {lap0_water})")
            out.append(f"    v_{i1}()")
            out.append(f"    move({b1})")
            out.append(f"    move({d2})")
            out.append(f"    if not wd_{i2}:")
            out.append(f"        use_item(WATER, {lap0_water})")
            out.append(f"    v_{i2}()")
            out.append(f"    move({d1})")
    out.append("")

    if wet_laps:
        out.append("def sweep_wet():")
        if dyn_wet:
            for j in corridor_globals:
                out.append(f"    global v_{j}")
                out.append(f"    global rg_{j}")
                out.append(f"    global rb_{j}")
                out.append(f"    global rt_{j}")
                out.append(f"    global w_{j}")
        for kind, pos, c1, c2, nxt in path:
            pi = cell_idx[pos]
            out.append("    use_item(WATER, 4)")
            out.append(f"    v_{pi}()")
            if kind == 'O':
                out.append(f"    move({dir_step(pos, nxt, size)})")
            else:
                i1, i2 = cell_idx[c1], cell_idx[c2]
                d1, d2 = dir_step(pos, c1, size), dir_step(pos, c2, size)
                b1 = opp_dir(d1)
                if not dyn_wet:
                    out.append(f"    move({d1})")
                    out.append("    use_item(WATER, 4)")
                    out.append(f"    v_{i1}()")
                    out.append(f"    move({b1})")
                    out.append(f"    move({d2})")
                    out.append("    use_item(WATER, 4)")
                    out.append(f"    v_{i2}()")
                    out.append(f"    move({d1})")
                else:
                    out.append(f"    if act_{i1}:")
                    out.append(f"        move({d1})")
                    out.append("        use_item(WATER, 4)")
                    out.append(f"        v_{i1}()")
                    out.append(f"        if act_{i2}:")
                    out.append(f"            move({b1})")
                    out.append(f"            move({d2})")
                    out.append("            use_item(WATER, 4)")
                    out.append(f"            v_{i2}()")
                    out.append(f"            move({d1})")
                    out.append("        else:")
                    out.extend(emit_skip_clear(i2, "            "))
                    out.append(f"            move({d2})")
                    out.append(f"    elif act_{i2}:")
                    out.extend(emit_skip_clear(i1, "        "))
                    out.append(f"        move({d2})")
                    out.append("        use_item(WATER, 4)")
                    out.append(f"        v_{i2}()")
                    out.append(f"        move({d1})")
                    out.append(f"    elif w_{i1}:")
                    out.extend(emit_skip_clear(i1, "        "))
                    out.append(f"        if w_{i2}:")
                    out.extend(emit_skip_clear(i2, "            "))
                    out.append(f"            move({d1})")
                    out.append(f"            move({d2})")
                    out.append("        else:")
                    out.append(f"            move({d2})")
                    out.append("            use_item(WATER, 4)")
                    out.append(f"            v_{i2}()")
                    out.append(f"            move({d1})")
                    out.append("    else:")
                    out.append(f"        move({d1})")
                    out.append("        use_item(WATER, 4)")
                    out.append(f"        v_{i1}()")
                    out.append(f"        if act_{i2}:")
                    out.append(f"            move({b1})")
                    out.append(f"            move({d2})")
                    out.append("            use_item(WATER, 4)")
                    out.append(f"            v_{i2}()")
                    out.append(f"            move({d1})")
                    out.append("        else:")
                    out.extend(emit_skip_clear(i2, "            "))
                    out.append(f"            move({d2})")
        out.append("")

    # sweep_tail with dynamic corridor skipping!
    out.append("def sweep_tail():")
    if dyn_tail:
        for j in corridor_globals:
            out.append(f"    global rg_{j}")
            out.append(f"    global rb_{j}")
            out.append(f"    global rt_{j}")
            out.append(f"    global w_{j}")
    for kind, pos, c1, c2, nxt in path:
        pi = cell_idx[pos]
        out.append(f"    if vt_{pi}():")
        out.append("        return True")
        if kind == 'O':
            out.append(f"    move({dir_step(pos, nxt, size)})")
        else:
            i1, i2 = cell_idx[c1], cell_idx[c2]
            d1, d2 = dir_step(pos, c1, size), dir_step(pos, c2, size)
            b1 = opp_dir(d1)
            if not dyn_tail:
                out.append(f"    move({d1})")
                out.append(f"    if vt_{i1}():")
                out.append("        return True")
                out.append(f"    move({b1})")
                out.append(f"    move({d2})")
                out.append(f"    if vt_{i2}():")
                out.append("        return True")
                out.append(f"    move({d1})")
            else:
                # Dynamic corridor skipping in tail!
                # Note: vt_i updates act_i, ag_i, ab_i, at_i too!
                out.append(f"    if act_{i1}:")
                out.append(f"        move({d1})")
                out.append(f"        if vt_{i1}():")
                out.append("            return True")
                out.append(f"        if act_{i2}:")
                out.append(f"            move({b1})")
                out.append(f"            move({d2})")
                out.append(f"            if vt_{i2}():")
                out.append("                return True")
                out.append(f"            move({d1})")
                out.append("        else:")
                out.append(f"            rg_{i2} = False")
                out.append(f"            rb_{i2} = False")
                out.append(f"            rt_{i2} = False")
                out.append(f"            w_{i2} = None")
                out.append(f"            move({d2})")
                out.append(f"    elif act_{i2}:")
                out.append(f"        rg_{i1} = False")
                out.append(f"        rb_{i1} = False")
                out.append(f"        rt_{i1} = False")
                out.append(f"        w_{i1} = None")
                out.append(f"        move({d2})")
                out.append(f"        if vt_{i2}():")
                out.append("            return True")
                out.append(f"        move({d1})")
                out.append(f"    elif remaining and not w_{i1}:")
                out.append(f"        move({d1})")
                out.append(f"        if vt_{i1}():")
                out.append("            return True")
                out.append(f"        if act_{i2}:")
                out.append(f"            move({b1})")
                out.append(f"            move({d2})")
                out.append(f"            if vt_{i2}():")
                out.append("                return True")
                out.append(f"            move({d1})")
                out.append("        else:")
                out.append(f"            rg_{i2} = False")
                out.append(f"            rb_{i2} = False")
                out.append(f"            rt_{i2} = False")
                out.append(f"            w_{i2} = None")
                out.append(f"            move({d2})")
                out.append(f"    elif remaining and not w_{i2}:")
                out.append(f"        rg_{i1} = False")
                out.append(f"        rb_{i1} = False")
                out.append(f"        rt_{i1} = False")
                out.append(f"        w_{i1} = None")
                out.append(f"        move({d2})")
                out.append(f"        if vt_{i2}():")
                out.append("            return True")
                out.append(f"        move({d1})")
                out.append("    else:")
                out.append(f"        rg_{i1} = False")
                out.append(f"        rb_{i1} = False")
                out.append(f"        rt_{i1} = False")
                out.append(f"        w_{i1} = None")
                out.append(f"        rg_{i2} = False")
                out.append(f"        rb_{i2} = False")
                out.append(f"        rt_{i2} = False")
                out.append(f"        w_{i2} = None")
                out.append(f"        move({d1})")
                out.append(f"        move({d2})")
    out.append("    return False")
    out.append("")

    # Per-cell 17-state FSM!
    for i in range(n):
        is_corr = (i in corridor_set)

        def add_fn(name, globals_list, body_lines):
            out.append(f"def {name}_{i}():")
            for g in globals_list:
                out.append(f"    global {g}_{i}")
            for ln in body_lines:
                out.append(f"    {ln}")
            out.append("")

        base_g = ["v", "og", "ob", "ot", "rg", "rb", "rt", "st", "w"]
        corr_g = ["act", "dv", "ag", "ab", "at"] if is_corr else []
        all_g = base_g + corr_g
        nw_g = ["v", "og", "ob", "ot", "st"] + corr_g

        def set_state(code, v_fn, og_fn, ob_fn, ot_fn, clear_wish=True):
            lines = [
                f"v_{i} = {v_fn}_{i}",
                f"og_{i} = {og_fn}_{i}",
                f"ob_{i} = {ob_fn}_{i}",
                f"ot_{i} = {ot_fn}_{i}",
                f"st_{i} = {code}",
            ]
            if is_corr:
                lines.append(f"dv_{i} = {v_fn}_{i}")
                if code == 1:
                    lines += [f"act_{i} = True", f"ag_{i} = True", f"ab_{i} = True", f"at_{i} = True"]
                elif code in (0, 2):
                    lines += [f"act_{i} = False", f"ag_{i} = False", f"ab_{i} = True", f"at_{i} = True"]
                elif code in (3, 5):
                    lines += [f"act_{i} = False", f"ag_{i} = True", f"ab_{i} = False", f"at_{i} = True"]
                else:
                    lines += [f"act_{i} = False", f"ag_{i} = True", f"ab_{i} = True", f"at_{i} = False"]
            if clear_wish:
                lines += [f"rg_{i} = False", f"rb_{i} = False", f"rt_{i} = False", f"w_{i} = None"]
            return lines

        add_fn("g_n", [], ["_harv()", "_pc()"])
        add_fn("g_g", all_g, ["_harv()", "plant(GRASS)"] + set_state(2, "sg_n", "noop_sg", "sg_b", "sg_t"))
        add_fn("g_b", all_g, ["_harv()", "plant(BUSH)"] + set_state(3, "sh_n", "sh_g", "noop_sh", "sb_t"))
        add_fn("g_t", all_g, ["_harv()", "plant(TREE)"] + set_state(4, "sh_n", "sh_g", "st_b", "noop_sh"))

        add_fn("sg_n", nw_g, ["_pc()"] + set_state(1, "g_n", "g_g", "g_b", "g_t", clear_wish=False))
        add_fn("noop_sg", ["v", "rg", "rb", "rt", "w"], [
            f"v_{i} = sg_n_{i}", f"rg_{i} = False", f"rb_{i} = False", f"rt_{i} = False", f"w_{i} = None",
        ])
        add_fn("sg_b", all_g, ["plant(BUSH)"] + set_state(3, "sh_n", "sh_g", "noop_sh", "sb_t"))
        add_fn("sg_t", all_g, ["plant(TREE)"] + set_state(4, "sh_n", "sh_g", "st_b", "noop_sh"))

        add_fn("sh_n", nw_g, ["harvest()", "_pc()"] + set_state(1, "g_n", "g_g", "g_b", "g_t", clear_wish=False))
        add_fn("sh_g", all_g, ["till()"] + set_state(0, "gr_n", "noop_gr", "gg_b", "gg_t"))
        add_fn("noop_sh", ["v", "rg", "rb", "rt", "w"], [
            f"v_{i} = sh_n_{i}", f"rg_{i} = False", f"rb_{i} = False", f"rt_{i} = False", f"w_{i} = None",
        ])
        add_fn("sb_t", all_g, ["harvest()", "plant(TREE)"] + set_state(4, "sh_n", "sh_g", "st_b", "noop_sh"))
        add_fn("st_b", all_g, ["harvest()", "plant(BUSH)"] + set_state(3, "sh_n", "sh_g", "noop_sh", "sb_t"))

        add_fn("gr_n", nw_g, ["till()", "_pc()"] + set_state(1, "g_n", "g_g", "g_b", "g_t", clear_wish=False))
        add_fn("noop_gr", ["v", "rg", "rb", "rt", "w"], [
            f"v_{i} = gr_n_{i}", f"rg_{i} = False", f"rb_{i} = False", f"rt_{i} = False", f"w_{i} = None",
        ])
        add_fn("gg_b", all_g, ["plant(BUSH)"] + set_state(5, "gr_n", "gh_g", "noop_gr", "gb_t"))
        add_fn("gg_t", all_g, ["plant(TREE)"] + set_state(6, "gr_n", "gh_g", "gt_b", "noop_gr"))
        add_fn("gh_g", all_g, ["harvest()"] + set_state(0, "gr_n", "noop_gr", "gg_b", "gg_t"))
        add_fn("gb_t", all_g, ["harvest()", "plant(TREE)"] + set_state(6, "gr_n", "gh_g", "gt_b", "noop_gr"))
        add_fn("gt_b", all_g, ["harvest()", "plant(BUSH)"] + set_state(5, "gr_n", "gh_g", "noop_gr", "gb_t"))

        # Tail wrapper (also updates act/ag/ab/at for corridor cells when dyn_tail!)
        out.append(f"def vt_{i}():")
        vt_gs = ["st", "w", "rg", "rb", "rt"] + (["act", "ag", "ab", "at"] if (is_corr and dyn_tail) else [])
        for g in vt_gs:
            out.append(f"    global {g}_{i}")
        out.append(f"    c = w_{i}")
        out.append("    if c:")
        out.append(f"        w_{i} = None")
        out.append(f"        rg_{i} = False")
        out.append(f"        rb_{i} = False")
        out.append(f"        rt_{i} = False")
        out.append(f"    ns = _vt_body(st_{i}, c)")
        out.append("    if ns < 0:")
        out.append("        return True")
        out.append(f"    st_{i} = ns")
        if is_corr and dyn_tail:
            out.append("    if ns == 1:")
            out.append(f"        act_{i} = True")
            out.append(f"        ag_{i} = True")
            out.append(f"        ab_{i} = True")
            out.append(f"        at_{i} = True")
            out.append("    else:")
            out.append(f"        act_{i} = False")
            out.append("        if ns == 0 or ns == 2:")
            out.append(f"            ag_{i} = False")
            out.append(f"            ab_{i} = True")
            out.append(f"            at_{i} = True")
            out.append("        elif ns == 3 or ns == 5:")
            out.append(f"            ag_{i} = True")
            out.append(f"            ab_{i} = False")
            out.append(f"            at_{i} = True")
            out.append("        elif ns == 4 or ns == 6:")
            out.append(f"            ag_{i} = True")
            out.append(f"            ab_{i} = True")
            out.append(f"            at_{i} = False")
            out.append("        else:")
            out.append(f"            ag_{i} = True")
            out.append(f"            ab_{i} = True")
            out.append(f"            at_{i} = True")
        out.append("    return False")
        out.append("")

    # Claim functions
    for i in range(n):
        is_corr = (i in corridor_set)
        for kind, ent, r_self, r_o1, r_o2, o_fn, a_flag in [
            ("g", "GRASS", "rg", "rb", "rt", "og", "ag"),
            ("b", "BUSH",  "rb", "rg", "rt", "ob", "ab"),
            ("t", "TREE",  "rt", "rg", "rb", "ot", "at"),
        ]:
            out.append(f"def cl_{i}_{kind}():")
            out.append(f"    global v_{i}")
            out.append(f"    global {r_o1}_{i}")
            out.append(f"    global {r_o2}_{i}")
            out.append(f"    global w_{i}")
            if is_corr:
                out.append(f"    global act_{i}")
            out.append(f"    if {r_self}_{i}:")
            out.append("        return True")
            out.append(f"    v_{i} = {o_fn}_{i}")
            out.append(f"    {r_o1}_{i} = True")
            out.append(f"    {r_o2}_{i} = True")
            out.append(f"    w_{i} = {ent}")
            if is_corr:
                out.append(f"    act_{i} = {a_flag}_{i}")
            out.append("    return False")
            out.append("")

    out.append("REJECT_WISH = {")
    for i, (x, y) in enumerate(cells):
        out.append(f"    (GRASS, ({x}, {y})): cl_{i}_g,")
        out.append(f"    (BUSH, ({x}, {y})): cl_{i}_b,")
        out.append(f"    (TREE, ({x}, {y})): cl_{i}_t,")
    out.append("}")
    out.append("")

    out.append("remaining = 0")
    out.append("to_harvest = 0")
    for i in range(n):
        out.append(f"v_{i} = gr_n_{i}")
        out.append(f"og_{i} = noop_gr_{i}")
        out.append(f"ob_{i} = gg_b_{i}")
        out.append(f"ot_{i} = gg_t_{i}")
        out.append(f"rg_{i} = False")
        out.append(f"rb_{i} = False")
        out.append(f"rt_{i} = False")
        out.append(f"st_{i} = 0")
        out.append(f"w_{i} = None")
        out.append(f"wd_{i} = False")
        if i in corridor_set:
            out.append(f"dv_{i} = gr_n_{i}")
            out.append(f"act_{i} = False")
            out.append(f"ag_{i} = False")
            out.append(f"ab_{i} = True")
            out.append(f"at_{i} = True")
    out.append("")

    out.append("def count_active():")
    out.append("    return " + " + ".join(f"(st_{i} == 1)" for i in range(n)))
    out.append("")
    out.append('if __name__ == "__main__":')
    out.append("    lb_carrots_single()")
    out.append("")
    return "\n".join(out)


def generate(params, template=None):
    if template is not None:
        raise ValueError("独立生成器不接受母版文件")
    return generate_corridor_fsm(
        size=int(params.get("size", 8)),
        target_D=int(params.get("target_D", 16)),
        wet_laps=tuple(params.get("wet_laps", ())),
        use_fast_harv=bool(params.get("use_fast_harv", True)),
        fast_safe_before=int(params.get("fast_safe_before", 30)),
        fast_safe_after=int(params.get("fast_safe_after", 30)),
        tail_water_k=int(params.get("tail_water_k", 8)),
        lap0_water=int(params.get("lap0_water", 4)),
        prefer_sg_pick=bool(params.get("prefer_sg_pick", True)),
        dyn_tail=bool(params.get("dyn_tail", True)),
        dyn_wet=bool(params.get("dyn_wet", False)),
        finish=params.get("finish", "3:47.491（2026-12-23 Rust 随机 32 轮，8×8 零桥接动态走廊多米诺 FSM）。"),
    )
