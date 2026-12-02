"""Certify selected sets of varying widths while all other widths are one."""

import argparse
from fractions import Fraction
from itertools import combinations, product
from math import sqrt

import numpy as np

from certify_width_geometry import coefficients, template_paths, verify_region
from column_transfer import count_by_columns
from search import real_root_count, tableau_count
from verify_three_row_atlas import atlas_geometries
from wide_run import shape_from_runs


def points(row):
    roots = np.roots(list(reversed(row)))
    if any(z.imag or z.real >= 0 for z in roots):
        return []
    ordered = sorted(z.real for z in roots)
    separators = []
    for left, right in zip(ordered, ordered[1:]):
        midpoint = Fraction(-sqrt(left * right))
        point = midpoint.limit_denominator(10**8)
        if not left < point < right:
            point = midpoint
        separators.append((point.numerator, point.denominator))
    return separators


def certify_widths(geometry, axes, dimension, constraints, alphabet=4):
    for cutoff in (2, 3, 4, 6, 10):
        for widths in product(range(2, cutoff + 1), repeat=len(axes)):
            base = [1] * len(geometry)
            for axis, width in zip(axes, widths):
                base[axis] = width
            row = coefficients(geometry, alphabet, tuple(base))
            varying = [axis for axis in axes if base[axis] == cutoff]
            for offset in (0, 4, 128):
                sample = list(base)
                for axis in varying:
                    sample[axis] += offset
                separators = points(coefficients(geometry, alphabet, tuple(sample))) if varying else []
                try:
                    verify_region(geometry, alphabet, cutoff, tuple(base), separators, dimension, constraints)
                except AssertionError:
                    continue
                break
            else:
                if real_root_count(row) < len(row) - 1:
                    shape = shape_from_runs([(t,b,w) for (t,b),w in zip(geometry, base)])
                    for n in range(dimension + 2):
                        assert count_by_columns(*shape, alphabet, n) == tableau_count(*shape, alphabet, n)
                    raise RuntimeError(f'Counterexample: {shape}, alphabet {alphabet}, numerator {row}')
                break
        else:
            return True
    return False


def search(count, rows=5, alphabet=4):
    passed = attempted = 0
    for geometry in atlas_geometries(rows, alphabet):
        dimension, constraints = template_paths(geometry, alphabet)
        for axes in combinations(range(len(geometry)), count):
            if certify_widths(geometry, axes, dimension, constraints, alphabet):
                passed += 1
            else:
                print(f'Uncertified family: {alphabet=}, {geometry=}, {axes=}', flush=True)
            attempted += 1
        coefficients.cache_clear()
    print(f'{rows} rows, alphabet {alphabet}: {passed} of {attempted} families with {count} varying widths certified', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, choices=range(2, 10), default=2)
    parser.add_argument('--four-rows', action='store_true', help='check four rows over five and six letters')
    args = parser.parse_args()
    cases = ((4, 5), (4, 6)) if args.four_rows else ((5, 4),)
    for rows, alphabet in cases:
        search(args.count, rows, alphabet)
