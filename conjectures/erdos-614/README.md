# Minimum edges forcing a high degree in every small induced subgraph — #614

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** Determine the minimum `f(n,k)` edges in an `n`-vertex graph such that every induced subgraph on `k+2` vertices has maximum degree at least `k`. [Source](https://www.erdosproblems.com/614).

**Known reduction.** A January 2026 [researcher comment](https://www.erdosproblems.com/forum/thread/614) gives a finite forbidden-family formulation in the complement. It identifies `f(n,1)=binom(n,2)-floor(n^2/4)` and `f(n,2)=binom(n,2)-ex(n,C4)`, and supplies a forbidden family for `k=3`. This reduction is existing work, not a proposed discovery here.

**Proposed route.** Verify that reduction, generate the minimal forbidden family for the next parameter, then use exact search to identify extremizers.

**First target.** A previously unknown finite value with a certificate, or a structural theorem for a restricted extremal family. Check published graph tables first.

**Assessment.** One of the best entries for producing a concrete, reviewable result. A public researcher has expressed interest and reported partial work, so it does not satisfy “nobody working on it.”
