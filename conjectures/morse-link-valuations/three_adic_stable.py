"""Exact finite certificates for the stable 3-adic interpolation."""

import json
from pathlib import Path

from lift_three_adic import multiply, step
from verify import apply_power, cutoff


def symmetric_transfer(height_count):
    transfer = [[0] * height_count for _ in range(height_count)]
    for h in range(height_count - 1):
        transfer[h][h + 1] = transfer[h + 1][h] = 2 * h + 1
    return transfer


def stable_differences(bases=(3, 5, 7), stride=6, terms=4, offset=1):
    modulus = 3**7
    height_count = cutoff(modulus)
    if height_count != 8:
        raise ArithmeticError("Unexpected height needed at precision seven")
    transfer = symmetric_transfer(height_count)
    unit = [1] + [0] * (height_count - 1)
    output = {}
    for base in bases:
        row = [(apply_power(transfer, 4 * modulus + 2 * (base + stride * j), unit, modulus)[0]
                - offset) % modulus for j in range(terms)]
        differences = []
        while row:
            differences.append(row[0])
            row = [(right - left) % modulus for left, right in zip(row, row[1:])]
        output[base] = differences
    return output


def transient_cycle():
    # Edge 40 has symmetric weight 81. It splits off the first 41
    # heights modulo 81 even when the ambient truncation is much larger.
    modulus, height_count = 81, 41
    transfer = symmetric_transfer(height_count)
    square = multiply(transfer, transfer, modulus)
    projection = multiply(square, square, modulus)
    for _ in range(4):
        projection = multiply(multiply(projection, projection, modulus), projection, modulus)
    complement = [[(int(i == j) - value) % modulus for j, value in enumerate(row)]
                  for i, row in enumerate(projection)]
    shifted = multiply(transfer, complement, modulus)
    if any(value % 3 for row in shifted for value in row) or any(row[0] % 3 for row in complement):
        raise ArithmeticError("Transient division by three is inexact")
    scaled = [[value // 3 for value in row] for row in shifted]
    vector = [row[0] // 3 for row in complement]
    squared = multiply(scaled, scaled, 27)
    states = [vector]
    for _ in range(8):
        states.append(step(squared, states[-1], 27))
    if states[8] != states[2]:
        raise ArithmeticError("Transient state did not repeat at the certified indices")
    residues = [sum(a * b for a, b in zip(vector, state)) % 27 for state in states[:8]]
    if residues != [11, 18, 18, 9, 18, 9, 18, 9]:
        raise ArithmeticError("Unexpected transient residue")
    return residues


def verify_initial_range():
    run = json.loads(Path(__file__).with_name("three-adic-lifts.json").read_text())
    depth = len(run["lifts"])
    prefix = run["forced_residue"]
    for row in run["lifts"]:
        if len(row["varying_children"]) != 1:
            raise ArithmeticError(f"Unresolved branch at depth {row['depth']}")
        if any(value >= 2 * n + 2 for n, value in row["samples"]):
            raise ArithmeticError(f"A probe reaches the transient bound at depth {row['depth']}")
        child = row["varying_children"][0]
        if row["samples"][child][0] % 3**row["depth"] != prefix % 3**row["depth"]:
            raise ArithmeticError(f"Inconsistent residue at depth {row['depth']}")

    # Above this small range, every n < 3^depth other than prefix
    # differs from alpha modulo 3^depth and satisfies the comparison.
    for n in range(5, (depth + 1) // 2, 6):
        if (n - prefix) % 3**(2 * n) == 0:
            raise ArithmeticError(f"Small index {n} requires a separate comparison")
    if prefix % 6 == 5 and not any(
        n == prefix and value < 2 * n + 2
        for row in run["lifts"] for n, value in row["samples"]
    ):
        raise ArithmeticError("The representative requires a separate comparison")
    return depth, prefix


def main():
    differences = stable_differences()
    expected = {3: [324, 972, 729, 0], 5: [1215, 486, 729, 0], 7: [729, 729, 729, 0]}
    if differences != expected:
        raise ArithmeticError(f"Unexpected finite differences: {differences}")
    residues = transient_cycle()
    depth, prefix = verify_initial_range()
    print("Forward differences modulo 2187:", differences)
    print("Scaled transient residues modulo 27:", residues)
    print(f"Forced stable residue modulo 3^{depth}: {prefix}")
    print(f"Original odd indices covered by the comparison: 3 <= n < 3^{depth} = {3**depth}")


if __name__ == "__main__":
    main()
