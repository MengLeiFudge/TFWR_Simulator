"""Small exhaustive checks for the offline planner. Run with unittest discovery."""
from builtins import len, list, max, min, range, set, sum
from itertools import combinations, pairwise, product
import unittest

from dispatch import broadcast, relay, split_route, tiles, visit_order, walk
import export_m_cache_next_gen as mc


class DispatchTest(unittest.TestCase):
    def test_wrap_and_boundaries(self):
        self.assertEqual(walk(8, (0, 0), (7, 1)), ('West', 'North'))
        self.assertEqual(walk(8, (0, 0), (7, 1), wrap=False), ('East',) * 7 + ('North',))
        self.assertEqual(walk(8, (4, 4), (0, 0)), ('East',) * 4 + ('North',) * 4)
        with self.assertRaises(ValueError):
            walk(8, (0, 0), (8, 1))

    def test_packed_offsets(self):
        for n in (8, 27, 32):
            table = mc.period(n)
            for dx, dy in product(range(1 - n, n), repeat=2):
                offset = mc.pack(dx, dy, n)
                self.assertEqual(table[offset], (dx % n, dy % n))

    def test_visit_order(self):
        stops = [(0, 0), (3, 0), (1, 0), (2, 0)]
        self.assertEqual(visit_order(8, stops), [(0, 0), (1, 0), (2, 0), (3, 0)])
        self.assertEqual(visit_order(8, [(0, 0), (7, 0), (1, 0)]), [(0, 0), (7, 0), (1, 0)])
        with self.assertRaises(ValueError):
            visit_order(8, stops * 5)

    def test_tiles(self):
        for width in (1, 2, 4, 8, 16, 32):
            routes = tiles(32, width, 32 // width, (2, 4))
            self.assertEqual(len(routes), 32)
            self.assertEqual({p for route in routes for p in route}, set(product(range(32), repeat=2)))
            for route in routes:
                self.assertEqual(len(route), 32)
                self.assertTrue(all(len(walk(32, a, b)) == 1 for a, b in pairwise(route)))
        with self.assertRaises(ValueError):
            tiles(32, 5, 6)

    def test_relay(self):
        lanes = [[(x, y) for x in range(25, 13, -1)] for y in (6, 9, 12)]
        routes = relay(lanes)
        self.assertEqual([r[-1] for r in routes], [(14, 12), (15, 12), (16, 12)])
        self.assertCountEqual(sum(routes, []), sum(lanes, []))
        self.assertEqual(lanes[1][-1], (14, 9))

    def test_load_cuts_against_enumeration(self):
        for work in product((0, 1, 4), repeat=5):
            for ready in ([0, 3, 2], [5, 0, 0]):
                runs = split_route(list(work), ready)
                self.assertEqual([i for r in runs for i in r], list(range(5)))
                self.assertTrue(all(runs))
                actual = max(t + sum(work[i] for i in r) for t, r in zip(ready, runs, strict=True))
                optimum = min(max(ready[0] + sum(work[:a]), ready[1] + sum(work[a:b]),
                                  ready[2] + sum(work[b:])) for a, b in combinations(range(1, 5), 2))
                self.assertEqual(actual, optimum)

    def test_spawn_tree(self):
        for work in product(range(4), repeat=5):
            plan = broadcast(list(work), spawn=2)
            seen = set()

            def visit(worker, time):
                self.assertNotIn(worker, seen)
                seen.add(worker)
                for child in plan.children[worker]:
                    time += 2
                    visit(child, time)
                self.assertEqual(plan.finish[worker], time + work[worker])

            visit(plan.root, 0)
            self.assertEqual(len(seen), len(work))
            # Kraft inequality for the binary tree of simultaneous launches.
            deadline = max(plan.finish) - 1
            self.assertGreater(sum(2 ** (-((deadline - t) // 2)) for t in work), 1)
        self.assertEqual(broadcast([0] * 32).finish, (5,) * 32)
        with self.assertRaises(ValueError):
            broadcast([0] * 33)


if __name__ == '__main__':
    unittest.main()
