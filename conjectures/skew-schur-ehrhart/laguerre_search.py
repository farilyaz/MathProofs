"""Test generalized Laguerre inequalities at rational points."""

from fractions import Fraction
from math import comb

from certify_wide_run import scaled_value
from coefficient_window_search import irregular_numerators, strip_numerators
from search import numerator


def derivative_rows(row):
    """Return the first five derivatives divided by their respective factorials."""
    return [[comb(j, order) * row[j] for j in range(order, len(row))]
            for order in range(5)]


def inequalities(rows, point):
    a, b, c, d, e = (scaled_value(row, point.numerator, point.denominator) for row in rows)
    return b * b - 2 * a * c, c * c - 2 * b * d + 2 * a * e


def search():
    points = sorted({-m * Fraction(10)**power for m in (1, 2, 5) for power in range(-10, 11)})
    for cases in (strip_numerators, irregular_numerators):
        checked = 0
        for diagram, alphabet, row in cases():
            rows = derivative_rows(row)
            for point in points:
                values = inequalities(rows, point)
                if min(values) < 0:
                    replay = numerator(*diagram, alphabet)
                    assert replay == row and min(inequalities(derivative_rows(replay), point)) < 0
                    order = 1 if values[0] < 0 else 2
                    raise RuntimeError(f'Verified counterexample: {diagram=}, {alphabet=}, {point=}, {order=}')
            checked += 1
        print(f'{cases.__name__}: {checked} numerators, {2 * len(points) * checked} inequalities passed', flush=True)


if __name__ == '__main__':
    search()
