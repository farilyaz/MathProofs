"""Symbolic checks of the eta reductions. Requires SymPy."""

from sympy import Matrix, S, cancel, prod, symbols
from verify import bezout, parts

y, k, x, m = symbols("y k x m")
A, B, left, right = parts(y, k)
N = A * prod(left)
D = (B * prod(right)).subs(k, k - 1)
delta = (3 * y + 1) * (3 * y + 2)


def require_zero(expr):
    if cancel(expr) != 0:
        raise ArithmeticError(expr)


def odd(poly):
    f = cancel(poly.subs(k, x + y / 2))
    return cancel((f - f.subs(x, -x)) / 2).expand()


def reduce(poly):
    q = odd(poly)
    for i in [2, 0]:
        diff = odd(D * (k - (1 + y) / 2) ** i - N * (k + (1 - y) / 2) ** i)
        require_zero(diff.coeff(x, 7 + i) + 4 + i)
        q = cancel(q + q.coeff(x, 7 + i) * diff / (4 + i)).expand()
    require_zero(q - sum(q.coeff(x, i) * x**i for i in [1, 3, 5]))
    return Matrix([cancel(q.coeff(x, i) / y ** (4 - min(i, 4))) for i in [1, 3, 5]])


def split(j, f):
    u, v = bezout(y, k, j)
    require_zero(prod(right[:j]) * u + prod(left[j:]) * v - 1)
    return reduce(
        A * prod(left[:j]) * u * f + (B * prod(right[j:]) * v * f).subs(k, k - 1)
    )


def check():
    require_zero(D - N.subs(k, y - k))
    pairs = [(split(j, S.One), split(j, k - y / 2)) for j in range(5)]
    for (c, _), numerator in zip(pairs, (0, -25, 0, 25, 0)):
        require_zero(2 * c[2].subs(y, 0) - numerator)
    for h in range(1, 5):
        p = 5 * m + h
        eps = 1 if h in [1, 4] else -1
        result = Matrix([0, 0, p])
        for j, (c, e) in enumerate(pairs):
            lo = j * m + j * h // 5 + 1
            hi = (j + 1) * m + ((j + 1) * h - 1) // 5
            result += (hi - lo + 1) * ((lo + hi) * c / 2 + p * e)
        result = result.applyfunc(cancel)
        origin = Matrix([S(eps - 1) / 50, 6 * S(1 - eps) / 25, eps])
        for v in result.subs(y, 0) - origin:
            require_zero(v)
        expected = (
            Matrix([-9 * y * (4 * y + 3) / 200, y * (50 * y + 33) / 25, 2])
            if eps == 1
            else Matrix(
                [-(36 * y**2 + 45 * y + 16) / 200, (58 * y**2 + 75 * y + 24) / 25, -2]
            )
        )
        for v in delta * result.subs(m, -S(h) / 5) - expected:
            require_zero(v)
        print(f"p = 5m + {h}: origin and residue matrix verified.")


if __name__ == "__main__":
    check()
