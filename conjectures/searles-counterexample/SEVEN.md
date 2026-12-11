# The seven-atom Fibonacci witness

The weights **2, 4, 8, 16, 21, 32, 64** realize a strict order with exactly 21 flippable pairs. All 21 flips have positive integer representations and give distinct facets. This attains the Fibonacci value $F_8=21$ at seven atoms. The inequalities $m(7)\ge21$ and $M(7)\ge21$ are also instances of Theorem 3 of the original paper. [Chevyrev, Searles and Slinko](https://arxiv.org/abs/1103.3938)

The [Lean certificate](SearlesSeven.lean) checks the strict order of all 128 subsets, enumerates the flippable pairs by testing every common translate, and checks one positive representation for each flipped order. It also checks a positive vector on each of the 21 walls where exactly the designated comparisons become equal. The [facet argument](README.md#integer-replay) explains how the wall data gives the claimed facets.

Run from the repository root with the pinned Lean toolchain.

```sh
lake build SearlesSeven
lake env leanchecker SearlesSeven
```
