"""Enumerate small Dyck paths independently of the certificate recurrences."""

import unittest
from itertools import combinations
from math import comb

from replay import by_first_return, weighted_catalan


def literal_paths(n):
    """Yield each balanced path's step string and its weight at k = 2."""
    for positions in combinations(range(2 * n), n):
        up_steps = set(positions)
        height = 0
        weight = 1
        steps = []
        for step in range(2 * n):
            if step in up_steps:
                steps.append("U")
                weight *= (2 * height + 1) ** 4
                height += 1
            else:
                steps.append("D")
                height -= 1
                if height < 0:
                    break
        else:
            yield "".join(steps), weight


class LiteralPathsTests(unittest.TestCase):
    def test_two_paths_at_semilength_two(self):
        self.assertEqual(dict(literal_paths(2)), {"UUDD": 81, "UDUD": 1})

    def test_counts_and_weights_through_semilength_eight(self):
        for n in range(9):
            with self.subTest(n=n):
                paths = list(literal_paths(n))
                total = sum(weight for _, weight in paths)
                self.assertEqual(len(paths), comb(2 * n, n) // (n + 1))
                self.assertEqual(total, weighted_catalan(2, n))
                self.assertEqual(total, by_first_return(2, n))


if __name__ == "__main__":
    unittest.main()
