# Exact counterexample search for composition ideals

Run date 27 November 2026. The target is a host composition whose principal ideal has a strict decrease followed by a strict increase in its rank counts. This would refute [Vatter's Conjecture 2.6](https://arxiv.org/html/2602.16355v3). Vatter reports exhaustive coverage through host weight 34. Chen reports a proof through six parts, and Zhang and Zhang give proofs for one-descent and bitonic hosts. [Chen](https://ssrn.com/abstract=7385218) · [Zhang and Zhang, Theorem 1.1](https://arxiv.org/html/2611.28619v1)

## Exact counting

Let $F_i(x)$ count distinct words that embed in the suffix starting at position $i$, by total weight. Match the first letter of a nonempty word to the earliest eligible position $j$ in that suffix. If an embedding exists, moving the first match earlier leaves every later match available. The first letter and its earliest eligible position therefore partition the words into disjoint classes. Position $j$ contributes $(x^{M+1}+\cdots+x^{w_j})F_{j+1}(x)$, where $M$ is the maximum part earlier in the suffix, initially zero. The contribution is empty when $w_j\le M$. Add one for the empty word.

The implementation evaluates each power range with a difference array and uses exact integers. It compares against explicit sets of words for all 364 hosts with at most five parts in `{1,2,3}`, including the empty host. A second counter, grouped by final letter and its latest eligible position, also agrees on every control and automatically replays any candidate from the larger search.

## Results

The search found no counterexample.

| Search | Hosts checked | Weight above 34 |
| --- | ---: | ---: |
| Every word of lengths 7–10 over `{1,2,3}` | 87,480 | 0 |
| Every word of lengths 7–10 over `{1,4,10}` | 87,480 | 74,467 |
| Seeded samples | 12,000 | 11,950 |

Counts are per pass. The two exhaustive grids overlap on the all-ones host at each length. The first grid reproduces a subset of the published weight range. The other passes reach past that bound, including some hosts in the families already covered by theorems. The run used one worker and 23.25 CPU seconds. The unrestricted conjecture remains open in the sources checked.

## Reproduce

Run from the repository root.

```sh
python3 conjectures/composition-ideal-unimodality/search.py
```

The output is [results.json](results.json). Sampling uses seed `20261127` and four families of hosts with 7–31 parts. These include independent random parts, perturbed periodic hosts, sparse tall parts, and perturbed increasing hosts. Sample counts include repeats.
