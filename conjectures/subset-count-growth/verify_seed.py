"""Integer base cases for the two growth results on OEIS A400093."""

SEED = 141
LIMIT = 20_000


def verify():
    # p[r] counts subsets of the indices inserted so far with sum r.
    p = [1]
    weights = [0]  # one-based
    for i in range(1, SEED + 1):
        w = i if i <= 3 else p[i]
        if not 1 <= w <= len(p):
            raise ArithmeticError(("subset coverage", i, w))
        weights.append(w)
        p = [a + b for a, b in zip(p + [0] * w, [0] * w + p)]

    total = len(p) - 1
    if (total, weights[78], weights[141]) != (569927, 1972, 19941):
        raise ArithmeticError("unexpected seed")

    # Every later weight through LIMIT is above LIMIT and drops out.
    for i in range(SEED + 1, LIMIT + 1):
        if p[i] <= LIMIT:
            raise ArithmeticError(("truncation", i, p[i]))
        weights.append(p[i])
    for i in range(8, LIMIT + 1):
        if weights[i] <= i:
            raise ArithmeticError(("linear bound", i))
        if i > 78 and 20 * weights[i] > 21 * weights[i - 1]:
            raise ArithmeticError(("ratio", i))

    # The value at r=-1 is -20. At r=total the slack is 21.
    low = -20
    margin = None
    for r in range(total):
        slack = 21 * p[r] - 20 * p[r + 1]
        if r < 100:
            low = min(low, slack)
        else:
            bound = 230 * max(0, min(r, total - 1 - r) - SEED)
            gap = slack - bound
            margin = gap if margin is None else min(margin, gap)
    if low < -230 or margin is None or margin < 0:
        raise ArithmeticError((low, margin))
    print(
        f"Seed degree {total}, minimum low slack {low}, minimum interior margin {margin}"
    )
    print(f"Linear bound from 8 and consecutive ratio bound from 78 through {LIMIT}")


if __name__ == "__main__":
    verify()
