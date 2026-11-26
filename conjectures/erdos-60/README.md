# How many four-cycles appear immediately above the extremal number? — #60

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** Write `ex(n,C4)` for the maximum edges in an `n`-vertex graph with no four-cycle. Must every graph with more edges contain at least `c sqrt(n)` four-cycles, for some absolute `c>0` and all large `n`? [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/60.lean).

**Known foothold.** [He, Ma and Yang](https://arxiv.org/abs/1912.00986) establish exact supersaturation results at infinitely many orders. Do not repackage those orders as new cases.

**Proposed route.** Count cycles through common-neighbor counts, `#C4=(1/2) sum_{u<v} binom(|N(u) intersect N(v)|,2)`. Search near known extremal constructions and look for a stability lemma at adjacent orders.

**First target.** A new parameter family or a better bound under an additional structural condition.

**Assessment.** Concrete but technically demanding. Even determining the baseline extremal number is difficult at many orders.
