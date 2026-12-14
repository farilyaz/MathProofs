"""Exact Descartes counts for one missing space. Requires python-flint."""

from math import atan2, floor, hypot, log, pi, sin
from flint import fmpz_poly as Poly

X = Poly([0, 1])


def polynomial(m):
    product, derivative = Poly([1]), Poly()
    for i in range(1, m + 1):
        factor = 2 * m - 1 - i * X
        derivative = derivative * factor + product
        product *= factor
    return product - derivative + m ** (m - 2) * X


def positive_roots(p, depth=0):
    """Descartes subdivision at 1 using x+1 and 1/(x+1)."""
    if depth > 1200:
        raise ArithmeticError("subdivision did not terminate")
    signs = [c > 0 for c in p.coeffs() if c]
    changes = sum(a != b for a, b in zip(signs, signs[1:]))
    if changes < 2:
        return changes
    right = p(X + 1)
    if not right[0]:
        raise ArithmeticError("root at a subdivision point")
    left = Poly(p.coeffs()[::-1])(X + 1)
    return positive_roots(left, depth + 1) + positive_roots(right, depth + 1)


# Floating point is used only for the asymptotic prediction.
ALPHA = 0.6210658223953869
Y = 2 / (1 - ALPHA)
R = (Y - 2) / 2
LAMBDA = Y / 2 + log(R)
A, B = 1 + log(R) / Y, pi / Y
PHI, ETA = atan2(B, A), atan2(pi, LAMBDA)
K = 2 * R ** (0.5 + 1 / Y)
OFFSET = 1 / Y - 1 + (PHI + ETA) / pi + log(Y / (K * hypot(A, B) * sin(ETA))) / LAMBDA


def prediction(m):
    return ALPHA * m - 2 * log(m) / LAMBDA + OFFSET


if __name__ == "__main__":
    import sys

    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    previous = None
    misses = []
    jumps = []
    increases = []
    for m in range(6, limit + 1):
        p = polynomial(m)
        if p.degree() != m or not p[0]:
            raise ArithmeticError("unexpected degree or zero constant")
        count = m - positive_roots(p)
        if previous is not None and count - previous not in (0, 2):
            jumps.append(m)
        if previous is not None and count - previous == 2:
            increases.append(m)
        previous = count
        x = prediction(m)
        if count != 2 * floor(x / 2):
            misses.append(m)
        if m % 25 == 0 or m == limit:
            print(m, count, round(x, 6), flush=True)
    from collections import Counter

    print("Gap counts", Counter(b - a for a, b in zip(increases, increases[1:])))
    print("Rounding misses", misses)
    print("Steps outside {0, 2}", jumps)
