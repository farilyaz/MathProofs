#!/usr/bin/env python3
"""Positive transfer for a strip of height-two columns with four letters."""

import argparse
from itertools import product
from math import comb

from column_transfer import count_by_columns
from search import dimension, is_real_rooted, tableau_count


def strip_shape(widths):
    rows = len(widths) + 1
    outer = tuple(sum(width for top, width in enumerate(reversed(widths)) if top + 2 >= i)
                  for i in range(1, rows + 1))
    inner = tuple(sum(width for top, width in enumerate(reversed(widths)) if top >= i)
                  for i in range(1, rows + 1))
    return outer, inner


def strip_step(length, neither, maximum):
    x, y = length + 1, length + 2
    return (
        x * y * (2 * length + 3) // 6 * neither + x * x * maximum,
        length * x * x * y // 12 * neither + length * x * (2 * length + 1) // 6 * maximum,
    )


def strip_count(widths, stretch):
    neither, maximum = 1, 0
    for width in widths:
        neither, maximum = strip_step(width * stretch, neither, maximum)
    return neither + maximum


def numerator(widths):
    degree = 3 * len(widths) + 1
    counts = [strip_count(widths, stretch) for stretch in range(degree + 2)]
    result = [sum((-1) ** j * comb(degree + 1, j) * counts[i - j] for j in range(i + 1))
              for i in range(degree + 2)]
    assert result.pop() == 0 and all(value >= 0 for value in result)
    while result[-1] == 0:
        result.pop()
    return result


def verify():
    checked = 0
    for runs in range(1, 5):
        for widths in product(range(1, 4), repeat=runs):
            outer, inner = strip_shape(widths)
            assert dimension(outer, inner, 4) == 3 * runs + 1
            for n in range(7):
                count = strip_count(widths, n)
                assert count == tableau_count(outer, inner, 4, n) == count_by_columns(outer, inner, 4, n)
                checked += 1
    print(f'{checked} exact height-two transfer comparisons passed')


def search(max_runs, max_width):
    for runs in range(1, max_runs + 1):
        checks = 0
        for widths in product(range(1, max_width + 1), repeat=runs):
            if widths > widths[::-1]:
                continue
            coefficients = numerator(widths)
            if not is_real_rooted(coefficients):
                print(f'COUNTEREXAMPLE {widths=} {coefficients=}', flush=True)
                return False
            checks += 1
        print(f'{checks} four-letter height-two instances passed with {runs} runs', flush=True)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-runs', type=int, default=0)
    parser.add_argument('--max-width', type=int, default=4)
    args = parser.parse_args()
    verify()
    if not search(args.max_runs, args.max_width):
        raise SystemExit(1)
