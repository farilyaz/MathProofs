"""Exact parking counts via the longest overloaded suffix. Requires python-flint."""

from collections import Counter
from functools import cache
from math import comb, floor, hypot, lgamma, log, pi, sin

from verify_staircase import (
    X,
    Poly,
    positive_roots,
    ALPHA,
    Y,
    R,
    LAMBDA,
    A,
    B,
    PHI,
    ETA,
    polynomial,
)


def correction(m, d):
    """Return (true - determinant)/X for X=1-1/t, after dividing both by t^m."""
    if not 1 <= d < m:
        raise ValueError("need 1 <= d < m")
    M = m - d
    e = [Poly([1])] + [Poly() for _ in range(d - 1)]
    for i in range(1, M + 1):
        for j in range(min(i, d - 1), 0, -1):
            e[j] += (M - i * X) * e[j - 1]

    @cache
    def outside(slot, regular, mask, fixed):
        # Regular labels have their outside weights accounted for separately.
        if slot == 0:
            return Poly() if regular else (M * (1 - X)) ** mask.bit_count()
        ans = Poly()
        used = mask
        while True:
            weight = (1 - X) ** ((used >> (slot - 1)).bit_count())
            for b in range(regular + 1):
                if fixed + regular - b + (mask ^ used).bit_count() >= slot:
                    ans += (
                        comb(regular, b)
                        * weight
                        * outside(slot - 1, regular - b, mask ^ used, fixed)
                    )
            if not used:
                break
            used = (used - 1) & mask
        return ans

    answer = Poly()
    for r in range(d):
        N = m - r
        for mask in range(1 << d):
            regular = r - mask.bit_count()
            if regular < 0 or regular > M:
                continue
            active = [j - r for j in range(r + 1, d + 1) if not mask & (1 << (j - 1))]
            if not active:
                continue
            prod, weighted = Poly([1]), Poly()
            for h in active:
                weighted = weighted * (N - h * X) + h * prod
                prod *= N - h * X
            inside, remainder = divmod(weighted * N ** (N - len(active)), Poly([N]))
            if remainder:
                raise ArithmeticError("nonintegral inside sum")
            outer = sum(
                e[b] * comb(M - b, regular - b) * outside(r, regular - b, mask, b)
                for b in range(regular + 1)
            )
            answer += inside * outer
    return answer


def build(m, d):
    product, derivative = Poly([1]), Poly()
    for i in range(1, m + 1):
        factor = 2 * m - d - i * X
        derivative = derivative * factor + product
        product *= factor
    return product - derivative + X * correction(m, d)


def small_checks():
    from verify_density_boundary import success

    checked = 0
    for m in range(2, 9):
        for d in range(1, m):
            p = build(m, d)
            for y in range(m + 1):
                if p(y) != success(m, 2 * m - 1 - d, y):
                    raise ArithmeticError((m, d, y, p(y), success(m, 2 * m - 1 - d, y)))
            checked += 1
    print("Direct comparisons", checked, flush=True)


def prediction(m, d):
    log_L = 1 - d + log(Y) + (d - 1) * log(R) - lgamma(d)
    log_K = log(2) + (0.5 + d / Y) * log(R)
    return (
        m * ALPHA
        + (d - 3) * log(m) / LAMBDA
        + d / Y
        - d
        + (PHI + ETA) / pi
        + (log_L - log_K - log(hypot(A, B) * sin(ETA))) / LAMBDA
    )


def scan(d, limit):
    increases = []
    misses = []
    steps = []
    previous = None
    for m in range(d + 2, limit + 1):
        p = build(m, d)
        if p.degree() != m or not p[0] or not p(1):
            raise ArithmeticError((m, d, "degree or endpoint"))
        if d == 1 and p != polynomial(m):
            raise ArithmeticError("one-space correction mismatch")
        count = m - positive_roots(p)
        if count != 2 * floor(prediction(m, d) / 2):
            misses.append(m)
        if previous is not None:
            if count - previous == 2:
                increases.append(m)
            elif count != previous:
                steps.append((m, count - previous))
        previous = count
    gaps = Counter(b - a for a, b in zip(increases, increases[1:]))
    exceptions = [
        (a, b) for a, b in zip(increases, increases[1:]) if b - a not in (3, 4)
    ]
    print(
        "d",
        d,
        "exceptional gaps",
        exceptions,
        "final",
        previous,
        "gaps",
        dict(gaps),
        "other steps",
        steps,
        "misses",
        len(misses),
        "last",
        misses[-5:],
        flush=True,
    )


if __name__ == "__main__":
    import sys

    small_checks()
    for d in range(1, 7):
        scan(d, int(sys.argv[1]) if len(sys.argv) > 1 else 100)
