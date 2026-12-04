"""Search palindromic skew Schur Ehrhart numerators via their gamma polynomials."""

import argparse
from itertools import pairwise
from math import comb

from flint import fmpz_poly

from adaptive_width_search import verify_counterexample
from codegree import free_bounds
from search import certified_root_count, column_height, column_runs, connected_shapes, has_full_sign_certificate, product_cut, tableau_count
from tail_jensen_search import flint_determinant
from tail_search import earliest_codegree, numerator_ends, polynomial_evaluation


def gamma_polynomial(row):
    assert row == row[::-1]
    degree = len(row) - 1
    gamma = []
    for j in range(degree // 2 + 1):
        gamma.append(row[j] - sum(g * comb(degree - 2*i, j - i) for i, g in enumerate(gamma)))
    while len(gamma) > 1 and gamma[-1] == 0:
        gamma.pop()
    return gamma


def complete_row(diagram, alphabet, d, degree):
    counts = [tableau_count(*diagram, alphabet, n, flint_determinant) for n in range(d + 2)]
    transform = fmpz_poly(counts) * fmpz_poly([1, -1]) ** (d + 1)
    assert all(transform[i] == 0 for i in range(degree + 1, d + 2))
    row = [int(transform[i]) for i in range(degree + 1)]
    assert row[0] == 1 and row[-1] > 0 and min(row) >= 0
    return row


def check_palindromic(diagram, alphabet, row):
    gamma = gamma_polynomial(row)
    if min(gamma) < 0 or certified_root_count(gamma) < len(gamma) - 1:
        verify_counterexample(diagram, alphabet, row)


def search(last_size, max_alphabet, *, visit=None, visit_asymmetric=None):
    screened = monic = two_matched = three_matched = palindromes = dilations = largest = 0
    seen = set()
    for size in range(1, last_size + 1):
        for diagram in connected_shapes(size):
            outer, inner = diagram
            if not inner[0]:
                continue
            width = outer[0]
            rotated = (tuple(width - mark for mark in reversed(inner)),
                       tuple(width - mark for mark in reversed(outer)))
            if diagram > rotated:
                continue
            runs = tuple(column_runs(*diagram))
            for alphabet in range(max(4, column_height(*diagram) + 1), max_alphabet + 1):
                if any(product_cut(left, right, alphabet) for left, right in pairwise(runs)):
                    continue
                bounds = free_bounds(*diagram, alphabet)
                d, c = len(bounds), earliest_codegree(bounds)
                degree = d + 1 - c
                if degree < 4:
                    continue
                screened += 1
                leading = (-1)**d * polynomial_evaluation(*diagram, alphabet, -c, flint_determinant)
                if leading != 1:
                    continue
                monic += 1
                head, tail = numerator_ends(*diagram, alphabet, d, c, 3, flint_determinant)
                two_matched += head[:2] == tail[:2]
                ends_match = head == tail
                three_matched += ends_match
                if not ends_match and visit_asymmetric is None:
                    continue
                row = complete_row(diagram, alphabet, d, degree)
                if row != row[::-1]:
                    if visit_asymmetric is not None:
                        visit_asymmetric(diagram, alphabet, d, row)
                    continue
                palindromes += 1
                check_palindromic(diagram, alphabet, row)
                if visit is not None:
                    visit(diagram, alphabet, row)
                seen.add((diagram, alphabet))
                largest = max(largest, degree)
                for factor in range(2, c + 1):
                    if c % factor:
                        continue
                    enlarged = tuple(tuple(factor * part for part in boundary) for boundary in diagram)
                    key = enlarged, alphabet
                    if key in seen:
                        continue
                    scaled_degree = d + 1 - c // factor
                    scaled = complete_row(enlarged, alphabet, d, scaled_degree)
                    check_palindromic(enlarged, alphabet, scaled)
                    if visit is not None:
                        visit(enlarged, alphabet, scaled)
                    seen.add(key)
                    dilations += 1
                    largest = max(largest, scaled_degree)
        print(f'Outer size {size}: {screened} screened, matching ends at lengths 1–3: '
              f'{monic}, {two_matched}, {three_matched}. {palindromes} initial palindromes, '
              f'{dilations} new dilations, {len(seen)} distinct verified pairs, maximum degree {largest}',
              flush=True)


def search_monic_asymmetric(last_size, max_alphabet):
    """Verify the monic cases discarded by the palindromic screening and their dilations."""
    seen = set()
    signs = largest = 0
    seeds = 0

    def check(diagram, alphabet, row):
        nonlocal signs, largest
        degree = len(row) - 1
        if has_full_sign_certificate(row):
            signs += 1
        elif certified_root_count(row) < degree:
            verify_counterexample(diagram, alphabet, row)
        seen.add((diagram, alphabet))
        largest = max(largest, degree)

    def inspect(diagram, alphabet, d, row):
        nonlocal seeds
        seeds += 1
        if (diagram, alphabet) not in seen:
            check(diagram, alphabet, row)
        for factor in (2, 3):
            enlarged = tuple(tuple(factor * part for part in boundary) for boundary in diagram)
            if (enlarged, alphabet) in seen:
                continue
            bounds = free_bounds(*enlarged, alphabet)
            assert len(bounds) == d
            degree = d + 1 - earliest_codegree(bounds)
            check(enlarged, alphabet, complete_row(enlarged, alphabet, d, degree))

    search(last_size, max_alphabet, visit_asymmetric=inspect)
    print(f'{seeds} asymmetric monic seeds; {len(seen)} distinct pairs with dilations, '
          f'{signs} by signs, maximum degree {largest}', flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--last-size', type=int, default=16)
    parser.add_argument('--max-alphabet', type=int, default=18)
    parser.add_argument('--monic-asymmetric', action='store_true',
                        help='also verify asymmetric monic numerators and dilations by two and three')
    args = parser.parse_args()
    if args.monic_asymmetric:
        search_monic_asymmetric(args.last_size, args.max_alphabet)
    else:
        search(args.last_size, args.max_alphabet)
