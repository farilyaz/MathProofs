"""Finite tests of the two signed tower coordinates for Zagier B."""

from math import comb
from functools import cache


@cache
def vector(n):
    term = 3**n
    total = weighted = 0
    for k in range(n // 3 + 1):
        total += term
        weighted += (n - 3 * k) * term
        a = n - 3 * k
        term, rem = divmod(-term * a * (a - 1) * (a - 2), 27 * (k + 1) ** 3)
        if rem:
            raise ArithmeticError((n, k))
    second, rem = divmod(weighted, n)
    if rem:
        raise ArithmeticError(n)
    return total, second


def direct(n):
    def term(k):
        return (-1) ** k * 3 ** (n - 3 * k) * comb(3 * k, k) * comb(2 * k, k)

    return tuple(
        sum(term(k) * comb(m, 3 * k) for k in range(m // 3 + 1)) for m in (n, n - 1)
    )


def sign(p):
    return 1 if p % 3 == 1 else -1


def constant(p, precision):
    """Approximate reciprocal unit products with p-adic integral lengths."""
    mod = p**precision
    value = 1
    for s in range(1, p):
        exponent = 0
        for r in range(3):
            residue = (-r * pow(3, -1, p)) % p
            b3 = 3 * int(s <= residue) - (r + 3 * residue) // p
            exponent += b3
            length = b3 * pow(3, -1, mod) % mod
            product = 1
            inv = pow(s, -1, mod)
            for i in range(length):
                product = product * (1 + p * i * inv) % mod
            value = value * pow(product, -1, mod) % mod
        if exponent % 3:
            raise ArithmeticError((p, s))
        value = value * pow(-s, -(exponent // 3), mod) % mod
    if value != sign(p) % mod:
        raise ArithmeticError((p, value))


def check(p, m, last):
    chi = sign(p)
    count = 0
    for i, row in enumerate(zip(*(vector(m * p**r) for r in range(last + 1)))):
        # The other sign has zero constant term in this coordinate.
        row = [b - (chi if i else 1) * a for a, b in zip(row, row[1:])]
        for h in range(1, last + 1):
            for r, v in enumerate(row):
                if v % p ** (h * r + h * (h - 1) + 1):
                    raise ArithmeticError((p, m, i, h, r))
                count += 1
            row = [b - p ** (2 * h) * a for a, b in zip(row, row[2:])]
    return count


def check_sign_needed():
    """Cross-check B at four nodes via Zagier's three-term recurrence."""
    a, b = 1, 3
    nodes = [5**r for r in range(2, 6)]
    vals = []
    for n in range(2, nodes[-1] + 1):
        c, rem = divmod((9 * n * (n - 1) + 3) * b - 27 * (n - 1) ** 2 * a, n * n)
        if rem:
            raise ArithmeticError(n)
        a, b = b, c
        if n in nodes:
            if b != vector(n)[0]:
                raise ArithmeticError(n)
            vals.append(b % 5**10)
    print("B at four nodes modulo 5^10:", vals)
    for i in range(3):
        vals = [y - 5**i * x for x, y in zip(vals, vals[1:])]
    if vals[0] % 5**10 != 5**9:
        raise ArithmeticError(vals)
    print("Unsigned third difference is 5^9 modulo 5^10.")


if __name__ == "__main__":
    check_sign_needed()
    for n in range(1, 101):
        if direct(n) != vector(n):
            raise ArithmeticError(n)
    print("100 direct comparisons passed.")
    for p in (5, 7, 11, 13, 17, 19):
        constant(p, 4)
        print(p, sign(p))
    print(
        sum(
            check(p, m, last)
            for p, last in [(5, 6), (7, 5), (11, 4), (13, 3), (17, 3), (19, 3)]
            for m in (1, 2)
        ),
        "signed differences passed.",
    )
