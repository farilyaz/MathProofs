# Finding and verifying counterexamples with ChatGPT

One conjecture folder, an exact search, and a small certificate are enough to start. Add a Lean project when the certificate and the mathematical argument connecting it to the statement are clear.

## From paper to witness

1. **Pin the statement.** Record the paper version, conjecture number, domain, and quantifiers. Look for prior results under the authors' names and equivalent formulations. Write down what a witness would have to prove.
2. **Derive a test that can fail.** For a universal inequality, evaluate the sign exactly. For real-rootedness, look for a discriminant, a necessary inequality, or an exact Sturm count. For an assertion that one hidden parameter explains an entire sequence, turn observations into constraints and search for incompatible ones.
3. **Search where structure makes the test cheap.** Reuse recurrences, exploit symmetries, and try families with adjustable parameters. Check the implementation against small examples computed directly. Use exact integers, rationals, or modular arithmetic for any claimed failure.
4. **Replay the smallest witness found.** Use a second method and record the data, formulas, and a short written argument. Record search bounds and seeds for negative runs.
5. **Formalize the connection in Lean.** Encode the paper's statement and the witness. Prove the reduction from the original objects to the certificate, verify the arithmetic, and finish with a theorem refuting the original statement. Pin the toolchain, build from source, and run `#print axioms` on the final theorem. Review the theorem's definitions and quantifiers against the paper. Disclose if any step uses native evaluation, which trusts the compiler for that computation. [Lean verification reference](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)

## Examples

- **Gao–Gu.** Three weighted Catalan counts force incompatible residues for a single 2-adic parameter. The large integers are outputs of dynamic programming. A full formalization needs a proof that the recurrence counts the stated weighted paths, the exact valuations, and the congruence contradiction in the original domain or a proved finite reduction. [Exact replay](../conjectures/gao-gu-4-12/README.md)
- **Caiolo–Ferroni–Hoster.** The authors of the disproof use a rank-five matroid construction with computable flag counts. The counts give two quadratic gamma polynomials. Their negative discriminants at $q=17$ are the circulated integers. The published Lean verification covers the matroid construction, flag counts, and failure of real-rootedness throughout the family for prime powers $q\ge 17$. [Research log](https://github.com/1337isnot1337/solved-conjectures/issues/111) · [Formal verification](https://github.com/1337isnot1337/solved-conjectures/pull/569)
- **Permutation-pattern intervals.** Our first bounded scans missed the counterexample. After checking a published direct-sum construction, we could tune its parameters by two integer inequalities and get a witness of top length 372. The mathematical work is proving that the coefficients count distinct patterns in the specified interval. [Local report and replay](../conjectures/permutation-interval-unimodality/SEARCH_REPORT.md#replay-and-smaller-counterexample)

## Prompt for one research pass

> Investigate [paper, conjecture number] in its own folder. Write the exact statement, check the latest literature and Lean work, and identify what would refute it. Derive a bounded exact search with [CPU and time budget]. Validate it against direct enumeration on small cases. If a witness appears, shrink it and reproduce its certificate with an independent algorithm. Write the proof connecting the certificate to the source statement. If Lean is available, formalize the original claim and its refutation, build the final theorem and record its axioms. If no witness appears, write the exact bounds and the best mathematical obstacle or partial result. Report what ran and what remains.
