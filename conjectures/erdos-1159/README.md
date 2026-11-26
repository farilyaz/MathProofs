# Blocking every line without putting many selected points on one — #1159

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** Is there an absolute constant `C` such that every finite projective plane has a point set `S` satisfying `1<=|S intersect L|<=C` for every line `L`? [Source](https://www.erdosproblems.com/1159).

**Known foothold.** The source reports a logarithmic upper bound in the plane’s order in place of a constant.

**Proposed route.** Use one Boolean variable per point, with lower and upper incidence constraints for every line. Search for small solutions and symmetry, then test whether the pattern has an algebraic construction.

**First target.** An improved construction for an infinite, explicitly defined family of planes, after checking the blocking-set literature.

**Assessment.** Particularly suitable for exact optimization and independent certificate checking. A theorem only for planes over finite fields would not settle the question for all finite projective planes.
