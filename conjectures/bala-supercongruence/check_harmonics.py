"""Replay the weight-five reductions in Section 3 of NEXT_DIGIT.md."""

from math import isqrt


def harmonic(indices, p):
    # Descending updates keep the indices strictly increasing.
    modulus = p**4
    sums = [1] + [0]*len(indices)
    for i in range(1, p):
        for j in reversed(range(len(indices))):
            term = sums[j] * pow(i, -int(indices[j]), modulus)
            sums[j+1] = (sums[j+1] + term) % modulus
    return sums[-1]


def verify(p):
    def h(indices):
        return harmonic(indices, p)

    u, l4 = h('14'), h('4')
    checks = {
        '23': (h('23') + 2*u, 1),
        '113': (2*h('113') - u, 1),
        '122': (2*h('122') + 3*u, 1),
        '1112': (h('1112') - u, 1),
        '13': (2*h('13') + l4 + p*u, 2),
        '14': (4*p*u - 5*l4, 2),
        '112': (8*h('112') - 8*p*u - l4, 2),
        '12': (8*p*h('12') - 12*h('2') + p*p*l4, 4),
    }
    for name, (difference, exponent) in checks.items():
        if difference % p**exponent:
            raise ArithmeticError((name, p, exponent))


if __name__ == '__main__':
    for prime in range(7, 500):
        if all(prime % i for i in range(2, isqrt(prime)+1)):
            verify(prime)
    print('Eight harmonic congruences verified for each prime from 7 through 499.')
