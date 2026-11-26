# Initial research protocol

Date: 26 November 2026. Target: ordinary, unordered set partitions, with all block sizes permitted. The exponent counts blocks of size **at least** `j`; it does not count only blocks of size exactly `j` and does not require every block to be large.

For `n>=0`, `j>=4`, define `P(n,j;t)=sum_pi t^(number of blocks of pi having size >=j)`. Check both parts of the author's current conjecture: all zeros are real, and `P(n,j)` interleaves `P(n+1,j)` in the author's oriented convention. Equal-degree roots alternate with those of the earlier polynomial to the left. When degree increases by one, roots of the later polynomial bracket the earlier roots. Weak inequalities are allowed.

## Status screen

- [Author-maintained open-problem page](https://www.symmetricfunctions.com/realRootedOpenProblems.htm), accessed 26 November 2026: first unresolved cutoff reported as `j=4`, with evidence through `j<=6,n<=40`. The author reports `j=3` as proved and some restricted block-size families as proved. Those restricted families do not settle the present definition.
- [Per Alexandersson's original MathOverflow question](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials), January 2024: same counting statistic, derivative/delay recurrence, and additional stronger questions. This experiment targets consecutive interleaving, not every stronger historical claim.
- Search queries included combinations of “set partitions”, “big blocks”, “real-rooted”, “Alexandersson”, and “conjecture”. No full resolution of the present general formulation was located. This is not a complete literature review or a guarantee of openness.

## Resource limits

The machine reports 8 logical and 8 physical CPU cores. Run one Python process, no child workers, with mathematical library thread environment variables all set to 1, at nice priority 19. One fully occupied CPU is 12.5% of the reported total, below the user's 20% cap. This caps the research worker's use, not unrelated activity on the machine. Wall alarm and CPU-time limits terminate the search within its allocated allowance.

The initial total compute allowance is 30 minutes. Main search: at most 1,200 seconds wall time and CPU time. Reserve the remaining allowance for setup, tests, independent replay, and bounded follow-up if useful. Do not start simultaneous compute jobs. Record actual per-run wall and CPU times rather than implying all 30 minutes were spent.

## Initial search

Requested grid: `4<=j<=40`, `0<=n<=160`. Test pairs with earlier index `0<=n<160`, so every polynomial through index 160 is covered. A budget interruption leaves a precise prefix per cutoff, not a completed rectangle.

1. Generate exact integer coefficients twice: block-containing-label-1 recurrence and insertion derivative/delay recurrence. Require exact equality of all generated rows.
2. For every consecutive pair, form its integer Bezout matrix. Positive definiteness gives an exact certificate of real-rootedness and oriented strict interleaving. Constant pairs are vacuous. Save all exact leading principal determinants.
3. A failed strict certificate is only a candidate: classify weak interleaving using exact algebraic roots and squarefree Sturm counts before declaring a counterexample.
4. Independently count real roots with Sturm sequences on every row through index 40, every twentieth index thereafter, and each cutoff's final index.
5. Stop on the first candidate failure or at the budget. Preserve all completed records.

### Recorded amendment during the initial experiment

The first logging run failed after 2.75 seconds because Python's default decimal-integer conversion limit was too small for the exact determinants. Its data and traceback are preserved in `results/initial/` and `results/initial_console.jsonl`.

The corrected run `initial_v2` completed cutoff 4 through polynomial index 159, then was deliberately interrupted after 326.05 wall seconds (319.80 CPU seconds). The traceback locates the bottleneck in rational polynomial division inside the optional Sturm check at index 160. Its strict matrix certificate was not yet logged for that pair, so the archived completed range stops at 159. The old summary's verdict describes only its completed prefix, not completion of the requested grid.

For the resumed full grid (`grid_v3`), retain the exact matrix check on EVERY pair but cap optional redundant Sturm checks at degree 25. Log skipped cross-checks explicitly. This changes the secondary sampling schedule, not the conjecture, coefficient construction, primary certificate, or requested grid. Allocate at most 900 seconds to this run and 300 seconds to the separate audit; cumulative recorded computation remains under the original 1,800-second allowance. Do not claim the skipped checks were performed.

## Validation and evidence

Before searching, compare both recurrences through `n=14,j=2..8`; enumerate actual set partitions through `n=8`; reproduce the six published rows for `j=4,n=4..9`. Exercise valid, invalid, nonreal, and repeated-root controls. Verify matrix construction symbolically and fraction-free determinants against direct symbolic determinants on controls.

Save JSONL case records, exact coefficients, matrix leading minors, independent Sturm results, manifest, source code hash, timing, versions, and file hashes. Summarize all outcomes and limitations in a Markdown report. Finite verification is not a proof of the infinite conjecture. A claimed new computational range is not a claim of mathematical novelty until compared with other work.
