# MathProofs

Proofs, counterexamples and reproducible searches in combinatorics, number theory and probability.

[![Searles verification](https://github.com/farilyaz/MathProofs/actions/workflows/verify-searles.yml/badge.svg?branch=main)](https://github.com/farilyaz/MathProofs/actions/workflows/verify-searles.yml)
[![Erdős 1100 verification](https://github.com/farilyaz/MathProofs/actions/workflows/verify-erdos-1100.yml/badge.svg?branch=main)](https://github.com/farilyaz/MathProofs/actions/workflows/verify-erdos-1100.yml)
[![Balanced arrays](https://github.com/farilyaz/MathProofs/actions/workflows/verify-arrays.yml/badge.svg?branch=main)](https://github.com/farilyaz/MathProofs/actions/workflows/verify-arrays.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

**[Results](#solved)** · [Drafts](#research-drafts) · [Open questions](#open-questions) · [All problems](conjectures/README.md) · [Contribute](#contribute)

> **Start here**
>
> [Run the eight-weight counterexample](#verify-a-result) with standard Python, [read the proof guide](catalog/PROOF_GUIDE.md), or [choose a first issue](https://github.com/farilyaz/MathProofs/contribute).

## Solved!

Each row states the scope of the result. The special cases below leave the general questions open where indicated.

### Counterexamples

| Problem | What the example shows |
| :--- | :--- |
| **[Searles’ Fibonacci conjecture](conjectures/searles-counterexample/README.md)** | Eight weights give **35 flippable pairs and 35 chamber facets**, exceeding both predicted maxima of 34. [Lean certificate](conjectures/searles-counterexample/SearlesCertificate.lean) |
| [Searles in even dimensions](conjectures/searles-counterexample/EVEN.md) | Both bounds fail in **every even dimension from eight onward**. The construction gives at least $F_{n+1}+F_{n-6}$ representable flips and as many distinct facets. [Check the examples](conjectures/searles-counterexample/verify_even.py) |
| [Weighted Morse-link numbers](conjectures/gao-gu-4-12/TAIL.md) | Starting Gao–Gu 4.12 at $n=4$ still fails. Indices **7, 8, 2055** contradict the formula for every positive $k\equiv93\pmod{32768}$. |
| [Permutation-pattern intervals](conjectures/permutation-interval-unimodality/SEARCH_REPORT.md#replay-and-smaller-counterexample) | A smaller example with top length **372** breaks rank-unimodality. At ranks 22–24 the counts dip from 4,779,709 to 4,778,890, then rise to 4,786,406. |
| [Skew Schur interlacing](conjectures/skew-schur-ehrhart/WIDE_RUNS.md#consecutive-widths-can-fail-to-interlace) | With **nine letters**, two consecutive widths give degree-15 polynomials with all real roots, yet the roots fail to alternate. |

### Recursive sequences

| Problem | Result |
| :--- | :--- |
| [Recursive subset counts · OEIS A400093](conjectures/subset-count-growth/README.md) | $a_n>n$ for every $n\ge8$, and $a_n/n^d$ tends to infinity for every fixed $d>0$. [Integer verification](conjectures/subset-count-growth/verify_seed.py) |
| [Triangular binary word · OEIS A401154](conjectures/triangular-word/README.md) | Every finite pattern has a positive, smooth limiting frequency along fixed phases of $\log_2\log N$. For ones the least period is exactly one. [Exact checks](conjectures/triangular-word/verify_windows.py) |

### Exact results and special cases

| Problem | What is proved |
| :--- | :--- |
| [Searles’ first failure](conjectures/searles-counterexample/SEVEN.md) | Both seven-atom maxima are **21**. Eight atoms give the first failure. Every eight-atom integer counterexample needs a weight of [at least **100**](conjectures/searles-counterexample/MINIMUM.md), and 100 suffices. |
| [Erdős #1100](conjectures/erdos-1100/README.md) | For squarefree integers with one through seven prime factors, the maximum counts of coprime consecutive divisor pairs are **1, 2, 4, 7, 13, 22, 38**. |
| [Morse-link periodicity](conjectures/morse-link-valuations/THREE_ADIC_PERIODS.md) | The shortest eventual period and its exact starting index are determined modulo **every power of three**. |
| [Skew Schur real-rootedness](conjectures/skew-schur-ehrhart/README.md) | Every eligible skew shape over **at most three letters** has a real-rooted Ehrhart numerator. |
| [Set partitions](conjectures/set-partition-polynomials/CUBIC_REPORT.md) | The polynomial counting blocks of size at least $j$ has only real roots for $j\ge4$ and $n<4j$. |
| [Long-cycle excedances](conjectures/long-cycle-excedances/REPORT.md) | For minimum cycle length $k\ge3$, real-rootedness and consecutive interleaving hold within the single-cycle range $k\le n<2k$. |
| [Semiorder deletion](conjectures/semiorder-deletion/WIDTH-THREE.md) | Every convex mixture has only negative real zeros if deletion leaves width at most three. Alternative certificate for [ProgramComputer’s earlier result](https://github.com/ProgramComputer/open-math-research/pull/441). |

**Independent checks.** [Gao–Gu 4.12](conjectures/gao-gu-4-12/README.md) and [4.13](conjectures/morse-link-valuations/PRIOR_ART.md) reproduce known counterexamples. The Erdős–Selfridge Lean work covers [448 witness rows through 100,000](https://github.com/1337isnot1337/solved-conjectures/pull/1267) and a [conditional step beyond that range](https://github.com/1337isnot1337/solved-conjectures/pull/1289).

## Research drafts

**[All fifteen sporadic Apéry-like sequences](catalog/SPORADIC_TOWERS.md)** — Eight cases from earlier preprints and seven local proof drafts. [Run all 11 checks](catalog/SPORADIC_TOWERS.md#reproduce-the-finite-checks).

These arguments are open for independent review. [Send a correction or earlier reference](https://github.com/farilyaz/MathProofs/issues/new?template=research-feedback.yml).

| Draft | Claim under review |
| :--- | :--- |
| **[Almkvist–Zudilin η](conjectures/almkvist-eta/README.md)** | Signed interpolation for $p\ge11$ with the quadratic character modulo five. [Symbolic calculation](conjectures/almkvist-eta/check_reduction.py) |
| **[Zagier’s sequence F](conjectures/zagier-f/README.md)** | Two Franel transforms give signed interpolation for every prime $p\ge5$. A single series fails for $F(5^r)$. [Reproduce the calculation](conjectures/zagier-f/verify.py) |
| **[Zagier’s sequence B](conjectures/zagier-b/README.md)** | Signed analytic interpolation for every prime $p\ge5$. At $p=5$ a single series cannot interpolate $B_{5^r}$. [Check the obstruction](conjectures/zagier-b/verify.py) |
| **[Cooper’s s₁₈](conjectures/cooper-s18/README.md)** | Signed interpolation for every prime $p\ge11$. A single series fails at eleven. [Reproduce the obstruction](conjectures/cooper-s18/verify.py) |
| **[Cooper’s s₇](conjectures/cooper-s7/README.md)** | For every prime $p\ge7$, one analytic function interpolates each tower $s_7(mp^r)$. [Check the boundary cases](conjectures/cooper-s7/verify.py) |
| **[Fourth powers of binomial coefficients](conjectures/fourth-powers/README.md)** | A single analytic function interpolates each prime-power tower of Cooper’s $s_{10}$ for every odd prime. [Check the reduction](conjectures/fourth-powers/check_reduction.py) |
| **[Apéry numbers for ζ(2) · Zagier’s D](conjectures/apery-zeta-two/README.md)** | A single analytic function interpolates each prime-power tower for every odd prime. This addresses the D case of Blanco Gómez’s conjecture. [Residue checks](conjectures/apery-zeta-two/verify.py) · [Reduction checks](conjectures/apery-zeta-two/check_reduction.py) |
| **[Bala’s product conjecture · exact factor threshold](conjectures/bala-supercongruence/PRODUCTS.md)** | The known one-factor counterexample rules out the unrestricted claim. The draft proves the congruence for **every product of two or more factors**, with arbitrary integer parameters and any positive integer cutoff multiplier. [Replay](conjectures/bala-supercongruence/check_products.py) |
| **[Bala’s Conjecture 1 · OEIS A397436](conjectures/bala-supercongruence/README.md)** | The draft proves divisibility of $a(p^r)-a(p^{r-1})$ by $p^{3r+3}$ for every prime $p\ge5$ and $r\ge2$. [When does one more power divide?](conjectures/bala-supercongruence/NEXT_DIGIT.md) · [Check the predicted digit](conjectures/bala-supercongruence/check_digit.py) |
| **[Parking functions](catalog/PROOF_GUIDE.md#parking-functions-and-airy-zeros)** | With $m$ cars and $2m-1$ spaces, all roots of the excedance polynomial are real for $m\ge2$. Remove one space and the predicted fraction of nonreal roots tends to **62.1%**. |
| **[Airy zeros and the Bergman process](conjectures/parking-function-excedances/BERGMAN-LIMIT.md)** | The draft derives a random limiting pattern from a fixed function by sampling the observation height. A [separate computation](conjectures/parking-function-excedances/BERGMAN-CHECK.md) bounds the probability of an empty disk over one finite height interval. |

## Open questions

| Question | Progress |
| :--- | :--- |
| [Erdős #677](conjectures/erdos-677/README.md) | Ruled out equal LCMs for **3.2 million** choices of length and earlier start. |
| [Gao–Gu 4.14](conjectures/morse-link-valuations/THREE_ADIC.md) | Computed **2,049 ternary digits** of the proposed parameter. |
| [Composition ideals](conjectures/composition-ideal-unimodality/SEARCH_REPORT.md) | Found no rank dip in two grids of **87,480** hosts each and 12,000 samples. |
| [Balanced binary arrays](conjectures/balanced-binary-arrays/README.md) | Checked four columns with row cap two through **186 rows**. A [direct enumerator](conjectures/balanced-binary-arrays/verify_small_arrays.py) cross-checks 56 small cases. |
| [General skew Schur real-rootedness](conjectures/skew-schur-ehrhart/SEARCH_EXTENSIONS.md) | The [search log](conjectures/skew-schur-ehrhart/prime-alphabet-checkpoint.json) records tests on larger alphabets. |

[Research queue](catalog/RESEARCH_QUEUE.md) · [Open issues](https://github.com/farilyaz/MathProofs/issues)

## Contribute

| Start with | What to send |
| --- | --- |
| [Replay a calculation](CONTRIBUTING.md#reproduce-a-result) | Your command, output and commit hash. |
| [Review a proof](catalog/PROOF_GUIDE.md) | The first step you would change, or a reference to an earlier result. |
| [Pick a first issue](https://github.com/farilyaz/MathProofs/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) | A focused edit or test with instructions for checking it. |

[Send feedback without a pull request](https://github.com/farilyaz/MathProofs/issues/new?template=research-feedback.yml) · [Open your first pull request](CONTRIBUTING.md#submit-a-change)

## Verify a result

The **Searles counterexample** uses eight weights — **35, 73, 96, 143, 192, 402, 420, 804**. Check all 256 subset sums with Python 3.10+ and the standard library.

```sh
git clone https://github.com/farilyaz/MathProofs.git
cd MathProofs
python3 conjectures/searles-counterexample/verify.py
```

```text
256 distinct subset sums, 35 flippable pairs, 35 distinct representable flips.
The eight-weight chamber has 35 facets. F_9 = 34.
```

<details>
<summary><strong>Recheck the seven- and eight-atom certificates in Lean 4</strong></summary>

With [Elan](https://github.com/leanprover/elan) and the [pinned Lean toolchain](lean-toolchain), recheck the finite certificates from the repository root.

```sh
lake build
lake env leanchecker SearlesCertificate
lake env leanchecker SearlesSeven
```

Lean checks the subset orders, flips and wall witnesses. The [geometric argument](conjectures/searles-counterexample/README.md#integer-replay) explains how the walls give facets. Separate exhaustive searches establish the seven-atom upper bound and the minimum integer weight cap.

</details>

For other results, the [proof guide](catalog/PROOF_GUIDE.md) links to the supporting arguments, data and replay instructions.

---

Maintained by [Ilyas](https://github.com/farilyaz). [Citation](CITATION.cff) · [MIT license](LICENSE) · [Upstream notes, 11 Dec 2026](RESEARCH_STATUS.md)
