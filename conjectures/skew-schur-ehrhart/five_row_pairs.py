"""Certify selected sets of varying widths over four letters while all other widths are one."""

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
    gaps = [Fraction(-sqrt(a*b)).limit_denominator(10**8) for a, b in zip(ordered, ordered[1:])]
    return [(x.numerator, x.denominator) for x in gaps]


def certify_widths(geometry, axes, dimension, constraints):
    for cutoff in (2, 3, 4, 6, 10):
        for widths in product(range(2, cutoff + 1), repeat=len(axes)):
            base = [1] * len(geometry)
            for axis, width in zip(axes, widths):
                base[axis] = width
            row = coefficients(geometry, 4, tuple(base))
            varying = [axis for axis in axes if base[axis] == cutoff]
            for offset in (0, 4, 128):
                sample = list(base)
                for axis in varying:
                    sample[axis] += offset
                separators = points(coefficients(geometry, 4, tuple(sample))) if varying else []
                try:
                    verify_region(geometry, 4, cutoff, tuple(base), separators, dimension, constraints)
                except AssertionError:
                    continue
                break
            else:
                if real_root_count(row) < len(row) - 1:
                    shape = shape_from_runs([(t,b,w) for (t,b),w in zip(geometry, base)])
                    for n in range(dimension + 2):
                        assert count_by_columns(*shape, 4, n) == tableau_count(*shape, 4, n)
                    raise RuntimeError(f'Counterexample: {shape}, alphabet 4, numerator {row}')
                break
        else:
            return True
    return False


def search(count):
    passed = attempted = 0
    for geometry in atlas_geometries(5, 4):
        dimension, constraints = template_paths(geometry, 4)
        for axes in combinations(range(len(geometry)), count):
            passed += certify_widths(geometry, axes, dimension, constraints)
            attempted += 1
        coefficients.cache_clear()
    print(f'{passed} of {attempted} families with {count} varying widths certified')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, choices=range(2, 10), default=2)
    search(parser.parse_args().count)
