"""Directly check the witnesses for the cardinality-layer search."""

from csv import DictReader
from itertools import pairwise
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path


def subset_order(weights):
    sums = [
        sum(weight for i, weight in enumerate(weights) if mask & (1 << i))
        for mask in range(1 << len(weights))
    ]
    assert len(set(sums)) == len(sums)
    return sorted(range(len(sums)), key=sums.__getitem__)


def translates(left, right, full):
    available = full ^ (left | right)
    common = available
    while True:
        yield left | common, right | common
        if common == 0:
            return
        common = (common - 1) & available


def check(weights, expected_flips, expected_disjoint=None):
    assert min(weights) > 0
    order = subset_order(weights)
    sizes = [mask.bit_count() for mask in order]
    assert sizes == sorted(sizes)
    edges = set(pairwise(order))
    disjoint_edges = [(a, b) for a, b in edges if a & b == 0]
    flippable = {
        (a, b) for a, b in disjoint_edges
        if all(edge in edges for edge in translates(a, b, len(order) - 1))
    }
    assert len(flippable) == expected_flips
    if expected_disjoint is not None:
        assert len(disjoint_edges) == expected_disjoint
    return order, flippable


def flipped_order(order, pair):
    ranks = {mask: i for i, mask in enumerate(order)}
    flipped = order[:]
    for left, right in translates(*pair, len(order) - 1):
        i, j = ranks[left], ranks[right]
        assert j == i + 1
        flipped[i], flipped[j] = flipped[j], flipped[i]
    return flipped


def verify_representations(order, expected_pairs, representations):
    checked = set()
    for pair, weights in representations:
        assert min(weights) > 0 and pair in expected_pairs and pair not in checked
        assert subset_order(weights) == flipped_order(order, pair)
        checked.add(pair)
    assert checked == expected_pairs


def verify_seven_facets(order, flippable):
    with Path(__file__).with_name("layered-seven-witnesses.csv").open(newline="") as stream:
        rows = list(DictReader(stream))
    representations = [
        ((int(row["left_mask"]), int(row["right_mask"])),
         [int(row[f"w{i}"]) for i in range(1, 8)])
        for row in rows
    ]
    verify_representations(order, flippable, representations)


def verify_eight_facets():
    path = Path(__file__).with_name("layered-eight-facets.json")
    cases = loads(path.read_text())
    seen = set()
    witnesses_checked = False
    for case in cases:
        assert len(case["weights"]) == 8
        order, flippable = check(case["weights"], 21)
        signature = tuple(order)
        assert signature not in seen
        seen.add(signature)
        pair = tuple(case["blocked_pair"])
        assert pair in flippable and (0, 1) not in flippable
        edges = set(pairwise(flipped_order(order, pair)))
        dependence = case["dependence"]
        assert dependence and all(m > 0 and (a, b) in edges for a, b, m in dependence)
        # Every listed adjacent gap would be positive in a representation.
        # The coefficients of their weighted sum are all zero.
        for i in range(8):
            assert sum(m * ((b >> i & 1) - (a >> i & 1)) for a, b, m in dependence) == 0
        if "representations" in case:
            representations = [(tuple(p), w) for p, w in case["representations"]]
            verify_representations(order, flippable - {pair}, representations)
            witnesses_checked = True
    assert len(seen) == 6
    assert witnesses_checked


def verify_divisor_example(primes, expected):
    assert list(primes) == sorted(set(primes))
    assert all(p > 1 and all(p % d for d in range(2, isqrt(p) + 1)) for p in primes)
    assert 20 * primes[-1] < 21 * primes[0]
    products = sorted(
        prod(p for i, p in enumerate(primes) if mask & (1 << i))
        for mask in range(1 << len(primes))
    )
    assert len(set(products)) == len(products)
    assert sum(gcd(a, b) == 1 for a, b in pairwise(products)) == expected


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run the certificate with assertions enabled")
    order, flippable = check((32, 44, 48, 50, 53, 56, 64), 13, 26)
    verify_seven_facets(order, flippable)
    check((68, 74, 82, 94, 98, 105, 114), 11, 30)
    check((92, 98, 109, 126, 128, 130, 140, 154), 21, 43)
    check((196, 216, 229, 238, 260, 276, 286, 316), 15, 49)
    verify_eight_facets()
    print("Verified 13 seven-weight facets, 20 eight-weight facets, and six impossible flips.")
    verify_divisor_example((11003, 11057, 11131, 11243, 11287, 11353, 11437), 30)
    verify_divisor_example((10007, 10067, 10111, 10139, 10211, 10267, 10301, 10399), 49)
    print("Verified both clustered-prime examples by integer products and gcd.")
