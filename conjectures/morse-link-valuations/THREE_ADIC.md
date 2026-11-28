# Gao–Gu Conjecture 4.14 · 3-adic interpolation and residue search

**Status.** The conjecture asks whether the valuation of $L_n-1$ for odd $n\ge3$ is determined by the first nonzero digit and the valuation of $n-\alpha$ for some $\alpha\in\mathbb Z_3$. The computation forces 96 digits. The argument below gives a formula at every depth for a 3-adic limit of the Morse link counts, and compares that limit to the original counts. The remaining case for the original conjecture is an unusually close approximation of $\alpha$ by an odd positive integer. [Gao and Gu, Conjecture 4.14](https://arxiv.org/pdf/1908.03914#page=26)

## Exact search

The script starts with all odd indices $n=3+2m$. It probes nine indices at each node in the ternary residue tree, one in each grandchild class. A child with two different observed valuations must contain $\alpha$ if the conjecture holds, since every child away from $\alpha$ has fixed valuation and leading nonzero digit in $n-\alpha$. Two such children would give a finite disproof.

Rather than enumerating indices up to the largest probe, the script applies powers of the truncated two-step transfer matrix. It cubes the stride matrix and carries the current state forward at each forced step. At precision $3^{110}$ it needs 113 heights. For the first two and final nodes, it also recomputes all nine coefficients via parity extraction from the finite continued fraction (the Bostan–Mori method). This method halves the requested index at each step. The 96-level pass produced the following forced residue, with exactly one varying child at every level.

~~~text
alpha = 342874811979741980975776644516477921323151461  (mod 3^96)
~~~

## A 3-adic limit of the counts

For each modulus $3^r$, choose a cutoff $H$ such that the product of the edge weights $b(h)=(2h+1)^2$ for $0\le h<H$ vanishes modulo $3^r$. A path reaching height $H$ crosses each of these edges upwards and contributes zero at this precision. Work with the symmetric matrix $T$ on heights $0,\ldots,H-1$, with weight $2h+1$ in both directions across edge $h,h+1$. On a closed walk each edge is crossed equally often upwards and downwards, so $(T^{2n})_{00}$ is $L_n$ modulo $3^r$.

Put $W=T^4$. Modulo three, the edges of weight zero cut $T$ into a first block of size two and blocks of size at most three. A size-two block squares to the identity. A size-three block $S$ satisfies $S^3=2S$, since both its edges have square one. A size-one block is zero. These identities give $W^2=W$ and $T(I-W)=0$ modulo three. Over $\mathbb Z_3$, the commuting sequence $W^{3^j}$ converges to a symmetric idempotent $P$. Indeed, cubing two commuting matrices congruent modulo $3^a$ improves congruence to $3^{a+1}$ for $a\ge1$. Apply this to consecutive powers and to the pair $W^2,W$ to prove convergence and idempotence respectively. In particular $P\equiv W\pmod3$.

Define $S_n=\lim_{j\to\infty} L_{n+2\cdot3^j}$ in $\mathbb Z_3$. Modulo each $3^r$ this is $(T^{2n}P)_{00}$. This argument also shows the answers obtained at different cutoffs are compatible, since they come from the same sequence of integer counts.

Write $e_0$ for the first coordinate vector and $y=(I-P)e_0$. The first block gives $We_0\equiv e_0\pmod3$, so $y\equiv0\pmod3$. We also have $T(I-P)\equiv0\pmod3$. Commutation and symmetric idempotence give
$$
L_n-S_n \equiv y^\mathsf{T}\bigl(T(I-P)\bigr)^{2n}y \equiv 0 \pmod{3^{2n+2}}.
$$
For the last congruence choose precision at least $2n+2$. Each matrix factor contributes one power of three and each vector contributes one more.

## The valuation formula for the limit

For $a\in\{3,5,7\}$, use the forward-difference expansion
$$
S_{a+6k}-1=\sum_{j\ge0} C_{a,j}\binom{k}{j},\qquad k\in\mathbb Z_3.
$$
At each precision, $C_{a,0}=(T^{2a}P)_{00}-1$ and for $j\ge1$, $C_{a,j}$ is the first entry of $T^{2a}(W^3-I)^jPe_0$. On the image of $P$, $W$ is the identity modulo three. Thus $W^3-I$ is divisible by nine on that image and $v_3(C_{a,j})\ge2j$. The binomial expansion for nonnegative integer $k$ proves the displayed identity there, and the divisibility bound gives a continuous extension to all $\mathbb Z_3$.

The finite differences at the first four indices, in order from $j=0$ to $3$, are as follows modulo $3^7=2187$. They can be verified at cutoff $H=8$ by computing the $(0,0)$ entries of $T^{4\cdot3^7+2(a+6k)}$ for $0\le k\le3$.

| Base $a$ | $C_{a,0}$ | $C_{a,1}$ | $C_{a,2}$ | $C_{a,3}$ |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 324 | 972 | 729 | 0 |
| 5 | 1215 | 486 | 729 | 0 |
| 7 | 729 | 729 | 729 | 0 |

For base 3, the valuation is always 4 from the constant term. For base 7, division by $3^6$ gives $1+k+\binom{k}{2}\pmod3$, which is nonzero at all three residues. The valuation is always 6.

For base 5, put $F(k)=(S_{5+6k}-1)/3^5$. Its constant term is integral and its linear coefficient is a unit. The terms of order $j\ge2$ form a strict contraction. To see this, the difference of two values of the falling factorial polynomial at $x,y\in\mathbb Z_3$ is divisible by $x-y$. Thus each divided term gains at least one factor of three if $v_3(C_{5,j})\ge6+v_3(j!)$. The table gives this at $j=2,3$, and the bound $2j$ gives it for $j\ge4$. Therefore $F(x)-F(y)$ has valuation exactly $v_3(x-y)$ when $x\ne y$. The reduction of $F$ modulo three is affine with unit slope. Lifting its unique zero one digit at a time gives a unique $\beta\in\mathbb Z_3$ with $F(\beta)=0$.

With $\alpha=5+6\beta$, for odd $n\ge3$ the result is
$$
v_3(S_n-1)=
\begin{cases}
4 & n\equiv 0\pmod3,\\
6 & n\equiv 1\pmod3,\\
4+v_3(n-\alpha) & n\equiv 2\pmod3.
\end{cases}
$$
We use infinite valuation at zero. The argument therefore gives a formula even on the branch containing the root.

## Exact comparison with the original counts

We can sharpen the comparison to the following congruence for every odd $n\ge3$.
$$
\frac{L_n-S_n}{3^{2n+2}}\equiv9\pmod{27}.
$$
For any sufficiently large cutoff, let $Q=I-P$, $u=Qe_0/3$, and $U=TQ/3$. The scaled difference is $u^\mathsf{T}(U^2)^n u$. For its value modulo 27 it suffices to compute $T,P$ modulo 81. The symmetric edge at height 40 has weight 81, splitting off heights 0 through 40 modulo 81. Since the projection is a power of $T$ at finite precision, the computation at these 41 heights determines the answer. The exact certificate takes $P=T^{4\cdot81}\bmod81$ and obtains
$$
(U^2)^8u=(U^2)^2u\bmod27.
$$
The dots with $u$ at $n=3,5,7$ are all 9 modulo 27. The state recurrence propagates the period six at every subsequent index. Thus $v_3(L_n-S_n)=2n+4$, with leading digit 1.

On the branches $n\equiv0,1\pmod3$, the valuation formula for $S_n-1$ transfers to $L_n-1$ for every odd $n\ge3$. On the third branch it transfers whenever $d=v_3(n-\alpha)<2n$. At the boundary $d=2n$, the linear coefficient of $F$ gives the stronger comparison
$$
(S_n-1)/3^{d+4}\equiv (n-\alpha)/3^d\pmod3.
$$
Indeed, the divided difference of $F$ is $2$ modulo three and $n-\alpha=6(k-\beta)$. The leading digit 1 in the error therefore preserves the valuation at the boundary when the leading digit of $n-\alpha$ is 1 and raises it when that digit is 2. For $d>2n$ finite, the smaller error valuation gives $v_3(L_n-1)=2n+4$.

Every valuation in the 96-level search is below its comparison precision. Consequently the observed variations also force the root of the stable function into the reported residue class. At odd $n\ge49$ below $3^{96}$, every $n$ other than the representative itself differs from $\alpha$ modulo $3^{96}$. The representative occurs among the matrix probes and satisfies the comparison directly. The finitely many smaller odd indices on the third branch satisfy $d<2n$ from the known digits. The formula for the original sequence therefore holds for **every odd $3\le n<3^{96}$**, with $3^{96}=6362685441135942358474828762538534230890216321$.

For any proposed root other than $\alpha$, choose two sufficiently large odd integers in distinct valuation shells about $\alpha$ inside the first residue class separating the two roots. By taking the indices large enough for the comparison, their valuations differ, although their distances and leading digits relative to the other proposed root agree. Hence only $\alpha$ can satisfy the full conjecture. For finite $d$, the remaining obstruction is exactly an odd index with $d>2n$, or $d=2n$ with leading digit 2. Each would disagree with sufficiently large odd indices in its same shell and leading-digit class. A possible positive odd integer root itself must also be addressed because its first nonzero digit is undefined. The digit search has yet to settle these all-index cases.

## Reproduce

Run from the repository root.

~~~sh
PYTHONDONTWRITEBYTECODE=1 python3 conjectures/morse-link-valuations/lift_three_adic.py
PYTHONDONTWRITEBYTECODE=1 python3 conjectures/morse-link-valuations/three_adic_stable.py
~~~

Lean 4.19.0 checks the finite-difference table using kernel reduction. The theorem's printed axiom list is empty. The transient cycle and residue probes are checked by the exact Python scripts, and the interpolation and comparison proofs are written above.

~~~sh
lean +leanprover/lean4:v4.19.0 conjectures/morse-link-valuations/ThreeAdicCertificate.lean
~~~

[Residue tree data](three-adic-lifts.json) · [Original finite scan and 5-adic result](README.md)
