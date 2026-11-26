# Rank-unimodality of permutation-pattern intervals

**Status as of 27 November 2026. Disproved.** The public construction gives a classical pattern interval with a strict rank dip. Its authors report a Lean verification of the actual interval, and our [replay](SEARCH_REPORT.md) reproduces the decisive coefficients using exact integers. [Written disproof](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/proof/) · [Lean scope](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/formalization/)

The problem asks whether for every pair of permutations `bottom <= top`, the counts of distinct patterns in the interval by length form a unimodal sequence. This is McNamara and Steingrímsson's Conjecture 9.4, restated as Vatter's Conjecture 2.2. The published witness has a nonempty lower endpoint, so the principal-downset conjecture remains a separate question. [Vatter, §2](https://arxiv.org/html/2602.16355v3)

Our follow-up search found a counterexample of top length 372 using the same direct-sum construction. The report includes the endpoints and an exact binomial check of the three decisive ranks. [Length-372 counterexample](SEARCH_REPORT.md#replay-and-smaller-counterexample)

See the [original shortlist](../../catalog/FINITE_COUNTEREXAMPLE_SHORTLIST.md) and our [search report](SEARCH_REPORT.md).
