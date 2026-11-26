# Stieltjes moments from avoiding a single permutation

Research candidate from the [original shortlist](../../catalog/FINITE_COUNTEREXAMPLE_SHORTLIST.md).

For a pattern `beta` of length at least two, put `a_n=|Av_n(beta)|`, including `a_0=1`. Is every such sequence a Stieltjes moment sequence? [Vatter, Question 2.7](https://arxiv.org/html/2602.16355v3); see also [Bostan, Elvey Price, Guttmann and Maillard](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v27i4p20).

**Search plan, proposed here:** obtain exact avoidance counts for patterns outside already established families. Test finite minors of the Hankel matrix `H(i,j)=a_(i+j)` using exact integer determinants. Begin with the inexpensive necessary condition `a_n^2<=a_(n-1)*a_(n+1)`, then test larger minors. Symmetry-equivalent patterns need not be retested.

**Certificate:** one pattern, independently verified required counts, row/column index sets, and a strictly negative determinant. Nonnegative moments on `[0,infinity)` force Hankel total nonnegativity, so that finite certificate refutes the universal claim.

**Assessment:** the determinant is easy to check once the counts are trusted. Computing those counts may be the real bottleneck. Passing a finite collection of minors does not prove the moment property.
