# An exact comparison for parking excedance sets

**Research draft.** Give $m$ labelled cars $n\ge m$ spaces on a line. Each car tries its preferred spot, then moves right until it finds a vacancy. Choose uniformly among the preference words for which all cars park. We study the set $S$ of labels $i$ with preference strictly greater than $i$.

Put $M=n-m+1$ and $b=\min(m,M)$. Three consequences of the identity below are:

1. The random set $S\cap[b]$ is determinantal for **every** street length. For $i,j\le b$ its kernel is
$$
K_{ij}=\left(1-\frac{i}{n+1}\right)\mathbf{1}_{i=j}
-\frac{\sqrt{ij}}{(n+1)M}.
$$
Thus the probability that a specified subset of those cars all exceed their labels is the corresponding principal minor. The formula already fails for each individual label $i>M$.
2. If $\sum_{i=1}^m 1/(n+1-i)\le1$, the same kernel on all labels defines a comparison process. For every increasing event its probability is at most the parking probability. This comparison still holds conditional on any fixed pattern on the first $b$ labels having positive probability.
3. The two count distributions have identical upper tails at thresholds $1,\ldots,b$. At each threshold $M<k\le m$ the parking probability of at least $k$ excedances is strictly larger. For $n=2m-2$ and $m\ge4$ only the top tail changes, by exactly $m^{m-2}/[M(n+1)^{m-1}]$.

