"""Run a single resumable exact search for skew Schur Ehrhart counterexamples."""

import argparse
import fcntl
import json
from fractions import Fraction
from itertools import pairwise
from math import comb, gcd, isqrt
from pathlib import Path
from random import Random

from flint import fmpz, fmpz_poly

from alphabet_limit import jensen_coefficients
from codegree import codegree, free_bounds
from search import (certified_root_count, column_height, column_runs, determinant, dimension, has_full_sign_certificate,
                    numerator, primitive, product_cut, real_root_count, tableau_count)
from tail_jensen_search import flint_determinant
from tail_search import earliest_codegree, moment_obstruction, numerator_ends, random_shape
from wide_run import shape_from_runs


LEADING_ONLY_FROM = 8192
ALPHABETS = (5, 7, 11, 17, 31, 61, 127, 251, 509, 1021, 2039, 4093, 8, 9, 12, 16, 97, 193, 307, 521)


def extra_prime(rng):
    lower = 2**rng.randint(10, 15)
    candidate = rng.randrange(lower + 1, 2 * lower, 2)
    while any(candidate % divisor == 0 for divisor in range(3, isqrt(candidate) + 1, 2)):
        candidate += 2
    return candidate


def sample(index, seed):
    rng = Random(seed + index)
    alphabet = extra_prime(rng) if index % 23 == 22 else ALPHABETS[index % len(ALPHABETS)]
    for _ in range(64):
        family = index % 3
        if family == 0:
            diagram = random_shape(rng, rng.randint(3, 12), alphabet)
        else:
            length = rng.randint(3, 12)
            if family == 1:
                heights = [rng.randint(2, min(6, alphabet - 1)) for _ in range(length)]
            else:
                height = rng.randint(2, min(6, alphabet - 1))
                heights = [height] * length
            runs = []
            top = 0
            for i, height in enumerate(heights):
                width = rng.choice((1, 1, 2, 3, 9, 31, 127)) if family == 1 else rng.choice((1, 2, 17))
                runs.append((top, top + height, width))
                if i + 1 < length:
                    next_height = heights[i + 1]
                    low = max(1, height + next_height - alphabet + 1)
                    high = min(height, next_height) - int(height == next_height)
                    if low > high:
                        break
                    top += rng.randint(low, high) - next_height
            if len(runs) != length:
                continue
            shift = -runs[-1][0]
            diagram = shape_from_runs([(a + shift, b + shift, w) for a, b, w in runs])
        if not diagram or not diagram[1][0] or column_height(*diagram) >= alphabet:
            continue
        runs = tuple(column_runs(*diagram))
        if any(product_cut(a, b, alphabet) for a, b in pairwise(runs)):
            continue
        common = gcd(*(width for _, _, width in runs))
        if common > 1:
            diagram = tuple(tuple(mark // common for mark in part) for part in diagram)
        return diagram, alphabet
    raise RuntimeError(f'No eligible shape at candidate index {index}')


def signed_count(diagram, alphabet, stretch, det=flint_determinant):
    """Jacobi–Trudi at either sign without multiplying alphabet-size factorial products."""
    outer, inner = diagram
    order = alphabet - 1

    def binomial(upper):
        if upper < order:
            return 0
        return fmpz.bin_uiui(upper, order) if min(order, upper - order) >= 128 else comb(upper, order)

    def entry(i, j):
        slope = outer[i] - inner[j]
        offset = j - i
        if slope < 0 or (slope == 0 and offset < 0):
            return 0
        upper = stretch * slope + offset + order
        if upper >= 0:
            return binomial(upper)
        return (-1)**order * binomial(order - 1 - upper)

    return det([[entry(i, j) for j in range(len(inner))] for i in range(len(outer))])


def tails(diagram, alphabet, d, c, length):
    weights = [(-1)**j * comb(d + 1, j) for j in range(length)]
    coefficients = []
    for stretches, sign in ((range(length), 1), (range(-c, -c - length, -1), (-1)**d)):
        counts = [sign * signed_count(diagram, alphabet, n) for n in stretches]
        coefficients.append([sum(weights[j] * counts[i - j] for j in range(i + 1)) for i in range(length)])
    return tuple(coefficients)


def newton_failure(row, degree):
    for j in range(1, len(row) - 1):
        if j * (degree - j) * row[j]**2 < (j + 1) * (degree - j + 1) * row[j - 1] * row[j + 1]:
            return j
    return None


def tail_failure(ends, degree, *, independent=False, degree_bound=False):
    root_count = real_root_count if independent else certified_root_count
    det = determinant if independent else flint_determinant
    for side, row in enumerate(ends):
        j = newton_failure(row, degree)
        if j is not None:
            return {'test': 'Newton', 'side': side, 'index': j}
        minor = moment_obstruction(row, None if degree_bound else degree, det)
        if minor is not None:
            return {'test': 'Hankel', 'side': side, 'minor': minor}
        for shift in {0, min(3, len(row) - 3)}:
            size = len(row) - shift - 1
            polynomial = jensen_coefficients(row, shift, size)
            while polynomial and polynomial[-1] == 0:
                polynomial.pop()
            if len(polynomial) <= 2:
                continue
            polynomial = primitive(polynomial)
            if not has_full_sign_certificate(polynomial) and root_count(polynomial) < len(polynomial) - 1:
                return {'test': 'Jensen', 'side': side, 'shift': shift, 'polynomial': polynomial}
    return None


def complete_row(diagram, alphabet, d, degree):
    counts = [tableau_count(*diagram, alphabet, n, flint_determinant) for n in range(d + 2)]
    transform = fmpz_poly(counts) * fmpz_poly([1, -1])**(d + 1)
    assert all(transform[i] == 0 for i in range(degree + 1, d + 2))
    row = [int(transform[i]) for i in range(degree + 1)]
    assert row[0] == 1 and row[-1] > 0 and min(row) >= 0
    return row


def score(ends, degree):
    ratios = (Fraction(j * (degree - j) * row[j]**2,
                       (j + 1) * (degree - j + 1) * row[j - 1] * row[j + 1])
              for row in ends for j in range(1, len(row) - 1) if row[j - 1] and row[j + 1])
    return min(ratios, default=Fraction(1))


def leading_coefficients(d, evaluate):
    counts = [evaluate(n) for n in range(9)]
    return [sum((-1)**j * comb(d + 1, j) * counts[i - j] for j in range(i + 1))
            for i in range(len(counts))]


def check(diagram, alphabet, index, full_limit):
    if alphabet >= LEADING_ONLY_FROM:
        d = dimension(*diagram, alphabet)
        head = leading_coefficients(d, lambda n: signed_count(diagram, alphabet, n))
        failure = tail_failure((head,), d, degree_bound=True)
        if failure is not None:
            independent = leading_coefficients(d, lambda n: tableau_count(*diagram, alphabet, n))
            assert head == independent
            assert tail_failure((independent,), d, independent=True, degree_bound=True) == failure
            return d, False, dict(failure, degree_upper_bound=d, coefficients=head)
        return d, False, None

    bounds = free_bounds(*diagram, alphabet)
    d, c = len(bounds), earliest_codegree(bounds)
    degree = d + 1 - c
    length = min(degree + 1, 9)
    if length < 3:
        return d, False, None
    ends = tails(diagram, alphabet, d, c, length)
    assert ends[0][0] == 1 and ends[1][0] > 0
    failure = tail_failure(ends, degree)
    if failure is not None:
        # Use the original polynomial-entry implementation and plain integer arithmetic.
        assert codegree(bounds) == c
        independent_ends = numerator_ends(*diagram, alphabet, d, c, length)
        assert ends == independent_ends
        assert tail_failure(independent_ends, degree, independent=True) == failure
        return d, False, dict(failure, degree=degree, codegree=c, coefficients=ends)
    ratio = score(ends, degree)
    run_full = d <= full_limit or (d <= 3 * full_limit and (index % 11 == 0 or ratio < Fraction(101, 100)))
    if run_full:
        row = complete_row(diagram, alphabet, d, degree)
        assert row[:length] == ends[0] and row[::-1][:length] == ends[1]
        if not has_full_sign_certificate(row) and certified_root_count(row) < degree:
            assert row == numerator(*diagram, alphabet)
            real = real_root_count(row)
            assert real < degree
            return d, True, dict(test='full Sturm count', degree=degree, codegree=c, real_roots=real,
                                 coefficients=row)
    return d, run_full, None


def save(path, data):
    pending = path.with_suffix('.tmp')
    pending.write_text(json.dumps(data, indent=2) + '\n')
    pending.replace(path)


def run(directory, seed, full_limit, cases):
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / 'worker.lock').open('w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        state_path = directory / 'checkpoint.json'
        state = dict(seed=seed, full_limit=full_limit, next_index=0, full_counts=0,
                     largest_dimension=0, largest_alphabet=0, by_alphabet={})
        if state_path.exists():
            state = json.loads(state_path.read_text())
            if (state['seed'], state['full_limit']) != (seed, full_limit):
                raise ValueError('Resume with the original seed and full-limit')
        state.setdefault('leading_only', 0)
        witness_path = directory / 'counterexample.json'
        if witness_path.exists():
            print(f'Verified witness already saved at {witness_path}', flush=True)
            return
        stop = None if cases is None else state['next_index'] + cases
        while stop is None or state['next_index'] < stop:
            index = state['next_index']
            diagram, alphabet = sample(index, seed)
            d, full, witness = check(diagram, alphabet, index, full_limit)
            if witness is not None:
                save(witness_path, dict(witness, index=index, outer=diagram[0], inner=diagram[1], alphabet=alphabet,
                                        dimension=d))
                print(f'VERIFIED COUNTEREXAMPLE saved at {witness_path}', flush=True)
                return
            state['next_index'] += 1
            state['full_counts'] += full
            state['leading_only'] += alphabet >= LEADING_ONLY_FROM
            state['largest_dimension'] = max(state['largest_dimension'], d)
            state['largest_alphabet'] = max(state['largest_alphabet'], alphabet)
            key = str(alphabet)
            state['by_alphabet'][key] = state['by_alphabet'].get(key, 0) + 1
            save(state_path, state)
            if state['next_index'] <= 5 or state['next_index'] % 100 == 0:
                print(f"{state['next_index']} screened, {state['full_counts']} full counts, "
                      f"largest alphabet {state['largest_alphabet']}, dimension {state['largest_dimension']}",
                      flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', required=True, type=Path)
    parser.add_argument('--seed', type=int, default=20261204)
    parser.add_argument('--full-limit', type=int, default=180)
    parser.add_argument('--cases', type=int, help='number of additional candidates before exit')
    args = parser.parse_args()
    if args.full_limit < 1 or (args.cases is not None and args.cases < 1):
        parser.error('full-limit and cases must be positive')
    run(args.directory, args.seed, args.full_limit, args.cases)
