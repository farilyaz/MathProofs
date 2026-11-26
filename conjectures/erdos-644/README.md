# When local two-point hitting sets force a small global hitting set — #644

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** For families of `k`-element sets, suppose every subfamily of at most `r` sets can be hit by two points. Let `f(k,r)` be the smallest universal bound on the size of a hitting set for the whole family. Is `f(k,7)=(3/4+o(1))k`? More generally, does `f(k,r)/k` converge for every fixed `r>=3`? This at-most convention avoids vacuity for families with fewer than `r` members. [Source](https://www.erdosproblems.com/644).

**Known foothold.** The source gives exact answers for `r=3,4,5,6`, ending with `f(k,6)=k`.

**Proposed route.** Encode small incidence matrices and search for extremal templates. Try expanding a finite template into arbitrarily large uniform set systems, or derive weighted inequalities from the local hitting condition.

**First target.** Improve a rigorously checked lower or upper bound at `r=7`, even for a structured family.

**Assessment.** An attractive combination of a specific next parameter and explicit nearby solved cases. Finite optimization may suggest a proof, but does not establish the asymptotic constant.
