"""Exact search for a nonreal-rooted mixture across one semiorder deletion."""

import argparse
import fcntl
from fractions import Fraction
from functools import cache
from itertools import pairwise, permutations
import json
from pathlib import Path
from random import Random
import signal
import sys
from time import monotonic, process_time, sleep


# Reuse the multiplicity-aware integer Sturm implementation.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skew-schur-ehrhart"))
from search import real_root_count


MIXTURES = tuple(map(Fraction, ("0", "1", "1/10", "1/4", "1/2", "3/4", "9/10")))
POINTS = tuple(-Fraction(8 + j, 8) * Fraction(2) ** e
               for e in range(-20, 21) for j in range(8))
SEED = 720261205


def starts(reach):
    """Construct increasing rational left endpoints with the specified reach."""
    n = len(reach)
    if any(not i <= end < n for i, end in enumerate(reach)) or any(
        a > b for a, b in pairwise(reach)
    ):
        raise ValueError("invalid nondecreasing reach")
    endpoints = []
    comparable = 0
    for j in range(n):
        while comparable < j and reach[comparable] < j:
            comparable += 1
        lower = endpoints[-1] if j else Fraction(-1)
        if comparable:
            lower = max(lower, endpoints[comparable - 1] + 1)
        upper = endpoints[comparable] + 1 if comparable < j else lower + 2
        if lower >= upper:
            raise RuntimeError("unit interval construction failed")
        endpoints.append((lower + upper) / 2)
    return tuple(endpoints)


def extension_row(reach):
    """Independent dynamic program over order ideals and the last label."""
    n = len(reach)
    predecessors = [sum(1 << i for i in range(j) if reach[i] < j) for j in range(n)]

    @cache
    def finish(remaining, last):
        if not remaining:
            return (1,)
        row = []
        choices = remaining
        while choices:
            bit = choices & -choices
            choices ^= bit
            j = bit.bit_length() - 1
            if predecessors[j] & remaining:
                continue
            add_shifted(row, finish(remaining ^ bit, j), int(last > j))
        return tuple(row)

    return finish((1 << n) - 1, -1)


def add_shifted(row, summand, shift, scale=1):
    row.extend([0] * max(0, len(summand) + shift - len(row)))
    for index, count in enumerate(summand, shift):
        row[index] += scale * count


@cache
def block_weights(size):
    if size == 1:
        return (1,)
    if size == 2:
        return (0, 1)
    previous = block_weights(size - 1)[1:]
    return (0, *(sum(
        scale * previous[i] for i, scale in ((k, k + 1), (k - 1, size - 1 - k))
        if 0 <= i < len(previous)
    ) for k in range(size - 1)))


def clique_row(reach):
    """Sum the weighted clique partitions of the incomparability graph."""
    neighbors = [(1 << (end + 1)) - (1 << (i + 1)) for i, end in enumerate(reach)]

    @cache
    def row_for(mask):
        if not mask:
            return (1,)
        first = mask & -mask
        rest = mask ^ first
        compatible = rest & neighbors[first.bit_length() - 1]
        row = list(row_for(rest))
        subset = compatible
        while subset:
            remainder = row_for(rest ^ subset)
            for shift, weight in enumerate(block_weights(1 + subset.bit_count())):
                if weight:
                    add_shifted(row, remainder, shift, weight)
            subset = (subset - 1) & compatible
        return tuple(row)

    return row_for((1 << len(reach)) - 1)


def mix(first, second, weight):
    p, q = weight.numerator, weight.denominator
    row = []
    add_shifted(row, first, 0, q - p)
    add_shifted(row, second, 0, p)
    while len(row) > 1 and not row[-1]:
        row.pop()
    return row


def value_sign(row, point):
    p, q = point.numerator, point.denominator
    value = row[-1]
    scale = q
    for coefficient in reversed(row[:-1]):
        value = value * p + coefficient * scale
        scale *= q
    return (value > 0) - (value < 0)


def compatibility_points(first, second):
    """Find common rational sign intervals sufficient for every convex mixture."""
    degree = max(len(first), len(second)) - 1
    if degree <= 1:
        return ()
    if abs(len(first) - len(second)) > 1:
        return None
    points = []
    expected = -1
    for point in POINTS:
        if value_sign(first, point) == expected == value_sign(second, point):
            points.append(point)
            if len(points) == degree - 1:
                return tuple(points)
            expected = -expected
    return None