The comparison process can exist even when the actual polynomial has nonreal roots. For example $m=6,n=10$ satisfies the reciprocal-sum condition, while the [six-car calculation](HALF-DENSITY-BOUNDARY.md#an-exact-six-car-counterexample) proves nonreal roots.

## A signed count with one extra spot

Let $E(\mathbf t)=\sum_w\prod_{i\in S(w)}t_i$ over successful words. Put $Z=\operatorname{diag}(t_i)$, $A=\operatorname{diag}(i)$ and $B=(n+1)I-\mathbf1\mathbf1^{\mathsf T}$. The comparison polynomial is
$$
D(\mathbf t)=\det(A+ZB).
$$
Give each car an extra possible preference $n+1$, with weight $t_i$ as for any preference above its label. A word using the extra spot $J$ times receives signed multiplier $1-J$. Summing its weighted contributions over all words gives $D$, by expanding the diagonal determinant with one rank-one subtraction. No independence of the successful preferences is assumed.

Call a suffix of length $N$ in this extended street bad when at least $N$ preferences lie there. With no bad suffix, no car uses the extra spot and the original word parks. Indeed, for every $k$ the final $k$ original spaces must hold at most $k$ preferences. These tests suffice since sorting preferences in decreasing order allows assignment to the spaces from right to left, and first-vacancy parking succeeds whenever such an assignment exists (exchange the first car into its earliest available feasible spot).

Otherwise take the **longest** bad suffix. Its length $N$ is at most $m$. It contains exactly $N$ preferences, and no car prefers the spot preceding it, since the next longer suffix is good. Write $r=m-N$ and $a=n+1-N=M+r$. The $r$ outside cars park successfully in the first $a-1$ spots. Conversely any such outside assignment and any choices for the other $N$ cars in the suffix give this longest bad suffix. This follows by extending the suffix leftward past the empty spot and testing the outside suffix capacities.

For a set $O$ of $r$ outside labels, let $F_O$ be their successful enumerator on $a-1$ spots, retaining the original thresholds $i$. Write $I=[m]\setminus O$ and
$$
h_i=\max(0,i-a),\qquad v_i=h_i+(N-h_i)t_i.
$$
The signed inner sum is
$$
\prod_{i\in I}v_i-\sum_{i\in I}t_i\prod_{j\in I\setminus\{i\}}v_j
=\frac1N\sum_{i\in I}h_i(1-t_i)\prod_{j\in I\setminus\{i\}}v_j.
$$
Summing the partition and moving the bad terms to the other side gives the exact identity
$$
E-D=\sum_{r=0}^{m-M-1}\sum_{|O|=r}\frac{F_O}{m-r}
\sum_{i\in I}h_i(t_i-1)\prod_{j\in I\setminus\{i\}}v_j .
$$
An empty sum is zero. Terms with $r\ge m-M$ vanish because all $h_i$ are zero. In particular this recovers the [half-density determinant](HALF-DENSITY.md) with separate variables.

## What the correction changes

Each term transfers a nonnegative weight from a set lacking $i$ to the same set with $i$ included. Only labels $i>M$ receive such transfers. Every $i>M$ receives positive mass by taking $r=0$. This proves exact agreement on the first $b$ coordinates and strict increase of every later marginal after dividing by the common total $E(\mathbf1)=D(\mathbf1)=M(n+1)^{m-1}$. Any increasing test function has nonnegative change under every transfer. Restricting to a given prefix pattern preserves this inequality because a transfer never changes that pattern.

For $d=m-M>0$, specializing all variables to $t$ gives
$$
E(t)-D(t)=(t-1)t^M R(t)
$$
where $R$ has strictly positive integer coefficients in every degree from zero to $d-1$ and no others. Indeed at least $M$ inner labels have $h_j=0$ since $a=M+r$ and only $r$ labels are outside. They supply factors of $t$. The term $r=0,i=m$ alone has all degrees from $M$ through $m-1$ before multiplication by $t-1$, since the other $d-1$ active factors have both coefficients positive. Integrality follows by polynomial division. The upper-tail difference at $k$ before normalization is exactly $[t^{k-1}]t^M R(t)$ by telescoping. For $d=1$ the sole term yields $R=m^{m-2}$.

## When the comparison is a probability law

Write $W=A+B=(n+1)I-\mathbf1\mathbf1^{\mathsf T}$. Factoring $W$ on the right gives
$$
D(\mathbf t)/D(\mathbf1)=\det(I+(Z-I)BW^{-1}).
$$
Conjugating by $A^{-1/2}$ replaces $BW^{-1}=I-AW^{-1}$ by $K=I-A^{1/2}W^{-1}A^{1/2}$, with entries as displayed above. Expanding in $t_i-1$ shows that inclusion weights are principal minors of $K$. Restricting to the first $b$ labels by setting later variables to one gives a probability law by the transfer identity. Its kernel and complement are positive semidefinite by the nonnegative principal minors and the displayed factorization.

For all labels the coefficient of a set $S$ in $D$ is
$$
\prod_{i\notin S}i\prod_{i\in S}(n+1-i)
\left(1-\sum_{i\in S}\frac1{n+1-i}\right).
$$
All coefficients are nonnegative exactly under the stated reciprocal-sum condition. Outside that range the algebraic identities still hold, but the full comparison has a negative weight at the entire set.

## Checks

Run `python3 -B verify_parking_flow.py` with Python 3.10 or newer. It enumerates preference words directly and compares every set coefficient with the transfer formula for 21 size pairs, $1\le m\le6$ and $m\le n\le\min(2m,8)$. It also checks every upper-tail difference, every prefix inclusion probability and each later single-car probability.

[The fixed-deficit implementation](verify_deficits.py) aggregates the regular labels, where $i\le M$. In the coordinate $y=1-1/t$, dividing each car's weights by $t$ gives inner factors $N-h_i y$. Regular cars assigned to the first $M$ spots have summed weight $M-iy$, so their selection is encoded by elementary symmetric polynomials. For a total of $q$ regular outside labels with $b'$ in the first $M$ spots, the other $q-b'$ labels are chosen in $\binom{M-b'}{q-b'}$ ways. They have unit weight at each later spot. The recursion processes spots $M+r$ down to $M+1$, requiring at least $s$ outside cars left below spot $M+s$ after its assignments. This enforces the empty spot and all outside capacity tests. Remaining special cars each contribute $M(1-y)$. The program checks equality with direct suffix enumeration at $m+1$ distinct arguments for every positive deficit through eight cars.
