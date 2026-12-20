# Long-cycle excedance polynomials

26 November 2026

For $n\ge k\ge3$, let $E_{n,k}(t)$ count permutations of $[n]$ with all cycles of length at least $k$, weighted by $t^{\#\{i:\pi(i)>i\}}$. The conjecture asserts real-rootedness and consecutive interleaving in $n$. It concerns excedances. Counting descents on the same permutations gives a different family.

The author's catalog lists this conjecture and reports checks for $k\le6$ and $n\le22$. A search for minimum cycle length, excedance polynomials, real-rootedness and interlacing located the catalog, the known derangement case, and earlier results on single cycles and related statistics. I found no resolution for general $k\ge3$. [Conjecture, recurrence and prior checked range](https://www.symmetricfunctions.com/realRootedOpenProblems.htm) · [Earlier work on cycles and excedances](https://arxiv.org/abs/1908.01084)

## Results of this investigation

Both properties hold for every cutoff in the single-cycle range $k\le n<2k$, with consecutive pairs whose two indices are in that range. A change of variable reduces the general conjecture to smaller polynomials with positive coefficients and an explicit differential recurrence. The delayed term of this recurrence can oppose the derivative term at a root, so the termwise sign argument for the Eulerian polynomials needs an additional estimate in the multiple-cycle range.

The exact search found no counterexample for every $3\le k\le34$ and $k\le n\le55$. It checked **1,168 consecutive pairs**, each with earlier index $k\le n<55$, and both properties for their rows. The checked pairs have strict interlacing after removing the common root at zero. The general conjecture remains open in this report.

## Single cycles and the gamma polynomials

A cycle of length $m$ contributes $tA_{m-1}(t)$, where $A_l$ is the Eulerian polynomial. Indeed, write the cycle starting with its smallest element. The first arrow is an ascent and the closing arrow is a descent. The intermediate arrows count ascents in an arbitrary permutation of the other labels. For $k\le n<2k$ every allowed permutation is one cycle, giving $E_{n,k}=tA_{n-1}$. The Eulerian recurrence

$$A_{m+1}=(1+mt)A_m+t(1-t)A'_m$$

gives strict interlacing at the negative roots of $A_m$, since $t(1-t)<0$ there. Starting with $A_1=1$, the signs at those roots and between zero and negative infinity give the full degree of $A_{m+1}$ in distinct negative roots. Adding the common zero gives weak interleaving for $E_{n,k}$. [Eulerian normalization and recurrence](https://www.symmetricfunctions.com/eulerian.htm)

Now write $F_{n,k}=E_{n,k}/t$. It has degree $d=n-2$ and is palindromic by the cycle decomposition. Use $y=t/(1+t)^2$ and define

$$F_{n,k}(t)=(1+t)^d G_{n,k}(y).$$

The coefficients of $G_{n,k}$ are positive across degrees $0,\ldots,\lfloor d/2\rfloor$. To see this, each Eulerian polynomial has positive coefficients in its gamma basis. This follows inductively from the Eulerian recurrence, whose gamma form for a polynomial of degree $d$ is $(1+2dy)G+y(1-4y)G'$. Its coefficient of $y^i$ is $(1+i)g_i+(2d-4(i-1))g_{i-1}$, with missing indices interpreted as zero. The top degree at the next step is positive because an added top term occurs exactly when $d$ is odd. A product of cycle contributions for a permutation with $c$ cycles, after dividing by $t$, contributes $y^{c-1}$ times the product of the Eulerian gamma polynomials, multiplied by the common $(1+t)^{n-2}$. All contributions are nonnegative. The single-cycle contribution gives strict positivity through the top degree.

Each negative gamma root yields two negative reciprocal roots of $F$ by $y=t/(1+t)^2$. The branch $-1<t<0$ is strictly increasing and maps onto the full negative real axis. The other branch produces the roots below $-1$ by reciprocation. An odd $d$ adds one root at $-1$, and positivity of the top gamma coefficient ensures the stated multiplicity there. This proves equivalence of real-rootedness. The ordering on the right branch also proves equivalence of oriented consecutive interleaving. When $d$ is even, the later row is odd and begins at $-1$ on that half, followed by alternating earlier and later right-branch roots. This gives equal-degree gamma rows alternating with the earlier row to the left. When $d$ is odd, the later row has one additional right-branch root and its gamma roots bracket those of the earlier row. Reciprocation supplies the other half in either case. [Interleaving convention](https://www.symmetricfunctions.com/realRootedInterlacing.htm)

## Recurrence and the sign obstruction

Inserting the largest label after one of the existing $n-1$ labels preserves the excedance count at the old excedance positions, and increases it at every other position. The other possibility is that the largest label belongs to a cycle of size exactly $k$, contributing a delayed term. Dividing the recurrence by $t$ and passing to gamma coordinates gives, for $n>k$,

$$
G_{n,k}=(1+2(n-3)y)G_{n-1,k}+y(1-4y)G'_{n-1,k}
+\binom{n-1}{k-1}y G_{k,k}G_{n-k,k},
$$

where the last term is absent for $n<2k$. This follows by differentiating the change of variables. The product has the factor $y$ because the powers of $(1+t)$ accompanying its two factors total $n-4$.

At $(n,k)=(8,4)$ the previous gamma row is $1+52y+136y^2$ and the product in the delayed term is $(1+2y)^2$. At the smaller root $r$ of the previous row, the derivative is negative and the product is strictly positive, since the previous row at $-1/2$ is $9$. Both $r(1-4r)$ and $r$ are negative. Thus the derivative contribution is positive and the delayed contribution is negative. The full pair still strictly interlaces, as verified exactly. An induction based on both terms contributing the required sign separately therefore fails already at this pair. The remaining challenge is controlling the combined sign at roots, or proving interleaving by a different argument. [Author’s insertion recurrence](https://www.symmetricfunctions.com/realRootedOpenProblems.htm)

## Exact computation

The search compared two coefficient formulas throughout the grid. One inserts the largest label or adds its $k$-cycle. The other removes the whole cycle containing that label, sums over all its possible lengths, and obtains its weight from the explicit alternating-sum formula for Eulerian numbers. The two cycle coefficient constructions were checked through size 55. Brute-force enumeration additionally reproduced 21 rows through size 8. That brute-force cross-check is available on its own as a standard-library-only script, including the transitions at $n=2k$ for $(n,k)=(6,3)$ and $(8,4)$: `python3 conjectures/long-cycle-excedances/verify_direct.py`.

Each consecutive gamma pair passed a positive-definite integer Bézout check. The polynomial in the original excedance variable, divided by its common factor $t$, was checked directly on all pairs with later index at most 16 and on three selected pairs at the upper boundary. The source code records the checked range for each cutoff. All arithmetic that decides a verdict is exact. [Verifier](verify.py) · [Recorded coverage](results.json) · [Bézout certificate used by the verifier](../set-partition-polynomials/THEORY.md)

From the repository root, install the pinned dependencies from `conjectures/set-partition-polynomials/requirements.txt` in a Python virtual environment, then run:

```sh
.venv/bin/python conjectures/long-cycle-excedances/verify.py --nmax 55 --kmax 34
```

The one-worker run follows the prior CPU budget on the eight-core machine. The proof of the single-cycle range and the sign obstruction are independent of the finite search.
