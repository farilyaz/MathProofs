"""Certify the finite portion of the cubic theorem using exact arithmetic."""

import hashlib
import json
import os
from fractions import Fraction
from pathlib import Path
from time import monotonic, process_time

from verify_quadratic import bell_by_stirling, bell_by_triangle


def interval_certifies(c, cutoff, order, first, last):
    j = cutoff
    k = order
    h = c[last - 1] / ((j + 1) * c[last])
    if h >= 1:
        return False
    low = first - (k - 1)*j
    high = last - (k - 1)*j
    upper = (c[low] / c[low-j]) / (c[high-j] / c[high-2*j])
    return 4*k*upper < (k+1)*(1-h)**(2*k)


def check_direct(cutoff, index, coefficients):
    a, b, c, d = coefficients
    # Discriminant of d*t^3 + c*t^2 + b*t + a.
    delta = c*c*b*b - 4*d*b**3 - 4*c**3*a - 27*d*d*a*a + 18*d*c*b*a
    if not (min(coefficients) > 0 and delta > 0):
        raise ArithmeticError(f'Positive cubic discriminant not certified at {(cutoff, index)}')
    return delta


def main():
    cpus = os.cpu_count() or 0
    if cpus < 6:
        raise RuntimeError('At least six visible CPUs are needed for the one-worker budget')
    os.nice(19)
    start, cpu_start = monotonic(), process_time()
    cutoff_max = 1023
    limit = 4*cutoff_max-1
    bells = bell_by_triangle(limit)
    if bells != bell_by_stirling(limit):
        raise ArithmeticError('Bell generators disagree')
    c = []
    factorial = 1
    for i, bell in enumerate(bells):
        if i:
            factorial *= i
        c.append(Fraction(bell, factorial))
    if any(c[m]*c[m] < c[m-1]*c[m+1] for m in range(1, limit)):
        raise ArithmeticError('Bell log-concavity check failed')

    intervals = []
    direct = []
    for j in range(4, cutoff_max+1):
        pending = [(3*j, 4*j-1)]
        while pending:
            lo, hi = pending.pop()
            if all(interval_certifies(c, j, k, lo, hi) for k in (1, 2)):
                intervals.append([j, lo, hi])
            elif lo == hi:
                direct.append((j, lo))
            else:
                midpoint = (lo + hi)//2
                pending.extend([(midpoint+1, hi), (lo, midpoint)])

    # Replay small or exceptional cases through the existing coefficient
    # generator, which works in the ordinary rather than the marked basis.
    from research import generate_short, generate_block
    from collections import defaultdict
    direct_by_cutoff = defaultdict(list)
    for j, n in direct:
        direct_by_cutoff[j].append(n)
    certificates = []
    for j, indices in direct_by_cutoff.items():
        rows = generate_short(max(indices), j)
        independent = generate_block(max(indices), j)
        for n in indices:
            if rows[n] != independent[n]:
                raise ArithmeticError('Independent coefficient recurrence disagreement')
            delta = check_direct(j, n, rows[n])
            certificates.append([j, n, rows[n], delta])

    coverage = defaultdict(set)
    for j, lo, hi in intervals:
        for n in range(lo, hi+1):
            if n in coverage[j]:
                raise ArithmeticError('Overlapping certificates')
            coverage[j].add(n)
    for j, n in direct:
        if n in coverage[j]:
            raise ArithmeticError('Overlapping certificates')
        coverage[j].add(n)
    for j in range(4, cutoff_max+1):
        if coverage[j] != set(range(3*j, 4*j)):
            raise ArithmeticError(f'Incomplete coverage at j={j}')

    root = Path(__file__).resolve().parent
    result = {
        'status': 'passed',
        'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'bell_max_index': limit,
        'cutoff_range': [4, cutoff_max],
        'cases': sum(map(len, coverage.values())),
        'interval_count': len(intervals),
        'direct_cases': len(direct),
        'intervals_j_lo_hi': intervals,
        'direct_j_n_coefficients_discriminant': certificates,
        'logical_cpus': cpus,
        'workers': 1,
        'wall_seconds': monotonic()-start,
        'cpu_seconds': process_time()-cpu_start,
    }
    output = root/'results'/'cubic_verification.json'
    output.write_text(json.dumps(result, indent=2)+'\n')
    print({k: v for k, v in result.items() if k not in (
        'intervals_j_lo_hi', 'direct_j_n_coefficients_discriminant')})


if __name__ == '__main__':
    main()
