#!/usr/bin/env python3
"""Search the exponential-specialization limit as the alphabet size grows."""

import argparse
from fractions import Fraction
from math import factorial, lcm
from random import Random

from search import connected_shapes, determinant
from tail_search import moment_obstruction, random_shape


def limit_coefficient(outer, inner, stretch):
    indices = [[stretch * (upper - lower) + j - i for j, lower in enumerate(inner)]
               for i, upper in enumerate(outer)]
    scale = factorial(max(max(row) for row in indices))
    matrix = [[scale // factorial(index) if index >= 0 else 0 for index in row] for row in indices]
    return Fraction(determinant(matrix), scale ** len(outer))


def verify_shape(outer, inner, length):
    values = [limit_coefficient(outer, inner, n) for n in range(length)]
    scale = lcm(*(value.denominator for value in values))
    coefficients = [int(scale * value) for value in values]
    obstruction = moment_obstruction(coefficients, None)
    if obstruction:
        print(f'ALPHABET LIMIT OBSTRUCTION {outer=} {inner=} {values=} {obstruction=}', flush=True)
        return False
    return True


def search(last_size, length, random_cases):
    for size in range(1, last_size + 1):
        checked = 0
        for outer, inner in connected_shapes(size):
            if not inner[0] or sum(outer) - sum(inner) < 2:
                continue
            if not verify_shape(outer, inner, length):
                return False
            checked += 1
        print(f'outer size {size}: {checked} exact alphabet-limit checks passed', flush=True)
    rng = Random(20261130)
    for i in range(random_cases):
        rows = rng.randint(3, 11)
        shape = random_shape(rng, rows, rows + 1)
        if not verify_shape(*shape, length):
            return False
        if (i + 1) % 250 == 0 or i + 1 == random_cases:
            print(f'{i + 1} seeded alphabet-limit checks passed', flush=True)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--last-size', type=int, default=13)
    parser.add_argument('--length', type=int, default=8)
    parser.add_argument('--random-cases', type=int, default=0)
    args = parser.parse_args()
    if not search(args.last_size, args.length, args.random_cases):
        raise SystemExit(1)
