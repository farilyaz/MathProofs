"""Exact integer checks for the two density windows of OEIS A401154."""

from math import isqrt


def split(n):
    """Write n = 1 + k(k+1)/2 + r with 0 <= r <= k."""
    k = (isqrt(8 * n - 7) - 1) // 2
    return k, n - 1 - k * (k + 1) // 2


class Counts:
    def __init__(self, limit):
        size = split(split(limit)[0])[0] + 2
        word = bytearray([0])
        k = 1
        while len(word) < size:
            word.extend(word[:k])
            word[-1] ^= 1
            k += 1
        self.ones = [0]
        self.sums = [0]
        self.full = [0]
        for k, bit in enumerate(word[:size]):
            # All prefix lengths from 1+T(k) to T(k+1), inclusive.
            self.full.append(self.full[-1] + (k + 1) * self.base(k) + self.sums[k])
            self.ones.append(self.ones[-1] + bit)
            self.sums.append(self.sums[-1] + self.ones[-1])

    def base(self, k):
        return self.sums[k] + k - 2 * self.ones[k]

    def prefix_sum(self, n):
        if n < len(self.sums):
            return self.sums[n]
        k, r = split(n)
        return self.full[k] + (r + 1) * self.base(k) + self.sums[r]

    def count(self, n):
        if n < len(self.ones):
            return self.ones[n]
        k, r = split(n)
        return self.prefix_sum(k) + k - 2 * self.count(k) + self.count(r)


def verify():
    windows = [
        (5 * 10**11, 2 * 10**15, 3943, False),
        (2 * 10**17, 8 * 10**20, 4079, True),
    ]
    counts = Counts(windows[-1][1])
    # Cross-check the accelerated recurrence beyond the stored prefix.
    word = bytearray([0])
    for k in range(1, 2001):
        word.extend(word[:k])
        word[-1] ^= 1
    total = 0
    for n, bit in enumerate(word, 1):
        total += bit
        if n % 257 == 0 and counts.count(n) != total:
            raise ArithmeticError(("prefix", n))
    for lower, upper, threshold, high in windows:
        x = lower
        cx = counts.count(x)
        intervals = 0
        while x < upper:
            y = min(upper, x + x // 4000)
            cy = counts.count(y)
            ok = 10000 * cx > threshold * y if high else 10000 * cy < threshold * x
            if not ok:
                raise ArithmeticError((x, y, cx, cy))
            x, cx = y, cy
            intervals += 1
        print(f"[{lower}, {upper}] certified with {intervals} intervals")


if __name__ == "__main__":
    verify()
