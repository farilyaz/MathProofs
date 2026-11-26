# How soon can an integer appear as a divisor-prefix sum? — #468

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** List the divisors of `n` greater than 1 as `d1<d2<...`. Let `D_n` consist of their prefix sums `d1`, `d1+d2`, and so on. Put `f(N)=min{n : N in D_n}`. Is `f(N)=o(N)`? Is that at least true for a set of `N` of natural density one? The source also asks how many genuinely new sums each `D_n` introduces. [Statement and discussion](https://www.erdosproblems.com/forum/thread/468).

**Proposed route.** Sieve divisor lists and retain the smallest witness for each sum. Classify unusually large `f(N)/N` by residue class and factorization. Search for identities that realize whole arithmetic families as prefix sums of a smaller integer.

**First target.** A uniform sublinear construction for a specified positive-density family, followed by a literature check. The crucial constraint is *prefix*: arbitrary subsets of divisors solve a different problem.

**Assessment.** My first exploratory pick: simple definitions, exact witnesses, and a possible bridge from data to constructions. No claim that the required identities exist. The public discussion already includes experimental data.
