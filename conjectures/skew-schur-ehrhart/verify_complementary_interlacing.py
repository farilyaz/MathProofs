#!/usr/bin/env python3
"""Certify the two-state interlacing on a finite grid of narrow complementary strips."""

import argparse
from itertools import product

from flint import fmpz_poly

from column_transfer import complementary_strip_states
from search import certified_root_count


def transform(values):
    coefficients = []
    while values:
        coefficients.append(values[0])
        values = [right - left for left, right in zip(values, values[1:])]
    return fmpz_poly(coefficients)


def verify_state_pair(s, widths):
    degree = (2 * s - 1) * len(widths) + 1
    values = [complementary_strip_states(widths, s + 2, 2, n) for n in range(degree + 1)]
    left, right = (transform(list(column)) for column in zip(*values))
    shared = left.gcd(right)
    left, right = left // shared, right // shared
    assert right.degree() == left.degree() + 1
    assert left.gcd(left.derivative()).degree() == 0
    assert left.leading_coefficient() > 0 and right.leading_coefficient() > 0
    wronskian = left * right.derivative() - right * left.derivative()
    assert wronskian.leading_coefficient() > 0
    for factor, multiplicity in wronskian.factor_squarefree()[1]:
        if multiplicity % 2:
            assert certified_root_count(list(map(int, factor.coeffs()))) == 0, (s, widths)
    # At a simple root of left, the nonzero Wronskian gives a negative residue
    # of right/left. Hence right interlaces left. Check the interval separately.
    for polynomial in (left, right, shared):
        assert all(root.imag.is_zero() and root.real >= -1 and root.real <= 0
                   for root, _ in polynomial.complex_roots()), (s, widths, polynomial)


def verify(max_s, max_runs):
    count = 0
    for s in range(3, max_s + 1):
        for runs in range(2, max_runs + 1):
            for widths in product(range(1, 4), repeat=runs):
                if min(widths) < s - 1:
                    verify_state_pair(s, widths)
                    count += 1
        print(f's={s}: {count} cumulative state pairs certified', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-s', type=int, default=6)
    parser.add_argument('--max-runs', type=int, default=4)
    args = parser.parse_args()
    verify(args.max_s, args.max_runs)
