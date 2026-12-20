"""Integer and rational tests of the eta digit formula."""

from fractions import Fraction as F
from functools import cache
from math import comb, prod, factorial


@cache
def S(y, k):
    if k < 0 or k > y:
        return 0
    if 2 * k > y:
        return -S(y, y - k)
    if 5 * k > y:
        return 0
    return (-1) ** k * comb(y, k) ** 3 * comb(4 * y - 5 * k - 1, 3 * y - 1)


def parts(y, k):
    return (
        (k - y) ** 3 * (k - y / 5),
        (k + 1) ** 3 * (k + 1 - 4 * y / 5),
        [k + (i - y) / 5 for i in range(1, 5)],
        [k + (i - 4 * y) / 5 for i in range(1, 5)],
    )


def bezout(y, k, j):
    d = 3 * (y + 1) * (3 * y + 1) * (3 * y + 2)
    return [
        (1, 0),
        (-5 * (25 * k * k + 5 * k * y + 40 * k + 7 * y * y + 13 * y + 18) / d, 125 / d),
        (25 * (10 * k + y + 9) / d, 25 * (-10 * k + 11 * y - 1) / d),
        (-125 / d, 5 * (25 * k * k - 55 * k * y + 10 * k + 37 * y * y - 2 * y + 3) / d),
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
                U(n) ** 3
                * U(4 * n - 5 * k)
                / (U(k) ** 3 * U(n - k) ** 3 * U(3 * n) * U(n - 5 * k))
            )
            if S(p * n, p * k) != h * S(n, k):
                raise ArithmeticError((p, n, k))
            for t in range(1, p):
                aa, bb, ll, rr = parts(p * y, p * k + t - 1)
                j = 5 * t // p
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
                    p**4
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
    s = comb(4 * n - 1, 3 * n - 1)
    sums = [0, 0, 0]
    for k in range(n // 5 + 1):
        for i in range(3):
            sums[i] += s * (2 * k - n) ** (2 * i + 1)
        if k < n // 5:
            num = -((n - k) ** 3) * prod(n - 5 * k - i for i in range(5))
            den = (k + 1) ** 3 * prod(4 * n - 5 * k - i for i in range(1, 6))
            s, rem = divmod(s * num, den)
            if rem:
                raise ArithmeticError((n, k))
    return tuple(F(a, 4**i * n ** min(2 * i + 1, 4)) for i, a in enumerate(sums))


def tower(p, m, last):
    vs = [vec(m * p**r) for r in range(last + 1)]
    chi = 1 if p % 5 in (1, 4) else -1
    count = 0
    for i in range(3):
        row = [v[i] if i != 2 else 50 * v[2] + v[0] - 12 * v[1] for v in vs]
        row = [b - (chi if i == 2 else 1) * a for a, b in zip(row, row[1:])]
        for h in range(1, last + 1):
            for r, v in enumerate(row):
                if v.denominator % p == 0 or v.numerator % p ** (
                    r * h + h * (h - 1) + int(i < 2 or h > 2)
                ):
                    raise ArithmeticError((p, m, i, h, r, v.numerator % p**3))
                count += 1
            row = [b - p ** (2 * h) * a for a, b in zip(row, row[2:])]
    return count


def eta_residue(p, j, precision=13):
    """Left-arm sum modulo p^precision. Carry j extra digits until division by n."""
    h = precision + j
    n = p**j
    mod = p**h
    unit = 1
    power = 0

    def update(a, b):
        nonlocal unit, power
        while a % p == 0:
            a //= p
            power += 1
        while b % p == 0:
            b //= p
            power -= 1
        unit = unit * a * pow(b, -1, mod) % mod

    for i in range(1, n + 1):
        update(3 * n + i, i)
    update(5, 4)
    total = 0
    for k in range(n // 5 + 1):
        if power < 0:
            raise ArithmeticError(k)
        total = (total + unit * p**power * (n - 2 * k)) % mod
        if k < n // 5:
            update(
                -((n - k) ** 3) * prod(n - 5 * k - i for i in range(5)),
                (k + 1) ** 3 * prod(4 * n - 5 * k - i for i in range(1, 6)),
            )
    value, rem = divmod(total, n)
    if rem:
        raise ArithmeticError((p, j))
    return value


def sign_check(p, expected):
    row = [eta_residue(p, j) for j in range(6)]
    print(p, "six residues:", row)
    for j in range(4):
        if row[j] != (-F(5, 3) * vec(p**j)[0]) % p**13:
            raise ArithmeticError((p, j))
    for i in range(5):
        row = [(y - p**i * x) % p**13 for x, y in zip(row, row[1:])]
    cubic = -sum(pow(t, -3, p) for t in range(p // 5 + 1, 2 * p // 5 + 1)) % p
    if not cubic or (-2 * cubic) % p != expected or row != [expected * p**12]:
        raise ArithmeticError((p, cubic, row))
    print(p, "alternating cubic divided by p^3 modulo p:", cubic)


if __name__ == "__main__":
    sign_check(7, 2)
    sign_check(13, 10)
    a, b = 0, 1
    for n in range(100):
        a, (b, r) = (
            b,
            divmod(
                (2 * n + 1) * (11 * n * (n + 1) + 5) * b - 125 * n**3 * a, (n + 1) ** 3
            ),
        )
        if r or b != F(-5, 3) * vec(n + 1)[0]:
            raise ArithmeticError(n)
    print("100 recurrence checks passed.")
    for p in (7, 11, 13, 17, 19):
        print(p, test_digits(p))
        print(sum(tower(p, m, 3) for m in (1, 2)), "signed differences.")
        for m in range(1, 2 * p + 1):
            a, b, c = vec(m)
            u, v, w = vec(m * p)
            if p % 5 in (1, 4):
                f, g, h = -9 * m * (4 * m + 3), 8 * m * (50 * m + 33), 400
            else:
                f, g, h = (
                    -(36 * m * m + 45 * m + 16),
                    8 * (58 * m * m + 75 * m + 24),
                    -400,
                )
            residual = 200 * (3 * m + 1) * (3 * m + 2) * w - f * u - g * v - h * c
            if residual.numerator % p or residual.denominator % p == 0:
                raise ArithmeticError((p, m))
        print(2 * p, "inverse checks.")
