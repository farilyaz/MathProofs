# Analytic interpolation for Cooper’s s₇

**Proof draft for independent review.** This addresses the $s_7$ case of
[Blanco Gómez’s conjecture on fifteen sporadic sequences](https://aixiv.online/abs/2611.01460).
The [source paper](https://doi.org/10.5281/zenodo.23935071) identifies a pole
at $k=(y-1)/2$ in the digit decomposition. We use its Frobenius moment
method with an extra boundary value. A second apparent singularity, at
$y=-1$, then cancels to order two.

## Claim

For every prime $p\ge5$ and integer $m\ge1$, there is a series
$\Phi_m\in\mathbb Z_p[[z]]$ satisfying, for all $r\ge0$,

$$
\Phi_m(p^r)=s_7(mp^r),\qquad
s_7(n)=\sum_{k=0}^n\binom nk^2\binom{n+k}k\binom{2k}n .
$$

On a closed disc of radius $R>1$ depending only on $p$, these series
have Gauss norm at most one. The same holds for two auxiliary sums below.
This concerns interpolation on the entire tower, beyond the known
supercongruences between adjacent levels.

## 1. Include the missing boundary value

Write $L=2k-y+1$. For positive integer $y$ use

$$
S(y,k)=\frac{(y+k)!(2k)!}{k!^3(y-k)!^2(2k-y+1)!}
=\frac1y\binom yk^2\binom{y+k}k\binom{2k}{y-1}
$$

on $\lfloor y/2\rfloor\le k\le y$ and zero elsewhere.
The original summand is $LS$, including at the extra point $L=0$ for odd $y$.
Let $X(y)$ be the column of sums against $S$ of $1,k/y,k^2/y$. Set

$$
V(y)=M(y)X(y),\qquad
M(y)=\begin{pmatrix}1-y&2y&0\\0&1-y&2\\y&-2y&1\end{pmatrix}.
$$

The three multipliers are $L,kL/y,(k-y)^2/y$. All three sums are
integers. For the second absorb $k/y$ into one binomial coefficient.
For the third the summand is
$\binom{y-1}k^2\binom{y+k}k\binom{2k}{y-1}$.
The first coordinate is $s_7(y)$.

## 2. Digit weights

Put $h=(p-1)/2$. Let $U(x)$ be the product of integers prime to $p$
from $1$ through $px$, divided by $((p-1)!)^x$. Extend backwards by
the same block recurrence, so $U(-1)=1$ for odd $p$.
Define

$$
C=\frac{U(y+k)U(2k)}{U(k)^3 U(y-k)^2 U(2k-y)} .
$$

Write $[x]_b=\prod_{1\le a\le b,\ p\nmid a}(px+a)$ and
$J_t=\prod_{a=1}^{t-1}(p(y-k)-a)^2$ (empty products are one). Put

$$
F_t=C\frac{[y+k]_t[2k]_{2t}J_t}{[k]_t^3[2k-y]_{2t+1}},
\qquad
W_t=F_t\begin{cases}
L & t=0,\\
p^2(k-y)^2 L & 0<t<h,\\
p(k-y)^2 & t=h,\\
p^2(k-y)^2(2k+1) & h<t<p.
\end{cases}
$$

Then $S(py,pk+t)=S(y,k)W_t$. Indeed the factorials at multiples of
$p$ supply $C$ after cancellation of the block constants. For $t>0$
the two descending products start at $p(y-k)$. The denominator gains
$pL$ at $2t+1\ge p$ and the numerator gains $p(2k+1)$ at $2t\ge p$.
When $2k-y=-1$, the denominator factorial at the fine level is
$(2t+1-p)!$ for $t\ge h$. The negative units in $[-1]_{2t+1}$
supply $(p-1)!$, canceled by the backward block. Equivalently,
if $A(x)$ is the unnormalized unit product, the identity

$$
\frac{(px+2t+1)!}{(x+1)!}
=p^{x+1} A(x)[x]_{2t+1}\quad(t\ge h)
$$

holds also at $x=-1$ with $A(-1)=1/(p-1)!$.
For $t<h$ both sides of the digit identity vanish at this boundary.
Every supported fine index projects to a supported coarse index.

## 3. Polynomial reduction and convergence

Set

$$
D=k^2(k-y/2)(k+(1-y)/2),\qquad
N=(k-y)^2(k+y+1)(k+1/2).
$$

Summation against $S$ kills $\mathcal D Q=D Q(y,k-1)-NQ(y,k)$
because $D(y,k+1)S(y,k+1)=N(y,k)S(y,k)$, with zero endpoint terms.
The leading term of $\mathcal D(k^j)$ is $-(j+1)k^{j+3}$.
Reduce successively to degree two in $k$, writing $f=P+\mathcal D Q$.
A polynomial of total degree $b$ retains degree at most $b$ in $P$,
since the degree-four terms cancel in each step. Both outputs lose at
most $v_p(\max(0,b-2)!)$ digits of precision by the successive divisions.

Apply reduction to

$$
f_0=\sum_t W_t,\qquad
f_i=p^{-1}\sum_t(pk+t)^iW_t\quad(i=1,2).
$$

Here are details ensuring convergence after all divisions. Expand each
$F_t$ into layers indexed by $j\ge0$ of degree at most $2j$ and
coefficient valuation at least $2j/3$. For the finite unit factors and
their reciprocals just count powers of $p$ in the linear terms. For
$U(x)$ expand its logarithm by summing $\log(1+pq/a)$ over
$1\le a<p$ and $0\le q<x$. Layer $j\ge1$ has degree at most $j+1$.
Summing falling factorials of degree $l$ divides by $l+1$, so a lower
bound for its valuation is

$$
j-v_p(j)-\lfloor\log_p(j+1)\rfloor+
v_p\left(\sum_{a=1}^{p-1}a^{-j}\right).
$$

This is at least $2j/3+1/4$. For $1\le j\le9$ the bound without
the final summand suffices except at $j=p=5$, where the inverse
power sum vanishes modulo 5. For $j\ge10$ use
$2\lfloor\log_5(j+1)\rfloor\le j/3-1/4$, checking the first value
in each logarithmic interval. In the exponential a product of $l$
logarithm layers gains $l/4$ beyond $2j/3$ at total index $j$,
covering $v_p(l!)\le l/4$.
This also gives the backward extension by
the polynomial summation identity. All substitutions are integral linear.

In $f_i$ the $t=0$ multiplier is $L$, $kL$ or $pk^2L$. At $t=h$
it contains $(k-y)^2$, and at other positive digits it has an extra
factor $p$. Counting any additional $pk$ factors in the layer index,
the degree is at most $2j+3$ with valuation at least $2j/3$.
For $j\ge1$ reduction costs at most $2j/4$ by
$v_p((2j+1)!)\le 2j/(p-1)$. Thus every positive layer vanishes
modulo $p$ after reduction and both outputs converge on a bidisc of
radius $p^{1/24}$. This justifies summation, evaluation and reduction
of the series.

Write $P_i=A_{i0}+A_{i1}k+A_{i2}k^2$. Modulo $p$ only the digits
$0,h$ matter. The constant layer of $F_h$ is $1/h^2$ by cancellation
of the factorials. Hence

$$
(P_0,P_1,P_2)\equiv (L, kL-2(k-y)^2,(k-y)^2)\pmod p.
$$

## 4. Two removable singularities

The digit identity gives $X(py)=B(y)X(y)$ where
$B=\operatorname{diag}(1,1/y,1/y)A\operatorname{diag}(1,y,y)$.
In the last two rows $f_i$ has no constant or pure linear $y$ term,
and $\mathcal D Q$ starts in total degree two. Thus $y^2$ divides
$A_{10},A_{20}$ and the division at zero is harmless.

In fact $B(0)=I$. At $y=0$, $\mathcal D Q$ is divisible by
$k^2(k+1/2)$. Thus value and derivative at $k=0$ and value at
$k=-1/2$ determine each reduced polynomial there. For $f_0(0,0)$
we get one. For $f_1,f_2$ the derivatives at zero are one and zero
respectively, from digit zero. At $k=-1/2$ only digit $h$ survives.
Here $C(0,k)=1$ since $U(k)U(-k)=1$ by reflection of the unit
blocks for positive integers $k$, then by continuity on $\mathbb Z_p$.
In particular

$$
W_h(0,k)=p^{-1}\left(\frac{pk}{pk+h}\right)^2,
\qquad W_h(0,-1/2)=p.
$$

The first equality follows by canceling the paired factors in $J_h$
against $[k]_h^2$. Consequently $f_i(0,-1/2)=(-1/2)^i$ for
$i=1,2$, giving $P_i(0,k)=k^i$ in those two rows.

It remains to show that $H(y)=M(py)B(y)M(y)^{-1}$ has no pole
where $\det M=(1+y)^2$ vanishes. Set $a=(y-1)/2$. Each $W_t(y,a)$
is divisible by $(1+y)^2$ since either $L=0$ or it contains
$(a-y)^2$. Also $D(y,a)=0$ and $N(y,a)$ contains the latter square.
It follows that **each $P_i(y,a)$ is divisible by $(1+y)^2$**.

To see why this suffices, express any reduced polynomial $P$ as

$$
P=\alpha L+\beta kL/y+\gamma(k-y)^2/y.
$$

Evaluation gives $\gamma=4yP(y,a)/(1+y)^2$. After subtraction of
the last term the remainder is divisible by $L$, which has unit leading
coefficient. Thus the coefficients are regular at $-1$ even when the
row is scaled by $1/y$. This proves removability there. More explicitly,
$M(py)B(y)\operatorname{adj}(M(y))$ has integral series entries
divisible by $(1+y)^2$. Exact division preserves integrality and the
radius above, by translating the center to $-1$, dropping two powers
and translating back.

Now $H(0)=I$. The congruences in Section 3 give

$$
B(y)\equiv\begin{pmatrix}
1-y&2y&0\\
-2y&1+3y&0\\
y&-2y&1
\end{pmatrix}\pmod p,\qquad M(0)B(y)\equiv M(y)\pmod p.
$$

Thus $H\equiv I\pmod p$ by cancellation of the nonzero polynomial
$(1+y)^2$ in the reduction. This proves invertibility on a slightly
larger disc than the unit disc.

## 5. Interpolation

Choose $1<R<p^{1/24}$ sufficiently close to one that
$\|H-I\|_R<1$, using convergence at the larger radius and the last
congruence. Then $H^{-1}$ exists by geometric series and has norm
at most one. Since $H(0)=I$,
$\|H(mp^a z)^{\pm1}-I\|_R\le p^{-a}\|H-I\|_R$ for $a\ge0$.
The integral columns $V_r=V(mp^r)$ therefore converge to a column
$V_\infty$ by $V_{r+1}=H(mp^r)V_r$. The ordered product

$$
\lim_{b\to\infty}H(mz)^{-1}H(mpz)^{-1}\cdots
H(mp^{b-1}z)^{-1}V_\infty
$$

converges in Gauss norm on this disc, with norm at most one uniformly
in $m$. At $z=p^r$ we can replace $V_\infty$ by $V_{r+b}$ at a cost
tending to zero. The factors then cancel to give $V_r$ exactly.
The first coordinate proves the claim.

## Replay

Run [the checker](verify.py) from the repository root with Python 3.10+.

```sh
python3 -B conjectures/cooper-s7/verify.py
```

It compares 100 vectors with direct sums, checks 4,187 digit identities
including the odd boundary, and tests 360 differences at primes
5, 7, 11, 13 and 17. For forward shift $E$ the test requires

$$
\prod_{b=0}^{q-1}(E-p^b)V_r\equiv0
\pmod{p^{qr+q(q-1)/2+1}},\qquad q\ge1.
$$

The operator kills all degrees below $q$. The other coefficients
are multiples of $p$ by the Gauss bound at $R>1$ and each factor
adds valuation $b$. The finite tests do not certify the analytic proof.
