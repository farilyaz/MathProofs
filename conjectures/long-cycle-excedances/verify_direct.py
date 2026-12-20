"""Cross-check the long-cycle recurrence by direct enumeration through size 8.

For every eligible pair (n, k) with 3 <= k <= n <= 8, this script

* enumerates all permutations of [n], keeps those whose shortest cycle
  has length at least k, and counts them by excedance number, and
* recomputes the same excedance coefficients from the insertion
  recurrence used in REPORT.md and verify.py,

and compares every coefficient.

The rows with n = 2k are reported as transitions: they are the first
size at which a permutation made of two cycles of length k is allowed,
so the single-cycle-only range k <= n < 2k ends there.

Run from the repository root with only the standard library:

    python3 conjectures/long-cycle-excedances/verify_direct.py
"""

import argparse
from itertools import permutations
from math import comb, factorial


def cycle_lengths(p):
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        size = 0
        while i not in seen:
            seen.add(i)
            size += 1
            i = p[i]
        yield size


def enumerated_rows(n):
    """Counts by (k, excedance) from all permutations of [n]."""
    counts = {k: [0] * n for k in range(3, n + 1)}
    for p in permutations(range(n)):
        shortest = min(cycle_lengths(p))
        exc = sum(j > i for i, j in enumerate(p))
        for k in range(3, shortest + 1):
            counts[k][exc] += 1
    return counts


def insert(row, size):
    result = [0] * (len(row) + 1)
    for exc, count in enumerate(row):
        result[exc] += exc * count
        result[exc + 1] += (size - exc) * count
    return result


def add_product(result, left, right, weight):
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                if right[j]:
                    result[i + j] += weight * a * b


def cycle_rows(limit):
    # Coefficient row of a single cycle of each length, by insertion.
    rows = [[], [1], [0, 1]]
    for size in range(3, limit + 1):
        rows.append(insert(rows[-1], size - 1))
    return rows


def recurrence_rows(limit, cutoff, cycles):
    """Rows E_{n,cutoff} for n = 0..limit from the insertion recurrence."""
    rows = [[1]] + [[0] * n for n in range(1, cutoff)]
    for n in range(cutoff, limit + 1):
        row = insert(rows[-1], n - 1)
        # The largest label starts a new cycle of length exactly cutoff.
        # rows[n - cutoff] is zero below cutoff, so this term is inactive
        # in the single-cycle range and first contributes for n >= 2k when
        # n - cutoff = k itself.
        add_product(row, cycles[cutoff], rows[n - cutoff],
                    comb(n - 1, cutoff - 1))
        rows.append(row)
    return rows


def regime(n, k):
    if n == k:
        return 'single cycle (n=k)'
    if n < 2 * k:
        return 'single-cycle range (k<n<2k)'
    if n == 2 * k:
        return 'transition (n=2k)'
    return 'multiple cycles (n>2k)'


def expected_total(n, k):
    """Independent total from the cycle structure alone."""
    # Exactly the (n-1)! single cycles when n < 2k.
    single = factorial(n - 1)
    if n < 2 * k:
        return single
    # At n = 2k the only other possibility is two cycles of length k:
    # choose the k labels of one cycle up to swapping the cycles.
    if n == 2 * k:
        two_cycles = comb(n, k) // 2 * factorial(k - 1) ** 2
        return single + two_cycles
    return None


def check(nmax=8):
    if not 3 <= nmax <= 8:
        raise ValueError('nmax must satisfy 3 <= nmax <= 8')
    cycles = cycle_rows(nmax)
    recurrence = {k: recurrence_rows(nmax, k, cycles)
                  for k in range(3, nmax + 1)}
    cases = []
    for n in range(3, nmax + 1):
        for k, row in enumerated_rows(n).items():
            expected = recurrence[k][n]
            if row != expected:
                raise ArithmeticError(
                    f'Enumeration disagrees with recurrence at (n,k)=({n},{k}): '
                    f'{row} != {expected}')
            total = expected_total(n, k)
            if total is not None and sum(row) != total:
                raise ArithmeticError(
                    f'Unexpected total at (n,k)=({n},{k}): '
                    f'{sum(row)} != {total}')
            cases.append((n, k, row))
    return cases


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--nmax', type=int, default=8,
                        help='largest size to enumerate (default 8, at most 8)')
    args = parser.parse_args()
    if not 3 <= args.nmax <= 8:
        parser.error('--nmax must satisfy 3 <= --nmax <= 8')
    cases = check(args.nmax)
    for n, k, row in cases:
        print(f'n={n} k={k} {regime(n, k)} E={row} total={sum(row)}')
    transitions = [(n, k) for n, k, _row in cases if n == 2 * k]
    print(f'Checked {len(cases)} (n,k) rows through n={args.nmax}: '
          'enumeration agrees with the recurrence for every coefficient.')
    if transitions:
        formatted = ', '.join(f'(n,k)=({n},{k})' for n, k in transitions)
        print(f'Transitions at n=2k covered: {formatted}.')


if __name__ == '__main__':
    main()
