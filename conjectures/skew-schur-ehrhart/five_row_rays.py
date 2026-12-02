"""Certify one independently varying width in the selected row and alphabet ranges."""

import argparse
from contextlib import redirect_stdout
from io import StringIO

from certify_wide_run import certify
from verify_three_row_atlas import atlas_geometries
from wide_run import shape_from_runs


def search(rows, alphabet):
    checked = 0
    for geometry in atlas_geometries(rows, alphabet):
        shape = shape_from_runs([(top, bottom, 1) for top, bottom in geometry])
        for index in range(len(geometry)):
            log = StringIO()
            with redirect_stdout(log):
                passed = certify(*shape, alphabet, index)
            if not passed:
                raise RuntimeError(f'{shape=}, {index=}\n{log.getvalue()}')
            checked += 1
    print(f'{rows} rows, alphabet {alphabet}: {checked} single-run families certified for all positive widths', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--four-rows', action='store_true', help='check four rows over five and six letters')
    args = parser.parse_args()
    cases = ((4, 5), (4, 6)) if args.four_rows else ((5, 4),)
    for rows, alphabet in cases:
        search(rows, alphabet)
