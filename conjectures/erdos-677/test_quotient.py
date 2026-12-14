import math
import unittest

from search import quotient, quotient_tables


class QuotientTests(unittest.TestCase):
    def test_residue_tables_match_direct_intervals(self):
        for length in range(5, 25):
            tables = quotient_tables(length)
            for start in range(1, 201):
                interval = range(start, start + length)
                expected = math.prod(interval) // math.lcm(*interval)
                self.assertEqual(
                    quotient(start, tables), expected,
                    f"start={start}, length={length}",
                )


if __name__ == "__main__":
    unittest.main()
