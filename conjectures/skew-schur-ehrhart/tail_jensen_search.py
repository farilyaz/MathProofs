"""Check shifted Jensen polynomials at both ends of high-degree Ehrhart numerators."""

from itertools import pairwise
from random import Random

from flint import fmpz_mat

from alphabet_limit import jensen_coefficients
from codegree import free_bounds
from search import certified_root_count, column_runs, primitive, product_cut, real_root_count
from tail_search import earliest_codegree, numerator_ends, random_shape


def flint_determinant(matrix):
    return int(fmpz_mat(matrix).det())


def shapes():
    rng = Random(20261203)
    for _ in range(300):
        alphabet = rng.randint(24, 90)
        rows = rng.randint(6, 16)
        outer, inner = random_shape(rng, rows, alphabet)
        if not inner[0] or any(product_cut(a, b, alphabet) for a, b in pairwise(column_runs(outer, inner))):
            continue
        yield outer, inner, alphabet


def search():
    checked = tests = largest = 0
    for outer, inner, alphabet in shapes():
        bounds = free_bounds(outer, inner, alphabet)
        d, c = len(bounds), earliest_codegree(bounds)
        ends = numerator_ends(outer, inner, alphabet, d, c, 11, flint_determinant)
        for end, coefficients in enumerate(ends):
            for shift in range(len(coefficients) - 2):
                degree = len(coefficients) - shift - 1
                polynomial = primitive(jensen_coefficients(coefficients, shift, degree))
                if certified_root_count(polynomial) < degree:
                    assert real_root_count(polynomial) < degree
                    assert numerator_ends(outer, inner, alphabet, d, c, 11) == ends
                    raise RuntimeError(f'Verified obstruction: {outer=}, {inner=}, {alphabet=}, {end=}, {shift=}, {polynomial=}')
                tests += 1
        largest = max(largest, d + 1 - c)
        checked += 1
    print(f'{tests} Jensen root counts passed across {checked} shapes, maximum numerator degree {largest}')


if __name__ == '__main__':
    search()
