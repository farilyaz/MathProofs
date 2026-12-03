"""Search for nonreal zeros of the large-alphabet limit using Rouché's theorem."""

from fractions import Fraction
from itertools import groupby
from math import factorial, lcm, prod

from flint import arb, arb_poly, ctx, fmpz_poly

from alphabet_limit import limit_coefficient
from search import column_runs, connected_shapes


def rectangle_factors(rectangles, first):
    """Return the hook product bound and its successive-term ratio denominator."""
    factorials = [(first * width + i, width, i)
                  for height, width in rectangles for i in range(height)]
    numerator = prod(factorial(i) for _, _, i in factorials)
    denominator = prod(factorial(length) for length, _, _ in factorials)
    ratio_denominator = prod(
        (length + offset) for length, width, _ in factorials for offset in range(1, width + 1)
    )
    return numerator, denominator, ratio_denominator


def rectangle_partitions(outer, inner):
    rows = [(1, stop - start) for stop, start in zip(outer, inner, strict=True)]
    columns = [(bottom - top, width) for top, bottom, width in column_runs(outer, inner)]
    grouped_rows = [(len(list(group)), stop - start)
                    for (stop, start), group in groupby(zip(outer, inner, strict=True))]
    return rows, columns, grouped_rows


def tail_bound_after(coefficients, degree, partitions):
    first = len(coefficients)
    with ctx.workprec(192):
        exact_prefix = arb_poly([arb(value.numerator) / value.denominator
                                 for value in coefficients[degree + 1:]])
    factors = [rectangle_factors(rectangles, first) for rectangles in partitions]

    def bound(radius):
        tails = []
        for numerator, denominator, ratio_denominator in factors:
            ratio = radius / ratio_denominator
            if ratio < 1:
                tails.append((arb(numerator) / denominator / (1 - ratio)).upper())
        if tails:
            return radius**(degree + 1) * exact_prefix(radius) + radius**first * min(tails)
        return None

    return bound


def root_enclosures(coefficients):
    scale = lcm(*(value.denominator for value in coefficients))
    polynomial = fmpz_poly([int(value * scale) for value in coefficients])
    roots = polynomial.complex_roots()
    assert sum(multiplicity for _, multiplicity in roots) == polynomial.degree()
    return abs(coefficients[-1]), roots


def disk_root_count(center, radius, model, tail_bound):
    """Return the series root count when the truncation dominates on the circle."""
    leading, roots = model
    boundary = arb(leading.numerator) / leading.denominator
    count = 0
    for root, multiplicity in roots:
        offset = abs(center - root)
        if offset < radius:
            distance = radius - offset
            count += multiplicity
        elif offset > radius:
            distance = offset - radius
        else:
            return None
        boundary *= distance**multiplicity
    remainder = tail_bound(abs(center) + radius)
    if remainder is not None and boundary > remainder:
        return count, boundary, remainder
    return None


def nonreal_disk(coefficients, tail_bound, refined=None):
    model = root_enclosures(coefficients)
    _, roots = model
    considered = excluded = 0
    with ctx.workprec(192):
        for index, (root, _) in enumerate(roots):
            if not root.imag > 0:
                continue
            considered += 1
            center = root.mid()
            clearance = min([center.imag.lower(), *(abs(center - other).lower()
                                                     for i, (other, _) in enumerate(roots) if i != index)])
            for divisor in (2, 4, 8):
                radius = clearance / divisor
                result = disk_root_count(center, radius, model, tail_bound)
                if result is None and refined is not None:
                    result = disk_root_count(center, radius, *refined)
                if result is None:
                    continue
                count, boundary, remainder = result
                if count:
                    return (center, radius, count, boundary, remainder), considered, excluded
                excluded += 1
                break
    return None, considered, excluded


def search():
    # Smoke-check a positive certificate with a nonzero remainder allowance.
    certificate, _, _ = nonreal_disk([Fraction(1), Fraction(0), Fraction(1)], lambda _: arb(1) / 100)
    assert certificate is not None
    rejected, _, _ = nonreal_disk([Fraction(1), Fraction(0), Fraction(1)], lambda _: arb(10))
    assert rejected is None
    truncation_degrees = (12, 20, 36, 60)
    refined_degree = 84
    lookahead = 12
    checked = considered = excluded = 0
    for size in range(1, 15):
        for outer, inner in connected_shapes(size):
            if not inner[0] or sum(outer) - sum(inner) < 2:
                continue
            partitions = rectangle_partitions(outer, inner)
            coefficients = [limit_coefficient(outer, inner, n) for n in range(refined_degree + lookahead + 1)]
            refined = (root_enclosures(coefficients[:refined_degree + 1]),
                       tail_bound_after(coefficients, refined_degree, partitions))
            for degree in truncation_degrees:
                tail = tail_bound_after(coefficients[:degree + lookahead + 1], degree, partitions)
                witness, candidates, rejected = nonreal_disk(coefficients[:degree + 1], tail, refined)
                considered += candidates
                excluded += rejected
                if witness is not None:
                    print(f'NONREAL ALPHABET-LIMIT WITNESS {outer=} {inner=} {degree=} {witness=}', flush=True)
                    return
            checked += 1
        print(f'Outer size {size}: {checked} shapes, {excluded} of {considered} candidates with a zero-free disk',
              flush=True)
    print(f'No Rouché witness in {checked} shapes. Certified zero-free disks for {excluded} of {considered} candidates.')


if __name__ == '__main__':
    search()
