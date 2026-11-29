#!/usr/bin/env python3
"""Independent tableau counting by runs of identical column geometry."""

import argparse
from collections import Counter
from itertools import combinations, pairwise
from math import comb, prod

from search import column_height, column_runs, connected_shapes, product_cut, tableau_count


def precedes(left, right, left_top, right_top):
    start = max(left_top, right_top)
    stop = min(left_top + len(left), right_top + len(right))
    return all(left[row - left_top] <= right[row - right_top] for row in range(start, stop))


def add_run(incoming, fillings, length):
    """Apply the weak-order matrix for the remaining columns of this run."""
    predecessors = [[j for j, left in enumerate(fillings[:i]) if precedes(left, right, 0, 0)]
                    for i, right in enumerate(fillings)]
    contribution = active = incoming
    for jumps in range(1, length):
        active = [sum(active[j] for j in choices) for choices in predecessors]
        if not any(active):
            break
        weight = comb(length - 1, jumps)
        contribution = [old + weight * new for old, new in zip(contribution, active)]
    return contribution


def count_column_runs(runs, alphabet, stretch, *, before=(0, ()), after=(0, ())):
    """Count one segment with optional fixed neighboring column fillings."""
    if stretch == 0:
        return 1
    previous_top, first = before
    previous_fillings, previous_counts = [first], [1]
    for top, bottom, width in runs:
        fillings = list(combinations(range(1, alphabet + 1), bottom - top))
        incoming = [sum(count for left, count in zip(previous_fillings, previous_counts)
                        if precedes(left, right, previous_top, top)) for right in fillings]
        previous_counts = add_run(incoming, fillings, stretch * width)
        previous_fillings, previous_top = fillings, top
    next_top, next_filling = after
    return sum(count for filling, count in zip(previous_fillings, previous_counts)
               if precedes(filling, next_filling, previous_top, next_top))


def count_by_columns(outer, inner, alphabet, stretch):
    return count_column_runs(column_runs(outer, inner), alphabet, stretch)


def count_height_two_strip(widths, alphabet, stretch):
    """Transfer by the previous last column's top entry at each one-row shift."""
    if stretch == 0:
        return 1
    previous = [1] + [0] * (alphabet - 2)
    for width in widths:
        length = width * stretch
        ending = [0] * (alphabet - 1)
        for lower, total in enumerate(previous, start=1):
            if total == 0:
                continue
            bottom = comb(length + alphabet - lower, alphabet - lower)
            cross = comb(length + alphabet - 2, alphabet - 1)
            prefix = 0
            for upper in range(1, alphabet):
                current = comb(length + upper - 1, upper - 1) * bottom
                if upper >= lower:
                    current -= comb(length + 1 + upper - lower, upper - lower) * cross
                ending[upper - 1] += total * (current - prefix)
                prefix = current
        previous = ending
    return sum(previous)


def count_extreme_height_strip(widths, alphabet, stretch):
    """Transfer for alternating height-one and height-(alphabet-1) runs."""
    q = alphabet - 1
    other, maximum = 1, 0
    for width in widths:
        length = stretch * width
        other, maximum = (
            comb(length + q - 1, q - 1) * other + comb(length + q - 2, q - 2) * maximum,
            comb(length + q - 1, q) * other + comb(length + q - 2, q - 1) * maximum,
        )
    return other + maximum


def complementary_strip_states(widths, alphabet, height, stretch):
    """Count the two ending states for complementary runs meeting along one row."""
    hooks = [i + j + 1 for i in range(height) for j in range(alphabet - height)]
    denominator = prod(hooks)

    def rectangle(width):
        return prod(width + hook for hook in hooks) // denominator

    other, maximum = 1, 0
    for width in widths:
        total, one_fixed, both_fixed = [rectangle(stretch * width - j) for j in range(3)]
        other, maximum = (
            (total - one_fixed) * other + (total - 2 * one_fixed + both_fixed) * maximum,
            one_fixed * other + (one_fixed - both_fixed) * maximum,
        )
    return other, maximum


def count_complementary_strip(widths, alphabet, height, stretch):
    return sum(complementary_strip_states(widths, alphabet, height, stretch))


def verify(last_size, alphabet):
    totals = Counter()
    for size in range(1, last_size + 1):
        for outer, inner in connected_shapes(size):
            if column_height(outer, inner) > alphabet:
                continue
            for stretch in range(5):
                expected = tableau_count(outer, inner, alphabet, stretch)
                assert count_by_columns(outer, inner, alphabet, stretch) == expected, (
                    outer, inner, alphabet, stretch
                )
                totals['counts'] += 1
            runs = tuple(column_runs(outer, inner))
            position = 0
            for left, right in pairwise(runs):
                position += left[-1]
                if not product_cut(left, right, alphabet):
                    continue
                prefix = tuple(tuple(min(position, item) for item in p) for p in (outer, inner))
                suffix = tuple(tuple(max(item - position, 0) for item in p) for p in (outer, inner))
                for stretch in (1, 2, 3):
                    expected = tableau_count(outer, inner, alphabet, stretch)
                    assert (tableau_count(*prefix, alphabet, stretch) * tableau_count(*suffix, alphabet, stretch)
                            == expected), (outer, inner, position, alphabet, stretch)
                    totals['cuts'] += 1
    print(f"{totals['counts']} independent column counts and {totals['cuts']} product checks at alphabet {alphabet}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--last-size', type=int, default=12)
    parser.add_argument('--alphabet', type=int, default=4)
    args = parser.parse_args()
    verify(args.last_size, args.alphabet)
