"""Search the two height-two runs where consecutive-width interlacing first failed in our scan."""
from itertools import combinations_with_replacement
from math import comb

from column_transfer import count_height_two_strip
from search import certified_root_count, dimension, numerator, real_root_count
from wide_run import shape_from_runs


def search():
    checked = 0
    for k in range(8, 21):
        for a, b in combinations_with_replacement(range(1, 7), 2):
            outer, inner = shape_from_runs([(1, 3, a), (0, 2, b)])
            h = numerator(outer, inner, k)
            if certified_root_count(h) != len(h) - 1:
                d = dimension(outer, inner, k)
                counts = [count_height_two_strip((a, b), k, n) for n in range(d + 2)]
                replay = [sum((-1)**j * comb(d+1, j) * counts[n-j] for j in range(n+1))
                          for n in range(d + 2)]
                assert replay == h + [0] * (len(replay) - len(h))
                assert real_root_count(h) < len(h) - 1
                print('Verified counterexample', outer, inner, k, h)
                return
            checked += 1
    print(f'{checked} complete numerators certified real-rooted')


if __name__ == '__main__':
    search()
