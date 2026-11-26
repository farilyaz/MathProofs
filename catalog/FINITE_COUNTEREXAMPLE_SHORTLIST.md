# Open problems that one finite counterexample could settle

Checked: **26 November 2026**. Companion to `OPEN_MATH_PROBLEMS_REFERENCE.md`.

These ten targets fit the requested logic: **one finite, exactly verified object can give a complete negative answer to the stated universal claim**. The search space across all sizes remains infinite. Failure within a finite search range proves only that bounded result.

I would start with **A1, A2, and A4**, then A3. This ranks ease of building an informative search, not the likelihood that the conjecture is false. The first shortlist favors relatively specialized questions. The second contains established, heavily investigated problems and is included for comparison, not as a recommendation to brute-force them.

The cited sources present the included general questions as unresolved; I did not locate a full resolution in the searches made for this file. This is a dated screen, not exhaustive certification of openness. In particular, Vatter's November 2026 survey explicitly retains some historical problem statements despite subsequent developments; its final progress notes were checked as well. None of these entries is certified to have no active researchers. No new counterexample search was run while preparing this reference.

## Shortlist A: better starting points for a small research project

| ID | Search object | What would settle the stated claim negatively? | My practical assessment |
|---|---|---|---|
| A1 | Long-cycle permutation polynomial | One polynomial with a nonreal zero, or one failed interlacing pair | Particularly easy to generate exactly |
| A2 | Set-partition polynomial | One nonreal-rooted polynomial or failed interlacing pair | Good recurrence-based search |
| A3 | Parking-function polynomial | One nonreal-rooted polynomial or failed interlacing pair | Clear target; efficient counting is the challenge |
| A4 | Integer composition | One nonunimodal rank sequence | Small witness format; highly structured search |
| A5 | Pair of permutations | One nonunimodal interval rank sequence | Flexible search space; avoid duplicate patterns |
| A6 | Pattern-avoidance counting sequence | One negative finite Hankel minor | Exact determinant certificate; enumeration can be costly |

### A1. Excedances of permutations with no short cycles

