#!/usr/bin/env python3
"""Verify and search the leading Ehrhart polynomial when one column run widens."""

import argparse
from math import comb, factorial, prod

from column_transfer import count_by_columns, count_column_runs
from search import (certified_root_count, column_height, column_runs, connected_shapes,
                    dimension, numerator, real_root_count, tableau_count)


def shape_from_runs(runs):
    """Convert run top and bottom row numbers to the two bounding partitions."""
    rows = max(bottom for _, bottom, _ in runs)
    outer = tuple(sum(width for _, bottom, width in runs if bottom >= row) for row in range(1, rows + 1))
    inner = tuple(sum(width for top, _, width in runs if top >= row) for row in range(1, rows + 1))
    return outer, inner


def widen(runs, index, width):
    top, bottom, _ = runs[index]
    return shape_from_runs([*runs[:index], (top, bottom, width), *runs[index + 1:]])


def leading_count(runs, index, alphabet, stretch):
    """Return the leading W coefficient times the rectangular hook product."""
    top, bottom, _ = runs[index]
    height = bottom - top
    core_dimension = height * (alphabet - height)
    left = count_column_runs(runs[:index], alphabet, stretch,
                             after=(top, tuple(range(1, height + 1))))
    right = count_column_runs(runs[index + 1:], alphabet, stretch,
                              before=(top, tuple(range(alphabet - height + 1, alphabet + 1))))
    return stretch ** core_dimension * left * right


def limit_numerator(runs, index, alphabet, degree):
    counts = [leading_count(runs, index, alphabet, n) for n in range(degree + 2)]
    result = [sum((-1) ** j * comb(degree + 1, j) * counts[i - j] for j in range(i + 1))
              for i in range(degree + 2)]
    assert result.pop() == 0 and any(result) and all(c >= 0 for c in result)
    while result[-1] == 0:
        result.pop()
    return result


def verify(last_size):
    checks = 0
    for size in range(1, last_size + 1):
        for outer, inner in connected_shapes(size):
            runs = tuple(column_runs(outer, inner))
            for alphabet in range(max(2, column_height(outer, inner)), 6):
                for index, (top, bottom, _) in enumerate(runs):
                    height = bottom - top
                    r = height * (alphabet - height)
                    hook_product = prod(i + j + 1 for i in range(height) for j in range(alphabet - height))
                    shapes = [widen(runs, index, width) for width in range(1, r + 3)]
                    for n in (1, 2, 3):
                        values = [tableau_count(*shape, alphabet, n) for shape in shapes]
                        for _ in range(r):
                            values = [right - left for left, right in zip(values, values[1:])]
                        expected = factorial(r) * leading_count(runs, index, alphabet, n)
                        assert len(values) == 2 and values[0] == values[1] and hook_product * values[0] == expected
                        checks += 1
    print(f'{checks} exact leading-coefficient comparisons passed', flush=True)


def search(last_size, max_alphabet, root_count):
    for size in range(1, last_size + 1):
        checked = 0
        for outer, inner in connected_shapes(size):
            runs = tuple(column_runs(outer, inner))
            if not inner[0] or len(runs) < 2:
                continue
            for alphabet in range(max(4, column_height(outer, inner) + 1), max_alphabet + 1):
                degree = dimension(outer, inner, alphabet)
                for index in range(len(runs)):
                    candidate = limit_numerator(runs, index, alphabet, degree)
                    if root_count(candidate) < len(candidate) - 1:
                        print(f'NONREAL LIMIT {outer=} {inner=} {alphabet=} {index=} {candidate=}', flush=True)
                        width = runs[index][-1]
                        while True:
                            shape = widen(runs, index, width)
                            coefficients = numerator(*shape, alphabet)
                            if root_count(coefficients) < len(coefficients) - 1:
                                for n in range(degree + 2):
                                    assert count_by_columns(*shape, alphabet, n) == tableau_count(*shape, alphabet, n)
                                assert real_root_count(coefficients) < len(coefficients) - 1
                                print(f'COUNTEREXAMPLE {width=} {shape=} {alphabet=} {coefficients=}', flush=True)
                                return False
                            width *= 2
                    checked += 1
        print(f'outer size {size}: {checked} wide-run limits passed', flush=True)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-through', type=int, default=8)
    parser.add_argument('--search-through', type=int, default=0)
    parser.add_argument('--max-alphabet', type=int, default=7)
    parser.add_argument('--flint', action='store_true')
    args = parser.parse_args()
    verify(args.verify_through)
    if not search(args.search_through, args.max_alphabet, certified_root_count if args.flint else real_root_count):
        raise SystemExit(1)
