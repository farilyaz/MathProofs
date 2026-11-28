"""Verify the 5-adic disproof and screen the neighboring 3-adic conjecture."""

import argparse
from collections import defaultdict


def weight(height):
    return (2 * height + 1) ** 2


def cutoff(modulus):
    """Return the first height whose attainment forces zero weight modulo modulus."""
    height, product = 0, 1
    while product:
        product = product * weight(height) % modulus
        height += 1
    return height


def path_counts(limit, modulus):
    height_count = cutoff(modulus)
    weights = [weight(h) for h in range(height_count)]
    even = [1] + [0] * height_count
    odd = [0] * (height_count + 1)
    yield even[0]
    for _ in range(limit):
        for h in range(1, height_count, 2):
            odd[h] = (even[h - 1] * weights[h - 1] + even[h + 1]) % modulus
        even[0] = odd[1]
        for h in range(2, height_count, 2):
            even[h] = (odd[h - 1] * weights[h - 1] + odd[h + 1]) % modulus
        yield even[0]


def continued_fraction_polynomials(height_count, modulus):
    numerator, denominator = [1], [1]
    for h in range(height_count - 2, -1, -1):
        next_denominator = [0] * max(len(denominator), len(numerator) + 1)
        next_denominator[:len(denominator)] = denominator
        for i, coefficient in enumerate(numerator, 1):
            next_denominator[i] = (next_denominator[i] - weight(h) * coefficient) % modulus
        numerator, denominator = denominator, next_denominator

    return numerator, denominator


def continued_fraction_counts(limit, height_count, modulus):
    numerator, denominator = continued_fraction_polynomials(height_count, modulus)
    coefficients = []
    for n in range(limit + 1):
        initial = numerator[n] if n < len(numerator) else 0
        correction = sum(denominator[j] * coefficients[n - j]
                         for j in range(1, min(n + 1, len(denominator))))
        coefficients.append((initial - correction) % modulus)
    return coefficients


def pair_matrix():
    """Two steps on even heights 0, 2, ..., 16 with heights >=18 omitted."""
    matrix = [[0] * 9 for _ in range(9)]
    for i in range(9):
        h = 2 * i
        matrix[i][i] = weight(h)
        if i > 0:
            matrix[i][i] += weight(h - 1)
            matrix[i - 1][i] = 1
        if i + 1 < 9:
            matrix[i + 1][i] = weight(h) * weight(h + 1)
    return matrix


def apply_power(matrix, exponent, vector, modulus):
    while exponent:
        if exponent & 1:
            vector = [sum(a * b for a, b in zip(row, vector)) % modulus for row in matrix]
        exponent >>= 1
        if exponent:
            columns = list(zip(*matrix))
            matrix = [[sum(a * b for a, b in zip(row, column)) % modulus for column in columns]
                      for row in matrix]
    return vector


def valuation(value, prime):
    if value == 0:
        raise ValueError("The residue is zero at the chosen precision.")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def verify_five_adic():
    modulus = 5**10
    witness = 785
    period = 2 * 5**7
    height_count = cutoff(modulus)
    residues = list(path_counts(witness, modulus))
    if height_count != 18 or residues != continued_fraction_counts(witness, height_count, modulus):
        raise ArithmeticError("Weighted path and continued fraction calculations disagree")
    failures = []
    for n in range(4, witness + 1):
        predicted = 2 if n % 2 == 0 else valuation(4 * n - 15, 5) + 3
        actual = valuation(residues[n], 5)
        if actual != predicted:
            failures.append((n, predicted, actual))
    if failures != [(785, 8, 9)]:
        raise ArithmeticError(f"Unexpected finite search results: {failures}")

    matrix = pair_matrix()
    state = apply_power(matrix, witness, [1] + [0] * 8, modulus)
    if state[0] != residues[witness] or state[0] != 4 * 5**9:
        raise ArithmeticError("Unexpected residue at the witness")
    if apply_power(matrix, period, state, modulus) != state:
        raise ArithmeticError("The proposed period does not preserve the witness state")
    if period % 2 != 0 or (4 * period) % (5**6) != 0:
        raise ArithmeticError("The progression does not preserve the predicted valuation")
    print(f"Conjecture 4.13: first failure through {witness} is {failures[0]}")
    print(f"State at {witness} modulo {modulus}: {state}")
    print(f"State repeats after {period} terms, giving a counterexample at {witness} + {period}t for every t >= 0.")


def scan_three_adic():
    modulus = 3**24
    limit = 200_000
    data = [(n, valuation((value - 1) % modulus, 3))
            for n, value in enumerate(path_counts(limit, modulus)) if n >= 3 and n % 2]
    level = 1
    forced = []
    while True:
        level *= 3
        groups = defaultdict(list)
        for n, value in data:
            groups[n % level].append((n, value))
        varying = [(residue, values) for residue, values in groups.items()
                   if any(value != values[0][1] for _, value in values)]
        if len(varying) != 1:
            break
        residue, data = varying[0]
        forced.append((level, residue))

    print(f"Conjecture 4.14: tested {limit // 2 - 1} odd indices from 3 through {limit - 1}.")
    print(f"Forced residues (modulus, residue): {forced}")
    if varying:
        for residue, group in varying:
            anchor = group[0]
            conflict = next(pair for pair in group if pair[1] != anchor[1])
            print(f"Incompatible branch {residue} modulo {level}: {anchor}, {conflict}")
    else:
        print(f"No residue-tree contradiction in this range. Child classes at modulus {level} are constant.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan-three-adic", action="store_true")
    args = parser.parse_args()
    verify_five_adic()
    if args.scan_three_adic:
        scan_three_adic()


if __name__ == "__main__":
    main()
