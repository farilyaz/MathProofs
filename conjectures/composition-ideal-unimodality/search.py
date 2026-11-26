"""Bounded exact counterexample search for composition-ideal unimodality."""

from collections import Counter
from itertools import product
import json
import os
from pathlib import Path
from random import Random
from time import monotonic, process_time


def ranks(host):
    """Count by weight using the unique greedy embedding of each word."""
    length = len(host)
    suffix_polynomials = [[1] for _ in range(length + 1)]
    weight = 0
    for first in range(length - 1, -1, -1):
        weight += host[first]
        differences = [0] * (weight + 2)
        largest = 0
        for position in range(first, length):
            part = host[position]
            if part <= largest:
                continue
            # The powers largest+1 through part all take the same transition.
            for degree, coefficient in enumerate(suffix_polynomials[position + 1]):
                differences[degree + largest + 1] += coefficient
                differences[degree + part + 1] -= coefficient
            largest = part
        current = [1]
        running = 0
        for difference in differences[1:weight + 1]:
            running += difference
            current.append(running)
        suffix_polynomials[first] = current
    return suffix_polynomials[0]


def ranks_by_distinct_words(host):
    reachable = {()}
    for part in host:
        reachable |= {word + (value,) for word in reachable for value in range(1, part + 1)}
    counts = Counter(map(sum, reachable))
    return [counts[weight] for weight in range(sum(host) + 1)]


def ranks_by_last_letter(host):
    """Recount using the latest position for each possible final letter."""
    prefix_polynomials = [[1]]
    latest = {}
    weight = 0
    for i, part in enumerate(host):
        for value in range(1, part + 1):
            latest[value] = i
        weight += part
        current = [1] + [0] * weight
        for value, position in latest.items():
            for degree, coefficient in enumerate(prefix_polynomials[position]):
                current[degree + value] += coefficient
        prefix_polynomials.append(current)
    return prefix_polynomials[-1]


def valley(counts):
    first_drop = None
    for rank, (left, right) in enumerate(zip(counts, counts[1:])):
        if left > right and first_drop is None:
            first_drop = rank
        if left < right and first_drop is not None:
            return first_drop, rank
    return None


def sample_hosts(rng, index):
    length = rng.randrange(7, 32)
    mode = index % 4
    if mode == 0:
        return tuple(rng.randrange(1, rng.choice((5, 13, 31, 101))) for _ in range(length))
    if mode == 1:
        pattern = [rng.randrange(1, 41) for _ in range(rng.randrange(2, 7))]
        return tuple(max(1, pattern[i % len(pattern)] + rng.choice((-1, 0, 0, 0, 1)))
                     for i in range(length))
    if mode == 2:
        palette = (1, 2, rng.randrange(15, 80), rng.randrange(80, 151))
        return tuple(rng.choices(palette, weights=(5, 4, 3, 1), k=length))
    values = sorted(rng.randrange(1, 51) for _ in range(length))
    for _ in range(rng.randrange(2, 6)):
        a, b = rng.sample(range(length), 2)
        values[a], values[b] = values[b], values[a]
    return tuple(values)


def main():
    cpus = os.cpu_count() or 0
    if cpus < 6:
        raise RuntimeError('Use at least six visible logical CPUs for the one-worker budget')
    os.nice(19)
    start, cpu = monotonic(), process_time()
    result = {'status': 'running', 'workers': 1, 'logical_cpus': cpus,
              'exhaustive_by_alphabet': {}, 'random_by_family': {}, 'seed': 20261127}

    def check(host, coverage):
        counts = ranks(host)
        coverage['hosts'] += 1
        if sum(host) > 34:
            coverage['hosts_above_weight_34'] += 1
        if (failure := valley(counts)) is not None:
            if counts != ranks_by_last_letter(host):
                raise ArithmeticError(f'Candidate failed independent replay for {host}')
            result.update(status='independently_reproduced_counterexample',
                          host=host, ranks=counts, valley=failure)
            return False
        return True

    try:
        controls = 0
        for length in range(6):
            for host in product(range(1, 4), repeat=length):
                direct_counts = ranks_by_distinct_words(host)
                if ranks(host) != direct_counts or ranks_by_last_letter(host) != direct_counts:
                    raise ArithmeticError(f'Independent word count disagrees for {host}')
                controls += 1
        if valley([1, 3, 2, 2, 4, 1]) != (1, 3) or valley([1, 2, 2, 1]) is not None:
            raise ArithmeticError('Valley detector controls failed')
        result['independent_controls'] = controls
        for alphabet in ((1, 2, 3), (1, 4, 10)):
            rows = {}
            result['exhaustive_by_alphabet'][','.join(map(str, alphabet))] = rows
            for length in range(7, 11):
                row = {'hosts': 0, 'hosts_above_weight_34': 0}
                rows[length] = row
                for host in product(alphabet, repeat=length):
                    if not check(host, row):
                        return
        rng = Random(result['seed'])
        for index in range(12000):
            host = sample_hosts(rng, index)
            family = str(index % 4)
            row = result['random_by_family'].setdefault(
                family, {'hosts': 0, 'hosts_above_weight_34': 0}
            )
            if not check(host, row):
                return
        result['status'] = 'no_counterexample_in_completed_search'
    finally:
        result['wall_seconds'] = monotonic() - start
        result['cpu_seconds'] = process_time() - cpu
        Path(__file__).with_name('results.json').write_text(json.dumps(result, indent=2) + '\n')
        print(result)


if __name__ == '__main__':
    main()
