# Every prescribed number of appearances in Pascal’s half-triangle? — #849

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** For every integer `t>=1`, is there an integer `a` for which `binom(n,k)=a`, with `1<=k<=n/2`, has exactly `t` solutions? [Source](https://www.erdosproblems.com/forum/thread/849).

**Known foothold.** The source gives `a=120` for `t=3` and `a=3003` for `t=4`. Count only the half-triangle, so reflected entries do not double the answer. This formulation must not be confused with the more familiar bounded-multiplicity version of Singmaster’s conjecture.

**Proposed route.** Enumerate coefficient collisions, then use exact inversion of `binom(n,k)` to certify all representations of any candidate. Look for parametric identities yielding multiple distinct representations.

**First target.** A previously unknown certified multiplicity example or a theorem about a restricted family of collisions.

**Assessment.** Accessible experimentation, difficult Diophantine theory. A finite search certificate for a new multiplicity would be meaningful; no finite search can establish the statement for every `t`. This is not especially obscure within combinatorial number theory.
