# Must a diameter-minimizing packing contain a unit equilateral triangle? — #99

Research candidate from the [original shortlist](../../catalog/OPEN_MATH_PROBLEMS_REFERENCE.md).

**Open question.** Among `n` planar points with minimum pairwise distance 1, minimize the diameter. For all sufficiently large `n`, must **every** minimizing configuration contain an equilateral triangle of side 1? [Source](https://www.erdosproblems.com/99).

**Proposed route.** Work with contact graphs and diameter constraints. Search for a local deformation that improves the diameter whenever the contact graph has no triangle, then identify the rigidity cases where the deformation fails.

**First target.** Such a deformation lemma for a specified class of contact graphs.

**Assessment.** A visual and computationally interesting question, but numerical optimization proves neither global optimality nor exact equality of lengths. [A September 2026 preprint by Archit Das](https://zenodo.org/records/22768362) reports stress and rigidity reductions, so this direction requires comparison with recent work.
