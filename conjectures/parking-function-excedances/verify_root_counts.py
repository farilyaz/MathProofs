"""Exact root counts and consecutive interlacing for parking excedances."""

import argparse
from math import comb, gcd


ROW_17 = (
    355687428096000, 14275291188684965, 220079797544966499, 1742926757301248149,
    7868015556095346463, 21067674348334416341, 33787202856242622669,
    32220523133498449897, 17905034013658213079, 5600870095867413683,
    933784805146283433, 76123471388456123, 2635027764733129, 30185810407651,
    69315686247, 9227447, 1,
)


def marked_rows(limit, choose):
    # A state counts marked positions and the ordered list of unmarked entries.
    table = [[1] + [0] * limit]
    for value in range(1, limit + 1):
        with_new_marks = [[0] * (limit - marked + 1) for marked in range(value)]
        for old_marked, row in enumerate(table):
            available = value - 1 - old_marked
            for extra in range(available + 1):
                marked = old_marked + extra
                ways = choose[available][extra]
                result = with_new_marks[marked]
                for unmarked, count in enumerate(row[:len(result)]):
                    if count:
                        result[unmarked] += ways * count

        table = [[0] * (limit - marked + 1) for marked in range(value)]
        for marked, row in enumerate(with_new_marks):
            for unmarked in range(value - marked, len(row)):
                table[marked][unmarked] = sum(
                    count * factor for count, factor in zip(row, choose[unmarked])
                )

        yield [
            sum((-1)**(marked - power) * choose[marked][power] * table[marked][value - marked]
                for marked in range(power, value))
            for power in range(value)
        ]


def worpitzky_rows(limit, choose):
    # q[n][m] is the coefficient of t^m in E_n(t)/(1-t)^(n+1).
    q = [[1] * limit]
    for n in range(1, limit + 1):
        row = []
        previous = 0
        for m in range(limit):
            difference = n * q[n - 1][m]
            if m:
                difference += sum(
                    (left + 1) * q[left][m] * q[n - 1 - left][m - 1]
                    for left in range(n - 1)
                )
            previous += difference
            row.append(previous)
        q.append(row)
        yield [
            sum((-1)**j * choose[n + 1][j] * row[power - j] for j in range(power + 1))
            for power in range(n)
        ]


def signed_remainder(dividend, divisor):
    """Return a positive multiple of the negative rational remainder."""
    remainder = list(dividend)
    lead = abs(divisor[-1])
    sign = 1 if divisor[-1] > 0 else -1
    while len(remainder) >= len(divisor):
        offset = len(remainder) - len(divisor)
        factor = sign * remainder[-1]
        remainder = [value * lead for value in remainder]
        for i, value in enumerate(divisor):
            remainder[i + offset] -= factor * value
        while remainder and not remainder[-1]:
            remainder.pop()
        if remainder:
            content = gcd(*remainder)
            remainder = [value // content for value in remainder]
    return [-value for value in remainder]


def signed_chain(first, second):
    yield first
    while second:
        yield second
        first, second = second, signed_remainder(first, second)


def variations(values):
    signs = [value > 0 for value in values]
    return sum(left != right for left, right in zip(signs, signs[1:]))


def nonreal_count(row):
    derivative = [degree * value for degree, value in enumerate(row) if degree]
    chain = list(signed_chain(row, derivative))
    assert len(chain[-1]) == 1, "the polynomial has a repeated root"
    at_plus_infinity = [poly[-1] for poly in chain]
    at_minus_infinity = [poly[-1] * (-1)**(len(poly) - 1) for poly in chain]
    return len(row) - 1 - variations(at_minus_infinity) + variations(at_plus_infinity)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=48)
    parser.add_argument("--coefficients", action="store_true", help="emit rows for the GMP replay")
    args = parser.parse_args()
    if args.through < 1:
        parser.error("--through must be positive")
    if not __debug__:
        raise RuntimeError("run the verifier with assertions enabled")

    choose = [[comb(n, k) for k in range(n + 1)] for n in range(args.through + 2)]
    previous = [1]
    rows = zip(marked_rows(args.through, choose), worpitzky_rows(args.through, choose), strict=True)
    for n, (row, other) in enumerate(rows, 1):
        assert row == other, n
        assert row[-1] == 1 and sum(row) == (n + 1)**(n - 1), n
        if n == 17:
            assert tuple(row) == ROW_17
        if 2 <= n <= 16:
            chain = list(signed_chain(row, previous))
            assert len(chain) == n and all(
                len(poly) == n - i and poly[-1] > 0 for i, poly in enumerate(chain)
            ), n
        if args.coefficients:
            print(n, *row, flush=True)
        else:
            print(n, nonreal_count(row), flush=True)
        previous = row


if __name__ == "__main__":
    main()
