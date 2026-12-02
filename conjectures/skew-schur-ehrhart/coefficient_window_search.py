"""Search interior windows of complementary-strip Ehrhart numerators."""

from itertools import product
from math import comb

from long_strip_search import full_numerator, strip_shape, tails
from search import certified_root_count, numerator, primitive, real_root_count


def window_polynomial(row, start, width):
    """Differentiate, reverse, differentiate, and reverse to isolate a window."""
    degree = len(row) - 1
    return primitive([row[start + j] * comb(start + j, start)
                      * comb(degree - start - j, degree - start - width)
                      for j in range(width + 1)])


def search():
    checked = windows = largest = 0
    for alphabet, height in ((6, 3), (7, 3), (8, 3), (8, 4), (9, 4), (10, 5)):
        for length, pattern in product((24, 32), ((1, 1, 19, 2, 1, 3, 41), (1, 13, 1, 1, 1, 5, 23))):
            widths = tuple(pattern[i % len(pattern)] for i in range(length))
            degree, (head, tail) = tails(widths, alphabet, height)
            row = full_numerator(widths, alphabet, height, degree)
            assert row[:len(head)] == head and row[::-1][:len(tail)] == tail
            width = 6
            for start in range(degree - width + 1):
                window = window_polynomial(row, start, width)
                if certified_root_count(window) < width:
                    assert real_root_count(window) < width
                    diagram = strip_shape(widths, alphabet, height)
                    assert numerator(*diagram, alphabet) == row
                    raise RuntimeError(f'Verified counterexample: {diagram=}, {alphabet=}, {start=}, {window=}')
                windows += 1
            largest = max(largest, degree)
            checked += 1
        print(f'Alphabet {alphabet}, starting height {height}: four numerators checked', flush=True)
    print(f'{windows} degree-six windows passed across {checked} numerators, maximum degree {largest}')


if __name__ == '__main__':
    search()
