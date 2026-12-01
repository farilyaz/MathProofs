"""Test both coefficient tails for long strips with alternating complementary heights."""
from itertools import product
from math import comb

from column_transfer import count_complementary_strip
from search import numerator
from tail_search import moment_obstruction
from wide_run import shape_from_runs


def tails(widths, k, h):
    d = len(widths) * (h * (k - h) - 1) + 1

    def count(n):
        return count_complementary_strip(widths, k, h, n)

    # By reciprocity the first nonzero negative evaluation gives the codegree.
    c = 1
    while c <= d + 1 and count(-c) == 0:
        c += 1
    assert c <= d + 1
    e = d + 1 - c
    size = min(5, e + 1)
    ends = []
    for values in ([count(i) for i in range(size)],
                   [(-1)**d * count(-c-i) for i in range(size)]):
        ends.append([sum((-1)**j * comb(d+1,j) * values[i-j] for j in range(i+1))
                     for i in range(size)])
    return e, ends


def cross_check(widths, k, h):
    runs = []
    bottom = 0
    for i, width in enumerate(widths):
        height = h if i % 2 == 0 else k-h
        runs.append((bottom-height, bottom, width))
        bottom = bottom-height+1
    offset = -runs[-1][0]
    diagram = shape_from_runs([(a+offset,b+offset,w) for a,b,w in runs])
    row = numerator(*diagram,k)
    degree, (head, tail) = tails(widths,k,h)
    assert degree == len(row)-1 and head == row[:len(head)] and tail == row[::-1][:len(tail)]


def search():
    checked = largest = 0
    for k,h in ((6,3),(7,3),(8,3),(8,4),(9,4),(10,5)):
        cross_check((1,3,2),k,h)
        for length, pattern in product((16,47,128), ((1,),(1,2),(1,13),(2,1,31),(1,3,2,7))):
            widths = tuple(pattern[i % len(pattern)] for i in range(length))
            degree, ends = tails(widths,k,h)
            for end in ends:
                failure = moment_obstruction(end,degree)
                if failure:
                    raise RuntimeError(f'Candidate: {k=}, {h=}, {length=}, {pattern=}, minor indices {failure[:2]}')
            checked += 1
            largest = max(largest,degree)
    print(f'{checked} two-ended checks passed; maximum numerator degree {largest}')


if __name__ == '__main__':
    search()
