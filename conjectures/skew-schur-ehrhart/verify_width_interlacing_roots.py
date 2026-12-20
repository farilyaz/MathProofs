#!/usr/bin/env python3
"""Second check of the consecutive-width interlacing failure, by root order.

The script ``verify_width_interlacing_obstruction.py`` reconstructs the two
degree-15 numerators for the nine-letter family ``(w+1,w+1,w)/(w,0,0)`` at
``w=1`` and ``w=2`` and disproves interlacing from the signs of their
Wronskian. This script reconstructs the same numerators and instead isolates
every root of both polynomials with exact rational Sturm bisection. The
merged order of the 30 isolating intervals then shows directly where
alternation fails. The coefficient lists and isolating intervals are recorded
in ``width_interlacing_roots.json`` beside this script.
"""

import argparse
import json
from fractions import Fraction
from math import comb
from pathlib import Path

from codegree import free_bounds, widening_threshold
from column_transfer import count_by_columns
from search import column_runs, dimension, numerator, primitive, real_root_count, signed_remainder
from wide_run import widen

LABELS = ('F', 'G')
CERTIFICATE = Path(__file__).with_name('width_interlacing_roots.json')


def evaluate(polynomial, x):
    total = Fraction(0)
    for coefficient in reversed(polynomial):
        total = total * x + coefficient
    return total


def sturm_chain(polynomial):
    chain = [primitive(polynomial[:]),
             primitive([i * c for i, c in enumerate(polynomial) if i])]
    while len(chain[-1]) > 1:
        following = signed_remainder(chain[-2], chain[-1])
        if not following:
            break
        chain.append(following)
    return chain


def variations(chain, x):
    signs = []
    for polynomial in chain:
        value = evaluate(polynomial, x)
        if value:
            signs.append(1 if value > 0 else -1)
    return sum(left != right for left, right in zip(signs, signs[1:]))


def root_count(chain, left, right):
    return variations(chain, left) - variations(chain, right)


def split_point(left, right, polynomials):
    """A dyadic interior point that is a root of none of the polynomials."""
    for denominator in (2, 4, 8, 16, 32, 64, 128):
        for offset in range(1, denominator, 2):
            point = left + (right - left) * Fraction(offset, denominator)
            if all(evaluate(polynomial, point) != 0 for polynomial in polynomials):
                return point
    raise AssertionError('no dyadic split point avoids every root')


def bisect_interval(chain, left, right, polynomials):
    """The half of a one-root interval that still contains its root."""
    point = split_point(left, right, polynomials)
    left_count = root_count(chain, left, point)
    assert left_count in (0, 1) and root_count(chain, point, right) == 1 - left_count
    return (left, point) if left_count else (point, right)


def isolate(polynomial, polynomials):
    """Isolating intervals for the roots of one polynomial, in ascending order."""
    chain = sturm_chain(polynomial)
    degree = len(polynomial) - 1
    assert evaluate(polynomial, 0) != 0
    bound = Fraction(1)
    while evaluate(polynomial, -bound) == 0 or root_count(chain, -bound, Fraction(0)) != degree:
        bound *= 2
    stack = [(-bound, Fraction(0), degree)]
    intervals = []
    while stack:
        left, right, count = stack.pop()
        if count == 1:
            intervals.append((left, right))
            continue
        point = split_point(left, right, polynomials)
        left_count = root_count(chain, left, point)
        assert left_count + root_count(chain, point, right) == count
        if left_count:
            stack.append((left, point, left_count))
        if count - left_count:
            stack.append((point, right, count - left_count))
    return sorted(intervals), chain


def separate(intervals, chains, polynomials):
    """Refine until all 30 intervals are pairwise strictly separated.

    Entries are mutable ``[label_index, left, right]`` lists. Adjacent entries
    in the merged order that touch or overlap are bisected (each still
    contains its own root) until a positive gap separates every pair. This
    terminates because no root of one polynomial equals a root of the other,
    and split points avoid roots of both polynomials.
    """
    entries = []
    for index, rows in enumerate(intervals):
        for left, right in rows:
            while right - left > 1:
                left, right = bisect_interval(chains[index], left, right, polynomials)
            entries.append([index, left, right])
    while True:
        entries.sort(key=lambda entry: (entry[1], entry[2]))
        touching = [(left, right) for left, right in zip(entries, entries[1:])
                    if left[2] >= right[1]]
        if not touching:
            return entries
        seen = set()
        for pair in touching:
            for entry in pair:
                if id(entry) in seen:
                    continue
                seen.add(id(entry))
                entry[1], entry[2] = bisect_interval(
                    chains[entry[0]], entry[1], entry[2], polynomials)


def verify_intervals(polynomial, intervals):
    """Sign changes at separated endpoints, one root per interval."""
    degree = len(polynomial) - 1
    assert len(intervals) == degree
    assert all(left < right for left, right in intervals)
    assert all(right < next_left for (_, right), (next_left, _) in zip(intervals, intervals[1:]))
    assert all(evaluate(polynomial, left) * evaluate(polynomial, right) < 0
               for left, right in intervals)
    assert real_root_count(polynomial) == degree


