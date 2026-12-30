"""Generate the single-drone rice A23/B41 (d2=4, exM=1) B1->A3->B2 9-band script."""

# A23: 23-tile non-wrapping path starting at (0, 0) and ending at (0, 6).
# Swapping phase order to B1 -> A3 -> B2 frees B41 from having to be a closed
# torus cycle (a Hamiltonian path suffices), unlocking odd-size |A| = 23 with
# only d2 = 4 isolated non-wrapping tiles in B41 and exM = 1 (2 steps (0,6)->(0,0)).
A23 = (
    (0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (3, 3), (3, 2),
    (3, 1), (4, 1), (5, 1), (6, 1), (6, 2), (6, 3), (6, 4), (6, 5),
    (6, 6), (5, 6), (4, 6), (3, 6), (2, 6), (1, 6), (0, 6),
)

# B41: 41-tile torus Hamiltonian path covering V \ A23, starting at (7, 6)
# (1 step West of A23[-1] = (0, 6)) and ending at (1, 0) (1 step East of (0, 0)).
B41 = (
    (7, 6), (7, 5), (0, 5), (1, 5), (2, 5), (3, 5), (4, 5), (5, 5),
    (5, 4), (5, 3), (5, 2), (4, 2), (4, 3), (4, 4), (3, 4), (2, 4),
    (1, 4), (0, 4), (7, 4), (7, 3), (7, 2), (7, 1), (7, 0), (6, 0),
    (5, 0), (4, 0), (3, 0), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7),
    (0, 7), (1, 7), (2, 7), (2, 0), (2, 1), (2, 2), (1, 2), (1, 1),
    (1, 0),
)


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
    assert len(A23) == 23 and len(set(A23)) == 23
    assert len(B41) == 41 and len(set(B41)) == 41
    assert len(set(A23) | set(B41)) == 64
    assert A23[0] == (0, 0)
    # Zero internal wrap edges in A23 so A1 rides non-wrapping cave-ins smoothly.
    for i in range(len(A23) - 1):
        assert abs(A23[i][0] - A23[i + 1][0]) + abs(A23[i][1] - A23[i + 1][1]) == 1
    for i in range(len(B41) - 1):
        assert len(_torus_step(B41[i], B41[i + 1])) == 1
    # Zero-jump transitions: A2[-1] -> B1[0], B1[-1] -> A3[0], A3[-1] -> B2[0].
    assert len(_torus_step(A23[-1], B41[0])) == 1
    assert len(_torus_step(B41[-1], A23[0])) == 1


def _emit_moves(lines, indent, p0, p1):
    for d in _torus_step(p0, p1):
        lines.append(f"{indent}move({d})")


def _build_dyn_thresholds(static_b4_count, scale, b8_factor, band_hi):
    dyn = {}
    for band in range(5, 9):
        hi = band_hi[band]
        bf = b8_factor if band == 8 else 1.0
        for idx in range(static_b4_count, hi):
            # A1 -> A2 elapsed window in seconds for tile idx on A23.
            win = 2.39 + 0.072 * idx
            w_req = (7.2 / win - 1.0) / 4.0
            dyn[(band, idx)] = round(w_req * scale * bf, 3)
    return dyn


def _a2_check_indices(band, static_b4_count):
    # Bands 0..3 keep high water (>0.62 -> max grow <2.07s << 2.39s).
    # Static Band-4 Water(4) tiles have water >0.74 through Band 6.
    if band <= 3:
        return set()
    if band == 4:
        return set(range(static_b4_count, 12))
    if band == 5:
        return set(range(static_b4_count, 14))
    if band == 6:
        return set(range(static_b4_count, 17))
    if band == 7:
        return set(range(0, 21))
    return set(range(0, 23))


