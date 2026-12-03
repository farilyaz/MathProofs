"""Search width families whose selected runs grow polynomially in one parameter."""

import argparse
from itertools import combinations

from certify_wide_run import flint_separating_points, forward_differences, scaled_value
from certify_width_geometry import coefficients, shape, template_paths, varying_degree_bound
from column_transfer import count_by_columns
from five_row_pairs import points
from search import certified_root_count, column_runs, has_full_sign_certificate, real_root_count, tableau_count
from verify_three_row_atlas import atlas_geometries


def limit_points(block):
    from flint import fmpz_poly

    differences = [fmpz_poly(row) for row in block]
    leading = differences[0]
    while len(differences) > 1:
        differences = [right - left for left, right in zip(differences, differences[1:])]
        if differences[0]:
            leading = differences[0]
    try:
        return [(p, q) for p, q, _ in flint_separating_points(list(map(int, leading.coeffs())))]
    except ValueError:
        return []


def certify(geometry, rates, dimension, paths, alphabet=4, *, fixed_widths=None, powers=None):
    fixed_widths = (1,) * len(geometry) if fixed_widths is None else fixed_widths
    powers = (1,) * len(geometry) if powers is None else powers
    variable = tuple(i for i, rate in enumerate(rates) if rate)
    squared = tuple(i for i in variable if powers[i] == 2)
    width_degree = varying_degree_bound(geometry, alphabet, variable)
    if squared:
        width_degree += varying_degree_bound(geometry, alphabet, squared)

    def widths(w):
        return tuple(rate * w**power if rate else fixed
                     for rate, power, fixed in zip(rates, powers, fixed_widths))

    def polynomial(w):
        return coefficients(geometry, alphabet, widths(w))

    fixed = []
    for span, length in paths.items():
        if all(rates[i] == 0 for i in span):
            gap = sum(fixed_widths[i] for i in span)
            fixed.append((length + gap - 1) // gap)
    degree = dimension + 1 - max([1, *fixed])

    def check(w):
        row = polynomial(w)
        if squared and has_full_sign_certificate(row):
            return
        count = certified_root_count if squared else real_root_count
        if count(row) < len(row) - 1:
            assert real_root_count(row) < len(row) - 1
            diagram = shape(geometry, widths(w))
            for n in range(dimension + 2):
                assert count_by_columns(*diagram, alphabet, n) == tableau_count(*diagram, alphabet, n)
            raise RuntimeError(f'Counterexample: {diagram}, alphabet {alphabet}, numerator {row}')

    starts = (2, 4, 8, 16, 32, 64, 128, 256, 512) if squared else (2, 4, 8, 16)
    limiting = None
    for start in starts:
        block = [polynomial(w) for w in range(start, start + width_degree + 1)]
        if any(len(row) != degree + 1 for row in block):
            continue
        if squared and limiting is None:
            limiting = limit_points(block)
        for sample in (None, start, 2 * start, 32 * start) if squared else (start, 2 * start, 32 * start):
            if sample is None:
                separators = limiting
            elif squared:
                try:
                    separators = [(p, q) for p, q, _ in flint_separating_points(polynomial(sample))]
                except ValueError:
                    check(sample)
                    continue
            else:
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
    for w in range(1, starts[-1] + 1):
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


def search_quadratic_pairs():
    diagram = (220, 220, 206, 159, 47, 47), (219, 0, 0, 0, 0, 0)
    runs = tuple(column_runs(*diagram))
    geometry = tuple((a, b) for a, b, _ in runs)
    fixed_widths = tuple(width for _, _, width in runs)
    for alphabet in (8, 9):
        dimension, paths = template_paths(geometry, alphabet)
        checked = passed = 0
        for i, j in combinations(range(len(geometry)), 2):
            rates = tuple(int(k in (i, j)) for k in range(len(geometry)))
            for faster in (i, j):
                powers = tuple(2 if k == faster else 1 for k in range(len(geometry)))
                if certify(geometry, rates, dimension, paths, alphabet, fixed_widths=fixed_widths, powers=powers):
                    passed += 1
                else:
                    print(f'Uncertified family: {alphabet=}, pair={(i, j)}, {faster=}', flush=True)
                checked += 1
        coefficients.cache_clear()
        print(f'Alphabet {alphabet}: {passed} of {checked} quadratic families certified', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--quadratic-pairs', action='store_true', help='test widths W and W squared around the close-root shape')
    modes.add_argument('--unequal', action='store_true', help='check alternating rates 1 and 2 in four-row shapes')
    args = parser.parse_args()
    if args.quadratic_pairs:
        search_quadratic_pairs()
    elif args.unequal:
        search(4, 5, 5, True)
        search(4, 6, 4, True)
    else:
        search(5, 4, 5, False)
