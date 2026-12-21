# MathProofs

Proofs, counterexamples and reproducible searches in combinatorics, number theory and probability. Browse by [result](catalog/RESULTS.md) or [problem](conjectures/README.md), or [run your first check](#verify-a-result).

[![Contributor checks](https://github.com/farilyaz/MathProofs/actions/workflows/check-docs.yml/badge.svg?branch=main)](https://github.com/farilyaz/MathProofs/actions/workflows/check-docs.yml)
[![Searles verification](https://github.com/farilyaz/MathProofs/actions/workflows/verify-searles.yml/badge.svg?branch=main)](https://github.com/farilyaz/MathProofs/actions/workflows/verify-searles.yml)
[![Good first issues](https://img.shields.io/github/issues/farilyaz/MathProofs/good%20first%20issue?label=good%20first%20issues)](https://github.com/farilyaz/MathProofs/contribute)
[![MIT license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

## Solved!

Selected results with their exact scope. The [full catalog](catalog/RESULTS.md) includes special cases, prior work and independent checks.

| Problem | Result | Verification |
| --- | --- | --- |
| [Searles’ Fibonacci bounds](conjectures/searles-counterexample/README.md) | Eight weights give **35 flips and 35 facets**. Both predicted maxima were 34. | [Python](conjectures/searles-counterexample/verify.py) · [Lean](conjectures/searles-counterexample/SearlesCertificate.lean) |
| [Searles in even dimensions](conjectures/searles-counterexample/EVEN.md) | Both bounds fail in every even dimension from eight onward. | [Examples](conjectures/searles-counterexample/verify_even.py) |
| [Recursive subset counts](conjectures/subset-count-growth/README.md) | OEIS A400093 grows faster than every fixed power of $n$. | [Finite seed](conjectures/subset-count-growth/verify_seed.py) |
| [Skew Schur interlacing](conjectures/skew-schur-ehrhart/WIDE_RUNS.md#consecutive-widths-can-fail-to-interlace) | Two consecutive widths give real roots that fail to alternate. | [Proof and data](conjectures/skew-schur-ehrhart/WIDE_RUNS.md) |
| [Erdős #1100](conjectures/erdos-1100/README.md) | For **one through seven** distinct prime factors of a squarefree integer, the maxima are 1, 2, 4, 7, 13, 22 and 38. | [Checks](https://github.com/farilyaz/MathProofs/actions/workflows/verify-erdos-1100.yml) |

## Research drafts

Independent review is welcome. The [proof guide](catalog/PROOF_GUIDE.md) explains which steps require mathematical arguments beyond the computations.

- [Fifteen sporadic Apéry-like sequences](catalog/SPORADIC_TOWERS.md) — Review seven interpolation arguments alongside eight cases from earlier preprints.
- [Parking functions and Airy zeros](catalog/PROOF_GUIDE.md#parking-functions-and-airy-zeros) — Follow the proposed transition from real to complex roots.
- [All drafts](catalog/RESULTS.md#research-drafts) · [Report a gap or an earlier source](https://github.com/farilyaz/MathProofs/issues/new?template=research-feedback.yml)

## Open questions

Explore [open problems and search bounds](catalog/RESULTS.md#open-questions) or the [research queue](catalog/RESEARCH_QUEUE.md).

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

## Contribute

Start with a small, reproducible change. You can also [report a verification problem](https://github.com/farilyaz/MathProofs/issues/new?template=replay.yml) without writing code.

| Area | Starter task |
| --- | --- |
| Exposition | [Explain why 396 and 402 stay adjacent in eight comparisons](https://github.com/farilyaz/MathProofs/issues/15) |
| Python | [Count parking functions directly for up to six cars](https://github.com/farilyaz/MathProofs/issues/12) |
| Lean | [Prove the wall-weight identity for a reversed comparison](https://github.com/farilyaz/MathProofs/issues/17) |

[Contribution guide](CONTRIBUTING.md) · [All open issues](https://github.com/farilyaz/MathProofs/issues) · [Verification workflows](https://github.com/farilyaz/MathProofs/actions)

---

Maintained by [Ilyas](https://github.com/farilyaz). [Citation](CITATION.cff) · [MIT license](LICENSE) · [Upstream notes, 11 Dec 2026](RESEARCH_STATUS.md)
