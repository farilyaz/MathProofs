"""Verify the two-row reduction and the inverse modulo p with SymPy."""

from sympy import Matrix, cancel, prod, symbols
from verify import parts, bezout

y, k, x = symbols("y k x")
a, b, left, right = parts(y, k)
n = a * prod(left)
d = (b * prod(right)).subs(k, k - 1)


def zero(value):
    if cancel(value) != 0:
        raise ArithmeticError(value)


def odd(value):
    q = cancel(value.subs(k, x + y / 2))
    return cancel((q - q.subs(x, -x)) / 2).expand()


def check():
    zero(d - n.subs(k, y - k))
    diff = odd(d - n)
    zero(diff.coeff(x, 5) + 3)
    rows = []
    for j in range(4):
        u, v = bezout(y, k, j)
        zero(prod(right[:j]) * u + prod(left[j:]) * v - 1)
        f = odd(a * prod(left[:j]) * u + (b * prod(right[j:]) * v).subs(k, k - 1))
        q = cancel(f + f.coeff(x, 5) * diff / 3).expand()
        row = Matrix([[q.coeff(x, 1) / y**2, q.coeff(x, 3)]])
        zero(q - row[0] * x * y**2 - row[1] * x**3)
        rows.append(row)
    for i in range(2):
        for e in rows[i] - rows[3 - i]:
            zero(e)
    change = Matrix([[-3, 0], [-3, -36]])
    prime = symbols("p")
    for sign in (-1, 1):
        middle = (prime - sign) / 3
        bottom = Matrix([[0, 1]]) + (prime - 1 - middle) * rows[0] + middle * rows[1]
        matrix = change * Matrix([[1, 0], list(bottom)]) * change.inv()
        for entry in matrix.applyfunc(cancel).subs(y, 0) - Matrix.diag(1, sign):
            zero(entry)
        target = Matrix([[1, 0], [-8 * y / 3, sign * (4 * y + 1)]])
        for entry in matrix.subs(prime, 0) * target - Matrix.eye(2):
            zero(entry)
        print(f"Sign {sign}: origin and inverse reduction verified.")


if __name__ == "__main__":
    check()
