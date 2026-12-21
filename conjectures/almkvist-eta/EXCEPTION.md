# Why five is exceptional for η

**Proof draft for independent review.** Write $v=v_5$ with $v(5)=1$.
We use the sign convention $\eta(1)=5$ and the summand in
[Blanco Gómez’s paper](https://doi.org/10.5281/zenodo.23935071).
That paper observes irregular numerical behavior at five. The
[nine-point calculation](FIVE.md) excludes integral coefficients.
Here we allow arbitrary coefficients and arbitrarily small positive
radius of convergence.

**Claim.** Fix any positive integer $m$. No power series over $\mathbb C_5$
at zero of positive radius agrees with $\eta(m5^r)$ at $z=5^r$ for
infinitely many positive integers $r$.
In particular, a finite collection of analytic germs cannot interpolate
the tower, even with an arbitrary choice of germ at each level.
This excludes the two-series formula at five with any finite-order
character, including a character vanishing at five.

The [original conjecture](https://aixiv.online/abs/2611.01460) allows
finitely many exceptions. In conjunction with the [positive draft](README.md)
the claim would settle the prime range for this sequence among $p\ge5$.

**Idea.** Remove a nonzero analytic factor and study the remaining
normalized sum. Its values force a unique asymptotic series. Poles at
$5^t/6$ leave a detectable contribution in degrees $4\\cdot5^t-1$,
forcing that series to have radius zero.

## 1. Separating a finite hypergeometric mean

Write $(a)_j=\prod_{i=0}^{j-1}(a+i)$. For an ordinary positive integer
$u$ put $a=-5u$, $L=3u$, $z=k-5u/2$ and

$$
w_k=\frac{a+2k}{a}\frac{(a)_k^3(-u)_k}{k!^3(1+a+u)_k},
\quad 0\le k\le u,\qquad
T_u[f]=\frac{\sum_k w_k f(k)}{\sum_k w_k}.
$$

The finite [Rogers–Dougall formula](https://dlmf.nist.gov/16.4#E9)
with $d=-n$ gives

$$
\sum_{k=0}^n\frac{a+2k}{a}
\frac{(a)_k(b)_k(c)_k(-n)_k}
{k!(1+a-b)_k(1+a-c)_k(1+a+n)_k}
=\frac{(1+a)_n(1+a-b-c)_n}{(1+a-b)_n(1+a-c)_n}.
$$

This is a rational identity after termination, so we specialize
after cancellation. With $b=c=a,n=u$ it gives
$\sum w_k=(1+a)_u(1-a)_u/u!^2\ne0$. For

$$
P_j(k)=(-k)_j(a+k)_j=\prod_{i=0}^{j-1}((5u/2-i)^2-z^2)
$$

we obtain, for $0\le j\le u$,

$$
T_u[P_j]=\frac{(-5u)_j^2(-u)_j}{(-6u)_j}. \tag{1}
$$

Indeed insert $P_j$, shift $k$ down by $j$ and use the same formula
with parameters $a+2j,a+j,a+j,u-j$. The prefactor before the shifted
sum is $(-1)^j(1+a)_{2j}(a)_j^2(-u)_j/((j!)^2(1+a+u)_j)$.
Dividing by the original sum gives (1).

Put $P(X)=\prod_{b=1}^4(X+b-5/2)$ and $w_l'=l-(L-1)/2$. Define

$$
H(u,X)=\prod_{l=0}^{L-1}
\frac{P(X+5w_l')}{P(5w_l')},\qquad
C(u)=\frac{\prod_{l=0}^{L-1}P(5w_l')}{\prod_{1\le i<15u,\ 5\nmid i}i}.
$$

The numerator of $H$ is even in $X$ by reflection. We have the exact
factorization

$$
\eta(5u)=(-1)^u\frac{(6u)!}{u!^3(3u)!}\ C(u)\ T_u[H(u,5z)]. \tag{2}
$$

To see this, start with

$$
\eta(5u)=\frac53\sum_{k=0}^u
(1-2k/(5u))(-1)^k\binom{5u}k^3\binom{20u-5k-1}{15u-1}.
$$

Separate multiples of five in the final binomial. They give
$\binom{4u-k-1}{3u-1}=\binom{4u-1}{3u-1}(-u)_k/(1-4u)_k$.
The remaining unit ratio is $C(u)H(u,5z)$ by grouping the integers
$5l+b$. Now simplify $\frac53\binom{4u-1}{3u-1}\sum w_k$.

Along $u=m5^s$ with $s=r-1$ the prefactor in (2) is the value of a nonvanishing
analytic germ in $u$. For the factorial ratio $B(u)$, write
$B(5u)=B(u)J(u)$ with $J=U(6u)/(U(u)^3 U(3u))$ and
$U(n)=\prod_{1\le i\le5n,5\nmid i}i/24^n$. By the
[unit block expansion](../cooper-s7/README.md#3-polynomial-reduction-and-convergence)
$J$ is analytic on the unit disc, a unit there and $J(0)=1$.
Thus $B(m5^s)=B_\infty/\prod_{h\ge0}J(5^h u)$ with
$B_\infty=B(m)\prod_{h\ge0}J(m5^h)\ne0$.
The sign is constant, equal to $(-1)^m$. Analyticity and invertibility of $C$
follow in Section 2. It therefore suffices to exclude an analytic
germ for the last mean in (2), since the original input is $5u/m$.

## 2. Extending the polynomial coefficients

All series in $u$ in this section belong to the restricted power
series ring over $\mathbb Q_5$ (coefficients tend to zero). Write
$v_G$ for the infimum of coefficient valuations. We construct
$H(u,X)=\sum_{h\ge0} b_h(u) X^{2h}$ coefficientwise and show

$$
v_G(b_h)\ge-h/2,\qquad b_h(u)\in\mathbb Z_5\quad(u\in\mathbb Z_5).
\tag{3}
$$

Factor out $P(X)^L$ from the numerator product and take the logarithm
of the correction. It is

$$
R(u,X)=\sum_{n\ge1}\frac{(-1)^{n-1}5^n}{n}
\left(\sum_{l=0}^{L-1}(w_l')^n\right)
\sum_{b=1}^4(X+b-5/2)^{-n}.
$$

The power sum is a polynomial in $L$ with zero constant term and
coefficient valuation at least $-\lfloor\log_5(n+1)\rfloor$.
Expand the centered power and sum falling factorials, which divides
a term of order $i$ by $i+1$. Each inverse power in $X$ has integral
coefficients. Thus the $n$th term has valuation at least
$n-v(n)-\lfloor\log_5(n+1)\rfloor\ge n/2$ uniformly in $X$
coefficients, and is divisible by $L$ with the same bound after
division. In particular $R$ has valuation at least one and its
exponential converges in the bounded coefficient norm.

Consequently $C=(P(0)/24)^L\exp R(u,0)/U(L)$ is an analytic unit
since $P(0)/24\equiv1\pmod5$. Also

$$
H(u,X)=\left(1-\frac{40}9 X^2+\frac{16}9 X^4\right)^L
\exp(R(u,X)-R(u,0)). \tag{4}
$$

In the coefficient of $X^{2h}$ only binomial coefficients
$\binom Lj$ with $j\le h$ occur. Their Gauss valuations are at least
$-v(j!)\ge-h/4$, which even improves (3). They are integral at every
5-adic integer by density. This proves (3).

Write $d_i=(5u/2-i)^2$. For the complete homogeneous symmetric
polynomial $h_l$ (sum of all degree-$l$ monomials, $h_0=1$) set

$$
c_j(u)=(-1)^j\sum_{l\ge0}5^{2(j+l)}
 b_{j+l}(u) h_l(d_0,\ldots,d_j).
$$

This is Newton expansion in $z^2$ with basis $P_j$, as follows by
successively multiplying by $z^2$ and using
$z^2 P_j=d_j P_j-P_{j+1}$. At ordinary positive $u$ the expansion
terminates, and $P_j$ vanishes on the support for $j>u$. We have
$v_G(c_j)\ge3j/2$ and $v(c_j(u))\ge2j$ at integral arguments.
Thus the mean in (2) is

$$
F(u)=\sum_{j=0}^u f_j(u),\qquad
f_j(u)=c_j(u)\frac{(-5u)_j^2(-u)_j}{(-6u)_j}. \tag{5}
$$

Only the finite sum is used for evaluating $F$. No convergence
near a dense set of poles is assumed.

## 3. Isolating simple fractions

For $1\le i<j$ put $a_i=i/6$ and let $r_{ij}$ be the coefficient
of $(u-a_i)^{-1}$ in $f_j$ (zero for a removable pole).
At zero the numerator already cancels the denominator. Since a
rising factorial of length $j$ at any integral argument is divisible
by $j!$, (5) gives

$$
v(r_{ij})\ge2j+3v(j!)-v(i!)-v((j-1-i)!)\ge2j+2v(j!). \tag{6}
$$

Here the omitted factor in the denominator derivative is a unit.
Subtract all these simple fractions from $f_j$ to obtain $g_j$.
It is a restricted power series with $v_G(g_j)\ge3j/2$. Indeed
after clearing the denominator the numerator has this bound and
vanishes at every root. Division by each monic linear factor with
integral root preserves the bound by translation. Define
$g=\sum_j g_j$ and $r_i=\sum_{j>i}r_{ij}$, both convergent.

We need exact valuations for one index in each scale.

**Lemma.** If $Q=5^t$, $t\ge1$, then

$$
v(r_Q)=2Q+5+4t+2v(Q!). \tag{7}
$$

**Proof.** At $u=Q/6$ we have $L=Q/2$, so the exponential correction
in (4) is one modulo $5^{t+1}$ coefficientwise. We show

$$
v(b_{Q+1})=t,\qquad
v(b_{Q+s})\ge t-\lfloor\log_5 s\rfloor\quad(s\ge1)
$$

at that argument. In the binomial expansion of (4), a term using $e$
quadratic factors and $l-e$ quartic factors has $2l=Q+s+e$ and
valuation at least $e+\max(0,t-v(l))$ by
$\binom Ll=(L/l)\binom{L-1}{l-1}$. Since
$\min(t,v(l))\le v(s+e)$, this suffices by
$\lfloor\log_5(s+e)\rfloor\le\lfloor\log_5 s\rfloor+e$.
For $s=1,e>0$ the latter inequality is strict. For $s=1,e=0$,
$l=(Q+1)/2$ is a unit and $\binom{L-1}{l-1}$ is a unit as well.
Indeed $v(L)=t$ and $v(i)<t$ for $1\le i\le l-1<Q$.
Thus each factor $(L-i)/i$ in the product for $\binom{L-1}{l-1}$
has valuation zero.
This proves the two assertions.

With $J=Q+1$ the Newton expansion therefore gives
$v(c_J)=2J+t$, since the terms with $l>0$ gain at least
$2l-\lfloor\log_5(1+l)\rfloor>0$. For every $d>0$ we similarly get
$v(c_{J+d})\ge2J+t+2d-\lfloor\log_5(1+d)\rfloor$.
In passing from $r_{Q,J}$ to $r_{Q,J+d}$ the added denominator
factors have valuation $v(d!)$ and the three numerator products
contribute at least $3v(d!)$. Thus the first term uniquely minimizes
the valuation.

For $j=J$ each of $(-5Q/6)_j$ and $(-Q/6)_j$ has valuation
$v(Q!)+t+1$. The inner indices $1,\ldots,Q-1$ give $v((Q-1)!)$,
and the two endpoints have valuations $t,t+1$ in some order.
The denominator with its vanishing factor removed has valuation
$v(Q!)$. Combining these values gives (7).

## 4. An asymptotic series of radius zero

For each fixed $n\ge0$ define

$$
A_n=[u^n]g(u)-\sum_{i\ge1}r_i a_i^{-n-1}.
$$

The sums converge by (6) since $v(a_i)\le\log_5 i$. For every fixed
$N\ge0$ we have, along $u=m5^s$ as $s\to\infty$,

$$
v\left(F(u)-\sum_{n=0}^N A_n u^n\right)\ge (N+1)s-O_{N,m}(1).
\tag{8}
$$

In the finite sum (5) we have $1\le i<j\le u$. Subtracting the
first $N+1$ formal Taylor terms from $r_{ij}/(u-a_i)$ leaves exactly

$$
\frac{r_{ij}u^{N+1}}{a_i^{N+1}(u-a_i)}.
$$

This finite identity needs no geometric convergence. If $i<5^s$ then
$v(u-a_i)=v(i)$. Otherwise $5^s\le i<j$ and $0<6u-i\le6m5^s$,
so $v(u-a_i)\le\log_5 j+\log_5(6m)$. By (6) the remainder has
valuation at least $(N+1)s+2j-(N+2)\log_5 j-\log_5(6m)$.
The analytic remainders of $g_j$ have
valuation at least $(N+1)s+3j/2$. Finally, the coefficients contributed
by $j>u$ to the truncated series have valuation at least
$\min(3j/2,2j-(N+1)\log_5 j)$, which for $j>5^s$ eventually exceeds
$(N+1)s$. This proves (8) without evaluating the infinite simple
fraction expansion at any of its possible poles.

Take $n=4Q-1$ for $Q=5^t$, $t\ge2$. The term $i=Q$ in $A_n$
has valuation

$$
B_t-4Qt,\qquad B_t=2Q+5+4t+2v(Q!)=5Q/2+9/2+4t .
$$

It is the unique term of least valuation. In fact $B_t<4Q$ for
$t\ge2$. If $v(i)<t$ the valuation is at least $-4Q(t-1)$.
If $v(i)=t$ and $i\ne Q$ then $i\ge2Q$, giving at least $4Q-4Qt$.
If $v(i)=t+h$ with $h\ge1$, the lower bound is
$2Q\cdot5^h-4Q(t+h)$ and $2\cdot5^h-4h\ge6$.
The analytic part has nonnegative valuation. Hence

$$
v(A_{4Q-1})=B_t-4Qt,\qquad
\liminf_{n\to\infty}v(A_n)/n=-\infty.
$$

The asymptotic series has radius zero. If an analytic germ agreed
with $F$ along any infinite subsequence, (8) would determine its
Taylor coefficients successively by subtracting the lower terms,
dividing by $u^n$ and taking the limit. They would be the $A_n$,
an impossibility. Equation (2) transfers this conclusion to $\eta$.

## Replay and review

Run `python3 -B conjectures/almkvist-eta/check_exception.py` from the
repository root. The [checker](check_exception.py) tests 350 shifted
moments and 25 transforms against the binomial sum. It also samples
the leading coefficient calculation for $Q=1,5,25,125$ by taking
an ordinary length congruent to $Q/2$ modulo $5^{t+2}$.
At each sample the checker combines the scaled Newton coefficient
from that integral length with the exact factorial factors at $Q/6$.
This tests the predicted leading valuation on finite surrogates.
These are finite consistency checks. The proof depends on the
uniform estimates (3), (6), (7) and the truncation in (8).
