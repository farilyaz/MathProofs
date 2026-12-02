"""Search coefficient windows of complementary strips or irregular skew shapes."""

import argparse
from itertools import islice, product
from math import comb

from codegree import free_bounds
from long_strip_search import full_numerator, strip_shape, tails
from search import certified_root_count, has_full_sign_certificate, numerator, primitive, real_root_count, tableau_count
from tail_search import earliest_codegree, numerator_ends


def window_polynomial(row, start, width):
    """Differentiate, reverse, differentiate, and reverse to isolate a window."""
    degree = len(row) - 1
    return primitive([row[start + j] * comb(start + j, start)
                      * comb(degree - start - j, degree - start - width)
                      for j in range(width + 1)])


def check_windows(row, alphabet, diagram, width):
    for start in range(len(row) - width):
        window = window_polynomial(row, start, width)
        while window and window[-1] == 0:
            window.pop()
        if window and certified_root_count(window) < len(window) - 1:
            assert real_root_count(window) < len(window) - 1
            assert numerator(*diagram, alphabet) == row
            raise RuntimeError(f'Verified counterexample: {diagram=}, {alphabet=}, {start=}, {window=}')
    return max(0, len(row) - width)


def irregular_numerators(offset=0):
    from flint import fmpz_poly

    from tail_jensen_search import flint_determinant, shapes

    for outer, inner, alphabet in islice(shapes(), offset, None, 13):
        bounds = free_bounds(outer, inner, alphabet)
        d, c = len(bounds), earliest_codegree(bounds)
        degree = d + 1 - c
        counts = [tableau_count(outer, inner, alphabet, n, flint_determinant)
                  for n in range(d + 2)]
        product_poly = fmpz_poly(counts) * fmpz_poly([1, -1]) ** (d + 1)
        assert all(product_poly[i] == 0 for i in range(degree + 1, d + 2))
        row = [int(product_poly[i]) for i in range(degree + 1)]
        head, tail = numerator_ends(outer, inner, alphabet, d, c, 11)
        assert row[:len(head)] == head and row[::-1][:len(tail)] == tail
        yield (outer, inner), alphabet, row


def strip_numerators():
    for alphabet, height in ((6, 3), (7, 3), (8, 3), (8, 4), (9, 4), (10, 5)):
        for length, pattern in product((24, 32), ((1, 1, 19, 2, 1, 3, 41), (1, 13, 1, 1, 1, 5, 23))):
            widths = tuple(pattern[i % len(pattern)] for i in range(length))
            degree, (head, tail) = tails(widths, alphabet, height)
            row = full_numerator(widths, alphabet, height, degree)
            assert row[:len(head)] == head and row[::-1][:len(tail)] == tail
            yield strip_shape(widths, alphabet, height), alphabet, row


def search(width=6, irregular=False, offset=0):
    checked = windows = largest = 0
    cases = irregular_numerators(offset) if irregular else strip_numerators()
    for diagram, alphabet, row in cases:
        windows += check_windows(row, alphabet, diagram, width)
        largest = max(largest, len(row) - 1)
        checked += 1
    print(f'{windows} degree-{width} windows passed across {checked} numerators, maximum degree {largest}')


def search_full(max_degree, irregular=False, min_degree=0, offset=0):
    cases = irregular_numerators(offset) if irregular else strip_numerators()
    checked = largest = 0
    for diagram, alphabet, row in cases:
        degree = len(row) - 1
        if not min_degree <= degree <= max_degree:
            continue
        certified_by_signs = has_full_sign_certificate(row)
        method = 'alternating signs' if certified_by_signs else 'root isolation'
        if not certified_by_signs and certified_root_count(row) < degree:
            assert real_root_count(row) < degree
            assert numerator(*diagram, alphabet) == row
            raise RuntimeError(f'Verified counterexample: {diagram=}, {alphabet=}, {row=}')
        checked += 1
        largest = max(largest, degree)
        print(f'Checked numerator {checked}, alphabet {alphabet}, degree {degree}, {method}', flush=True)
    print(f'{checked} complete numerators certified real-rooted, maximum degree {largest}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--irregular', action='store_true', help='test a sample of the finite-alphabet Jensen shapes')
    parser.add_argument('--irregular-offset', type=int, choices=range(13), default=0,
                        help='choose the starting index for the stride-13 irregular sample')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--full-through', type=int, help='count every root of numerators up to this degree')
    parser.add_argument('--full-from', type=int, default=0, help='minimum degree in complete root-count mode')
    mode.add_argument('--width', type=int, default=6, help='degree of each coefficient window')
    args = parser.parse_args()
    if args.irregular_offset and not args.irregular:
        parser.error('--irregular-offset requires --irregular')
    if args.width < 2:
        parser.error('--width must be at least 2')
    if args.full_through is None:
        if args.full_from != 0:
            parser.error('--full-from requires --full-through')
        search(args.width, args.irregular, args.irregular_offset)
    elif args.full_through < 1 or not 0 <= args.full_from <= args.full_through:
        parser.error('invalid degree range for complete root counts')
    else:
        search_full(args.full_through, args.irregular, args.full_from, args.irregular_offset)
