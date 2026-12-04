"""Search six- and seven-row four-letter shapes with uneven primitive run widths."""

import argparse
from itertools import product
from math import gcd

from adaptive_width_search import verify_counterexample, weakest_newton_ratio
from codegree import free_bounds
from palindromic_search import complete_row
from search import certified_root_count, has_full_sign_certificate
from tail_search import earliest_codegree
from verify_three_row_atlas import atlas_geometries
from wide_run import shape_from_runs


def widths_at_length(length):
    patterns = ((1,), (1, 2), (1, 19), (1, 1, 47), (2, 3, 17), (2, 19, 3, 47))
    return {
        tuple(pattern[(i + phase) % len(pattern)] for i in range(length))
        for pattern in patterns for phase in range(len(pattern))
    }


def search(rows):
    alphabet = 4
    scores = {}
    maximum_degree = signs = 0

    def check(geometry, widths):
        nonlocal maximum_degree, signs
        key = geometry, widths
        if key in scores or gcd(*widths) > 1:
            return
        diagram = shape_from_runs([(*interval, width)
                                   for interval, width in zip(geometry, widths, strict=True)])
        bounds = free_bounds(*diagram, alphabet)
        d = len(bounds)
        degree = d + 1 - earliest_codegree(bounds)
        row = complete_row(diagram, alphabet, d, degree)
        if has_full_sign_certificate(row):
            signs += 1
        elif certified_root_count(row) < degree:
            verify_counterexample(diagram, alphabet, row)
        maximum_degree = max(maximum_degree, degree)
        scores[key] = weakest_newton_ratio(row) if degree >= 2 and row[2] else None

    geometries = 0
    for geometry in atlas_geometries(rows, alphabet):
        for widths in sorted(widths_at_length(len(geometry))):
            check(geometry, widths)
        geometries += 1
    initial_count = len(scores)
    ranked = sorted((key for key, ratio in scores.items() if ratio is not None),
                    key=lambda key: (scores[key], key))
    print(f'{rows} rows: {geometries} geometries, {initial_count} initial certificates; '
          f'weakest Newton ratio {float(scores[ranked[0]]):.8f}', flush=True)
    refined = set()
    for geometry, initial in ranked:
        if geometry in refined:
            continue
        refined.add(geometry)
        for i in range(len(initial)):
            for width in (1, 2, 3, 5, 11, 31, 127):
                check(geometry, initial[:i] + (width,) + initial[i + 1:])
        for i in range(len(initial) - 1):
            for pair in product((1, 3, 17, 67), repeat=2):
                check(geometry, initial[:i] + pair + initial[i + 2:])
        if len(refined) == 16:
            break
    best = min((key for key, score in scores.items() if score is not None),
               key=lambda key: (scores[key], key))
    print(f'{rows} rows: {len(scores) - initial_count} new perturbations, {len(scores)} total, '
          f'{signs} by signs, maximum degree {maximum_degree}; '
          f'weakest ratio {float(scores[best]):.8f}; {best=}', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rows', type=int, choices=(6, 7))
    search(parser.parse_args().rows)
