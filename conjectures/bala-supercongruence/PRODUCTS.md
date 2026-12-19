# A sharp factor threshold for Bala's product supercongruence

**Proof draft.** The unrestricted [third conjecture in OEIS A397436](https://oeis.org/A397436)
has a [published one-factor counterexample](https://www.trureturing.org/research/oeis-a397436-general-supercongruence/).
Here we show that one factor is the only product length at which a
counterexample is possible. The cutoff need not coincide with the end
of a binomial row. Section 5 gives a higher-precision comparison at
arbitrary cutoffs for two factors.

## 1. Statement

For integers $u_1,\ldots,u_d$, positive integer $h$, and $n\ge1$ let

$$
B(n)=\sum_{k=0}^{hn}\prod_{\nu=1}^d\binom{u_\nu n}{k}
$$

with $\binom{x}{k}=x(x-1)\cdots(x-k+1)/k!$ and $\binom{x}{0}=1$.
For a fixed positive length $d$, the assertion

$$
B(p^r)\equiv B(p^{r-1})\pmod {p^{3r}}
\quad\text{for all choices of the integers, all primes }p\ge5,\ r\ge1
$$

holds **if and only if $d\ge2$**. Indeed for $d=1$, $u_1=h=1$,
$p=5$, $r=1$ the difference is $32-2=30$, as previously recorded.
This is a threshold for a universal assertion. Some individual one-factor
choices can satisfy the congruence.

The entry uses the same letter for the length and exponent. With that
literal reading, every level $r\ge2$ works. Allowing them to vary
independently also proves the result for each fixed product with at
least two factors at every level. Replacing $u_\nu,h$ with
$n u_\nu,nh$ gives the same congruence at $np^r,np^{r-1}$.
In particular $(-1,-3)$ and $h=1$ recover
[Conjecture 2, proved previously](https://github.com/A-guy-with-AI/A397436-supercongruence-proof).

Related work includes [Straub, Theorem 3.2](https://arminstraub.com/downloads/pub/multivariateapery.pdf)
on multivariate Apéry sums. The finite-support case with a positive
upper entry and a cutoff past the end of its row overlaps that theory
when the index range agrees. Here the prescribed upper limit applies
even if all upper entries are negative. We give a direct proof.

## 2. Two elementary unit sums

Write $v=v_p$, $N=p^r$, $M=N/p$, $m=r-1$. For $j\ge1$ set

$$
H_i(j)=\sum_{\substack{1\le k<pj\\p\nmid k}}k^{-i},
\qquad e=1+v(j).
$$

Then $v(H_2(j))\ge e$ and $v(H_1(j))\ge 2e$.
Indeed the interval gives complete sets of units modulo $p^e$.
Multiplication by two permutes those units and scales their sum
of inverse squares by $1/4$, so that sum vanishes modulo $p^e$.
Reflection $k\mapsto pj-k$ then gives
$2H_1(j)\equiv-pjH_2(j)\bmod p^{2e}$ by expanding the reciprocal.

## 3. Multiples of p

For a single integer $u$ the exact identity

$$
\binom{uN}{pj}=\binom{uM}{j}
\prod_{\substack{1\le i<pj\\p\nmid i}}(1-uN/i)
$$

follows by separating the multiples of $p$ in the falling product.
The signs agree since $p$ is odd. This is a product identity, so
zero binomial coefficients cause no division problem.

The unit product differs from one by a quantity of valuation at least
$\min(r+2e,2r+e,3r)$: the first two coefficients use $H_1(j)$
and $(H_1(j)^2-H_2(j))/2$, and the rest are integral.
The product over all $u_\nu$ has the same bound.
Also $v(\binom{uM}j)\ge\max(0,r-e)$ by
$j\binom{uM}j=uM\binom{uM-1}{j-1}$.
For $d\ge2$ the full difference at index $pj$ therefore has
valuation at least

$$
\min(r+2e,2r+e,3r)+2\max(0,r-e)=3r.
$$

The index zero cancels exactly.

## 4. The remaining indices

When $p\nmid k$, each binomial has valuation at least $r$ by the same
identity. Three or more factors suffice immediately. For $d=2$ put

$$
F_q=\binom{q-u_1 M}q\binom{q-u_2 M}q.
$$

Writing $k=pq+i$ with $1\le i<p$ and expanding the two falling products
gives, modulo $p^{3r}$,

$$
\binom{u_1 N}k\binom{u_2 N}k\equiv
u_1u_2 N^2 k^{-2} F_q.
$$

Indeed the two signs cancel, the factors at multiples of $p$ give
$F_q$, and all other factors are one modulo $p^r$.
This leaves the weighted block sum with $L=hM$:

$$
\sum_{q=0}^{L-1}F_q(H_2(q+1)-H_2(q))
=F_L H_2(L)-\sum_{j=1}^L(F_j-F_{j-1})H_2(j).
$$

The endpoint vanishes modulo $p^r$ since $M\mid L$. For $v(j)<m$,
the recurrence $F_j=F_{j-1}(1-u_1 M/j)(1-u_2 M/j)$ shows
$v(F_j-F_{j-1})\ge m-v(j)$. For $v(j)\ge m$ integrality suffices.
Every product on the right vanishes modulo $p^r$ by Section 2.
Restoring $N^2$ proves the assertion for every cutoff.

## 5. Arbitrary-cutoff comparison for two factors

Write $a=-u_1,b=-u_2,s=a+b,t=ab$, $C(n)=\binom{2n}n$ and

$$
P_h(n)=\binom{(a+h)n}{hn}\binom{(b+h)n}{hn}.
$$

With $\delta=1$ at five and zero otherwise, the following holds modulo
$p^{5r-\delta}$:

$$
\boxed{2C(M)(B(N)-B(M))\equiv
t(C(M)-C(N))((2h-s)P_h(M)+sB(M)).}
$$

Here are the changes to the [comparison proof](TRANSFER.md) for $h=1$.
The case $t=0$ is immediate. Keep $N,M,m,K,\lambda$ as there, but end
the moments at $L=hM$. Then $F_L=P_h(M)$, $sT=F_L-B(M)$, and
$(1+sM)S=LF_L-tMT$.
Although $M/j$ can now have negative valuation, $F_j$ is integral and

$$
t(M/j)^2 F_{j-1}=\binom{-aM}j\binom{-bM}j
$$

is integral as well. Thus $t(M/j) F_{j-1}$ is integral for $v(j)>m$,
and directly for $v(j)\le m$. The moment bounds (1) still hold:
replace $M$ by $L$ only in the endpoint polynomial evaluations,
use $v(L)\ge m$, and use the bound for $F_j-F_{j-1}$ in Section 4.

For the multiples keep the outer factor $t$ throughout, normalizing
by $N^3$ alone. If $v(j)>m$, the cubic estimate in the comparison
proof is unchanged because $H_3(j)$ contains $j^2$. For the quartic,
the old lower bound $3r-2+\lambda-1-v(j)$ gains at least $v(j)-m$
from $t F_{j-1}$, hence reaches $K$. Terms of degree at least five
gain at least $2(v(j)-m)$ from the same factor. This handles all
indices past the previous valuation range. The retained terms and
weighted remainder estimates use exactly the same moment bounds.

For the units, the endpoint $F_L H_2(L)/N$ contributes $chF_L$
since $L/M=h$. All other terms are unchanged apart from the summation
limits. Consequently the normalized difference modulo $p^K$ is

$$
tc(hF_L-s^2T/2)+tsS\Gamma .
$$

The constant $\Gamma$ depends only on $p$. Its valuation bound from
the $h=1,a=b=-1$ comparison still applies, so the last term vanishes.
Substituting $sT=F_L-B(M)$ gives the displayed formula by (2) of
the comparison proof.

## Replay

~~~sh
python3 -B conjectures/bala-supercongruence/check_products.py
~~~

The [integer checker](check_products.py) evaluates both sums directly.
It includes the one-factor failure, both signs and zero, lengths two
through five, and cutoffs through $p^2+1$. These are regression tests.
Sections 2–4 prove the threshold without computational assumptions.
