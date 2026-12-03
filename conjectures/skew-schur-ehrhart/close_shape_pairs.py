"""Certify width families around the shape selected by relative root spacing."""

import argparse
from itertools import chain, combinations, product

from adaptive_width_search import verify_counterexample
from certify_wide_run import flint_separating_points, limit_points
from certify_width_geometry import coefficients, shape, template_paths, varying_degree_bound, verify_region
from search import certified_root_count, column_runs, has_full_sign_certificate


def certify_pair(geometry, fixed, alphabet, pair, dimension, constraints):
    for cutoff in (2, 4, 8, 12, 16):
        for widths in product(range(1, cutoff + 1), repeat=2):
            base = list(fixed)
            for axis, width in zip(pair, widths):
                base[axis] = width
            base = tuple(base)
            varying = tuple(axis for axis in pair if base[axis] == cutoff)
            row = coefficients(geometry, alphabet, base)
            if not varying:
                if not has_full_sign_certificate(row) and certified_root_count(row) < len(row) - 1:
                    verify_counterexample(shape(geometry, base), alphabet, row)
                continue

            for offset in (0, 4, 32, 128):
                sample = tuple(width + offset if i in varying else width for i, width in enumerate(base))
                sample_row = coefficients(geometry, alphabet, sample)
                try:
                    points = [(p, q) for p, q, _ in flint_separating_points(sample_row)]
                    verify_region(geometry, alphabet, cutoff, base, points, dimension, constraints, varying=varying)
                except (ValueError, AssertionError):
                    if not has_full_sign_certificate(sample_row) and certified_root_count(sample_row) < len(sample_row) - 1:
                        verify_counterexample(shape(geometry, sample), alphabet, sample_row)
                    continue
                break
            else:
                break
        else:
            return cutoff
    return None


def tail_cutoff(geometry, fixed, alphabet, pair, dimension, constraints):
    for start in (16, 32, 64, 128, 256, 512):
        base = tuple(start if i in pair else w for i, w in enumerate(fixed))
        row = coefficients(geometry, alphabet, base)
        try:
            points = [(p, q) for p, q, _ in flint_separating_points(row)]
            verify_region(geometry, alphabet, start, base, points, dimension, constraints, varying=pair)
        except (AssertionError, ValueError):
            if not has_full_sign_certificate(row) and certified_root_count(row) < len(row) - 1:
                verify_counterexample(shape(geometry, base), alphabet, row)
        else:
            return start
    return None


def limit_candidates(geometry, fixed, alphabet, axes):
    degree = varying_degree_bound(geometry, alphabet, axes)
    for faster in ((None,) if len(axes) == 1 else (None, *axes)):
        cap = degree + (varying_degree_bound(geometry, alphabet, (faster,)) if faster is not None else 0)
        block = [
            coefficients(geometry, alphabet, tuple(
                w**2 if axis == faster else w if axis in axes else value for axis, value in enumerate(fixed)
            ))
            for w in range(16, 17 + cap)
        ]
        for centered in (True, False):
            points = limit_points(block, centered=centered)
            if points:
                yield points


def limit_tail(geometry, fixed, alphabet, axes, dimension, constraints, starts=(16, 32, 64, 128, 256, 512)):
    generated = limit_candidates(geometry, fixed, alphabet, axes)
    tried = []
    for start in starts:
        base = tuple(start if i in axes else value for i, value in enumerate(fixed))
        for index, points in enumerate(chain(tuple(tried), generated)):
            if index == len(tried):
                tried.append(points)
            try:
                verify_region(geometry, alphabet, start, base, points, dimension, constraints, varying=axes)
            except AssertionError:
                continue
            return start
        row = coefficients(geometry, alphabet, base)
        if not has_full_sign_certificate(row) and certified_root_count(row) < len(row) - 1:
            verify_counterexample(shape(geometry, base), alphabet, row)
    return None