For `k>=3`, let `E(n,k;t)` count permutations of `[n]` whose cycles all have length at least `k`, weighted by `t` to the number of indices `i` with `pi(i)>i`. The conjecture asserts real-rootedness and consecutive interlacing for `n>=k`. The author reports checks through `k<=6, n<=22`. [Alexandersson's problem page](https://www.symmetricfunctions.com/realRootedOpenProblems.htm).

**Search plan, proposed here:** use the published recurrence or the cycle exponential generating function instead of enumerating `n!` permutations. Explore larger cycle cutoffs as well as larger `n`. Repeated numerical root collisions are worth inspecting, but are not themselves failures.

**Certificate:** give `(n,k)`, the exact integer coefficient list, and a Sturm-sequence count showing fewer real roots, counted with multiplicity, than the degree. Strip repeated factors correctly. Alternatively, isolate the real roots of two adjacent polynomials and show their order violates the source's interlacing convention. A failed interlacing pair refutes that part even if both polynomials are real-rooted.

**Why prioritize it:** parameter changes are cheap once the recurrence is implemented. That does not imply a counterexample exists.

### A2. Counting blocks above a size threshold

For set partitions of `[n]`, let `P(n,j;t)` mark the number of blocks of size at least `j`. Real-rootedness and consecutive interlacing are conjectured; `j=4` is the first open cutoff. The source reports checks through `j<=6, n<=40`. [Author's statement](https://www.symmetricfunctions.com/realRootedOpenProblems.htm).

**Search plan, proposed here:** compute coefficients with dynamic programming on the block containing label 1. A directly derived recurrence is

```text
P(0,j;t) = 1
P(n,j;t) = sum_{r=1}^n binom(n-1,r-1) * t^[r>=j] * P(n-r,j;t).
```

Here `[r>=j]` is 1 when true and 0 otherwise. Validate against direct set-partition enumeration at small `n`, then vary `j` and `n` independently. Cases with `j>n` are constant polynomials and teach nothing.

**Certificate:** exact coefficients plus an exact root-count or interlacing violation. One integer parameter pair suffices; no infinite family is required.

**Why prioritize it:** this recurrence gives a compact search program and a second, independent way to verify candidate coefficients. Useful searches need not enumerate the Bell-number-sized family itself.

### A3. Excedances of parking functions

A parking function is a word of positive integers whose sorted entries satisfy `b_i<=i`. Weight each by `t^#{i:w_i>i}`. The conjecture is real-rootedness and consecutive interlacing of the resulting polynomials; the source reports checks through `n=12`. [Author's statement](https://www.symmetricfunctions.com/realRootedOpenProblems.htm).

**Search plan, proposed here:** count by multiplicity vectors or a dynamic program retaining enough information about positions; avoid generating every word individually. Cross-check any optimized method against a direct implementation at small sizes. Sorting a word preserves the parking-function condition but generally changes its excedance statistic, so counting sorted words alone is incorrect.

**Certificate:** a specific `n`, exact coefficients, and an exact failure of real-rootedness; or an adjacent pair failing interlacing.

**Assessment:** a specialized, clearly falsifiable target. More work is needed on counting than on A1–A2. The same source contains failures for a different statistic, peaks; those are not counterexamples to this excedance conjecture.

### A4. Unimodality of composition ideals

A composition is a finite word of positive integers. Write `u<=w` if `u` embeds as a subsequence of `w`, with each entry at most its matched entry. Count **distinct words** `u`, not embeddings, by their weight `sum(u_i)`. Is the resulting rank sequence always unimodal? The unrestricted conjecture remains open in [Lizhong Chen's October 2026 revision](https://ssrn.com/abstract=7385218), which proves the case of at most six parts.

**Search plan, proposed here:** start with at least seven parts. Explore alternating small/large entries, asymmetric peaks, and several separated peaks. Use canonical sets of words or a deduplicating automaton. Optimize for a strict drop followed later by a strict rise in the rank sequence. Reduce any candidate by deleting or decreasing entries while retaining failure.

**Certificate:** the host word, its complete rank coefficient list, and reproducible distinct-subword enumeration showing the drop and later rise. A visible failure in a prefix of the sequence is already enough once the affected coefficients are exact.

**Assessment:** particularly attractive for searching many shapes rather than extending one numerical sequence. Known partial theorems should prune the search. A newly surfaced [November manuscript](https://arxiv.org/abs/2611.28619) reports additional one-descent and bitonic cases; inspect its current text before treating those families as untreated.

### A5. Rank-unimodality of permutation-pattern intervals

For permutations `sigma<=pi` in classical pattern containment, count distinct permutations `tau` with `sigma<=tau<=pi` by length. The conjecture asserts that this rank sequence is unimodal. [Vatter, Conjecture 2.2](https://arxiv.org/html/2602.16355v3). A host whose entire pattern downset is nonunimodal would also refute the weaker Conjecture 2.1.

**Search plan, proposed here:** build distinct subpatterns by deleting entries and standardizing, retaining each resulting permutation only once. Vary both interval endpoints. Use permutation symmetries to remove redundant searches, and mutations that change block structure. Search for a valley in the coefficient sequence; unimodality does not require a unique maximum.

**Certificate:** two permutations, the relevant exact rank counts, and independently reproduced containment tests. Counting index subsets instead of distinct resulting patterns would test a different claim.

**Assessment:** more flexible than testing a one-parameter polynomial family, but subpattern storage can grow exponentially. Composition hosts in A4 correspond to layered permutations, so A4 and this entry are related opportunities, not independent conjectures.

### A6. Stieltjes moments from avoiding a single permutation

For a pattern `beta` of length at least two, put `a_n=|Av_n(beta)|`, including `a_0=1`. Is every such sequence a Stieltjes moment sequence? [Vatter, Question 2.7](https://arxiv.org/html/2602.16355v3); see also [Bostan, Elvey Price, Guttmann and Maillard](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v27i4p20).

**Search plan, proposed here:** obtain exact avoidance counts for patterns outside already established families. Test finite minors of the Hankel matrix `H(i,j)=a_(i+j)` using exact integer determinants. Begin with the inexpensive necessary condition `a_n^2<=a_(n-1)*a_(n+1)`, then test larger minors. Symmetry-equivalent patterns need not be retested.

**Certificate:** one pattern, independently verified required counts, row/column index sets, and a strictly negative determinant. Nonnegative moments on `[0,infinity)` force Hankel total nonnegativity, so that finite certificate refutes the universal claim.

**Assessment:** the determinant is easy to check once the counts are trusted. Computing those counts may be the real bottleneck. Passing a finite collection of minors does not prove the moment property.

## Shortlist B: finite counterexamples would work, but these are harder bets

### B1. Erdős–Gyárfás: avoiding all power-of-two cycles

**Claim:** every finite simple graph of minimum degree at least 3 contains a simple cycle of length `4,8,16,...`.

**Search target:** one graph with every degree at least 3 and no cycle of any power-of-two length up to its vertex count.

**Search approach:** use degree-preserving graph mutations and SAT constraints, guided by structural restrictions on minimal counterexamples. Cubic graphs are a useful subfamily, but failure to find a cubic example says nothing decisive about all graphs.

**Certificate:** adjacency list; degree check; exact exclusion of each relevant cycle length, preferably with independently replayable unsatisfiability certificates.

**Prior-search obstacle:** [Ducoffe and Dumitru, September 2026](https://arxiv.org/abs/2609.28594), report verification through 40 vertices for all graphs, 66 for bipartite graphs, and 48 for cubic graphs. These are author-reported ranges, not computations replayed here. This is an active, established conjecture, not an obscure untouched target.

### B2. Tuza's triangle packing–covering conjecture

**Claim:** `tau(G)<=2 nu(G)`, where `tau` is the minimum number of edges meeting every triangle and `nu` is the largest number of edge-disjoint triangles. [Statement and a 2026 partial theorem](https://arxiv.org/abs/2608.06538).

**Search target:** a finite graph violating the inequality.

**Search approach:** enumerate triangles and solve their packing and covering integer programs. Use heuristic graph search to find candidates, then certify the optima. An apparent violation from a suboptimal packing is meaningless.

**Certificate:** it is enough to prove `nu<=r` and `tau>=2r+1` for some integer `r`. Thus one needs upper bounds on packings and lower bounds on covers, not merely feasible examples of each. SAT or branch-and-bound certificates can establish those bounds.

**Obstacle:** substantial known classes and recent degree-bound results must be excluded first. The August paper proves maximum degree at most 7; later work may cover more. The [current formalization project](https://samuelschlesinger.github.io/open-conjecture-formalizations/graph-theory/tuza/) still presents the unrestricted inequality as open. This is a famous hard problem, included for its clean finite certificate format.

### B3. The 1/3–2/3 conjecture for finite posets

**Claim:** every finite partial order that is not a chain has an incomparable pair `(x,y)` for which the fraction of linear extensions placing `x` before `y` lies in `[1/3,2/3]`. [Aires, Chan, Pak and Panova, revised October 2026](https://arxiv.org/abs/2609.30888), report a general improvement toward the conjecture, not a full solution.

**Search target:** a finite non-chain poset for which **every** incomparable pair has probability outside that closed interval.

**Search approach:** optimize poset mutations against the best-balanced pair. Count linear extensions by dynamic programming over order ideals; compute the constrained counts for each incomparable pair. Reuse states and use exact integers.

**Certificate:** the partial order, its total extension count `L`, and counts `L_xy` such that, for every incomparable pair, either `3L_xy<L` or `3L_xy>2L`. Include transitivity and non-chain checks. Approximate sampling cannot certify an example close to the boundary.

**Obstacle:** a long-standing, active problem with many solved classes. Exact counting becomes expensive as posets grow. It is a clean search model rather than a likely easy breakthrough.

### B4. A new Erdős–Selfridge divisor-function exception — #647

**Target:** find `n>24` for which `m+tau(m)<=n+2` for every `1<=m<n`. One such integer gives an affirmative answer to the existence question and refutes the claim that no further exception exists. [Mian and Siddique's August 2026 certificate paper](https://arxiv.org/abs/2608.17880).

**Search approach:** derive congruence filters and test `tau(n-k)<=k+2`. For final verification, the elementary bound `tau(m)<=2 sqrt(m)<2 sqrt(n)` means shifts `k>=ceil(2 sqrt(n))` pass automatically. Hence the candidate check is finite, although potentially huge.

**Certificate:** the candidate integer and rigorous divisor bounds for the remaining shifts, with exact factorization witnesses where used.

**Obstacle:** the paper supplies a kernel-checked exclusion through `10^9` and cites much larger computational ranges. A [public GPU-search repository](https://github.com/veljjanoski/erdos647) reports no example through `10^22`; that claim was not replayed here. A new arithmetic reduction is a more plausible starting point than an ordinary larger scan. This entry is emphatically not an unattended or easy numerical target.

## What I would actually try first

1. **A1:** implement exact polynomial generation, reproduce the source's small examples, then sweep cycle cutoffs as well as sizes.
2. **A2:** implement the independent block recurrence above and exact root counting; concentrate on cutoffs at least 4.
3. **A4:** search compositions with at least seven parts and multiple peaks, checking current partial results before selecting families.

For all three, save every parameter, coefficient list, search limit, and program version. Use approximate calculations only to select candidates; exact recomputation decides whether a candidate is real. A failure should be minimized and checked by a second implementation before it is called a disproof.

My reason for prioritizing these is practical: compact objects, exact arithmetic, and inexpensive independent verification. Their status as open problems provides no evidence that a counterexample exists, or that it will occur at a manageable size.
