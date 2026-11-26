# Comparing successive triangle-multiplicity thresholds — #600

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** Let `e(n,r)` be the least edge threshold forcing some edge to belong to at least `r` triangles, among graphs in which every edge belongs to a triangle. For each fixed `r>=2`, do `e(n,r+1)-e(n,r)` tend to infinity and `e(n,r+1)/e(n,r)` tend to 1? [Source](https://www.erdosproblems.com/600).

**Known foothold.** The source records `e(n,r)=o(n^2)` for fixed `r`.

**Proposed route.** Maximize edge count subject to every edge lying in between 1 and `r-1` triangles. Compare extremizers at successive `r`, looking for a transformation that changes the multiplicity cap at controlled edge cost.

**First target.** A comparison inequality for a restricted graph family at `r=2,3`.

**Assessment.** Two focused asymptotic questions with an exact finite optimization model. Numerical agreement at small orders will not establish either limit.
