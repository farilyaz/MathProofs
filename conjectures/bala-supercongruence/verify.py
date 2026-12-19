"""Exact finite checks for the cancellation in A397436, conjecture 1."""

from math import comb, isqrt


def parts(n, p):
    # Independent of the harmonic sum argument. Each step uses exact division.
    term = 1
    units = multiples = 0
    for k in range(1, n + 1):
        term, rem = divmod(term * (n + k - 1) * (3 * n + k - 1), k * k)
        if rem:
            raise ArithmeticError((n, k))
        if k % p:
            units += term
        else:
            multiples += term
    return units, multiples


def direct(n):
    return sum(comb(n+k-1, k) * comb(3*n+k-1, k) for k in range(n+1))


def check(p, r):
    n, m = p**r, p**(r-1)
    a, b = parts(n, p)
    b -= sum(parts(m, p))
    if (a+b) % (n**3 * p**3):
        raise ArithmeticError((p, r, 'conclusion'))
    if (p, r) == (5, 2):
        difference = direct(25) - direct(5)
        if difference != a+b:
            raise ArithmeticError('base case')
        print('a(25) - a(5) =', difference, '= 5^9 *', difference // 5**9)
        return

    mod = p**3
    # c is the linear coefficient of H_2(pj) divided by p.
    # At j=p^2 the cubic and higher terms disappear to this precision.
    c = sum(pow(i, -2, p**6) for i in range(1, p**3) if i % p) % p**6
    c, rem = divmod(c, p**3)
    if rem:
        raise ArithmeticError('nonintegral slope')
    d = h = 0
    for i in range(1, p):
        d += h * pow(i, -2, mod)
        h += pow(i, -1, mod)
    if (2*d - 3*c) % (p**2 if p >= 7 else p):
        raise ArithmeticError((p, r, 'double harmonic sum'))

    f = 1
    s = t = 0
    for j in range(1, m+1):
        s += f
        t += f * (m // (p**valuation(j, p))) * pow(j // (p**valuation(j, p)), -1, mod)
        f = f * (m+j) * (3*m+j) // (j*j)
    expected = (c*(f - 4*s - 3*t) + 4*d*s, -c*(2*s + 5*t))
    for name, actual, predicted in zip(('units', 'multiples'), (a,b), expected):
        if (actual - 3*n**3*predicted) % (n**3 * mod):
            raise ArithmeticError((p, r, name))


def valuation(j, p):
    v = 0
    while j % p == 0:
        j //= p
        v += 1
    return v


if __name__ == '__main__':
    count = 0
    for p in range(5, 72):
        if any(p % i == 0 for i in range(2, isqrt(p)+1)):
            continue
        r = 2
        while p**r <= 5500:
            check(p, r)
            r += 1
            count += 1
    print('Verified', count, 'prime powers through 5500, including the exceptional base case.')
