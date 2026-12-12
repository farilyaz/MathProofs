"""Verify the smaller-radix carry counts and endpoint certificates."""

from collections import Counter
from random import Random


def graph(initial, radix, advance):
    states = list(initial)
    indices = {state: i for i, state in enumerate(states)}
    rows = []
    for state in states:
        row = Counter()
        for digit in range(radix):
            target = advance(state, digit)
            if target is None:
                continue
            if target not in indices:
                indices[target] = len(states)
                states.append(target)
            row[indices[target]] += 1
        rows.append(row)
    return states, rows


def multiply(rows, values):
    return [sum(weight * values[i] for i, weight in row.items()) for row in rows]


def options(bits, radix):
    size = 1 << bits
    carries = (size - 1) // (radix - 1) + 1
    table = [
        [
            [(mask, out) for out in range(carries)
             if 0 <= (mask := digit + radix * out - incoming) < size]
            for incoming in range(carries)
        ]
        for digit in range(radix)
    ]
    return carries, table


def candidate_graph(bits, radix):
    carries, table = options(bits, radix)
    rules = {
        (digit, a, b): frozenset(
            (min(out_a, out_b), max(out_a, out_b))
            for first, out_a in rules_at_digit[a]
            for last, out_b in rules_at_digit[b]
            if first & last == 0 and out_a + out_b < carries
        )
        for digit, rules_at_digit in enumerate(table)
        for a in range(carries)
        for b in range(a, carries - a)
    }

    def advance(state, digit):
        target = frozenset(
            pair for a, b in state for pair in rules[digit, a, b]
        )
        return target or None

    states, rows = graph([frozenset({(0, 0)})], radix, advance)
    return rows, [sum(a == b for a, b in state) for state in states]


def ranks(keys):
    ordered = sorted(range(len(keys)), key=keys.__getitem__)
    result = [0] * len(keys)
    for value, index in enumerate(ordered):
        result[index] = value
    return tuple(result)


def endpoint_graph(bits, radix, priorities, higher_first):
    carries, table = options(bits, radix)
    empty_ranks = (0,) * carries
    initial = [
        (1 << k, 1 << (k * carries + k), empty_ranks, empty_ranks)
        for k in range(carries)
    ]

    def advance(state, digit):
        available, compatible, first_rank, last_rank = state
        new_available = 0
        first_choice, last_choice = {}, {}
        for c, rules in enumerate(table[digit]):
            valid = [(mask, out) for mask, out in rules if available >> out & 1]
            if not valid:
                continue
            new_available |= 1 << c
            if higher_first:
                first_choice[c] = min(valid, key=lambda x: (first_rank[x[1]], priorities[x[0]]))
                last_choice[c] = max(valid, key=lambda x: (last_rank[x[1]], priorities[x[0]]))
            else:
                first_choice[c] = min(valid, key=lambda x: priorities[x[0]])
                last_choice[c] = max(valid, key=lambda x: priorities[x[0]])

        new_compatible = 0
        for a, (first, out_a) in first_choice.items():
            for b, (last, out_b) in last_choice.items():
                if first & last == 0 and compatible >> (out_a * carries + out_b) & 1:
                    new_compatible |= 1 << (a * carries + b)
        if not new_compatible:
            return None

        if higher_first:
            first_keys = [(-1, -c) for c in range(carries)]
            last_keys = [(-1, -c) for c in range(carries)]
            for c, (mask, out) in first_choice.items():
                first_keys[c] = (first_rank[out], priorities[mask])
            for c, (mask, out) in last_choice.items():
                last_keys[c] = (last_rank[out], priorities[mask])
            first_rank, last_rank = ranks(first_keys), ranks(last_keys)
        return new_available, new_compatible, first_rank, last_rank

    states, rows = graph(initial, radix, advance)
    return rows, [state[1] & 1 for state in states], len(initial)


def subset_groups(bits, radix, positions):
    groups = {0: [0]}
    for i in range(positions):
        extended = {}
        for target, masks in groups.items():
            for digit in range(1 << bits):
                key = target + digit * radix**i
                new_masks = [mask | (digit << (i * bits)) for mask in masks]
                extended.setdefault(key, []).extend(new_masks)
        groups = extended
    return groups


def direct_endpoints(groups, bits, positions, priorities, higher_first):
    digits = range(positions - 1, -1, -1) if higher_first else range(positions)
    mask = (1 << bits) - 1

    def key(value):
        return tuple(priorities[(value >> (i * bits)) & mask] for i in digits)

    return sum(min(group, key=key) & max(group, key=key) == 0
               for group in groups.values())


def verify():
    if not __debug__:
        raise RuntimeError("run the certificate with assertions enabled")
    for bits, radix, scale, power, count in (
        (6, 21, 18, 3, 1848),
        (7, 43, 32, 3, 5788),
        (8, 85, 54, 3, 19444),
        (9, 102, 90, 2, 580),
    ):
        rows, values = candidate_graph(bits, radix)
        one = multiply(rows, values)
        two = multiply(rows, one)
        groups = subset_groups(bits, radix, 2)
        assert two[0] == sum(any(a & b == 0 for a in group for b in group)
                             for group in groups.values())
        for _ in range(power):
            values = multiply(rows, values)
        assert values[0] == count
        assert all(new >= scale * old for new, old in zip(multiply(rows, values), values))
        print(f"{bits} coordinates, radix {radix}: candidate count >= {count} * {scale}^(m-{power})")

    rng = Random(1100)
    for bits, radix in ((2, 3), (3, 4), (4, 7), (5, 12), (6, 21), (7, 43), (9, 102)):
        weights = [rng.randrange(-10, 11) * (1 << bits) + (1 << i) for i in range(bits)]
        scores = [0]
        for weight in weights:
            scores += [value + weight for value in scores]
        for higher_first in (False, True):
            priorities = ranks(scores)
            rows, values, starts = endpoint_graph(bits, radix, priorities, higher_first)
            for positions in range(1, min(14 // bits, 3) + 1):
                values = multiply(rows, values)
                groups = subset_groups(bits, radix, positions)
                assert sum(values[:starts]) == direct_endpoints(
                    groups, bits, positions, priorities, higher_first
                )

    for higher_first in (False, True):
        rows, values, starts = endpoint_graph(9, 102, tuple(range(512)), higher_first)
        for _ in range(2):
            values = multiply(rows, values)
        assert sum(values[:starts]) == 95
        assert all(new <= 11 * old for new, old in zip(multiply(rows, values), values))
        print(f"Radix 102, higher first = {higher_first}: endpoint count <= 95 * 11^(m-2)")


if __name__ == "__main__":
    verify()
