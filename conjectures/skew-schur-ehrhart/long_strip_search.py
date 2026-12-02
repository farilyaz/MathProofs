"""Search for nonreal roots in long strips with alternating complementary heights."""
import argparse
from itertools import product
from math import comb

from column_transfer import count_complementary_strip
from search import certified_root_count, determinant, has_full_sign_certificate, numerator, real_root_count
from tail_search import moment_obstruction
from wide_run import shape_from_runs


def tails(widths, k, h):
    d = len(widths) * (h * (k - h) - 1) + 1

    def count(n):
        return count_complementary_strip(widths, k, h, n)

    # By reciprocity the first nonzero negative evaluation gives the codegree.
    c = 1
    while c <= d + 1 and count(-c) == 0:
        c += 1
    assert c <= d + 1
    e = d + 1 - c
    size = min(5, e + 1)
    ends = []
    for values in ([count(i) for i in range(size)],
                   [(-1)**d * count(-c-i) for i in range(size)]):
        ends.append([sum((-1)**j * comb(d+1,j) * values[i-j] for j in range(i+1))
                     for i in range(size)])
    return e, ends


def strip_shape(widths, k, h):
    runs = []
    bottom = 0
    for i, width in enumerate(widths):
        height = h if i % 2 == 0 else k-h
        runs.append((bottom-height, bottom, width))
        bottom = bottom-height+1
    offset = -runs[-1][0]
    return shape_from_runs([(a + offset, b + offset, w) for a, b, w in runs])


def cross_check(widths, k, h):
    row = numerator(*strip_shape(widths, k, h), k)
    degree, (head, tail) = tails(widths,k,h)
    assert degree == len(row)-1 and head == row[:len(head)] and tail == row[::-1][:len(tail)]


def full_numerator(widths, k, h, degree):
    from flint import fmpz_poly

    d = len(widths) * (h * (k - h) - 1) + 1
    counts = fmpz_poly([count_complementary_strip(widths, k, h, n) for n in range(d + 2)])
    result = counts * fmpz_poly([1, -1]) ** (d + 1)
    assert all(result[i] == 0 for i in range(degree + 1, d + 2))
    return [int(result[i]) for i in range(degree + 1)]


def coefficient_obstruction(row):
    """Return an index and a violated necessary condition for negative real roots."""
    degree = len(row) - 1
    padded = [0, 0, *row, 0, 0]
    for i in range(1, degree):
        left, center, right = row[i - 1:i + 2]
        if i * (degree - i) * center**2 < (i + 1) * (degree - i + 1) * left * right:
            return i, 'Newton inequality'
        minor = [[padded[i + 2 + col - offset] for col in range(3)] for offset in range(3)]
        if determinant(minor) < 0:
            return i, 'Toeplitz minor'
    return None


def search(full=False, middle=False, full_runs=16):
    checked = largest = sign_certificates = 0
    lengths = (full_runs,) if full else (47, 128) if middle else (16, 47, 128)
    for k,h in ((6,3),(7,3),(8,3),(8,4),(9,4),(10,5)):
        cross_check((1,3,2),k,h)
        if full or middle:
            short = (1, 3, 2)
            degree, _ = tails(short, k, h)
            assert full_numerator(short, k, h, degree) == numerator(*strip_shape(short, k, h), k)
        for length, pattern in product(lengths, ((1,),(1,2),(1,13),(2,1,31),(1,3,2,7))):
            widths = tuple(pattern[i % len(pattern)] for i in range(length))
            degree, ends = tails(widths,k,h)
            for end in ends:
                failure = moment_obstruction(end,degree)
                if failure:
                    raise RuntimeError(f'Candidate: {k=}, {h=}, {length=}, {pattern=}, minor indices {failure[:2]}')
            if full or middle:
                row = full_numerator(widths, k, h, degree)
                head, tail = ends
                assert row[:len(head)] == head and row[::-1][:len(tail)] == tail
                obstruction = coefficient_obstruction(row) if middle else None
                by_signs = full and has_full_sign_certificate(row)
                sign_certificates += by_signs
                if obstruction or (full and not by_signs and certified_root_count(row) < degree):
                    diagram = strip_shape(widths, k, h)
                    assert numerator(*diagram, k) == row
                    if obstruction is None:
                        assert real_root_count(row) < degree
                    else:
                        assert coefficient_obstruction(row) == obstruction
                    raise RuntimeError(f'Verified counterexample: {diagram=}, {k=}, {row=}')
            checked += 1
            largest = max(largest,degree)
        if full or middle:
            print(f'Alphabet {k}, starting height {h}: checks passed', flush=True)
    if full:
        print(f'{sign_certificates} of {checked} numerators certified by alternating signs')
    method = 'full root counts' if full else 'coefficient checks' if middle else 'two-ended checks'
    print(f'{checked} {method} passed, maximum numerator degree {largest}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--middle', action='store_true', help='test interior Newton inequalities and Toeplitz minors for the 47- and 128-run cases')
    modes.add_argument('--full', action='store_true', help='count all real roots for the selected run count')
    parser.add_argument('--full-runs', type=int, choices=(16, 47, 128), default=16,
                        help='number of runs in full root-count mode')
    args = parser.parse_args()
    if args.full_runs != 16 and not args.full:
        parser.error('--full-runs requires --full')
    search(full=args.full, middle=args.middle, full_runs=args.full_runs)
