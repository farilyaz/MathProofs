"""Direct labelled check of the multivariate parking identity (standard library)."""

from collections import Counter
from itertools import combinations, product
from fractions import Fraction
from math import prod


def enumerate_words(labels, spots):
    counts = Counter()
    for w in product(range(1, spots + 1), repeat=len(labels)):
        if all(a <= spots - j for j, a in enumerate(sorted(w, reverse=True))):
            counts[sum(1 << (i - 1) for i, a in zip(labels, w) if a > i)] += 1
    return counts


def check(m, n):
    labels = tuple(range(1, m + 1))
    M = n - m + 1
    actual = enumerate_words(labels, n)
    signed = Counter()
    for mask in range(1 << m):
        choices = [n + 1 - i if mask & (1 << (i - 1)) else i for i in labels]
        total = prod(choices)
        signed[mask] = total - sum(
            total // choices[i - 1] for i in labels if mask & (1 << (i - 1))
        )
    predicted = signed.copy()
    for r in range(max(0, m - M)):
        N = m - r
        for outside in combinations(labels, r):
            inner = [i for i in labels if i not in outside]
            for i in inner:
                h = max(0, i - (M + r))
                if not h:
                    continue
                weights = enumerate_words(outside, M + r - 1)
                for j in inner:
                    if i == j:
                        continue
                    c = max(0, j - (M + r))
                    nxt = Counter()
                    for mask, v in weights.items():
                        nxt[mask] += c * v
                        nxt[mask | (1 << (j - 1))] += (N - c) * v
                    weights = nxt
                for mask, v in weights.items():
                    mass, remainder = divmod(h * v, N)
                    if remainder:
                        raise ArithmeticError("non-integral edge weight")
                    predicted[mask] -= mass
                    predicted[mask | (1 << (i - 1))] += mass
    if predicted != actual:
        raise ArithmeticError((m, n, predicted - actual, actual - predicted))
    # Rank-one determinant formula for prefix inclusion probabilities.
    for mask in range(1 << m):
        subset = [i for i in labels if mask & (1 << (i - 1))]
        prefix = all(i <= M for i in subset)
        if not prefix and len(subset) != 1:
            continue
        minor = prod(Fraction(n + 1 - i, n + 1) for i in subset) * (
            1 - sum(Fraction(i, M * (n + 1 - i)) for i in subset)
        )
        observed = Fraction(
            sum(v for s, v in actual.items() if s & mask == mask), sum(actual.values())
        )
        if (prefix and observed != minor) or (not prefix and observed <= minor):
            raise ArithmeticError((m, n, subset, observed, minor))
    for k in range(1, m + 1):
        excess = sum(actual[s] - signed[s] for s in range(1 << m) if s.bit_count() >= k)
        if (k <= M and excess != 0) or (k > M and excess <= 0):
            raise ArithmeticError((m, n, k, excess))


if __name__ == "__main__":
    total = 0
    for m in range(1, 7):
        for n in range(m, min(2 * m, 8) + 1):
            check(m, n)
            total += 1
    print("Verified all excedance sets and tails for", total, "size pairs.")
