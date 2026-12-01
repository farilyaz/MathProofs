"""Test narrow and uneven run widths across all irreducible five-row geometries over four letters."""

import argparse
from itertools import product

from column_transfer import count_by_columns
from search import certified_root_count, dimension, numerator, real_root_count, tableau_count
from verify_three_row_atlas import atlas_geometries
from wide_run import shape_from_runs


def width_assignments(length, mixed):
    if mixed:
        for widths in product((1, 2, 17), repeat=length):
            if 2 in widths and 17 in widths and length - widths.count(1) >= 5:
                yield widths
    else:
        for wide in (2, 17):
            for widths in product((1, wide), repeat=length):
                if wide == 2 or max(widths) > 1:
                    yield widths


def search(mixed=False):
    geometries = checked = 0
    for geometry in atlas_geometries(5, 4):
        if mixed and len(geometry) < 5:
            continue
        geometries += 1
        for widths in width_assignments(len(geometry), mixed):
            runs = [(top, bottom, width) for (top, bottom), width in zip(geometry, widths)]
            outer, inner = shape_from_runs(runs)
            h = numerator(outer, inner, 4)
            if certified_root_count(h) < len(h) - 1:
                for stretch in range(dimension(outer, inner, 4) + 2):
                    assert count_by_columns(outer, inner, 4, stretch) == tableau_count(outer, inner, 4, stretch)
                assert real_root_count(h) < len(h) - 1
                print('Verified counterexample', outer, inner, 4, h, flush=True)
                return
            checked += 1
    print(f'{geometries} geometries, {checked} complete numerators certified real-rooted')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mixed', action='store_true')
    search(parser.parse_args().mixed)
