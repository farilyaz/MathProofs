"""Explore width mutations guided by the weakest exact Newton inequality."""

from fractions import Fraction
from itertools import pairwise
from random import Random

from search import (certified_root_count, column_runs, dimension, has_full_sign_certificate,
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
            from column_transfer import count_by_columns

            assert real_root_count(row) < degree
            for n in range(dimension(*diagram, alphabet) + 2):
                assert count_by_columns(*diagram, alphabet, n) == tableau_count(*diagram, alphabet, n)
            raise RuntimeError(f'Verified counterexample: {diagram=}, {alphabet=}, {row=}')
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


if __name__ == '__main__':
    search()
