"""Search four-letter height-two strips with a height-one run at each end."""

from itertools import product

from flint import fmpz_poly

from adaptive_width_search import verify_counterexample, weakest_newton_ratio
from column_transfer import count_by_columns
from four_letters_height_two import strip_step
from search import certified_root_count, dimension, has_full_sign_certificate, tableau_count
from tail_jensen_search import flint_determinant
from wide_run import shape_from_runs


def capped_shape(widths):
    rows = len(widths) - 1
    spans = [(rows - 1, rows), *((top, top + 2) for top in reversed(range(rows - 1))), (0, 1)]
    return shape_from_runs([(*span, width) for span, width in zip(spans, widths, strict=True)])


def end_count(paired, single):
    """Count a straight two-row diagram with row lengths paired + single and paired."""
    return (single + 1) * (paired + 1) * (paired + 2) * (paired + single + 2) * (paired + single + 3) // 12


def capped_count(widths, stretch):
    left, first = widths[0] * stretch, widths[1] * stretch
    pinned = end_count(first - 1, left)
    neither, maximum = end_count(first, left) - pinned, pinned
    for width in widths[2:-2]:
        neither, maximum = strip_step(width * stretch, neither, maximum)
    right, last = widths[-1] * stretch, widths[-2] * stretch
    whole = end_count(last, right)
    return whole * neither + (whole - end_count(last - 1, right)) * maximum


def complete_numerator(widths):
    diagram = capped_shape(widths)
    d = 3 * (len(widths) - 1)
    assert dimension(*diagram, 4) == d
    counts = [capped_count(widths, n) for n in range(d + 2)]
    for n in (1, 2, d + 1):
        assert counts[n] == count_by_columns(*diagram, 4, n)
    transform = fmpz_poly(counts) * fmpz_poly([1, -1])**(d + 1)
    row = [int(transform[i]) for i in range(d + 2)]
    assert row[0] == 1 and row[-1] == 0 and min(row) >= 0
    while row[-1] == 0:
        row.pop()
    return diagram, row


def verify_transfer():
    checked = 0
    for length in (4, 5, 6):
        for widths in product((1, 2, 5), repeat=length):
            diagram = capped_shape(widths)
            for n in (0, 1, 2, 5):
                count = capped_count(widths, n)
                assert count == tableau_count(*diagram, 4, n, flint_determinant)
                assert count == count_by_columns(*diagram, 4, n)
                checked += 1
    print(f'{checked} independent stretch-count comparisons passed', flush=True)


def search():
    for rows in (8, 16, 32, 64, 128, 256, 512):
        width_vectors = [(1,) * (rows + 1)]
        if rows <= 128:
            for period in ((1, 2, 31), (1, 1, 17, 2)):
                width_vectors.append(tuple(period[i % len(period)] for i in range(rows + 1)))
            width_vectors.append((31, *([1] * (rows - 1)), 2))
        degrees, ratios = [], []
        for widths in width_vectors:
            diagram, row = complete_numerator(widths)
            degree = len(row) - 1
            if not has_full_sign_certificate(row) and certified_root_count(row) < degree:
                verify_counterexample(diagram, 4, row)
            degrees.append(degree)
            ratios.append(float(weakest_newton_ratio(row)))
        print(f'{rows} rows: {len(degrees)} complete certificates, max degree {max(degrees)}, '
              f'all-one Newton ratio {ratios[0]:.8f}, weakest ratio {min(ratios):.8f}', flush=True)


if __name__ == '__main__':
    verify_transfer()
    search()
