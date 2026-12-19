"""Check the two-parameter transfer theorem from exact binomial coefficients."""

from math import comb, isqrt


def choose(n, k):
    if n < 0:
        return (-1)**k * comb(k-n-1, k)
    return comb(n, k)


def direct(n, a, b):
    return sum(choose(-a*n, k)*choose(-b*n, k) for k in range(n+1))


def check(p, r, a, b):
    n = p**r
    m = n // p
    lower = direct(m, a, b)
    upper = direct(n, a, b)
    endpoint = choose((a+1)*m, m)*choose((b+1)*m, m)
    cn = comb(2*n, n)
    cm = comb(2*m, m)
    s = a+b
    error = 2*cm*(upper-lower) - a*b*(cm-cn)*((2-s)*endpoint+s*lower)
    exponent = 5*r - int(p == 5)
    if error % p**exponent:
        raise ArithmeticError((p, r, a, b))
    return error % p**(exponent+1) != 0


if __name__ == '__main__':
    total = sharp = 0
    for p in range(5, 32):
        if any(p % i == 0 for i in range(2, isqrt(p)+1)):
            continue
        r = 1
        while p**r <= 500:
            for a, b in [(1, 3), (1, 1), (-1, -1), (-2, 3), (-3, -2),
                         (1, -1), (2, 4), (5, 7), (0, 3)]:
                sharp += check(p, r, a, b)
                total += 1
            r += 1
    print(f'Checked {total} exact instances. The modulus was sharp in {sharp}.')

    # This deliberately overlaps the first sweep at some small pairs.
    grid = sum(check(p, r, a, b)
               for p, r in [(5, 1), (5, 2), (5, 3), (7, 1), (7, 2), (11, 2)]
               for a in range(-4, 5) for b in range(-4, 5))
    print(f'Checked 486 signed-grid instances. The modulus was sharp in {grid}.')