def candidate(index):
    rng = Random(SEED + index)
    n = 11 + (index // 32) % 4
    width = (2, 3, 4, 6, n)[index % 5]
    while True:
        reach = []
        for i in range(n):
            reach.append(rng.randint(max(i, reach[-1] if reach else i), min(n - 1, i + width - 1)))
        greatest_clique = max(end - i + 1 for i, end in enumerate(reach))
        deletions = [i for i in range(n - 1) if reach[i] < reach[i + 1]
                     and (greatest_clique > 2 or reach[i] + 2 - i > 2)]
        if deletions:
            break
    i = rng.choice(deletions)
    other = reach[:]
    other[i] += 1
    return tuple(reach), tuple(other)


def relations(endpoints):
    return {(i, j) for j, b in enumerate(endpoints) for i, a in enumerate(endpoints[:j]) if a + 1 < b}


def replay(first, second, weight):
    the_starts, other_starts = starts(first), starts(second)
    rel, other_rel = relations(the_starts), relations(other_starts)
    expected = {(i, j) for i, end in enumerate(first) for j in range(end + 1, len(first))}
    other_expected = {(i, j) for i, end in enumerate(second) for j in range(end + 1, len(second))}
    if rel != expected or other_rel != other_expected or len(rel - other_rel) != 1 or other_rel - rel:
        raise ValueError("pair does not encode exactly one deletion")
    rows = tuple(extension_row(reach) for reach in (first, second))
    if rows != tuple(clique_row(reach) for reach in (first, second)):
        raise ValueError("independent descent counts disagree")
    coefficients = mix(*rows, weight)
    roots = real_root_count(coefficients)
    if roots == len(coefficients) - 1:
        raise ValueError("the proposed witness has no nonreal root")
    return {"first_reach": first, "second_reach": second,
            "left_endpoints": [list(map(str, points)) for points in (the_starts, other_starts)],
            "deleted": next(iter(rel - other_rel)), "weight": str(weight), "rows": rows,
            "scaled_mixture": coefficients, "real_roots": roots}


def check(first, second):
    rows = tuple(clique_row(reach) for reach in (first, second))
    if compatibility_points(*rows) is not None:
        return True, 0, None
    for checked, weight in enumerate(MIXTURES, 1):
        polynomial = mix(*rows, weight)
        if real_root_count(polynomial) < len(polynomial) - 1:
            return False, checked, replay(first, second, weight)
    return False, len(MIXTURES), None


def all_reaches(n, prefix=()):
    if len(prefix) == n:
        yield prefix
        return
    for end in range(max(len(prefix), prefix[-1] if prefix else 0), n):
        yield from all_reaches(n, prefix + (end,))


def validate():
    rows = 0
    for n in range(7):
        for reach in all_reaches(n):
            rel = relations(starts(reach))
            assert rel == {(i, j) for i, end in enumerate(reach) for j in range(end + 1, n)}
            expected = [0] * max(1, n)
            for order in permutations(range(n)):
                position = {item: i for i, item in enumerate(order)}
                if all(position[i] < position[j] for i, j in rel):
                    expected[sum(a > b for a, b in pairwise(order))] += 1
            while len(expected) > 1 and expected[-1] == 0:
                expected.pop()
            assert tuple(expected) == clique_row(reach) == extension_row(reach)
            rows += 1
    assert compatibility_points((1, 2, 1), (1, 0, 1)) is None
    assert compatibility_points((1, 3, 1), (1, 4, 1)) is not None
    assert real_root_count([1, 0, 1]) == 0
    for index in range(128):
        first, second = map(starts, candidate(index))
        rel, other_rel = relations(first), relations(second)
        assert len(rel - other_rel) == 1 and not other_rel - rel
    return rows


def save(path, state):
    pending = path.with_suffix(".tmp")
    pending.write_text(json.dumps(state, indent=2) + "\n")
    pending.replace(path)


def run(path, cases, cpu_fraction):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        state = json.loads(path.read_text()) if path.exists() else {
            "seed": SEED, "next_index": 0, "all_mixtures_certified": 0,
            "sampled_mixture_counts": 0, "bands": {}, "witness": None,
        }
        if state["seed"] != SEED:
            raise ValueError("checkpoint seed differs")
        if state["witness"]:
            return
        stopping = False

        def stop(_signum, _frame):
            nonlocal stopping
            stopping = True

        signal.signal(signal.SIGTERM, stop)
        signal.signal(signal.SIGINT, stop)
        limit = None if cases is None else state["next_index"] + cases
        slice_cpu, slice_wall = process_time(), monotonic()
        while not stopping and (limit is None or state["next_index"] < limit):
            index = state["next_index"]
            pair = candidate(index)
            certified, mixtures, witness = check(*pair)
            size = str(len(pair[0]))
            band = state["bands"].setdefault(size, {"pairs": 0, "all_mixtures_certified": 0})
            band["pairs"] += 1
            band["all_mixtures_certified"] += certified
            state["next_index"] += 1
            state["all_mixtures_certified"] += certified
            state["sampled_mixture_counts"] += mixtures
            state["witness"] = witness
            if witness or state["next_index"] % 8 == 0:
                save(path, state)
            if witness:
                print("Verified counterexample", flush=True)
                break
            used = process_time() - slice_cpu
            if used >= 0.01:
                delay = used / cpu_fraction - (monotonic() - slice_wall)
                if delay > 0 and not stopping:
                    sleep(delay)
                slice_cpu, slice_wall = process_time(), monotonic()
        save(path, state)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state", type=Path)
    parser.add_argument("--cases", type=int)
    parser.add_argument("--cpu-percent", type=float, default=2.0)
    parser.add_argument("--validate", action="store_true")
    parser.add_argument("--replay", type=Path)
    args = parser.parse_args()
    if args.validate:
        print(f"Three methods agreed on {validate()} semiorders.")
    elif args.replay:
        saved = json.loads(args.replay.read_text())
        witness = saved.get("witness", saved)
        replayed = replay(witness["first_reach"], witness["second_reach"], Fraction(witness["weight"]))
        if json.loads(json.dumps(replayed)) != witness:
            raise ValueError("witness differs on replay")
        print("Verified counterexample")
    elif args.state and 0 < args.cpu_percent <= 3 and (args.cases is None or args.cases > 0):
        run(args.state, args.cases, args.cpu_percent / 100)
    else:
        parser.error("specify --state and a positive CPU allowance no greater than 3%")


if __name__ == "__main__":
    main()
