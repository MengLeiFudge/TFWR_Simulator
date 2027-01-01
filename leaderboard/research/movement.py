"""Adapt the m_cache exporter to generated TFWR leaderboard scripts."""
from builtins import bool, int, range, set, str, tuple
import re

import export_m_cache_next_gen as mc


def move_block(size: int, *, checked: bool = False) -> str:
    """Emit a packed move with private tables. Mining must propagate failed moves."""
    feature = mc.parse_feature('move_to@nextgen:as=mc_go')
    raw = mc.build([feature], [size], compact=True)
    if checked:
        if raw.count('\t\tmove(direction)') != 1 or raw.count('\treturn destination') != 1:
            raise ValueError('Unexpected m_cache movement body')
        raw = raw.replace('\t\tmove(direction)', '\t\tif not move(direction):\n\t\t\treturn False')
        raw = raw.replace('\treturn destination', '\treturn True')
    names = set(re.findall(r'^(\w+) = ', raw, re.M))
    return re.sub(r'\b\w+\b', lambda m: 'mc_' + m[0] if m[0] in names else m[0], raw.expandtabs(4)).strip()


def distance_block(size: int) -> str:
    feature = mc.parse_feature('get_distance@nextgen:as=mc_dist')
    return mc.build([feature], [size], compact=True).expandtabs(4).strip()


def positions(size: int) -> tuple[int, ...]:
    return tuple(mc.pack(i % size, i // size, size) for i in range(size * size))


def route_functions(size: int, prefix: str) -> str:
    """Keep board-specific move functions and index them by packed displacement."""
    entries = [f'{prefix}_{p[0]}_{p[1]}' if p else 'None' for p in mc.period(size)]
    return '(' + ', '.join(entries) + ')'
