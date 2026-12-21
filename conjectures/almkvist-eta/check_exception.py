"""Exact finite checks for the exceptional prime argument."""

from fractions import Fraction as F
from math import factorial, prod
from verify import vec


def rising(a, j):
    return prod(range(a, a + j))


def moments(u):
    a = -5 * u
    weights = [
        F(
            (a + 2 * k) * rising(a, k) ** 3 * rising(-u, k),
            a * factorial(k) ** 3 * rising(1 + a + u, k),
        )
        for k in range(u + 1)
    ]
    norm = F(rising(1 + a, u) * rising(1 - a, u), factorial(u) ** 2)
    nodes = [F((5 * u - 2 * i) ** 2, 4) for i in range(u + 1)]
    # Product in the raw integer variable, independent of the centered formula.
    values = [
        F(
            prod(5 * (4 * u - k) - i for i in range(1, 15 * u) if i % 5),
            prod(i for i in range(1, 15 * u) if i % 5),
        )
        for k in range(u + 1)
    ]
    total = 0
    for j in range(u + 1):
        target = F(rising(a, j) ** 2 * rising(-u, j), rising(-6 * u, j))
        actual = sum(
            w * rising(-k, j) * rising(a + k, j) for k, w in enumerate(weights)
        )
        if actual != norm * target:
            raise ArithmeticError(("moment", u, j, actual, norm * target))
        total += values[0] * target
        values = [
            (b - c) / (nodes[i] - nodes[i + j + 1])
            for i, (c, b) in enumerate(zip(values, values[1:]))
        ]
    prefactor = F((-1) ** u * factorial(6 * u), factorial(u) ** 3 * factorial(3 * u))
    if prefactor * total != -F(5, 3) * vec(5 * u)[0]:
        raise ArithmeticError(
            ("transform", u, prefactor * total, -F(5, 3) * vec(5 * u)[0])
        )
    return u + 1


def valuation(n):
    if not n:
        raise ArithmeticError("unexpected zero")
    exponent = 0
    while n % 5 == 0:
        exponent += 1
        n //= 5
    return exponent


def exceptional_node(t):
    """Finite unit products at an integer length close to 5^t/2."""
    q = 5**t
    j = q + 1
    modulus = 5 ** (t + 2)
    length = (q + modulus) // 2
    inv2 = pow(2, -1, modulus)
    # Each symmetric pair of roots gives 1-X^2/a^2.
    coeff = [1] + [0] * (j + 3)
    for index in range(length):
        for b in (1, 2):
            a = (5 * (index - (length - 1) * inv2) + b - 5 * inv2) % modulus
            mult = pow(a, -2, modulus)
            for i in range(j + 3, 0, -1):
                coeff[i] = (coeff[i] - mult * coeff[i - 1]) % modulus
    if coeff[j] % q or coeff[j] % (5 * q) == 0:
        raise ArithmeticError(("central coefficient", t, coeff[j]))
    if any(coeff[j + index] % q for index in range(1, 4)):
        raise ArithmeticError(("tail", t))
    # Divide the first Newton coefficient by (-1)^j 5^(2j).
    # Corrections with degree j+index carry 5^(2l).
    h = [1] + [0] * max(3, t + 2)
    u = q * pow(6, -1, modulus)
    for i in range(j + 1):
        node = ((5 * u * inv2 - i) ** 2) % modulus
        for index in range(1, len(h)):
            h[index] = (h[index] + node * h[index - 1]) % modulus
    scaled = (
        sum(c * 5 ** (2 * index) * h[index] for index, c in enumerate(coeff[j:]))
        % modulus
    )
    if (scaled - coeff[j]) % (5 * q):
        raise ArithmeticError(("Newton correction", t))
    root = F(q, 6)
    numerator = prod((i - 5 * root) ** 2 * (i - root) for i in range(j))
    derivative = -6 * (-1) ** q * factorial(q)
    leading = (-1) ** j * 5 ** (2 * j) * scaled * numerator / derivative
    observed = valuation(leading.numerator) - valuation(leading.denominator)
    expected = 2 * q + 5 + 4 * t + 2 * valuation(factorial(q))
    if observed != expected:
        raise ArithmeticError(("leading valuation", t, observed, expected))
    return coeff[j] // q % 5


if __name__ == "__main__":
    print(sum(moments(u) for u in range(1, 26)), "moments checked")
    print("Normalized leading residues:", [exceptional_node(t) for t in range(4)])
