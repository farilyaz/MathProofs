#!/usr/bin/env python3
"""Compute the Ehrhart codegree from strict inequalities on free GT coordinates."""

import argparse
from search import (column_height, column_runs, connected_shapes, coordinate_bounds,
                    dimension, numerator)
from wide_run import limit_numerator, widen


def free_bounds(outer, inner, alphabet):
    bounds = {}
    for row in reversed(range(len(outer))):
        for level in range(1, alphabet):
            lower, upper = coordinate_bounds(outer, inner, alphabet, level, row)
            assert lower <= upper
            if lower < upper:
                bounds[level, row] = (lower, upper)
    return bounds


def path_constraints(bounds):
    """Yield (start, end, longest path length) in topological order."""
    lengths = {}
    for end in bounds:
        level, row = end
        paths = {end: 0}
        for predecessor in ((level - 1, row), (level + 1, row + 1)):
            for start, distance in lengths.get(predecessor, {}).items():
                paths[start] = max(paths.get(start, 0), distance + 1)
        lengths[end] = paths
        for start, distance in paths.items():
            yield start, end, distance


def codegree(bounds):
    result = 1
    for start, end, length in path_constraints(bounds):
        gap = bounds[end][1] - bounds[start][0]
        result = max(result, (length + 1 + gap) // gap)
    return result


def widening_threshold(bounds, lower_mark, upper_mark):
    """Return the first positive width with the eventual codegree and that codegree."""
    templates = []
    eventual = 1
    for start, end, distance in path_constraints(bounds):
        lower, upper = bounds[start][0], bounds[end][1]
        length = distance + 2
        increase = lower <= lower_mark and upper >= upper_mark
        if increase:
            templates.append((length, upper - lower - (upper_mark - lower_mark)))
        else:
            gap = upper - lower
            eventual = max(eventual, (length + gap - 1) // gap)
    threshold = max([1, *((length + eventual - 1) // eventual - fixed for length, fixed in templates)])
    return threshold, eventual


def verify(last_size):
    ordinary = widened = minimal = 0
    for size in range(1, last_size + 1):
        for outer, inner in connected_shapes(size):
            runs = tuple(column_runs(outer, inner))
            for alphabet in range(max(2, column_height(outer, inner)), 6):
                bounds = free_bounds(outer, inner, alphabet)
                d = len(bounds)
                assert codegree(bounds) == d + 2 - len(numerator(outer, inner, alphabet))
                ordinary += 1
                left = 0
                for index, (top, bottom, width) in enumerate(runs):
                    threshold, c = widening_threshold(bounds, left, left + width)
                    shape = widen(runs, index, threshold)
                    assert d == dimension(*shape, alphabet)
                    assert c == d + 2 - len(numerator(*shape, alphabet))
                    assert c == d + 2 - len(limit_numerator(runs, index, alphabet, d))
                    if threshold > 1:
                        sooner = widen(runs, index, threshold - 1)
                        assert c < codegree(free_bounds(*sooner, alphabet))
                        minimal += 1
                    widened += 1
                    left += width
    print(f'{ordinary} codegrees, {widened} width thresholds, and {minimal} positive minimality checks passed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-through', type=int, default=9)
    args = parser.parse_args()
    verify(args.verify_through)
