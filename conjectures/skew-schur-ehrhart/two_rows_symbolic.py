#!/usr/bin/env python3
"""Exact symbolic real-rootedness certificates for skew shapes with two rows."""

import argparse
from itertools import product
from math import comb, factorial, prod

from flint import fmpz, fmpz_mpoly_ctx

from two_rows_three_letters import bezout_matrix


def numerator(alphabet, parameters, zero, one):
    a, b, c = parameters
    bound = 2 * (alphabet - 1)

    def scaled_binomial(argument):
        return prod((argument + i for i in range(1, alphabet)), start=one)

    def count(n):
        return (scaled_binomial(n * (a + b)) * scaled_binomial(n * (b + c))
                - scaled_binomial(n * (a + b + c) + 1) * scaled_binomial(n * b - 1))

    values = [count(n) for n in range(bound + 2)]
    coefficients = [sum(((-1) ** j * comb(bound + 1, j) * values[i - j] for j in range(i + 1)), zero)
                    for i in range(bound + 2)]
    assert coefficients.pop() == zero
    while not coefficients[-1]:
        coefficients.pop()
    return coefficients


def leading_minors(matrix, one):
    previous = one
    for i, row in enumerate(matrix):
        pivot = row[i]
        yield pivot
        assert pivot
        for j in range(i + 1, len(matrix)):
            for k in range(j, len(matrix)):
                dividend = pivot * matrix[j][k] - matrix[j][i] * matrix[i][k]
                quotient = dividend // previous
                assert quotient * previous == dividend
                matrix[k][j] = matrix[j][k] = quotient
        previous = pivot


def packed_minor_terms(matrix):
    """Recover exact determinant coefficients from one large-integer evaluation."""
    table = [[{exponent: int(coefficient) for exponent, coefficient in entry.to_dict().items()}
              for entry in row] for row in matrix]
    degrees = [sum(max((exponent[i] for entry in row for exponent in entry), default=0)
                   for row in table) for i in range(3)]
    strides = (1, degrees[0] + 1, (degrees[0] + 1) * (degrees[1] + 1))
    # The l1 norm of each determinant is bounded by the Leibniz expansion.
    row_bounds = [max(1, max(sum(abs(c) for c in entry.values()) for entry in row)) for row in table]
    bound = factorial(len(table)) * prod(row_bounds)
    width = (bound.bit_length() + 8) // 8
    base = 1 << (8 * width)

    def encode(terms):
        positions = [(sum(i * stride for i, stride in zip(exponent, strides)), coef)
                     for exponent, coef in terms.items()]
        if not positions:
            return fmpz(0)
        length = (max(pos for pos, _ in positions) + 1) * width
        positive, negative = bytearray(length), bytearray(length)
        for pos, coef in positions:
            digits = positive if coef > 0 else negative
            digits[pos * width:(pos + 1) * width] = abs(coef).to_bytes(width, 'little')
        return fmpz(int.from_bytes(positive, 'little')) - fmpz(int.from_bytes(negative, 'little'))

    def decode(value):
        # Balanced digits recover signed coefficients even across borrows.
        number = int(value)
        sign = 1 if number >= 0 else -1
        number = abs(number)
        length = (number.bit_length() + 7) // 8 + width
        digits = number.to_bytes(length, 'little')
        carry = 0
        terms = {}
        for pos, offset in enumerate(range(0, length, width)):
            digit = int.from_bytes(digits[offset:offset + width], 'little') + carry
            carry = int(digit >= base // 2)
            digit -= carry * base
            if digit:
                z, lower = divmod(pos, strides[2])
                y, x = divmod(lower, strides[1])
                assert z <= degrees[2] and abs(digit) <= bound
                terms[x, y, z] = sign * digit
        assert not carry
        return terms

    integer_matrix = [[encode(terms) for terms in row] for row in table]
    for minor in leading_minors(integer_matrix, fmpz(1)):
        yield decode(minor)


def terms_on_face(polynomial, positive_coordinates):
    return [coefficient for exponent, coefficient in polynomial.items()
            if all(active or power == 0 for active, power in zip(positive_coordinates, exponent))]


def verify_chamber(alphabet, chamber):
    ctx = fmpz_mpoly_ctx.get(['A', 'B', 'C'])
    zero, one = ctx.constant(0), ctx.constant(1)
    variables = [offset is not None for _, offset in chamber]
    parameters = tuple(value * one if offset is None else offset + variable
                       for (value, offset), variable in zip(chamber, ctx.gens()))
    coefficients = numerator(alphabet, parameters, zero, one)
    coefficient_terms = [coefficient.to_dict() for coefficient in coefficients]
    assert all(all(value > 0 for value in terms.values()) for terms in coefficient_terms), chamber
    matrix = bezout_matrix(coefficients, zero)
    minor_terms = list(packed_minor_terms(matrix)) if all(variables) else [
        minor.to_dict() for minor in leading_minors(matrix, one)
    ]

    degrees = set()
    for face in product(*((False, True) if variable else (False,) for variable in variables)):
        degree = max(i for i, terms in enumerate(coefficient_terms) if terms_on_face(terms, face))
        degrees.add(degree)
        for i in range(degree):
            remaining = terms_on_face(minor_terms[i], face)
            assert remaining and all(coefficient > 0 for coefficient in remaining), (chamber, face, i + 1)
    print(f'{chamber}: degrees {sorted(degrees)}, verified', flush=True)


def verify(alphabet, threshold):
    # Each parameter is fixed below the threshold or is threshold plus a nonnegative integer.
    sectors = [*((i, None) for i in range(1, threshold)), (0, threshold)]
    for ia, ib, ic in product(range(len(sectors)), repeat=3):
        if ia <= ic:  # Swapping the overhangs preserves the skew tableau count.
            verify_chamber(alphabet, (sectors[ia], sectors[ib], sectors[ic]))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--alphabet', type=int, default=4)
    parser.add_argument('--threshold', type=int, default=2)
    args = parser.parse_args()
    verify(args.alphabet, args.threshold)
