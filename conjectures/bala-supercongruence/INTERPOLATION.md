# All orders at a fixed prime for truncated binomial products

**Proof draft for review.** Fix an odd prime $p$, a positive integer
$h$, arbitrary integers $u_1,\ldots,u_d$ with $d\ge1$, and a sign
$\sigma\in\{1,-1\}$. Put

$$
B_r=\sum_{k=0}^{hp^r}\sigma^k
 \prod_{\nu=1}^d\binom{u_\nu p^r}{k},\qquad
\epsilon=\sigma(-1)^d.
$$

The upper indices may be negative. The cutoff is independent of them.
In particular, the usual Franel numbers at $p^r$ use three entries
equal to one, $h=1$ and $\sigma=1$.

**Related work.** Roberto Blanco Gómez already proved analytic interpolation
for Franel numbers at primes at least five in
[Theorem C](https://aixiv.online/abs/2611.01461) and gave a
[general criterion for admissible summands](https://aixiv.online/abs/2611.01460)
using a three-dimensional moment module and shift hypotheses. We make
no priority claim for the Franel interpolation itself. Here the number of
factors is unrestricted, the endpoint can truncate a row or extend beyond
it, and the argument works at three. It uses scaled inverse powers of the
summation index and keeps the boundary terms. No recurrence in the upper
index is assumed.

## Theorem

There are unique $b_n\in\mathbb Q_p$ giving an asymptotic expansion
of $B_r$ in powers of $p^r$ to every order. More precisely, define

$$
L_D=\begin{cases}0&\epsilon=-1,\\
\lfloor\log_p(2D)\rfloor&\epsilon=1.\end{cases}
$$

Then for all $D\ge1$ and $r>L_D$,

$$
v_p\left(B_r-\sum_{n=0}^{D-1}b_n p^{nr}\right)
\ge D(r-L_D).
\tag{1}
$$

When $\epsilon=-1$ put $\alpha=(p-2)/(2(p-1))$. Section 5 strengthens
(1) to $D(r+\alpha)$ at every $r\ge0$ and proves $v_p(b_n)\ge\alpha n$.
In particular **all coefficients are integral and the expansion
converges to the exact value at every level $r\ge0$**. This includes
every odd number of factors in the ordinary sum and every even number
in the alternating sum. In the other case we only claim an asymptotic
expansion.

There is a version without unknown coefficients. Let $E$ advance
the index by one. For every $r\ge0$,

$$
\boxed{\left(\prod_{i=0}^{D-1}(E-p^i)\right)B_r
\equiv0\pmod {p^{D(r-L_D)}}}
\tag{2}
$$

whenever the exponent is positive. For $\epsilon=-1$ the stronger modulus
is $p^{Dr+\lceil D\alpha\rceil}$, including $r=0$.
For example, for Franel numbers
$f(n)=\sum_k\binom nk^3$ the second-order statement reads

$$
f(p^{r+2})-(1+p)f(p^{r+1})+p f(p^r)\equiv0\pmod{p^{2r+1}}.
$$

The point is that the slope of the guaranteed precision in (2)
can be made arbitrarily large by increasing the difference order.
Equation (2) follows from (1) since $E-p^i$ kills the sequence $p^{ir}$.
Uniqueness follows by taking the first differing coefficient and dividing
by the corresponding power of $p^r$ before letting $r$ tend to infinity.

## 1. A fixed number of auxiliary sums

Write $v=v_p$, $x=p^r$, $J=hx$, $t=\prod_\nu(-u_\nu)$ and

$$
F_q(x)=\prod_{i=1}^q\prod_\nu(1-u_\nu x/i)
      =\prod_\nu\binom{q-u_\nu x}q.
$$

We use the column $Y_r$ with $d+2$ entries
$1$, $P=\epsilon^J F_J(x)$, and

$$
T_i=t\sum_{j=1}^J\epsilon^j F_{j-1}(x)(x/j)^i
\qquad (1\le i\le d).
$$

The identity $\binom{u x}j=(-1)^j(-ux/j)\binom{j-1-ux}{j-1}$
gives $B_r=1+T_d$. Every entry is integral at $p$, even for large $h$:
if $v(j)>r$ use the integral binomial product at $i=d$ and
multiply by $(j/x)^{d-i}$. Otherwise use the integrality of $F_{j-1}$.
This also proves termwise integrality.

We will construct one formal matrix $A(X)=I+\sum_{k\ge1}A_k X^k$,
independent of the level. Valuation of a vector or matrix means the
minimum valuation of its entries. For every $D\ge1$,

$$
v(A_k)\ge-kL_k,\qquad
Y_{r+1}=A_{<D}(x)Y_r+O(p^{D(r-L_D)})\quad (r>L_D),
\tag{3}
$$

where $<D$ means truncation before degree $D$. The big O throughout
means valuation at least the indicated exponent, with no hidden loss.

## 2. Separating the multiples of p

For positive integral $j$ define

$$
V(X,j)=\prod_{\substack{1\le k<pj\\p\nmid k}}
 \prod_\nu(1-u_\nu pX/k).
$$

Its coefficient of $X^a j^n$ has valuation at least $n/2$, in the
following power series representation. The logarithm of the product is

$$
-\sum_{a\ge1}\frac{p^a X^a}a
  \left(\sum_\nu u_\nu^a\right)
  \sum_{k<pj,\ p\nmid k,\ k>0}k^{-a}.
$$

The unit sum is a power series in $j$ with zero constant term.
Expanding $(pq+i)^{-a}$ for $1\le i<p$, $0\le q<j$, its degree
$n\ge1$ coefficient has valuation at least
$n-1-\lfloor\log_p n\rfloor\ge(n-1)/2$.
Indeed the term involving $q^b$ carries $p^b$ and summation gives a
polynomial of degree $b+1$ with denominator loss at most
$\lfloor\log_p(b+1)\rfloor$, by summing falling factorials.
The lower bound increases weakly with $b$ and $b\ge n-1$.
The last inequality uses $3^k\ge2k+1$.
Thus each logarithm coefficient has valuation at least $(n+1)/2$
since $a-v(a)\ge1$. Exponentiating preserves the asserted bound
because $v(l!)\le l/2$. In each $X$ degree the resulting series
converges uniformly on integral $j$. At $X=x$ with $r\ge1$ all these
expansions agree with the finite products.

The endpoint at level $r+1$ is $P V(x,J)$ since $p$ is odd.
For $T_i$ the terms at multiples of $p$ reproduce the previous sum
with an extra factor $V(x,j)$. Its constant in $X$ gives $T_i$.
For every other monomial $X^a j^n$ we have $a\ge1$.
If $n<i$ its contribution apart from the coefficient is
$x^{a+n}T_{i-n}$. For $n\ge i$ it is $t x^{a+i} W(j^{n-i})$, where

$$
W(g)=\sum_{j=1}^J\epsilon^j F_{j-1}(x)g(j).
$$

This splitting is safe even at $p\mid j$ by the termwise bound above.

For a unit index $k=p(j-1)+u$, $1\le u<p$, the contribution is
$t x^i$ times the corresponding summand of $W$ with function

$$
\epsilon^{u-1}\frac{p^i V(X,j-1)}{(p(j-1)+u)^i}
\prod_{l=1}^{u-1}\prod_\nu
\left(1-\frac{u_\nu pX}{p(j-1)+l}\right)
$$

evaluated at $X=x$. Every coefficient of $X^a j^n$ again has valuation
at least $n/2$: translating by one preserves the bound, and the
additional reciprocal factors have integral constant and a factor
$p^n$ in degree $n$. All nontrivial terms so far carry at least one
power of $x$. What remains is to expand $tW(g)$ for monomials $g$.

## 3. Removing the regular moments

For a polynomial $g$ of degree $n$ choose $G$ satisfying

$$
G(j)-\epsilon G(j-1)=g(j).
$$

For $\epsilon=-1$ the matrix on polynomials of degree at most $n$
is triangular with diagonal two, so there is no precision loss.
For $\epsilon=1$ take $G(j)=\sum_{i=1}^j g(i)$ with $G(0)=0$.
It has degree at most $n+1$ and loses at most
$l_n=\lfloor\log_p(n+1)\rfloor$ in coefficient valuations by the
falling factorial estimate above.

Write $\prod_\nu(1-u_\nu z)=1+\sum_{k=1}^d c_k z^k$.
Summation by parts gives the exact identity

$$
tW(g)=tP G(J)-tG(0)-
\sum_{k=1}^d c_k t\sum_{j=1}^J
  \epsilon^j F_{j-1}(x)(x/j)^k G(j).
\tag{4}
$$

In a monomial $G_l j^l$ of the last sum, $l<k$ gives
$G_l x^l T_{k-l}$ including the outer $t$ but before $c_k$ and sign.
For $l\ge k$ we get $G_l x^k tW(j^{l-k})$.
Thus every recursive call gains at least one power of $x$ and the
polynomial degree never increases. The terms outside the sum are
already multiples of entries of $Y_r$, with $J=hx$.

Truncate this process on reaching total degree $D$ in $x$.
Starting with any regular monomial of degree $n$ in $j$ after
Section 2, we have initial coefficient valuation at least $n/2$.
There are at most $D$ primitive operations since the initial power
of $x$ was positive. For $\epsilon=1$ the total valuation is at least

$$
n/2-Dl_n\ge-D\lfloor\log_p(2D)\rfloor.
$$

Indeed, if $l_n=L_D+b$ with $b\ge1$, then
$n+1\ge p^{L_D+1}p^{b-1}\ge(2D+1)b$. For $\epsilon=-1$ there
is no loss at all. The bound tends to infinity with $n$ for fixed
$D$ before the last relaxation, so sums over monomials converge.
The stopped terms have integral remaining moments or state entries,
hence the claimed error in (3). For an output coefficient of degree
$k\ge1$ at most $k$ primitive operations can occur, giving its sharper
bound in (3). Terms starting at $X$ degree at least $D$ can be discarded
directly using integrality. This constructs compatible coefficients at
all orders since each additional recursive call raises the degree.

## 4. From the matrix to interpolation

Taking $D=1$ in (3) shows $Y_r$ tends to an integral vector $Y_\infty$.
Form $Z(X)=\sum_{n\ge0}Z_n X^n$ with $Z_0=Y_\infty$ by the recurrence

$$
(p^n-1)Z_n=\sum_{i=1}^n A_i Z_{n-i}\qquad(n\ge1).
$$

The denominator is a unit, so $v(Z_n)\ge-nL_n$ by induction.
This gives $Z(pX)=A(X)Z(X)$ formally. Fix $D$ and $r>L_D$.
The truncated column $Z_{<D}(x)$ satisfies the same recurrence (3)
with the same error: discarded products of degree $k\ge D$ have
valuation at least $k(r-L_D)$. Also $A_{<D}(x)$ is the identity
modulo $p$, so its inverse is integral.

The difference of the two columns tends to zero at infinite level.
Propagating backwards from any sufficiently large level using the
integral inverses therefore bounds that difference at level $r$ by
$O(p^{D(r-L_D)})$, since later errors are at least as small.
Taking the constant coordinate plus the last coordinate proves (1).
When $\epsilon=-1$, $L_D=0$ at every order, so passage to the limit
in $D$ proves exact interpolation.

## 5. The alternating primitive gives a larger disc

Suppose $\epsilon=-1$ and put $\rho=2\alpha=1-1/(p-1)$.
In this case (4) strictly decreases the polynomial degree whenever
it recurses: the primitive has degree at most the input degree,
and division by $j^k$ removes $k$ degrees while adding $k$ powers
of $x$. We can therefore use (4) to completion on **each monomial**.
Starting with $x^a W(j^n)$, every resulting power of $x$ is at most
$a+n$, including terms from $G(J)$ and the lower inverse moments.
The same degree budget applies to the conversion of a multiple-of-$p$
term $X^a j^n$ from $V$ since either it gains $n$ powers directly or
it gains $i$ powers and retains degree $n-i$.

The coefficient of $X^a j^n$ in $V$ has valuation at least
$\rho\max(a,n)$. To see this, $p^k\ge1+(p-1)k$ shows that the
unit-sum coefficient in Section 2 has valuation at least $\rho(n-1)$.
Also $a-v(a)\ge\rho a+1/(p-1)$ for $a\ge1$. Each logarithm
coefficient therefore has valuation at least
$\rho(a+n-1)+1/(p-1)$ with $a,n\ge1$.
The factorial denominator in the exponential costs at most $1/(p-1)$
per factor. Adding the resulting bounds proves the claim.
The estimate survives translation by one and multiplication of series
by subadditivity of the maximum. Every reciprocal in the unit terms
has a power of $p$ per degree in $j$, and every explicit $X$ in the
additional factors comes with a $p$. The outside $x^i$ likewise
has a $p^i$ in the numerator. Thus the same estimate holds there,
counting the outside powers in $a$.

It follows that the matrix coefficient of degree $k$ has valuation
at least $\rho k/2=\alpha k$. Indeed $k\le a+n$ and all primitive
operations are integral. Even at $x=1$ the original double sums and
their reductions converge: for each precision only finitely many pairs
$(a,n)$ can contribute, and each polynomial reduction terminates.
Thus $Y_{r+1}=A(p^r)Y_r$ exactly even at $r=0$.
Section 4 now gives $v(Z_n)\ge\alpha n$ by induction. The matrix is
invertible modulo $p$ at every level, so backward propagation gives
$Y_r=Z(p^r)$ everywhere. This proves the stronger estimate, including
convergence on the open disc $|X|_p<p^\alpha$.

## Replay and scope

~~~sh
python3 -B conjectures/bala-supercongruence/check_levels.py
~~~

The [checker](check_levels.py) tests (2) using exact integer sums,
including both signs, primes 3, 5, 7 and 11, and cutoffs $1,p+1$.
It also cross-checks short rows by direct binomial evaluation.
A [second checker](check_states.py) reconstructs the sums from the
auxiliary columns using exact fractions, verifies integrality at $p$,
and checks the difference congruences separately on the endpoint and
each inverse moment. Run it with the same command replacing the filename.

The proof uses a fixed prime and growing exponent. It gives no claim
that the asymptotic series converges in the $\epsilon=1$ case.
