"""Cross-check the proof against linear extensions without using clique weights."""

from functools import cache
from itertools import product
from unittest import TestCase, main

from semiorder_search import MIXTURES, extension_row, mix, real_root_count
from verify_width_three import add, mul


@cache
def row(reach):
    return extension_row(reach)


def truncate(reach, left, right):
    end = len(reach) - right
    return tuple(min(j, end - 1) - left for j in reach[left:end])


def minor(a, b, weight):
    def w(i, j):
        return mix(row(truncate(a, i, j)), row(truncate(b, i, j)), weight)

    return add(mul(w(1, 0), w(0, 1)), mul([-1], mul(w(0, 0), w(1, 1))))


def square(n):
    return tuple(min(i + 2, n - 1) for i in range(n))


class WidthThree(TestCase):
    def test_mixtures(self):
        for n in range(2, 11):
            for bits in product((0, 1), repeat=n - 2):
                b = tuple(i + 1 + bit for i, bit in enumerate(bits)) + (n - 1, n - 1)
                for i in range(n - 1):
                    if i and b[i - 1] == b[i]:
                        continue
                    a = b[:i] + (b[i] - 1,) + b[i + 1 :]
                    for weight in MIXTURES:
                        w = mix(row(a), row(b), weight)
                        self.assertEqual(real_root_count(w), len(w) - 1, (a, b, weight))

    def test_chord_identity(self):
        # Use t, so the correction x^4 is also t^4. Clear denominators.
        d = [[], [1]] + [minor(square(n), square(n), 1) for n in range(2, 16)]
        for n in range(3, 16):
            b = square(n)
            for i in range(n - 2):
                a = b[:i] + (b[i] - 1,) + b[i + 1 :]
                left, right = i + 2, n - i - 1
                e = (
                    []
                    if min(left, right) == 2
                    else [0] * 4 + mul(d[left - 2], d[right - 2])
                )
                for weight in MIXTURES:
                    p, q = weight.numerator, weight.denominator
                    expected = add(
                        mul([q * (q - p)], mul(d[left], d[right])),
                        mul([p * q], d[n]),
                        mul([-p * (q - p)], e),
                    )
                    self.assertEqual(minor(a, b, weight), expected, (n, i, weight))


if __name__ == "__main__":
    main()
