"""Direct integer checks for signed products with independent cutoffs."""

from itertools import combinations_with_replacement
from math import comb, prod

from check_family import choose


def prefix(values, n, bound):
    sums = [0]
    for k in range(bound*n+1):
        sums.append(sums[-1]+prod(choose(v*n, k) for v in values))
    return sums


def check(p, r, values, cutoffs):
    n, m = p**r, p**(r-1)
    upper = prefix(values, n, max(cutoffs))
    lower = prefix(values, m, max(cutoffs))
    for h in cutoffs:
        u = lower[h*m+1]
        difference = upper[h*n+1] - u
        if difference % n**3:
            raise ArithmeticError(('product', p, r, values, h))
        if len(values) == 2:
            a, b = (-v for v in values)
            endpoint = choose((a+h)*m, h*m)*choose((b+h)*m, h*m)
            cm, cn = comb(2*m, m), comb(2*n, n)
            rhs = a*b*(cm-cn)*((2*h-a-b)*endpoint+(a+b)*u)
            if (2*cm*difference-rhs) % p**(5*r-int(p == 5)):
                raise ArithmeticError(('transfer', p, r, values, h))


if __name__ == '__main__':
    if prefix((1,), 5, 1)[-1]-prefix((1,), 1, 1)[-1] != 30:
        raise ArithmeticError('one-factor control')
    total = pairs = 0
    for p, r in [(5, 1), (5, 2), (7, 1), (7, 2), (11, 1)]:
        cutoffs = [1, 2, p-1, p, p+1]
        for length in (2, 3, 4):
            for values in combinations_with_replacement([-3, -1, 0, 1, 2], length):
                check(p, r, values, cutoffs)
                total += len(cutoffs)
                if length == 2:
                    pairs += len(cutoffs)
    for p, r in [(5, 2), (5, 3), (7, 2)]:
        for values in [(-1, -3), (-2, -5), (-1, -1, -2, -3, -5)]:
            check(p, r, values, [p*p, p*p+1])
            total += 2
            if len(values) == 2:
                pairs += 2
    print(f'{total} product checks including {pairs} stronger two-factor comparisons.')
