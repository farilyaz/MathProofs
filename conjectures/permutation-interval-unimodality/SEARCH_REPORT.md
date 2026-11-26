# Exact counterexample search for permutation intervals

Run date 27 November 2026. McNamara and Steingrímsson conjecture that classical permutation-pattern intervals `[bottom, top]` have unimodal rank sequences. The rank at length $k$ counts distinct intermediate patterns of length $k$. A strict drop followed later by a strict rise would refute the conjecture. [Vatter, Conjecture 2.2](https://arxiv.org/html/2602.16355v3)

## Exact counting

Beginning at the top, delete one entry in every possible position and standardize to a permutation of the new length. Repeat at each length, deduplicating the resulting patterns. Every subsequence can be obtained by successive deletions, so the graph lists the entire downset. A pattern of length greater than that of the bottom contains the bottom exactly when at least one of its one-deletion children contains it. Propagating this predicate upward as a bit mask counts several intervals on the same graph.

An independent verifier enumerates index subsequences directly, standardizes by pairwise value comparisons, and deduplicates before counting. It agrees with the graph for all 1,689 intervals with top length at most five. The search automatically replays any larger candidate using the direct method. The valley detector was checked on a drop and rise separated by a plateau.

## Bounded search results

The exhaustive pass checked 2,973,865 intervals with 46,234 tops of length at most eight, reproducing the range reported by the conjecture's authors. The exploratory pass checked 48,195 intervals from 800 sampled tops of lengths 9–16, including alternating values, shuffled blocks, mixed monotone blocks, and uniform permutations. Neither pass found a counterexample. The run used one worker and 44.95 CPU seconds. [McNamara and Steingrímsson, Section 9](https://arxiv.org/abs/1305.5569)

A public disproof by the Cinna Davis project was located during the literature check. Its top has length 109,118. [Written counterexample](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/proof/)

## Reproduce

Run from the repository root.

```sh
python3 conjectures/permutation-interval-unimodality/search.py
```

The output is [results.json](results.json). With the default seed `20261127`, the sampled pass takes 200 tops from each of four generators. It checks up to six distinct bottoms per length per sampled top, drawn uniformly from the distinct patterns at that length. It includes the empty bottom and each sampled top itself. Samples can repeat.

## Replay and smaller counterexample

The published direct-sum construction has bottom length 109,051 and top length 109,118. Counting layer words with the final-letter recurrence from the [composition search](../composition-ideal-unimodality/SEARCH_REPORT.md) reproduces its consecutive rank sizes 8,598,793,292,661, 8,598,464,986,146, and 8,599,053,474,845 at relative ranks 44–46. The source credits a GPT-6.2 Sol research agent in a Codex session for the witness and proof. The Cinna Davis project reports Lean verification of that interval. [Source and credit](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/audit/) · [Lean scope](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/formalization/)

Varying the layer words in the published construction gave an interval with **bottom length 333 and top length 372**. Let $P(v)$ prepend a new maximum to the layered permutation whose successive decreasing blocks have sizes $v$. Set $u=(1^7,2,1^{11})$, $w=(2^{19})$, $A=P(u)$, and $B=P(w)$, with powers inside the words denoting repetition. Write $+$ for permutation direct sum and $B^j$ for $j$ copies of $B$ joined by direct sum. The endpoints are $A+B^8$ and $A+B^9$.

| Relative rank | Pattern length | Coefficient of the long block | Correction | Exact interval size |
| ---: | ---: | ---: | ---: | ---: |
| 22 | 355 | 46,135 | 4,364,494 | 4,779,709 |
| 23 | 356 | 73,440 | 4,117,930 | 4,778,890 |
| 24 | 357 | 113,590 | 3,764,096 | 4,786,406 |

The decrease by 819 and subsequent increase by 7,516 disprove unimodality for this interval.

### Why the coefficients count the interval

Each of $A$ and $B$ starts with its maximum, so an occurrence of either lies in one direct-sum component. Each of the bottom's eight copies of $B$ forces a full block in the top. If the first $B$ block is the unforced one, the intermediate permutation has a prefix in $[A,A+B]$ and a fixed suffix of eight $B$ blocks. For each of the other eight choices, the entire $A$ block is forced and the unforced $B$ contributes a pattern of the indicated length. At interior ranks the contributed pattern is nonempty and shorter than $B$. Its placement is recovered from the unique direct-sum decomposition because its components lie after at least one full $B$ block. In the first case all components after the first full $B$ are full $B$ blocks. This gives disjoint counts.

Write $F_A$ and $F_B$ for the principal-downset polynomials, including the empty pattern. In $[A,A+B]$, either the first block stays full and the second contributes any pattern, or a proper pattern of $A$ precedes a pattern from $[A,B]$. The additional family is disjoint at interior ranks. The interval $[A,B]$ consists of pointed layered patterns with exactly 19 layers. The required layer of size two is fixed and each remaining layer can have size one or two. The pointing must be present because $A$ contains 312 and each unpointed layered host avoids 312. Its relative-rank polynomial is $(1+x)^{18}$. Thus at interior rank $r$ the count of the larger interval is the coefficient of $x^r$ in $9F_B+(F_A-x^{21})(1+x)^{18}$. [Direct-sum counting argument for the published construction](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/proof/#the-repeated-sum-components)

For either layer word, if $D_v$ counts distinct layer subwords, its pointed downset polynomial is $(1+x)D_v-x-x^2$. Deleting the new maximum gives the unpointed family and retaining it gives the pointed family. Their only overlaps are the decreasing patterns of lengths one and two. For $u$, the layer subwords are up to 19 ones, or a single two with independently up to seven ones before it and 11 after it. For $w$, the layer subwords are all words of up to 19 letters from $\{1,2\}$. These expressions give the displayed counts directly via finite sums and binomial coefficients.

### Reproduce the two witnesses

Run from the repository root.

```sh
python3 conjectures/permutation-interval-unimodality/replay_witness.py
```

The script checks the direct-sum formula against literal deletion-graph counts on 24 smaller intervals and searches 12,070 distinct short layer words in the same construction for an adjacent dip. It determines the minimum positive multiplier for each pair of strict inequalities using integer arithmetic. The length-372 witness is the shortest found in this search. Its three counts also agree with the direct binomial calculation above. [Witness data](witness_results.json)
