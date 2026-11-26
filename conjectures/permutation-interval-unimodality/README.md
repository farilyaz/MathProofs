# Rank-unimodality of permutation-pattern intervals

Research candidate from the [original shortlist](../../catalog/FINITE_COUNTEREXAMPLE_SHORTLIST.md).

For permutations `sigma<=pi` in classical pattern containment, count distinct permutations `tau` with `sigma<=tau<=pi` by length. The conjecture asserts that this rank sequence is unimodal. [Vatter, Conjecture 2.2](https://arxiv.org/html/2602.16355v3). A host whose entire pattern downset is nonunimodal would also refute the weaker Conjecture 2.1.

**Search plan, proposed here:** build distinct subpatterns by deleting entries and standardizing, retaining each resulting permutation only once. Vary both interval endpoints. Use permutation symmetries to remove redundant searches, and mutations that change block structure. Search for a valley in the coefficient sequence; unimodality does not require a unique maximum.

**Certificate:** two permutations, the relevant exact rank counts, and independently reproduced containment tests. Counting index subsets instead of distinct resulting patterns would test a different claim.

**Assessment:** more flexible than testing a one-parameter polynomial family, but subpattern storage can grow exponentially. Composition hosts in A4 correspond to layered permutations, so A4 and this entry are related opportunities, not independent conjectures.
