#!/usr/bin/env python3
"""Exact skew Schur Ehrhart numerators and a reproducible counterexample search."""

import argparse
from itertools import pairwise
from math import comb, exp2, floor, gcd, log2


def determinant(matrix):
    """Fraction-free elimination with integer row pivoting."""
    size = len(matrix)
    sign = previous = 1
    for i in range(size - 1):
        if matrix[i][i] == 0:
            pivot_row = next((j for j in range(i + 1, size) if matrix[j][i]), None)
            if pivot_row is None:
                return 0
            matrix[i], matrix[pivot_row] = matrix[pivot_row], matrix[i]
            sign = -sign
        pivot = matrix[i][i]
        for j in range(i + 1, size):
            for k in range(i + 1, size):
                matrix[j][k] = (pivot * matrix[j][k] - matrix[j][i] * matrix[i][k]) // previous
            matrix[j][i] = 0
        previous = pivot
    return sign * matrix[-1][-1]


def tableau_count(outer, inner, alphabet, stretch, det=determinant):
    def entry(i, j):
        index = stretch * (outer[i] - inner[j]) - i + j
        return comb(index + alphabet - 1, alphabet - 1) if index >= 0 else 0

    rows = range(len(outer))
    return det([[entry(i, j) for j in rows] for i in rows])


def coordinate_bounds(outer, inner, alphabet, level, row):
    offset = row + alphabet - level
    lower = max(inner[row], outer[offset] if offset < len(outer) else 0)
    upper = min(outer[row], inner[row - level]) if row >= level else outer[row]
    return lower, upper


def dimension(outer, inner, alphabet):
    bounds = (coordinate_bounds(outer, inner, alphabet, level, row)
              for level in range(1, alphabet) for row in range(len(outer)))
    return sum(lower < upper for lower, upper in bounds)


def numerator(outer, inner, alphabet):
    degree = dimension(outer, inner, alphabet)
    counts = [tableau_count(outer, inner, alphabet, n) for n in range(degree + 2)]
    weights = [(-1) ** j * comb(degree + 1, j) for j in range(degree + 2)]
    coefficients = [sum(counts[i - j] * weights[j] for j in range(i + 1)) for i in range(degree + 2)]
    assert coefficients[0] == 1 and coefficients[-1] == 0 and all(c >= 0 for c in coefficients), (
        outer, inner, alphabet, coefficients
    )
    while coefficients[-1] == 0:
        coefficients.pop()
    return coefficients


def partitions(total, maximum):
    if total == 0:
        yield ()
    for first in range(min(total, maximum), 0, -1):
        for tail in partitions(total - first, first):
            yield (first, *tail)


def inner_partitions(outer, previous):
    if len(outer) == 1:
        yield (0,)
        return
    for first in range(min(outer[1] - 1, previous, outer[0] - 1) + 1):
        for tail in inner_partitions(outer[1:], first):
            yield (first, *tail)


def connected_shapes(size):
    for outer in partitions(size, size):
        for inner in inner_partitions(outer, outer[0]):
            yield outer, inner


def column_height(outer, inner):
    return max(sum(start < end <= stop for start, stop in zip(inner, outer)) for end in outer)


def column_runs(outer, inner):
    endpoints = sorted({0, *outer, *inner})
    for left, right in pairwise(endpoints):
        top = sum(value >= right for value in inner)
        bottom = sum(value >= right for value in outer)
        yield top, bottom, right - left


def product_cut(left, right, alphabet):
    top_left, bottom_left, _ = left
    top_right, bottom_right, _ = right
    no_shared_rows = bottom_right <= top_left
    forced_order = bottom_left - top_right >= alphabet
    return no_shared_rows or forced_order


