"""Search exact rank counts in classical permutation-pattern intervals."""

import argparse
import itertools
import json
import os
from pathlib import Path
import random
import time


def deletion_graph(top):
    """Build the distinct patterns at each rank and their one-deletion edges."""
    levels = [{} for _ in range(len(top) + 1)]
    current = {top}
    for length in range(len(top), 0, -1):
        next_level = set()
        for pattern in current:
            children = {
                tuple(value - (value > removed) for value in pattern[:i] + pattern[i + 1:])
                for i, removed in enumerate(pattern)
            }
            levels[length][pattern] = children
            next_level.update(children)
        current = next_level
    levels[0][()] = set()
    return levels


def interval_counts(levels, bottoms, rank):
    """Propagate containment of chosen bottoms by OR-ing child masks."""
    masks = {bottom: 1 << i for i, bottom in enumerate(bottoms)}
    counts = {bottom: [1] for bottom in bottoms}
    for level in levels[rank + 1:]:
        next_masks = {}
        totals = [0] * len(bottoms)
        for pattern, children in level.items():
            mask = 0
            for child in children:
                mask |= masks.get(child, 0)
            if mask:
                next_masks[pattern] = mask
            while mask:
                bit = mask & -mask
                totals[bit.bit_length() - 1] += 1
                mask ^= bit
        masks = next_masks
        for bottom, count in zip(bottoms, totals):
            counts[bottom].append(count)
    return counts


def standardize(values):
    return tuple(sum(other < value for other in values) for value in values)


def direct_counts(top, bottom):
    """Independent check by subsequence enumeration and pairwise comparisons."""
    counts = []
    for length in range(len(bottom), len(top) + 1):
        patterns = {standardize(word) for word in itertools.combinations(top, length)}
        counts.append(sum(
            any(standardize(word) == bottom for word in itertools.combinations(pattern, len(bottom)))
            for pattern in patterns
        ))
    return counts


def valley(counts):
    previous_drop = None
    for rank, (left, right) in enumerate(zip(counts, counts[1:])):
        if right < left:
            previous_drop = rank
        elif right > left and previous_drop is not None:
            return previous_drop, rank
    return None


def verify_controls():
    if valley([1, 4, 3, 3, 4, 1]) != (1, 3) or valley([1, 4, 4, 3, 1]) is not None:
        raise RuntimeError("Valley detector failed")
    checked = 0
    for length in range(6):
        for top in itertools.permutations(range(length)):
            levels = deletion_graph(top)
            for rank, level in enumerate(levels):
                bottoms = sorted({standardize(word) for word in itertools.combinations(top, rank)})
                if set(bottoms) != set(level):
                    raise RuntimeError(f"Distinct patterns disagree for {top}, rank {rank}")
                for bottom, counts in interval_counts(levels, bottoms, rank).items():
                    if counts != direct_counts(top, bottom):
                        raise RuntimeError(f"Rank counts disagree for {top}, {bottom}")
                    checked += 1
    return checked


def sampled_top(rng, length, family):
    if family == "uniform":
        return tuple(rng.sample(range(length), length))
    if family == "alternating_values":
        high = list(range(length // 2, length))
        low = list(range(length // 2))
        rng.shuffle(high)
        rng.shuffle(low)
        pairs = itertools.zip_longest(high, low)
        return tuple(value for pair in pairs for value in pair if value is not None)
    num_cuts = rng.randint(2, min(6, length - 1))
    cuts = [0, *sorted(rng.sample(range(1, length), num_cuts)), length]
    blocks = [list(range(start, end)) for start, end in zip(cuts, cuts[1:])]
    if family == "mixed_monotone_blocks":
        for block in blocks:
            if rng.randrange(2):
                block.reverse()
    else:
        for block in blocks:
            rng.shuffle(block)
    rng.shuffle(blocks)
    return tuple(itertools.chain.from_iterable(blocks))


def inspect_top(top, rng=None, bottoms_per_rank=6):
    levels = deletion_graph(top)
    checked = 0
    for rank, level in enumerate(levels):
        bottoms = sorted(level)
        if rng is not None and len(bottoms) > bottoms_per_rank:
            bottoms = rng.sample(bottoms, bottoms_per_rank)
        for bottom, counts in interval_counts(levels, bottoms, rank).items():
            checked += 1
            edges = valley(counts)
            if edges is not None:
                if counts != direct_counts(top, bottom):
                    raise RuntimeError(f"Candidate failed independent replay for {top}, {bottom}")
                return checked, {
                    "top": [value + 1 for value in top],
                    "bottom": [value + 1 for value in bottom],
                    "rank_counts": counts,
                    "drop_from_length": rank + edges[0],
                    "rise_from_length": rank + edges[1],
                }
    return checked, None


def search(args, results):
    for length in range(args.exhaustive_max + 1):
        row = {"hosts": 0, "intervals": 0}
        results["exhaustive_by_length"][length] = row
        for top in itertools.permutations(range(length)):
            count, certificate = inspect_top(top)
            row["hosts"] += 1
            row["intervals"] += count
            if certificate is not None:
                return certificate

    rng = random.Random(args.seed)
    for family in ("uniform", "alternating_values", "mixed_monotone_blocks", "shuffled_blocks"):
        row = {"hosts": 0, "intervals": 0}
        results["sampled_by_family"][family] = row
        for _ in range(args.samples_per_family):
            length = rng.randint(results["sample_min_length"], args.sample_max)
            top = sampled_top(rng, length, family)
            count, certificate = inspect_top(top, rng, args.bottoms_per_rank)
            row["hosts"] += 1
            row["intervals"] += count
            if certificate is not None:
                return certificate
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exhaustive-max", type=int, default=8)
    parser.add_argument("--sample-max", type=int, default=16)
    parser.add_argument("--samples-per-family", type=int, default=200)
    parser.add_argument("--bottoms-per-rank", type=int, default=6)
    parser.add_argument("--seed", type=int, default=20261127)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("results.json"))
    args = parser.parse_args()
    if (args.exhaustive_max < 0 or args.samples_per_family < 0 or args.bottoms_per_rank < 1
            or args.samples_per_family and args.sample_max < max(4, args.exhaustive_max + 1)):
        parser.error("Invalid search bounds")
    os.nice(19)
    wall_start, cpu_start = time.perf_counter(), time.process_time()
    results = {
        "workers": 1,
        "logical_cpus": os.cpu_count(),
        "seed": args.seed,
        "exhaustive_by_length": {},
        "sampled_by_family": {},
        "sample_min_length": max(4, args.exhaustive_max + 1),
        "sample_max_length": args.sample_max,
        "sample_bottoms_per_rank": args.bottoms_per_rank,
        "independent_control_intervals": verify_controls(),
    }
    certificate = search(args, results)
    if certificate is None:
        results["status"] = "no_counterexample_in_completed_search"
    else:
        results["status"] = "independently_reproduced_counterexample"
        results["certificate"] = certificate
    results["wall_seconds"] = time.perf_counter() - wall_start
    results["cpu_seconds"] = time.process_time() - cpu_start
    output = json.dumps(results, indent=2) + "\n"
    args.output.write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
