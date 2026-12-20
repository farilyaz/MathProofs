# Excedances of permutations with no short cycles

See the [research report](REPORT.md) for the single-cycle proof, an exact search through size 55, and an obstruction to a termwise interlacing proof. The [verifier](verify.py) and [coverage record](results.json) accompany it.

Research candidate from the [original shortlist](../../catalog/FINITE_COUNTEREXAMPLE_SHORTLIST.md).

For `k>=3`, let `E(n,k;t)` count permutations of `[n]` whose cycles all have length at least `k`, weighted by `t` to the number of indices `i` with `pi(i)>i`. The conjecture asserts real-rootedness and consecutive interlacing for `n>=k`. The author reports checks through `k<=6, n<=22`. [Alexandersson's problem page](https://www.symmetricfunctions.com/realRootedOpenProblems.htm).

**Search plan, proposed here:** use the published recurrence or the cycle exponential generating function instead of enumerating `n!` permutations. Explore larger cycle cutoffs as well as larger `n`. Repeated numerical root collisions are worth inspecting, but are not themselves failures.

**Certificate:** give `(n,k)`, the exact integer coefficient list, and a Sturm-sequence count showing fewer real roots, counted with multiplicity, than the degree. Strip repeated factors correctly. Alternatively, isolate the real roots of two adjacent polynomials and show their order violates the source's interlacing convention. A failed interlacing pair refutes that part even if both polynomials are real-rooted.

**Why prioritize it:** parameter changes are cheap once the recurrence is implemented. That does not imply a counterexample exists.

## Direct enumeration check through size 8

The file [verify_direct.py](verify_direct.py) enumerates every permutation of `[n]` for `3 <= n <= 8`, keeps those whose shortest cycle has length at least `k`, and counts them by excedance number. It compares every coefficient with the insertion recurrence for each eligible cutoff `3 <= k <= n`, and checks the total against the cycle count: `(n-1)!` single cycles for `n < 2k`, plus the two-`k`-cycle permutations at the transition `n = 2k`.

From the repository root, with only the Python standard library:

```sh
python3 conjectures/long-cycle-excedances/verify_direct.py
```

The expected output lists all 21 `(n,k)` rows through `n=8`, marks the transitions `(n,k)=(6,3)` and `(n,k)=(8,4)`, and ends with:

```text
Checked 21 (n,k) rows through n=8: enumeration agrees with the recurrence for every coefficient.
Transitions at n=2k covered: (n,k)=(6,3), (n,k)=(8,4).
```

This standalone check does not need the pinned dependencies of [verify.py](verify.py); that verifier covers the larger exact search.
