#!/usr/bin/env python3
"""Verify that consecutive widths can fail to interlace at a stable degree."""

from math import comb

from codegree import free_bounds, widening_threshold
from column_transfer import count_by_columns
from search import column_runs, dimension, numerator, real_root_count
from wide_run import widen


def evaluate(polynomial, x):
    total = 0
    for coefficient in reversed(polynomial):
        total = total * x + coefficient
    return total


def wronskian(left, right, x):
    left_derivative = [i * c for i, c in enumerate(left) if i]
    right_derivative = [i * c for i, c in enumerate(right) if i]
    return (evaluate(left, x) * evaluate(right_derivative, x)
            - evaluate(left_derivative, x) * evaluate(right, x))


def replay():
    alphabet = 9
    shape = ((2, 2, 1), (1, 0, 0))
    runs = tuple(column_runs(*shape))
    assert runs == ((1, 3, 1), (0, 2, 1))
    assert widening_threshold(free_bounds(*shape, alphabet), 0, 1) == (1, 8)

    polynomials = []
    for width in (1, 2):
        outer, inner = widen(runs, 0, width)
        d = dimension(outer, inner, alphabet)
        counts = [count_by_columns(outer, inner, alphabet, n) for n in range(d + 2)]
        coefficients = [sum((-1) ** j * comb(d + 1, j) * counts[n - j]
                            for j in range(n + 1)) for n in range(d + 2)]
        assert d == 22 and coefficients[15] > 0 and not any(coefficients[16:])
        coefficients = coefficients[:16]
        assert coefficients == numerator(outer, inner, alphabet)
        assert real_root_count(coefficients) == 15
        polynomials.append(coefficients)
        print(f'{outer}/{inner}, degree 15, 15 real roots')

    left, right = polynomials
    for x, expected_sign in ((-30, -1), (0, 1)):
        value = wronskian(left, right, x)
        assert expected_sign * value > 0
        print(f'W({x}) = {value}')


if __name__ == '__main__':
    replay()
