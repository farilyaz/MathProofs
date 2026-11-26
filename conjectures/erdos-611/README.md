# Hitting all maximal cliques when each is large — #611

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** Fix `c>0`. If every maximal clique of an `n`-vertex graph has at least `cn` vertices, must there be a set of `o(n)` vertices meeting every maximal clique, uniformly over these graphs? [Formal statement and references](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/611.lean).

**Proposed route.** Enumerate maximal cliques, then solve the hitting-set problem exactly. Test whether difficult examples arise from blow-ups of smaller graphs. Try to exploit restrictions on families that can actually occur as maximal cliques.

**First target.** A quantitative sublinear theorem for a previously untreated graph class or blow-up family.

**Assessment.** An appealing structural question. Generic set-cover estimates may lose precisely the graph-specific information needed; results for restricted graph classes already exist. “Maximal” means inclusion-maximal, not just the cliques of maximum size.
