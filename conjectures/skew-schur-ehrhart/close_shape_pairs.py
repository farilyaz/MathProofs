"""Test pairs of widths around the shape selected by relative root spacing."""

from itertools import combinations, product

from adaptive_width_search import verify_counterexample
from certify_wide_run import flint_separating_points
from certify_width_geometry import coefficients, shape, template_paths, verify_region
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


def search():
    diagram = (220, 220, 206, 159, 47, 47), (219, 0, 0, 0, 0, 0)
    runs = tuple(column_runs(*diagram))
    geometry = tuple((top, bottom) for top, bottom, _ in runs)
    fixed = tuple(width for _, _, width in runs)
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
    search()
