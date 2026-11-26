# Unimodality of composition ideals

Research candidate from the [original shortlist](../../catalog/FINITE_COUNTEREXAMPLE_SHORTLIST.md).


See the [exact counterexample search](SEARCH_REPORT.md) for the method, coverage, and reproducible results.
A composition is a finite word of positive integers. Write `u<=w` if `u` embeds as a subsequence of `w`, with each entry at most its matched entry. Count **distinct words** `u`, not embeddings, by their weight `sum(u_i)`. Is the resulting rank sequence always unimodal? The unrestricted conjecture remains open in [Lizhong Chen's October 2026 revision](https://ssrn.com/abstract=7385218), which proves the case of at most six parts.

**Search plan, proposed here:** start with at least seven parts. Explore alternating small/large entries, asymmetric peaks, and several separated peaks. Use canonical sets of words or a deduplicating automaton. Optimize for a strict drop followed later by a strict rise in the rank sequence. Reduce any candidate by deleting or decreasing entries while retaining failure.

**Certificate:** the host word, its complete rank coefficient list, and reproducible distinct-subword enumeration showing the drop and later rise. A visible failure in a prefix of the sequence is already enough once the affected coefficients are exact.

**Assessment:** particularly attractive for searching many shapes rather than extending one numerical sequence. Known partial theorems should prune the search. A newly surfaced [November manuscript](https://arxiv.org/abs/2611.28619) reports additional one-descent and bitonic cases; inspect its current text before treating those families as untreated.