def certify_edges(geometry, fixed, alphabet, pair, bound, dimension, constraints):
    seen = set()
    for axis, other in (pair, pair[::-1]):
        for width in range(1, bound):
            edge = list(fixed)
            edge[axis] = width
            edge = tuple(edge)
            cutoff = limit_tail(geometry, edge, alphabet, (other,), dimension, constraints)
            if cutoff is None:
                print(f'Uncertified edge: {alphabet=}, {pair=}, {axis=}, {width=}', flush=True)
                return False
            for value in range(1, cutoff):
                base = edge[:other] + (value,) + edge[other + 1:]
                if base in seen:
                    continue
                seen.add(base)
                row = coefficients(geometry, alphabet, base)
                if not has_full_sign_certificate(row) and certified_root_count(row) < len(row) - 1:
                    verify_counterexample(shape(geometry, base), alphabet, row)
    return True


def search_limits():
    geometry, fixed = close_shape_geometry()
    tails = complete = 0
    for alphabet in (8, 9):
        dimension, constraints = template_paths(geometry, alphabet)
        for pair in combinations(range(len(geometry)), 2):
            cutoff = limit_tail(geometry, fixed, alphabet, pair, dimension, constraints)
            if cutoff is not None:
                tails += 1
                covered = certify_edges(geometry, fixed, alphabet, pair, cutoff, dimension, constraints)
                complete += covered
                print(f'{alphabet=}, {pair=}, {cutoff=}, complete coverage {covered}', flush=True)
            coefficients.cache_clear()
    print(f'{tails} of 20 independent-width tails certified with limit separators')
    print(f'{complete} of 20 independent-width families certified for all positive widths')


def search_three_tails():
    geometry, fixed = close_shape_geometry()
    certified = 0
    for alphabet in (8, 9):
        dimension, constraints = template_paths(geometry, alphabet)
        for axes in combinations(range(len(geometry)), 3):
            cutoff = limit_tail(geometry, fixed, alphabet, axes, dimension, constraints)
            certified += cutoff is not None
            print(f'{alphabet=}, {axes=}, {cutoff=}', flush=True)
            coefficients.cache_clear()
    print(f'{certified} of 20 three-width tails certified')


def search_three_faces():
    geometry, fixed = close_shape_geometry()
    for alphabet in (8, 9):
        dimension, constraints = template_paths(geometry, alphabet)
        verified = total = 0
        results = {}
        for triple in combinations(range(len(geometry)), 3):
            for axis in triple:
                axes = tuple(i for i in triple if i != axis)
                for width in range(1, 16):
                    base = list(fixed)
                    base[axis] = width
                    for varying in axes:
                        base[varying] = 16
                    face = tuple(base)
                    key = axes, face
                    if key not in results:
                        results[key] = limit_tail(
                            geometry, face, alphabet, axes, dimension, constraints, starts=(16,)
                        ) == 16
                        coefficients.cache_clear()
                    verified += results[key]
                    total += 1
                    if not results[key]:
                        print(f'Uncertified face: {alphabet=}, {triple=}, {axis=}, {width=}', flush=True)
            print(f'Alphabet {alphabet}: {verified} of {total} labeled faces certified after {triple}', flush=True)
        print(f'Alphabet {alphabet}: {sum(results.values())} of {len(results)} distinct faces certified', flush=True)


