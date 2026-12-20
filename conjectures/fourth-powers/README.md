# Analytic interpolation of fourth powers of binomial coefficients

**Proof draft for review.** The case $d=4$ below addresses Cooper's
$s_{10}$ in [Blanco Gómez's conjecture on fifteen sporadic sequences](https://doi.org/10.5281/zenodo.23935071).
His [paper](https://aixiv.online/abs/2611.01460) identifies an obstruction:
ordinary moment reduction divides by $4y-j$, with $j$ running through
all nonnegative integers. The problem persists at nonintegral $j/4$.
We use his moment method, the [combined-weight approach for Zagier's D](../apery-zeta-two/README.md)
and a Laurent series in place of a rational function at fractional parameters.

## Theorem

Let $d\ge2$ be an integer and $p$ an odd prime not dividing $d$.
For $0\le i\le d-2$ set

$$
Y_i(n)=\sum_{k=0}^n (k/n)^i\,(-1)^{dk}\binom nk^d,\qquad n\ge1,
$$

using $0^0=1$. For each positive integer $m$ there is a power series
$\Phi_{m,i}(z)=\sum_{a\ge0} c_a z^a$ over $\mathbb Q_p$ such that

$$
Y_i(mp^r)=\Phi_{m,i}(p^r)\quad(r\ge0),\qquad
|c_a|_p\le p^{-a/(4d)} .
$$

The bound is independent of $m$. In particular, taking $i=0,d=4$
gives a single analytic function for each tower of
$s_{10}(n)=\sum_k\binom nk^4$ at **every odd prime**.
For odd $d$ the theorem concerns alternating sums.

## 1. Frobenius weights

Work on the closed bidisc in $y,k$ of radius $R=p^{1/(4d)}$.
Use the Gauss norm, the maximum of the coefficient absolute values
times $R$ to their total degrees, requiring these weighted values to
tend to zero. At nonnegative integer $y$ put

$$
W_0(y,k)=\prod_{1\le a\le py,\ p\nmid a}(1-pk/a)^{-d},\qquad
W_t=W_0\prod_{a=1}^t\left(\frac{pk+a-1-py}{pk+a}\right)^d
\quad(1\le t<p).
$$

For $T(n,k)=(-1)^{dk}\binom nk^d$ we have
$T(py,pk+t)=T(y,k)W_t(y,k)$ at integers $0\le k\le y$.
For $t=0$, the product of $1-pk/a$ over units $a$ up to $py$
is the product of $a-pk$ divided by the product of $a$ over the same
units. The negative terms contribute sign $(-1)^{(p-1)k}=1$, leaving
the unit parts of the factorials at $pk$ and $p(y-k)$ divided by
the unit part at $py$ (here omit multiples of $p$ entirely).
The omitted factors give exactly $\binom yk$ in the binomial ratio.
Use consecutive ratios for the other digits. The factor $(k-y)^d$
implements the upper cutoff when $t>0$.

These weights extend to the bidisc. Indeed the coefficient of
$k^a$ in $\log W_0$ is $(dp^a/a)\sum_{1\le l\le py,\ p\nmid l}l^{-a}$
for $a\ge1$. In the unit sum expand $(pq+u)^{-a}$ for $1\le u<p$
and sum over $0\le q<y$. The coefficient of $y^b$ for $b\ge1$
has valuation at least $b-1-\lfloor\log_p b\rfloor\ge(b-1)/2$.
This follows by summing falling factorials: degree $j$ in $q$
comes with $p^j$ and loses at most $\lfloor\log_p(j+1)\rfloor$
powers on summation; $j\ge b-1$. Since $a-v_p(a)\ge(a+1)/2$,
the logarithm coefficient at $k^a y^b$ has valuation at least
$(a+b)/2$. In the exponential, the loss from $l!$ is at most
$l/2$, with $l\le\min(a,b)$. Thus the coefficient of $W_0-1$
has valuation at least $\max(a,b)/2$ and at least one.
In particular $\|W_0-1\|\le p^{-1/2}$:
for total degree at most four use integrality and $R^4\le p^{1/2}$,
and for larger degrees use $\max(a,b)/2\ge(a+b)/4$.
Also $\|W_t\|\le p^{-d}R^d$ for $t>0$.

Set $f_i(y,k)=\sum_{t=0}^{p-1}(pk+t)^i W_t(y,k)$. Then

$$
\|f_i-(pk)^i\|\le p^{-i} R^i p^{-1/2},\qquad 0\le i\le d-2.
\tag{1}
$$

## 2. Reduction and its obstruction

Write $\mathcal D_y Q=k^d Q(y,k-1)-(k-y)^dQ(y,k)$.
The coefficient of $k^{j+d-1}$ in $\mathcal D_y k^j$ is $dy-j$,
and higher powers cancel. Descending in degree gives

$$
f=\sum_{l=0}^{d-2} A_l(y)k^l+\mathcal D_y Q+
\sum_{j\ge0}e_j k^{j+d-1} . \tag{2}
$$

For a polynomial, at degree $j+d-1$ split the current coefficient as
$g(y)=g(j/d)+(dy-j)q(y)$. Keep $e_j=g(j/d)$, subtract
$\mathcal D_y(q k^j)$ and continue. As $p\nmid d$,
$\|q\|\le\|g\|/R$ by division at the integral point $j/d$.
The subtracted term has norm at most $R^d\|q k^j\|$, bounded by
the current norm. Thus the linear reduction extends by continuity
from polynomials to the bidisc, with every displayed component bounded
by $\|f\|$ and $\|Q\|\le R^{-d}\|f\|$.

We now construct one obstruction functional per $j$. The delicate
point is that $y=j/d$ need not be an ordinary integer.

## 3. A Laurent kernel at fractional parameters

Define $B_y(w)$ by continuously extending the coefficients of

$$
B_y(w)=\prod_{a=0}^{y-1}(1-aw)^{-d}
$$

from nonnegative integers $y$ to $\mathbb Z_p$. Each coefficient
is a polynomial in $y$ over $\mathbb Q$: take the formal logarithm
and sum powers of $a$, then exponentiate. Each is integral on
$\mathbb Z_p$ by density. Thus the series converges for $|w|_p<1$.

Fix $j\ge0$ and henceforth put $y=j/d$. On $|k|_p>1$ define

$$
H(k)=k^{-j}B_y(1/k),\qquad K(k)=(k-y)^{-d}H(k).
$$

We have

$$
H(k+1)=H(k)\left(\frac{k+1-y}{k+1}\right)^d,\qquad
K(k+1)=K(k)\left(\frac{k-y}{k+1}\right)^d. \tag{3}
$$

For the first formula the coefficientwise identity
$B_y(w/(1+w))=(1+w)^{dy-d}(1+(1-y)w)^d B_y(w)$
holds by cancellation at nonnegative integers and polynomial
continuation in $y$. The second follows immediately.

Let $\Lambda_j(g)=[k^{-1}]K(k)g(k)$ on $1<|k|_p<R$.
Equivalently pair the coefficients of $g$ with the Laurent expansion
at infinity of $K$. This is continuous since $K$ has integral coefficients.
Its leading term is $k^{-j-d}$, so it kills degrees below $j+d-1$
and sends that degree to one. It kills $\mathcal D_y Q$ by (3) and
translation invariance of the inverse-first-power coefficient.
For polynomials this invariance follows by expanding each Laurent
monomial at infinity; then use continuity.

Consequently, if $\Lambda_j(f(j/d,\cdot))=0$ for every $j\ge0$,
all $e_j$ in (2) vanish. Otherwise choose the last $e_j$ of maximal
absolute value. Its equation would express it as a convergent sum
of strictly smaller terms, since all higher multipliers are integral.

## 4. Cancellation across the p discs

Introduce the exterior function

$$
G(z)=(z-py)^{-d}\prod_{s=0}^{p-1} H((z-s)/p)
$$

where $|z-s|_p>|p|_p$ for every digit $s$. Here and below one can
take annuli over the completed algebraic closure. Reindexing the product
and applying (3) at $(z+1-p)/p$ gives

$$
G(z+1)=G(z)\left(\frac{z-py}{z+1}\right)^d. \tag{4}
$$

On $1<|k|_p<R$ one has for a common nonzero constant $C$,

$$
G(pk+t)=C K(k) W_t(y,k),\qquad 0\le t<p. \tag{5}
$$

To prove this first put $t=0$. The first factor and the $s=0$
factor give $p^{-d}K(k)$. For $s\ne0$ divide each remaining factor
by its value at $k=0$. This ratio is

$$
(1-pk/s)^{-j}\frac{B_y(p/(pk-s))}{B_y(-p/s)} .
$$

Its product over $1\le s<p$ equals $W_0(y,k)$. Indeed replace
$j$ in this ratio by $dy$ and use the binomial series. For nonnegative
integral $y$ the product lists exactly the factors for $a=s+pl$,
$0\le l<y$. The identity extends by continuity on $\mathbb Z_p$
because $|pk|_p<1$, both arguments of $B_y$ have norm $1/p$, and
the denominators are units. This proves (5) at zero with
$C=p^{-d}\prod_{s=1}^{p-1} H(-s/p)$. Equation (4) gives all other digits.

For clarity, the sum over $s$ of the local coefficients of $(z-s)^{-1}$
in $z^iG(z)$ is zero for $0\le i\le d-2$. To see this without invoking
a residue theorem on analytic domains, truncate each $B_y$ at degree
$N$. The resulting rational function has poles only at the digits
and at $py$, the latter in the disc about zero. It decays at infinity
at least as fast as $z^{i-d-pj}$, hence at least quadratically.
On each annulus $1/p<|z-s|_p<1$ the inverse-first-power coefficient
is the sum of the ordinary residues in the enclosed disc, by partial
fractions. Their total is zero by the rational residue identity.
The truncated functions converge in the Laurent norm on any fixed
intermediate radius, so the same equality holds in the limit.

Taking $z=pk+t$ multiplies the local inverse-first-power coefficient
by $1/p$. Now (5) gives

$$
C\Lambda_j(f_i(y,\cdot))=\sum_{t=0}^{p-1}[k^{-1}](pk+t)^iG(pk+t)=0.
$$

This proves the required vanishing at **all** fractional parameters.

## 5. From reduction to interpolation

Write $A_{il}$ for the coefficients in (2) for $f_i$. Summing against
$T(n,k)$ kills $\mathcal D_n Q$ by shifting the first sum one place,
since $(k+1)^d T(n,k+1)=(k-n)^d T(n,k)$ and the endpoint factors vanish.
Splitting the sum at level $pn$ by its last digit therefore gives

$$
(pn)^iY_i(pn)=\sum_{l=0}^{d-2}A_{il}(n)n^lY_l(n).
$$

The series $f_i-(pk)^i$ has no terms of total degree below $i+1$.
Indeed $W_0-1$ has no constant term and the other weights contain
$(k-y)^d$. Also every term of $\mathcal D_y Q$ has total degree at
least $d$. Thus $y^l(A_{il}-p^i\delta_{il})$ is divisible by $y^{i+1}$.
Set

$$
\Theta_{il}(y)=p^{-i}y^{l-i} A_{il}(y).
$$

This matrix is analytic at zero with $\Theta(0)=I$. Applying the
reduction bound to (1) bounds the norm of $A_{il}-p^i\delta_{il}$
by $p^{-i}R^{i-l}p^{-1/2}$. Multiplication or exact division by $y$
scales the norm by $R$ or $R^{-1}$ respectively, so
$\|\Theta-I\|\le p^{-1/2}$ in the maximum entry norm.
The inverse exists by the geometric series and satisfies the same
bound on its difference from the identity.

Let $V_r$ be the column of $Y_i(mp^r)$. Its entries are integers,
since for $k>0$ one can absorb each factor $k/n$ into a separate
binomial coefficient to get $\binom{n-1}{k-1}$. As
$V_{r+1}=\Theta(mp^r)V_r$, the difference has norm at most
$p^{-r-1/2}$ by the zero constant term of $\Theta-I$.
Consequently $V_r$ has a limit $V_\infty$. Define

$$
\Phi_m(z)=\lim_{N\to\infty}
\Theta(mz)^{-1}\Theta(mpz)^{-1}\cdots
\Theta(mp^{N-1}z)^{-1}V_\infty.
$$

On the closed disc of radius $R$, factor number $a$ (starting at zero)
differs from the identity by at most $p^{-a-1/2}$. All partial products
have norm at most one, so the limit exists in the Gauss norm and
satisfies the claimed coefficient bound. At $z=p^r$, replacing
$V_\infty$ by $V_{r+N}$ changes the product by a quantity tending to
zero and gives exactly $V_r$ by cancellation. This proves the theorem.

## 6. Reproduce the finite checks

For the forward shift $E$ on $r$, every component of

$$
\prod_{b=0}^{h-1}(E-p^b)V_r
$$

is divisible by $p^{hr+h(h-1)/2+\lceil h/(4d)\rceil}$ for $h\ge1$.
Indeed the operator kills series terms of degree below $h$. For degree
$a\ge h$, each factor contributes valuation $b$, evaluation contributes
$ar$, and the coefficient contributes at least $\lceil a/(4d)\rceil$.

Run from the repository root with standard Python 3.10 or later.

```sh
python3 -B conjectures/fourth-powers/verify.py
python3 -B conjectures/fourth-powers/check_reduction.py
```

The [integer test](verify.py) checks 1,168 differences. The
[reduction test](check_reduction.py) checks 1,220 moment identities
modulo $p^{12}$ for $p\in\{3,5,7,11\}$ and $d\in\{3,4,6,8\}$
with $p\nmid d$. It also reports fractional parameters where individual
digit weights have nonzero remainders before summation. These finite
tests do not verify the analytic continuation or the infinite product.
