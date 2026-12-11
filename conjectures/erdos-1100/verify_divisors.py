"""Check the squarefree witnesses for the exact values and lower bounds."""

from itertools import pairwise
from math import gcd, isqrt, prod


WITNESSES = (
    ((2,), 1),
    ((2, 3), 2),
    ((2, 3, 5), 4),
    ((2, 3, 5, 7), 7),
    ((2, 5, 7, 11, 19), 13),
    ((3, 5, 13, 19, 29, 41), 22),
    ((5, 11, 19, 127, 409, 863, 1259), 38),
    ((7, 53, 97, 271, 811, 1291, 2579, 53639), 61),
    ((7, 47, 127, 541, 1103, 1571, 1949, 2179, 5230403), 97),
    ((97, 967, 9631, 299017, 2200661, 3646231, 5225401, 14278247, 18314719,
      24367229, 40831657, 91422283), 405),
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
