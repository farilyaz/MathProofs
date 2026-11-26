# Tuza's triangle packing–covering conjecture

Research candidate from the [original shortlist](../../catalog/FINITE_COUNTEREXAMPLE_SHORTLIST.md).

**Claim:** `tau(G)<=2 nu(G)`, where `tau` is the minimum number of edges meeting every triangle and `nu` is the largest number of edge-disjoint triangles. [Statement and a 2026 partial theorem](https://arxiv.org/abs/2608.06538).

**Search target:** a finite graph violating the inequality.

**Search approach:** enumerate triangles and solve their packing and covering integer programs. Use heuristic graph search to find candidates, then certify the optima. An apparent violation from a suboptimal packing is meaningless.

**Certificate:** it is enough to prove `nu<=r` and `tau>=2r+1` for some integer `r`. Thus one needs upper bounds on packings and lower bounds on covers, not merely feasible examples of each. SAT or branch-and-bound certificates can establish those bounds.

**Obstacle:** substantial known classes and recent degree-bound results must be excluded first. The August paper proves maximum degree at most 7; later work may cover more. The [current formalization project](https://samuelschlesinger.github.io/open-conjecture-formalizations/graph-theory/tuza/) still presents the unrestricted inequality as open. This is a famous hard problem, included for its clean finite certificate format.
