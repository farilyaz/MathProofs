# Erdős–Gyárfás: avoiding all power-of-two cycles

Research candidate from the [original shortlist](../../catalog/FINITE_COUNTEREXAMPLE_SHORTLIST.md).

**Claim:** every finite simple graph of minimum degree at least 3 contains a simple cycle of length `4,8,16,...`.

**Search target:** one graph with every degree at least 3 and no cycle of any power-of-two length up to its vertex count.

**Search approach:** use degree-preserving graph mutations and SAT constraints, guided by structural restrictions on minimal counterexamples. Cubic graphs are a useful subfamily, but failure to find a cubic example says nothing decisive about all graphs.

**Certificate:** adjacency list; degree check; exact exclusion of each relevant cycle length, preferably with independently replayable unsatisfiability certificates.

**Prior-search obstacle:** [Ducoffe and Dumitru, September 2026](https://arxiv.org/abs/2609.28594), report verification through 40 vertices for all graphs, 66 for bipartite graphs, and 48 for cubic graphs. These are author-reported ranges, not computations replayed here. This is an active, established conjecture, not an obscure untouched target.