def rational_pair(value):
    return [value.numerator, value.denominator]


def certificate_data(shapes, polynomials, intervals):
    return {
        'alphabet': 9,
        'family': '(w+1,w+1,w)/(w,0,0)',
        'polynomials': {
            label: {
                'width': width,
                'shape': [list(shape[0]), list(shape[1])],
                'coefficients': coefficients,
            }
            for label, width, shape, coefficients in zip(LABELS, (1, 2), shapes, polynomials)
        },
        'intervals': {
            label: [[rational_pair(left), rational_pair(right)] for left, right in rows]
            for label, rows in zip(LABELS, intervals)
        },
        'merged_order': merged_order(intervals),
        'interlacing': interlacing_summary(intervals),
        'replay': 'python3 -B verify_width_interlacing_roots.py',
    }


def merged_order(intervals):
    entries = sorted(
        ((left, label) for label, rows in zip(LABELS, intervals) for left, _ in rows))
    return ''.join(label for _, label in entries)


def interlacing_summary(intervals):
    """Failures of f_i < g_i < f_{i+1} (1-based, ascending roots) and adjacencies."""
    left_rows, right_rows = intervals
    failed = []
    for i in range(len(left_rows)):
        before = left_rows[i][1] < right_rows[i][0]
        after = i + 1 == len(left_rows) or right_rows[i][1] < left_rows[i + 1][0]
        if not (before and after):
            failed.append(i + 1)
    merged = []
    for label, rows in zip(LABELS, intervals):
        merged.extend((left, label, index + 1) for index, (left, _) in enumerate(rows))
    merged.sort()
    adjacencies = []
    for (_, label, previous_index), (_, next_label, index) in zip(merged, merged[1:]):
        if next_label == label:
            adjacencies.append({'polynomial': label, 'indices': [previous_index, index]})
    return {
        'orientation': 'f_i < g_i < f_{i+1} for i = 1..14, and f_15 < g_15',
        'failed_indices': failed,
        'same_label_adjacencies': adjacencies,
    }


def replay(write_certificate=False):
    alphabet = 9
    shape = ((2, 2, 1), (1, 0, 0))
    runs = tuple(column_runs(*shape))
    assert runs == ((1, 3, 1), (0, 2, 1))
    assert widening_threshold(free_bounds(*shape, alphabet), 0, 1) == (1, 8)

    shapes = []
    polynomials = []
    for width in (1, 2):
        outer, inner = widen(runs, 0, width)
        d = dimension(outer, inner, alphabet)
        counts = [count_by_columns(outer, inner, alphabet, n) for n in range(d + 2)]
        coefficients = [sum((-1) ** j * comb(d + 1, j) * counts[n - j]
                            for j in range(n + 1)) for n in range(d + 2)]
        assert d == 22 and coefficients[15] > 0 and not any(coefficients[16:])
        coefficients = coefficients[:16]
        assert coefficients == numerator(outer, inner, alphabet)
        assert real_root_count(coefficients) == 15
        shapes.append((outer, inner))
        polynomials.append(coefficients)
        print(f'{outer}/{inner}, degree 15, 15 real roots')
        print(f'  coefficients = {coefficients}')

    isolated = [isolate(polynomial, polynomials) for polynomial in polynomials]
    entries = separate([rows for rows, _ in isolated],
                       [chain for _, chain in isolated], polynomials)
    intervals = [[(left, right) for index, left, right in entries if index == label_index]
                 for label_index in range(len(polynomials))]
    for label, polynomial, rows in zip(LABELS, polynomials, intervals):
        verify_intervals(polynomial, rows)
        print(f'{label}: {len(rows)} isolating intervals')

    summary = interlacing_summary(intervals)
    assert summary['failed_indices'] == [1, 2], summary
    assert summary['same_label_adjacencies'] == [
        {'polynomial': 'F', 'indices': [1, 2]},
        {'polynomial': 'G', 'indices': [2, 3]},
    ], summary
    print(f"merged order = {merged_order(intervals)}")
    print(f"f_i < g_i < f_{{i+1}} fails at i = {summary['failed_indices']}")
    print('same-label adjacencies in merged order: '
          + ', '.join(f"{item['polynomial']}{item['indices'][0]}-{item['polynomial']}{item['indices'][1]}"
                      for item in summary['same_label_adjacencies']))
    for label, rows in zip(LABELS, intervals):
        for index, (left, right) in enumerate(rows, 1):
            print(f'{label}{index} in ({left}, {right})')

    data = certificate_data(shapes, polynomials, intervals)
    if write_certificate:
        CERTIFICATE.write_text(json.dumps(data) + '\n')
        print(f'wrote {CERTIFICATE}')
    elif CERTIFICATE.exists():
        assert json.loads(CERTIFICATE.read_text()) == data
        print(f'{CERTIFICATE.name} matches the isolating intervals above')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-certificate', action='store_true',
                        help=f'write {CERTIFICATE.name} beside this script')
    args = parser.parse_args()
    replay(write_certificate=args.write_certificate)
