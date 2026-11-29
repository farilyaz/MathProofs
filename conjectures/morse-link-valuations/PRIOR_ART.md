# Morse-link results and prior work

Audit date 29 November 2026. Here $L_n$ is the weighted Dyck-path count with up-step weight $(2h+1)^2$ from height $h$.

| Result | Matching public work |
| --- | --- |
| Gao–Gu 4.13 fails first at $n=785$. The predicted valuation is 8 and the actual valuation is 9. Every $n=785+156250t$ with $t\ge0$ gives the same mismatch. | `vidvudsc/maths` gives the same smallest witness, residue, and progression. Its proof uses an 18-height state and includes a Lean certificate using `native_decide` for the residue and state equality. Our proof uses nine even-height states after grouping steps in pairs. [Public proof and Lean source](https://github.com/vidvudsc/maths/tree/2a48bf166d34b71f8991eedb55eaa80cb961900e/gao-gu-conjecture-4-13) |
| Gao–Gu 4.7 fails at $r=7$. The proposed shift is 162, with $L_1\equiv1$ and $L_{163}\equiv730\pmod{2187}$. | The same public repository gives both residues, proves that the least period is 162 starting at $n=2$ modulo $3^7$, and rules out pure periodicity from $n=1$ for all $r\ge7$ by reduction. [Public proof of the counterexample](https://github.com/vidvudsc/maths/blob/2a48bf166d34b71f8991eedb55eaa80cb961900e/postnikov-morse-link-period/README.md) |
| For every $r\ge3$, the least eventual period is $2\cdot3^{r-3}$. | Vidvuds proves the same formula by lifting a shift congruence for the symmetric transfer matrix. The manuscript gives a sufficient starting index of $2\cdot3^{r-3}$ for its shift congruence, with better bounds for the three base cases. [Public manuscript](https://github.com/vidvudsc/maths/blob/b8d3c95ebf0621bf8c0666a6e6a1484eb1bb4420/morse-link-exact-period/exact-period.typ) |
| For every $r\ge3$, the first index of periodicity is $N_r=\max\{1,\lceil(r-4)/2\rceil\}$. | The public sources above cover the small cases and the failure from $n=1$ for $r\ge7$. I found no matching formula for arbitrary $r$ or corresponding all-index transient valuation in the sources reviewed. [Our written proof](THREE_ADIC_PERIODS.md#exact-first-index-of-periodicity) |

## GitHub chronology

Times are in IST (UTC+05:30) and use GitHub’s recorded branch activity. At the time of the audit, `farzeenilyaszargar/math-proofs` was private and `vidvudsc/maths` was public. The latter repository supplies the earliest verifiable public disclosure located in this audit. The recorded activity establishes posting times. The order in which the authors independently obtained their results remains unknown.

| Date and time | Recorded event |
| --- | --- |
| 27 Nov 2026, 22:47:12 | Our private repository received the 5-adic counterexample and progression in commit `70693b0`. [Repository commit](https://github.com/farzeenilyaszargar/math-proofs/commit/70693b04338ecf48c7ae6691fe55ebf5fefca9aa) |
| 28 Nov 2026, 00:55:38 | The `vidvudsc/maths` branch was created at `2a48bf1`, which contains the 5-adic progression, its Lean formalization, and the counterexample to pure periodicity. [Public commit](https://github.com/vidvudsc/maths/commit/2a48bf166d34b71f8991eedb55eaa80cb961900e) |
| 28 Nov 2026, 01:05:43 | `vidvudsc/maths` received `b8d3c95`, which adds the exact eventual-period manuscript. [Public commit](https://github.com/vidvudsc/maths/commit/b8d3c95ebf0621bf8c0666a6e6a1484eb1bb4420) |
| 28 Nov 2026, 18:38:47 | Our private repository received `0e8c0be`, which gives the least eventual period, the exact first periodic index, and the Lean counterexample. [Repository commit](https://github.com/farzeenilyaszargar/math-proofs/commit/0e8c0beaf079a9db4def5dd8ebb96f3e73e7de60) |

## Literature checked

- Postnikov proposed the period and identified 785 as a predicted 5-adic record index. He reports checking the 5-adic conjecture through 300. Gao and Gu made pure periodicity explicit in Conjecture 4.7, proved the eventual-period divisibility bound in Theorem 4.8, and corrected the 5-adic statement in Conjecture 4.13. [Postnikov, §4](https://math.mit.edu/~apost/papers/morse-brief.pdf#page=7) · [Gao and Gu, §4](https://arxiv.org/pdf/1908.03914#page=21)
- Shader’s Theorems 3.5 and 3.8 give an upper bound on the full sequence’s period and the conjectured exact period for a restricted family of paths, respectively. Inagaki and Pramatarova give general finite-state eventual periodicity and describe Gao and Gu’s result as partial progress on Postnikov’s conjecture. [Shader, §3](https://math.mit.edu/documents/rsi/2013Shader.pdf) · [Inagaki and Pramatarova, Example 1.2 and §2](https://ecajournal.haifa.ac.il/Volume2026/ECA2026_S2A14.pdf)
- Qianghao Wu’s preprint gives the same $k=2$ witnesses at $n=2,3,19$ as our separate Conjecture 4.12 calculation. Inagaki and Pramatarova’s later counterexamples address Gao–Gu Conjecture 2.14. [Wu’s preprint record](https://aixiv.online/abs/2611.03274) · [Inagaki and Pramatarova, Theorem 6](https://arxiv.org/html/2611.26953v1)

I used citing-paper indexes for Gao and Gu’s journal article, searches by conjecture number and numerical signature, and GitHub code search. GitHub code search located the matching manuscripts. Some direct OEIS endpoints returned HTTP 403. The exact first-index formula warrants attribution to the sources above for the overlapping special cases, and its publication priority remains open.

Both local Python verifiers were rerun. The 5-adic verifier reproduced the residue and state recurrence. The 3-adic verifier reproduced the pure-periodicity witness and checked the predicted periods and starting indices through $r=9$. The all-$r$ starting-index argument is a written proof with finite Lean certificates.
