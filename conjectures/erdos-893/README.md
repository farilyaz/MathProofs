# Do Mersenne divisor sums grow faster under every doubling? — #893

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** For `f(n)=sum_{k=1}^n tau(2^k-1)`, does `f(2n)/f(n)` tend to infinity? [Source](https://www.erdosproblems.com/893).

**Known foothold.** [Kovač and Luca, revised February 2026](https://arxiv.org/abs/2506.04883), prove that these ratios are unbounded and give conditional divergence results. Unboundedness already rules out every finite limit; proving it again would not settle the remaining question.

**Proposed route.** Use cyclotomic factors and divisibility relations between exponents to control an entire doubling block, including exceptional blocks where the denominator is unusually large.

**First target.** A stronger unconditional lower bound for a controlled class of blocks, checked against the existing paper.

**Assessment.** A precise remaining gap with recent published work. Factoring very large Mersenne numbers can dominate naive experiments; incomplete factorizations must not be treated as exact divisor counts.
