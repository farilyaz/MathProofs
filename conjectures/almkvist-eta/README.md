# Signed interpolation for the sporadic sequence η

**Proof draft for independent review.** This addresses the $(\eta)$ case
of [Blanco Gómez’s conjecture](https://aixiv.online/abs/2611.01460).
The [source paper](https://doi.org/10.5281/zenodo.23935071) gives the
single summand and explains the denominator problem. We use the
[two-index split for Cooper’s s₁₈](../cooper-s18/README.md) with four
thresholds instead of three. The sign comes from the residue class
of the prime modulo **five**.

## Statement and coordinates

Let $p\ge7$ be prime, and set $\chi=1$ for $p\equiv1,4\pmod5$
and $\chi=-1$ for $p\equiv2,3\pmod5$. For every positive integer
$m$ there are series over $\mathbb Z_p$ satisfying

$$
\eta(mp^r)=\Phi_m(p^r)+\chi^r\Psi_m(p^r)\quad(r\ge0)
$$

with norms bounded independently of $m$ on a common closed disc
of radius greater than one. At $m=1$ the sign term is necessary for both $p=7$ and $p=13$
(Section 5). A [separate finite argument](FIVE.md) rules out one integral series at five.
The [exceptional prime draft](EXCEPTION.md) goes further. For every
positive $m$ it rules out analytic interpolation of $\eta(m5^r)$ even
on an infinite subsequence.

For positive integers $y$ put $x=k-y/2$ and

$$
S(y,k)=(-1)^k\binom yk^3\binom{4y-5k-1}{3y-1},\qquad
X_i(y)=\sum_{k=0}^y S(y,k)\frac{x^i}{y^{e_i}},\qquad
(i,e_i)=(1,1),(3,3),(5,4).
$$

Use polynomial binomials for negative upper indices. Then
$S(y,y-k)=-S(y,k)$ and the open middle interval $y/5<k<4y/5$
contributes zero. Pairing the two arms gives
$\eta(y)=-5X_1(y)/3$ by the single-sum formula. All three coordinates
are integral at $p$. Indeed for $v_p(k)<v_p(y)$ on the left arm,
each $\binom yk$ contributes at least $v_p(y)-v_p(k)$, and the last
binomial contributes at least as much by extracting $3y/(4y-5k)$
from $\binom{4y-5k}{3y}$. Otherwise the normalized monomial is integral.

## 1. Four thresholds

In the notation of [the split argument](../cooper-s18/README.md#2-moving-a-fine-term-to-two-coarse-indices)
use the following factors for $1\le i\le4$.

$$
A=(k-y)^3(k-y/5),\qquad B=(k+1)^3(k+1-4y/5),
$$

$$
L_i=k+(i-y)/5,\qquad R_i=k+(i-4y)/5.
$$

Let $N(k)=A L_{\le4}$ and $D(k+1)=B R_{\le4}$, where the subscripts
denote products. Then $D(k)=N(y-k)$ and
$D(k+1)S(y,k+1)=N(k)S(y,k)$ by clearing the binomial ratios.
At digit zero $S(py,pk)=H_0 S(y,k)$ with

$$
H_0=\frac{U(y)^3U(4y-5k)}{U(k)^3 U(y-k)^3 U(3y)U(y-5k)}.
$$

Here $U(z)$ is the normalized unit factorial from the linked argument.
Separating multiples of $p$ proves this on the left and reflection
proves it on the right using $U(-z)=1/U(z)$.

For $1\le t<p$ set $j=\lfloor5t/p\rfloor$. In the fine ratios for
steps $s=0,\ldots,t-1$ remove $p^4 A$ from the numerator at step zero.
The other factors divisible by $p$ occur when $5s+i$ is a multiple
of $p$. Remove their products $p^j L_{\le j}$ and $p^j R_{\le j}$
from numerator and denominator respectively. Let $H_t$ be $H_0$
times the surviving ratios. Multiplying forward from $pk$ and backward
from $p(k+1)$ gives

$$
R_{\le j} S(py,pk+t)=p^4H_t A L_{\le j} S(y,k),\quad
L_{>j} S(py,pk+t)=p^4H_t B R_{>j} S(y,k+1).
$$

The product of the surviving ratios over all $p$ steps is
$H_0(y,k+1)/H_0(y,k)$ by the unit factorial recurrence, first on
$y>5(k+1)$ and then by density. Thus the same $H_t$ works in both
identities even at the boundary. Only unit factors were canceled.

Choose $U_j,V_j$ with $R_{\le j}U_j+L_{>j}V_j=1$.
At $j=0,4$ take $(1,0),(0,1)$ respectively. Otherwise put
$d=3(y+1)(3y+1)(3y+2)$ and take

$$
\begin{aligned}
dU_1&=-5(25k^2+5ky+40k+7y^2+13y+18),& dV_1&=125,\\
dU_2&=25(10k+y+9),&dV_2&=25(-10k+11y-1),\\
dU_3&=-125,&dV_3&=5(25k^2-55ky+10k+37y^2-2y+3).
\end{aligned}
$$

Define $B_j[h]=A L_{\le j}U_j h+(B R_{>j}V_j h)(k-1)$ by shifting
the second sum. Then $X_i(py)$ is the sum against $S(y,k)/y^{e_i}$ of

$$
P_i=p^{i-e_i}x^i H_0+
\sum_{t=1}^{p-1}p^{4-e_i} B_{\lfloor5t/p\rfloor}[(px+t)^i H_t].
\tag{1}
$$

## 2. Reduction and poles

Take the odd part in $x$ and reduce to $x,x^3,x^5$ by subtracting
$\mathcal D Q=D(k)Q(k-1)-N(k)Q(k)$. The sum of a difference is zero.
For $Q=(k+(1-y)/2)^l$ with $l$ even the leading term is
$-(l+4)x^{l+7}$. Odd projection of an arbitrary difference only
uses the part of $Q$ even about $(y-1)/2$.

After multiplication by $d$, use the [unit expansion and degree estimate](../cooper-s18/README.md#3-reduction-and-estimates).
Layer $q$ of $H_t$ has degree at most $2q$ and valuation at least
$7q/10$. Count powers of $px$ in the digit polynomial in that
same index. The total degree after clearing $d$ is at most $2q+12$,
since $A L_{\le j}dU_j$ and its companion have degree at most 11.
The leading homogeneous terms of a difference cancel, so reduction
never increases the total degree. Pivots are even integers through
at most $2q+9$. For $q\le2$ these even pivots are below $2p$.
For $q\ge3$ their product divides
$2^b b!$ with $b=\lfloor(2q+9)/2\rfloor$. Thus the valuation loss
is at most $(2q+9)/12$, strictly less than $q/2$ and leaving linear
growth even at seven. The reduced numerators are
therefore integral on the unit disc and analytic on a larger one.
Only layer zero matters modulo $p$.

If the reduced coefficients are $a_{ib}$, the transfer matrix
$M$ in $X=(X_1,X_3,X_5)^t$ has entries $y^{e_b-e_i}a_{ib}$.
No division introduces a pole at zero. Indeed $\mathcal D Q$ and
both shifted multipliers in $B_j$ start in total degree four, and
digit zero starts in degree $i$. Thus $a_{ib}$ vanishes to order
at least $\max(0,e_i-b)$.

Here are the pole details including a double intersection. At a root
$y_0=-h/3$ of $d$, $h=1,2,3$, the common factors of $R_{\le j}$
and $L_{>j}$ are indexed by $a\le j<a+h\le4$, with distinct roots
$c=(4y_0-a)/5$. Multiply by $d$ and specialize the Bézout identity.
The rational functions $dU_j/L_{>j}$ and $-dV_j/R_{\le j}$ then
agree and have only simple poles at those common roots.
Thus the possible residue rows are odd reductions of combinations of

$$
E_c=\frac{D(k)}{k-1-c}-\frac{N(k)}{k-c}.
$$

Indeed a polynomial part gives a difference, and in each principal
part the multiplier can be replaced by its value at $c$ since the
remainder gives a difference. This applies layer by layer by the same
degree estimate. Reflection sends $E_c$ to $E_{y_0-1-c}$, corresponding
to $a\mapsto5-h-a$. Consequently for $h=1$ the three possible indices
give one pair and a fixed point, for $h=2$ the two indices give one
pair even when both occur at once, and for $h=3$ the only index is
fixed. The residue rank is at most one at the first two poles and
zero at the last. Row and column scaling at these nonzero points
preserves the bound. Thus $M$, every minor and its determinant have
denominator dividing $\delta=(3y+1)(3y+2)$ with integral analytic
numerators. Indeed two residue rows in a minor give zero. Removing
a linear factor preserves the estimates by translation to its root.

## 3. Exact finite calculation

At $y=0$ we have $H_0=1$, and $H_t(0,k)=1/(pk+t)^4$ for $t>0$,
since the consecutive ratio simplifies to $k^4/(k+1)^4$.
Thus $(px+t)^5 H_t$ equals $pk+t$ along $y=0$ and reduces to $t$
modulo $p$ since all surviving factors reduce to constants.
The first two rows of $M$ are the first two identity rows both at
zero and modulo $p$. For the assertion at zero use the total-degree
bound four for every correction other than the digit-zero multiplier.

For the last row write $C_j,E_j$ for the odd reductions of
$B_j[1],B_j[x]$ respectively, recording the coefficients of
$x,x^3,x^5$ divided by $y^3,y,1$. The following row gives the exact
specialization at zero and the exact reduction modulo $p$ of the
last row of $M$ by applying the respective operations to it.

$$
W=(0,0,p)+\sum_{j=0}^4 (b_j-a_j+1)
\left(\frac{a_j+b_j}{2} C_j+p E_j\right),
\quad
a_j=\lfloor jp/5\rfloor+1,\quad
b_j=\lceil(j+1)p/5\rceil-1 .
$$

For the specialization, replacing $(px+t)^5H_t$ by $px+t$ changes
the answer by multiples of $y$ times reductions starting in degree
four. This leaves the three normalized values at zero unchanged.
The same applies to replacing $H_0$ by one in digit zero.

For reproducibility here are the expansion rules and outputs. In each
odd part subtract the degree-nine and degree-seven terms successively
using the two differences with $l=2,0$ and pivots $-6,-4$.
Write $p=5m+h$ with $1\le h\le4$ so that
$a_j=jm+\lfloor jh/5\rfloor+1$ and
$b_j=(j+1)m+\lfloor((j+1)h-1)/5\rfloor$.
Substitution and collection give

$$
W(0)=((\chi-1)/50,6(1-\chi)/25,\chi).
$$

For the reduction modulo $p$ set $m=-h/5$ in this polynomial
calculation, obtaining the following values of $200\delta W$.

| $h$ | First | Second | Third |
| --- | --- | --- | --- |
| 1, 4 | $-9y(4y+3)$ | $8y(50y+33)$ | $400$ |
| 2, 3 | $-(36y^2+45y+16)$ | $8(58y^2+75y+24)$ | $-400$ |

[The symbolic checker](check_reduction.py) performs precisely these
operations with indeterminates $y,m$ and verifies all four cases.

## 4. Analytic interpolation

It follows that $\delta\det M$ is congruent to $2\chi$ modulo $p$,
hence is a unit on a sufficiently small enlargement of the unit disc.
Section 2 and the adjugate formula show that $M^{-1}$ is integral
analytic there even at the two exceptional parameters. Its reduction
modulo $p$ has first two rows unchanged and last row of degree at most
two by Section 3.

Change coordinates to $V=(X_1,X_3,50X_5+X_1-12X_3)^t$.
In this basis the inverse transfer $G$ has $G(0)=J=\operatorname{diag}
(1,1,\chi)$ and $V(y)=G(y)V(py)$ for every positive integer $y$.
The reduction of the first two rows is still constant.
As in [the inverse product argument](../cooper-s18/README.md#6-interpolation-and-the-obstruction-at-eleven),
$J^{-r}V(mp^r)$ converges to an integral vector $v$ because successive
differences have norm at most $p^{-r}$. On a common closed disc of
radius $1<R<p$ inside the convergence disc,

$$
L(z)=\lim_{b\to\infty}G(mz)G(mpz)\cdots G(mp^{b-1}z)J^b
$$

converges in Gauss norm with a uniform bound in $m$. All factors after
the first have norm at most one, and $G(mp^a z)-J$ has norm
$O(p^{-a})$. Replacing $v$ by $J^{-(b+r)}V(mp^{b+r})$ in the finite
product gives $V(mp^r)=L(p^r)J^r v$ in the limit. Separating the
first two coordinates of $v$ from the third and multiplying the first
output by $-5/3$ yields the asserted pair.

## 5. Detecting the alternating term

Suppose $p\equiv2,3\pmod5$ and $m=1$. Write $[z^j]$ for coefficient
extraction. The sign component of the first sequence satisfies

$$
[z^3]\Psi_1\equiv -p^3\sum_{p/5<t<2p/5}t^{-3}\pmod{p^4}.
$$

In particular the residues of $[z^3]\Psi_1/p^3$ are 6 modulo 7 and
8 modulo 13. The original conjecture allows two series. This computation
shows why one cannot always replace them by a single one.

### Computing the cubic coefficient

Use the original coordinates $(X_1,X_3,X_5)$, with rows and columns
indexed by $1,3,5$. Let $w(z)$ be the alternating vector series in
these coordinates, obtained by undoing the change of basis in Section 4.
Then $M(z)w(z)=-w(pz)$ near zero by the product relation, and
$w(0)=(0,0,v_3/50)^t$, where $v_3$ is the last coordinate of $v$
in Section 4. To evaluate it modulo $p$, all transitions after the
first are $J$ modulo $p$, so $v_3\equiv -V_3(p)$. Using
$X(1)=(-3,-3/4,-3/16)^t$ and the second row of the table in Section 3
at $y=1$ gives $X_5(p)\equiv-18/125$, hence $v_3\equiv6/5$.

Both off-diagonal entries in the first row of $M$ vanish to order at
least three. For column five this follows from the scaling $y^3$.
For column three the factor is $y^2$ and the remaining coefficient
vanishes at zero. Indeed $P_1(0,k)$ is $k$ plus terms divisible by
$k^4$, as are the differences at zero. Thus $w_1$ starts in degree
at least three by comparing coefficients in $M(z)w(z)=-w(pz)$,
since $M_{11}(0)=1$ and $1+p^a$ is a unit for $a>0$. It follows that

$$
(1+p^3)[z^3]\Psi_1=\frac{v_3}{30}[y^3]M_{15}(y),
$$

using $\Psi_1=-5w_1/3$. For the right side specialize the unscaled
first row at zero in (1). Digit zero gives only $k$. At positive digits
the input is $p^3 B_j[(pk+t)^{-3}]$. After division by $p^3$,
modulo $p$ only $t^{-3}B_j[1]$ survives by the estimates in Section 2.
The fifth coefficients of $C_j$ at zero in order $j=0,\ldots,4$ are
$0,-25/2,0,25/2,0$, by the same two polynomial reductions as in
Section 3. Pairing $t$ with $p-t$ now gives the stated formula.

If any single series at zero interpolated the tower even eventually,
its restrictions to even and odd indices would agree respectively
with $\Phi_1+\Psi_1$ and $\Phi_1-\Psi_1$. Uniqueness on each subsequence
accumulating at zero would force $\Psi_1=0$. Thus a nonzero residue
in the formula suffices to exclude any such series.

### A second test using only the first six levels and a coefficient bound

The first row of $M$ is $(1,0,0)$ modulo $p^3$ as a formal series at
zero. Positive digits already have the explicit factor $p^3$ and
Section 2 applies after removing it. For digit zero consider $x(H_0-1)$.
The logarithm layers 1 and 2 of the unit factorials have valuation
at least three since $\sum_{a=1}^{p-1}a^{-2}\equiv0\pmod p$ and
$\sum_{a=1}^{p-1}a^{-1}\equiv0\pmod{p^2}$ by pairing $a,p-a$.
Layers 3 through 7 of the logarithm have valuation at least three
by power summation. Exponentiation preserves this bound through
layer 7, and no even pivot through $2q-2$ in these layers is a
multiple of $p$. For $q\ge8$ the bound $q/2-(q-1)/6\ge 3$
applies since the $k$-degree is at most $2q+1$.
This proves the row congruence. It persists in the inverse and in
the products in Section 4, as the coordinate change preserves the
first coordinate. All positive degree coefficients of $\Phi_1$ and
$\Psi_1$ are therefore divisible by $p^3$.

Let $E$ shift $r$ forward and $D=\prod_{a=0}^4(E-p^a)$. If one series
sufficed, uniqueness as above would identify it with $\Phi_1$ on
every level. Then $D$ at level zero would give a multiple of $p^{13}$,
as each degree at least five contributes $3+0+1+2+3+4$ powers or more.
In fact the defining binomial sums give

| $p$ | $D\eta(p^r)$ at $r=0$ modulo $p^{13}$ |
| --- | --- |
| 7 | $2\cdot7^{12}$ |
| 13 | $10\cdot13^{12}$ |

These residues also match the cubic formula. The factor on the
alternating cubic is $-2p^9$ modulo $p^{10}$, while the alternating
degrees from four onward contribute at least $3+0+1+2+3+4$ powers.
The finite data alone would not rule out polynomial interpolation.

## Replay

From the repository root run the first check with standard Python 3.10+
and the second with SymPy installed (or use the command shown with uv).

```sh
python3 -B conjectures/almkvist-eta/verify.py
uv run --no-project --with sympy python -B conjectures/almkvist-eta/check_reduction.py
```

The [integer checker](verify.py) compares 100 terms with the recurrence,
checks 4,774 digit identities including 248 cases where the left coarse
term vanishes but the fine term survives, and tests 134 inverse relations
and 120 signed differences. Since $L(z)\equiv G(mz)J\pmod p$,
the operator $(E-J_{ii})\prod_{a=1}^{h-1}(E^2-p^{2a})$ for forward
shift $E$ on coordinate $i$ at level $r$ gives valuation at least
$hr+h(h-1)$, plus one in the first two coordinates or for $h>2$.
The sign check evaluates the left arm modulo $p^{13+r}$ and divides
by $p^r$ only at the end, maintaining the valuation separately from
the unit part at each step. It compares the fifth difference with the
predicted cubic at 7 and 13. Neither checker verifies the analytic
convergence argument.
