"""Search the neighborhood of the consecutive-width interlacing failure."""

import argparse
from functools import cache
from itertools import combinations_with_replacement
from math import comb

from adaptive_width_search import verify_counterexample
from certify_wide_run import forward_differences, limit_points, scaled_value
from codegree import free_bounds, widening_threshold
from column_transfer import count_height_two_strip
from palindromic_search import complete_row
from search import certified_root_count, dimension, has_full_sign_certificate, numerator, real_root_count
from tail_search import earliest_codegree
from wide_run import shape_from_runs, widen


def search():
    checked = 0
    for k in range(8, 21):
        for a, b in combinations_with_replacement(range(1, 7), 2):
            outer, inner = shape_from_runs([(1, 3, a), (0, 2, b)])
            h = numerator(outer, inner, k)
            if certified_root_count(h) != len(h) - 1:
                d = dimension(outer, inner, k)
                counts = [count_height_two_strip((a, b), k, n) for n in range(d + 2)]
                replay = [sum((-1)**j * comb(d+1, j) * counts[n-j] for j in range(n+1))
                          for n in range(d + 2)]
                assert replay == h + [0] * (len(replay) - len(h))
                assert real_root_count(h) < len(h) - 1
                print('Verified counterexample', outer, inner, k, h)
                return
            checked += 1
    print(f'{checked} complete numerators certified real-rooted')


def certify_extension(runs, alphabet):
    """Check a variable-width final run attached to the two-run family."""
    axis = len(runs) - 1
    top, bottom, width = runs[axis]
    height = bottom - top
    width_degree = height * (alphabet - height)
    first_mark = sum(width for _, _, width in runs[:axis])
    bounds = free_bounds(*shape_from_runs(runs), alphabet)
    cutoff, codegree = widening_threshold(bounds, first_mark, first_mark + width)
    d = len(bounds)
    stable_degree = d + 1 - codegree

    @cache
    def row_at(width):
        diagram = widen(runs, axis, width)
        if width < cutoff:
            c = earliest_codegree(free_bounds(*diagram, alphabet))
        else:
            c = codegree
        return complete_row(diagram, alphabet, d, d + 1 - c)

    def finite_check(width):
        row = row_at(width)
        if not has_full_sign_certificate(row) and certified_root_count(row) < len(row) - 1:
            verify_counterexample(widen(runs, axis, width), alphabet, row)

    block = [row_at(w) for w in range(cutoff, cutoff + width_degree + 1)]
    candidates = [limit_points(block, centered=centered) for centered in (True, False)]
    for start in sorted({cutoff * factor for factor in (1, 2, 4, 8, 16)} | {64, 128}):
        if start < cutoff:
            continue
        samples = [row_at(w) for w in range(start, start + width_degree + 1)]
        for points in candidates:
            if len(points) != stable_degree - 1:
                continue
            for i, (p, q) in enumerate(points, 1):
                sign = (-1)**(stable_degree - i)
                values = [sign * scaled_value(row, p, q) for row in samples]
                if values[0] <= 0 or any(value < 0 for value in forward_differences(values)):
                    break
            else:
                for width in range(1, start):
                    finite_check(width)
                return start, start - 1
    tested = (*range(1, 33), 64, 128, 256)
    for width in tested:
        finite_check(width)
    return None, len(tested)


def search_extensions(alphabets):
    for alphabet in alphabets:
        passed = families = finite = largest_start = 0
        for left, middle in ((1, 1), (2, 1), (1, 2)):
            for bottom in (1, 2):
                for top in range(3 - alphabet, 1):
                    if (top, bottom) == (0, 2):
                        continue
                    runs = ((1 - top, 3 - top, left), (-top, 2 - top, middle), (0, bottom - top, 1))
                    cutoff, checked = certify_extension(runs, alphabet)
                    families += 1
                    finite += checked
                    if cutoff is not None:
                        passed += 1
                        largest_start = max(largest_start, cutoff)
                    else:
                        print(f'Finite checks only: {alphabet=}, {runs=}', flush=True)
        print(f'Alphabet {alphabet}: {passed} of {families} full rays, {finite} finite checks, '
              f'largest certified cutoff {largest_start}', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extensions', type=int, nargs='*', metavar='ALPHABET',
                        help='append a third run with arbitrary width over the given alphabets')
    args = parser.parse_args()
    if args.extensions is not None:
        if any(k < 4 for k in args.extensions):
            parser.error('extension alphabets must be at least four')
        search_extensions(args.extensions or (8, 9, 10, 12))
    else:
        search()
