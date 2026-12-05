"""Exact search for equal LCMs in disjoint intervals of the same length."""

import argparse
from bisect import bisect_left
import json
from functools import cache
from itertools import product
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path


def primes_through(limit):
    primes = []
    for n in range(2, limit + 1):
        if all(n % p for p in primes if p <= isqrt(n)):
            primes.append(n)
    return primes


@cache
def quotient_tables(k):
    """For each prime, tabulate its contribution to product/LCM by start residue."""
    tables = []
    for p in primes_through(k - 1):
        powers = []
        power = p
        while power < k:
            powers.append(power)
            power *= p
        period = powers[-1]
        table = tuple(p ** sum(max(0, (a + k - 1) // q - (a - 1) // q - 1) for q in powers)
                      for a in range(period))
        tables.append(table)
    return tuple(tables)


def quotient(a, tables):
    return prod(table[a % len(table)] for table in tables)


def quotient_values(tables):
    prime_values = [sorted(set(table)) for table in tables]
    return sorted(prod(values) for values in product(*prime_values))


def interval_product(a, k):
    return prod(range(a, a + k))


def floor_root(value, k):
    x = 1 << ((value.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * x + value // x**(k - 1)) // k
        if y >= x:
            return x
        x = y


def inverse_product(target, k, first_start):
    """Return the positive integer b with product(b,...,b+k-1)=target, if it exists."""
    root = floor_root(target, k)
    left, right = max(first_start, root - k + 1), root
    while left <= right:
        middle = (left + right) // 2
        value = interval_product(middle, k)
        if value == target:
            return middle
        if value < target:
            left = middle + 1
        else:
            right = middle - 1
    return None


def certify(a, b, k):
    if a < 1 or k < 1 or b < a + k:
        raise ValueError('intervals must be positive, disjoint and listed in increasing order')
    left = lcm(*range(a, a + k))
    right = lcm(*range(b, b + k))
    if left != right:
        raise ValueError('the independently computed LCMs differ')
    return {'a': a, 'b': b, 'k': k, 'lcm': left, 'erdos_n': a - 1, 'erdos_m': b - 1}


def collisions(k, first_a, last_a):
    tables = quotient_tables(k)
    possible = quotient_values(tables)
    residues = [(p, {interval_product(a, k) % p for a in range(p)})
                for p in primes_through(47) if p > k]
    divisor = factorial(k)

    @cache
    def divisible_quotients(required):
        return [g for g in possible if g % required == 0]

    for a in range(first_a, last_a + 1):
        product_a = interval_product(a, k)
        g = quotient(a, tables)
        common = product_a // g
        lower = interval_product(a + k, k)
        # k! must divide common * other, and that product must be large enough
        # for a disjoint later interval.
        required = divisor // gcd(divisor, common)
        candidates = divisible_quotients(required)
        minimum = (lower + common - 1) // common
        for i in range(bisect_left(candidates, minimum), len(candidates)):
            other = candidates[i]
            target = common * other
            if any(target % p not in allowed for p, allowed in residues):
                continue
            b = inverse_product(target, k, a + k)
            if b is not None and quotient(b, tables) == other:
                yield certify(a, b, k)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--first-length', type=int, default=5)
    parser.add_argument('--last-length', type=int, default=24)
    parser.add_argument('--first-start', type=int, default=1)
    parser.add_argument('--last-start', type=int, default=10_000)
    parser.add_argument('--witness', type=Path, default=Path('counterexample.json'))
    parser.add_argument('--replay', type=Path, help='independently verify a previously saved witness')
    args = parser.parse_args()
    if args.replay:
        data = json.loads(args.replay.read_text())
        if certify(data['a'], data['b'], data['k']) != data:
            raise ValueError('saved certificate metadata disagrees with the replay')
        print('Counterexample independently verified.')
        return
    if not (1 <= args.first_length <= args.last_length and 1 <= args.first_start <= args.last_start):
        parser.error('length and start ranges must be increasing and positive')
    for k in range(args.first_length, args.last_length + 1):
        witness = next(collisions(k, args.first_start, args.last_start), None)
        if witness:
            with args.witness.open('x') as stream:
                stream.write(json.dumps(witness, indent=2) + '\n')
            print(f'Verified counterexample saved to {args.witness}', flush=True)
            return
        print(f'Length {k}: starts {args.first_start}–{args.last_start} clear against every later start', flush=True)


if __name__ == '__main__':
    main()
