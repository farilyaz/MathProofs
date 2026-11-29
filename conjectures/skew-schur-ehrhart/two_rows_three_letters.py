#!/usr/bin/env python3
"""Verify a symbolic Bézout-matrix certificate for two rows and three letters."""

from itertools import permutations
from math import comb


def determinant(matrix, zero, one):
    result = zero
    for permutation in permutations(range(len(matrix))):
        inversions = sum(a > b for i, a in enumerate(permutation) for b in permutation[i + 1:])
        term = one
        for row, column in enumerate(permutation):
            term *= matrix[row][column]
        result += (-1) ** inversions * term
    return result


def bezout_matrix(coefficients, zero):
    """Coefficient matrix in x,y of (H(x)H'(y)-H(y)H'(x))/(x-y)."""
    degree = len(coefficients) - 1
    coefficients = [*coefficients, zero]
    matrix = [[zero for _ in range(degree)] for _ in range(degree)]
    for i in range(degree + 1):
        for j in range(i):
            term = (j + 1) * coefficients[i] * coefficients[j + 1]
            term -= (i + 1) * coefficients[j] * coefficients[i + 1]
            for offset in range(i - j):
                matrix[i - 1 - offset][j + offset] += term
    return matrix


def verify():
    import sympy as sp

    n, A, B, C = sp.symbols('n A B C')
    variables = (A, B, C)
    a, b, c = (v + 1 for v in variables)

    def twice_binomial(z):
        return (z + 1) * (z + 2)

    four_times_count = (
        twice_binomial(n * (a + b)) * twice_binomial(n * (b + c))
        - twice_binomial(n * (a + b + c) + 1) * twice_binomial(n * b - 1)
    )
    assert sp.Poly(four_times_count, n).degree() == 4
    assert sp.Poly(sp.expand(four_times_count).coeff(n, 4), *variables).eval((0, 0, 0)) > 0
    degree = 4
    H = [sp.Poly(sum((-1) ** j * comb(degree + 1, j) * four_times_count.subs(n, i - j)
                     for j in range(i + 1)), *variables) for i in range(degree + 1)]
    zero, one = (sp.Poly(i, *variables) for i in range(2))
    for i, coefficient in enumerate(H):
        assert all(c > 0 for c in coefficient.coeffs()), i
    assert H[-1].eval((0, 0, 0)) == 0
    matrix = bezout_matrix(H, zero)
    for size in range(1, degree + 1):
        minor = determinant([row[:size] for row in matrix[:size]], zero, one)
        assert all(c > 0 for c in minor.coeffs()), size
        if size < degree:
            assert minor.eval((0, 0, 0)) > 0
        else:
            assert minor.eval((0, 0, 0)) == 0
            # For nonnegative variables a monomial is positive exactly when
            # every variable in its support is positive.
            support = lambda monomial: {i for i, power in enumerate(monomial) if power}
            supports = {frozenset(support(monomial)) for monomial in minor.monoms()}
            assert all(any(needed <= support(monomial) for needed in supports)
                       for monomial in H[-1].monoms())
        print(f'Bézout leading minor {size}: {len(minor.monoms())} positive terms')

    print('Degree-four specializations have a positive full minor. '
          'Degree-three specializations use the first three minors.')


if __name__ == '__main__':
    verify()
