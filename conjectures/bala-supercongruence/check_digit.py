"""Test the next digit against exact binomial sums and the modular product."""

from math import isqrt

from check_modular import residue
from verify import direct


def digit(p, r):
    if (p, r) == (5, 2):
        return 1
    value = sum(pow(i, -2, p*p) for i in range(1, p))
    slope, rem = divmod(value, p)
    if rem:
        raise ArithmeticError((p, 'inverse squares'))
    return 168 * slope**2 % p


def verify(limit=200_000):
    count = 0
    for p in range(5, isqrt(limit) + 1):
        if any(p % i == 0 for i in range(2, isqrt(p) + 1)):
            continue
        r = 2
        while p**r <= limit:
            n = p**r
            modulus = p**(3*r + 4)
            expected = digit(p, r) * (modulus // p)
            actual = (residue(n, p, modulus) - residue(n//p, p, modulus)) % modulus
            if actual != expected:
                raise ArithmeticError((p, r, expected, actual))
            if n <= 500 and (direct(n) - direct(n//p)) % modulus != expected:
                raise ArithmeticError(('binomial check', p, r))
            count += 1
            r += 1
    print(f'Checked the predicted digit for {count} prime powers through {limit}.')


if __name__ == '__main__':
    verify()
