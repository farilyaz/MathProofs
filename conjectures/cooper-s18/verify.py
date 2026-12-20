"""Integer and rational tests of the s18 digit formula."""

from fractions import Fraction as F
from functools import cache
from math import comb, prod, factorial


@cache
def S(y, k):
    if k < 0 or k > y:
        return 0
    if 2 * k > y:
        return -S(y, y - k)
    if 3 * k > y:
        return 0
    return (
        (-1) ** k
        * comb(y, k)
        * comb(2 * k, k)
        * comb(2 * y - 2 * k, y - k)
        * comb(2 * y - 3 * k - 1, y - 1)
    )


def parts(y, k):
    a = (k - y) ** 2 * (k - y / 3)
    b = (k + 1) ** 2 * (k + 1 - 2 * y / 3)
    left = [k + (1 - y) / 3, k + F(1, 2), k + (2 - y) / 3]
    r = [k + (1 - 2 * y) / 3, k + F(1, 2) - y, k + (2 - 2 * y) / 3]
    return a, b, left, r


def bezout(y, k, j):
    d = (y + 1) * (4 * y + 1)
    return [
        (1, 0),
        (-3 * (6 * k + 2 * y + 5) / d, 18 / d),
        (18 / d, 3 * (-6 * k + 8 * y - 1) / d),
        (0, 1),
    ][j]


def test_digits(p):
    @cache
    def U(n):
        if n < 0:
            return 1 / U(-n)
        return F(factorial(p * n), p**n * factorial(n) * factorial(p - 1) ** n)

    count = rescued = 0
    for n in range(1, 12):
        y = F(n)
        for k in range(n + 1):
            a, b, left, r = parts(y, k)
            h = (
                U(2 * k)
                * U(2 * n - 2 * k)
                * U(2 * n - 3 * k)
                / (U(k) ** 3 * U(n - k) ** 3 * U(n - 3 * k))
            )
            if S(p * n, p * k) != h * S(n, k):
                raise ArithmeticError((p, n, k))
            for t in range(1, p):
                aa, bb, ll, rr = parts(p * y, p * k + t - 1)
                j = sum(p * i < 6 * t for i in (2, 3, 4))
                if t == 1:
                    aa = 1

                # Discard the divisible factors at their actual fine positions.
                def keep(v):
                    return prod(z for z in v if z.numerator % p)

                h *= aa * keep(ll) / (bb * keep(rr))
                u, v = bezout(y, k, j)
                if prod(r[:j]) * u + prod(left[j:]) * v != 1:
                    raise ArithmeticError(j)
                val = (
                    p**3
                    * h
                    * (
                        S(n, k) * a * prod(left[:j]) * u
                        + S(n, k + 1) * b * prod(r[j:]) * v
                    )
                )
                if val != S(p * n, p * k + t):
                    raise ArithmeticError((p, n, k, t, val, S(p * n, p * k + t)))
                count += 1
                rescued += int(val != 0 and S(n, k) == 0)
    return count, rescued


def vec(n):
    s = comb(2 * n, n) * comb(2 * n - 1, n - 1)
    first = third = 0
    for k in range(n // 3 + 1):
        first += s * (n - 2 * k)
        third += s * (n - 2 * k) ** 3
        if k < n // 3:
            num = -((n - k) ** 2) * (2 * k + 1) * prod(n - 3 * k - i for i in range(3))
            den = (
                (k + 1) ** 2
                * (2 * n - 2 * k - 1)
                * prod(2 * n - 3 * k - i for i in range(1, 4))
            )
            s, rem = divmod(s * num, den)
            if rem:
                raise ArithmeticError((n, k))
    return F(3 * first, n), F(3 * third, n**3)


def residue(p, n, h):
    """Evaluate the left arm, tracking powers of p separately."""
    mod = p**h
    unit = 1
    power = 0

    def update(num, den):
        nonlocal unit, power
        while num % p == 0:
            num //= p
            power += 1
        while den % p == 0:
            den //= p
            power -= 1
        unit = unit * num * pow(den, -1, mod) % mod

    for j in range(1, n + 1):
        update((n + j) * (n + j), j * j)
    update(1, 2)
    total = 0
    for k in range(n // 3 + 1):
        if power < 0:
            raise ArithmeticError(k)
        total = (total + unit * p**power * (n - 2 * k)) % mod
        if k < n // 3:
            num = -((n - k) ** 2) * (2 * k + 1) * prod(n - 3 * k - i for i in range(3))
            den = (
                (k + 1) ** 2
                * (2 * n - 2 * k - 1)
                * prod(2 * n - 3 * k - i for i in range(1, 4))
            )
            update(num, den)
    ans, rem = divmod(3 * total % mod, n)
    if rem:
        raise ArithmeticError(n)
    return ans


def check_tower(p, m, last):
    values = [vec(m * p**j) for j in range(last + 1)]
    count = 0
    for i in (0, 1):
        row = [a if i == 0 else a + 3 * b for a, b in values]
        eps = -1 if i and p % 3 == 2 else 1
        row = [y - eps * x for x, y in zip(row, row[1:])]
        for h in range(1, last + 1):
            for r, v in enumerate(row):
                if v.denominator % p == 0 or v.numerator % p ** (
                    h * r + h * (h - 1) + int(i == 0 or h > 1)
                ):
                    raise ArithmeticError((p, m, i, r, h))
                count += 1
            row = [y - p ** (2 * h) * x for x, y in zip(row, row[2:])]
    return count


if __name__ == "__main__":
    for p in [5, 7, 11, 13, 17, 19]:
        print(p, test_digits(p))
    for p in (5, 7, 11, 13, 17, 19):
        chi = 1 if p % 3 == 1 else -1
        for m in range(1, 2 * p + 1):
            a, b = vec(m)
            c, d = vec(p * m)
            diff = a + 3 * b + F(8 * m, 3) * c - chi * (4 * m + 1) * (c + 3 * d)
            if diff.denominator % p == 0 or diff.numerator % p:
                raise ArithmeticError((p, m))
    print("144 inverse matrix checks passed.")
    for n in range(1, 101):
        full = tuple(
            sum(S(n, k) * F(n - 2 * k, n) ** i for k in range(n + 1)) * F(3, 2)
            for i in (1, 3)
        )
        if full != vec(n):
            raise ArithmeticError(n)
    print("100 reflected sums passed.")
    print(
        sum(
            check_tower(p, m, 4 if p == 5 else 3)
            for p in (5, 7, 11, 13, 17, 19)
            for m in (1, 2)
        ),
        "signed differences passed.",
    )
    row = [residue(11, 11**j, 10 + j) for j in range(2, 6)]
    print("Residues:", row)
    if row != [8418906788, 24462163204, 2597557342, 2597557342]:
        raise ArithmeticError(row)
    for i in range(3):
        row = [(y - 11**i * x) % 11**10 for x, y in zip(row, row[1:])]
    if row != [6 * 11**9]:
        raise ArithmeticError(row)
    print("Unsigned obstruction:", row[0])
