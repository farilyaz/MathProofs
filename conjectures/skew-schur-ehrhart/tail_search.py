#!/usr/bin/env python3
"""Seek exact root obstructions from either end of high-degree Ehrhart numerators."""

import argparse
from itertools import combinations
from math import comb, factorial, prod
from random import Random

from codegree import free_bounds
from search import determinant


def earliest_codegree(bounds):
    """Binary-search interior feasibility using the earliest integer GT array."""
    def feasible(n):
        earliest = {}
        for (level, row), (lower, upper) in bounds.items():
            value = n * lower + 1
            for predecessor in ((level - 1, row), (level + 1, row + 1)):
                if predecessor in earliest:
                    value = max(value, earliest[predecessor] + 1)
            if value >= n * upper:
                return False
            earliest[level, row] = value
        return True

    low, high = 1, len(bounds) + 1
    while low < high:
        middle = (low + high) // 2
        if feasible(middle):
            high = middle
        else:
            low = middle + 1
    return low


def polynomial_evaluation(outer, inner, alphabet, n, det=determinant):
    """Evaluate the Ehrhart polynomial even at negative integers."""
    degree = alphabet - 1
    denominator = factorial(degree)

    def entry(i, j):
        slope = outer[i] - inner[j]
        offset = j - i
        if slope < 0 or (slope == 0 and offset < 0):
            return 0
        return prod(n * slope + offset + h for h in range(1, alphabet)) // denominator

    return det([[entry(i, j) for j in range(len(inner))] for i in range(len(outer))])


def numerator_ends(outer, inner, alphabet, degree, c, length, det=determinant):
    length = min(length, degree + 2 - c)
    forward = [polynomial_evaluation(outer, inner, alphabet, n, det) for n in range(length)]
    backward = [(-1) ** degree * polynomial_evaluation(outer, inner, alphabet, -c - n, det)
                for n in range(length)]
    alternating = [(-1) ** j * comb(degree + 1, j) for j in range(length)]
    return tuple([sum(alternating[j] * values[i - j] for j in range(i + 1)) for i in range(length)]
                 for values in (forward, backward))


def moment_obstruction(coefficients, degree, det=determinant):
    """Report a negative principal minor of a moment matrix, if present."""
    a0 = coefficients[0]
    assert a0 > 0
    scaled = [coefficient * a0 ** (j - 1) for j, coefficient in enumerate(coefficients) if j]
    moments = [degree if degree is not None else 0]
    for j in range(1, len(coefficients)):
        terms = sum((-1) ** i * scaled[i] * moments[j - i - 1] for i in range(j - 1))
        moments.append(terms + (-1) ** (j - 1) * j * scaled[j - 1])
    shifts = (0, 1) if degree is not None else (1, 2)
    for shifted in shifts:
        width = (len(moments) + 1 - shifted) // 2
        def minor(indices):
            return det([[moments[i + j + shifted] for j in indices] for i in indices])

        # Positive leading principal minors certify positive definiteness.
        for size in range(1, width + 1):
            indices = tuple(range(size))
            value = minor(indices)
            if value < 0:
                return shifted, indices, value
            if value == 0:
                break
        else:
            continue

        for size in range(1, width + 1):
            for indices in combinations(range(width), size):
                value = minor(indices)
                if value < 0:
                    return shifted, indices, value
    return None


def random_shape(rng, rows, alphabet):
    outer, inner = [rng.randint(1, 8)], [0]
    for _ in range(1, rows):
        step = rng.choice([0, 0, 1, 1, 2, 3, rng.randint(4, 20), rng.randint(21, 120)])
        outer.append(outer[-1] + step)
        lower = max(inner[-1], outer[-alphabet] if len(outer) >= alphabet else 0)
        upper = outer[-2] - 1
        if lower > upper:
            return None
        inner.append(rng.choice([lower, upper, rng.randint(lower, upper)]))
    return tuple(reversed(outer)), tuple(reversed(inner))


def search(trials, seed, length, det):
    rng = Random(seed)
    checked = 0
    maximum_dimension = 0
    for _ in range(trials):
        alphabet = rng.randint(5, 32)
        rows = rng.randint(4, 30)
        shape = random_shape(rng, rows, alphabet)
        if shape is None:
            continue
        outer, inner = shape
        bounds = free_bounds(outer, inner, alphabet)
        d, c = len(bounds), earliest_codegree(bounds)
        for end, coefficients in enumerate(numerator_ends(outer, inner, alphabet, d, c, length, det)):
            failure = moment_obstruction(coefficients, d + 1 - c)
            if failure:
                print(f'OBSTRUCTION {outer=} {inner=} {alphabet=} {d=} {c=} {end=} {coefficients=} {failure=}', flush=True)
                return False
        checked += 1
        maximum_dimension = max(maximum_dimension, d)
        if checked % 250 == 0:
            print(f'{checked} exact tail checks passed, maximum dimension {maximum_dimension}', flush=True)
    print(f'{checked} exact tail checks passed, maximum dimension {maximum_dimension}', flush=True)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trials', type=int, default=3000)
    parser.add_argument('--seed', type=int, default=20261130)
    parser.add_argument('--length', type=int, default=7)
    parser.add_argument('--flint', action='store_true')
    args = parser.parse_args()
    if args.flint:
        from flint import fmpz_mat

        def det(matrix):
            return int(fmpz_mat(matrix).det())
    else:
        det = determinant
    if not search(args.trials, args.seed, args.length, det):
        raise SystemExit(1)
