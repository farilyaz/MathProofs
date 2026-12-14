"""Independent suffix counts and exact moment integration. Python 3.10+, stdlib."""

from fractions import Fraction as F
from functools import cache
from math import comb, factorial
from itertools import product
from collections import Counter


def suffix_row(m, n, a):
    # Assign labels to spots from right to left, rejecting every overload.
    dp = [1] + [0] * m
    for length in range(1, n + 1):
        dp = [
            sum(dp[i] * comb(m - i, k - i) for i in range(k + 1)) if k <= length else 0
            for k in range(m + 1)
        ]
        if length == n - a:
            late = dp
    # Reverse the direction for the prefix, retaining completion counts.
    finish = [0] * m + [1]
    for length in range(n, n - a, -1):
        finish = [
            sum(comb(m - i, k - i) * finish[k] for k in range(i, min(m, length) + 1))
            for i in range(m + 1)
        ]
    return [late[i] * finish[i] for i in range(min(m, n - a) + 1)]


@cache
def volume(M, ell, j):
    # Integral of x_ell^j over the ordered simplex with bounds M+i-1.
    if ell == 0:
        return F(j == 0)
    return (
        (M + ell - 1) ** (j + 1) * volume(M, ell - 1, 0) - volume(M, ell - 1, j + 1)
    ) / (j + 1)


def formula(m, n, a):
    M = n - m + 1
    if a <= M:
        row = [comb(m - 1, k) * a ** (m - 1 - k) * (n + 1 - a) ** k for k in range(m)]
        return [a * x + (M - a) * y for x, y in zip(row + [0], [0] + row)][
            : min(m, n - a) + 1
        ]
    ell = a - M
    D = n - a
    c = factorial(m) // factorial(D + 1)

    def moment(j):
        return sum(
            comb(j, i) * a ** (j - i) * (-1) ** i * volume(M, ell, i)
            for i in range(j + 1)
        )

    return [c * comb(D, k) * (D + 1) ** k * moment(D + 1 - k) for k in range(D + 1)]


def direct(m, n):
    counts = [Counter() for _ in range(n)]
    for word in product(range(1, n + 1), repeat=m):
        if all(v <= n - i for i, v in enumerate(sorted(word, reverse=True))):
            for a in range(1, n):
                counts[a][sum(v > a for v in word)] += 1
    return counts


if __name__ == "__main__":
    from verify_root_counts import nonreal_count

    total = brute = sturm = 0
    for n in range(2, 21):
        for m in range(1, n + 1):
            words = direct(m, n) if n <= 6 else None
            for a in range(1, n):
                row = suffix_row(m, n, a)
                if row != formula(m, n, a) or sum(row) != (n - m + 1) * (n + 1) ** (
                    m - 1
                ):
                    raise ArithmeticError((m, n, a, row, formula(m, n, a)))
                total += 1
                if words:
                    if row != [words[a][k] for k in range(len(row))]:
                        raise ArithmeticError((m, n, a, "direct"))
                    brute += 1
                if a > n - m + 1:
                    if nonreal_count(row) != 2 * ((n - a) // 2):
                        raise ArithmeticError((m, n, a, "roots"))
                    sturm += 1
    print(total, "rows,", brute, "direct checks,", sturm, "Sturm checks")
    for a in (1, 2):
        print(6, 6, a, suffix_row(6, 6, a))
