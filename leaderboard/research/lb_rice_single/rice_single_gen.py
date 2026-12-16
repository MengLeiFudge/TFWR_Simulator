"""Generate the single-drone rice Torus-20 staggered-layer script."""

# A20: 20-tile non-contractible torus Hamiltonian cycle starting at (0, 0).
# Wraps once across (7, 0) -> (0, 0) so A1 never crosses a wrap edge, and
# V \ A20 is a single connected 44-tile torus Hamiltonian cycle B44.
A20 = (
    (0, 0),
    (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6),
    (2, 6), (3, 6), (4, 6), (5, 6), (6, 6),
    (6, 5), (6, 4), (6, 3), (6, 2), (6, 1), (6, 0),
    (7, 0),
)

# B44: 44-tile torus Hamiltonian cycle starting at (7, 1) (1 step North of A20[-1])
# and ending at (7, 2) (1 step East of (6, 2) in A20).
_B44_BASE = (
    (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5),
    (3, 5), (3, 4), (3, 3), (3, 2), (3, 1),
    (4, 1), (4, 2), (4, 3), (4, 4), (4, 5),
    (5, 5), (5, 4), (5, 3), (5, 2), (5, 1), (5, 0),
    (5, 7), (6, 7), (7, 7),
    (7, 6), (7, 5), (7, 4), (7, 3), (7, 2), (7, 1),
    (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7),
    (1, 7), (2, 7), (3, 7), (4, 7), (4, 0), (3, 0),
)


def _rotate_cycle(cycle, start, end):
    idx = cycle.index(start)
    rot = list(cycle[idx:]) + list(cycle[:idx])
    if rot[-1] != end:
        rot = [rot[0]] + list(reversed(rot[1:]))
    assert rot[0] == start and rot[-1] == end
    return tuple(rot)


B44 = _rotate_cycle(_B44_BASE, (7, 1), (7, 2))
A20_3 = _rotate_cycle(A20, (6, 2), (6, 1))


def _torus_step(p0, p1):
    x0, y0 = p0
    x1, y1 = p1
    dx = (x1 - x0) % 8
    dy = (y1 - y0) % 8
    steps = []
    if dx <= 4:
        steps.extend(["East"] * dx)
    else:
        steps.extend(["West"] * (8 - dx))
    if dy <= 4:
        steps.extend(["North"] * dy)
    else:
        steps.extend(["South"] * (8 - dy))
    return steps


def _verify_geometry():
    assert len(A20) == 20 and len(set(A20)) == 20
    assert len(B44) == 44 and len(set(B44)) == 44
    assert len(set(A20) | set(B44)) == 64
    for name, cyc in (("A20", A20), ("B44", B44), ("A20_3", A20_3)):
        for i in range(len(cyc)):
            assert len(_torus_step(cyc[i], cyc[(i + 1) % len(cyc)])) == 1, name
    assert len(_torus_step(A20[-1], B44[0])) == 1
    assert len(_torus_step(B44[-1], A20_3[0])) == 1
    assert len(_torus_step(A20_3[-1], B44[0])) == 1


def _emit_moves(lines, indent, p0, p1):
    for d in _torus_step(p0, p1):
        lines.append(f"{indent}move({d})")


def _emit_band(lines, indent, water_b0=False, a_retop_count=0, skip_b2_tail=0,
               check_all_a2=True, b2_check_head=8, b3_check_from=32):
    cur = (0, 0)
    # A1: dig to Clay + plant (+ water)
    for idx, pt in enumerate(A20):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        else:
            # First Clay chunk begins at z <= -16, so 15 blind digs at (0,0) never overshoot.
            for _ in range(15):
                lines.append(f"{indent}dig()")
        lines.append(f"{indent}while not plant(Rice):")
        lines.append(f"{indent}    dig()")
        if water_b0:
            lines.append(f"{indent}use_item(Water, 4)")
        elif idx < a_retop_count:
            lines.append(f"{indent}use_item(Water, 3)")
    # A2: harvest L1 + dig Dry_Rice_Terrace (caves B's Dirt straight to L1 Clay!) + plant L2
    _emit_moves(lines, indent, cur, A20[0])
    cur = A20[0]
    for idx, pt in enumerate(A20):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        if check_all_a2 or idx < 16:
            lines.append(f"{indent}while not can_harvest():")
            lines.append(f"{indent}    continue")
        lines.append(f"{indent}harvest()")
        lines.append(f"{indent}dig()")
        lines.append(f"{indent}plant(Rice)")
    # B1: dig remaining Dirt (mostly 0 digs) + plant (+ Band-0 water)
    _emit_moves(lines, indent, cur, B44[0])
    cur = B44[0]
    for idx, pt in enumerate(B44):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        lines.append(f"{indent}while not plant(Rice):")
        lines.append(f"{indent}    dig()")
        if water_b0:
            lines.append(f"{indent}use_item(Water, 4)")
    # B2: harvest L1 + dig + plant L2 (Band 5 skips last skip_b2_tail tiles)
    _emit_moves(lines, indent, cur, B44[0])
    cur = B44[0]
    b2_limit = len(B44) - skip_b2_tail
    for idx, pt in enumerate(B44):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        if idx < b2_check_head:
            lines.append(f"{indent}while not can_harvest():")
            lines.append(f"{indent}    continue")
        lines.append(f"{indent}harvest()")
        if idx < b2_limit:
            lines.append(f"{indent}dig()")
            lines.append(f"{indent}plant(Rice)")
    # A3: harvest L2 on A (planted ~11s earlier -> guaranteed ripe)
    _emit_moves(lines, indent, cur, A20_3[0])
    cur = A20_3[0]
    for idx, pt in enumerate(A20_3):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        lines.append(f"{indent}harvest()")
    # B3: harvest L2 on B (same order as B2)
    b3_pts = B44[:b2_limit]
    _emit_moves(lines, indent, cur, b3_pts[0])
    cur = b3_pts[0]
    for idx, pt in enumerate(b3_pts):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        if idx >= b3_check_from:
            lines.append(f"{indent}while not can_harvest():")
            lines.append(f"{indent}    continue")
        lines.append(f"{indent}harvest()")


