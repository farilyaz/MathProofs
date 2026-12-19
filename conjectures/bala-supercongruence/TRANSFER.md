# A central binomial comparison for two-parameter sums

**Proof draft for review.** For arbitrary integers $a,b$, put $s=a+b$,
$t=ab$ and define

$$
U(n)=\sum_{k=0}^n\binom{-an}{k}\binom{-bn}{k},\qquad
P(n)=\binom{(a+1)n}{n}\binom{(b+1)n}{n},\qquad C(n)=\binom{2n}{n}.
$$

Use generalized binomial coefficients, including for negative upper indices.
For a prime $p\ge5$, let $N=p^r$, $M=N/p$, $r\ge1$, and set
$\delta=1$ for $p=5$ and $\delta=0$ otherwise.

**Transfer theorem.** Modulo $p^{5r-\delta}$,

$$
\boxed{2C(M)(U(N)-U(M))\equiv
t(C(M)-C(N))\big((2-s)P(M)+sU(M)\big).}
$$

This gives a prediction at the next level from two endpoint products
and the preceding sum. In particular for [Bala's sequence](README.md)
take $(a,b)=(1,3)$. Since $C(M)$ is a unit, the formula reads

$$
U(N)-U(M)\equiv 3(1-C(N)/C(M))(2U(M)-P(M)).
$$

The proof compares every pair with $(-1,-1)$, where Vandermonde
evaluates the entire sum. The gain over the modulus in Conjecture 1
grows with $r$. Section 6 recovers the conjecture and the next digit.

## 1. A moment estimate

Write $v=v_p$, $m=r-1$, $\lambda=2-\delta$, $K=2m+\lambda=2r-\delta$.
Define

$$
F_j=\prod_{i=1}^j(1+aM/i)(1+bM/i),\quad
T=\sum_{j=1}^M (M/j)F_{j-1},\quad X_n=\sum_{j=1}^M j^n F_{j-1}.
$$

All factors are integral at $p$. We have $F_M=P(M)$, $sT=P(M)-U(M)$
by telescoping, and with $S=X_0$,

$$
(1+sM)S=M(F_M-tT).
$$

In particular $v(S)\ge m$ (when $m=0$ this is automatic).
For $n\ge0$ write $l_n=\lfloor\log_p(n+1)\rfloor$. Let $R_n(x)$
be the polynomial summing $j^n$ from $j=1$ to $x$, and $\beta_n$ its
linear coefficient. All coefficients have valuation at least $-l_n$:
expand in falling factorials and sum each order $i$ using denominator
$i+1$. Then

$$
v(X_n)\ge m-l_n,\qquad v(X_n-\beta_n S)\ge2m-2l_n. \tag{1}
$$

Indeed $X_n=F_M R_n(M)-\sum_{j=1}^M(F_j-F_{j-1})R_n(j)$.
Since $v(F_j-F_{j-1})\ge m-v(j)$, this proves the first estimate.
For the second, subtract the corresponding expression for $\beta_n S$.
Each remaining monomial $u x^k$ has $2\le k\le n+1$ and contributes

$$
u(M^k F_M-sM X_{k-1}-tM^2 X_{k-2}),
$$

giving the claim by the first estimate. In particular any convergent
power series with coefficients of valuation at least $h+l_n$ in degree
$n$ has weighted sum of valuation at least $m+h$, provided the excess
tends to infinity. We will also use the second estimate with $2l_n$.

## 2. Block expansions

Write $H_i(j)=\sum_{1\le k<pj,\ p\nmid k}k^{-i}$, $L_i=H_i(1)$.
The [block argument in Section 2](README.md#2-unit-harmonic-sums-with-uniform-precision)
gives series in $j$, odd for even $i$ and even for odd $i$, with zero
constant. The degree $n\ge1$ coefficient has valuation at least
$n-1-\lfloor\log_p n\rfloor$, since it comes from terms with $h\ge n-1$
in the expansion there. In particular it has valuation at least
$\lceil n/2\rceil$ for $i=1,2$ (use $p\mid L_2$ for $n=1$).
Write

$$
H_2(j)=pcj+jR(j),\qquad H_1(j)=-p^2cj^2/2+j^2 W(j).
$$

Both $R,W$ begin in degree two. In degree $n\ge2$ the coefficients
of $R/p$ and $W/p^2$ have valuation at least $\lambda+2l_n$.
Here are the details.

- At degree two this is (4) of the original proof since $p\mid L_4$
  for $p\ge7$. Odd degrees vanish.
- For even $n\ge4$ the bound before refinement is
  $n-1-\lfloor\log_p(n+2)\rfloor$. At $n=4,p=5$ the needed bound
  is three, supplied by (4), and at $n=4,p\ge7$ the crude bound suffices.
  For $n\ge6$ use $n-1\ge2+3\lfloor\log_5(n+2)\rfloor$,
  checked at six and at each subsequent jump $n=5^k-2$.

Also $H_3(j)\in p^\lambda j^2\mathbb Z_p$ and
$H_4(j)\in p^{\lambda-1}j\mathbb Z_p$ by the same bounds, using
$L_4$ in the leading terms.

For an integer $z$ the product over $p\nmid i$, $1\le i<N$ of
$1+zN/i$ is congruent to

$$
1-(z+z^2)cN^3/2 \pmod {p^{3r+K}}. \tag{2}
$$

Indeed use the linear and quadratic terms with $j=M$ above.
The square term $N^2H_1(M)^2$ has valuation at least $6r$.
The cubic and quartic terms have valuation at least $3r+\lambda+2m$
and $4r+\lambda-1+m$ by Newton's identities and the bounds just given.
Higher degrees have valuation at least $5r$. Taking $z=1$ yields
$1-C(N)/C(M)\equiv cN^3$ at this precision by separating multiples of $p$.

## 3. Multiples of p in the sum

The term of index $k>0$ is $tN^2/k^2$ times the product of
$(1+aN/i)(1+bN/i)$ over $i<k$. If $t=0$ the theorem is immediate.
Otherwise divide the difference of sums by $tN^3$ and work modulo $p^K$.
The contribution of $k=pj$ after subtracting its predecessor is
$F_{j-1}(V(j)-1)/(Np^2j^2)$ where $V(j)$ is the same product
over units $i<pj$ only.

Writing $w=(a^2+b^2)/2$, the quotient without $F_{j-1}$ equals

$$
\frac{sH_1(j)}{p^2j^2}
+\frac{N}{p^2j^2}\left(\frac{s^2}2 H_1(j)^2-w H_2(j)\right)
\pmod {p^K}.
$$

The cubic term after division has valuation at least $2r-2+\lambda$.
The quartic has valuation at least $3r-2+\lambda-1-v(j)\ge K$.
Higher terms give at least $4r-2-2v(j)\ge2r$.
These follow from the power sums $(a^i+b^i)H_i(j)$ in Newton's identities.

After summing, the result is

$$
-c(sS/2+wT)+s\sum_{j=1}^M F_{j-1} W(j)/p^2. \tag{3}
$$

Indeed the discarded $H_2$ tail is $-wM R(j)/(pj)$ and has weighted
valuation at least $2m+\lambda$ by (1). The square term is $N p^2 j^2$
times an integral series whose degree $n$ coefficients before the $N p^2$
factor have valuation at least $l_n$: expand
$j^2(-c/2+W/p^2)^2$ and use $l_{i+2}\le2l_i+1$
(the extra unit of precision comes from $\lambda\ge1$ for a nonconstant
factor). For two nonconstant factors use
$i+k+3\le 3(i+1)(k+1)$ and the same bounds. Thus (1) suffices here too.

## 4. Units in the sum

For $k=pq+u$, $1\le u<p$, $q=j-1$, extract $F_q$ and expand the
remaining unit product. After normalization the constant term sums to

$$
\begin{aligned}
\frac1N\sum_{q=0}^{M-1}F_q(H_2(q+1)-H_2(q))
&=\frac{F_M H_2(M)}N-
\sum_{j=1}^M F_{j-1}(sM/j+tM^2/j^2)\frac{H_2(j)}N\\
&\equiv c(F_M-sS-tT)-s\sum_{j=1}^M F_{j-1}R(j)/p.
\end{aligned}
$$

As before $M R(j)/(pj)$ drops out by (1), and $R(M)/p$ has valuation
at least $K$. The linear term adds $s\sum_{j=1}^M F_{j-1}D(j-1)$ with

$$
D(q)=\sum_{u=1}^{p-1}\frac{H_1(q)+\sum_{i=1}^{u-1}(pq+i)^{-1}}{(pq+u)^2}.
$$

In every positive degree $n$ its coefficient has valuation at least
$\lambda+2l_n$. For the within-block part the bound is $n$, sufficient
for $n\ge2$ (check $2,3,4$ and the subsequent jumps of $l_n$).
In degree one the coefficient is $-p(H(2,2)+2H(1,3))$, divisible
by $p^2$ for $p\ge7$ by reversal as in the original proof.
The other part is $H_1(q)$ times the block sum of inverse squares,
whose degree $i$ coefficient has valuation at least $\max(1,i)$.
Thus in degree $n$ the product has valuation at least
$\lceil n/2\rceil$ and at least two; for the only marginal cases
$n=4,5$ at $p=5$ use the bound three from the degree-four term of
$H_1$ and from the degree-two term times the block tail.
For $n\ge6$ use $\lceil n/2\rceil\ge\lambda+2l_n$ except at $n=6,p=7$,
where the degree-six term of $H_1$ has valuation at least five and
the other terms also give at least four.

The quadratic term adds $N$ times a weighted series in $q$.
Its unweighted function is the sum over $u$ of

$$
\frac{s^2 A_1^2/2-w A_2}{(pq+u)^2},
\qquad A_i=H_i(q)+\sum_{v=1}^{u-1}(pq+v)^{-i}.
$$

Each positive degree $n$ has valuation at least $\lceil n/2\rceil$,
hence at least $\lambda-1+l_n$. At degree zero the sum is
$s^2H(1,1,2)+tH(2,2)$, divisible by $p$ for $p\ge7$
by [Section 5](README.md#5-matching-the-slopes).
Translation from $q$ to $j-1$ preserves these lower bounds because
they are nondecreasing with degree. Thus (1) gives total valuation
at least $r+m+\lambda-1=K$. Terms of degree three and higher in $N$
already have valuation at least $2r$ after normalization.

## 5. Eliminate the common function

Adding (3) to the units gives

$$
\frac{U(N)-U(M)}{tN^3}
\equiv c(F_M-s^2 T/2)+s\sum_{j=1}^M F_{j-1}g(j)\pmod {p^K},
$$

where $g(j)=W(j)/p^2-R(j)/p+D(j-1)-3c/2$ is **independent of both
parameters**. Its positive-degree coefficients $g_n$ have valuation
at least $\lambda+2l_n$, with excess tending to infinity. By (1),

$$
\sum F_{j-1}g(j)\equiv S\Gamma,\qquad
\Gamma=\sum_{n\ge0}\beta_n g_n\pmod {p^K}.
$$

Use the same formula with $a=b=-1$. Then $U(M)=C(M)$ by Vandermonde,
$F_M=0$, $T=C(M)/2$, and $S=-MT/(1-2M)$ has valuation exactly $m$:
$C(M)/2=\prod_{i<M}(1+M/i)$ is a unit. By (2) the left side equals
$-c C(M)$ modulo $p^K$, exactly the first term on the right.
Consequently $v(\Gamma)\ge K-m$. Since $v(S)\ge m$ for **every** pair,
the common term always vanishes. Substitute $sT=P(M)-U(M)$ and (2)
to obtain the theorem. This argument never divides by $s$.

## 6. Consequences for Bala's sequence

For $p\ge7,r\ge2$ or $p=5,r\ge3$, we have $K\ge4$.
The endpoint estimates in [the next-digit note](NEXT_DIGIT.md#1-moments-and-endpoint)
give $P(M)\equiv8-56p^3c\bmod p^4$.
For clarity, the needed $U(M)\equiv4\bmod p^4$ follows without
assuming Bala's conjecture. The comparison at $r=1$ has $2U(1)-P(1)=0$
and precision at least four. At each later level $P(M)\equiv8\bmod p$
and $1-C(N)/C(M)$ is divisible by $p^3$, so induction suffices.
It follows that

$$
U(N)-U(M)\equiv168p^{3r+3}c^2\pmod {p^{3r+4}}.
$$

The sole remaining pair $(5,2)$ is evaluated directly in the original
note. This recovers the next digit without the weight-five reductions.
More generally the transfer theorem gives a growing number of digits:
for example at $p=7,r=10$ the comparison works modulo $7^{50}$,
whereas Conjecture 1 asks for divisibility by $7^{33}$.

## 7. Stabilization at fixed primes

For every fixed pair and prime the differences normalized by $p^{3r}$
converge in $\mathbb Z_p$. In fact put $D_r=(U(N)-U(M))/N^3$. Then

$$
D_{r+1}\equiv D_r\pmod{p^{2r-\delta}}.
$$

To see this, (2) gives
$2D_r\equiv tc((2-s)P(M)+sU(M))\bmod p^K$.
The transfer theorem gives $U(N)\equiv U(M)\bmod p^{3r}$, and (2)
applied to both unit products gives $P(N)\equiv P(M)\bmod p^{3r}$.
Apply the same expression at level $r+1$ and subtract. Thus to recover
the first $k$ base-$p$ digits of the limiting normalized difference
it suffices to compute any level with $2r-\delta\ge k$.

## Replay

Run the [exact checker](check_family.py) from the repository root.

~~~sh
python3 -B conjectures/bala-supercongruence/check_family.py
~~~

It uses generalized binomial coefficients directly for nine parameter
pairs, primes from 5 through 31 and all $p^r\le500$ in that range.
It checks the stated modulus and counts how often the next one fails.

A second, overlapping sweep checks all 81 ordered pairs in $[-4,4]^2$
at each of $5,25,125,7,49,121$. These tests check the formula directly,
independently of the series expansion. Neither sweep is a formal proof.
