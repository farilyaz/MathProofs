"""Certify each single varying run in the five-row four-letter geometries."""

from contextlib import redirect_stdout
from io import StringIO

from certify_wide_run import certify
from verify_three_row_atlas import atlas_geometries
from wide_run import shape_from_runs


def search():
    checked = 0
    for geometry in atlas_geometries(5, 4):
        shape = shape_from_runs([(top, bottom, 1) for top, bottom in geometry])
        for index in range(len(geometry)):
            log = StringIO()
            with redirect_stdout(log):
                passed = certify(*shape, 4, index)
            if not passed:
                raise RuntimeError(f'{shape=}, {index=}\n{log.getvalue()}')
            checked += 1
    print(f'{checked} single-run families certified for all positive widths')


if __name__ == '__main__':
    search()
