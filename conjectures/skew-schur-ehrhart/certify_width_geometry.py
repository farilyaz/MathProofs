#!/usr/bin/env python3
"""Verify the full four-width chamber over five letters using exact sign certificates."""

import json
from functools import cache
from itertools import product
from pathlib import Path

from certify_wide_run import forward_differences, scaled_value
from codegree import free_bounds, path_constraints
from search import numerator, real_root_count
from wide_run import shape_from_runs


GEOMETRY = ((2, 3), (1, 3), (0, 2), (0, 1))
ALPHABET = 5


def shape(widths):
    return shape_from_runs([(top, bottom, width) for (top, bottom), width in zip(GEOMETRY, widths)])


def template_paths():
    bounds = free_bounds(*shape((1,) * len(GEOMETRY)), ALPHABET)
    constraints = {}
    for start, end, length in path_constraints(bounds):
        span = tuple(range(bounds[start][0], bounds[end][1]))
        constraints[span] = max(constraints.get(span, 0), length + 2)
    return len(bounds), constraints


@cache
def coefficients(widths):
    return numerator(*shape(widths), ALPHABET)


def mixed_differences(samples, lengths):
    for axis, length in enumerate(lengths):
        remaining = [range(n) if i != axis else (0,) for i, n in enumerate(lengths)]
        for line in product(*remaining):
            keys = [line[:axis] + (j,) + line[axis + 1:] for j in range(length)]
            values = [samples[key] for key in keys]
            for key, value in zip(keys, forward_differences(values)):
                samples[key] = value
    return samples.values()


def verify_region(base, points, dimension, constraints):
    varying = tuple(i for i, width in enumerate(base) if width == 4)
    if not varying:
        row = coefficients(base)
        assert not points and real_root_count(row) == len(row) - 1
        return
    cutoffs = {}
    for span, length in constraints.items():
        gap = sum(base[i] for i in span)
        cutoffs[span] = (length + gap - 1) // gap
    floor = max([1, *(value for span, value in cutoffs.items() if not any(i in varying for i in span))])
    codegree = max(cutoffs.values())
    assert codegree == floor, (base, codegree, floor)
    degree = dimension + 1 - codegree
    assert len(points) == degree - 1 and all(q > 0 for _, q in points)
    assert all(p * next_q < next_p * q for (p, q), (next_p, next_q) in zip(points, points[1:]))

    lengths = []
    for i in varying:
        top, bottom = GEOMETRY[i]
        h = bottom - top
        lengths.append(h * (ALPHABET - h) + 1)
    rows = {}
    for index in product(*(range(n) for n in lengths)):
        widths = list(base)
        for axis, offset in zip(varying, index):
            widths[axis] += offset
        row = coefficients(tuple(widths))
        assert len(row) == degree + 1
        rows[index] = row
    corner = (0,) * len(varying)
    for i, (p, q) in enumerate(points, 1):
        sign = (-1) ** (degree - i)
        samples = {index: sign * scaled_value(row, p, q) for index, row in rows.items()}
        assert samples[corner] > 0, (base, p, q)
        assert all(value >= 0 for value in mixed_differences(samples, lengths)), (base, p, q)


def verify():
    path = Path(__file__).with_name('width_geometry_signs.json')
    regions = json.loads(path.read_text())
    expected = set(product(range(1, 5), repeat=len(GEOMETRY)))
    assert len(regions) == len(expected) and {tuple(base) for base, _ in regions} == expected
    dimension, constraints = template_paths()
    for base, points in regions:
        verify_region(tuple(base), points, dimension, constraints)
    print(f'All {len(regions)} regions certified from {coefficients.cache_info().currsize} exact coefficient rows')


if __name__ == '__main__':
    verify()