def primitive(coefficients):
    content = gcd(*coefficients)
    return [c // content for c in coefficients] if content > 1 else coefficients


def signed_remainder(dividend, divisor):
    """A positive rational multiple of minus the Euclidean remainder."""
    remainder = dividend.copy()
    lead = divisor[-1]
    scale = abs(lead)
    while len(remainder) >= len(divisor):
        shift = len(remainder) - len(divisor)
        multiplier = remainder[-1] if lead > 0 else -remainder[-1]
        remainder = [scale * c for c in remainder]
        for i, coefficient in enumerate(divisor, shift):
            remainder[i] -= multiplier * coefficient
        while remainder and remainder[-1] == 0:
            remainder.pop()
        remainder = primitive(remainder)
    return [-c for c in remainder]


def real_root_count(coefficients):
    """Sturm variations at infinity, with repeated roots counted by gcd recursion."""
    if len(coefficients) <= 2:
        return len(coefficients) - 1

    def signs(poly):
        positive = poly[-1] > 0
        negative = positive if len(poly) % 2 else not positive
        return negative, positive

    left, right = primitive(coefficients), primitive([i * c for i, c in enumerate(coefficients) if i])
    previous_minus, previous_plus = signs(left)
    difference = 0
    while right:
        minus, plus = signs(right)
        difference += (minus != previous_minus) - (plus != previous_plus)
        if len(right) == 1:
            return difference
        left, right = right, signed_remainder(left, right)
        previous_minus, previous_plus = minus, plus
    return difference + real_root_count(left)


def certified_root_count(coefficients):
    """Count FLINT-certified roots, using Sturm when a ball meets the real axis ambiguously."""
    from flint import fmpz_poly

    roots = fmpz_poly(coefficients).complex_roots()
    if sum(multiplicity for _, multiplicity in roots) != len(coefficients) - 1:
        return real_root_count(coefficients)
    if any(root.imag.contains(0) and not root.imag.is_zero() for root, _ in roots):
        return real_root_count(coefficients)
    return sum(multiplicity for root, multiplicity in roots if root.imag.is_zero())


def sign_change_bound(row, subdivisions, precision):
    """Count disjoint negative-root intervals using certified signs at dyadic points."""
    from flint import arb, arb_poly, ctx

    if len(row) <= 1 or any(coefficient <= 0 for coefficient in row):
        return 0
    # Adjacent coefficient ratios suggest where to sample. The proof uses only signs.
    estimates = [log2(left) - log2(right) for left, right in zip(row, row[1:])]
    bounds = [estimates[0] - 2, *estimates, estimates[-1] + 2]
    logs = {left + (right - left) * j / subdivisions
            for left, right in zip(bounds, bounds[1:]) for j in range(subdivisions)}
    logs.add(bounds[-1])
    previous_sign = 1  # The constant coefficient gives the sign at zero.
    changes = 0
    with ctx.workprec(precision):
        polynomial = arb_poly(row)
        for logarithm in sorted(logs):
            exponent = floor(logarithm)
            point = -arb(exp2(logarithm - exponent)) * arb(2)**exponent
            value = polynomial(point)
            sign = 1 if value > 0 else -1 if value < 0 else 0
            if sign:
                changes += sign != previous_sign
                previous_sign = sign
    # For positive leading coefficient, the sign at negative infinity is (-1)^degree.
    return changes + (previous_sign != (-1)**(len(row) - 1))


def has_full_sign_certificate(row):
    degree = len(row) - 1
    return (sign_change_bound(row, 4, 4096) == degree
            or sign_change_bound(row, 12, 8192) == degree)


def is_real_rooted(coefficients, count_roots=real_root_count):
    degree = len(coefficients) - 1
    for j in range(1, degree):
        if (coefficients[j] ** 2 * j * (degree - j)
                < coefficients[j - 1] * coefficients[j + 1] * (j + 1) * (degree - j + 1)):
            return False  # Newton's inequality excludes real-rootedness here.
    return count_roots(coefficients) == degree


def search(first_size, last_size, min_alphabet, max_alphabet, skip_saturated=False, skip_product_cuts=False,
           count_roots=real_root_count, *, primitive_widths=False):
    for size in range(first_size, last_size + 1):
        checked = 0
        for outer, inner in connected_shapes(size):
            if not inner[0]:
                continue
            # The connected-shape enumeration anchors the leftmost endpoint at zero.
            if primitive_widths and gcd(*outer, *inner) > 1:
                continue
            height = column_height(outer, inner)
            runs = tuple(column_runs(outer, inner)) if skip_product_cuts else ()
            for alphabet in range(max(height + int(skip_saturated), min_alphabet), max_alphabet + 1):
                if any(product_cut(left, right, alphabet) for left, right in pairwise(runs)):
                    continue
                coefficients = numerator(outer, inner, alphabet)
                if not is_real_rooted(coefficients, count_roots):
                    print(f'COUNTEREXAMPLE {outer=} {inner=} {alphabet=} {coefficients=}', flush=True)
                    return False
                checked += 1
        print(f'outer size {size}: {checked} connected nonstraight instances passed', flush=True)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--first-size', type=int, default=1)
    parser.add_argument('--last-size', type=int, default=10)
    parser.add_argument('--min-alphabet', type=int, default=2)
    parser.add_argument('--max-alphabet', type=int, default=6)
    parser.add_argument('--skip-saturated', action='store_true',
                        help='check only shapes without a column of height equal to the alphabet size')
    parser.add_argument('--skip-product-cuts', action='store_true',
                        help='omit shapes that split at a forced column boundary')
    parser.add_argument('--primitive-widths', action='store_true',
                        help='omit common integer dilations of all column widths')
    parser.add_argument('--flint', action='store_true',
                        help='use certified root balls from optional python-flint')
    args = parser.parse_args()
    assert numerator((3, 2), (1, 0), 3) == [1, 16, 22, 3]
    if not search(args.first_size, args.last_size, args.min_alphabet, args.max_alphabet, args.skip_saturated,
                  args.skip_product_cuts, certified_root_count if args.flint else real_root_count,
                  primitive_widths=args.primitive_widths):
        raise SystemExit(1)
