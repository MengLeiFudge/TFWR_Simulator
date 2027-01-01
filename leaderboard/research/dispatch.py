"""Offline movement and launch planning for independent TFWR workers."""
from builtins import bool, int, len, list, max, min, range, str, tuple
from dataclasses import dataclass
from heapq import heapify, heappop, heappush
from itertools import accumulate

import export_m_cache_next_gen as mc

Point = tuple[int, int]


def walk(size: int, start: Point, end: Point, *, wrap: bool = True) -> tuple[str, ...]:
    """Shortest unobstructed leg, x first. Half-turn ties go east or north."""
    if size < 1 or any(not 0 <= v < size for v in (*start, *end)):
        raise ValueError('point outside map')
    return tuple(mc.leg(start, end, size, wrap))


def visit_order(size: int, stops: list[Point], *, wrap: bool = True, loop: bool = False) -> list[Point]:
    """Keep the first stop fixed and preserve the original order on equal cost."""
    if not 1 <= len(stops) <= mc.EXACT_ORDER_LIMIT:
        raise ValueError('exact routing requires 1..16 stops')
    for stop in stops:
        if any(not 0 <= v < size for v in stop):
            raise ValueError('point outside map')
    order = mc.best_order(stops, size, wrap, loop)
    if mc.tour_moves(order, size, wrap, loop) < mc.tour_moves(stops, size, wrap, loop):
        return order
    return stops[:]


def tiles(size: int, width: int, height: int, origin: Point = (0, 0)) -> list[list[Point]]:
    """Partition a torus into equal rectangles, each in serpentine visit order."""
    if min(size, width, height) < 1 or size % width or size % height:
        raise ValueError('tile must divide the map')
    x0, y0 = origin
    return [[((x0 + x + (width - 1 - i if j % 2 else i)) % size, (y0 + y + j) % size)
             for j in range(height) for i in range(width)]
            for y in range(0, size, height) for x in range(0, size, width)]


def relay(lanes: list[list[Point]]) -> list[list[Point]]:
    """Give each earlier scanner a column of stops from later parallel lanes.

    Input lanes run in the same direction and share a common end coordinate
    along the scan axis. Each worker continues along its final column. Transit
    between these stops is not work and must be emitted separately.
    """
    if not lanes or min(map(len, lanes)) < len(lanes):
        raise ValueError('each lane must have at least one stop per scanner')
    paths = []
    for i, lane in enumerate(lanes):
        path = lane[:len(lane) - i]
        path.extend(other[-1 - i] for other in lanes[i + 1:])
        paths.append(path)
    return paths


def split_route(costs: list[int], ready: list[int]) -> list[range]:
    """Minimize latest finish for nonempty contiguous runs in fixed worker order.

    Entry costs must be included in ready and independent of the chosen cuts.
    Each item includes its own work and any fixed travel.
    """
    if not 0 < len(ready) <= len(costs) or min(ready + costs) < 0:
        raise ValueError('expected nonnegative costs and at least one item per worker')
    totals = list(accumulate(costs, initial=0))
    best = {0: 0}
    parents = []
    for i, start in enumerate(ready):
        layer = {}
        cuts = {}
        for end in range(i + 1, len(costs) - len(ready) + i + 2):
            layer[end], cuts[end] = min(
                (max(previous, start + totals[end] - totals[k]), k)
                for k, previous in best.items() if k < end)
        parents.append(cuts)
        best = layer
    end = len(costs)
    parts = []
    for cuts in reversed(parents):
        begin = cuts[end]
        parts.append(range(begin, end))
        end = begin
    return parts[::-1]


@dataclass(frozen=True)
class Launch:
    root: int
    children: tuple[tuple[int, ...], ...]
    finish: tuple[int, ...]


def broadcast(work: list[int], spawn: int = 1) -> Launch:
    """Minimax spawn tree for independent jobs from a common origin.

    Parent and child both resume after one spawn. The two shortest jobs can
    occupy deepest sibling leaves by exchange. Merging them reduces the
    problem to one job costing spawn + max(left, right). No joins or waits.
    """
    if not 1 <= len(work) <= 32 or min(work) < 0 or spawn < 1:
        raise ValueError('expected 1..32 jobs, nonnegative work and positive spawn cost')
    heap = [(cost, i) for i, cost in enumerate(work)]
    heapify(heap)
    children = [[] for _ in work]
    while len(heap) > 1:
        _, parent = heappop(heap)
        cost, child = heappop(heap)
        children[parent].append(child)
        heappush(heap, (cost + spawn, parent))
    # The last merge is the first spawn in the generated program.
    order = tuple(tuple(reversed(row)) for row in children)
    root = heap[0][1]
    finish = work.copy()

    def schedule(worker, time):
        for child in order[worker]:
            time += spawn
            schedule(child, time)
        finish[worker] += time

    schedule(root, 0)
    return Launch(root, order, tuple(finish))
