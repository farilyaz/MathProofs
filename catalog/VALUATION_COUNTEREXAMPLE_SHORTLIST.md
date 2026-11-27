# Conjectures with finite valuation certificates

Checked 27 November 2026. The statement numbers below use the arXiv version of Gao and Gu. [Source paper](https://arxiv.org/pdf/1908.03914#page=26)

| Target | What would settle it negatively | Status from this pass |
| --- | --- | --- |
| Postnikov's 5-adic formula, Conjecture 4.13 | One index with the wrong power of five | Disproved by the exact witness at 785 and an infinite progression. [Proof and verifier](../conjectures/morse-link-valuations/README.md) |
| Gao and Gu's 3-adic pattern, Conjecture 4.14 | Two varying child classes at a forced node of the ternary residue tree | No contradiction through odd index 199,999. The finite data force the hidden parameter modulo $3^9$. [Experiment](../conjectures/morse-link-valuations/README.md#related-open-target--conjecture-414) |
| Postnikov's 2-adic Morse link formula, Conjecture 4.11 | Incompatible residues for the single 2-adic parameter, or a valuation below the conjectured lower bound | No resolution found for this exact $k=1$ statement in the sources checked. The broader Conjecture 4.12 fails at $k=2$. [Replay of the broader disproof](../conjectures/gao-gu-4-12/README.md) |

The 3-adic target has an efficient bounded search because climbing high enough introduces factors of three and the tall paths vanish at fixed precision. At two, all the weights are odd, so an analogous height cutoff is unavailable. For an independent target with a different certificate, [Alexandersson's parking-function excedance conjecture](https://www.symmetricfunctions.com/realRootedOpenProblems.htm) is listed with exact checks through size 12. A Sturm certificate of a nonreal zero, or an exact interlacing violation, would suffice.
