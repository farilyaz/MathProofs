# 20 open mathematics problems: a research reference

Prepared: **26 November 2026**. Scope: precise open questions with concrete first experiments, emphasizing questions outside the usual famous-conjecture lists.

**My recommendation:** start with entries **1–4**, then consider **5–6**. They offer particularly clear computational representations or structural reductions. This ranks the accessibility of starting useful work, not the probability of solving the whole problem.

I cannot honestly identify 20 established open problems that I expect to solve easily. AI can help with literature searches, exact enumeration, counterexample searches, and checking candidate arguments, but none of those guarantees a new theorem. The approaches below are **my proposed research directions**, not established routes to a solution. A restricted result or new finite value also needs a novelty check before being called a contribution.

## What “still open” and “obscure” mean here

All 20 entries are recorded as **open** in the community-maintained [Erdős problems database, pinned snapshot](https://github.com/teorth/erdosproblems/blob/3d9fd1caec27bb400ff4a92a513a29965bd99695/data/problems.yaml), whose latest commit was 24 November 2026. I also searched for subsequent results and claims and inspected available statements in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems). I did not locate a full resolution for the included formulations. This is a dated literature screen, not a guarantee against an unpublished, unindexed, or overlooked solution. Many database status dates are much older than the snapshot.

Some original problem pages blocked direct retrieval; their indexed text, the downloaded community database, and available formal statements supplied the checks. A declaration marked `research open` with `sorry` is a formal **statement**, not a verified proof. Different registries are not necessarily independent evidence.

I concentrated on one well-indexed collection so the statements and status checks remain auditable. This is consequently weighted toward discrete mathematics and elementary-looking number theory, rather than a representative survey of all mathematics. Erdős provenance does not itself imply obscurity: several entries are well known within their specialties.

The attention column records **forum posts in that database snapshot**, not worldwide researcher counts. “NR” means not recorded, not zero. Low discussion is a weak signal of limited activity on that particular website. **I cannot establish that nobody is working on any entry.** Recent papers and public work are identified where found.

## Shortlist

| Entry | Problem | Main tool to try | Entry effort / full-problem outlook | Forum posts |
|---|---|---|---|---:|
| 1 | Divisor-prefix sums, #468 | Sieve and constructive identities | Low / uncertain | 1 |
| 2 | Local jumps in Sidon-set size, #155 | Exact optimization and deletion lemmas | Low–medium / hard | 1 |
| 3 | Sparse induced-subgraph extremum, #614 | SAT, graph complements, Turán theory | Medium / hard | 1 |
| 4 | Seven-set transversal threshold, #644 | Integer programming and finite templates | Medium / uncertain | 1 |
| 5 | Sidon subsets of cubes, #1206 | Collision hypergraphs | Low–medium / hard; recent activity | 2 |
| 6 | Thin blocking sets, #1159 | Finite geometry and integer programming | Medium / hard | 1 |
| 7 | Four-cycles just above extremality, #60 | Exact graph search and stability | Medium / hard | NR |
| 8 | Hitting large maximal cliques, #611 | Clique enumeration and set cover | Medium / hard | NR |
| 9 | Triangle-multiplicity thresholds, #600 | Extremal graph search | Medium / hard | 1 |
| 10 | Infinite sets allowing two sum representations, #158 | Multiscale additive counting | Medium / hard | 1 |
| 11 | Gaps in divisor-window sets, #693 | Segmented sieves and covering arguments | Low–medium / hard | NR |
| 12 | Doubling ratios of Mersenne divisor sums, #893 | Cyclotomic factorization | Medium / hard; recent activity | NR |
| 13 | Equilateral triangles in optimal packings, #99 | Contact graphs and rigidity | Medium–high / hard; recent activity | NR |
| 14 | Four-point lines without five-point lines, #101 | Exact incidence geometry | Medium / very hard | NR |
| 15 | Almost uniform pairwise balanced designs, #665 | Design completion and arithmetic obstructions | High / very hard | 1 |
| 16 | Sparse entire functions taking every value, #517 | Complex analysis and gap theorems | High / hard | 1 |
| 17 | Distribution of iterated-totient depth, #408 | Arithmetic statistics | Low to experiment / very hard to prove | 1 |
| 18 | Superexponential iterated divisor sums, #410 | Prime-factor dynamics | Low to experiment / very hard to prove | 2 |
| 19 | Coalescence of iterated divisor sums, #412 | Exact orbit computations | Low to experiment / very hard to prove | 2 |
| 20 | Prescribed multiplicities in Pascal’s triangle, #849 | Exact binomial searches and Diophantine equations | Low to experiment / very hard to prove | NR |

Notation: `[N]={1,...,N}`; `tau(n)` counts positive divisors; `sigma(n)` sums positive divisors; `phi(n)` is Euler’s totient. A **Sidon set** has no equality `a+b=c+d` except when the two unordered pairs agree, allowing repeated elements within a pair. `O`, `o`, and `Omega` have their standard asymptotic meanings; constants must be independent of the variable tending to infinity unless stated otherwise.

## 1. How soon can an integer appear as a divisor-prefix sum? — #468

**Open question.** List the divisors of `n` greater than 1 as `d1<d2<...`. Let `D_n` consist of their prefix sums `d1`, `d1+d2`, and so on. Put `f(N)=min{n : N in D_n}`. Is `f(N)=o(N)`? Is that at least true for a set of `N` of natural density one? The source also asks how many genuinely new sums each `D_n` introduces. [Statement and discussion](https://www.erdosproblems.com/forum/thread/468).

**Proposed route.** Sieve divisor lists and retain the smallest witness for each sum. Classify unusually large `f(N)/N` by residue class and factorization. Search for identities that realize whole arithmetic families as prefix sums of a smaller integer.

**First target.** A uniform sublinear construction for a specified positive-density family, followed by a literature check. The crucial constraint is *prefix*: arbitrary subsets of divisors solve a different problem.

**Assessment.** My first exploratory pick: simple definitions, exact witnesses, and a possible bridge from data to constructions. No claim that the required identities exist. The public discussion already includes experimental data.

## 2. Can optimal Sidon sets jump twice in a short interval? — #155

**Open question.** Let `F(N)` be the largest size of a Sidon subset of `[N]`. For every fixed positive integer `k`, is `F(N+k)<=F(N)+1` once `N` is sufficiently large? [Source](https://www.erdosproblems.com/155).

**Proposed route.** Compute certified optima, not just large constructions, using SAT or integer programming. Examine optimizers when `F` increases. Try a translation or deletion lemma that turns an optimizer in `[N+k]` into a sufficiently large Sidon subset of `[N]`.

**First target.** A nontrivial fixed `k>=2` under a structural hypothesis on the optimizer. The `k=1` case follows immediately by deleting the new endpoint and is not research progress.

**Assessment.** A good proof-search candidate with checkable finite cases. A finite violation cannot refute an “eventually” statement; refutation needs arbitrarily large violations for the same fixed `k`.

## 3. Minimum edges forcing a high degree in every small induced subgraph — #614

**Open question.** Determine the minimum `f(n,k)` edges in an `n`-vertex graph such that every induced subgraph on `k+2` vertices has maximum degree at least `k`. [Source](https://www.erdosproblems.com/614).

**Known reduction.** A January 2026 [researcher comment](https://www.erdosproblems.com/forum/thread/614) gives a finite forbidden-family formulation in the complement. It identifies `f(n,1)=binom(n,2)-floor(n^2/4)` and `f(n,2)=binom(n,2)-ex(n,C4)`, and supplies a forbidden family for `k=3`. This reduction is existing work, not a proposed discovery here.

**Proposed route.** Verify that reduction, generate the minimal forbidden family for the next parameter, then use exact search to identify extremizers.

**First target.** A previously unknown finite value with a certificate, or a structural theorem for a restricted extremal family. Check published graph tables first.

**Assessment.** One of the best entries for producing a concrete, reviewable result. A public researcher has expressed interest and reported partial work, so it does not satisfy “nobody working on it.”

## 4. When local two-point hitting sets force a small global hitting set — #644

**Open question.** For families of `k`-element sets, suppose every subfamily of at most `r` sets can be hit by two points. Let `f(k,r)` be the smallest universal bound on the size of a hitting set for the whole family. Is `f(k,7)=(3/4+o(1))k`? More generally, does `f(k,r)/k` converge for every fixed `r>=3`? This at-most convention avoids vacuity for families with fewer than `r` members. [Source](https://www.erdosproblems.com/644).

**Known foothold.** The source gives exact answers for `r=3,4,5,6`, ending with `f(k,6)=k`.

**Proposed route.** Encode small incidence matrices and search for extremal templates. Try expanding a finite template into arbitrarily large uniform set systems, or derive weighted inequalities from the local hitting condition.

**First target.** Improve a rigorously checked lower or upper bound at `r=7`, even for a structured family.

**Assessment.** An attractive combination of a specific next parameter and explicit nearby solved cases. Finite optimization may suggest a proof, but does not establish the asymptotic constant.

## 5. A positive proportion of cubes with unique pair sums — #1206

**Open question.** Does `{1^3,...,N^3}` contain a Sidon subset of size at least `cN` for an absolute `c>0` and all sufficiently large `N`? A stronger companion asks for a positive lower-density infinite set of indices whose cubes form a Sidon set. [Source](https://www.erdosproblems.com/1206).

**Known foothold.** [Garaev, Garayev and Konyagin, revised May 2026](https://arxiv.org/abs/2602.08807), prove short-interval results, including intervals of index length `N^(4/7-epsilon)` without nontrivial equal cube sums for infinitely many `N`. This does not give a positive proportion of `[N]`.

**Proposed route.** Build a hypergraph of collisions `a^3+b^3=c^3+d^3`; seek large independent sets and classify the troublesome collision patterns. Include collisions with repeated indices correctly.

**First target.** Prove a deletion bound for a new structured family of indices.

**Assessment.** Easy to experiment with, theoretically hard, and demonstrably active. It is here for its clean computational representation, not obscurity.

## 6. Blocking every line without putting many selected points on one — #1159

**Open question.** Is there an absolute constant `C` such that every finite projective plane has a point set `S` satisfying `1<=|S intersect L|<=C` for every line `L`? [Source](https://www.erdosproblems.com/1159).

**Known foothold.** The source reports a logarithmic upper bound in the plane’s order in place of a constant.

**Proposed route.** Use one Boolean variable per point, with lower and upper incidence constraints for every line. Search for small solutions and symmetry, then test whether the pattern has an algebraic construction.

**First target.** An improved construction for an infinite, explicitly defined family of planes, after checking the blocking-set literature.

**Assessment.** Particularly suitable for exact optimization and independent certificate checking. A theorem only for planes over finite fields would not settle the question for all finite projective planes.

## 7. How many four-cycles appear immediately above the extremal number? — #60

**Open question.** Write `ex(n,C4)` for the maximum edges in an `n`-vertex graph with no four-cycle. Must every graph with more edges contain at least `c sqrt(n)` four-cycles, for some absolute `c>0` and all large `n`? [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/60.lean).

**Known foothold.** [He, Ma and Yang](https://arxiv.org/abs/1912.00986) establish exact supersaturation results at infinitely many orders. Do not repackage those orders as new cases.

**Proposed route.** Count cycles through common-neighbor counts, `#C4=(1/2) sum_{u<v} binom(|N(u) intersect N(v)|,2)`. Search near known extremal constructions and look for a stability lemma at adjacent orders.

**First target.** A new parameter family or a better bound under an additional structural condition.

**Assessment.** Concrete but technically demanding. Even determining the baseline extremal number is difficult at many orders.

## 8. Hitting all maximal cliques when each is large — #611

**Open question.** Fix `c>0`. If every maximal clique of an `n`-vertex graph has at least `cn` vertices, must there be a set of `o(n)` vertices meeting every maximal clique, uniformly over these graphs? [Formal statement and references](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/611.lean).

**Proposed route.** Enumerate maximal cliques, then solve the hitting-set problem exactly. Test whether difficult examples arise from blow-ups of smaller graphs. Try to exploit restrictions on families that can actually occur as maximal cliques.

**First target.** A quantitative sublinear theorem for a previously untreated graph class or blow-up family.

**Assessment.** An appealing structural question. Generic set-cover estimates may lose precisely the graph-specific information needed; results for restricted graph classes already exist. “Maximal” means inclusion-maximal, not just the cliques of maximum size.

## 9. Comparing successive triangle-multiplicity thresholds — #600

**Open question.** Let `e(n,r)` be the least edge threshold forcing some edge to belong to at least `r` triangles, among graphs in which every edge belongs to a triangle. For each fixed `r>=2`, do `e(n,r+1)-e(n,r)` tend to infinity and `e(n,r+1)/e(n,r)` tend to 1? [Source](https://www.erdosproblems.com/600).

**Known foothold.** The source records `e(n,r)=o(n^2)` for fixed `r`.

**Proposed route.** Maximize edge count subject to every edge lying in between 1 and `r-1` triangles. Compare extremizers at successive `r`, looking for a transformation that changes the multiplicity cap at controlled edge cost.

**First target.** A comparison inequality for a restricted graph family at `r=2,3`.

**Assessment.** Two focused asymptotic questions with an exact finite optimization model. Numerical agreement at small orders will not establish either limit.

## 10. Can an infinite set allowing two representations stay uniformly dense? — #158

**Open question.** Suppose an infinite `A` has at most two unordered representations of every integer as `a+b`, with `a,b in A` and `a<=b`. Must `liminf |A intersect [N]|/sqrt(N)=0`? [Source](https://www.erdosproblems.com/158).

**Known foothold.** The analogous conclusion for one representation, namely Sidon sets, is known.

**Proposed route.** Locate exactly where the Sidon proof uses uniqueness. Track double representations and additive energy over successive scales, rather than only optimizing one finite interval.

**First target.** A theorem under an additional bound on the frequency or distribution of double representations.

**Assessment.** A small change in the hypothesis exposes a genuine gap, but finite extremizers need not extend to a single infinite set. A public [formal-contribution record](https://conjectures.io/problems/erdos158-erdos-158) lists partial work, so low forum activity understates attention.

## 11. Maximum gaps among integers having a divisor in a narrow window — #693

**Open question.** Fix `k>=2`. Sort the integers in `[n,n^k]` having a divisor strictly between `n` and `2n`. Is every gap between successive such integers at most `(log n)^C`, for an absolute exponent `C`, once `n` is sufficiently large depending on `k`? [Source](https://www.erdosproblems.com/693).

**Proposed route.** Mark multiples of each divisor in the window with a segmented sieve. Inspect maximal unmarked intervals and model their residue obstructions. Try to rule out long gaps using overlapping arithmetic progressions.

**First target.** A sharper bound in a specified subrange or an explicit family of gap constructions.

**Assessment.** An approachable computational entry with a difficult uniform theorem behind it. The strict divisor-window endpoints and the dependence of constants on `k` matter.

## 12. Do Mersenne divisor sums grow faster under every doubling? — #893

**Open question.** For `f(n)=sum_{k=1}^n tau(2^k-1)`, does `f(2n)/f(n)` tend to infinity? [Source](https://www.erdosproblems.com/893).

**Known foothold.** [Kovač and Luca, revised February 2026](https://arxiv.org/abs/2506.04883), prove that these ratios are unbounded and give conditional divergence results. Unboundedness already rules out every finite limit; proving it again would not settle the remaining question.

**Proposed route.** Use cyclotomic factors and divisibility relations between exponents to control an entire doubling block, including exceptional blocks where the denominator is unusually large.

**First target.** A stronger unconditional lower bound for a controlled class of blocks, checked against the existing paper.

**Assessment.** A precise remaining gap with recent published work. Factoring very large Mersenne numbers can dominate naive experiments; incomplete factorizations must not be treated as exact divisor counts.

## 13. Must a diameter-minimizing packing contain a unit equilateral triangle? — #99

**Open question.** Among `n` planar points with minimum pairwise distance 1, minimize the diameter. For all sufficiently large `n`, must **every** minimizing configuration contain an equilateral triangle of side 1? [Source](https://www.erdosproblems.com/99).

**Proposed route.** Work with contact graphs and diameter constraints. Search for a local deformation that improves the diameter whenever the contact graph has no triangle, then identify the rigidity cases where the deformation fails.

**First target.** Such a deformation lemma for a specified class of contact graphs.

**Assessment.** A visual and computationally interesting question, but numerical optimization proves neither global optimality nor exact equality of lengths. [A September 2026 preprint by Archit Das](https://zenodo.org/records/22768362) reports stress and rigidity reductions, so this direction requires comparison with recent work.

## 14. Four-point lines when five collinear points are forbidden — #101

**Open question.** Must every `n`-point planar set with no five collinear determine only `o(n^2)` lines containing exactly four points? [Source](https://www.erdosproblems.com/101).

**Known obstacle.** The source reports constructions with `n^(2-O(1/sqrt(log n)))` such lines. Thus a universal bound `O(n^(2-epsilon))` with fixed `epsilon>0` is already impossible.

**Proposed route.** Study restrictions on realizable incidence systems using exact coordinates and geometric inequalities; look for a saving that tends to zero sufficiently slowly.

**First target.** A stronger bound under a meaningful geometric restriction, not already implied by a standard incidence theorem.

**Assessment.** A reserve problem, not an easy first bet. Its elementary statement hides a nearly quadratic construction, and it is well known to incidence geometers.

## 15. Pairwise balanced designs with all blocks near square-root size — #665

**Open question.** For all sufficiently large `n`, can pairs of an `n`-element set be covered exactly once by proper blocks, each of size greater than `sqrt(n)-C`, for one absolute constant `C`? Block sizes must lie between 2 and `n-1`. [Source](https://www.erdosproblems.com/665).

**Known obstacle.** The source reports a conditional negative answer assuming every projective plane has prime-power order. It also discusses weaker bounds with a growing deficit in place of `C`.

**Proposed route.** Explore completion into finite planes and necessary arithmetic conditions. For constructive work, aim at improving the deficit on a new family of orders rather than assuming the constant-deficit conjecture is true.

**First target.** A sharper necessary condition or a better family-specific deficit.

**Assessment.** Specialized and plausibly obscure outside design theory, but the connection to projective-plane existence makes a quick full solution unlikely.

## 16. Does a sufficiently sparse entire power series take every value infinitely often? — #517

**Open question.** Let `f(z)=sum_{k>=1} a_k z^(n_k)` be entire, with all `a_k!=0` and strictly increasing nonnegative integer exponents. If `n_k/k -> infinity`, must every complex value be attained infinitely often? [Source](https://www.erdosproblems.com/517).

**Known foothold.** The source records the conclusion under the stronger hypothesis `sum 1/n_k < infinity`, and a finite-order result under a gap hypothesis.

**Proposed route.** Examine exceptional values through factorization of `f-w` and identify the growth hypothesis used in existing gap theorems. Target the infinite-order, divergent reciprocal-exponent regime that those results do not settle.

**First target.** A new intermediate gap/growth condition, after checking the complex-analysis literature.

**Assessment.** A specialist proof project. Testing truncated polynomials numerically cannot establish the value distribution of the entire function.

## 17. The limiting distribution of iterated-totient depth — #408

**Open question.** Let `h(n)` be the least positive `k` with `phi` iterated `k` times at `n` equal to 1. Does `h(n)/log n` have a limiting distribution for uniformly sampled integers up to `x`, as `x` tends to infinity? Does it concentrate at a constant? [Source](https://www.erdosproblems.com/408).

**Known foothold.** The source records positive answers conditional on a form of the Elliott–Halberstam conjecture.

**Proposed route.** Compute `phi` and depths by a sieve. Separate apparent concentration from slow drift, then inspect whether the conditional argument can become unconditional for a restricted arithmetic family.

**First target.** A rigorous family-specific distribution or a weaker unconditional density statement.

**Assessment.** Excellent for arithmetic experiments, poor as a quick full-proof bet. Do not mistake exact formulas on powers of a fixed prime for progress on typical integers.

## 18. Does repeated divisor summation grow faster than every exponential? — #410

**Open question.** For every fixed `n>=2`, does `(sigma iterated k times at n)^(1/k)` tend to infinity? Equivalently, does the logarithm of the iterate divided by `k` tend to infinity? [Source](https://www.erdosproblems.com/410).

**Proposed route.** Express each growth step through `sigma(m)/m`. A proof needs the average logarithmic growth factor along the orbit to diverge. Investigate whether prime-factor patterns force increasing average abundance.

**First target.** A conditional criterion on orbit factorizations, with an explicit example class where its hypotheses can be proved.

**Assessment.** Simple to state and initially simulate, but huge integer factorization soon becomes a barrier. The source records a public worker; it should not be advertised as unattended. Numerical rapid growth does not establish the limit.

## 19. Do all iterated sum-of-divisors orbits eventually meet? — #412

**Open question.** For every `m,n>=2`, do there exist nonnegative `i,j` such that `sigma` iterated `i` times at `m` equals `sigma` iterated `j` times at `n`? Once they meet, the deterministic orbits coincide thereafter. [Source](https://www.erdosproblems.com/412).

**Known caution.** The source records historical numerical doubt about a positive answer and the original authors’ pessimism about proving a result soon.

**Proposed route.** Search for an exact invariant separating orbit families, or for an algebraic family that provably funnels into one orbit. A computation should retain exact factorizations and intersection witnesses.

**First target.** A new theorem about a restricted infinite family of starts.

**Assessment.** A reserve exploration, not an “easy” recommendation. Two orbits failing to meet before a computational cutoff do not constitute a counterexample; proving they never meet is the central obstacle.

## 20. Every prescribed number of appearances in Pascal’s half-triangle? — #849

**Open question.** For every integer `t>=1`, is there an integer `a` for which `binom(n,k)=a`, with `1<=k<=n/2`, has exactly `t` solutions? [Source](https://www.erdosproblems.com/forum/thread/849).

**Known foothold.** The source gives `a=120` for `t=3` and `a=3003` for `t=4`. Count only the half-triangle, so reflected entries do not double the answer. This formulation must not be confused with the more familiar bounded-multiplicity version of Singmaster’s conjecture.

**Proposed route.** Enumerate coefficient collisions, then use exact inversion of `binom(n,k)` to certify all representations of any candidate. Look for parametric identities yielding multiple distinct representations.

**First target.** A previously unknown certified multiplicity example or a theorem about a restricted family of collisions.

**Assessment.** Accessible experimentation, difficult Diophantine theory. A finite search certificate for a new multiplicity would be meaningful; no finite search can establish the statement for every `t`. This is not especially obscure within combinatorial number theory.

## How I would start actual research

1. **Choose #468 or #155 for a short initial investigation.** Reproduce published examples, check the discussion, and make a complete specification before coding.
2. **Use exact arithmetic and independently checked certificates.** Keep “large example,” “proved optimum,” “numerical evidence,” and “theorem” distinct.
3. **Search for structure, then stop increasing the search bound when it teaches nothing new.** For #468 seek families of divisor-prefix identities; for #155 seek an optimizer transformation; for #614 and #644 seek a finite template that supports a general proof.
4. **Make one precise claim at a time.** Test its smallest cases and degenerate cases before building on it. Explicitly label extra hypotheses.
5. **Check novelty again before writing a paper.** Compare the exact statement with original articles, later versions, and recent claims. A special case may already be a standard corollary even if the broad question remains open.

The best first output would be an audited computation, a structural lemma, a new construction, or a decisive failure of a proposed approach. None should be described as solving the parent problem without a proof of its full quantifiers.

## Status exclusions and limits of this reference

- **#156, small maximal Sidon sets:** excluded because a [solver-platform result published in November 2026](https://conjectures.io/results/86a1df7c-3b48-45e9-b28c-1690a27a8570) reports an accepted Lean-verified full solution, although the community snapshot still says open. I have not independently replayed that proof.
- **#1088, subexponential distinct-distance subsets:** excluded because an [author manuscript](https://hexagonmath.org/pdf/2611.00766v1) claims a full affirmative solution, subject to expert verification. An unreviewed claim is not an established theorem, but it makes this a poor clean-open target.
- **#131, a divisibility restriction on subset sums:** excluded after a search surfaced a pending claim of a full asymptotic answer. Its accuracy was not adjudicated here.
- **#414, coalescence under `n -> n+tau(n)`:** not selected for the 20 because searches surfaced substantial recent computational work. Its simple definition should not be mistaken for an untouched opportunity.

These exclusions show why neither a database label nor a formal statement alone certifies present-day openness. This file is a research starting point with dated evidence, not a claim that all relevant literature has been exhaustively reviewed.
