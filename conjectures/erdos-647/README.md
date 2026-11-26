# A new Erdős–Selfridge divisor-function exception — #647

Research candidate from the [original shortlist](../../catalog/FINITE_COUNTEREXAMPLE_SHORTLIST.md).

**Target:** find `n>24` for which `m+tau(m)<=n+2` for every `1<=m<n`. One such integer gives an affirmative answer to the existence question and refutes the claim that no further exception exists. [Mian and Siddique's August 2026 certificate paper](https://arxiv.org/abs/2608.17880).

**Search approach:** derive congruence filters and test `tau(n-k)<=k+2`. For final verification, the elementary bound `tau(m)<=2 sqrt(m)<2 sqrt(n)` means shifts `k>=ceil(2 sqrt(n))` pass automatically. Hence the candidate check is finite, although potentially huge.

**Certificate:** the candidate integer and rigorous divisor bounds for the remaining shifts, with exact factorization witnesses where used.

**Obstacle:** the paper supplies a kernel-checked exclusion through `10^9` and cites much larger computational ranges. A [public GPU-search repository](https://github.com/veljjanoski/erdos647) reports no example through `10^22`; that claim was not replayed here. A new arithmetic reduction is a more plausible starting point than an ordinary larger scan. This entry is emphatically not an unattended or easy numerical target.
