"""Exact tests for the two binomial transforms of the Franel numbers."""

from math import comb
from functools import cache


@cache
def seq(a, n):
    x, b, c = (17, 6, 72) if a == 8 else (10, 3, 9)
    h, u = 0, 1
    for j in range(n):
        v, r = divmod((x * j * (j + 1) + b) * u - c * j * j * h, (j + 1) ** 2)
        if r:
            raise ArithmeticError((a, n, j))
        h, u = u, v
    return u


def direct():
    franel = [sum(comb(n, k) ** 3 for k in range(n + 1)) for n in range(101)]
    for a in (8, -1):
        for n in range(101):
            val = sum(comb(n, k) * (-a) ** (n - k) * franel[k] for k in range(n + 1))
            if seq(a, n) != (-1 if a == 8 else 1) ** n * val:
                raise ArithmeticError((a, n))
            if a == -1 and val != sum(
                comb(n, k) ** 2 * comb(2 * k, k) for k in range(n + 1)
            ):
                raise ArithmeticError(n)
    print("202 transforms and 101 central-binomial sums passed.")


def check(p, m, last, a):
    chi = 1 if p % 3 == 1 else -1
    count = 0
    for i in (0, 1):
        row = [seq(a, m * p**r - i) for r in range(last + 1)]
        row = [b - (chi if i else 1) * v for v, b in zip(row, row[1:])]
        for h in range(1, last + 1):
            for r, v in enumerate(row):
                if v % p ** (r * h + h * (h - 1) + 1):
                    raise ArithmeticError((a, p, m, i, r, h))
                count += 1
            row = [b - p ** (2 * h) * v for v, b in zip(row, row[2:])]
    return count


def transform(n, mod):
    """Compute the defining sum via the inner Franel recurrence only."""
    prev, current = 0, 1
    choose = 1
    result = 0
    for j in range(n + 1):
        result = (8 * result + (-1) ** j * (choose % mod) * (current % mod)) % mod
        next_term, rem = divmod(
            (7 * j * (j + 1) + 2) * current + 8 * j * j * prev, (j + 1) ** 2
        )
        if rem:
            raise ArithmeticError(j)
        prev, current = current, next_term
        choose = choose * (n - j) // (j + 1)
    return result


def obstruction(p, r):
    row = [seq(8, p**j) for j in range(r, r + 4)]
    mod = p ** (3 * r + 4)
    residues = [x % mod for x in row]
    if residues != [transform(p**j, mod) for j in range(r, r + 4)]:
        raise ArithmeticError(residues)
    print("Four residues agree:", residues)
    for i in range(3):
        row = [b - p**i * v for v, b in zip(row, row[1:])]
    if row[0] % mod != mod // p:
        raise ArithmeticError(row[0] % mod)
    print("Unsigned difference:", row[0] % mod, "modulo", mod)


if __name__ == "__main__":
    direct()
    print(
        sum(
            check(p, m, last, a)
            for p, last in [(5, 6), (7, 5), (11, 4), (13, 3), (17, 3)]
            for a in (8, -1)
            for m in (1, 2)
        ),
        "differences passed.",
    )
    obstruction(5, 3)