def _emit_band(lines, indent, band, skip_l2, static_b4_count, dyn_rules):
    if band > 0:
        lines.append(f"{indent}clear()")
    cur = (0, 0)
    # A1: dig to Clay + plant (+ initial or selective water)
    for idx, pt in enumerate(A23):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        else:
            # OpenSimplexNoise.Evaluate(0, 0) == 0.0 identically -> D(0,0) in {19, 20}.
            for _ in range(19):
                lines.append(f"{indent}dig()")
        if idx == 0:
            lines.append(f"{indent}if not plant(Rice):")
            lines.append(f"{indent}    dig()")
            lines.append(f"{indent}    plant(Rice)")
        else:
            lines.append(f"{indent}while not plant(Rice):")
            lines.append(f"{indent}    dig()")
        if band == 0 or (band == 4 and idx < static_b4_count):
            lines.append(f"{indent}use_item(Water, 4)")
        elif (band, idx) in dyn_rules:
            lines.append(f"{indent}if get_water() < {dyn_rules[(band, idx)]}:")
            lines.append(f"{indent}    use_item(Water, 4)")
    # A2: harvest L1 + dig Dry_Rice_Terrace (caves B41 Dirt to L1 Clay) + plant L2
    _emit_moves(lines, indent, cur, A23[0])
    cur = A23[0]
    a2_checks = _a2_check_indices(band, static_b4_count)
    for idx, pt in enumerate(A23):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        if idx in a2_checks:
            lines.append(f"{indent}while not can_harvest():")
            lines.append(f"{indent}    continue")
        lines.append(f"{indent}harvest()")
        if idx not in skip_l2:
            lines.append(f"{indent}dig()")
            lines.append(f"{indent}plant(Rice)")
    # B1: dig remaining Dirt + plant (+ Band-0 water)
    _emit_moves(lines, indent, cur, B41[0])
    cur = B41[0]
    for idx, pt in enumerate(B41):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        lines.append(f"{indent}while not plant(Rice):")
        lines.append(f"{indent}    dig()")
        if band == 0:
            lines.append(f"{indent}use_item(Water, 4)")
    # A3 BEFORE B2: widens B1 -> B2 growth window from ~3.10s to ~4.55s (zero B2 waits/checks)
    # and transitions A3[-1] = (0, 6) -> B41[0] = (7, 6) in 1 step.
    a3_pts = [pt for idx, pt in enumerate(A23) if idx not in skip_l2]
    _emit_moves(lines, indent, cur, a3_pts[0])
    cur = a3_pts[0]
    for idx, pt in enumerate(a3_pts):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        lines.append(f"{indent}harvest()")
    # B2: harvest L1 on B41 (window ~4.55s >> 3.44s worst Band-8 grow -> guaranteed ripe)
    _emit_moves(lines, indent, cur, B41[0])
    cur = B41[0]
    for idx, pt in enumerate(B41):
        if idx > 0:
            _emit_moves(lines, indent, cur, pt)
            cur = pt
        lines.append(f"{indent}harvest()")


def generate(params=None, template=None):
    del template
    params = params or {}
    _verify_geometry()
    time_note = params.get("time", "本生成版本尚无完整实机成绩。")
    b0_skip_idx = int(params.get("b0_skip_l2_idx", 2))
    static_b4_count = int(params.get("static_b4_count", 5))
    dyn_scale = float(params.get("dyn_scale", 0.98))
    b8_factor = float(params.get("b8_factor", 0.88))
    band_hi = {
        5: int(params.get("b5_dyn_hi", 10)),
        6: int(params.get("b6_dyn_hi", 13)),
        7: int(params.get("b7_dyn_hi", 16)),
        8: int(params.get("b8_dyn_hi", 17)),
    }
    assert 9 * (len(A23) * 2 + len(B41)) - 1 == 782
    dyn_rules = _build_dyn_thresholds(static_b4_count, dyn_scale, b8_factor, band_hi)

    lines = [
        "from __builtins__ import *",
        f"# 完整轮时间：{time_note}",
        "",
        "",
        "def lb_rice_single():",
        "    Rice = Entities.Rice",
        "    Water = Items.Water",
    ]
    # Band 0: initial Water(4) across all 64 tiles; skip L2 at zero-loss A23[b0_skip_idx] -> 86 crops.
    _emit_band(lines, "    ", 0, {b0_skip_idx}, static_b4_count, dyn_rules)
    # Bands 1..3: identical clean early bands (3 x 87 crops).
    lines.append("    _band_early(Rice)")
    lines.append("    _band_early(Rice)")
    lines.append("    _band_early(Rice)")
    # Bands 4..8: Band 4 static A[0..4] re-top + Bands 5..8 selective borderline get_water() (5 x 87 crops).
    for band in range(4, 9):
        _emit_band(lines, "    ", band, set(), static_b4_count, dyn_rules)

    lines.extend([
        "",
        "",
        "def _band_early(Rice):",
    ])
    _emit_band(lines, "    ", 1, set(), static_b4_count, dyn_rules)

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
