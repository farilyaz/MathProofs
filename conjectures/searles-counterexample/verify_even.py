"""Replay the even-dimensional family by sorting all subset sums."""


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def subset_sums(weights):
    sums = [0]
    for weight in weights:
        sums += [value + weight for value in sums]
    return sums


def check(n):
    m = n - 3
    r = 2**m
    weights = [6 << i for i in range(m)] + [r + 1, 3 * r + 2, 3 * r + 4]
    sums = subset_sums(weights)
    order = sorted(range(len(sums)), key=sums.__getitem__)
    edges = list(zip(order, order[1:]))
    if any(sums[a] >= sums[b] for a, b in edges):
        raise ValueError("subset sum collision")
    pairs = [(a, b) for a, b in edges if not a & b and sums[b] - sums[a] == 1]
    if len(pairs) != fibonacci(n + 1) + fibonacci(n - 6):
        raise ValueError(("count mismatch", n, len(pairs)))
    print(f"{n} atoms: {len(pairs)} disjoint unit gaps vs {fibonacci(n + 1)}")
    if n > 12:
        return
    for a, b in pairs:
        v = [((b >> i) & 1) - ((a >> i) & 1) for i in range(n)]
        s = (a | b).bit_count()
        wall = [s * w - d for w, d in zip(weights, v)]
        flip = [(s + 1) * w - d for w, d in zip(wall, v)]
        if min(wall + flip) <= 0:
            raise ValueError("nonpositive coordinate")
        on_wall = subset_sums(wall)
        across = subset_sums(flip)
        expected = order.copy()
        reversals = 0
        for i, (u, t) in enumerate(edges):
            target = (u & ~t, t & ~u) == (a, b)
            if (on_wall[u] == on_wall[t]) != target or on_wall[u] > on_wall[t]:
                raise ValueError(("wall", n, a, b, u, t))
            if target:
                expected[i], expected[i + 1] = t, u
                reversals += 1
        if reversals != 2 ** (n - s):
            raise ValueError("missing translate")
        if any(across[u] >= across[t] for u, t in zip(expected, expected[1:])):
            raise ValueError(("flip", n, a, b))
    print(f"  All {len(pairs)} walls and flipped orders verified")


if __name__ == "__main__":
    for size in range(8, 19, 2):
        check(size)
