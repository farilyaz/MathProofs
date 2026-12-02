"""Search width families whose selected runs grow linearly in a common parameter."""

import argparse
from itertools import combinations

from certify_wide_run import forward_differences, scaled_value
from certify_width_geometry import coefficients, shape, template_paths
from column_transfer import count_by_columns
from five_row_pairs import points
from search import real_root_count, tableau_count
from verify_three_row_atlas import atlas_geometries


def certify(geometry, rates, dimension, paths, alphabet=4):
    def widths(w):
        return tuple(rate * w if rate else 1 for rate in rates)

    def polynomial(w):
        return coefficients(geometry, alphabet, widths(w))

    fixed = [(length + len(span) - 1) // len(span) for span, length in paths.items()
             if all(rates[i] == 0 for i in span)]
    degree = dimension + 1 - max([1, *fixed])
    def check(w):
        row = polynomial(w)
        if real_root_count(row) < len(row) - 1:
            diagram = shape(geometry, widths(w))
            for n in range(dimension + 2):
                assert count_by_columns(*diagram, alphabet, n) == tableau_count(*diagram, alphabet, n)
            raise RuntimeError(f'Counterexample: {diagram}, alphabet {alphabet}, numerator {row}')

    for start in (2, 4, 8, 16):
        block = [polynomial(w) for w in range(start, start + dimension + 1)]
        if any(len(row) != degree + 1 for row in block):
            continue
        for sample in (start, 2 * start, 32 * start):
            separators = points(polynomial(sample))
            if len(separators) != degree - 1 or any(q <= 0 or p >= 0 for p, q in separators):
                continue
            if any(p * s >= r * q for (p, q),(r, s) in zip(separators,separators[1:])):
                continue
            for i, (p, q) in enumerate(separators, 1):
                sign = (-1) ** (degree - i)
                values = [sign * scaled_value(row, p, q) for row in block]
                if values[0] <= 0 or min(forward_differences(values)) < 0:
                    break
            else:
                for w in range(1, start):
                    check(w)
                return True
    for w in range(1, 17):
        check(w)
    return False


def search(rows, alphabet, minimum_runs, unequal):
    passed = attempted = 0
    for geometry in atlas_geometries(rows, alphabet):
        dimension, paths = template_paths(geometry, alphabet)
        for size in range(minimum_runs, len(geometry) + 1):
            for axes in combinations(range(len(geometry)), size):
                for phase in range(2 if unequal else 1):
                    rates = [0] * len(geometry)
                    for i, axis in enumerate(axes):
                        rates[axis] = 1 + (i + phase) % 2 if unequal else 1
                    if certify(geometry, rates, dimension, paths, alphabet):
                        passed += 1
                    else:
                        print(f'Uncertified family: {geometry=}, {rates=}', flush=True)
                    attempted += 1
        coefficients.cache_clear()
    print(f'{rows} rows, alphabet {alphabet}: {passed} of {attempted} families certified', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--unequal', action='store_true', help='check alternating rates 1 and 2 in four-row shapes')
    if parser.parse_args().unequal:
        search(4, 5, 5, True)
        search(4, 6, 4, True)
    else:
        search(5, 4, 5, False)
