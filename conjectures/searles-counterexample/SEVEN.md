# The exact seven-atom maxima

The maximum number of flippable pairs and the maximum number of facets are both **21** on seven atoms.

The weights **2, 4, 8, 16, 21, 32, 64** realize a strict order with exactly 21 flippable pairs. All 21 flips have positive integer representations and give distinct facets. This attains the Fibonacci value $F_8=21$ at seven atoms. The inequalities $m(7)\ge21$ and $M(7)\ge21$ are also instances of Theorem 3 of the original paper. [Chevyrev, Searles and Slinko](https://arxiv.org/abs/1103.3938)

The [Lean certificate](SearlesSeven.lean) checks the strict order of all 128 subsets, enumerates the flippable pairs by testing every common translate, and checks one positive representation for each flipped order. It also checks a positive vector on each of the 21 walls where exactly the designated comparisons become equal. The [facet argument](README.md#integer-replay) explains how the wall data gives the claimed facets.

Run from the repository root with the pinned Lean toolchain.

```sh
lake build SearlesSeven
lake env leanchecker SearlesSeven
```

## Exhaustive upper bound

The exact chamber census visited **214,580,603** strict seven-atom orders up to relabelling. Its largest flippable-pair count was **21**. The chamber total agrees with the published count of strict comparative probability orders. [OEIS A009997](https://oeis.org/A009997)

Normalize the largest weight to 1 and sort the remaining positive weights. Ties between two subsets give ternary comparison normals after cancelling their common atoms. There are 344 distinct comparison hyperplanes entering the interior of this six-dimensional simplex. The [census code](../erdos-1100/strict_orders.cpp) splits the simplex exhaustively along these planes using exact homogeneous integer vertex coordinates. Each full-dimensional cell has a strict integer representative after clearing denominators. The signs are constant on the interior, and every strict order is covered. The [enumeration argument](../erdos-1100/README.md#why-the-chamber-census-gives-an-upper-bound) describes the exact cut and edge tests.

The census scores flippable pairs using the first half of each subset order. Complementation reverses the order. The central adjacent pair consists of complementary masks and contributes one flippable pair. For a normalized disjoint pair with a nonempty free set of unused atoms, each translated edge is reflected to the same normalized orientation using the complementary translate within that free set. Exactly one edge in each reflected pair lies in the first half. Thus testing half of the possible translates in the lower half gives exactly the full-order flippability test.

Proposition 1 of the original paper bounds each chamber's number of facets by its number of flippable pairs. Together with the Lean-checked witness above, this proves $m(7)=M(7)=21$. The original paper gives the Fibonacci maxima through six atoms. The [eight-atom counterexample](README.md) therefore gives the first failure of either Fibonacci equality in dimensions three and higher.

The exhaustive upper bound replays in C++. The Lean certificate covers the seven-atom lower witness and its walls.

```sh
c++ -O3 -std=c++17 -pthread -DWEIGHT_COUNT=7 conjectures/erdos-1100/strict_orders.cpp -o /tmp/searles-seven-orders
/tmp/searles-seven-orders
```
