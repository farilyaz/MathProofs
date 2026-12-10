"""Verify compact Searles witnesses and two chamber-wise minimality certificates."""

from fractions import Fraction
from itertools import pairwise

from verify import WEIGHTS, subset_order, verify_chamber

FIRST = (6, 12, 16, 24, 32, 67, 70, 134)
SECOND = (6, 12, 16, 24, 32, 64, 67, 134)
WEIGHT_100 = (6, 12, 24, 33, 48, 96, 98, 100)

# Each entry is (left mask, right mask, integer multiplier).
# Sum the resulting adjacent gaps, then divide by the indicated denominator.
LARGEST = (
    (
        (229, 223, 85), (207, 185, 47), (213, 175, 41), (127, 200, 91),
        (123, 157, 1), (155, 124, 11), (154, 119, 102), (121, 151, 24),
    ),
    (
        (229, 191, 85), (219, 189, 1), (187, 220, 11), (186, 215, 102),
        (217, 183, 24), (127, 168, 91), (143, 121, 47), (149, 111, 41),
    ),
)
TOTAL = (
    (
        (219, 189, 63), (186, 215, 40), (185, 214, 21), (197, 127, 48),
        (126, 195, 52), (111, 153, 67), (143, 120, 4), (149, 110, 66),
    ),
    (
        (191, 232, 71), (219, 189, 76), (186, 215, 19), (207, 185, 10),
        (165, 127, 224), (126, 163, 161), (123, 156, 107), (153, 119, 42),
    ),
)


def verify_gap_bound(weights, order, certificate, target, denominator):
    """Check that the target is a positive combination of unit-bounded gaps."""
    edges = set(pairwise(order))
    rows = []
    coefficients = [0] * len(weights)
    numerator = 0
    for left, right, multiplier in certificate:
        assert (left, right) in edges and multiplier > 0
        row = [(right >> i & 1) - (left >> i & 1) for i in range(len(weights))]
        assert sum(a * b for a, b in zip(row, weights)) == 1
        coefficients = [a + multiplier * b for a, b in zip(coefficients, row)]
        numerator += multiplier
        rows.append(row)
    assert coefficients == [denominator * t for t in target]
    assert numerator == denominator * sum(a * b for a, b in zip(target, weights))
    return rows


def verify_independence(rows):
    """Check uniqueness when all selected gaps must be one."""
    matrix = [[Fraction(value) for value in row] for row in rows]
    for i in range(len(matrix)):
        pivot = next(j for j in range(i, len(matrix)) if matrix[j][i])
        matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
        for j in range(i + 1, len(matrix)):
            ratio = matrix[j][i] / matrix[i][i]
            matrix[j] = [x - ratio * y for x, y in zip(matrix[j], matrix[i])]


def verify():
    orders = [
        verify_chamber(FIRST, "witnesses.csv"),
        verify_chamber(SECOND, "second-chamber-witnesses.csv"),
    ]
    assert orders[0] == subset_order(WEIGHTS)
    assert orders[0] != orders[1]

    for i, (weights, order) in enumerate(zip((FIRST, SECOND), orders)):
        rows = verify_gap_bound(weights, order, LARGEST[i], (0,) * 7 + (1,), 3)
        verify_independence(rows)
        verify_gap_bound(weights, order, TOTAL[i], (1,) * 8, i + 1)
        print(f"{weights}: 35 flippable pairs and facets, "
              f"unique minimum largest weight {weights[-1]}, minimum total {sum(weights)}.")

    verify_chamber(WEIGHT_100, "minimum-witnesses.csv")
    print(f"{WEIGHT_100}: 35 flippable pairs and facets.")


if __name__ == "__main__":
    verify()
