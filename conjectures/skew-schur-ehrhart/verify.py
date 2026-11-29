#!/usr/bin/env python3
"""Replay selected instances by counting chains of horizontal strips."""

import argparse
from functools import cache
from itertools import product
from math import comb

from search import tableau_count, numerator, real_root_count


def count_by_strips(outer, inner, alphabet, stretch):
    outer = tuple(stretch * x for x in outer)
    inner = tuple(stretch * x for x in inner)

    @cache
    def count(current, letters_left):
        if letters_left == 0:
            return int(current == inner)
        if current == inner:
            return 1
        intervals = [range(max(bound, next_row), current[i] + 1)
                     for i, (bound, next_row) in enumerate(zip(inner, (*current[1:], 0)))]
        return sum(count(smaller, letters_left - 1) for smaller in product(*intervals))

    return count(outer, alphabet)


def replay(outer, inner, alphabet):
    # Recover the degree from differences at the full ambient dimension.
    limit = len(outer) * (alphabet - 1)
    counts = [count_by_strips(outer, inner, alphabet, n) for n in range(limit + 2)]
    exact_counts = [tableau_count(outer, inner, alphabet, n) for n in range(limit + 2)]
    assert counts == exact_counts, (outer, inner, alphabet)
    differences = counts
    degree = 0
    while len(differences) > 1:
        differences = [b - a for a, b in zip(differences, differences[1:])]
        if not any(differences):
            break
        degree += 1
    coefficients = [sum((-1) ** j * comb(degree + 1, j) * counts[i - j]
                        for j in range(i + 1)) for i in range(degree + 2)]
    assert coefficients.pop() == 0
    while coefficients[-1] == 0:
        coefficients.pop()
    assert coefficients == numerator(outer, inner, alphabet)
    return coefficients, real_root_count(coefficients)


def partition(text):
    return tuple(int(x) for x in text.split(','))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('outer', type=partition)
    parser.add_argument('inner', type=partition)
    parser.add_argument('alphabet', type=int)
    args = parser.parse_args()
    if len(args.inner) > len(args.outer):
        parser.error('inner partition has more rows than the outer partition')
    inner = args.inner + (0,) * (len(args.outer) - len(args.inner))
    coefficients, roots = replay(args.outer, inner, args.alphabet)
    print(f'{coefficients=} degree={len(coefficients) - 1} real roots with multiplicity={roots}')
