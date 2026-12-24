"""Generate the single-drone rice Torus-22 9-band staggered-layer script."""

# A22: 22-tile non-contractible torus Hamiltonian cycle starting at (0, 0)
# and ending at (0, 7). Every internal edge is a non-wrapping grid step so A1
# never crosses a wrap edge (avoiding extra cave-in shafts), while wrapping once
# across (0, 7) -> (0, 0). Only 9 tiles of B42 are at non-wrapping distance >= 2.
A22 = (
    (0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1),
    (6, 2), (6, 3), (6, 4), (6, 5), (6, 6),
    (5, 6), (4, 6), (3, 6), (3, 5), (2, 5), (1, 5), (0, 5), (0, 6), (0, 7),
)

# B42: 42-tile torus Hamiltonian cycle covering V \ A22, starting at (1, 7)
# (1 step East of A22[-1] = (0, 7)) and ending at (1, 6) (1 step East of (0, 6)).
B42 = (
    (1, 7), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0),
    (7, 1), (7, 2), (0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2),
    (5, 3), (5, 4), (5, 5), (4, 5), (4, 4), (4, 3), (3, 3), (3, 4),
    (2, 4), (2, 3), (1, 3), (1, 4), (0, 4), (0, 3), (7, 3), (7, 4),
    (7, 5), (7, 6), (7, 7), (6, 7), (5, 7), (4, 7), (3, 7), (2, 7),
    (2, 6), (1, 6),
)


def _rotate_cycle(cycle, start, end):
    idx = cycle.index(start)
    rot = list(cycle[idx:]) + list(cycle[:idx])
    if rot[-1] != end:
        rot = [rot[0]] + list(reversed(rot[1:]))
    assert rot[0] == start and rot[-1] == end
    return tuple(rot)


# A22_3: A22 rotated to start at (0, 6) (1 step West of B42[-1]) and end at
# (0, 7) (1 step West of B42[0]) for zero-jump B2 -> A3 -> B3 transitions.
A22_3 = _rotate_cycle(A22, (0, 6), (0, 7))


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
    assert len(A22) == 22 and len(set(A22)) == 22
    assert len(B42) == 42 and len(set(B42)) == 42
    assert len(set(A22) | set(B42)) == 64
    assert A22[0] == (0, 0)
    # Zero internal wrap edges in A22 so A1 always rides cave-ins smoothly.
    for i in range(len(A22) - 1):
        assert abs(A22[i][0] - A22[i + 1][0]) + abs(A22[i][1] - A22[i + 1][1]) == 1
    for name, cyc in (("A22", A22), ("B42", B42), ("A22_3", A22_3)):
        for i in range(len(cyc)):
            assert len(_torus_step(cyc[i], cyc[(i + 1) % len(cyc)])) == 1, name
    assert len(_torus_step(A22[-1], B42[0])) == 1
    assert len(_torus_step(B42[-1], A22_3[0])) == 1
    assert len(_torus_step(A22_3[-1], B42[0])) == 1


def _emit_moves(lines, indent, p0, p1):
    for d in _torus_step(p0, p1):
        lines.append(f"{indent}move({d})")


