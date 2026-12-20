"""Two exact computations of the integral interpolation obstruction at 5."""

from verify import eta_residue


def factorial_residue(level):
    """Evaluate the binomial sum directly by valuation and factorial unit."""
    n = 5**level
    modulus = 5**36 * n
    unit, valuation = 1, 0
    lower, upper = [(1, 0)], []
    for index in range(1, 4 * n):
        factor = index
        while factor % 5 == 0:
            valuation += 1
            factor //= 5
        unit = unit * factor % modulus
        if index <= n:
            lower.append((unit, valuation))
        if index == 3 * n - 1:
            base_unit, base_v = unit, valuation
        if index >= 3 * n - 1 and (4 * n - 1 - index) % 5 == 0:
            upper.append((unit, valuation))

    n_unit, n_v = lower[n]
    total = 0
    for k in range(n // 5 + 1):
        ku, kv = lower[k]
        du, dv = lower[n - k]
        eu, ev = lower[n - 5 * k]
        top_u, top_v = upper[-1 - k]
        power = 3 * (n_v - kv - dv) + top_v - base_v - ev
        if power < 0:
            raise ArithmeticError((level, k))
        # The unit part of n!^3/(3n-1)! is common to all terms.
        sign = -1 if k % 2 else 1
        inverse = pow((ku * du) ** 3 * eu, -1, modulus)
        total += sign * (n - 2 * k) * 5**power * top_u * inverse
    scaled = total * 5 * n_unit**3 * pow(3 * base_unit, -1, modulus) % modulus
    result, rem = divmod(scaled, n)
    if rem:
        raise ArithmeticError((level, rem))
    return result


def verify():
    row = []
    for level in range(1, 10):
        value = factorial_residue(level)
        other = eta_residue(5, level, 36)
        if value != other:
            raise ArithmeticError((level, value, other))
        print(level, value, flush=True)
        row.append(value)
    for exponent in range(8):
        row = [(b - 5**exponent * a) % 5**36 for a, b in zip(row, row[1:])]
    if row != [3 * 5**35]:
        raise ArithmeticError(row)
    print("Eighth difference is 3 times 5^35 modulo 5^36.")


if __name__ == "__main__":
    verify()
