"""Exact finite verification for the quadratic-range proof. See QUADRATIC_REPORT.md."""

import json
import os
from fractions import Fraction
from math import comb, factorial
from time import monotonic, process_time


def bell_by_triangle(limit):
    row = [1]
    bells = [1]
    for _ in range(limit):
        new_row = [row[-1]]
        for value in row:
            new_row.append(new_row[-1] + value)
        row = new_row
        bells.append(row[0])
    return bells


def bell_by_stirling(limit):
    row = [1]
    bells = [1]
    for n in range(1, limit + 1):
        row.append(0)
        for k in range(n, 0, -1):
            row[k] = k * row[k] + row[k - 1]
        row[0] = 0
        bells.append(sum(row))
    return bells


def verify_finite_bound(bells, first, last):
    factorials = [1]
    for n in range(1, len(bells)):
        factorials.append(n * factorials[-1])

    def certifies(j, lo, hi):
        # Check 2*c[lo]*c[hi-2*j] < c[lo-j]*c[hi-j] by cross multiplication.
        left = 2 * bells[lo] * bells[hi - 2*j] * factorials[lo - j] * factorials[hi - j]
        right = bells[lo - j] * bells[hi - j] * factorials[lo] * factorials[hi - 2*j]
        return left < right

    intervals = []
    for j in range(first, last + 1):
        pending = [(2*j, 3*j - 1)]
        while pending:
            lo, hi = pending.pop()
            if certifies(j, lo, hi):
                intervals.append((j, lo, hi))
            elif lo == hi:
                raise ArithmeticError(f'Finite bound failed for j={j}, n={lo}')
            else:
                mid = (lo + hi) // 2
                pending.extend([(mid + 1, hi), (lo, mid)])
    return intervals


def audit_individual_cases(bells, intervals, first, last):
    # Check disjoint, contiguous coverage using an independent rational form of
    # the interval test. Only boundary arithmetic is needed for each interval.
    c = [Fraction(value, factorial(n)) for n, value in enumerate(bells)]
    ends = {j: 2*j for j in range(first, last + 1)}
    count = 0
    for j, lo, hi in intervals:
        if lo != ends[j] or not lo <= hi < 3*j:
            raise ArithmeticError('Invalid interval coverage')
        if 2*c[lo]/c[lo - j] >= c[hi - j]/c[hi - 2*j]:
            raise ArithmeticError('Independent interval check failed')
        ends[j] = hi + 1
        count += hi - lo + 1
    if any(ends[j] != 3*j for j in ends):
        raise ArithmeticError('Incomplete interval coverage')
    return count


def crosscheck_moments(bells):
    # The existing coefficient recurrence is independent of the marked-block
    # sums used in the proof. It needs SymPy only because research.py imports it.
    from research import generate_block

    count = 0
    for j in range(4, 41):
        rows = generate_block(3*j - 1, j)
        for n in range(2*j, 3*j):
            m1 = sum(comb(n, r)*bells[n-r] for r in range(j, n + 1))
            twice_m2 = sum(comb(n, r)*comb(n-r, s)*bells[n-r-s]
                           for r in range(j, n-j+1) for s in range(j, n-r+1))
            m2, remainder = divmod(twice_m2, 2)
            expected = [bells[n]-m1+m2, m1-2*m2, m2]
            if remainder or rows[n] != expected:
                raise ArithmeticError(f'Moment identity failed for j={j}, n={n}')
            if m1*m1 <= 4*bells[n]*m2:
                raise ArithmeticError(f'Discriminant failed for j={j}, n={n}')
            count += 1
    return count


def main():
    if (os.cpu_count() or 0) < 6:
        raise RuntimeError('Run on at least six logical cores to stay below 20% with one worker')
    wall_start, cpu_start = monotonic(), process_time()
    os.nice(19)
    first, last = 4, 1023
    limit = 3*last - 1
    bells = bell_by_triangle(limit)
    independent_bells = bell_by_stirling(limit)
    if bells != independent_bells:
        raise ArithmeticError('Bell-number generators disagree')
    intervals = verify_finite_bound(bells, first, last)
    cases = audit_individual_cases(independent_bells, intervals, first, last)
    checks = crosscheck_moments(bells)
    print(json.dumps({
        'status': 'passed',
        'cutoff_min': first,
        'cutoff_max': last,
        'bell_max_index': limit,
        'finite_cases_covered': cases,
        'moment_crosschecks': checks,
        'interval_count': len(intervals),
        'intervals_j_lo_hi': intervals,
        'logical_cpus': os.cpu_count(),
        'worker_processes': 1,
        'wall_seconds': monotonic() - wall_start,
        'cpu_seconds': process_time() - cpu_start,
    }, indent=2))


if __name__ == '__main__':
    main()
