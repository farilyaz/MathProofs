# Can optimal Sidon sets jump twice in a short interval? — #155

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** Let `F(N)` be the largest size of a Sidon subset of `[N]`. For every fixed positive integer `k`, is `F(N+k)<=F(N)+1` once `N` is sufficiently large? [Source](https://www.erdosproblems.com/155).

**Proposed route.** Compute certified optima, not just large constructions, using SAT or integer programming. Examine optimizers when `F` increases. Try a translation or deletion lemma that turns an optimizer in `[N+k]` into a sufficiently large Sidon subset of `[N]`.

**First target.** A nontrivial fixed `k>=2` under a structural hypothesis on the optimizer. The `k=1` case follows immediately by deleting the new endpoint and is not research progress.

**Assessment.** A good proof-search candidate with checkable finite cases. A finite violation cannot refute an “eventually” statement; refutation needs arbitrarily large violations for the same fixed `k`.
