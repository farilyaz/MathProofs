# Subset-sum orders grouped by cardinality

Call a strict subset-sum order *cardinality-separated* if every smaller subset precedes every larger subset. This condition concerns the induced order and allows arbitrary positive real weights. For example, seven weights with largest-to-smallest ratio below $4/3$ satisfy it whenever the subset sums are distinct. Adding the same sufficiently large constant to every weight preserves the within-cardinality comparisons and always gives a cardinality-separated order.

For seven cardinality-separated weights, the exact maxima are **13 flippable pairs**, **13 chamber facets**, and **30 disjoint adjacent pairs**. The last quantity permits individual adjacent pairs whose translates may fail to be adjacent. This is the quantity that transfers to coprime consecutive divisors in [Erdős #1100](https://erdosproblems.ai/wiki/problems/divisors/E1100). Counts in the table are per strict order. For eight cardinality-separated weights, the exact maxima are **21 flippable pairs** and **49 disjoint adjacent pairs**.

| Weights | Flippable pairs | Disjoint adjacencies |
| --- | ---: | ---: |
| `32 44 48 50 53 56 64` | 13 | 26 |
| `68 74 82 94 98 105 114` | 11 | 30 |
| `92 98 109 126 128 130 140 154` | 21 | 43 |
| `196 216 229 238 260 276 286 316` | 15 | 49 |

All 13 flips of the first vector are representable, as checked by [exact integer witnesses](layered-seven-witnesses.csv). Interpolating between the original and flipped positive representations gives a point on each of the 13 walls, by the [facet argument for the main result](README.md#integer-replay). Since every facet is counted by the flippable-pair bound, 13 is sharp for facets as well.

## Exhaustive enumeration of the real orders

Relabel the weights so that they are increasing. Subtract the smallest weight and divide the deviations by twice their range. The two extreme deviations are now zero and one half, and the other $n-2$ coordinates lie in the open sorted simplex between them. This normalization preserves every equal-cardinality comparison. The comparisons between different cardinalities are fixed by the cardinality-separated condition, so only the equal-cardinality comparisons need to be enumerated.

The hyperplanes for equal-cardinality comparisons have ternary coefficient vectors with coordinate sum zero. Once the extreme deviations are fixed, these are affine walls in the sorted simplex. Keep those that enter its interior. Conversely any interior point away from the walls gives strict within-layer orders, and adding the same sufficiently large constant to all represented weights separates the layers.

The checker splits the simplex along each wall, using exact homogeneous vertex coordinates. It splits a full-dimensional polytope only when its vertices occupy both strict sides. On either side, the new vertices are old vertices on that side or intersections with old crossing edges. Two distinct vertices share an edge precisely when their common active constraint normals have rank $n-3$. Each resulting full-dimensional cell gives a strict sample by taking a positive convex combination of all its vertices. At seven weights the 70 interior walls give **52,956 chambers**. At eight weights the 231 interior walls give **57,475,886 chambers**. The eight-weight histogram has 6 orders with 21 flippable pairs and 212 with 49 disjoint adjacencies.

For each sample, the checker sorts all subset sums. It tests adjacent masks for disjointness, and also cancels their intersections to count normalized pairs. A normalized pair with support size $d$ is flippable exactly when every one of its $2^{n-d}$ common translates occurs. The [small Python checker](verify_cardinality.py) independently tests every translate of each candidate for the four displayed orders.

## Seven small integer weights without layer separation

A second exact search allows all subset-sum orders whose seven weights are positive integers at most 100. It visits **245,980,850** increasing vectors with distinct subset sums and finds a maximum of **21** flippable pairs. The vector `2 4 8 16 21 32 64` attains this value. The facet count is at most the flippable-pair count, so any seven-weight integer counterexample to either Fibonacci bound has a largest weight of at least 101. The unrestricted seven-weight case is still open here.

To enumerate the bounded vectors, keep all signed differences of the prefix. Appending a weight shifts those differences by that weight, its negative, or zero. An appended weight ties two subsets precisely when it belongs to the old signed difference set. For the last two new weights $w<v$, it is equivalent to exclude $w$, $v$, $v-w$, and $v+w$ from the old set. The program excludes prefixes that cannot reach total 127, since a tie-free seven-weight order needs 128 distinct nonnegative integer sums. It then scores each surviving vector by the adjacency rule above.

## Replay

From the repository root, compile the exact chamber checker with a C++17 compiler and the bounded search with a C++20 compiler. The exhaustive replays can take several minutes each.

```sh
proof=conjectures/searles-counterexample
c++ -O3 -std=c++17 -DWEIGHT_COUNT=7 "$proof/cardinality_chambers.cpp" -o /tmp/cardinality-seven
/tmp/cardinality-seven
c++ -O3 -std=c++17 -DWEIGHT_COUNT=8 "$proof/cardinality_chambers.cpp" -o /tmp/cardinality-eight
/tmp/cardinality-eight
python3 "$proof/verify_cardinality.py"

c++ -O3 -std=c++20 "$proof/verify_small_seven.cpp" -o /tmp/small-seven
/tmp/small-seven 100 1 94
```

The bounded search can be divided into disjoint inclusive ranges of the smallest weight, collectively covering 1 through 94. Sum the eligible vector counts and take the maximum of the shard maxima.
