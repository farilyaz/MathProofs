"""Exact search for the long-cycle excedance conjecture."""

import argparse
from itertools import permutations
import json
from math import comb
import os
from pathlib import Path
import signal
import sys
from time import monotonic, process_time

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / 'set-partition-polynomials'))
from research import bezout, exact_fallback, positive_definite


def insert(row, size):
    result = [0] * (len(row) + 1)
    for exc, count in enumerate(row):
        result[exc] += exc * count
        result[exc + 1] += (size - exc) * count
    return result


def add_product(result, left, right, weight):
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                result[i+j] += weight*a*b


def cycle_rows(limit):
    rows = [[], [1], [0, 1]]
    for size in range(3, limit+1):
        rows.append(insert(rows[-1], size-1))
    return rows


def cycle_rows_by_eulerian_formula(limit):
    rows = [[], [1]]
    for size in range(2, limit+1):
        eulerian = [sum((-1)**i * comb(size, i) * (exc+1-i)**(size-1)
                        for i in range(exc+1)) for exc in range(size-1)]
        rows.append([0] + eulerian)
    return rows


def all_rows(limit, cutoff, cycles, by_insertion):
    rows = [[1]] + [[0]*n for n in range(1, cutoff)]
    for n in range(cutoff, limit+1):
        if by_insertion:
            row = insert(rows[-1], n-1)
            add_product(row, cycles[cutoff], rows[n-cutoff], comb(n-1, cutoff-1))
        else:
            row = [0]*n
            for length in range(cutoff, n+1):
                if n-length == 0 or n-length >= cutoff:
                    add_product(row, cycles[length], rows[n-length], comb(n-1, length-1))
        rows.append(row)
    return rows


def cycle_lengths(p):
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        size = 0
        while i not in seen:
            seen.add(i)
            size += 1
            i = p[i]
        yield size


def direct_check():
    cycles = cycle_rows(8)
    exact = {k: all_rows(8, k, cycles, True) for k in range(3, 9)}
    for n in range(3, 9):
        counts = {k: [0]*n for k in range(3, n+1)}
        for p in permutations(range(n)):
            minimum = min(cycle_lengths(p))
            exc = sum(j > i for i, j in enumerate(p))
            for k in range(3, minimum+1):
                counts[k][exc] += 1
        for k, row in counts.items():
            if row != exact[k][n]:
                raise ArithmeticError(f'Direct enumeration disagrees at {(n, k)}')
    return 21


def gamma_vector(row):
    # Remove the common factor t, then convert to t^i(1+t)^(d-2i).
    if row[0] or row[1] != 1 or row[1:] != row[1:][::-1]:
        raise ArithmeticError('Unexpected endpoints or reciprocity')
    work = row[1:]
    degree = len(work)-1
    gamma = []
    for i in range(degree//2+1):
        value = work[i]
        gamma.append(value)
        for j in range(degree-2*i+1):
            work[i+j] -= value*comb(degree-2*i, j)
    if any(work) or min(gamma) <= 0:
        raise ArithmeticError('Gamma degree or positivity failed')
    return gamma


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--nmax', type=int, default=55)
    ap.add_argument('--kmax', type=int, default=20)
    ap.add_argument('--seconds', type=int, default=900)
    args = ap.parse_args()
    cpus = os.cpu_count() or 0
    if cpus < 6 or not 0 < args.seconds <= 1800 or not 3 <= args.kmax < args.nmax:
        ap.error('Need six CPUs, at most 1800 seconds, and 3 <= kmax < nmax')
    os.nice(19)
    start, cpu = monotonic(), process_time()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError()))
    signal.alarm(args.seconds)
    coverage = []
    result = {'status': 'passed', 'workers': 1, 'logical_cpus': cpus,
              'requested': vars(args), 'coverage': coverage}
    try:
        result['direct_enumeration_cases'] = direct_check()
        cycles = cycle_rows(args.nmax)
        independent_cycles = cycle_rows_by_eulerian_formula(args.nmax)
        if cycles != independent_cycles:
            raise ArithmeticError('Cycle insertion disagrees with the Eulerian formula')
        result['cycle_rows_crosschecked'] = args.nmax
        for k in range(3, args.kmax+1):
            rows = all_rows(args.nmax, k, cycles, True)
            independent = all_rows(args.nmax, k, independent_cycles, False)
            if rows != independent:
                raise ArithmeticError(f'Coefficient recurrences disagree at k={k}')
            entry = {'k': k, 'last_later_n': k, 'full_basis_checks': 0}
            coverage.append(entry)
            earlier = gamma_vector(rows[k])
            for n in range(k+1, args.nmax+1):
                later = gamma_vector(rows[n])
                passed, _ = positive_definite(bezout(later, earlier))
                # Compare the compressed test with an uncompressed check in a
                # separate basis on every small pair and on selected larger pairs.
                if n <= 16 or (n == args.nmax and k in (3, 7, args.kmax)) or not passed:
                    if passed:
                        full, _ = positive_definite(bezout(rows[n][1:], rows[n-1][1:]))
                        if not full:
                            raise ArithmeticError(f'Uncompressed strict check disagrees at {(n,k)}')
                    else:
                        full = exact_fallback(rows[n-1][1:], rows[n][1:])['interleaves']
                    entry['full_basis_checks'] += 1
                    if not full:
                        result['status'] = 'counterexample'
                        result['witness'] = {'k': k, 'n': n, 'earlier': rows[n-1], 'later': rows[n]}
                        return
                entry['last_later_n'] = n
                earlier = later
    except TimeoutError:
        result['status'] = 'timeout'
    except Exception:
        result['status'] = 'error'
        raise
    finally:
        signal.alarm(0)
        result['pairs'] = sum(row['last_later_n']-row['k'] for row in coverage)
        result['wall_seconds'] = monotonic()-start
        result['cpu_seconds'] = process_time()-cpu
        (ROOT/'results.json').write_text(json.dumps(result, indent=2)+'\n')
        print(json.dumps({k: v for k, v in result.items() if k != 'coverage'}), flush=True)


if __name__ == '__main__':
    main()
