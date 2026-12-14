"""Exact positivity certificate for the width-three endpoint minors (stdlib)."""

from math import comb


def add(*rows):
    result = [0] * max(map(len, rows))
    for row in rows:
        for i, a in enumerate(row):
            result[i] += a
    while result and not result[-1]:
        result.pop()
    return result


def mul(a, b):
    c = [0] * (len(a) + len(b))
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i + j] += u * v
    return add(c)


def shift(f, h):
    return [
        sum(f[j] * comb(j, i) * h ** (j - i) for j in range(i, len(f)))
        for i in range(len(f))
    ]


def certify(f, lo, tail=False, strict=False):
    # x=lo+1/(1+u) on a unit interval, x=lo+u on the unbounded tail.
    g = shift(f, lo)
    coeffs = g if tail else shift(g[::-1], 1)
    if any(c < 0 for c in coeffs):
        raise ArithmeticError((lo, f, coeffs))
    if strict and (not coeffs or not coeffs[0] or (lo > 0 and not g[0])):
        raise ArithmeticError(("endpoint", lo, f))


def check():
    # F_n(-x) for the square of a path.
    f = [[1], [1], [1, -1], [1, -4, 1]]
    for n in range(4, 42):
        f.append(
            add(
                f[-1],
                mul([0, -1], f[-2]),
                mul([0, -2, 1], f[-3]),
                mul([0, 0, 1], f[-4]),
            )
        )
    D = [[], [1]]
    for n in range(2, len(f)):
        D.append(add(mul(f[n - 1], f[n - 1]), mul([-1], mul(f[n], f[n - 2]))))
    # Coefficients of the exterior-square recurrence, in increasing lag.
    c = [
        [0, 1],
        [0, 2, -2],
        [0, 0, 3, -2, 1],
        [0, 0, 0, -2, 2],
        [0] * 5 + [1],
        [0] * 6 + [1],
    ]
    for n in range(8, len(D)):
        if D[n] != add(*(mul(ci, D[n - i]) for i, ci in enumerate(c, 1))):
            raise ArithmeticError(("recurrence", n))
    for n in range(2, 8):
        certify(D[n], 0, strict=True)
        certify(add(D[n], mul([0, -1], D[n - 1])), 0)

    count = 0
    for lo in range(1, 5):
        # Multiply the recurrence denominator by its degree-12 inverse truncation.
        a = [[1]]
        for k in range(1, 13):
            a.append(add(*(mul(ci, a[k - i]) for i, ci in enumerate(c[:k], 1))))
        for k in range(13, 19):
            lag = add(*(mul(c[i - 1], a[k - i]) for i in range(k - 12, 7)))
            certify(lag, lo, lo == 4, strict=(k == 18))
        for n in range(2, 20):
            certify(D[n], lo, lo == 4, strict=True)
        for left in range(3, 22):
            for right in range(3, left + 1):
                mixed = add(
                    mul(D[left], D[right]),
                    D[left + right - 1],
                    mul([0, 0, 0, 0, -1], mul(D[left - 2], D[right - 2])),
                )
                certify(mixed, lo, lo == 4)
                count += 1
    print(
        f"Verified endpoint minors, 24 recurrence signs and {count} mixed interval checks."
    )


if __name__ == "__main__":
    check()
