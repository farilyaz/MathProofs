# A positive proportion of cubes with unique pair sums — #1206

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** Does `{1^3,...,N^3}` contain a Sidon subset of size at least `cN` for an absolute `c>0` and all sufficiently large `N`? A stronger companion asks for a positive lower-density infinite set of indices whose cubes form a Sidon set. [Source](https://www.erdosproblems.com/1206).

**Known foothold.** [Garaev, Garayev and Konyagin, revised May 2026](https://arxiv.org/abs/2602.08807), prove short-interval results, including intervals of index length `N^(4/7-epsilon)` without nontrivial equal cube sums for infinitely many `N`. This does not give a positive proportion of `[N]`.

**Proposed route.** Build a hypergraph of collisions `a^3+b^3=c^3+d^3`; seek large independent sets and classify the troublesome collision patterns. Include collisions with repeated indices correctly.

**First target.** Prove a deletion bound for a new structured family of indices.

**Assessment.** Easy to experiment with, theoretically hard, and demonstrably active. It is here for its clean computational representation, not obscurity.
