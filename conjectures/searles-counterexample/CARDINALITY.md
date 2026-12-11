# Subset-sum orders grouped by cardinality

Call a strict subset-sum order *cardinality-separated* if every smaller subset precedes every larger subset. This condition concerns the induced order and allows arbitrary positive real weights. For example, seven weights with largest-to-smallest ratio below $4/3$ satisfy it whenever the subset sums are distinct. Adding the same sufficiently large constant to every weight preserves the within-cardinality comparisons and always gives a cardinality-separated order.

For seven cardinality-separated weights, the exact maxima are **13 flippable pairs**, **13 chamber facets**, and **30 disjoint adjacent pairs**. The last quantity permits individual adjacent pairs whose translates may fail to be adjacent. This is the quantity that transfers to coprime consecutive divisors in [Erdős #1100](https://erdosproblems.ai/wiki/problems/divisors/E1100). Counts in the table are per strict order. For eight cardinality-separated weights, the exact maxima are **21 flippable pairs**, **20 chamber facets**, and **49 disjoint adjacent pairs**.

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

## Why the eight-weight facet maximum is 20

The [facet certificates](layered-eight-facets.json) give six distinct orders with 21 flippable pairs, covering every order attaining the enumerated maximum. Each entry lists one flippable pair and several adjacent comparisons in the order after that flip. A positive integer combination of their gap vectors is zero. A positive representation of the flipped order would make all the listed gaps strictly positive, contradicting this identity. Thus every 21-pair order has at least one nonrepresentable flip. The possible extra facet on the positivity boundary in Proposition 1 requires the empty-set/smallest-atom pair to be flippable. The Python replay excludes that pair in each of the six orders, so they have at most 20 facets. Every order with at most 20 flippable pairs already has at most 20 facets by Proposition 1 of the [original paper](https://arxiv.org/abs/1103.3938).

For the order represented by `92 98 109 126 128 130 140 154`, the data also gives positive integer representations of the other 20 flipped orders. The facet argument therefore gives exactly 20 facets. The Python replay verifies all six strict orders and dependence certificates, and all 20 representations. The C++ replay prints the six complete-chamber representatives for comparison with the certificate orders.

## The facet from the layer boundaries

Write the increasing weights as $c+x_1,\ldots,c+x_n$, where $x_1=0$. Separation between the $k$- and $(k+1)$-element subsets is equivalent to $c>T_k$, where
```math
T_k=\sum_{i=n-k+1}^{n}x_i-\sum_{i=1}^{k+1}x_i.
```
Indeed the hardest comparison is between the $k$ largest weights and the $k+1$ smallest. The difference $T_{k+1}-T_k=x_{n-k}-x_{k+2}$ increases the threshold until the middle and decreases it afterwards, with a two-term plateau if $n$ is even. In particular $\max_k T_k$ is the same linear expression $T_{\lfloor(n-1)/2\rfloor}$ throughout the increasing cone.

It follows that the linear change of coordinates replacing $c$ by $c-T_{\lfloor(n-1)/2\rfloor}$ writes the full open chamber as the product of the within-cardinality deviation chamber and a positive ray. The ray contributes exactly one facet, at the central layer boundary. The other facets correspond to walls of the balanced-comparison arrangement. One may count them by checking which flipped orders have positive representations.

## Sharp divisor counts for primes in a fixed multiplicative interval

Fix $L>1$ and let $q_1<\cdots<q_n\le Lq_1$ be primes. If $q_1>L^{n-1}$, every product of $k$ of these primes is smaller than every product of $k+1$: the former is at most $(Lq_1)^k$, and the latter is at least $q_1^{k+1}$. Their logarithms therefore give a cardinality-separated order. Disjoint masks correspond exactly to coprime divisors of the squarefree product.

Conversely, every cardinality-separated order on $n$ weights occurs for arbitrarily large primes in such an interval. Take the deviations $x_i$ of a representing vector, and choose a positive scale $t$ so small that $t(x_n-x_1)<\log L$. Place disjoint short intervals about the points $t x_i$ inside an interval of width less than $\log L$. Choose them short enough that perturbing each $t x_i$ within its interval preserves all equal-cardinality comparisons. This is possible because there are finitely many strict comparisons. For each large $X$, the prime number theorem gives a prime in every interval $[Xe^a,Xe^b]$ obtained by exponentiating one of the chosen intervals $[a,b]$. Their log deviations from $\log X$ realize the required within-cardinality comparisons. The preceding product inequalities apply for all large $X$.

Hence the sharp coprime-consecutive-divisor counts for sufficiently large primes within any fixed factor $L>1$ are **30 for seven primes** and **49 for eight primes**. These statements concern the prime cluster condition. Erdős #1100 asks about the unrestricted growth with the number of primes.

These prime vectors, each with largest-to-smallest ratio less than $21/20$, attain the bounds.

| Primes | Coprime adjacencies |
| --- | ---: |
| `11003 11057 11131 11243 11287 11353 11437` | 30 |
| `10007 10067 10111 10139 10211 10267 10301 10399` | 49 |

The Python verifier checks primality by trial division and counts using sorted integer products and greatest common divisors.

## Seven small integer weights without layer separation

A second exact search allows all subset-sum orders whose seven weights are positive integers at most 100. It visits **245,980,850** increasing vectors with distinct subset sums and finds a maximum of **21** flippable pairs. The vector `2 4 8 16 21 32 64` attains this value. The facet count is at most the flippable-pair count, so any seven-weight integer counterexample to either Fibonacci bound has a largest weight of at least 101. The [separate unrestricted chamber census](SEVEN.md) gives the same maximum of 21 without an integer weight cap.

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
