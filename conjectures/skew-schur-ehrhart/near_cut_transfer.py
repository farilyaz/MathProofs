"""Count tableaux across near-product interfaces using extremal endpoint lengths."""

from functools import cache
from itertools import combinations
from math import comb

from column_transfer import precedes


@cache
def endpoint_chains(alphabet, height):
    """Tabulate strict column chains by initial prefix and final suffix lengths."""
    fillings = list(combinations(range(1, alphabet + 1), height))
    prefixes = [sum(value == i for i, value in enumerate(column, 1)) for column in fillings]
    suffixes = [sum(value == alphabet - height + i for i, value in enumerate(column, 1))
                for column in fillings]
    predecessors = [[j for j, left in enumerate(fillings[:i]) if precedes(left, right, 0, 0)]
                    for i, right in enumerate(fillings)]
    kernel = []
    for prefix in range(height + 1):
        counts = [int(value == prefix) for value in prefixes]
        by_jump = []
        while any(counts):
            row = [0] * (height + 1)
            for suffix, count in zip(suffixes, counts):
                row[suffix] += count
            by_jump.append(tuple(row))
            counts = [sum(counts[j] for j in choices) for choices in predecessors]
        kernel.append(tuple(by_jump))
    return tuple(kernel)


def count_near_cut(heights, widths, alphabet, stretch):
    """Count a strip whose adjacent bottom-minus-top distances are all alphabet minus one."""
    if stretch == 0:
        return 1

    @cache
    def transfer(height, length):
        return [[sum(comb(length - 1, j) * row[suffix] for j, row in enumerate(chain_counts))
                 for suffix in range(height + 1)]
                for chain_counts in endpoint_chains(alphabet, height)]

    previous = [1]
    for height, width in zip(heights, widths, strict=True):
        matrix = transfer(height, width * stretch)
        partial = [0]
        for value in previous:
            partial.append(partial[-1] + value)
        incoming = [partial[min(len(previous), alphabet - prefix)] for prefix in range(height + 1)]
        previous = [sum(count * row[suffix] for count, row in zip(incoming, matrix))
                    for suffix in range(height + 1)]
    return sum(previous)
