# MathProofs

Proofs, counterexamples, and exact searches in combinatorics and number theory.

[Results](#results) · [Open problems and searches](#open-problems-and-searches) · [Problem catalogue](#problem-catalogue) · [Verification](#verification)

## Results

| Problem | Result | Proof and verification |
| --- | --- | --- |
| McNamara–Steingrímsson interval rank-unimodality | **Counterexample with top length 372.** Three consecutive ranks have sizes $4{,}779{,}709 > 4{,}778{,}890 < 4{,}786{,}406$. The construction adapts aadrianvv’s disproof. | [Construction and exact Python replay](conjectures/permutation-interval-unimodality/SEARCH_REPORT.md#replay-and-smaller-counterexample) · [Upstream submission](https://github.com/1337isnot1337/solved-conjectures/pull/1266) |
| Real-rootedness of skew Schur Ehrhart numerators | Proved for all skew shapes over at most three letters, and for bounded row counts over four through ten letters. | [Written proofs and exact certificates](conjectures/skew-schur-ehrhart/README.md) |
| Consecutive-width interlacing of skew Schur Ehrhart numerators | **Counterexample over nine letters.** The two degree-15 numerators are real-rooted and their roots fail to interlace. | [Witness and exact replay](conjectures/skew-schur-ehrhart/WIDE_RUNS.md#consecutive-widths-can-fail-to-interlace) |
| Gao–Gu 4.7 · Pure periodicity of Morse-link counts | Reproduced failure modulo $3^7$. Proved the least eventual period and first periodic index for every power of three. | [Lean counterexample and written period proof](conjectures/morse-link-valuations/THREE_ADIC_PERIODS.md) · [Priority audit](conjectures/morse-link-valuations/PRIOR_ART.md) |
| Gao–Gu 4.12 · The 2-adic valuation formula | Reproduced the circulated counterexample using the indices $2$, $3$, and $19$. | [Residue argument and exact Python replay](conjectures/gao-gu-4-12/README.md) |
| Gao–Gu 4.13 · The 5-adic valuation formula | Reproduced the first failure at $n=785$ and the progression $n=785+156250t$ for $t\ge0$. | [Transfer certificate](conjectures/morse-link-valuations/README.md) · [Priority audit](conjectures/morse-link-valuations/PRIOR_ART.md) |
| Gao–Gu 4.14 · The 3-adic valuation pattern | A 2,049-digit certificate verifies the pattern at odd indices from $3$ through $3^{2047}-2$. | [Written analysis and Newton replay](conjectures/morse-link-valuations/THREE_ADIC.md) |
| Set partitions counted by large blocks | Proved real-rootedness for $j\ge4$ and $n<4j$, and consecutive interlacing in a large-cutoff range. Fang refuted unrestricted real-rootedness at $j=9$, $n=18{,}420$. | [Proof](conjectures/set-partition-polynomials/CUBIC_REPORT.md) · [Interlacing](conjectures/set-partition-polynomials/INTERLACING_REPORT.md) · [Fang’s counterexample](https://www.symmetricfunctions.com/realRootedOpenProblems.htm) |
| Excedances of permutations with no short cycles | Proved the single-cycle range and verified 1,168 consecutive pairs. Zuo and ProgramComputer subsequently proved real-rootedness and interlacing in general. | [Written proof and exact grid](conjectures/long-cycle-excedances/REPORT.md) · [General theorem](https://www.symmetricfunctions.com/realRootedWords.htm) |

## Open problems and searches

| Problem | Search coverage | Records |
| --- | --- | --- |
| Skew Schur Ehrhart real-rootedness for general alphabets | Exact root counts and coefficient screens across a wide range of shapes and prime alphabet sizes. No counterexample to real-rootedness found. | [Search and replay](conjectures/skew-schur-ehrhart/README.md#search-results-and-reproduction) · [Latest published checkpoint](conjectures/skew-schur-ehrhart/prime-alphabet-checkpoint.json) |
| Rank-unimodality of composition ideals | More than **1.4 million exact grid checks** without a counterexample. | [Bounds and replay](conjectures/composition-ideal-unimodality/SEARCH_REPORT.md) |
| Real-rootedness for balanced binary arrays | Exact root counts passed through **156 rows** for four columns and row limit two. | [Search and replay](conjectures/balanced-binary-arrays/README.md) |
| Erdős #677 · Equal LCMs of disjoint intervals | **3.2 million** length-and-earlier-start cases excluded, each covering every later disjoint interval of the same length. | [Search bounds](conjectures/erdos-677/README.md) · [Proof and replay](conjectures/erdos-677/SEARCH.md) |

## Problem catalogue

[Open-problem audit](catalog/OPEN_PROBLEM_AUDIT_2026-12-04.md) · [Exact-search shortlist](catalog/EXACT_SEARCH_SHORTLIST_36.md) · [All catalogues](catalog/)

- [Erdős–Gyárfás power-of-two cycles](conjectures/erdos-gyarfas-cycles/README.md)
- [Tuza’s triangle packing–covering conjecture](conjectures/tuza-triangle-cover/README.md)
- [The 1/3–2/3 conjecture for finite posets](conjectures/one-third-two-thirds-posets/README.md)
- [Stieltjes moments of pattern-avoidance counts](conjectures/stieltjes-pattern-avoidance/README.md)
- [Parking-function excedances](conjectures/parking-function-excedances/README.md) · [Published counterexample](https://itsdavis.com/solved-conjectures/results/alexandersson-parking-excedance/proof/)

<details>
<summary>More Erdős problems by topic</summary>

| Topic | Problem notes |
| --- | --- |
| Geometry and incidence | [#99 · Unit equilateral triangles in optimal packings](conjectures/erdos-99/README.md) · [#101 · Four-point lines](conjectures/erdos-101/README.md) · [#1159 · Sparse blocking sets for lines](conjectures/erdos-1159/README.md) |
| Graphs and designs | [#60 · Four-cycles above the extremal number](conjectures/erdos-60/README.md) · [#600 · Triangle-multiplicity thresholds](conjectures/erdos-600/README.md) · [#611 · Hitting maximal cliques](conjectures/erdos-611/README.md) · [#614 · Degree in small induced subgraphs](conjectures/erdos-614/README.md) · [#644 · Local-to-global hitting sets](conjectures/erdos-644/README.md) · [#665 · Pairwise balanced designs](conjectures/erdos-665/README.md) |
| Additive number theory | [#155 · Jumps in optimal Sidon sets](conjectures/erdos-155/README.md) · [#158 · Density with at most two representations](conjectures/erdos-158/README.md) · [#1206 · Unique pair sums of cubes](conjectures/erdos-1206/README.md) |
| Arithmetic functions | [#408 · Iterated-totient depth](conjectures/erdos-408/README.md) · [#410 · Growth under repeated divisor summation](conjectures/erdos-410/README.md) · [#412 · Coalescence of sum-of-divisors orbits](conjectures/erdos-412/README.md) · [#468 · Divisor-prefix sums](conjectures/erdos-468/README.md) · [#647 · Erdős–Selfridge divisor-function exceptions](conjectures/erdos-647/README.md) · [#693 · Gaps between integers with a divisor in a narrow window](conjectures/erdos-693/README.md) · [#893 · Mersenne divisor sums](conjectures/erdos-893/README.md) |
| Analysis and enumeration | [#517 · Values of sparse entire power series](conjectures/erdos-517/README.md) · [#849 · Multiplicities in Pascal’s half-triangle](conjectures/erdos-849/README.md) |

</details>

## Verification

Project pages give the hypotheses, exact search bounds, replay commands, and credits. For an individual result, cite its project page and the original problem source. [Counterexample verification workflow](catalog/COUNTEREXAMPLE_WORKFLOW.md)
