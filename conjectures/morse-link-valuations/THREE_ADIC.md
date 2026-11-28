# Gao–Gu Conjecture 4.14 · 3-adic interpolation and residue search

**Status.** The conjecture asks whether the valuation of $L_n-1$ for odd $n\ge3$ is determined by the first nonzero digit and the valuation of $n-\alpha$ for some $\alpha\in\mathbb Z_3$. The direct search forces 96 digits. A Newton lift independently reproduces them and computes 2,049 digits in total. The argument below gives a formula at every depth for a 3-adic limit of the Morse link counts, and compares that limit to the original counts. The remaining case for the original conjecture is an unusually close approximation of $\alpha$ by an odd positive integer. [Gao and Gu, Conjecture 4.14](https://arxiv.org/pdf/1908.03914#page=26)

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

## Faster lifting from a short block of ordinary counts

Write $F(t)=(S_{5+6t}-1)/3^5$ as above. For target precision $K$, let $J=\lceil 2(K+5)/3\rceil$. The same forward-difference coefficient bound $2j$ holds after translation to any integer center $b$, since the transfer formula simply starts at $5+6b$. For $j\ge J$,
$$
v_3\!\left(\frac{\Delta^j S_{5+6b}}{3^5 j!}\right)
\ge 2j-5-v_3(j!)\ge 3j/2-5\ge K.
$$
Here $\Delta$ advances the index by six. Thus, writing the binomial basis as falling factorials divided by $j!$, only the first $J$ coefficients of the translated expansion are needed modulo $3^K$. Each retained power coefficient is integral. This follows from the bounds for the original power series at center zero and translation over $\mathbb Z_3$, or directly by expanding its integral power series in the falling factorial basis. For the latter, the integers expressing monomials in falling factorials show that $\Delta^j F(b)$ is divisible by $j!$.

Compute the short window of $J$ consecutive terms at indices $5+6(b+i)$ to precision $R=K+5+v_3((J-1)!)$. Choose $b$ large enough that the transient comparison allows ordinary weighted path counts to replace $S$ throughout the window. The finite differences give a polynomial for $F(b+x)\bmod3^K$. Newton iteration doubles the precision since the derivative is a unit and the Taylor remainder is divisible by the square of the correction. The root starts at $x=2-b\bmod3$.

At $K=2048$, the window is only $1373,1379,\ldots,9581$. The resulting residue for $\alpha=5+6\beta$ is given in [the Newton certificate](three-adic-newton.json). It agrees with all 96 digits from the transfer search. The highest nonzero digit in this prefix is at position 2047. For every $n<3^{2047}$ other than the representative modulo $3^{2047}$, this bounds $v_3(n-\alpha)<2047$. At the representative the valuation is exactly 2047. A small check at indices with $2n<2047$ completes the comparison. Thus the original pattern is proved for **every odd $3\le n<3^{2047}$**.

If two positive integers $n<m$ both satisfy the necessary condition $v_3(n-\alpha)\ge2n$ and $v_3(m-\alpha)\ge2m$, then $3^{2n}$ divides $m-n$. Hence consecutive candidates for an exception are separated by at least $3^{2n}$. This gives a way to organize the remaining search. An all-index proof still needs a bound on how closely positive integers can approximate this particular $\alpha$.

## An independent recurrence from the secant numbers

Let $E^+_{2j}=(2j)![z^{2j}]\sec z$. The ordinary generating function $L(y)=\sum_{n\ge0}L_ny^n$ has the formal identity
$$
L(y)=1+\tanh\!\left(\sum_{j\ge1}\frac{4^{j-1}E^+_{2j}}{j}y^j\right).
$$
For the derivation, set $y=-1/(64x^2)$ in the Brouncker-type continued fraction recorded by Flajolet. The formal expansion $G(y)$ of $x\{\Gamma(x+1/4)/\Gamma(x+3/4)\}^2$ is the same weighted continued fraction as $L(y)$ with its first weight doubled. Thus $1/G=2/L-1$. The Bernoulli-polynomial expansion of the log gamma ratio gives
$$
[x^{-2j}]\log G=-4B_{2j+1}(1/4)/(2j(2j+1)).
$$
The odd part of the Bernoulli generating function at $1/4$ is $-t/(4\cosh(t/4))$, which gives $B_{2j+1}(1/4)=-(2j+1)(-1)^j E^+_{2j}/4^{2j+1}$. Substitution proves the identity. [Flajolet's continued fraction](https://wis.kuleuven.be/events/archive/OPSFA/OPSFA10/files/presentations/flajolet.pdf/%40%40download/file/flajolet.pdf#page=26)

Differentiating gives an exact recurrence via $(L-1)'=(1-(L-1)^2)\sum_{j\ge1}4^{j-1}E^+_{2j}y^{j-1}$. The Python replay agrees with exact weighted paths through index 96. The secant-number expression gives a separate route to study the divisibility of $L_n-1$ at the exceptional indices.

The same stable transfer gives the least eventual periods and their exact starting indices. [Period theorem](THREE_ADIC_PERIODS.md)

## Reproduce

Run from the repository root.

~~~sh
PYTHONDONTWRITEBYTECODE=1 python3 conjectures/morse-link-valuations/lift_three_adic.py
PYTHONDONTWRITEBYTECODE=1 python3 conjectures/morse-link-valuations/three_adic_stable.py
PYTHONDONTWRITEBYTECODE=1 python3 conjectures/morse-link-valuations/newton_three_adic.py --precision 2048
PYTHONDONTWRITEBYTECODE=1 python3 conjectures/morse-link-valuations/secant_recurrence.py
~~~

Lean 4.19.0 checks the finite-difference table using kernel reduction. The theorem's printed axiom list is empty. The transient cycle is checked by two calculations. The Python check uses modular matrix powers, and the Lean check applies the sparse transfer directly to vectors. The latter uses `native_decide` and reports `propext` and `Lean.ofReduceBool`. The root lifts are checked by exact Python arithmetic, with the interpolation and comparison proofs written above.

~~~sh
lean +leanprover/lean4:v4.19.0 conjectures/morse-link-valuations/ThreeAdicCertificate.lean
lean +leanprover/lean4:v4.19.0 conjectures/morse-link-valuations/ThreeAdicTransient.lean
~~~

[Residue tree data](three-adic-lifts.json) · [Original finite scan and 5-adic result](README.md)
