#!/usr/bin/env python3
"""Prove real-rootedness for every positive width of one fixed column run."""

import argparse
from fractions import Fraction
from math import floor
from functools import cache

from codegree import free_bounds, widening_threshold
from search import (certified_root_count, column_height, column_runs, dimension,
                    has_full_sign_certificate, numerator, real_root_count)
from wide_run import limit_numerator, widen


def separating_points(coefficients):
    import sympy as sp

    x = sp.Symbol('x')
    polynomial = sp.Poly.from_list(coefficients[::-1], x)
    intervals = polynomial.intervals(eps=sp.Rational(1, 10**8))
    if len(intervals) != polynomial.degree() or any(multiplicity != 1 for _, multiplicity in intervals):
        raise ValueError('The limit numerator must have only simple real roots')
    roots = [interval for interval, _ in intervals]
    points = []
    for (_, left_upper), (right_lower, _) in zip(roots, roots[1:]):
        assert left_upper < right_lower
        denom = 1
        while True:
            p = sp.floor(left_upper * denom) + 1
            if p < right_lower * denom:
                points.append(sp.Rational(p, denom))
                break
            denom *= 2
    signed = [(int(point.p), int(point.q), int(sp.sign(polynomial.eval(point)))) for point in points]
    signs = [(-1) ** polynomial.degree(), *(sign for _, _, sign in signed), 1]
    if polynomial.degree() > 0:
        assert all(left != right for left, right in zip(signs, signs[1:]))
    return signed


def flint_separating_points(coefficients, *, centered=False):
    """Use certified root balls to find dyadic separators."""
    from flint import ctx, fmpz_poly

    def dyadic(bound):
        mantissa, exponent = bound.man_exp()
        return Fraction(int(mantissa)) * Fraction(2)**int(exponent)

    with ctx.workprec(128):
        roots = fmpz_poly(coefficients).complex_roots()
        degree = len(coefficients) - 1
        if len(roots) != degree or any(m != 1 or not root.imag.is_zero() for root, m in roots):
            raise ValueError('The limit numerator must have only simple real roots')
        intervals = sorted((dyadic(root.real.lower()), dyadic(root.real.upper())) for root, _ in roots)

    points = []
    for i, ((_, left_upper), (right_lower, _)) in enumerate(zip(intervals, intervals[1:]), 1):
        if left_upper >= right_lower:
            raise ValueError('Certified root intervals overlap')
        if centered:
            quarter = (right_lower - left_upper) / 4
            left_upper += quarter
            right_lower -= quarter
        denominator = 1
        while (numerator := floor(left_upper * denominator) + 1) >= right_lower * denominator:
            denominator *= 2
        sign = (-1) ** (degree - i)
        assert sign * scaled_value(coefficients, numerator, denominator) > 0
        points.append((numerator, denominator, sign))
    return points


def limit_points(block, *, centered=False):
    from flint import fmpz_poly

    differences = [fmpz_poly(row) for row in block]
    leading = differences[0]
    while len(differences) > 1:
        differences = [right - left for left, right in zip(differences, differences[1:])]
        if differences[0]:
            leading = differences[0]
    try:
        return [(p, q) for p, q, _ in flint_separating_points(list(map(int, leading.coeffs())), centered=centered)]
    except ValueError:
        return []


def scaled_value(coefficients, p, q):
    result, scale = 0, 1
    for coefficient in reversed(coefficients):
        result = result * p + coefficient * scale
        scale *= q
    return result


def forward_differences(values):
    while values:
        yield values[0]
        values = [right - left for left, right in zip(values, values[1:])]


def certify(outer, inner, alphabet, index, *, separators=separating_points, count_roots=real_root_count):
    if column_height(outer, inner) > alphabet:
        raise ValueError('The diagram has a column taller than the alphabet')
    runs = tuple(column_runs(outer, inner))
    if not 0 <= index < len(runs):
        raise ValueError('Run index is out of range')
    top, bottom, width = runs[index]
    height = bottom - top
    width_degree = height * (alphabet - height)
    degree = dimension(outer, inner, alphabet)
    start_mark = sum(run[2] for run in runs[:index])
    cutoff, c = widening_threshold(free_bounds(outer, inner, alphabet), start_mark, start_mark + width)
    limit = limit_numerator(runs, index, alphabet, degree)
    assert len(limit) == degree + 2 - c
    points = separators(limit)

    @cache
    def coefficients(w):
        return numerator(*widen(runs, index, w), alphabet)

    def differences_at(start):
        polynomials = [coefficients(w) for w in range(start, start + width_degree + 1)]
        assert all(len(row) == len(limit) for row in polynomials)
        return [tuple(forward_differences([sign * scaled_value(row, p, q) for row in polynomials]))
                for p, q, sign in points]

    def positive_from(start):
        return all(all(value > 0 for value in row) for row in differences_at(start))

    start = cutoff
    while not positive_from(start):
        start *= 2
    # Each signed difference is eventually positive. Once all are positive,
    # the forward-shift rule preserves their signs at the next integer.
    low = cutoff
    while low < start:
        middle = (low + start) // 2
        if positive_from(middle):
            start = middle
        else:
            low = middle + 1
    print(f'codegree={c}, degree stable at width={cutoff}, sign certificate from width={start}')
    for point, values in zip(points, differences_at(start)):
        p, q, sign = point
        print(f'{p}/{q}, sign {sign:+d}, smallest signed forward difference {min(values)}')
    for w in range(1, start):
        row = coefficients(w)
        if count_roots(row) != len(row) - 1:
            assert real_root_count(row) != len(row) - 1
            print(f'COUNTEREXAMPLE {w=} shape={widen(runs, index, w)} coefficients={row}')
            return False
    print(f'All positive widths certified, including {start - 1} finite root counts')
    return True


def parse_partition(value):
    return tuple(map(int, value.split(',')))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('outer', type=parse_partition)
    parser.add_argument('inner', type=parse_partition)
    parser.add_argument('alphabet', type=int)
    parser.add_argument('run', type=int, help='zero-based run index from the left')
    parser.add_argument('--flint', action='store_true', help='use certified FLINT root bounds and counts')
    args = parser.parse_args()
    inner = args.inner + (0,) * (len(args.outer) - len(args.inner))
    options = {}
    if args.flint:
        def count(row):
            return len(row) - 1 if has_full_sign_certificate(row) else certified_root_count(row)

        options = {'separators': flint_separating_points, 'count_roots': count}
    if not certify(args.outer, inner, args.alphabet, args.run, **options):
        raise SystemExit(1)
