"""Search finite-alphabet shapes near palindromic numerators with close reciprocal roots."""

from itertools import pairwise
from math import asinh, inf, sqrt

from flint import fmpz_poly

from adaptive_width_search import unit_neighbors, verify_counterexample
from codegree import free_bounds
from palindromic_search import complete_row, gamma_polynomial, search as scan_palindromes
from search import certified_root_count, column_height, column_runs, has_full_sign_certificate, product_cut
from tail_search import earliest_codegree
from wide_run import widen


def rank_seed(row):
    gamma = gamma_polynomial(row)
    multiplicity = len(row) - 1 - 2 * (len(gamma) - 1)
    # A larger negative gamma-root magnitude gives a closer pair around -1 after lifting.
    farthest = max((float(-root.real) for root, _ in fmpz_poly(gamma).complex_roots()), default=0.0)
    if multiplicity > 1:
        return multiplicity, 0.0
    # A root -exp(a) contributes a reciprocal pair with gamma parameter 4 sinh(a/2)^2.
    half_gap = 2 * asinh(1 / (2 * sqrt(farthest))) if farthest else inf
    return multiplicity, half_gap if multiplicity else 2 * half_gap


def perturbations(diagram, alphabet):
    yield from unit_neighbors(diagram, alphabet)
    yield diagram, alphabet - 2
    yield diagram, alphabet + 2
    runs = tuple(column_runs(*diagram))
    for axis, (_, _, width) in enumerate(runs):
        for new_width in sorted({1, 2, max(1, width - 2), width + 2, 2 * width + 1} - {width}):
            yield widen(runs, axis, new_width), alphabet


def eligible(diagram, alphabet):
    outer, inner = diagram
    if alphabet < 4 or not inner[0] or any(a < b for partition in diagram for a, b in pairwise(partition)):
        return False
    if any(a <= b for a, b in zip(outer, inner)) or any(a <= b for a, b in zip(outer[1:], inner)):
        return False
    if column_height(*diagram) >= alphabet:
        return False
    return not any(product_cut(left, right, alphabet) for left, right in pairwise(column_runs(*diagram)))


def search():
    scores = {}

    def collect(diagram, alphabet, row):
        key = diagram, alphabet
        if key not in scores:
            scores[key] = rank_seed(row)

    scan_palindromes(16, 18, visit=collect)
    seeds = sorted(scores, key=lambda key: (scores[key][1], key))[:48]
    repeated = sum(multiplicity > 1 for multiplicity, _ in scores.values())
    print(f'{len(scores)} palindromic seeds, {repeated} with repeated -1 roots; '
          f'largest multiplicity {max(m for m, _ in scores.values())}; '
          f'{len(seeds)} selected, closest central log gap {min(gap for _, gap in scores.values()):.8f}',
          flush=True)
    passed = changed = signs = largest = 0
    seen = set(scores)
    for diagram, alphabet in seeds:
        for candidate, k in perturbations(diagram, alphabet):
            key = candidate, k
            if key in seen or not eligible(candidate, k):
                continue
            seen.add(key)
            bounds = free_bounds(*candidate, k)
            d = len(bounds)
            degree = d + 1 - earliest_codegree(bounds)
            row = complete_row(candidate, k, d, degree)
            if has_full_sign_certificate(row):
                signs += 1
            elif certified_root_count(row) < degree:
                verify_counterexample(candidate, k, row)
            passed += 1
            changed += row != row[::-1]
            largest = max(largest, degree)
    print(f'{passed} distinct perturbations certified, {changed} nonpalindromic, '
          f'{signs} by signs, maximum degree {largest}', flush=True)


if __name__ == '__main__':
    search()
