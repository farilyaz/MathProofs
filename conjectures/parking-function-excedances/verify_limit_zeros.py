"""Certify two excursion-area Laplace transform zeros with rational bounds."""

from fractions import Fraction
from math import factorial, isqrt


def atan_interval(inverse, terms):
    partial = sum(Fraction((-1) ** k, (2 * k + 1) * inverse ** (2 * k + 1))
                  for k in range(terms))
    next_partial = partial + Fraction(
        (-1)**terms, (2 * terms + 1) * inverse**(2 * terms + 1)
    )
    return min(partial, next_partial), max(partial, next_partial)


def sqrt_two_pi_interval():
    low5, high5 = atan_interval(5, 54)
    low239, high239 = atan_interval(239, 18)
    lower = 2 * (16 * low5 - 4 * high239)
    upper = 2 * (16 * high5 - 4 * low239)
    scale = 10**60
    lo = isqrt(lower.numerator * scale**2 // lower.denominator)
    hi = isqrt(upper.numerator * scale**2 // upper.denominator) + 1
    return Fraction(lo, scale), Fraction(hi, scale)


def coefficients(degree):
    # h[k] = 8**k K[k] for k>=1, with h[1]=1.
    h = [0, 1]
    for k in range(2, degree + 1):
        h.append(2 * (3 * k - 4) * h[k - 1]
                 + sum(h[j] * h[k - j] for j in range(1, k)))

    even = [Fraction(1)] + [Fraction(0)] * degree
    odd = [Fraction(0)] * (degree + 1)
    half_gamma = Fraction(1)
    # Track Gamma(3*j - 1/2) / sqrt(pi) as a rational number.
    for j in range(1, degree // 2 + 1):
        for index in range(max(0, 3 * j - 4), 3 * j - 1):
            half_gamma *= Fraction(2 * index + 1, 2)
        k = 2 * j
        even[k] = Fraction(4 * h[k], 8**k * 2**j) / half_gamma
    for j in range((degree + 1) // 2):
        k = 2 * j + 1
        odd[k] = Fraction(-2 * h[k], 8**k * 2**j * factorial(3 * j))

    assert even[2] == Fraction(5, 24) and odd[1] == Fraction(-1, 4)
    return even, odd


def evaluate(coeffs, center):
    x, y = center
    re = im = Fraction(0)
    for a in reversed(coeffs):
        re, im = re * x - im * y + a, re * y + im * x
    return re, im


def derivative(coeffs):
    return [k * a for k, a in enumerate(coeffs) if k]


def at_center(even, odd, center, sqrt_mid, sqrt_error):
    real_even, imag_even = evaluate(even, center)
    real_odd, imag_odd = evaluate(odd, center)
    return (
        real_even + sqrt_mid * real_odd,
        imag_even + sqrt_mid * imag_odd,
        sqrt_error * (abs(real_odd) + abs(imag_odd)),
    )


def verify():
    if not __debug__:
        raise RuntimeError("run the verifier with assertions enabled")
    degree = 600
    outer = 23
    # The larger Cauchy circle has radius 2*outer.
    tail = Fraction(5 * 3**((4 * outer**2 + 7) // 8), 2**degree)
    sqrt_lo, sqrt_hi = sqrt_two_pi_interval()
    middle, error = (sqrt_lo + sqrt_hi) / 2, (sqrt_hi - sqrt_lo) / 2
    even, odd = coefficients(degree)
    diff_even, diff_odd = derivative(even), derivative(odd)

    for real, imag, radius, left in (
        ("-10.224234561606938774040810", "12.808187418948978168302451", "1e-22", 12),
        ("-14.535566109365955862502080", "16.063031915507048040655477", "1e-22", 16),
    ):
        center = Fraction(real), Fraction(imag)
        r = Fraction(radius)
        assert sum(x*x for x in center) < (outer - 1)**2
        assert center[0] < 0 and abs(center[0]) + 1 < left
        assert center[1] > r
        vr, vi, ve = at_center(even, odd, center, middle, error)
        dr, di, de = at_center(diff_even, diff_odd, center, middle, error)
        value_bound = abs(vr) + abs(vi) + ve + tail
        slope_bound = max(abs(dr), abs(di)) - de - tail
        curvature_bound = 5 * 3**((left*left + 7)//8)
        # Compare the transform with its linear part on the boundary.
        assert value_bound + curvature_bound * r*r / (1-r) < slope_bound * r
        print(f"One simple zero in disk centered at {real}+{imag}i with radius {radius}.")


if __name__ == "__main__":
    verify()
