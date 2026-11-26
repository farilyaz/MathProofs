# Excedances of parking functions

Research candidate from the [original shortlist](../../catalog/FINITE_COUNTEREXAMPLE_SHORTLIST.md).

A parking function is a word of positive integers whose sorted entries satisfy `b_i<=i`. Weight each by `t^#{i:w_i>i}`. The conjecture is real-rootedness and consecutive interlacing of the resulting polynomials; the source reports checks through `n=12`. [Author's statement](https://www.symmetricfunctions.com/realRootedOpenProblems.htm).

**Search plan, proposed here:** count by multiplicity vectors or a dynamic program retaining enough information about positions; avoid generating every word individually. Cross-check any optimized method against a direct implementation at small sizes. Sorting a word preserves the parking-function condition but generally changes its excedance statistic, so counting sorted words alone is incorrect.

**Certificate:** a specific `n`, exact coefficients, and an exact failure of real-rootedness; or an adjacent pair failing interlacing.

**Assessment:** a specialized, clearly falsifiable target. More work is needed on counting than on A1–A2. The same source contains failures for a different statistic, peaks; those are not counterexamples to this excedance conjecture.
