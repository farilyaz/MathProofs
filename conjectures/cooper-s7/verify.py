"""Exact finite checks for the three integral moments of Cooper's s_7."""

from functools import cache
from math import comb, factorial


def check_digits(p, n):
    """Compare factorials directly, including the extra point for odd n."""

    def units(x):
        return factorial(p * x) // (p**x * factorial(x))

    def product(a, b):
        result = 1
        for j in range(a, b + 1):
            if j % p:
                result *= j
        return result

    count = 0
    for k in range(n // 2, n + 1):
        top = units(n + k) * units(2 * k)
        bottom = units(k) ** 3 * units(n - k) ** 2 * units(max(0, 2 * k - n))
        if 2 * k < n:
            top *= factorial(p - 1)  # reciprocal of the backward unit block
        for t in range(p):
            x = p * k + t
            numerator = top * product(p * (n + k) + 1, p * (n + k) + t)
            numerator *= product(2 * p * k + 1, 2 * x)
            denominator = bottom * product(p * k + 1, x) ** 3
            denominator *= product(p * (2 * k - n) + 1, 2 * x - p * n + 1)
            if t:
                numerator *= (
                    p * (n - k) * product(p * (n - k) - t + 1, p * (n - k) - 1)
                ) ** 2
            if 2 * t + 1 < p:
                numerator *= 2 * k - n + 1
            else:
                denominator *= p
            if 2 * t >= p:
                numerator *= p * (2 * k + 1)

            def scaled(y, j):
                return comb(y, j) ** 2 * comb(y + j, j) * comb(2 * j, y - 1)

            if scaled(p * n, x) * denominator != p * scaled(n, k) * numerator:
                raise ArithmeticError((p, n, k, t))
            count += 1
    return count


@cache
def vector(n):
    # The third coordinate includes k=floor(n/2), even for odd n.
    a = b = c = 0
    k = n // 2
    v = comb(n, k) ** 2 * comb(n + k, k) * comb(2 * k, n - 1)
    while True:
        a += (2 * k - n + 1) * v
        b += k * (2 * k - n + 1) * v
        c += (n - k) ** 2 * v
        if k == n:
            break
        v, rem = divmod(
            v * (n - k) ** 2 * (n + k + 1) * 2 * (2 * k + 1),
            (k + 1) ** 2 * (2 * k - n + 2) * (2 * k - n + 3),
        )
        if rem:
            raise ArithmeticError((n, k))
        k += 1
    if a % n or b % n**2 or c % n**2:
        raise ArithmeticError(n)
    return a // n, b // n**2, c // n**2


def direct(n):
    a = b = c = 0
    for k in range(n + 1):
        coeff = comb(n + k, k)
        a += coeff * comb(n, k) ** 2 * comb(2 * k, n)
        if k:
            b += coeff * comb(n, k) * comb(n - 1, k - 1) * comb(2 * k, n)
        c += coeff * comb(n - 1, k) ** 2 * comb(2 * k, n - 1)
    return a, b, c


def differences(p, m, last):
    count = 0
    for i, values in enumerate(zip(*(vector(m * p**r) for r in range(last + 1)))):
        for h in range(1, last + 1):
            values = [b - p ** (h - 1) * a for a, b in zip(values, values[1:])]
            for r, v in enumerate(values):
                if v % p ** (h * r + h * (h - 1) // 2 + 1):
                    raise ArithmeticError((p, m, i, h, r))
                count += 1
    return count


if __name__ == "__main__":
    for n in range(1, 101):
        if vector(n) != direct(n):
            raise ArithmeticError(n)
    print("100 vectors agree with direct binomial sums.")
    print(
        sum(check_digits(p, n) for p in (5, 7, 11, 13, 17) for n in range(1, 16)),
        "digit identities checked.",
    )
    print(
        sum(
            differences(p, m, last)
            for p, last in [(5, 5), (7, 4), (11, 3), (13, 3), (17, 2)]
            for m in (1, 2, 3)
        ),
        "finite differences checked.",
    )
