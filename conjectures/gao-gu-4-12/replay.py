"""Recompute the three integers in the Gao–Gu Conjecture 4.12 witness."""

from functools import cache
from itertools import combinations
from math import comb


def weighted_catalan(k, n):
    row = [1] + [0] * (n + 1)
    for step in range(1, 2 * n + 1):
        next_row = [0] * (n + 2)
        for height in range(step % 2, min(step, 2 * n - step) + 1, 2):
            next_row[height] = row[height + 1]
            if height:
                next_row[height] += row[height - 1] * (2 * height - 1) ** (2 * k)
        row = next_row
    return row[0]


@cache
def by_first_return(k, n, height=0):
    if n == 0:
        return 1
    return (2 * height + 1) ** (2 * k) * sum(
        by_first_return(k, inside, height + 1) * by_first_return(k, n - 1 - inside, height)
        for inside in range(n)
    )


def valuation_2(n):
    if n == 0:
        raise ValueError("This certificate requires finite valuations.")
    return (n & -n).bit_length() - 1


def search():
    for k in (1, 2):
        adjusted = {}
        for n in range(2, 20):
            difference = weighted_catalan(k, n) - comb(2 * n, n) // (n + 1)
            adjusted[n] = valuation_2(difference) - n.bit_count()
            if n == 2:
                continue
            # The terms at 2 and 3 determine c because their parities differ.
            c = min(adjusted[2], adjusted[3])
            if c < 0 or min(adjusted.values()) < c:
                return k, (2, 3, n)
            for left, right in combinations(adjusted, 2):
                left_depth, right_depth = adjusted[left] - c, adjusted[right] - c
                left_residue = left + (1 << left_depth)
                right_residue = right + (1 << right_depth)
                modulus = 1 << (min(left_depth, right_depth) + 1)
                if (left_residue - right_residue) % modulus:
                    return k, tuple(sorted({2, 3, left, right}))
    raise ArithmeticError("No contradiction found in the demonstration search")


def main():
    k, witness = search()
    if (k, witness) != (2, (2, 3, 19)):
        raise ArithmeticError(f'Unexpected first witness: {(k, witness)}')
    print(f'Search found k={k}, n={witness}')
    expected = {
        2: 80,
        3: 57344,
        19: 262020221225210556799916770024587452855383082581687788664501643846958138224055457924163584,
    }
    adjusted = {}
    print("n  L-C  valuation  digit_sum  adjusted")
    for n, announced in expected.items():
        weighted = weighted_catalan(k, n)
        if weighted != by_first_return(k, n):
            raise ArithmeticError(f"Weighted counts disagree at n={n}")
        difference = weighted - comb(2 * n, n) // (n + 1)
        if difference != announced:
            raise ArithmeticError(f"Announced integer disagrees at n={n}")
        valuation = valuation_2(difference)
        digits = n.bit_count()
        adjusted[n] = valuation - digits
        print(n, difference, valuation, digits, adjusted[n])

    # Exactly one of 2 and 3 differs from alpha by a 2-adic unit.
    c = min(adjusted[2], adjusted[3])
    r3 = adjusted[3] - c
    r19 = adjusted[19] - c
    modulus = 1 << min(r3, r19)
    if (3 - 19) % modulus == 0:
        raise ArithmeticError("The necessary residue classes agree")
    print(f"Forced c={c}; alpha would be both {3 % modulus} and {19 % modulus} mod {modulus}.")


if __name__ == "__main__":
    main()
