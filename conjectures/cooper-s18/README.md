# Signed interpolation for Cooper’s s₁₈

**Proof draft for independent review.** This addresses the $s_{18}$ case
of [Blanco Gómez’s conjecture](https://aixiv.online/abs/2611.01460).
The [source paper](https://doi.org/10.5281/zenodo.23935071) identifies
the denominator obstruction and predicts the sign. The
[known supercongruences](https://arminstraub.com/downloads/pub/supercongruences-sporadic.pdf)
compare adjacent levels. Here we use two moments, split each digit
between two consecutive indices and interpolate using the **inverse**
of the resulting matrix.

## Claim

Let $p\ge5$ be prime and $\chi=1$ for $p\equiv1\pmod3$ and $-1$
otherwise. For every positive integer $m$ there are power series over
$\mathbb Z_p$ with

$$
s_{18}(mp^r)=\Phi_m(p^r)+\chi^r\Psi_m(p^r)\qquad(r\ge0).
$$

The series are uniformly bounded in $m$ on a common closed disc of
radius greater than one. At $p=11,m=1$ one series cannot suffice.
The proof makes no assertion for smaller primes.

## 1. Reflection

Use the polynomial convention for binomials with negative upper index.
For $y\ge1$, $0\le k\le y$ let

$$
S(y,k)=(-1)^k\binom yk\binom{2k}k\binom{2y-2k}{y-k}
\binom{2y-3k-1}{y-1},\qquad x=k-y/2 .
$$

Write $S=0$ outside this interval. Then $S(y,y-k)=-S(y,k)$ and
$S=0$ for $y/3<k<2y/3$. Set

$$
X_i(y)=\sum_k (x/y)^i S(y,k)\quad(i=1,3),\qquad
V(y)=\binom{-3X_1}{-3X_1-36X_3}.
$$

The first coordinate is $s_{18}(y)$ by pairing the two arms of the
sum and using the single-sum formula in the source paper. Both are
$p$-integral. Indeed on the left arm if $a=v_p(y)>b=v_p(k)$, then
$\binom yk$ contributes at least $a-b$ powers by absorbing $k/y$.
The last binomial contributes as many by writing it as
$y\binom{2y-3k}y/(2y-3k)$. For each $b<j\le a$ the nonzero residues
of $k,y-k$ modulo $p^j$ are complementary, so one of the two central
binomials contributes a carry at that place. This covers the cubic
denominator. For $k=0$ or $v_p(k)\ge a$ integrality is immediate.

## 2. Moving a fine term to two coarse indices

Suppress $y$ in polynomial arguments. Define

$$
A=(k-y)^2(k-y/3),\quad B=(k+1)^2(k+1-2y/3),
$$

$$
L=(k+(1-y)/3,\ k+1/2,\ k+(2-y)/3),\quad
R=(k+(1-2y)/3,\ k+1/2-y,\ k+(2-2y)/3).
$$

Use subscripts $\le j$ and $>j$ for products of the indicated
entries, indexed from 1. Put $N(k)=A L_{\le3}$ and
$D(k+1)=B R_{\le3}$. Then $D(k)=N(y-k)$ and

$$
D(k+1)S(y,k+1)=N(k)S(y,k).
$$

This follows by multiplying out the binomial ratios, including
endpoints by the polynomial binomial identity. At digit zero,

$$
S(py,pk)=H_0 S(y,k),\qquad
H_0=\frac{U(2k)U(2y-2k)U(2y-3k)}
{U(k)^3U(y-k)^3 U(y-3k)} ,
$$

where $U(z)$ is the unit factorial up to $pz$ divided by $((p-1)!)^z$,
extended by $U(-z)=1/U(z)$. Separate multiples of $p$ on the left
arm, use reflection on the right, and both sides vanish in the gap.

For $1\le t<p$, let $j$ count how many of $p/3,p/2,2p/3$ are below
$t$. Multiply the fine consecutive ratios from $pk$ through $pk+t-1$.
In the numerator remove the factors $p^3 A$ at the first step, then
the $j$ individual factors comprising $p^j L_{\le j}$.
In the denominator remove $p^j R_{\le j}$. Indeed for the two
thirds the fine factors crossed are the ones where $3s+1$ or $3s+2$
equals $p$ or $2p$, and for the half where $2s+1=p$.
Let $H_t$ be $H_0$ times the remaining unit factors in this ratio.
Then

$$
R_{\le j} S(py,pk+t)=p^3H_t A L_{\le j} S(y,k),
$$

$$
L_{>j} S(py,pk+t)=p^3H_t B R_{>j} S(y,k+1).
$$

The second formula follows by multiplying the remaining fine ratios
backward from $p(k+1)$. To check that its unit factor is the same,
the product of all $p$ ratios after removing coarse factors is
$H_0(y,k+1)/H_0(y,k)$ by the factorial recurrence. Equivalently this
holds on the dense set of integer pairs $y>3(k+1)$ and extends by
continuity. These two identities never require canceling a zero
coarse factor. Terms with $k=y,t>0$ are zero on both sides.

Let $d=(y+1)(4y+1)$. The following pairs satisfy
$R_{\le j}U_j+L_{>j}V_j=1$ by expansion.

$$
\begin{array}{c|cc}
j&U_j&V_j\\\hline
0&1&0\\
1&-3(6k+2y+5)/d&18/d\\
2&18/d&3(-6k+8y-1)/d\\
3&0&1
\end{array}
$$

Hence a fine moment with multiplier $(x+t/p)^i$ contributes to
the coarse weight

$$
p^3\left[A L_{\le j}U_j h(k)
+\left(B R_{>j} V_j h\right)(k-1)\right],\qquad
h(k)=(x+t/p)^iH_t(y,k).
\tag{1}
$$

This is the sum after shifting the second contribution by one.
Digit zero contributes $x^i H_0$. Denote the total by $P_i$.
Then $X_i(py)=y^{-i}\sum_k S(y,k)P_i(y,k)$.

## 3. Reduction and estimates

Take the odd part in $x$ since the even part sums to zero. Reduce it
to $a_i(y)x+b_i(y)x^3$ by subtracting

$$
\mathcal D Q=D(k)Q(k-1)-N(k)Q(k).
$$

These differences sum to zero. For $Q=(k+(1-y)/2)^l$ with $l$
even the difference is odd, with leading term $-(l+3)x^{l+5}$.
Reduce in descending degree. The same odd projection kills differences
of arbitrary polynomials after reduction, since only the part of $Q$
even around $(y-1)/2$ contributes. This extends to the convergent
expansions below.

Here and below work first after multiplying by $d$. In the Gauss norm
at radius one a polynomial of total degree $b\ge5$ loses at most
$v_p((b-2)!)\le (b-3)/(p-1)$ digits through the divisions, since
each pivot is used at most once. Total degree does not increase because
the highest homogeneous terms of each difference cancel.

Expand $H_t$ in layers $q\ge0$ with degree at most $2q$ and
coefficient valuation at least $2q/3$ by the
[unit factorial estimate for primes at least five](../cooper-s7/README.md#3-polynomial-reduction-and-convergence).
The remaining unit factors and reciprocals use geometric expansions.

In (1) write $p^3(x+t/p)^i=p^{3-i}(px+t)^i$, counting powers
of $px$ in the layers. After multiplication by $d$ the total degree
in layer $q$ is at most $2q+8$. For the divisions use the degree in
$k$ alone. The table gives $k$-degree at most five in each cleared
multiplier before inserting the layers, so the largest pivot is at
most $2q+3$. The following bounds include $p=5$.

- At $q=0$ only the pivot 3 can occur.
- At $q=1$ the extra linear factors raise the degree to at most six,
  so their odd part still has degree at most five. A quadratic layer
  can come only from the first logarithm layer of the unit factorials.
  Its valuation is at least two since the sum of inverses of nonzero
  residues vanishes modulo $p$. This covers a possible division by 5
  and leaves at least one digit.
- At $q=2,3$ the valuation is at least two and the odd pivots through
  nine lose at most one digit for any fixed prime $p\ge5$.
- For $q\ge4$ the net valuation is at least $2q/3-(2q+2)/4>0$
  and grows linearly.

Thus the reduced numerators are integral analytic
series on a disc of radius greater than one. Only layer zero matters
modulo $p$. The same estimates allow specialization and odd reduction
after removal of a fixed linear factor at a root, using exact polynomial
division on each layer.

## 4. Two potential poles

Write $M(y)$ for the matrix from $X(y)$ to $X(py)$, with rows
$(a_1,y^2 b_1)$ and $(a_3/y^2,b_3)$. Here $X=(X_1,X_3)^t$.
The division at zero is harmless. Every term in $P_3$ starts in
total degree at least three, as do all differences. Thus $a_3$ is
divisible by $y^2$. We now show that $M$ has at most a simple pole
at $-1/4$ and that its residue has rank at most one.

At either root $y_0$ of $d$, multiply by $d$ and specialize.
In rows $j=1,2$ of the table the two products $R_{\le j},L_{>j}$
share exactly one factor $k-c$. The identity in Section 2 implies
that the specialized pair $(dU_j,dV_j)$ is a constant times

$$
\left(-L_{>j}/(k-c),\ R_{\le j}/(k-c)\right)
$$

by coprimality after removal of the shared factor and the degree bounds.
Thus each residue is obtained by odd reduction of a scalar multiple of

$$
D(k)\frac{h(k-1)}{k-1-c}-N(k)\frac{h(k)}{k-c}.
$$

Subtracting $h(c)$ from both evaluations changes this by a difference,
so only the constant $h(c)$ matters. For the resulting polynomial
$E_c=D(k)/(k-1-c)-N(k)/(k-c)$, reflection $k\mapsto y_0-k$ sends
$E_c$ to $E_{y_0-1-c}$. At $y_0=-1$ both shared roots are $c=-1$,
so the odd part is zero. At $y_0=-1/4$ the two roots $-1/2,-3/4$
are exchanged, so the odd projections span at most one dimension.
The common column scaling and individual row scalings preserve this
rank bound. This proves the assertion. Division by the removed monic
linear factor preserves integrality and convergence on a larger disc
by translation to its root.

## 5. The matrix at zero and modulo p

For $j=0,1,2,3$ let $Q_j$ be the odd reduction of
$A L_{\le j}U_j+(B R_{>j}V_j)(k-1)$. Direct expansion gives

$$
Q_0=Q_3=x^3+xy^2/12,
$$

$$
Q_1=Q_2=\frac{2(2y-1)}{4y+1}x^3-
\frac{2y+1}{6(4y+1)}xy^2 .
$$

To reproduce the calculation take the odd part and subtract its
$x^5$ coefficient times $(D-N)/(-3)$. The degree is at most five.
At $y=0$ one has $H_0=1$ and $H_t(0,k)=1/(pk+t)^3$ for $t>0$.
Indeed the consecutive ratio at parameter zero simplifies to
$k^3/(k+1)^3$ and $L=R$ there. In particular $(px+t)^3 H_t$
is identically one along $y=0$, and is one modulo $p$ everywhere
since each surviving unit factor reduces to a constant.

These observations have two consequences. First, modulo $p$ the first
row comes from $x$ alone, and the cubic input reduces to
$x^3+\sum_{t>0}Q_{j(t)}$. Second, this cubic expression also gives
the bottom row at zero **exactly**. In fact the omitted cubic terms
are multiples of $y$ times expressions starting in total degree
three, so after reduction they affect neither $b_3(0)$ nor the
coefficient of $y^2$ in $a_3$. In the first row only the term $xH_0$
affects $a_1(0)$ since every other term and all differences start
in degree three.

The middle two groups together have size
$\lfloor2p/3\rfloor-\lfloor p/3\rfloor=(p-\chi)/3$. Substitution yields

$$
M(0)=\begin{pmatrix}1&0\\(\chi-1)/12&\chi\end{pmatrix}.
$$

In the coordinates $V$ of Section 1 let the transfer be $T$.
Then $T(0)=J=\operatorname{diag}(1,\chi)$ and, reducing rationally,

$$
T(y)\equiv\begin{pmatrix}
1&0\\8\chi y/(3(4y+1))&\chi/(4y+1)
\end{pmatrix}\pmod p .
$$

Section 4 implies that $(4y+1)\det T$ is integral analytic since the
possible double pole has zero leading determinant. This product reduces
to the nonzero constant $\chi$. It is therefore a unit on a slightly
larger disc than the unit disc. The adjugate formula now shows that
$G=T^{-1}$ is integral analytic there, with

$$
G(0)=J,\qquad G(y)\equiv
\begin{pmatrix}1&0\\-8y/3&\chi(4y+1)\end{pmatrix}\pmod p .
$$

The inverse has no exceptional argument, even when $4y+1$ is a
multiple of $p$. For positive integers $y$ we have $V(y)=G(y)V(py)$.

## 6. Interpolation and the obstruction at eleven

Set $V_r=V(mp^r)$. Then $J^{-r}V_r$ tends to an integral vector $v$
since successive differences have norm at most $p^{-r}$ by the
inverse relation and Section 1. Choose a closed radius $R>1$ inside
the convergence disc. The products

$$
L(z)=\lim_{b\to\infty}G(mz)G(mpz)\cdots G(mp^{b-1}z)J^b
$$

converge in Gauss norm there. Indeed after the first factor all
factors have norm at most one for $R<p$, and factor number $a$
starting at zero differs from $J$ by $O(p^{-a})$ uniformly in $m$.
Thus $L$ is uniformly bounded. Substitution and cancellation give
$V_r=L(p^r)J^r v$ by replacing $v$ in the finite product by
$J^{-(r+b)}V_{r+b}$. Splitting the two coordinates of $v$ gives
the claim. We have $L(0)=I$ and $L(z)\equiv G(mz)J\pmod p$.
In particular the first row is constant modulo $p$, whereas the
second can have a linear term.

If a single power series at zero interpolated $s_{18}(11^r)$ even
eventually, uniqueness along the even and odd subsequences would
force $\Psi_1=0$ and the series to equal $\Phi_1$. Thus it would work
at all levels with all positive degree coefficients divisible by 11.
For the forward shift $E$, apply $(E-1)(E-11)(E-121)$ at level 2.
Degrees below three vanish, and degree $a\ge3$ contributes valuation
at least $2a+1+0+1+2\ge10$. But at levels $2,3,4,5$ the defining sums
give respectively modulo $11^{10}$

$$
8\,418\,906\,788,\quad24\,462\,163\,204,\quad
2\,597\,557\,342,\quad2\,597\,557\,342 .
$$

The operator gives $6\cdot11^9$ modulo $11^{10}$, a contradiction.
The finite computation uses the preceding analytic bound.

## Replay

Run [the checker](verify.py) from the repository root with Python 3.10+.

```sh
python3 -B conjectures/cooper-s18/verify.py
```

At primes 5, 7, 11, 13, 17 and 19 it checks 5,082 positive-digit identities,
including 243 nonzero fine terms with zero left coarse term. It checks
100 reflected sums, 144 inverse congruences and 104 signed differences.
For coordinate $i=0,1$ the operator
$(E-\chi^i)\prod_{a=1}^{h-1}(E^2-p^{2a})$ kills lower degrees.
The valuation bound at level $r$ is $hr+h(h-1)$ plus one except
when $i=h=1$, by the reduction of $L$ above. The final test computes
the four residues while tracking numerator and denominator valuations
separately. These tests do not verify the analytic proof.