def search_three_edges(alphabet):
    geometry, fixed = close_shape_geometry()
    dimension, constraints = template_paths(geometry, alphabet)
    cutoffs = {}
    checked = set()
    complete = labeled = 0
    for triple in combinations(range(len(geometry)), 3):
        triple_complete = True
        for axis in triple:
            small_axes = tuple(i for i in triple if i != axis)
            for widths in product(range(1, 16), repeat=2):
                base = list(fixed)
                for small_axis, width in zip(small_axes, widths):
                    base[small_axis] = width
                base[axis] = 16
                key = axis, tuple(base)
                if key not in cutoffs:
                    cutoffs[key] = limit_tail(
                        geometry, key[1], alphabet, (axis,), dimension, constraints,
                        starts=(1, 4, 8, 16, 32, 64, 128, 256, 512),
                    )
                    coefficients.cache_clear()
                cutoff = cutoffs[key]
                labeled += 1
                if cutoff is None:
                    triple_complete = False
                    print(f'Uncertified ray: {alphabet=}, {triple=}, {axis=}, {widths=}', flush=True)
                for width in range(1, cutoff if cutoff is not None else 17):
                    base[axis] = width
                    point = tuple(base)
                    if point in checked:
                        continue
                    row = coefficients(geometry, alphabet, point)
                    if not has_full_sign_certificate(row) and certified_root_count(row) < len(row) - 1:
                        verify_counterexample(shape(geometry, point), alphabet, row)
                    checked.add(point)
                coefficients.cache_clear()
        complete += triple_complete
        print(f'{alphabet=}, {triple=}, {triple_complete=}, {labeled} labeled rays checked', flush=True)
    certified = sum(cutoff is not None for cutoff in cutoffs.values())
    print(f'Alphabet {alphabet}: {certified} of {len(cutoffs)} distinct rays certified, '
          f'{len(checked)} finite points checked, {complete} of 10 triples covered by the combined replays',
          flush=True)


def close_shape_geometry():
    diagram = (220, 220, 206, 159, 47, 47), (219, 0, 0, 0, 0, 0)
    runs = tuple(column_runs(*diagram))
    geometry = tuple((top, bottom) for top, bottom, _ in runs)
    return geometry, tuple(width for _, _, width in runs)


def search():
    geometry, fixed = close_shape_geometry()
    passed = tails = finite = largest = 0
    for alphabet in (8, 9):
        dimension, constraints = template_paths(geometry, alphabet)
        seen = set()
        for pair in combinations(range(len(geometry)), 2):
            cutoff = certify_pair(geometry, fixed, alphabet, pair, dimension, constraints)
            passed += cutoff is not None
            tail = cutoff or tail_cutoff(geometry, fixed, alphabet, pair, dimension, constraints)
            if tail is not None:
                tails += 1
                print(f'{alphabet=}, {pair=}, both widths at least {tail} certified', flush=True)
            widths_to_try = (*range(1, 17), 24, 32, 47, 64, 112, 128, 256)
            for widths in product(widths_to_try, repeat=2):
                base = list(fixed)
                for axis, width in zip(pair, widths):
                    base[axis] = width
                base = tuple(base)
                if base in seen:
                    continue
                seen.add(base)
                row = coefficients(geometry, alphabet, base)
                degree = len(row) - 1
                if not has_full_sign_certificate(row) and certified_root_count(row) < degree:
                    verify_counterexample(shape(geometry, base), alphabet, row)
                largest = max(largest, degree)
            coefficients.cache_clear()
        finite += len(seen)
        print(f'Alphabet {alphabet}: {len(seen)} distinct finite-grid numerators certified', flush=True)
    print(f'{passed} of 20 pairs certified for all positive widths, {tails} certified for both widths large')
    print(f'{finite} distinct finite-grid numerators certified, maximum degree {largest}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--three-width-edges', type=int, choices=(8, 9), metavar='ALPHABET',
                       help='certify rays with two small widths and their finite prefixes')
    modes.add_argument('--three-width-faces', action='store_true', help='certify regions with two large widths and one small width')
    modes.add_argument('--three-width-tails', action='store_true', help='certify regions with three large widths')
    modes.add_argument('--limit-tails', action='store_true', help='certify tails and boundary rays using growth limits')
    args = parser.parse_args()
    if args.three_width_edges:
        search_three_edges(args.three_width_edges)
    elif args.three_width_faces:
        search_three_faces()
    elif args.three_width_tails:
        search_three_tails()
    elif args.limit_tails:
        search_limits()
    else:
        search()
