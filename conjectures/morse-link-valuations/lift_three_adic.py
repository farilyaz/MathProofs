"""Search the forced residue tree by jumping directly to large odd indices."""

import argparse
import json
from pathlib import Path

from verify import apply_power, continued_fraction_polynomials, cutoff, valuation, weight


def pair_matrix(height_count):
    size = (height_count + 1) // 2
    matrix = [[0] * size for _ in range(size)]
    for i in range(size):
        height = 2 * i
        if height + 1 < height_count:
            matrix[i][i] += weight(height)
        if i:
            matrix[i][i] += weight(height - 1)
            matrix[i - 1][i] = 1
        if i + 1 < size:
            matrix[i + 1][i] = weight(height) * weight(height + 1)
    return matrix


def multiply(left, right, modulus):
    columns = tuple(zip(*right))
    return [[sum(a * b for a, b in zip(row, column)) % modulus for column in columns]
            for row in left]


def step(matrix, vector, modulus):
    return [sum(a * b for a, b in zip(row, vector)) % modulus for row in matrix]


def residue_valuation(value, modulus):
    residue = (value - 1) % modulus
    return valuation(residue, 3) if residue else None


def forced_branch(levels, modulus, transfer):
    # The odd indices are 3 + 2m. At depth d, samples use the nine
    # smallest m in the current cylinder, one in each grandchild.
    base_index, stride = 3, 2
    state = apply_power(transfer, base_index, [1] + [0] * (len(transfer) - 1), modulus)
    jump = multiply(transfer, transfer, modulus)
    lifts = []
    for depth in range(levels):
        samples = []
        vec = state
        for j in range(9):
            samples.append((base_index + j * stride, residue_valuation(vec[0], modulus)))
            if j < 8:
                vec = step(jump, vec, modulus)
        if any(value is None for _, value in samples):
            raise ArithmeticError(f"Insufficient precision at depth {depth}")
        varying = [r for r in range(3) if len({value for _, value in samples[r::3]}) > 1]
        lifts.append({"depth": depth + 1, "samples": samples, "varying_children": varying})
        if len(varying) != 1:
            break
        selected = varying[0]
        base_index += selected * stride
        for _ in range(selected):
            state = step(jump, state, modulus)
        stride *= 3
        jump = multiply(multiply(jump, jump, modulus), jump, modulus)
    return lifts


def coefficient_by_bostan_mori(index, numerator, denominator, modulus):
    """Coefficient of P/Q by repeatedly keeping one parity of P(x)Q(-x)."""
    def convolution(left, right):
        product = [0] * (len(left) + len(right) - 1)
        for i, a in enumerate(left):
            for j, b in enumerate(right):
                product[i + j] += a * b
        return [value % modulus for value in product]

    while index:
        reflected = [c if i % 2 == 0 else -c for i, c in enumerate(denominator)]
        numerator = convolution(numerator, reflected)[index % 2::2]
        denominator = convolution(denominator, reflected)[::2]
        index //= 2
    return numerator[0] % modulus


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--levels", type=int, default=96)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("three-adic-lifts.json"))
    args = parser.parse_args()
    if args.levels < 1:
        parser.error("--levels must be positive")
    precision = args.levels + 14
    modulus = 3**precision
    height_count = cutoff(modulus)
    lifts = forced_branch(args.levels, modulus, pair_matrix(height_count))

    deepest = lifts[-1]
    numerator, denominator = continued_fraction_polynomials(height_count, modulus)
    for row in lifts[:2] + lifts[-1:]:
        for index, observed in row["samples"]:
            residue = coefficient_by_bostan_mori(index, numerator, denominator, modulus)
            if residue_valuation(residue, modulus) != observed:
                raise ArithmeticError(f"Continued fraction replay disagrees at index {index}")

    result = {
        "precision": precision,
        "height_count": height_count,
        "lifts": lifts,
        "status": ("split" if len(deepest["varying_children"]) > 1
                   else "no_split_in_completed_probes"),
    }
    if len(deepest["varying_children"]) == 1:
        branch = deepest["varying_children"][0]
        result["forced_residue"] = deepest["samples"][branch][0] % 3**deepest["depth"]
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print({key: value for key, value in result.items() if key != "lifts"})
    print("Deepest probes:", deepest)


if __name__ == "__main__":
    main()