def generate(params, template=None):
    del template
    _verify_geometry()
    time_note = params.get("time", "本生成版本尚无完整实机成绩。")
    rt_b3_count = int(params.get("retop_b3_count", 13))
    b6_water_from = int(params.get("b6_water_from", 10))
    check_all_a2 = bool(params.get("check_all_a2", True))
    b2_check_head = int(params.get("b2_check_head", 8))
    b3_check_from = int(params.get("b3_check_from", 32))

    lines = [
        "from __builtins__ import *",
        f"# 完整轮时间：{time_note}",
        "",
        "",
        "def lb_rice_single():",
        "    Rice = Entities.Rice",
        "    Water = Items.Water",
    ]
    # Band 0: establish initial water across all 64 tiles (preserved across clear()).
    _emit_band(lines, "    ", water_b0=True, check_all_a2=check_all_a2,
               b2_check_head=b2_check_head, b3_check_from=b3_check_from)
    # Bands 1 & 2: identical clean bands after clear().
    lines.append("    _band_plain(Rice)")
    lines.append("    _band_plain(Rice)")
    # Band 3: re-top A[0..rt_b3_count-1] to keep A1->A2 zero-wait through Band 5 & Band 6.
    lines.append("    clear()")
    _emit_band(lines, "    ", a_retop_count=rt_b3_count, check_all_a2=check_all_a2,
               b2_check_head=b2_check_head, b3_check_from=b3_check_from)
    # Band 4: identical clean band after clear().
    lines.append("    _band_plain(Rice)")
    # Band 5: skip last 6 tiles of B2/B3 (122 crops) -> Band 6 runs exact 20-tile A20 (782 total).
    lines.append("    clear()")
    _emit_band(lines, "    ", skip_b2_tail=6, check_all_a2=check_all_a2,
               b2_check_head=b2_check_head, b3_check_from=b3_check_from)
    # Band 6: clear() + 20-tile A20 starting at (0,0); A[0..b6_water_from-1] reuse Band 3 water.
    lines.append("    clear()")
    cur = (0, 0)
    for idx, pt in enumerate(A20):
        if idx > 0:
            _emit_moves(lines, "    ", cur, pt)
            cur = pt
        else:
            for _ in range(15):
                lines.append("    dig()")
        lines.append("    while not plant(Rice):")
        lines.append("        dig()")
        if idx >= b6_water_from:
            lines.append("    use_item(Water, 3)")
    _emit_moves(lines, "    ", cur, A20[0])
    cur = A20[0]
    for idx, pt in enumerate(A20):
        if idx > 0:
            _emit_moves(lines, "    ", cur, pt)
            cur = pt
        lines.append("    while not can_harvest():")
        lines.append("        continue")
        lines.append("    harvest()")

    # Shared helper for Bands 1, 2, 4 (saves ~1,400 lines with <1ms total call cost).
    lines.extend([
        "",
        "",
        "def _band_plain(Rice):",
        "    clear()",
    ])
    _emit_band(lines, "    ", check_all_a2=check_all_a2,
               b2_check_head=b2_check_head, b3_check_from=b3_check_from)

    lines.extend([
        "",
        "",
        'if __name__ == "__main__":',
        "    lb_rice_single()",
        "",
    ])
    return "\n".join(lines)
