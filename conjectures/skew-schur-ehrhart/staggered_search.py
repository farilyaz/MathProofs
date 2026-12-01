"""Search staggered columns with narrow bottlenecks and uneven periodic widths."""

from itertools import pairwise, product

from column_transfer import count_by_columns
from search import certified_root_count, dimension, numerator, product_cut, real_root_count, tableau_count
from wide_run import shape_from_runs


def search():
    checked = max_degree = 0
    for height, step, length, alphabet in product((2, 3, 4), (1, 2, 3), (5, 7, 9), (5, 7, 9)):
        if step >= height or height + step >= alphabet:
            continue
        geometry = [(i * step, i * step + height) for i in reversed(range(length))]
        for pattern in product((1, 2, 7, 31), repeat=3):
            if 1 not in pattern or max(pattern) < 7:
                continue
            widths = tuple(pattern[i % 3] for i in range(length))
            if widths > widths[::-1]:
                continue
            runs = [(top, bottom, w) for (top, bottom), w in zip(geometry, widths)]
            assert all(not product_cut(a, b, alphabet) for a, b in pairwise(runs))
            shape = shape_from_runs(runs)
            h = numerator(*shape, alphabet)
            degree = len(h) - 1
            if certified_root_count(h) < degree:
                assert real_root_count(h) < degree
                for n in range(dimension(*shape, alphabet) + 2):
                    assert count_by_columns(*shape, alphabet, n) == tableau_count(*shape, alphabet, n)
                raise RuntimeError(f'Counterexample: {shape=}, {alphabet=}, {h=}')
            max_degree = max(degree, max_degree)
            checked += 1
    print(f'{checked} certified full root counts, maximum numerator degree {max_degree}')


if __name__ == '__main__':
    search()
