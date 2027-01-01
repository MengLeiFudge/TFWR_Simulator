"""Generate isolated launch experiments against the current production scripts."""
from builtins import len, list, max, min, range, str, sum
import json
from pathlib import Path

from dispatch import broadcast, tiles, walk
from lb_hay import hay_multi_gen

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / '.codex/tests/dispatch'


def sunflowers() -> str:
    source = (ROOT / 'leaderboard/scripts/lb_sunflowers.py').read_text(encoding='utf8')
    # Preserve the local 4x8 serpentine tables, varying only the global offset.
    def candidate(dx, dy):
        regions = tiles(32, 4, 8, (dx, dy))
        legs = [walk(32, (0, 0), region[0]) for region in regions]
        plan = broadcast(list(map(len, legs)))
        return (max(plan.finish), sum(plan.finish), dx, dy), plan, legs

    score, plan, legs = min(candidate(x, y) for x in range(4) for y in range(8))
    lines = [f'    launch_{plan.root}(get_time())', '']
    for i, leg in enumerate(legs):
        lines.extend(['', f'def launch_{i}(began):'])
        lines.extend(f'    spawn_drone(launch_{child}, began)' for child in plan.children[i])
        lines.extend(f'    move({step})' for step in leg)
        lines.extend([f'    sunflower_worker({i}, began)', ''])
    print('sunflowers: latest arrival in actions, total, offset', score)
    start = source.index('    sunflower_launch(0, 32, get_time())')
    end = source.index('    current = 0', source.index('def sunflower_worker(owner, began):'))
    lines.extend(['', 'def sunflower_worker(owner, began):', ''])
    source = source[:start] + '\n'.join(lines) + source[end:]
    return source[:source.index('def sunflower_move(')] + source[source.index('def sunflower_wait('):]


def hay() -> str:
    folder = Path(hay_multi_gen.__file__).parent
    recipe = json.loads((folder / 'lb_hay.codegen.json').read_text(encoding='utf8'))
    policy = json.loads((ROOT / recipe['template']).read_text(encoding='utf8'))
    startup = policy['flat_startup']
    work = []
    for route in startup['routes']:
        if route[0] != [0, 0]:
            raise ValueError('launch tree requires a common origin')
        moves = sum(len(walk(32, a, b)) for a, b in zip(route, route[1:]))
        work.append(moves + len(route) - 2)  # Plant on every intermediate stop.
    plan = broadcast(work)
    print('hay: latest warm-up arrival in actions', max(plan.finish))
    startup['events'] = [[(0, child) for child in row] for row in plan.children]
    source = hay_multi_gen.generate(recipe['params'], json.dumps(policy))
    return source.replace('    launch_0()\n', f'    launch_{plan.root}()\n', 1)


if __name__ == '__main__':
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for name, build in [('sun', sunflowers), ('grass', hay)]:
        lines = build().splitlines()
        lines[1] = '# 完整轮时间：调度试验，待验证。'
        (OUTPUT / f'{name}.py').write_text('\n'.join(lines) + '\n', encoding='utf8')
