"""Check all three- or four-row geometries over selected alphabets beyond the proved range."""

import argparse
from itertools import product

from certify_width_geometry import shape
from column_transfer import count_by_columns
from search import certified_root_count, dimension, numerator, real_root_count, tableau_count
from verify_three_row_atlas import atlas_geometries


def search(rows, uncovered=False):
    alphabets, allowed_widths = {3: ((8, 11, 16, 24), (1, 2, 13)), 4: ((5, 6), (1, 2, 13))}[rows]
    if uncovered:
        allowed_widths = (1, 3, 8)
    checked = largest = 0
    for alphabet in alphabets:
        minimum_nonunit = {5: 5, 6: 4}[alphabet] if uncovered else 0
        alphabet_count = 0
        for geometry in atlas_geometries(rows, alphabet):
            rotation = tuple((rows - bottom, rows - top) for top, bottom in reversed(geometry))
            for widths in product(allowed_widths, repeat=len(geometry)):
                if len(widths) - widths.count(1) < minimum_nonunit:
                    continue
                if geometry == rotation and widths > widths[::-1]:
                    continue
                diagram = shape(geometry, widths)
                row = numerator(*diagram, alphabet)
                degree = len(row) - 1
                if certified_root_count(row) < degree:
                    assert real_root_count(row) < degree
                    for stretch in range(dimension(*diagram, alphabet) + 2):
                        assert count_by_columns(*diagram, alphabet, stretch) == tableau_count(*diagram, alphabet, stretch)
                    raise RuntimeError(f'Verified counterexample: {diagram=}, {alphabet=}, {row=}')
                alphabet_count += 1
                largest = max(largest, degree)
        print(f'Alphabet {alphabet}: {alphabet_count} complete numerators certified real-rooted', flush=True)
        checked += alphabet_count
    print(f'{checked} checks passed, maximum numerator degree {largest}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rows', type=int, choices=(3, 4), default=3)
    parser.add_argument('--uncovered', action='store_true', help='use widths 1, 3, 8 outside the four-row certificates')
    args = parser.parse_args()
    if args.uncovered and args.rows != 4:
        parser.error('--uncovered requires --rows 4')
    search(args.rows, args.uncovered)
