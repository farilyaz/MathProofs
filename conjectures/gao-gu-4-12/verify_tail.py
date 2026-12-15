"""Exact certificate for the n >= 4 variant of Gao–Gu 4.12, standard Python."""

from math import comb

MOD = 2**18
K = 93
# n -> (weighted count modulo MOD, Catalan number modulo MOD, adjusted valuation)
EXPECTED = {7: (197037, 429, 13), 8: (63886, 1430, 2), 2055: (91470, 222542, 13)}


def by_walk(n):
    """Sum weighted prefixes that can still return to zero in the steps left."""
    weights = [pow(2 * h + 1, 2 * K, MOD) for h in range(n)]
    row = [1]
    for step in range(1, 2 * n + 1):
        new = [0] * (min(step, 2 * n - step) + 1)
        for h in range(step % 2, len(new), 2):
            down = row[h + 1] if h + 1 < len(row) else 0
            up = row[h - 1] * weights[h - 1] if h else 0
            new[h] = (down + up) % MOD
        row = new
    return row[0]


def by_fraction(n):
    """Build continuants from the height cutoff down, then divide at z=0."""
    next_one, next_two = [1], [1]
    for h in reversed(range(n)):
        weight = (2 * h + 1) ** (2 * K) % MOD
        current = next_one + [0] * (len(next_two) + 1 - len(next_one))
        for i, value in enumerate(next_two, 1):
            current[i] = (current[i] - weight * value) % MOD
        next_one, next_two = current, next_one

    denominator, numerator = next_one, next_two
    series = []
    for i in range(n + 1):
        target = numerator[i] if i < len(numerator) else 0
        known = sum(
            denominator[j] * series[i - j]
            for j in range(1, min(i + 1, len(denominator)))
        )
        series.append((target - known) % MOD)
    return series


def main():
    series = by_fraction(max(EXPECTED))
    for n, expected in EXPECTED.items():
        weighted = by_walk(n)
        catalan = (comb(2 * n, n) // (n + 1)) % MOD
        residue = (weighted - catalan) % MOD
        if not residue or series[n] != weighted:
            raise ArithmeticError((n, weighted, series[n], residue))
        valuation = (residue & -residue).bit_length() - 1
        adjusted = valuation - n.bit_count()
        if (weighted, catalan, adjusted) != expected:
            raise ArithmeticError((n, weighted, catalan, adjusted))
        print(f"n={n}  L={weighted}  C={catalan}  v2={valuation}  adjusted={adjusted}")

    # Of two consecutive integers minus alpha, exactly one is odd.
    c = min(EXPECTED[7][2], EXPECTED[8][2])
    # Each exact valuation fixes alpha modulo the NEXT power of two.
    residues = []
    for n in (7, 2055):
        power = 1 << (EXPECTED[n][2] - c)
        residues.append((n + power) % (2 * power))
    if c != 2 or residues != [2055, 7]:
        raise ArithmeticError((c, residues))
    print("Incompatible residues for alpha modulo 4096:", *residues)


if __name__ == "__main__":
    main()
