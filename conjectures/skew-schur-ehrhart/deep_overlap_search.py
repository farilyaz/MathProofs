"""Search skew shapes with deep overlaps at every run boundary."""

from itertools import pairwise
from random import Random

from flint import fmpz_poly

from adaptive_width_search import verify_counterexample
from codegree import free_bounds
from search import certified_root_count, column_runs, has_full_sign_certificate, tableau_count
from tail_jensen_search import flint_determinant
from tail_search import earliest_codegree, numerator_ends
from wide_run import shape_from_runs


def sample_runs(rng, alphabet, length):
    top, bottom = 0, alphabet // 2
    geometry = [(top, bottom)]
    moves = ((1, 0), (0, 1), (1, 1), (2, 2), (2, 1), (1, 2))
    for _ in range(length - 1):
        following = [(top - a, bottom - b) for a, b in moves
                     if 3 <= bottom - b - top + a <= alphabet - 5
                     and bottom - top + a <= alphabet - 3
                     and bottom - b - top >= 2]
        top, bottom = rng.choice(following)
        geometry.append((top, bottom))
    return [(start - top, stop - top) for start, stop in geometry]


def complete_row(diagram, alphabet):
    bounds = free_bounds(*diagram, alphabet)
    d = len(bounds)
    codegree = earliest_codegree(bounds)
    counts = [tableau_count(*diagram, alphabet, n, flint_determinant) for n in range(d + 2)]
    product = fmpz_poly(counts) * fmpz_poly([1, -1]) ** (d + 1)
    degree = d + 1 - codegree
    row = [int(product[i]) for i in range(degree + 1)]
    assert row[0] == 1 and row[-1] > 0 and min(row) >= 0
    assert all(product[i] == 0 for i in range(degree + 1, d + 2))
    head, tail = numerator_ends(*diagram, alphabet, d, codegree, 5)
    assert row[:len(head)] == head and row[::-1][:len(tail)] == tail
    return row


def search():
    rng = Random(20261205)
    for alphabet in (10, 14, 18):
        seen = set()
        largest = signs = 0
        for length in (6, 10, 16):
            geometries = set()
            while len(geometries) < 8:
                geometry = tuple(sample_runs(rng, alphabet, length))
                if geometry in geometries:
                    continue
                geometries.add(geometry)
                widths_list = (
                    tuple(rng.choice((1, 1, 2, 3, 7)) for _ in geometry),
                    tuple(rng.choice((31, 127)) if i % 3 == 1 else 1 for i in range(length)),
                    tuple(127 if i == length // 2 else rng.choice((1, 2, 3)) for i in range(length)),
                )
                for widths in widths_list:
                    runs = tuple((top, bottom, width)
                                 for (top, bottom), width in zip(geometry, widths, strict=True))
                    assert all(3 <= alphabet - (left[1] - right[0]) and right[1] - left[0] >= 2
                               for left, right in pairwise(runs))
                    diagram = shape_from_runs(runs)
                    assert tuple(column_runs(*diagram)) == runs
                    assert diagram not in seen
                    row = complete_row(diagram, alphabet)
                    degree = len(row) - 1
                    if has_full_sign_certificate(row):
                        signs += 1
                    elif certified_root_count(row) < degree:
                        verify_counterexample(diagram, alphabet, row)
                    seen.add(diagram)
                    largest = max(largest, degree)
            print(f'{alphabet=}, {length=}: {len(seen)} numerators verified, maximum degree {largest}', flush=True)
        print(f'{alphabet=}: {len(seen)} complete certificates, {signs} by signs', flush=True)


if __name__ == '__main__':
    search()
