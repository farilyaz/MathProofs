"""Check variable-height skew shapes one row away from forced product cuts."""

import argparse
from itertools import pairwise, product

from flint import fmpz_poly

from column_transfer import count_by_columns
from near_cut_transfer import count_near_cut
from search import (certified_root_count, dimension, has_full_sign_certificate,
                    numerator, product_cut, real_root_count, tableau_count)
from tail_jensen_search import flint_determinant
from wide_run import shape_from_runs


def make_runs(heights, widths, alphabet, deficit=1, *, gaps=None):
    runs = []
    top = 0
    for i, (height, width) in enumerate(zip(heights, widths, strict=True)):
        bottom = top + height
        runs.append((top, bottom, width))
        if i + 1 < len(heights):
            top = bottom - alphabet + (deficit if gaps is None else gaps[i])
    shift = -runs[-1][0]
    return [(top + shift, bottom + shift, width) for top, bottom, width in runs]


def search(long=False, deficit=1, only_alphabet=None, flint_transfer=False, mixed=False, single_gap=False, cluster_gaps=False):
    checked = largest = signs = 0
    alphabets = (8, 10, 12) if deficit == 2 else (6, 8, 10) if long else (6, 8, 10, 12)
    if mixed or cluster_gaps:
        alphabets = (8, 10)
    if single_gap:
        alphabets = (10, 12)
    for alphabet in alphabets:
        if only_alphabet is not None and alphabet != only_alphabet:
            continue
        low, high = alphabet // 2, alphabet - deficit - 1
        height_patterns = ((low, high), (low, low + 1, high), (high, high, low))
        width_patterns = ((1,), (1, 3, 17), (19, 1, 2), (1, 1, 37, 2))
        lengths = (24, 48) if long else (6, 10)
        if long:
            height_patterns = height_patterns[:2]
            width_patterns = width_patterns[1:3]
        gap_patterns = ((deficit,),)
        if mixed:
            lengths = (12, 18)
            height_patterns = ((alphabet // 2, alphabet - 4),)
            width_patterns = ((1, 2, 17), (31, 1, 1, 4))
            gap_patterns = ((1, 3, 2), (3, 3, 1, 2))
        if single_gap:
            lengths = (12, 24)
            height_patterns = ((low, low + 1),)
            width_patterns = ((1, 2, 17), (31, 1, 1, 4))
            gap_patterns = ((low - 2,), (low - 1,))
        if cluster_gaps:
            lengths = (8, 12)
            height_patterns = ((low, low + 1),)
            width_patterns = ((1, 2, 17), (31, 1, 1, 4))
            deep = low - 1
            gap_patterns = ((deep, deep, deep), (deep, deep - 1, deep))
        batch = set()
        for length, height_pattern, width_pattern, gap_pattern in product(
                lengths, height_patterns, width_patterns, gap_patterns):
            heights = [height_pattern[i % len(height_pattern)] for i in range(length)]
            widths = [width_pattern[i % len(width_pattern)] for i in range(length)]
            gaps = tuple(gap_pattern[i % len(gap_pattern)] for i in range(length - 1))
            if single_gap or cluster_gaps:
                center = (length - 1 - len(gap_pattern)) // 2
                gaps = (1,) * center + gap_pattern + (1,) * (length - 1 - center - len(gap_pattern))
            runs = make_runs(heights, widths, alphabet, gaps=gaps)
            assert all(a[1] - b[0] == alphabet - g and not product_cut(a, b, alphabet)
                       for (a, b), g in zip(pairwise(runs), gaps, strict=True))
            diagram = shape_from_runs(runs)
            if diagram in batch:
                continue
            d = dimension(*diagram, alphabet)
            if long or mixed or single_gap or cluster_gaps:
                counts = [count_near_cut(heights, widths, alphabet, n, flint=flint_transfer or mixed or single_gap or cluster_gaps, gaps=gaps)
                          for n in range(d + 2)]
                for n in (1, 2, d + 1):
                    assert counts[n] == tableau_count(*diagram, alphabet, n, flint_determinant)
            else:
                counts = [tableau_count(*diagram, alphabet, n, flint_determinant) for n in range(d + 2)]
            row = [int(x) for x in (fmpz_poly(counts) * fmpz_poly([1, -1]) ** (d + 1)).coeffs()[:d + 2]]
            assert row[0] == 1 and row[-1] == 0 and min(row) == 0
            while row[-1] == 0:
                row.pop()
            by_signs = has_full_sign_certificate(row)
            if not by_signs and certified_root_count(row) < len(row) - 1:
                assert numerator(*diagram, alphabet) == row
                assert real_root_count(row) < len(row) - 1
                raise RuntimeError(f'Verified counterexample: {diagram=}, {alphabet=}, {row=}')
            if not batch:
                assert counts[1] == count_by_columns(*diagram, alphabet, 1)
            batch.add(diagram)
            signs += by_signs
            largest = max(largest, len(row) - 1)
        checked += len(batch)
        print(f'Alphabet {alphabet}: {len(batch)} complete root counts passed', flush=True)
    print(f'{checked} numerators certified, {signs} by signs, maximum degree {largest}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--long', action='store_true', help='use the compressed transfer on 24- and 48-run strips')
    parser.add_argument('--mixed', action='store_true', help='check strips with alternating interface gaps')
    parser.add_argument('--single-gap', action='store_true', help='check a strongly coupled central interface')
    parser.add_argument('--cluster-gaps', action='store_true', help='check three consecutive deeper interfaces')
    parser.add_argument('--deficit', type=int, choices=(1, 2), default=1)
    parser.add_argument('--alphabet', type=int, choices=(8, 10, 12), help='replay one alphabet')
    parser.add_argument('--flint-transfer', action='store_true', help='use FLINT integer matrices in long mode')
    args = parser.parse_args()
    if args.cluster_gaps and (args.long or args.mixed or args.single_gap or args.deficit != 1 or args.alphabet == 12):
        parser.error('--cluster-gaps selects its own interface gaps over eight and ten letters')
    if args.single_gap and (args.long or args.mixed or args.deficit != 1 or args.alphabet == 8):
        parser.error('--single-gap selects its own interface gaps over ten and twelve letters')
    if args.mixed and (args.long or args.deficit != 1 or args.alphabet == 12):
        parser.error('--mixed selects its own run lengths and gaps over eight and ten letters')
    if args.flint_transfer and not args.long:
        parser.error('--flint-transfer requires --long')
    if args.alphabet == 12 and args.long and args.deficit == 1:
        parser.error('the one-row-gap long batch covers alphabets 6, 8, and 10')
    search(args.long, args.deficit, args.alphabet, args.flint_transfer, args.mixed, args.single_gap, args.cluster_gaps)
