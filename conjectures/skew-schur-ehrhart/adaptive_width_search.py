"""Explore mutations guided by Newton inequalities or root spacing."""

import argparse
from fractions import Fraction
from itertools import pairwise
from random import Random

from search import (certified_root_count, column_height, column_runs, dimension, has_full_sign_certificate,
                    numerator, product_cut, real_root_count, tableau_count)
from tail_search import random_shape
from wide_run import shape_from_runs


def weakest_newton_ratio(row):
    degree = len(row) - 1
    return min(
        Fraction(j * (degree - j) * row[j] ** 2,
                 (j + 1) * (degree - j + 1) * row[j - 1] * row[j + 1])
        for j in range(1, degree) if row[j - 1] and row[j + 1]
    )


def verify_counterexample(diagram, alphabet, row):
    from column_transfer import count_by_columns

    assert real_root_count(row) < len(row) - 1
    for n in range(dimension(*diagram, alphabet) + 2):
        assert count_by_columns(*diagram, alphabet, n) == tableau_count(*diagram, alphabet, n)
    raise RuntimeError(f'Verified counterexample: {diagram=}, {alphabet=}, {row=}')


def search():
    rng = Random(20261204)
    scores = {}
    signs = largest = 0

    def check(diagram, alphabet):
        nonlocal signs, largest
        key = diagram, alphabet
        if key in scores:
            return
        row = numerator(*diagram, alphabet)
        degree = len(row) - 1
        ratio = weakest_newton_ratio(row)
        by_signs = has_full_sign_certificate(row)
        if ratio < 1 or (not by_signs and certified_root_count(row) < degree):
            verify_counterexample(diagram, alphabet, row)
        scores[key] = ratio
        signs += by_signs
        largest = max(largest, degree)

    while len(scores) < 36:
        alphabet = rng.randint(8, 16)
        diagram = random_shape(rng, rng.randint(4, 9), alphabet)
        if not diagram or not diagram[1][0]:
            continue
        if any(product_cut(left, right, alphabet) for left, right in pairwise(column_runs(*diagram))):
            continue
        check(diagram, alphabet)

    initial_best = min(scores.values())
    for _ in range(6):
        for diagram, alphabet in sorted(scores, key=scores.__getitem__)[:12]:
            runs = tuple(column_runs(*diagram))
            for _ in range(8):
                mutated = list(runs)
                for axis in rng.sample(range(len(runs)), rng.randint(1, min(3, len(runs)))):
                    top, bottom, _ = runs[axis]
                    mutated[axis] = top, bottom, rng.choice((1, 2, 3, 7, 17, 63))
                check(shape_from_runs(mutated), alphabet)

    best = min(scores, key=scores.__getitem__)
    print(f'{len(scores)} numerators certified, {signs} by signs, maximum degree {largest}')
    print(f'Weakest Newton ratio: {float(initial_best):.8f} initially, {float(scores[best]):.8f} after refinement')
    print(f'Lowest-ratio shape and alphabet: {best}')


def mutate(diagram, alphabet, rng):
    if rng.randrange(3) == 0:
        return diagram, alphabet + rng.choice((-2, -1, 1, 2))
    if rng.randrange(2) == 0:
        bounds = [list(partition) for partition in diagram]
        partition = rng.randrange(2)
        row = rng.randrange(len(bounds[partition]) - partition)
        bounds[partition][row] += rng.choice((-2, -1, 1, 2))
        return tuple(map(tuple, bounds)), alphabet

    runs = list(column_runs(*diagram))
    axis = rng.randrange(len(runs))
    top, bottom, _ = runs[axis]
    runs[axis] = top, bottom, rng.choice((1, 2, 5, 13, 47))
    return shape_from_runs(runs), alphabet


def search_close_roots():
    from flint import fmpz_poly

    rng = Random(20261205)
    scores = {}
    largest = 0

    def check(diagram, alphabet):
        nonlocal largest
        key = diagram, alphabet
        outer, inner = diagram
        if key in scores or not 7 <= alphabet <= 18 or not inner[0]:
            return
        if any(a < b for partition in diagram for a, b in pairwise(partition)):
            return
        if any(a <= b for a, b in zip(outer, inner)) or any(a <= b for a, b in zip(outer[1:], inner)):
            return
        if column_height(*diagram) > alphabet:
            return
        if any(product_cut(a, b, alphabet) for a, b in pairwise(column_runs(*diagram))):
            return

        row = numerator(*diagram, alphabet)
        degree = len(row) - 1
        roots = fmpz_poly(row).complex_roots()
        if sum(m for _, m in roots) != degree or any(
                not root.imag.is_zero() or not root.real < 0 for root, _ in roots):
            if real_root_count(row) < degree:
                verify_counterexample(diagram, alphabet, row)
            scores[key] = float('inf')
        else:
            logs = sorted(float((-root.real).log()) for root, multiplicity in roots for _ in range(multiplicity))
            scores[key] = min(b - a for a, b in pairwise(logs))
        largest = max(largest, degree)

    while len(scores) < 20:
        alphabet = rng.randint(8, 14)
        shape = random_shape(rng, rng.randint(4, 7), alphabet)
        if shape is not None:
            check(shape, alphabet)
    initial = min(scores.values())
    for _ in range(4):
        for diagram, alphabet in sorted(scores, key=scores.__getitem__)[:7]:
            for _ in range(8):
                check(*mutate(diagram, alphabet, rng))
    best = min(scores, key=scores.__getitem__)
    print(f'{len(scores)} certified root counts, maximum degree {largest}')
    print(f'Smallest log-root spacing: {initial:.8f} initially, {scores[best]:.8f} after refinement')
    print(f'Closest-root shape and alphabet: {best}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root-gap', action='store_true', help='guide mutations by log-root spacing')
    if parser.parse_args().root_gap:
        search_close_roots()
    else:
        search()
