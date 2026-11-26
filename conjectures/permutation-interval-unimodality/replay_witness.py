"""Replay and vary the published direct-sum witness using exact arithmetic."""

from itertools import product
import json
from math import comb
import os
from pathlib import Path
from random import Random
import runpy

from search import deletion_graph, interval_counts


HERE = Path(__file__).resolve().parent
composition = runpy.run_path(str(HERE.parent / "composition-ideal-unimodality" / "search.py"))


def pointed_downset(layers, count_words):
    downset = count_words(layers)
    pointed = [0, *downset]
    for rank, coefficient in enumerate(downset):
        pointed[rank] += coefficient
    pointed[1] -= 1
    pointed[2] -= 1
    return pointed


def coefficient_parts(short_layers, count_words):
    # The long pointed block has the same number of layers, all of size two.
    f_long = pointed_downset((2,) * len(short_layers), count_words)
    f_short = pointed_downset(short_layers, count_words)
    free_layers = short_layers.count(1)
    correction = [0] * len(f_long)
    for degree, coefficient in enumerate(f_short[:-1]):
        for j in range(free_layers + 1):
            correction[degree + j] += coefficient * comb(free_layers, j)
    return f_long, correction


def compact_witness():
    """Verify the smaller witness by counting layer words in closed form."""
    # The short host has 7 ones before its only two and 11 ones after it.
    def count_short_words(weight):
        only_ones = int(0 <= weight <= 19)
        with_two = sum(0 <= weight - 2 - left <= 11 for left in range(8))
        return only_ones + with_two

    # For a word of j letters, choose exactly weight - j letters of size two.
    def count_long_words(weight):
        return sum(comb(j, weight - j) for j in range(20) if 0 <= weight - j <= j)

    def pointed_coefficient(count_words, weight):
        return count_words(weight) + count_words(weight - 1) - int(weight in (1, 2))

    rows = []
    for rank in (22, 23, 24):
        f_long = pointed_coefficient(count_long_words, rank)
        correction = sum(
            pointed_coefficient(count_short_words, i) * comb(18, rank - i)
            for i in range(21) if 0 <= rank - i <= 18
        )
        rows.append({"relative_rank": rank, "f_long": f_long, "correction": correction,
                     "interval_size": 9 * f_long + correction})
    counts = [row["interval_size"] for row in rows]
    if counts != [4779709, 4778890, 4786406]:
        raise RuntimeError("Smaller witness failed closed-form replay")
    return rows


def literal_pointed(layers):
    pattern = [sum(layers)]
    start = 0
    for size in layers:
        pattern.extend(range(start + size - 1, start - 1, -1))
        start += size
    return tuple(pattern)


def direct_sum(left, right):
    return left + tuple(value + len(left) for value in right)


def rank_counts(f_long, correction, copies):
    interior = [copies * a + b for a, b in zip(f_long[1:-1], correction[1:-1])]
    return [1, *interior, 1]


def small_controls():
    checks = 0
    for length in (2, 3):
        for layers in product((1, 2), repeat=length):
            if len(set(layers)) < 2:
                continue
            a, p = literal_pointed(layers), literal_pointed((2,) * length)
            bottom, top = a, direct_sum(a, p)
            f_long, correction = coefficient_parts(layers, composition["ranks_by_last_letter"])
            for copies in range(1, 4):
                levels = deletion_graph(top)
                exact = interval_counts(levels, [bottom], len(bottom))[bottom]
                if rank_counts(f_long, correction, copies) != exact:
                    raise RuntimeError(f"Literal rank count disagrees for {layers}, {copies}")
                checks += 1
                bottom, top = top, direct_sum(top, p)
    return checks


def smallest_multiplier(left_slope, left_offset, right_slope, right_offset):
    """Find the first positive integer satisfying both strict inequalities."""
    minimum, maximum = 1, None
    for slope, offset in ((left_slope, left_offset), (right_slope, right_offset)):
        if slope > 0:
            minimum = max(minimum, -offset // slope + 1)
        elif slope < 0:
            limit = (offset - 1) // -slope
            maximum = limit if maximum is None else min(limit, maximum)
        elif offset <= 0:
            return None
    if maximum is None or minimum <= maximum:
        return minimum
    return None


def candidate_at(layers, copies, counts, rank):
    bottom_length = 1 + sum(layers) + (copies - 1) * (1 + 2 * len(layers))
    return {
        "short_layer_sizes": layers,
        "long_layer_count": len(layers),
        "long_copies_in_top": copies,
        "bottom_length": bottom_length,
        "top_length": bottom_length + 1 + 2 * len(layers),
        "relative_ranks": [rank - 1, rank, rank + 1],
        "rank_counts": counts[rank - 1:rank + 2],
    }


def search_hosts(seed):
    rng = Random(seed)
    for size in range(4, 41):
        for period in range(2, min(size, 7) + 1):
            for block in product((1, 2), repeat=period):
                if len(set(block)) == 2:
                    yield (block * size)[:size]
        for _ in range(140):
            yield tuple(rng.choices((1, 2), weights=(rng.randrange(1, 12), 5), k=size))


def main():
    os.nice(19)
    controls = small_controls()
    original_layers = (1, 1, 1, 2) * 8 + (1,)
    original_counts = rank_counts(
        *coefficient_parts(original_layers, composition["ranks_by_last_letter"]), 1628
    )
    original = candidate_at(original_layers, 1628, original_counts, 45)
    expected = [8598793292661, 8598464986146, 8599053474845]
    if original["rank_counts"] != expected:
        raise RuntimeError("Published witness replay failed")

    seed = 20261127
    best = original
    seen = set()
    for layers in search_hosts(seed):
        if layers in seen or len(set(layers)) < 2:
            continue
        seen.add(layers)
        f, g = coefficient_parts(layers, composition["ranks"])
        for rank in range(2, len(f) - 2):
            copies = smallest_multiplier(
                f[rank - 1] - f[rank], g[rank - 1] - g[rank],
                f[rank + 1] - f[rank], g[rank + 1] - g[rank],
            )
            if copies is None:
                continue
            top_length = 1 + sum(layers) + copies * (1 + 2 * len(layers))
            if top_length < best["top_length"]:
                counts = rank_counts(
                    *coefficient_parts(layers, composition["ranks_by_last_letter"]), copies
                )
                left, center, right = counts[rank - 1:rank + 2]
                if not center < min(left, right):
                    raise RuntimeError("Candidate failed independent coefficient replay")
                best = candidate_at(layers, copies, counts, rank)

    data = {
        "literal_small_interval_controls": controls,
        "seed": seed,
        "distinct_short_layer_words_searched": len(seen),
        "published_counterexample": original,
        "shortest_in_local_search": best,
        "compact_witness_closed_form": compact_witness(),
    }
    output = json.dumps(data, indent=2) + "\n"
    (HERE / "witness_results.json").write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
