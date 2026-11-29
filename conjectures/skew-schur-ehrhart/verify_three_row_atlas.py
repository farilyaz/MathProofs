#!/usr/bin/env python3
"""Verify all nonstraight three-row skew geometries over four or five letters."""

import argparse
import json
from pathlib import Path

from certify_width_geometry import coefficients, verify_regions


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


def verify(alphabet=4):
    filename = 'three_row_atlas_signs.json' if alphabet == 4 else 'three_row_atlas_k5_signs.json'
    path = Path(__file__).with_name(filename)
    records = json.loads(path.read_text())
    geometries = [tuple(map(tuple, geometry)) for geometry, _ in records]
    expected = set(skew_geometries(3))
    assert len(geometries) == len(expected) and set(geometries) == expected
    count = evaluations = 0
    for geometry, (_, regions) in zip(geometries, records):
        verify_regions(geometry, alphabet, alphabet, regions)
        count += len(regions)
        evaluations += coefficients.cache_info().currsize
        coefficients.cache_clear()
        print(f'{geometry}: {len(regions)} regions verified', flush=True)
    print(f'{len(geometries)} geometries, {count} regions, {evaluations} exact coefficient rows')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--alphabet', type=int, choices=(4, 5), default=4)
    verify(parser.parse_args().alphabet)
