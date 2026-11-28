"""Replay Morse link coefficients via their secant-number differential equation."""

from math import comb

from verify import path_counts


def morse_counts(limit):
    secant = [1]
    morse, square = [0], [0]
    for n in range(1, limit + 1):
        secant.append(sum((-1) ** (j + 1) * comb(2 * n, 2 * j) * secant[n - j]
                          for j in range(1, n + 1)))
        coefficient = 4**(n - 1) * secant[n] - sum(
            square[j] * 4**(n - j - 1) * secant[n - j] for j in range(2, n)
        )
        term, remainder = divmod(coefficient, n)
        if remainder:
            raise ArithmeticError(f"Inexact differential recurrence at n={n}")
        morse.append(term)
        square.append(sum(morse[j] * morse[n - j] for j in range(1, n)))
    morse[0] = 1
    return morse


def main():
    limit = 96
    # An upper bound on all weighted path totals through limit.
    bound = comb(2 * limit, limit) * ((2 * limit - 1) ** 2) ** limit
    modulus = 3 ** bound.bit_length()
    recurrence = morse_counts(limit)
    if recurrence != list(path_counts(limit, modulus)):
        raise ArithmeticError("Secant differential recurrence disagrees with path counts")
    print(f"Secant differential recurrence matches exact counts through n={limit}.")


if __name__ == "__main__":
    main()
