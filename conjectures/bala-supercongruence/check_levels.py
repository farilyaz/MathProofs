"""Exact finite-difference checks for the all-orders interpolation theorem."""

from math import prod

from check_family import choose


def bonus(order, p):
    return (order*(p-2) + 2*(p-1) - 1) // (2*(p-1))


def floor_log(n, p):
    result = 0
    while n >= p:
        n //= p
        result += 1
    return result


def level(values, cutoff, n, sign):
    terms = [1]*len(values)
    total = 1
    for k in range(1, cutoff*n+1):
        for i, a in enumerate(values):
            terms[i], rem = divmod(terms[i]*(a*n+1-k), k)
            if rem:
                raise ArithmeticError((a, n, k))
        total += sign**k * prod(terms)
    if cutoff*n <= 80:
        direct = sum(sign**k * prod(choose(a*n, k) for a in values)
                     for k in range(cutoff*n+1))
        if total != direct:
            raise ArithmeticError('direct check')
    return total


def test(p, values, cutoff, sign, last):
    row = [level(values, cutoff, p**r, sign) for r in range(last+1)]
    odd_case = sign*(-1)**len(values) == -1
    count = 0
    for order in range(1, last+1):
        row = [y-p**(order-1)*x for x, y in zip(row, row[1:])]
        loss = 0 if odd_case else floor_log(2*order, p)
        for start, residual in enumerate(row):
            exponent = order*(start-loss) + (bonus(order, p) if odd_case else 0)
            if exponent <= 0:
                continue
            if residual % p**exponent:
                raise ArithmeticError((p, values, cutoff, sign, order, start))
            count += 1
    return count


if __name__ == '__main__':
    cases = 0
    checks = 0
    for p, last in [(3, 7), (5, 5), (7, 4), (11, 3)]:
        for values in [(-1,), (-1, -3), (1, 1, 1), (-1, -2, -3),
                       (-1, 1, 2), (2, 2, 2, 2), (-1, -2, -3, -2, -1)]:
            for sign in (1, -1):
                for h, end in [(1, last), (p+1, max(2, last-2))]:
                    checks += test(p, values, h, sign, end)
                    cases += 1
    print(f'{checks} positive-exponent checks across {cases} parameter choices.')
