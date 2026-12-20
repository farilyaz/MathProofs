# Proof guide

[MathProofs](../README.md) · [All problems](../conjectures/README.md) · [Contribute](../CONTRIBUTING.md) · [Verification commands](../README.md#verify-a-result) · [Research queue](RESEARCH_QUEUE.md)

Use this guide to find the hypotheses, certificates and search limits behind each result.

- **Counterexamples** · [Searles’ conjecture](#searles-fibonacci-conjecture) · [Permutation intervals, skew Schur and Gao–Gu](#other-counterexamples)
- **Proofs by topic** · [Recursive sequences](#recursive-sequences) · [Number theory](#number-theory) · [Polynomial roots](#polynomial-roots)
- **Research drafts** · [Parking functions](#parking-functions-and-airy-zeros) · [Airy zeros](#a-deterministic-function-with-random-zero-statistics)
- **Searches** · [Open questions](#open-questions)

## Searles’ Fibonacci conjecture

**[Both Searles bounds fail in every even dimension from eight onward](../conjectures/searles-counterexample/EVEN.md).** One explicit order has at least $F_{n+1}+F_{n-6}$ representable flips and as many distinct facets. [Verification code](../conjectures/searles-counterexample/verify_even.py)

**Eight weights disprove both Fibonacci predictions.**

```text
35  73  96  143  192  402  420  804
```

All 256 subsets have distinct sums. Sorting the sums gives a comparative probability order with **35 flippable pairs**. Each flip can be realized by a new positive weight vector, and the corresponding chamber has **35 facets**. [Searles’ conjecture](https://arxiv.org/abs/1103.3938) predicted a maximum of **34** for each quantity.

[Read the proof](../conjectures/searles-counterexample/README.md) · [Inspect all 35 flips](../conjectures/searles-counterexample/witnesses.csv) · [Lean certificate](../conjectures/searles-counterexample/SearlesCertificate.lean) · [Upstream PR #1312](https://github.com/1337isnot1337/solved-conjectures/pull/1312)

| Question | Answer | Evidence |
| --- | --- | --- |
| Where do the predictions first fail? | At eight atoms, starting from dimension three. Both seven-atom maxima are **21**. | [Census of 214,580,603 orders](../conjectures/searles-counterexample/SEVEN.md) · [Lean witness](../conjectures/searles-counterexample/SearlesSeven.lean) |
| How small can the largest positive integer weight be at eight atoms? | **100**. The unique witness up to relabelling under this cap is **6, 12, 24, 33, 48, 96, 98, 100**. | [Exhaustive search](../conjectures/searles-counterexample/MINIMUM.md) · [Other compact examples](../conjectures/searles-counterexample/COMPACT.md) |
| What if smaller subsets always come first? | The maximum flip and facet counts are **13 and 13** at seven atoms, **21 and 20** at eight. | [Cardinality-separated orders](../conjectures/searles-counterexample/CARDINALITY.md) |
| Where does the Fibonacci bound hold? | A binary block with two additional weights attains the bound under the stated hypotheses. | [Restricted-family proof](https://github.com/1337isnot1337/solved-conjectures/pull/1311) |

The unrestricted eight-atom maxima are each at least 35. Their exact values and whether they coincide remain open in this work.

[Run the Python and Lean checks](../README.md#verify-a-result)

## Other counterexamples

| Problem | What fails | Proof or replay |
| --- | --- | --- |
| Permutation-pattern intervals | A smaller example of top length **372** has a strict dip at ranks 22–24, with **4,779,709 > 4,778,890 < 4,786,406**. | [Adaptation of the earlier construction](../conjectures/permutation-interval-unimodality/SEARCH_REPORT.md#replay-and-smaller-counterexample) · [Merged PR #1266](https://github.com/1337isnot1337/solved-conjectures/pull/1266) |
| Skew Schur Ehrhart numerators | Over nine letters, two consecutive widths give real-rooted degree-15 polynomials whose roots fail to interlace. The general real-rootedness question survives. | [Exact certificate](../conjectures/skew-schur-ehrhart/WIDE_RUNS.md#consecutive-widths-can-fail-to-interlace) |
| [Gao–Gu 4.12 starting at index four](../conjectures/gao-gu-4-12/TAIL.md) | At parameter 93 the indices **7, 8, 2055** force incompatible residues modulo 4096. The proof extends to an infinite progression of parameters. | [Two exact computations](../conjectures/gao-gu-4-12/verify_tail.py) |
| Gao–Gu 4.12 | For the parameter 2, indices **2, 3, 19** force incompatible residues modulo 32. | [Independent replay of a known example](../conjectures/gao-gu-4-12/README.md) |
| Gao–Gu 4.13 | At **785** the 5-adic valuation is **9** instead of **8**. The mismatch recurs every 156,250 steps from that index. | [Proof and replay](../conjectures/morse-link-valuations/README.md) · [Earlier matching work](../conjectures/morse-link-valuations/PRIOR_ART.md) |

## Parking functions and Airy zeros

These research drafts are available for review.

[Start with the parking-function polynomial](../conjectures/parking-function-excedances/README.md). Jivin Meena’s length-17 counterexample established that nonreal roots occur. The work here asks how many there are, where they lie and how adding parking spaces changes the answer.

### The half-density transition

For **m cars** and **n spaces**, the [half-density proof](../conjectures/parking-function-excedances/HALF-DENSITY.md) gives simple negative roots and strict interlacing as cars are added in the range $n\ge 2m-1$ with $m<n$. Remove one space from that boundary and the fraction of nonreal roots tends to **62.1066%** as the number of cars grows.

| Regime | Result in the research notes |
| --- | --- |
| At the boundary | [Limiting nonreal fraction](../conjectures/parking-function-excedances/HALF-DENSITY-BOUNDARY.md) for any positive sublinear deficit and [first root collision](../conjectures/parking-function-excedances/HALF-DENSITY-PERTURBATION.md) under interpolation. |
| Below the boundary | [Uniform positive fraction](../conjectures/parking-function-excedances/DENSITY-DICHOTOMY.md) of roots away from the real line for sufficiently many cars. [More than $m/400$ nonreal roots](../conjectures/parking-function-excedances/SQUARE-FRACTION.md) when the car-to-space ratio tends to one. |
| Equal numbers of cars and spaces | [Arbitrarily many nonreal roots](../conjectures/parking-function-excedances/ASYMPTOTIC.md), [two certified limiting pairs](../conjectures/parking-function-excedances/LIMIT-ZEROS.md), [root counts near one](../conjectures/parking-function-excedances/ZERO-DENSITY.md) and [small roots near zero](../conjectures/parking-function-excedances/SMALL-ROOTS.md). |
| Extra spaces | [Square-root scale](../conjectures/parking-function-excedances/EXTRA-SPACES.md), [Gaussian limit](../conjectures/parking-function-excedances/INTERMEDIATE-SURPLUS.md), [intermediate root counts](../conjectures/parking-function-excedances/MESOSCOPIC.md), [crossover](../conjectures/parking-function-excedances/SURPLUS-CROSSOVER.md) and [zero-free region](../conjectures/parking-function-excedances/SURPLUS-ZERO-FREE.md). |
| Transition windows | [Parabolic scaling and Chernoff’s distribution](../conjectures/parking-function-excedances/PARABOLIC-WINDOW.md), [critical surplus](../conjectures/parking-function-excedances/CRITICAL-SURPLUS.md) and [fixed-density limits](../conjectures/parking-function-excedances/FIXED-DENSITY.md). |

### A deterministic function with random zero statistics

**Research draft.** The [Airy–Bergman proof](../conjectures/parking-function-excedances/BERGMAN-LIMIT.md) proposes that sampling only the observation height and rescaling the zeros of the reciprocal Airy transform produces the [Peres–Virág determinantal process](https://arxiv.org/abs/math/0310297) in the limit. Independent review is welcome.

- **Prediction.** The limiting probability that the specified disk contains no zero is approximately **68.854%**.
- **Finite check.** For heights from 12 to 13 at scale 5, the [interval calculation](../conjectures/parking-function-excedances/BERGMAN-CHECK.md) bounds this probability between **72.021% and 72.027%**. This single window cannot establish convergence. [Run the verifier](../conjectures/parking-function-excedances/certify_bergman_window.py).
- **Supporting drafts.** [Cubic zero count](../conjectures/parking-function-excedances/CHERNOFF-ZEROS.md) · [Local counts](../conjectures/parking-function-excedances/CHERNOFF-LOCAL.md) · [Closest pair](../conjectures/parking-function-excedances/CHERNOFF-NEAREST.md) · [Recurring off-axis zeros](../conjectures/parking-function-excedances/CHERNOFF-BAND.md) · [Odd-frequency expansion](../conjectures/parking-function-excedances/MICROSCOPIC.md) · [Scaled distances](../conjectures/parking-function-excedances/ZERO-DISTANCE-LAW.md) · [Exact tail law](../conjectures/parking-function-excedances/RECIPROCAL-TAIL.md)

## Recursive sequences

| Sequence | Argument | What the code checks |
| --- | --- | --- |
| [A400093](https://oeis.org/A400093) | [Recursive subset counts](../conjectures/subset-count-growth/README.md) eventually exceed every fixed polynomial. | [Seed verifier](../conjectures/subset-count-growth/verify_seed.py) checks the finite inequalities used in the induction. |
| [A401154](https://oeis.org/A401154) | [Triangular binary word](../conjectures/triangular-word/README.md) has a smooth frequency profile for every finite pattern. For ones the least period in $\log_2\log N$ is one. | [Window verifier](../conjectures/triangular-word/verify_windows.py) checks the density bounds and phase intervals used to exclude shorter periods. |

## Number theory

**[Fifteen sporadic sequences](SPORADIC_TOWERS.md)** — Compare the eight cases from prior preprints with the seven local drafts, including [η](../conjectures/almkvist-eta/README.md). [Run the finite checks](../scripts/check_sporadic.py)

**[Zagier’s sequence F](../conjectures/zagier-f/README.md)** (proof draft). Sections 3–4 pair two solutions of the Franel recurrence. Section 7 obtains the sign from sequence C. Section 8 rules out a single series at five. [Integer checks](../conjectures/zagier-f/verify.py)

**[Zagier’s sequence B](../conjectures/zagier-b/README.md)** (proof draft). Section 4 computes the sign by pairing residue classes. Section 6 proves that one series cannot suffice for the powers of five. [Integer checks](../conjectures/zagier-b/verify.py)

**[Cooper’s s₁₈](../conjectures/cooper-s18/README.md)** (proof draft). Section 2 splits a fine term between neighboring indices. Sections 4–5 remove poles in the inverse matrix. [Exact checks](../conjectures/cooper-s18/verify.py)

**[Cooper’s s₇](../conjectures/cooper-s7/README.md)** (proof draft). Section 2 includes the extra term at odd indices. Section 4 removes the apparent double pole at $y=-1$. [Exact checks](../conjectures/cooper-s7/verify.py)

**[Fourth powers of binomial coefficients](../conjectures/fourth-powers/README.md)** (proof draft). Sections 3–4 address cancellation at fractional parameters. Section 5 constructs the interpolating series. [Integer checks](../conjectures/fourth-powers/verify.py) · [Reduction checks](../conjectures/fourth-powers/check_reduction.py)

**[Apéry numbers for ζ(2)](../conjectures/apery-zeta-two/README.md)** (proof draft). Sections 2–3 use a residue sum to cancel the exceptional parameters in the reduction. Sections 4–5 construct the interpolating function. [Exact tests](../conjectures/apery-zeta-two/verify.py) · [Polynomial reduction](../conjectures/apery-zeta-two/check_reduction.py)

**[Interpolation of truncated products](../conjectures/bala-supercongruence/INTERPOLATION.md)** (proof draft). Section 3 reduces moments by summation by parts. Section 5 proves convergence in the alternating case, including the first level. [Level checks](../conjectures/bala-supercongruence/check_levels.py) · [Auxiliary checks](../conjectures/bala-supercongruence/check_states.py)

**[Bala’s product conjecture](../conjectures/bala-supercongruence/PRODUCTS.md)** (proof draft). Sections 2–4 prove the threshold for arbitrary signed products. Section 5 extends the comparison to cutoffs that can cross higher powers of the prime. [Direct checks](../conjectures/bala-supercongruence/check_products.py)

**[Two-parameter comparison](../conjectures/bala-supercongruence/TRANSFER.md)** (proof draft). Section 5 uses the central binomial coefficient to eliminate the same error term for every integer pair. [Exact replay](../conjectures/bala-supercongruence/check_family.py)

**[Bala’s first supercongruence for A397436](../conjectures/bala-supercongruence/README.md)** (proof draft). Section 1 isolates the two moments that cancel. Sections 2–5 derive the harmonic estimates, and Section 6 checks the exceptional pair $(5,2)$ directly. [Exact checks](../conjectures/bala-supercongruence/verify.py) · [Modular check](../conjectures/bala-supercongruence/check_modular.py)

| Problem | Result and scope |
| --- | --- |
| [Erdős #1100](../conjectures/erdos-1100/README.md) | The exact maxima for coprime consecutive divisor pairs of squarefree integers with one through seven prime factors are **1, 2, 4, 7, 13, 22, 38**. The proof combines explicit witnesses with exhaustive upper bounds. [Verify the divisors](../conjectures/erdos-1100/verify_divisors.py) · [Chamber enumeration](../conjectures/erdos-1100/strict_orders.cpp) · [PR #1324](https://github.com/1337isnot1337/solved-conjectures/pull/1324) |
| [Growth in structured families](../conjectures/erdos-1100/STRUCTURED.md) | Two constructions have [exponential base equal to the golden ratio](../conjectures/erdos-1100/GROWTH.md). The unrestricted growth rate remains open. Related bounds cover [repeated blocks](../conjectures/erdos-1100/REPETITION.md), [paired ternary digits](../conjectures/erdos-1100/TERNARY.md), [mixed radices](../conjectures/erdos-1100/RADIX.md) and [carry groups](../conjectures/erdos-1100/CARRY-GROUPS.md). |
| Erdős–Selfridge | Two merged Lean developments verify [448 witness rows through 100,000](https://github.com/1337isnot1337/solved-conjectures/pull/1267) and the [finite modulus conditions and conditional witness step](https://github.com/1337isnot1337/solved-conjectures/pull/1289). Beyond the finite range the latter step requires a suitable multiplier. |
| [Morse-link periodicity](../conjectures/morse-link-valuations/THREE_ADIC_PERIODS.md) | Modulo $3^r$ for $r\ge3$, the least eventual period is $2\cdot3^{r-3}$. Periodicity starts exactly at $\max(1,\lceil(r-4)/2\rceil)$. [Prior work and scope](../conjectures/morse-link-valuations/PRIOR_ART.md) |

## Polynomial roots

| Family | Proven range or computational evidence |
| --- | --- |
| [Skew Schur Ehrhart numerators](../conjectures/skew-schur-ehrhart/README.md) | Real-rooted for arbitrary eligible skew shapes over at most three letters. [Additional shape and width families](../conjectures/skew-schur-ehrhart/WIDE_RUNS.md) extend the result to larger alphabets. |
| Ordinary set partitions by number of blocks of size at least $j$ | Real-rooted for $j\ge4$ and $n<4j$. The [quadratic](../conjectures/set-partition-polynomials/QUADRATIC_REPORT.md) and [cubic proofs](../conjectures/set-partition-polynomials/CUBIC_REPORT.md) combine analytic bounds with exact arithmetic. The cubic report also covers a range of unbounded degree. [Consecutive interlacing](../conjectures/set-partition-polynomials/INTERLACING_REPORT.md) holds for $j\ge131072$ and $n+1\le4j$. |
| [Excedances with minimum cycle length k](../conjectures/long-cycle-excedances/REPORT.md) | Real-rootedness and consecutive interleaving in the single-cycle range $k\le n<2k$, with both indices in range for interleaving. [Exact checks](../conjectures/long-cycle-excedances/verify.py) extend through size 55. |
| [Semiorders under deletion](../conjectures/semiorder-deletion/WIDTH-THREE.md) | An alternative integer certificate for [ProgramComputer’s December 4 result](https://github.com/ProgramComputer/open-math-research/pull/441) gives real-rootedness for all mixtures through width three. [Sampled checks at sizes 11–14](../conjectures/semiorder-deletion/progress.json) record all-mixture certificates separately from individual rational tests. |

## Open questions

These computations cover specific ranges. Each general question remains open in this repository.

| Question | Recorded evidence |
| --- | --- |
| [Erdős #677](../conjectures/erdos-677/README.md) | **3.2 million** choices of length and earlier start ruled out for equal LCMs, covering every later disjoint interval of the same length for each choice. |
| [Gao–Gu 4.14](../conjectures/morse-link-valuations/THREE_ADIC.md) | The direct search forces 96 ternary digits. A separate Newton lift computes **2,049 digits**. The outstanding case concerns unusually close integer approximations. |
| [Composition ideals](../conjectures/composition-ideal-unimodality/SEARCH_REPORT.md) | Two exhaustive grids of **87,480** hosts each, plus 12,000 seeded samples, produced no rank dip. The grids overlap and samples can repeat. [Raw counts](../conjectures/composition-ideal-unimodality/results.json) |
| [Balanced binary arrays](../conjectures/balanced-binary-arrays/README.md) | Exact real-root counts through **186 rows** for four columns and row limit two. [All tested families](../conjectures/balanced-binary-arrays/progress.json) |
| [General skew Schur real-rootedness](../conjectures/skew-schur-ehrhart/SEARCH_EXTENSIONS.md) | [Prime-alphabet search](../conjectures/skew-schur-ehrhart/prime-alphabet-checkpoint.json) tracks the tested shapes and alphabet sizes. |
