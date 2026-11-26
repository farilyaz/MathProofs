# Set-partition polynomial conjecture: initial investigation

Date: **26 November 2026**. Status: **completed; no counterexample in the tested range; independent audit passed**.

## Question and current literature status

For an unordered set partition `pi` of `[n]`, count its blocks with at least `j` elements, and define

```text
P(n,j;t) = sum over pi of t^(number of blocks of size at least j).
```

The investigated claim is that these polynomials are real-rooted and consecutively interleave in `n`. The [author's current catalog](https://www.symmetricfunctions.com/realRootedOpenProblems.htm) still presents the unrestricted cutoffs starting at `j=4` as open. A targeted search located no full resolution. This is a dated status screen, not a guarantee that no overlooked or unpublished result exists. The [original author question](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials) dates to January 2024.

All block sizes remain allowed. The statistic counts only the large blocks. Restricting the allowed blocks to be large, or to be singletons or large, would change the problem.

## Completed main result

**No counterexample was found** on the full grid

```text
4 <= j <= 40,   0 <= n <= 160.
```

For every such cutoff, all consecutive pairs `(P(n,j),P(n+1,j))` with `0<=n<160` passed the exact matrix certificate. This covers **5,920 pairs** and **5,957 polynomial parameter cases**, counting index zero separately for each cutoff. Of the pairs, 777 are constant/constant and vacuous; 5,143 involve a nonconstant later polynomial.

Each nonconstant polynomial in this grid has simple, strictly negative roots according to the exact certificates. Equal-degree pairs alternate with the earlier polynomial's roots to the left; degree-increasing pairs have roots of the later polynomial bracketing the earlier roots. The claimed result is finite and conditional on correctness of the ordinary software implementation. **It is not a proof of the infinite conjecture**, a Lean-verified theorem, or a claim of research novelty.

The current catalog's reported check range is smaller than this grid. That comparison does not establish that this computation is the first to reach the present range.

## Method and reproducibility

Two exact integer constructions were required to agree throughout the generated grid: decomposition by the block containing label 1, and the author's derivative/delay recurrence. A positive-definite integer Bezout matrix for every consecutive pair certifies the required real-root and oriented interleaving properties. Exact leading principal determinants are retained in the case log. See [the full argument](THEORY.md).

The main run additionally performed **1,696 squarefree Sturm checks**. Six scheduled, redundant high-degree checks were explicitly skipped under the documented degree cap. The full matrix certificate was retained for every pair. Exact algorithms were used throughout; no floating-point root approximation determined a verdict.

The preliminary validation compared both recurrences on 105 parameter cases (`j=2..8,n=0..14`), compared with direct set-partition enumeration on 63 cases (`j=2..8,n=0..8`), and reproduced six published coefficient rows. Valid, invalid, nonreal-rooted, and repeated-root controls were exercised; matrix construction and fraction-free determinants were checked against separate symbolic calculations on controls.

For example, the reproduced cutoff-4 rows include

```text
P(4,4;t) = 14 + t
P(5,4;t) = 46 + 6t
P(8,4;t) = 2780 + 1325t + 35t^2
P(9,4;t) = 12644 + 8062t + 441t^2.
```

The independent audit does not import the search implementation. It constructs coefficients by counting partitions with selected marked large blocks and binomial inversion. It passed with the following exact scope:

| Check | Completed scope |
|---|---|
| Third coefficient construction | All 5,957 polynomial parameter cases |
| Additional exact real-root counts | 3,700 cases: every `1<=n<=100`, `4<=j<=40` |
| Separate determinant implementation | Every leading determinant on 336 selected nonempty matrices of dimension at most 6; 587 empty-matrix cases also passed vacuously |
| Record and source integrity | Full case-file hash, search snapshot hash, audit snapshot hash |
| Coverage audit | Each cutoff has exactly the earlier indices `0,1,...,159`, with no holes |

The main log contains **28,778 positive leading principal determinants**. The audit's extra root counts overlap the main run's sampled cases; the counts must not be added as though they represent disjoint parameter sets. For larger matrices, the stored certificate comes from the main implementation; the separate direct-determinant replay covers only the selected small matrices. All coefficients were independently reconstructed throughout the full grid.

The six optional Sturm skips in the main completed run were `(n,j)=(120,4),(140,4),(160,4),(140,5),(160,5),(160,6)`. They are recorded explicitly and were not needed for the exact primary matrix verdict. Some overlapping checks had already occurred in the archived partial run; this report does not count them as new coverage.

## Resource accounting and execution history

The machine reports **8 physical and 8 logical CPU cores**. All mathematical runs used one Python process, one observed worker thread, fixed one-thread library settings, and low scheduling priority. One busy core is at most **12.5% of total reported CPU capacity**, below the requested 20% limit. OS samples reported approximately one occupied core; they are saved in `results/resource_samples.txt`. This describes the research jobs, not other applications on the computer.

The main run had both wall-clock and CPU-time limits. The initial total allowance was 1,800 seconds. Timed search, audit, and final validation processes used **681.84 seconds wall time (11.36 minutes)** and **664.06 CPU seconds (11.07 CPU minutes)** in total, including the two preliminary attempts below. Lightweight environment setup, literature inspection, documentation, and final metadata/checksum work are outside that timed subtotal; the experiment stayed well within the allowance. No computational worker remains running.

| Attempt | Outcome | Wall seconds | CPU seconds |
|---|---|---:|---:|
| `initial` | Large-integer serialization error; archived prefix through `n=91,j=4` | 2.75 | 2.71 |
| `initial_v2` | Deliberately interrupted during expensive redundant Sturm calculation; archived prefix through `n=159,j=4` | 326.04 | 319.79 |
| `grid_v3` | Entire requested rectangle complete; no counterexample | 280.16 | 271.80 |
| Independent audit | Full coefficient reconstruction and the checks listed above passed | 72.22 | 69.45 |
| Final validation controls | Passed on the final search implementation | 0.66 | 0.30 |

The serialization issue was corrected by lifting Python's decimal conversion limit for internally generated exact integers. The second amendment capped redundant Sturm samples at degree 25, while retaining all primary matrix checks. Both changes and their rationale are preserved in [the protocol](PROTOCOL.md). Neither failed or interrupted attempt is presented as completion of the full grid.

## Files and replay commands

- [Search implementation](research.py).
- [Separate audit implementation](audit.py).
- [Validation results](results/tests.json).
- [Completed main-run summary](results/grid_v3/summary.json).
- [Independent audit result](results/grid_v3/audit.json).
- [Final coverage and budget audit](results/completion_audit.json).
- [Exact coefficients and determinant records](results/grid_v3/cases.jsonl).
- [Source and status notes](sources/STATUS.md).
- [Environment and replay instructions](README.md).

Python: 3.14.6. SymPy: 1.14.0. mpmath is pinned to 1.3.0. Code snapshots and SHA-256 hashes bind the run records to their implementations; coefficient vectors use ascending powers of `t`. Raw machine data are preserved separately rather than embedding millions of determinant digits in Markdown. This report contains the question, method, findings, history, resource accounting, and limitations, with links to the full reproducible artifacts.

The directory's `SHA256SUMS` inventory checks file integrity; it is not a cryptographic signature or proof of the mathematics. The archived `results/grid_v3/research_snapshot.py` and `audit_snapshot.py` reproduce the actual implementations. `finalize.py` reruns the coverage, continuity, degree, positivity, hash, and recorded-budget checks against these artifacts.

## What follows from this investigation

Within the completed finite grid, both requested properties passed exact checks. No disproof has been obtained. Larger parameter values remain unchecked, and finite success cannot decide whether a counterexample exists elsewhere. A sensible next investigation would choose a new range or examine whether the matrix positivity can be proved structurally, rather than treating repeated finite success as a general proof.
