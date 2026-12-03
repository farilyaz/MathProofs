"""Count tableaux across near-product interfaces using extremal endpoint lengths."""

from functools import cache
from itertools import combinations
from math import comb

from column_transfer import precedes


@cache
def endpoint_chains(alphabet, height, incoming_depth, outgoing_depth):
    """Tabulate strict column chains grouped by endpoint profiles."""
    # Reverse-complement turns chains around and exchanges the endpoint profiles.
    if incoming_depth > outgoing_depth:
        prefixes, suffixes, kernel = endpoint_chains(alphabet, height, outgoing_depth, incoming_depth)
        last_order = max(map(len, kernel))
        transposed = tuple(
            tuple(tuple(chain[j][i] if j < len(chain) else 0 for chain in kernel)
                  for j in range(last_order))
            for i in range(len(suffixes))
        )
        return suffixes, prefixes, transposed

    fillings = list(combinations(range(1, alphabet + 1), height))
    prefixes = [tuple(sum(value - i <= e for i, value in enumerate(column, 1))
                      for e in range(incoming_depth)) for column in fillings]
    suffixes = [tuple(sum(alphabet - height + i - value <= e for i, value in enumerate(column, 1))
                      for e in range(outgoing_depth)) for column in fillings]
    prefix_states = sorted(set(prefixes))
    suffix_states = sorted(set(suffixes))
    suffix_index = {state: i for i, state in enumerate(suffix_states)}
    predecessors = [[j for j, left in enumerate(fillings[:i]) if precedes(left, right, 0, 0)]
                    for i, right in enumerate(fillings)]
    kernel = []
    for prefix in prefix_states:
        counts = [int(state == prefix) for state in prefixes]
        by_jump = []
        while any(counts):
            row = [0] * len(suffix_states)
            for state, count in zip(suffixes, counts):
                row[suffix_index[state]] += count
            by_jump.append(tuple(row))
            counts = [sum(counts[j] for j in choices) for choices in predecessors]
        kernel.append(tuple(by_jump))
    return tuple(prefix_states), tuple(suffix_states), tuple(kernel)


@cache
def compatible_indices(alphabet, deficit, previous_height, height, left_depth, right_depth):
    _, left_suffixes, _ = endpoint_chains(alphabet, previous_height, left_depth, deficit)
    right_prefixes, _, _ = endpoint_chains(alphabet, height, deficit, right_depth)
    distance = alphabet - deficit
    return [tuple(i for i, suffix in enumerate(left_suffixes)
                  if all(s + p <= distance for s, p in zip(suffix, reversed(prefix))))
            for prefix in right_prefixes]


@cache
def flint_kernel(alphabet, height, incoming_depth, outgoing_depth):
    from flint import fmpz_mat

    prefixes, suffixes, kernel = endpoint_chains(alphabet, height, incoming_depth, outgoing_depth)
    order = max(map(len, kernel))
    return fmpz_mat([
        [chains[j][s] if j < len(chains) else 0
         for chains in kernel for s in range(len(suffixes))]
        for j in range(order)
    ]), len(prefixes), len(suffixes)


def count_near_cut(heights, widths, alphabet, stretch, deficit=1, *, flint=False, gaps=None):
    """Count a strip with adjacent distances equal to k minus the corresponding gaps."""
    gaps = (deficit,) * (len(heights) - 1) if gaps is None else gaps
    assert len(gaps) == len(heights) - 1
    depths = (0, *gaps, 0)
    if stretch == 0:
        return 1

    if flint:
        from flint import fmpz_mat

    @cache
    def transfer(height, length, left, right):
        if flint:
            kernel, n_prefixes, n_suffixes = flint_kernel(alphabet, height, left, right)
            weights = fmpz_mat([[comb(length - 1, j) for j in range(kernel.nrows())]])
            return fmpz_mat(n_prefixes, n_suffixes, (weights * kernel).entries())
        _, suffix_states, kernel = endpoint_chains(alphabet, height, left, right)
        weights = [comb(length - 1, j) for j in range(max(map(len, kernel)))]
        return [[sum(weight * row[suffix] for weight, row in zip(weights, chains))
                 for suffix in range(len(suffix_states))]
                for chains in kernel]

    previous_height = None
    previous = [1]
    for i, (height, width) in enumerate(zip(heights, widths, strict=True)):
        left, right = depths[i:i + 2]
        matrix = transfer(height, width * stretch, left, right)
        if previous_height is None:
            incoming = [1] * (matrix.nrows() if flint else len(matrix))
        else:
            incoming = [sum(previous[i] for i in allowed)
                        for allowed in compatible_indices(alphabet, left, previous_height, height, depths[i - 1], right)]
        if flint:
            previous = (fmpz_mat([incoming]) * matrix).entries()
        else:
            previous = [sum(count * value for count, value in zip(incoming, column))
                        for column in zip(*matrix)]
        previous_height = height
    return int(sum(previous))
