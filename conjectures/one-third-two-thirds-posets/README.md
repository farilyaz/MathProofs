# The 1/3–2/3 conjecture for finite posets

Research candidate from the [original shortlist](../../catalog/FINITE_COUNTEREXAMPLE_SHORTLIST.md).

**Claim:** every finite partial order that is not a chain has an incomparable pair `(x,y)` for which the fraction of linear extensions placing `x` before `y` lies in `[1/3,2/3]`. [Aires, Chan, Pak and Panova, revised October 2026](https://arxiv.org/abs/2609.30888), report a general improvement toward the conjecture, not a full solution.

**Search target:** a finite non-chain poset for which **every** incomparable pair has probability outside that closed interval.

**Search approach:** optimize poset mutations against the best-balanced pair. Count linear extensions by dynamic programming over order ideals; compute the constrained counts for each incomparable pair. Reuse states and use exact integers.

**Certificate:** the partial order, its total extension count `L`, and counts `L_xy` such that, for every incomparable pair, either `3L_xy<L` or `3L_xy>2L`. Include transitivity and non-chain checks. Approximate sampling cannot certify an example close to the boundary.

**Obstacle:** a long-standing, active problem with many solved classes. Exact counting becomes expensive as posets grow. It is a clean search model rather than a likely easy breakthrough.
