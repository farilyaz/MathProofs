# The smallest largest weight in an eight-weight Searles counterexample

Among strictly representable orders on eight atoms with positive integer weights, the least possible largest weight that violates either Fibonacci bound is **100**. Up to permutation, exactly one weight vector with largest entry at most 100 violates either bound:

```text
6 12 24 33 48 96 98 100
```

It has 256 distinct subset sums, 35 flippable pairs, and 35 chamber facets. Both counts exceed the predicted value of 34. The [Python certificate](verify_compact.py) checks all [35 subset-order flips](minimum-witnesses.csv). The [Lean certificate](SearlesCertificate.lean) checks the same finite data, including a positive point on every wall, in the namespace `Searles.Weight100`. The [facet argument](README.md#integer-replay) applies to these witnesses as well.

## Exhaustive integer search

The search needs only increasing vectors because relabelling preserves the two counts, and equal weights cause a tie. Suppose a prefix has the set of subset sums $S$. Appending a weight $w$ gives the two sets $S$ and $S+w$. A prefix with a tie cannot yield a vector with distinct subset sums, so the search retains precisely the prefixes for which the two sets are disjoint. It also discards a prefix if the sum after appending the largest admissible remaining weights would be below 255. A strict order on 256 subsets needs at least 256 distinct integers between zero and the total weight. All subset sums fit in the bitset because there are eight weights capped at 100 in this replay.

For each completed vector, the search sorts all subsets by weight. For every adjacent pair it cancels their common atoms, recording the resulting oriented disjoint pair $(A,B)$. The pair is flippable exactly when its multiplicity is $2^{8-|A\cup B|}$, since this is the number of possible common translates and each is counted at most once.

The search visits **56,911** strictly representable vectors with largest weight at most 100, and the displayed vector is the only one with more than 34 flippable pairs. Proposition 1 and Corollary 1 of the [original paper](https://arxiv.org/abs/1103.3938) bound each chamber's facet count by its flippable-pair count. Indeed the possible boundary facet is accounted for by the flippable empty-set/smallest-atom pair, which cannot have a representable flip with positive weights. This excludes both kinds of counterexample below 100 and gives uniqueness up to relabelling. The result concerns the **largest integer weight**. The unrestricted eight-atom maxima and the smallest dimension of a counterexample remain open here.

## Replay

From the repository root, use a C++20 compiler for the exhaustive search. The second command can take several minutes.

```sh
c++ -O3 -std=c++20 conjectures/searles-counterexample/verify_minimum.cpp -o /tmp/searles-minimum
/tmp/searles-minimum 100
python3 conjectures/searles-counterexample/verify_compact.py
```

The C++ replay prints its final line as follows.

```text
cap 100 first 1-93 vectors 56911 maximum 35 counterexamples 1
```

To distribute the replay, give the program a cap and an inclusive range for the first weight. Disjoint ranges covering 1 through 93 partition the cap-100 search. The minimality result comes from the C++ enumeration. The Lean certificate covers the weight-100 witness and its walls.
