"""Compute the stable root from a short block of ordinary Morse-link counts."""

import argparse
import json
from pathlib import Path

from verify import path_counts, valuation


def factorial_valuation(n):
    exponent = 0
    while n:
        n //= 3
        exponent += n
    return exponent


def root_polynomial(precision):
    """Power coefficients of F(center+x) modulo 3^precision."""
    # For j >= count the valuation of C_j/(3^5 j!) is at least
    # 2j - 5 - j/2 >= precision.
    count = (2 * (precision + 5) + 2) // 3
    input_precision = precision + 5 + factorial_valuation(count - 1)
    input_modulus = 3**input_precision
    center = (input_precision + 11) // 12
    first = 5 + 6 * center
    last = first + 6 * (count - 1)
    row = [(term - 1) % input_modulus
           for n, term in enumerate(path_counts(last, input_modulus))
           if n >= first and (n - first) % 6 == 0]

    modulus = 3**precision
    coefficients = [0] * count
    falling = [1]
    factorial_unit, factorial_power = 1, 1
    for j in range(count):
        if j:
            power = 3**valuation(j, 3)
            factorial_power *= power
            factorial_unit = factorial_unit * (j // power) % modulus
        divisor = 3**5 * factorial_power
        quotient, remainder = divmod(row[0], divisor)
        if remainder:
            raise ArithmeticError(f"Nonintegral normalized difference at order {j}")
        scale = quotient * pow(factorial_unit, -1, modulus) % modulus
        for i, coefficient in enumerate(falling):
            coefficients[i] = (coefficients[i] + scale * coefficient) % modulus
        falling = ([-j * falling[0] % modulus]
                   + [(a - j * b) % modulus for a, b in zip(falling, falling[1:])]
                   + [falling[-1]])
        row = [(b - a) % input_modulus for a, b in zip(row, row[1:])]
    return center, coefficients, input_precision, (first, last)


def evaluate(coefficients, x, modulus):
    value, derivative = 0, 0
    for coefficient in reversed(coefficients):
        derivative = (derivative * x + value) % modulus
        value = (value * x + coefficient) % modulus
    return value, derivative


def lift(precision):
    center, coefficients, input_precision, window = root_polynomial(precision)
    x = (2 - center) % 3
    reached = 1
    steps = []
    while reached < precision:
        reached = min(2 * reached, precision)
        modulus = 3**reached
        value, derivative = evaluate(coefficients, x, modulus)
        x = (x - value * pow(derivative, -1, modulus)) % modulus
        if evaluate(coefficients, x, modulus)[0]:
            raise ArithmeticError(f"Newton step failed at precision {reached}")
        steps.append(reached)
    if evaluate(coefficients, x, 3**precision)[0]:
        raise ArithmeticError("Final polynomial residual is nonzero")
    # Recover alpha = 5 + 6 beta from the translated root.
    alpha = (5 + 6 * (center + x)) % 3**(precision + 1)
    depth = precision
    while depth > 0 and alpha < 3**depth:
        depth -= 1
    residue = alpha % 3**depth
    if residue % 6 == 5 and depth >= 2 * residue:
        raise ArithmeticError("The positive representative requires a separate comparison")
    for n in range(5, (depth + 1) // 2, 6):
        if (n - alpha) % 3**(2 * n) == 0:
            raise ArithmeticError(f"Small index {n} requires a separate comparison")
    return {
        "beta_precision": precision,
        "count_precision": input_precision,
        "count_window": window,
        "newton_precisions": steps,
        "alpha_precision": precision + 1,
        "alpha_residue": str(alpha),
        "safe_range_exponent": depth,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--precision", type=int, default=512)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.precision < 4:
        parser.error("--precision must be at least four")
    result = lift(args.precision)
    probe = Path(__file__).with_name("three-adic-lifts.json")
    reference = json.loads(probe.read_text())
    if result["alpha_precision"] >= len(reference["lifts"]):
        if int(result["alpha_residue"]) % 3**len(reference["lifts"]) != reference["forced_residue"]:
            raise ArithmeticError("Newton lift disagrees with the independent residue-tree search")
    output = json.dumps(result, indent=2) + "\n"
    if args.output is not None:
        args.output.write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
