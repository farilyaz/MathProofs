"""Check the squarefree witnesses for the first six exact values."""

from itertools import pairwise
from math import gcd, isqrt, prod


WITNESSES = (
    ((2,), 1),
    ((2, 3), 2),
    ((2, 3, 5), 4),
    ((2, 3, 5, 7), 7),
    ((2, 5, 7, 11, 19), 13),
    ((3, 5, 13, 19, 29, 41), 22),
)


def verify():
    if not __debug__:
        raise RuntimeError("run the certificate with assertions enabled")
    for primes, expected in WITNESSES:
        assert tuple(sorted(set(primes))) == primes
        assert all(p >= 2 and all(p % d for d in range(2, isqrt(p) + 1)) for p in primes)
        divisors = [1]
        for prime in primes:
            divisors += [prime * divisor for divisor in divisors]
        divisors.sort()
        assert len(set(divisors)) == 1 << len(primes)
        actual = sum(gcd(a, b) == 1 for a, b in pairwise(divisors))
        assert actual == expected
        print(f"{len(primes)} primes, N = {prod(primes):,}, {actual} coprime adjacencies")


if __name__ == "__main__":
    verify()
