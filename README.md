# MathProofs

🟢 Result complete · 🟡 Work started · 🔴 Not started

| Status | Problem or result | Current outcome |
| --- | --- | --- |
| 🟢 | A smaller counterexample to permutation-pattern interval rank-unimodality | Found a witness with top length **372** by adapting the earlier construction. Three consecutive ranks have sizes **4,779,709 > 4,778,890 < 4,786,406**. [Proof and replay](conjectures/permutation-interval-unimodality/SEARCH_REPORT.md#replay-and-smaller-counterexample) · [Upstream PR](https://github.com/1337isnot1337/solved-conjectures/pull/1266) |
| 🟢 | Consecutive-width interlacing for skew Schur Ehrhart numerators | Found a **nine-letter counterexample**. The two degree-15 numerators are real-rooted and their roots fail to interlace. [Certificate](conjectures/skew-schur-ehrhart/WIDE_RUNS.md#consecutive-widths-can-fail-to-interlace) |
| 🟢 | Skew Schur Ehrhart real-rootedness over at most three letters | Proved real-rootedness for all skew shapes in this range. [Proof](conjectures/skew-schur-ehrhart/README.md) |
| 🟢 | First periodic index of Morse-link counts modulo powers of three | Proved the first periodic index is $\max(1,\lceil(r-4)/2\rceil)$ modulo $3^r$ for $r\ge3$. [Proof](conjectures/morse-link-valuations/THREE_ADIC_PERIODS.md#exact-first-index-of-periodicity) · [Prior work](conjectures/morse-link-valuations/PRIOR_ART.md) |
| 🟡 | Skew Schur Ehrhart real-rootedness for general alphabets | Exact root counts and coefficient screens continue across shapes and prime alphabet sizes. No counterexample to real-rootedness found. [Search checkpoint](conjectures/skew-schur-ehrhart/prime-alphabet-checkpoint.json) |
| 🟡 | Rank-unimodality of composition ideals | More than **1.4 million** exact grid checks without a counterexample. [Search and replay](conjectures/composition-ideal-unimodality/SEARCH_REPORT.md) |
| 🟡 | Real-rootedness for balanced binary arrays | Exact root counts passed through **156 rows** for four columns and row limit two. The general question remains open. [Search and replay](conjectures/balanced-binary-arrays/README.md) |
| 🟡 | Erdős #677 · Equal LCMs of disjoint intervals | Ruled out **3.2 million** length-and-earlier-start cases, covering every later disjoint start for each case. [Search bounds and replay](conjectures/erdos-677/README.md) |
| 🟡 | Gao–Gu 4.14 · The 3-adic valuation pattern | Verified a bounded range with a **2,049-digit** certificate. The all-index question remains open. [Analysis and replay](conjectures/morse-link-valuations/THREE_ADIC.md) |

## Research queue

Public sources checked on 5 December 2026. The search turned up no complete proof or counterexample for these exact statements. Known checks and related results set the starting points below.

| Status | Open problem | First calculation |
| --- | --- | --- |
| 🔴 | **Semiorder descent polynomials under one deletion.** If two semiorders share a left-endpoint labelling and differ by one comparability, do all convex combinations of their descent polynomials have only real roots? | Start at **11 elements**, beyond Alexandersson’s check through 10. Enumerate eligible pairs, count descents by dynamic programming on order ideals, and test rational mixtures. A pair, a rational mixture, and an exact root count would certify a failure. [Statement and baseline](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#semiorderEulerianZeros) |
| 🔴 | **Gao–Gu 4.11 · The original 2-adic Morse-link formula.** Does one 2-adic parameter with the prescribed final six bits explain the adjusted valuations for every index? | Compute $v_2(L_n-C_n)-s_2(n)-2$ with the weighted Catalan recurrence. A negative value or incompatible residues for the parameter would refute the formula. The known $k=2$ counterexample concerns Conjecture 4.12. [Original §4.3](https://arxiv.org/pdf/1908.03914#page=25) · [Scope of the related disproof](https://aixiv.online/abs/2611.03274) |
| 🔴 | **Lascoux-series interlacing along left weak-order covers.** For staircase weights, do the numerator polynomials interlace across every left weak-order cover? | Compute numerator pairs by exact divided differences and isolate their roots. A certified failure on one left cover would settle this question negatively. Published strong Bruhat and right weak-order failures concern the corresponding broader or different cover relations. [Open question](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#openProblemsPolytopes) · [Lascoux series](https://arxiv.org/abs/2608.15100) |
| 🔴 | **Gessel–Zhuang 7.1 · Real-rooted inverse-peak refinements.** Do the four families obtained by fixing the designated direct statistic have only real roots? | Reproduce the authors’ coefficient formulas and extend their check beyond **size 50**. A size, a fixed statistic value, and a deficient exact root count would give a counterexample. [Original §7.1 and search bounds](https://doi.org/10.1017/fms.2024.89) |
