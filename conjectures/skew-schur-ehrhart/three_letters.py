#!/usr/bin/env python3
"""Continuant formula for arbitrary skew shapes over a three-letter alphabet."""

import argparse
from math import comb

from search import column_height, connected_shapes, tableau_count


def intervals(outer, inner):
    """Return the descending chain of level-two and level-one coordinate bounds."""
    padded = (*outer, 0, 0)
    result = []
    for row, upper in enumerate(outer):
        for level in (2, 1):
            lower = max(inner[row], padded[row + 3 - level])
            bound = min(upper, inner[row - level]) if row >= level else upper
            result.append((lower, bound))
    return result


def count_bounded_chain(bounds, stretch):
    before_previous, previous = 1, 1
    previous_lower = None
    for lower, upper in bounds:
        width = upper - lower
        if width < 0:
            return int(stretch == 0)
        current = (stretch * width + 1) * previous
        if previous_lower is not None:
            overlap = max(upper - previous_lower, 0)
            current -= comb(stretch * overlap + 1, 2) * before_previous
        before_previous, previous = previous, current
        previous_lower = lower
    return previous


def count_overlap_blocks(bounds, stretch):
    """Evaluate the subtraction-free recurrence for three-letter arrays."""
    if not bounds:
        return 1
    widths = [upper - lower for lower, upper in bounds]
    overlaps = [0, *(max(right[1] - left[0], 0) for left, right in zip(bounds, bounds[1:])), 0]
    total = 1
    start = 0
    for end in range(1, len(overlaps)):
        if overlaps[end] != 0:
            continue
        if end == start + 1:
            total *= 1 + stretch * widths[start]
        else:
            left_extra = widths[start] - overlaps[start + 1]
            right_extra = widths[end - 1] - overlaps[end - 1]
            reduced, previous = 1 + stretch * left_extra, 1
            for overlap in overlaps[start + 1:end]:
                x = stretch * overlap
                reduced, previous = (1 + x) * reduced + comb(x + 1, 2) * previous, reduced + x * previous
            total *= reduced + stretch * right_extra * previous
        start = end
    return total


def verify():
    checked = 0
    for size in range(1, 13):
        for outer, inner in connected_shapes(size):
            if column_height(outer, inner) > 3:
                continue
            bounds = intervals(outer, inner)
            for left, middle, right in zip(bounds, bounds[1:], bounds[2:]):
                lower, upper = middle
                if upper > left[0] and right[1] > lower:
                    assert left[0] == right[1], (outer, inner, left, middle, right)
            for stretch in range(9):
                expected = tableau_count(outer, inner, 3, stretch)
                assert count_bounded_chain(bounds, stretch) == expected, (outer, inner, stretch)
                assert count_overlap_blocks(bounds, stretch) == expected, (outer, inner, stretch)
                checked += 1
    print(f'{checked} three-letter continuant comparisons passed')


def prefix_numerator(bounds):
    dimension = sum(upper > lower for lower, upper in bounds)
    counts = [count_bounded_chain(bounds, n) for n in range(dimension + 1)]
    return tuple(sum((-1) ** j * comb(dimension + 1, j) * counts[i - j] for j in range(i + 1))
                 for i in range(dimension + 1))


def interlace(left, right):
    import sympy as sp

    t = sp.Symbol('t')
    polynomials = [sp.Poly.from_list(coefficients[::-1], t) for coefficients in (left, right)]
    # Joint isolation preserves the order and reports common roots in one interval.
    intervals = sp.polys.polytools.intervals(polynomials)
    first, second = ([j for j, (_, roots) in enumerate(intervals) for _ in range(roots.get(i, 0))]
                     for i in range(2))
    assert [len(first), len(second)] == [poly.degree() for poly in polynomials]
    if len(first) > len(second):
        first, second = second, first

    def ordered(a, b):
        return all(x <= y for x, y in zip(a, b))

    if len(second) - len(first) > 1:
        return False
    second_first = ordered(second, first) and ordered(first, second[1:])
    return second_first or (len(first) == len(second) and ordered(first, second) and ordered(second, first[1:]))


def check_prefix_interlacing(last_size):
    checked = set()
    for size in range(4, last_size + 1):
        for outer, inner in connected_shapes(size):
            if column_height(outer, inner) > 3:
                continue
            bounds = intervals(outer, inner)
            previous = prefix_numerator(bounds[:1])
            for end in range(2, len(bounds) + 1):
                current = prefix_numerator(bounds[:end])
                pair = (previous, current)
                if pair not in checked:
                    assert interlace(*pair), (outer, inner, bounds[:end], pair)
                    checked.add(pair)
                previous = current
    print(f'{len(checked)} exact prefix interlacing comparisons passed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--interlacing-through', type=int, default=0)
    args = parser.parse_args()
    verify()
    if args.interlacing_through:
        check_prefix_interlacing(args.interlacing_through)
