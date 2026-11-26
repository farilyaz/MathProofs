# Maximum gaps among integers having a divisor in a narrow window — #693

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** Fix `k>=2`. Sort the integers in `[n,n^k]` having a divisor strictly between `n` and `2n`. Is every gap between successive such integers at most `(log n)^C`, for an absolute exponent `C`, once `n` is sufficiently large depending on `k`? [Source](https://www.erdosproblems.com/693).

**Proposed route.** Mark multiples of each divisor in the window with a segmented sieve. Inspect maximal unmarked intervals and model their residue obstructions. Try to rule out long gaps using overlapping arithmetic progressions.

**First target.** A sharper bound in a specified subrange or an explicit family of gap constructions.

**Assessment.** An approachable computational entry with a difficult uniform theorem behind it. The strict divisor-window endpoints and the dependence of constants on `k` matter.
