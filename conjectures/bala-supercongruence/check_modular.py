"""Check the full modulus using a product with powers of p canceled first."""

from math import isqrt


def residue(n, p, modulus):
    # n is a power of p, so k's entire p-part divides n.
    product = total = 1
    for k in range(1, n + 1):
        a, b = n, k
        while b % p == 0:
            a //= p
            b //= p
        w = a * pow(b, -1, modulus) % modulus
        total = (total + 3 * w**2 * product) % modulus
        product = product * (1 + w) * (1 + 3*w) % modulus
    return total


def verify(limit=50_000):
    count = 0
    for p in range(5, isqrt(limit) + 1):
        if any(p % i == 0 for i in range(2, isqrt(p) + 1)):
            continue
        r = 2
        while p**r <= limit:
            modulus = p**(3*r + 3)
            if residue(p**r, p, modulus) != residue(p**(r-1), p, modulus):
                raise ArithmeticError((p, r))
            count += 1
            r += 1
    print(f"Verified the full modulus for {count} prime powers through {limit}.")


if __name__ == "__main__":
    verify()
