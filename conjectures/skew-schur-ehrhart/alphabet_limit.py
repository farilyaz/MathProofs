#!/usr/bin/env python3
"""Search the exponential-specialization limit as the alphabet size grows."""

import argparse
from fractions import Fraction
from math import factorial, lcm, perm
from random import Random

from search import certified_root_count, connected_shapes, determinant, primitive, real_root_count
from tail_search import moment_obstruction, random_shape


def limit_coefficient(outer, inner, stretch):
    indices = [[stretch * (upper - lower) + j - i for j, lower in enumerate(inner)]
               for i, upper in enumerate(outer)]
    scale = factorial(max(max(row) for row in indices))
    matrix = [[scale // factorial(index) if index >= 0 else 0 for index in row] for row in indices]
    return Fraction(determinant(matrix), scale ** len(outer))


def jensen_coefficients(coefficients, shift, degree):
    """Return integer coefficients for the shifted Jensen polynomial."""
    return [coefficients[shift + j] * perm(shift + j, shift) * perm(degree, j)
            for j in range(degree + 1)]


def verify_shape(outer, inner, length, jensen, root_count=real_root_count, det=determinant):
    values = [limit_coefficient(outer, inner, n) for n in range(length)]
    scale = lcm(*(value.denominator for value in values))
    coefficients = [int(scale * value) for value in values]
    obstruction = moment_obstruction(coefficients, None, det=det)
    if obstruction:
        print(f'ALPHABET LIMIT OBSTRUCTION {outer=} {inner=} {values=} {obstruction=}', flush=True)
        return False
    if jensen:
        for shift in range(length - 2):
            degree = length - shift - 1
            polynomial = primitive(jensen_coefficients(coefficients, shift, degree))
            if root_count(polynomial) < degree:
                assert real_root_count(polynomial) < degree
                print(f'ALPHABET LIMIT JENSEN OBSTRUCTION {outer=} {inner=} {shift=} {polynomial=}', flush=True)
                return False
    return True


def search(last_size, length, random_cases, jensen, root_count=real_root_count, det=determinant):
    for size in range(1, last_size + 1):
        checked = 0
        for outer, inner in connected_shapes(size):
            if not inner[0] or sum(outer) - sum(inner) < 2:
                continue
            if not verify_shape(outer, inner, length, jensen, root_count, det):
                return False
            checked += 1
        print(f'outer size {size}: {checked} exact alphabet-limit checks passed', flush=True)
    rng = Random(20261130)
    for i in range(random_cases):
        rows = rng.randint(3, 11)
        shape = random_shape(rng, rows, rows + 1)
        if not verify_shape(*shape, length, jensen, root_count, det):
            return False
        if (i + 1) % 250 == 0 or i + 1 == random_cases:
            print(f'{i + 1} seeded alphabet-limit checks passed', flush=True)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--last-size', type=int, default=13)
    parser.add_argument('--length', type=int, default=8)
    parser.add_argument('--random-cases', type=int, default=0)
    parser.add_argument('--jensen', action='store_true', help='also test shifted Jensen polynomials')
    parser.add_argument('--flint', action='store_true', help='use certified FLINT root isolation for Jensen polynomials')
    args = parser.parse_args()
    root_count = certified_root_count if args.flint else real_root_count
    det = determinant
    if args.flint:
        from flint import fmpz_mat

        def det(rows):
            return int(fmpz_mat(rows).det())

    if not search(args.last_size, args.length, args.random_cases, args.jensen, root_count, det):
        raise SystemExit(1)
