"""Search five-row four-letter shapes by widening a selected subset in lockstep."""

from itertools import combinations

from certify_wide_run import forward_differences, scaled_value
from certify_width_geometry import coefficients, shape, template_paths
from column_transfer import count_by_columns
from five_row_pairs import points
from search import real_root_count, tableau_count
from verify_three_row_atlas import atlas_geometries


def certify(geometry, selected, dimension, paths):
    def widths(w):
        return tuple(w if i in selected else 1 for i in range(len(geometry)))

    def polynomial(w):
        return coefficients(geometry, 4, widths(w))

    fixed = [(length + len(span) - 1) // len(span) for span, length in paths.items()
             if selected.isdisjoint(span)]
    degree = dimension + 1 - max([1, *fixed])
    for start in (2, 4, 8, 16):
        block = [polynomial(w) for w in range(start, start + dimension + 1)]
        if any(len(row) != degree + 1 for row in block):
            continue
        for sample in (start, 2 * start, 32 * start):
            separators = points(polynomial(sample))
            if len(separators) != degree - 1 or any(q <= 0 or p >= 0 for p, q in separators):
                continue
            if any(p * s >= r * q for (p, q),(r, s) in zip(separators,separators[1:])):
                continue
            for i, (p, q) in enumerate(separators, 1):
                sign = (-1) ** (degree - i)
                values = [sign * scaled_value(row, p, q) for row in block]
                if values[0] <= 0 or min(forward_differences(values)) < 0:
                    break
            else:
                for w in range(1, start):
                    row = polynomial(w)
                    if real_root_count(row) < len(row) - 1:
                        diagram = shape(geometry, widths(w))
                        for n in range(dimension + 2):
                            assert count_by_columns(*diagram, 4, n) == tableau_count(*diagram, 4, n)
                        raise RuntimeError(f'Counterexample: {diagram}, alphabet 4, {row}')
                return True
    return False


def search():
    passed = attempted = 0
    for geometry in atlas_geometries(5, 4):
        dimension, paths = template_paths(geometry, 4)
        for size in range(5, len(geometry) + 1):
            for axes in combinations(range(len(geometry)), size):
                attempted += 1
                passed += certify(geometry, set(axes), dimension, paths)
        coefficients.cache_clear()
    print(f'{passed} of {attempted} diagonal families certified')


if __name__ == '__main__':
    search()