def _emit_band(lines, indent, water_b0=False, a_retop_count=0, b2_replant=0,
               b2_check_all=True, b3_check_all=True):
    cur = (0, 0)
    # A1: dig to Clay + plant (+ water)
    for idx, pt in enumerate(A22):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        else:
            # First Clay chunk begins at z <= -16, so 15 blind digs at (0,0) never overshoot.
            for _ in range(15):
                lines.append(f"{indent}dig()")
        lines.append(f"{indent}while not plant(Rice):")
        lines.append(f"{indent}    dig()")
        if water_b0 or idx < a_retop_count:
            lines.append(f"{indent}use_item(Water, 4)")
    # A2: harvest L1 + dig Dry_Rice_Terrace (caves B42 Dirt straight to L1 Clay) + plant L2
    _emit_moves(lines, indent, cur, A22[0])
    cur = A22[0]
    for idx, pt in enumerate(A22):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        lines.append(f"{indent}while not can_harvest():")
        lines.append(f"{indent}    continue")
        lines.append(f"{indent}harvest()")
        lines.append(f"{indent}dig()")
        lines.append(f"{indent}plant(Rice)")
    # B1: dig remaining Dirt + plant (+ Band-0 water)
    _emit_moves(lines, indent, cur, B42[0])
    cur = B42[0]
    for idx, pt in enumerate(B42):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        lines.append(f"{indent}while not plant(Rice):")
        lines.append(f"{indent}    dig()")
        if water_b0:
            lines.append(f"{indent}use_item(Water, 4)")
    # B2: harvest L1 + replant first b2_replant tiles on L2
    _emit_moves(lines, indent, cur, B42[0])
    cur = B42[0]
    for idx, pt in enumerate(B42):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        if b2_check_all:
            lines.append(f"{indent}while not can_harvest():")
            lines.append(f"{indent}    continue")
        lines.append(f"{indent}harvest()")
        if idx < b2_replant:
            lines.append(f"{indent}dig()")
            lines.append(f"{indent}plant(Rice)")
    # A3: harvest L2 on A (planted >7s earlier -> guaranteed ripe)
    _emit_moves(lines, indent, cur, A22_3[0])
    cur = A22_3[0]
    for idx, pt in enumerate(A22_3):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        lines.append(f"{indent}harvest()")
    # B3: harvest L2 on B (only emitted when b2_replant > 0)
    if b2_replant > 0:
        b3_pts = B42[:b2_replant]
        _emit_moves(lines, indent, cur, b3_pts[0])
        cur = b3_pts[0]
        for idx, pt in enumerate(b3_pts):
            if idx > 0:
                _emit_moves(lines, indent, cur, pt)
                cur = pt
            if b3_check_all:
                lines.append(f"{indent}while not can_harvest():")
                lines.append(f"{indent}    continue")
            lines.append(f"{indent}harvest()")


def generate(params=None, template=None):
    del template
    params = params or {}
    _verify_geometry()
    time_note = params.get("time", "本生成版本尚无完整实机成绩。")
    rt_b4_count = int(params.get("retop_b4_count", 11))
    b7_replant = int(params.get("b7_replant", 3))
    b8_replant = int(params.get("b8_replant", 5))
    assert 9 * (len(A22) * 2 + len(B42)) + b7_replant + b8_replant == 782

    lines = [
        "from __builtins__ import *",
        f"# 完整轮时间：{time_note}",
        "",
        "",
        "def lb_rice_single():",
        "    Rice = Entities.Rice",
        "    Water = Items.Water",
    ]
    # Band 0: initial water across all 64 tiles (preserved across clear()), 86 crops.
    _emit_band(lines, "    ", water_b0=True, b2_replant=0, b2_check_all=False)
    # Bands 1..3: identical early clean bands (high water -> B2 guaranteed ripe), 3x86 crops.
    lines.append("    _band_early(Rice)")
    lines.append("    _band_early(Rice)")
    lines.append("    _band_early(Rice)")
    # Band 4: re-top A22[0..rt_b4_count-1] with Water(4) to keep A2 zero-wait through Band 8.
    lines.append("    clear()")
    _emit_band(lines, "    ", a_retop_count=rt_b4_count, b2_replant=0, b2_check_all=False)
    # Bands 5..6: identical late clean bands with full B2 maturity checks, 2x86 crops.
    lines.append("    _band_late(Rice)")
    lines.append("    _band_late(Rice)")
    # Band 7: 86 + b7_replant crops (full B2/B3 checks).
    lines.append("    clear()")
    _emit_band(lines, "    ", b2_replant=b7_replant, b2_check_all=True, b3_check_all=True)
    # Band 8: 86 + b8_replant crops -> 782 crops = 100,096 Rice.
    lines.append("    clear()")
    _emit_band(lines, "    ", b2_replant=b8_replant, b2_check_all=True, b3_check_all=True)

    # Shared helpers for Bands 1..3 and Bands 5..6 (saves ~1,800 lines with <1ms total call cost).
    lines.extend([
        "",
        "",
        "def _band_early(Rice):",
        "    clear()",
    ])
    _emit_band(lines, "    ", b2_replant=0, b2_check_all=False)

    lines.extend([
        "",
        "",
        "def _band_late(Rice):",
        "    clear()",
    ])
    _emit_band(lines, "    ", b2_replant=0, b2_check_all=True)

    lines.extend([
        "",
        "",
        'if __name__ == "__main__":',
        "    lb_rice_single()",
        "",
    ])
    return "\n".join(lines)


if __name__ == "__main__":
    import sys
    out = generate()
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
            f.write(out)
    else:
        print(out)
