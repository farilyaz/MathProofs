#!/usr/bin/env python3
"""Verify exact atlases for connected skew shapes with two to four rows."""

import argparse
import json
from pathlib import Path

from certify_width_geometry import coefficients, verify_partition
from search import product_cut


def skew_geometries(rows):
    positions = [(top, bottom) for bottom in range(1, rows + 1) for top in range(bottom)]

    def connected(path):
        top, bottom = path[-1]
        if top == 0:
            yield path
        for new_top, new_bottom in positions:
            if new_top <= top < new_bottom <= bottom and (new_top, new_bottom) != path[-1]:
                yield from connected((*path, (new_top, new_bottom)))

    for start in positions:
        if start[1] != rows:
            continue
        for path in connected((start,)):
            tops, bottoms = zip(*path)
            if len(set(tops)) == 1 or len(set(bottoms)) == 1:
                continue  # Straight diagrams or their rotations.
            rotation = tuple((rows - bottom, rows - top) for top, bottom in reversed(path))
            if path <= rotation:
                yield path


def atlas_geometries(rows, alphabet):
    """Keep the geometries that cannot be split into product factors."""
    for geometry in skew_geometries(rows):
        runs = [(top, bottom, 1) for top, bottom in geometry]
        if not any(product_cut(left, right, alphabet) for left, right in zip(runs, runs[1:])):
            yield geometry


ATLAS_FILES = {
    (3, 4): 'three_row_atlas_signs.json',
    (3, 5): 'three_row_atlas_k5_signs.json',
    (3, 6): 'three_row_atlas_k6_signs.json',
    (3, 7): 'three_row_atlas_k7_signs.json',
    (4, 4): 'four_row_atlas_k4_signs.json',
}
TWO_ROW_ALPHABETS = range(5, 11)


def verify(alphabet=4, rows=3):
    if rows == 2:
        path = Path(__file__).with_name('two_row_atlas_signs.json')
        records = json.loads(path.read_text())[str(alphabet)]
    else:
        path = Path(__file__).with_name(ATLAS_FILES[rows, alphabet])
        records = json.loads(path.read_text())
    geometries = [tuple(map(tuple, record[0])) for record in records]
    expected = set(atlas_geometries(rows, alphabet))
    assert len(geometries) == len(expected) and set(geometries) == expected
    count = evaluations = 0
    for geometry, (_, regions) in zip(geometries, records):
        levels = ({int(cutoff): boxes for cutoff, boxes in regions.items()}
                  if isinstance(regions, dict) else {alphabet: regions})
        verify_partition(geometry, alphabet, levels)
        verified = sum(map(len, levels.values()))
        count += verified
        evaluations += coefficients.cache_info().currsize
        coefficients.cache_clear()
        print(f'{geometry}: {verified} regions verified', flush=True)
    print(f'{len(geometries)} geometries, {count} regions, {evaluations} exact coefficient rows')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--alphabet', type=int, default=4)
    parser.add_argument('--rows', type=int, choices=(2, 3, 4), default=3)
    args = parser.parse_args()
    supported = TWO_ROW_ALPHABETS if args.rows == 2 else [
        alphabet for rows, alphabet in ATLAS_FILES if rows == args.rows
    ]
    if args.alphabet not in supported:
        parser.error(f'available alphabets for {args.rows} rows: {", ".join(map(str, supported))}')
    verify(args.alphabet, args.rows)
