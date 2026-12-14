# Semiorder deletion and real-rooted mixtures

Alexandersson asks whether every convex mixture of the descent polynomials of two semiorders has only real roots when they differ by one comparability and use the same left-endpoint labelling. The proposer's catalog reports passing checks through ten elements for the mixture question. The literature check on 5 December 2026 located no resolution of the exact unrestricted statement. [Statement, counting formula, and prior checks](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#semiorderEulerianZeros)

## Width at most three

ProgramComputer [posted both width-three results on December 4, 2026](https://github.com/ProgramComputer/open-math-research/pull/441). The December 14 write-up here gives an alternative certificate for the same results.

[Proof draft and reproduction instructions](WIDTH-THREE.md) · [Exact certificate](verify_width_three.py) · [Independent enumeration tests](test_width_three.py)

For every size and every real mixture weight in the unit interval, the zeros are real and negative if the width after deletion is at most three. The argument also proves strict interlacing under endpoint removal for connected components with positive weights. The finite inequalities are checked with integer arithmetic. The general question beyond width three remains open in this project.

## Elementary proof for width at most two

When the semiorder after deletion has width at most two, both incomparability graphs consist of paths. Their clique partitions are matchings with singleton vertices. The larger graph gains one edge. Give that edge weight $\lambda$ and all other edges weight one. Its matching generating polynomial is exactly $(1-\lambda)W_P+\lambda W_{P'}$, since each matching containing the added edge uses it once.

Put the square root of each edge weight in the symmetric weighted adjacency matrix $A$. On a forest, every nonzero term in the determinant expansion of $\det(xI-A)$ consists of fixed points and disjoint edge transpositions. Thus $\det(xI-A)=x^n M(-x^{-2})$, where $M$ is the weighted matching generating polynomial. A nonreal or positive zero of $M$ would give a nonreal zero of the characteristic polynomial of the real symmetric matrix $A$. The constant coefficient of $M$ is one. Hence the proposed mixture has only negative real zeros in this range. The worker skips these pairs.

## Search and verification

A nondecreasing reach vector records the last interval that overlaps each interval in left-endpoint order. Increasing one coordinate by one while preserving monotonicity deletes exactly one comparability. The search reconstructs rational unit-interval endpoints for any witness, then independently recomputes both descent polynomials from the order ideals and last label. Direct enumeration, the order-ideal recurrence, and the weighted clique-partition recurrence agree on all 197 reach vectors through six elements, including the empty case.

The worker samples deterministic pairs with 11–14 elements, varying the reach width. For a pair with largest degree $d$, it first seeks $d-1$ negative rational test points at which both polynomials have the same strictly alternating signs, starting from the positive value at zero. If the degrees differ by at most one, such points certify all mixtures by the intermediate value theorem, including the lower-degree endpoint. Otherwise the worker tests seven rational weights, including both endpoints, with exact Sturm counts. The checkpoint counts the all-mixture certificates and individual weight tests separately. Seeded draws can repeat. A single independently replayed nonreal-root witness settles the stronger question negatively.

The first milestone is 256 sampled pairs beyond the proposer's size-ten range. The background worker saves its cursor and stops on a verified witness.

```sh
python3 -B semiorder_search.py --validate
python3 -B semiorder_search.py --state /tmp/semiorder-pilot.json --cases 32
python3 -B semiorder_search.py --replay /path/to/state.json
```

## First background checkpoint

The first 64 draws include 32 pairs at each of sizes 11 and 12. Common sign intervals certify every mixture for 47 of those draws. The other 17 passed all seven rational Sturm checks, for 119 individual weight tests. No witness was found in this checkpoint.
