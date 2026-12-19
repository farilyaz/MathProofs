"""Check the auxiliary column, its binomial reconstruction and level differences."""

from fractions import Fraction
from math import prod

from check_family import choose
from check_levels import bonus, floor_log, level


def column(values, h, sign, p, r):
    n = p**r
    d = len(values)
    epsilon = sign * (-1)**d
    t = prod(-a for a in values)
    moments = [Fraction(0) for _ in values]
    for j in range(1, h*n+1):
        f = prod(choose(j-1-a*n, j-1) for a in values)
        term = t * epsilon**j * f
        for i in range(d):
            term *= Fraction(n, j)
            moments[i] += term
    if 1 + moments[-1] != level(values, h, n, sign):
        raise ArithmeticError(('reconstruction', values, h, sign, p, r))
    endpoint = epsilon**(h*n)*prod(choose((h-a)*n, h*n) for a in values)
    return [Fraction(endpoint), *moments]


def check(values, h, sign, p, last):
    columns = [column(values, h, sign, p, r) for r in range(last+1)]
    total = 0
    for row in zip(*columns):
        if any(x.denominator % p == 0 for x in row):
            raise ArithmeticError(('integrality', values, h, sign, p))
        for order in range(1, last+1):
            row = [b-p**(order-1)*a for a, b in zip(row, row[1:])]
            loss = floor_log(2*order, p) if sign*(-1)**len(values) == 1 else 0
            for r, term in enumerate(row):
                power = order*(r-loss)
                if sign*(-1)**len(values) == -1:
                    power += bonus(order, p)
                if power > 0:
                    if term.numerator % p**power:
                        raise ArithmeticError((values, h, sign, p, r, order))
                    total += 1
    return total


if __name__ == '__main__':
    count = sum(check(v, h, s, p, end)
                for p, end in [(3, 4), (5, 3), (7, 3)]
                for h in [1, p+1]
                for s in [1, -1]
                for v in [(-2,), (-1,-3), (1,1,1), (-3,-2,-1), (0,1),
                          (2,-1,-1,2), (-1,-2,-1,-2,-1)])
    print(f'Checked {count} positive-exponent auxiliary congruences.')
