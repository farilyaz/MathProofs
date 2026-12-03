"""Search for nonreal zeros of the large-alphabet limit using Rouché's theorem."""

from fractions import Fraction
from math import factorial, lcm, prod

from flint import arb, ctx, fmpz_poly

from alphabet_limit import limit_coefficient
from search import connected_shapes


def row_tail(row_lengths, degree, radius):
    """Bound the series after degree using the independent row-order condition."""
    first = degree + 1
    factorial_product = prod(factorial(first * length) for length in row_lengths)
    ratio_denominator = prod(
        (first * length + offset) for length in row_lengths for offset in range(1, length + 1)
    )
    ratio = radius / ratio_denominator
    if ratio < 1:
        return radius**first / factorial_product / (1 - ratio)
    return None


def nonreal_disk(coefficients, tail_bound):
    scale = lcm(*(value.denominator for value in coefficients))
    polynomial = fmpz_poly([int(value * scale) for value in coefficients])
    roots = polynomial.complex_roots()
    assert sum(multiplicity for _, multiplicity in roots) == polynomial.degree()
    considered = 0
    with ctx.workprec(192):
        for index, (root, _) in enumerate(roots):
            if not root.imag > 0:
                continue
            considered += 1
            center = root.mid()
            offsets = [abs(center - other) for other, _ in roots]
            clearance = min([center.imag.lower(), *(offset.lower() for i, offset in enumerate(offsets)
                                                     if i != index)])
            for divisor in (2, 4, 8):
                radius = clearance / divisor
                distances = [radius - offset if i == index else offset - radius
                             for i, offset in enumerate(offsets)]
                if not all(distance > 0 for distance in distances):
                    continue
                boundary = arb(abs(int(polynomial.leading_coefficient()))) / scale
                for distance, (_, multiplicity) in zip(distances, roots, strict=True):
                    boundary *= distance**multiplicity
                remainder = tail_bound(abs(center) + radius)
                if remainder is not None and boundary > remainder:
                    return (center, radius, boundary, remainder), considered
    return None, considered


def search():
    # Smoke-check a positive certificate with a nonzero remainder allowance.
    certificate, _ = nonreal_disk([Fraction(1), Fraction(0), Fraction(1)], lambda _: arb(1) / 100)
    assert certificate is not None
    rejected, _ = nonreal_disk([Fraction(1), Fraction(0), Fraction(1)], lambda _: arb(10))
    assert rejected is None
    truncation_degrees = (12, 20, 36, 60)
    checked = considered = 0
    for size in range(1, 15):
        for outer, inner in connected_shapes(size):
            if not inner[0] or sum(outer) - sum(inner) < 2:
                continue
            lengths = [stop - start for start, stop in zip(inner, outer, strict=True)]
            coefficients = [limit_coefficient(outer, inner, n) for n in range(max(truncation_degrees) + 1)]
            for degree in truncation_degrees:
                witness, candidates = nonreal_disk(
                    coefficients[:degree + 1], lambda radius: row_tail(lengths, degree, radius)
                )
                considered += candidates
                if witness is not None:
                    print(f'NONREAL ALPHABET-LIMIT WITNESS {outer=} {inner=} {degree=} {witness=}', flush=True)
                    return
            checked += 1
        print(f'Outer size {size}: {checked} shapes, {considered} upper-half-plane truncation roots', flush=True)
    print(f'No Rouché witness in {checked} shapes and {considered} candidate roots')


if __name__ == '__main__':
    search()
