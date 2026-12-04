"""Search four-letter strips with height-two and height-three column runs."""

from functools import cache
from itertools import pairwise, product
from math import comb

from adaptive_width_search import verify_counterexample, weakest_newton_ratio
from column_transfer import count_by_columns
from four_letter_capped_strips import numerator_from_counts
from near_cut_search import make_runs
from near_cut_transfer import count_near_cut, endpoint_chains
from search import certified_root_count, column_runs, determinant, dimension, has_full_sign_certificate, tableau_count
from tail_jensen_search import flint_determinant
from wide_run import shape_from_runs


SAME_HEIGHT = ((1, 1, 1), (1, 1, 1), (1, 1, 0))
MIXED_HEIGHTS = ((1, 1, 1), (1, 1, 0), (1, 0, 0))


@cache
def chain_tables(height):
    """Group strict chains by the three endpoint states and by number of jumps."""
    prefixes, suffixes, chains = endpoint_chains(4, height, 1, 1)
    tables = [[[0] * 3 for _ in range(3)] for _ in range(max(map(len, chains)))]

    def group(length):
        return length if height == 2 else max(0, length - 1)

    for (p,), by_jump in zip(prefixes, chains, strict=True):
        for jumps, counts in enumerate(by_jump):
            for (s,), count in zip(suffixes, counts, strict=True):
                tables[jumps][group(p)][group(s)] += count
    return tuple(tuple(tuple(row) for row in table) for table in tables)


def count_mixed(heights, widths, stretch):
    if stretch == 0:
        return 1

    @cache
    def matrix(height, length):
        tables = chain_tables(height)
        weights = [comb(length - 1, j) for j in range(len(tables))]
        return tuple(tuple(sum(weight * table[p][s] for weight, table in zip(weights, tables, strict=True))
                           for s in range(3)) for p in range(3))

    incoming = (1, 1, 1)
    for i, (height, width) in enumerate(zip(heights, widths, strict=True)):
        rows = matrix(height, width * stretch)
        ending = tuple(sum(a * b for a, b in zip(incoming, column, strict=True)) for column in zip(*rows))
        if i + 1 < len(heights):
            interface = SAME_HEIGHT if height == heights[i + 1] else MIXED_HEIGHTS
            incoming = tuple(sum(a * b for a, b in zip(ending, column, strict=True))
                             for column in zip(*interface))
    return sum(ending)


def verify():
    assert determinant(list(map(list, MIXED_HEIGHTS))) == -1
    assert determinant(list(map(list, SAME_HEIGHT))) == 0
    comparisons = 0
    for length in range(2, 6):
        for heights in product((2, 3), repeat=length):
            if len(set(heights)) == 1 or (3, 3) in pairwise(heights):
                continue
            for widths in product((1, 2), repeat=length):
                diagram = shape_from_runs(make_runs(heights, widths, 4))
                for n in (0, 1, 2, 5):
                    count = count_mixed(heights, widths, n)
                    assert count == tableau_count(*diagram, 4, n, flint_determinant)
                    assert count == count_by_columns(*diagram, 4, n)
                    assert count == count_near_cut(heights, widths, 4, n)
                    comparisons += 1
    print(f'{comparisons} exact mixed-height count comparisons passed', flush=True)


def search():
    for length in (12, 32, 64, 128):
        maximum_degree = signs = 0
        ratios = []
        for heights_pattern, widths_pattern in product(((2, 3), (2, 2, 3)), ((1,), (1, 2, 17), (23, 1, 1, 2))):
            heights = tuple(heights_pattern[i % len(heights_pattern)] for i in range(length))
            widths = tuple(widths_pattern[i % len(widths_pattern)] for i in range(length))
            runs = make_runs(heights, widths, 4)
            diagram = shape_from_runs(runs)
            assert tuple(column_runs(*diagram)) == tuple(runs)
            d = dimension(*diagram, 4)
            row = numerator_from_counts(diagram, d, lambda n: count_mixed(heights, widths, n))
            degree = len(row) - 1
            if has_full_sign_certificate(row):
                signs += 1
            elif certified_root_count(row) < degree:
                verify_counterexample(diagram, 4, row)
            maximum_degree = max(maximum_degree, degree)
            ratios.append(weakest_newton_ratio(row))
        print(f'{length} runs: {len(ratios)} complete certificates, {signs} by signs, '
              f'maximum degree {maximum_degree}, weakest Newton ratio {float(min(ratios)):.8f}', flush=True)


if __name__ == '__main__':
    verify()
    search()
