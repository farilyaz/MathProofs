# A counterexample to Searles’ Fibonacci conjecture

The positive integer weights

```
35, 73, 96, 143, 192, 402, 420, 804
```

give a strict representable comparative probability order on eight atoms with exactly **35 flippable pairs**. Each of the 35 flips is representable. The corresponding hyperplane-arrangement chamber has **35 facets**. Since the ninth Fibonacci number is 34, this refutes both asserted Fibonacci equalities in Searles’ conjecture.

## Statement and scope

In Section 3 of [Chevyrev, Searles and Slinko, *On the Number of Facets of Polytopes Representing Comparative Probability Orders*](https://arxiv.org/abs/1103.3938), Searles’ conjecture asserts $`M(n)=m(n)=F_{n+1}`$. The paper defines $`m(n)`$ as the maximum number of flippable pairs in a representable order and $`M(n)`$ as the maximum chamber facet count. The certificate gives $`m(8)\ge 35`$ and $`M(8)\ge 35`$. It does not determine the maxima or settle whether the two functions are equal.

## Integer replay

Sort the 256 subsets by their integer weight sums. The sums are all distinct. A flippable pair is an adjacent disjoint pair whose entire orbit under common disjoint translation is adjacent in the same direction. The checker enumerates each adjacent disjoint pair and tests every permitted translate. Exactly 35 pass.

The [witness table](witnesses.csv) gives positive integer weights for each flipped order. The mask columns use bit zero for the first weight. For each row, the checker swaps the adjacent endpoints of every translated pair and independently sorts all subset sums for the proposed new weight vector. The lists agree exactly, there are no ties, and the 35 flipped orders are distinct. The certificate uses only integer arithmetic and the Python standard library. No numerical solver is needed to replay it.

For each flip, the original and new weight vectors lie strictly on the same side of every comparison hyperplane except the one defined by that pair. All swapped comparisons produce that same hyperplane because common weights cancel. In the positive simplex, the segment between the normalized vectors crosses this hyperplane with every other comparison still strict. It therefore crosses a facet. These facets are distinct, since the ordered disjoint pairs have distinct primitive signed vectors. Proposition 1 of the paper gives the chamber's exact facet count from the friendly flip count. Its possible extra boundary facet would require the pair consisting of the empty set and the first atom to be flippable, and the checker rules out that pair.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 verify.py
```

## Lean certificate

From the repository root, run with the toolchain in [lean-toolchain](../../lean-toolchain):

```sh
lake build
```

[SearlesCertificate.lean](SearlesCertificate.lean) checks the positive weights, the strict order of all 256 subsets, the exact flippable-pair count, all 35 distinct flipped orders, and the absence of the possible extra boundary pair. It also checks a positive point on each of the 35 walls. At each wall, precisely the designated translated adjacent comparisons become equal. These are finite checks performed by Lean's kernel. The geometric passage from those checks to facets is the argument above.

## Discovery and credit

The example arose from a search over six-weight circular residue orders, followed by lifting a residue pattern to an ordinary subset-sum order with two binary weights. The exact certificates replay the result independently of the search. See the [contributors](../../CONTRIBUTORS.md) and the [original conjecture](https://arxiv.org/abs/1103.3938).
