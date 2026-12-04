"""Search four-letter height-two strips with a height-one run at each end."""

import argparse
from itertools import combinations, pairwise, product

from flint import fmpz_poly

from adaptive_width_search import verify_counterexample, weakest_newton_ratio
from column_transfer import count_by_columns, precedes
from four_letters_height_two import strip_step
from near_cut_transfer import count_near_cut
from search import certified_root_count, column_runs, dimension, has_full_sign_certificate, tableau_count
from tail_jensen_search import flint_determinant
from wide_run import shape_from_runs


def capped_runs(widths):
    rows = len(widths) - 1
    spans = [(rows - 1, rows), *((top, top + 2) for top in reversed(range(rows - 1))), (0, 1)]
    return [(*span, width) for span, width in zip(spans, widths, strict=True)]


def capped_shape(widths):
    return shape_from_runs(capped_runs(widths))


def end_count(paired, single):
    """Count a straight two-row diagram with row lengths paired + single and paired."""
    return (single + 1) * (paired + 1) * (paired + 2) * (paired + single + 2) * (paired + single + 3) // 12


def capped_count(widths, stretch):
    left, first = widths[0] * stretch, widths[1] * stretch
    pinned = end_count(first - 1, left)
    neither, maximum = end_count(first, left) - pinned, pinned
    for width in widths[2:-2]:
        neither, maximum = strip_step(width * stretch, neither, maximum)
    right, last = widths[-1] * stretch, widths[-2] * stretch
    whole = end_count(last, right)
    return whole * neither + (whole - end_count(last - 1, right)) * maximum


def complete_numerator(widths):
    diagram = capped_shape(widths)
    d = 3 * (len(widths) - 1)
    assert dimension(*diagram, 4) == d
    return diagram, numerator_from_counts(diagram, d, lambda n: capped_count(widths, n))


def numerator_from_counts(diagram, d, count):
    counts = [count(n) for n in range(d + 2)]
    for n in (1, 2, d + 1):
        assert counts[n] == count_by_columns(*diagram, 4, n)
    transform = fmpz_poly(counts) * fmpz_poly([1, -1])**(d + 1)
    row = [int(transform[i]) for i in range(d + 2)]
    assert row[0] == 1 and row[-1] == 0 and min(row) >= 0
    while row[-1] == 0:
        row.pop()
    return row


def verify_transfer():
    checked = 0
    for length in (4, 5, 6):
        for widths in product((1, 2, 5), repeat=length):
            diagram = capped_shape(widths)
            for n in (0, 1, 2, 5):
                count = capped_count(widths, n)
                assert count == tableau_count(*diagram, 4, n, flint_determinant)
                assert count == count_by_columns(*diagram, 4, n)
                checked += 1
    print(f'{checked} independent stretch-count comparisons passed', flush=True)


def search():
    for rows in (8, 16, 32, 64, 128, 256, 512):
        width_vectors = [(1,) * (rows + 1)]
        if rows <= 128:
            for period in ((1, 2, 31), (1, 1, 17, 2)):
                width_vectors.append(tuple(period[i % len(period)] for i in range(rows + 1)))
            width_vectors.append((31, *([1] * (rows - 1)), 2))
        degrees, ratios = [], []
        for widths in width_vectors:
            diagram, row = complete_numerator(widths)
            degree = len(row) - 1
            if not has_full_sign_certificate(row) and certified_root_count(row) < degree:
                verify_counterexample(diagram, 4, row)
            degrees.append(degree)
            ratios.append(float(weakest_newton_ratio(row)))
        print(f'{rows} rows: {len(degrees)} complete certificates, max degree {max(degrees)}, '
              f'all-one Newton ratio {ratios[0]:.8f}, weakest ratio {min(ratios):.8f}', flush=True)


def with_insertions(rows, insertions):
    base = capped_runs((1,) * (rows + 1))
    result = []
    for i, (top, bottom, width) in enumerate(base):
        result.append((top, bottom, width))
        if i in insertions:
            assert 1 <= i < len(base) - 2
            h, new_width = insertions[i]
            assert h in (1, 3)
            start = top if h == 1 else top - 1
            result.append((start, start + h, new_width))
    return result


def insertion_search():
    letters = range(1, 5)
    forbidden = {(left, right)
                 for left in combinations(letters, 2) for right in combinations(letters, 3)
                 if not precedes(left, right, 1, 0)}
    assert forbidden == {((1, 4), (1, 2, 3)), ((2, 4), (1, 2, 3)),
                         ((3, 4), (1, 2, 3)), ((3, 4), (1, 2, 4))}
    for rows in (16, 32, 64, 128):
        center = rows // 2
        patterns = (
            {center: (1, 1)},
            {center: (3, 1)},
            {center: (1, 11)},
            {center: (3, 11)},
            {center + shift: (height, 1) for shift, height in ((-1, 1), (0, 3), (1, 1))},
            {center + shift: (height, 1) for shift, height in ((-1, 3), (0, 1), (1, 3))},
            {i: (1 if j % 2 == 0 else 3, 1) for j, i in enumerate(range(2, rows - 2, 4))},
        )
        signs = largest = 0
        ratios = []
        for insertions in patterns:
            runs = with_insertions(rows, insertions)
            heights = tuple(bottom - top for top, bottom, _ in runs)
            widths = tuple(width for _, _, width in runs)
            gaps = tuple(4 - left[1] + right[0] for left, right in pairwise(runs))
            assert all(left[0] <= right[1] - 1 and gap in (1, 2)
                       for (left, right), gap in zip(pairwise(runs), gaps, strict=True))
            diagram = shape_from_runs(runs)
            assert tuple(column_runs(*diagram)) == tuple(runs)
            d = dimension(*diagram, 4)
            row = numerator_from_counts(
                diagram, d, lambda n: count_near_cut(heights, widths, 4, n, flint=True, gaps=gaps)
            )
            degree = len(row) - 1
            if has_full_sign_certificate(row):
                signs += 1
            elif certified_root_count(row) < degree:
                verify_counterexample(diagram, 4, row)
            largest = max(largest, degree)
            ratios.append(weakest_newton_ratio(row))
        best = min(range(len(ratios)), key=ratios.__getitem__)
        print(f'{rows} rows: {len(patterns)} complete certificates, {signs} by signs, '
              f'max degree {largest}, weakest Newton ratio {float(ratios[best]):.8f} in pattern {best + 1}',
              flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--insertions', action='store_true', help='insert runs of height one or three at interior gaps')
    if parser.parse_args().insertions:
        insertion_search()
    else:
        verify_transfer()
        search()
