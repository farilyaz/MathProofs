# Excedances of permutations with no short cycles

See the [research report](REPORT.md) for the single-cycle proof, an exact search through size 55, and an obstruction to a termwise interlacing proof. The [verifier](verify.py) and [coverage record](results.json) accompany it.

Research candidate from the [original shortlist](../../catalog/FINITE_COUNTEREXAMPLE_SHORTLIST.md).

For `k>=3`, let `E(n,k;t)` count permutations of `[n]` whose cycles all have length at least `k`, weighted by `t` to the number of indices `i` with `pi(i)>i`. The conjecture asserts real-rootedness and consecutive interlacing for `n>=k`. The author reports checks through `k<=6, n<=22`. [Alexandersson's problem page](https://www.symmetricfunctions.com/realRootedOpenProblems.htm).

**Search plan, proposed here:** use the published recurrence or the cycle exponential generating function instead of enumerating `n!` permutations. Explore larger cycle cutoffs as well as larger `n`. Repeated numerical root collisions are worth inspecting, but are not themselves failures.

**Certificate:** give `(n,k)`, the exact integer coefficient list, and a Sturm-sequence count showing fewer real roots, counted with multiplicity, than the degree. Strip repeated factors correctly. Alternatively, isolate the real roots of two adjacent polynomials and show their order violates the source's interlacing convention. A failed interlacing pair refutes that part even if both polynomials are real-rooted.

**Why prioritize it:** parameter changes are cheap once the recurrence is implemented. That does not imply a counterexample exists.
