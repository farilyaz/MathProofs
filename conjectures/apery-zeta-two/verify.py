"""Exact checks of the two moments, pole cancellations and tower estimates."""

from fractions import Fraction
from math import comb, factorial, prod


def row(n):
    t = 1
    yield t
    for k in range(1, n+1):
        t, rem = divmod(t*(n-k+1)**2*(n+k), k**3)
        if rem:
            raise ArithmeticError((n, k))
        yield t


def moments(n):
    a = b = 0
    for k, value in enumerate(row(n)):
        a += value
        b += k*value
    if b % n:
        raise ArithmeticError(('normalization', n))
    return a, b//n


def harmonic(n):
    h = [Fraction(0)]
    for k in range(1, n+1):
        h.append(h[-1]+Fraction(1,k))
    return h


def residues(p, n, i):
    # Simple-pole coefficient obtained from the derivative at the double pole.
    m = p*n
    h = harmonic(2*m)
    sums = [Fraction(0)]*p
    for k in range(m+1):
        derivative = h[m+k]-3*h[k]+2*h[m-k]
        sums[k%p] += comb(m,k)**2*comb(m+k,k)*(i + k**i*derivative)
    if sum(sums) or not any(sums):
        raise ArithmeticError(('residue', p, n, i))


def rational(n, z):
    return prod(z+i for i in range(1, n+1))/prod((z-i)**2 for i in range(n+1))


def weights(p, n):
    z = Fraction(2, 7)
    if p == 7:
        z = Fraction(2, 5)
    w = prod((1+p*z/i)/(1-p*z/i)**2 for i in range(1,p*n) if i%p)
    for t in range(p):
        if t:
            w *= (p*z+t-1-p*n)**2*(p*z+t+p*n)/(p*z+t)**3
        if w*rational(n,z) != Fraction(p*p*factorial(p*n),factorial(n))*rational(p*n,p*z+t):
            raise ArithmeticError(('rational', p, n, t))


def towers(p, m, last):
    columns = [moments(m*p**r) for r in range(last+1)]
    count = 0
    for i, values in enumerate(zip(*columns)):
        for d in range(1, last+1):
            values = [b-p**(d-1)*a for a,b in zip(values,values[1:])]
            for r, v in enumerate(values):
                exponent = r*d+d*(d-1)//2+(d+7)//8
                if v % p**exponent:
                    raise ArithmeticError(('tower', p, m, i, r, d))
                count += 1
    return count


if __name__ == '__main__':
    for p in (3,5,7,11):
        for n in range(1,9):
            weights(p,n)
            for i in (0,1):
                residues(p,n,i)
    print('32 block identities and 64 residue cancellations passed.')
    checks = sum(towers(p,m,last) for p,last in [(3,7),(5,5),(7,4),(11,3)]
                 for m in (1,2,3))
    print(f'{checks} finite differences passed across 12 towers and both moments.')
