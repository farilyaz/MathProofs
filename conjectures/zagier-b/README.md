# Signed analytic interpolation for Zagier’s sequence B

**Proof draft for review.** We address the $B$ case of
[Blanco Gómez’s conjecture on fifteen sporadic sequences](https://aixiv.online/abs/2611.01460).
The [paper](https://doi.org/10.5281/zenodo.23935071) gives the summand,
identifies the exceptional parameters $y=j+1$ in moment reduction and
predicts the character numerically. The [known supercongruences](https://doi.org/10.1080/10586458.2021.1982080)
compare adjacent levels. Here we seek analytic functions on the whole tower.

## Statement

For $n\ge1$ set

$$
T(n,k)=(-1)^k3^{n-3k}\frac{n!}{k!^3(n-3k)!},\qquad
V(n)=\sum_{0\le3k\le n} T(n,k)
\begin{pmatrix}1\\(n-3k)/n\end{pmatrix}.
$$

The first component is Zagier's $B_n$. Both are integers since the
second replaces $\binom n{3k}$ in the summand by $\binom{n-1}{3k}$.

For each prime $p\ge5$, write $\chi=1$ if $p\equiv1\pmod3$ and
$\chi=-1$ otherwise. For every $m\ge1$ there are two vector series
over $\mathbb Z_p$ such that

$$
V(mp^r)=\Phi_m(p^r)+\chi^r\Psi_m(p^r)\qquad(r\ge0).
$$

Their Gauss norms on a closed disc of radius $R>1$ depending only on
$p$ are at most one. If $\chi=1$ we may take $\Psi_m=0$.
For $p=5,m=1$ the first component actually requires the sign (Section 6).

## 1. Splitting into digits

Let $U(x)$ be the product of the units from 1 to $px$ divided by
$((p-1)!)^x$ at nonnegative integers. For $0\le t<p$ put

$$
W_0=(3^{p-1})^{y-3k}\frac{U(y)}{U(k)^3 U(y-3k)},\qquad
W_t=W_0\frac{(-1)^t}{27^t}
\frac{\prod_{a=0}^{3t-1}(p(y-3k)-a)}{\prod_{a=1}^t(pk+a)^3}.
$$

The empty products agree with the first formula. Separating multiples
of $p$ in the factorials and then taking consecutive ratios gives
$T(py,pk+t)=T(y,k)W_t$ on the coarse support, with zero beyond the
fine cutoff. Write

$$
f=\sum_t W_t,\qquad g=\sum_t(y-3k-3t/p) W_t.
$$

These are integral series on the unit bidisc, converging on a larger
closed bidisc. Indeed expand the logarithm of $U(x)$ as in
[the unit block calculation](../cooper-s7/README.md#3-polynomial-reduction-and-convergence).
For $p\ge5$ the layer from power $j\ge1$ has degree at most $2j$
and coefficient valuation at least
$j-v_p(j)-\lfloor\log_p(j+1)\rfloor\ge j/2$.
Exponentiating costs at most $j/4$ in layer $j$. The power of
$3^{p-1}$ is analytic by the same exponential estimate. All
denominators in the digit products expand geometrically, and for
$t>0$ the numerator contains $p(y-3k)$. Hence modulo $p$,

$$
f\equiv1,\qquad g\equiv c(y-3k)
$$

for a constant $c$, since the other factors reduce to constants.
Also the linear part of $g$ is exactly a scalar multiple of $y-3k$.

## 2. Reduction

Put $a_i=(y-i)/3$ for $i=0,1,2$, and let

$$
N_y(k)=\prod_i(k-a_i),\qquad
\mathcal D Q=k^3Q(y,k-1)-N_y(k)Q(y,k).
$$

Summation against $T$ kills this difference by the consecutive ratio
and the zeros at the endpoints. The leading term of $\mathcal D k^j$
is $(y-1-j)k^{j+2}$. As in the
[fourth-power reduction](../fourth-powers/README.md#2-reduction-and-its-obstruction)
split the coefficient of $k^{j+2}$ into its value at $y=j+1$ and
a multiple of $y-1-j$, subtract the corresponding difference and descend.
This gives for $u=f,g$

$$
u=P_u(y,k)+\mathcal D Q_u+\sum_{j\ge0} e_j k^{j+2},\qquad
\deg_k P_u\le1 .
$$

For completeness, in the Gauss norm of radius $R>1$ division after
subtracting the value at $j+1$ costs a factor at most $1/R$.
The difference operator has norm at most $R^3$. Together with the
drop of two in $k$ degree, each step is nonexpanding. This works
also at radius one, preserves integrality and extends from polynomials
by continuity. In particular $e_j\to0$.

## 3. The exterior product

For $b\in\mathbb Z_p$ use the coefficientwise continuation

$$
F_b(w)=\prod_{0\le l<b}(1-lw)^{-1}
$$

from nonnegative integers. Each coefficient is polynomial in $b$ by
formal logarithms and power summation, hence integral on $\mathbb Z_p$
by density. The series converges for $|w|_p<1$. For negative integer
$b$ the recurrence gives the reverse product over $b\le l<0$.

Fix an ordinary integer $y\ge0$. Define

$$
K_y(k)=k^{-y-2}\prod_i F_{1+a_i}(1/k).
$$

It has integral Laurent coefficients and
$K_y(k+1)/K_y(k)=N_y(k)/(k+1)^3$ by telescoping. Indeed approximate
the $a_i$ by ordinary integers keeping their sum $y-1$ fixed, allowing
negative lengths. The total power stays fixed and the series converge
on every fixed radius $|k|_p>1$.

Now set $A_i=(py-i)/3$, let $d_i$ be its least residue modulo $p$
and $q_i=(A_i-d_i)/p$. The integers $(i+3d_i)/p$ permute $0,1,2$,
so the $q_i$ permute the $a_i$. For $0\le s<p$ write

$$
b_{is}=q_i+\mathbf1_{s\le d_i},\qquad b_s=\sum_i b_{is}.
$$

Each $b_s$ is an ordinary integer. Define on $|z-s|_p>1/p$ for
every digit $s$

$$
G(z)=\prod_{s=0}^{p-1}(z-s)^{-b_s}
\prod_{s=0}^{p-1}\prod_i F_{b_{is}}(p/(z-s)).
$$

Then $G(z+1)/G(z)=N_{py}(z)/(z+1)^3$. For integer $q_i$ with
fixed sum this is just the product of reciprocal factors $z-l$ for
$0\le l\le pq_i+d_i$ in each of three lists, split by the residue
of $l$, using reverse products for negative lengths. Shifting telescopes.
Approximate the $q_i$ with the same fixed sum as before. All exponents
$b_s$ remain fixed, which justifies passage to the limit. At infinity
$G$ starts with $z^{-py-2}$ since $\sum_s b_s=py+2$.

On $1<|k|_p<R$ with $R<p$ sufficiently close to one we have

$$
G(pk+t)=C_y K_y(k)W_t(y,k)
$$

for a common nonzero constant. Indeed the $s=0$ factor at $pk$ is
$p^{-y-2}K_y(k)$ and all other factors are analytic units on the
$k$ disc. Divide their product times $p^{-y-2}$ by $W_0$.
This analytic function is periodic of period one. To see this, the
ratio of consecutive $W_0$ values is

$$
\frac{W_0(y,k+1)}{W_0(y,k)}
=\frac{\prod_{t=0}^{p-1}\bigl(N_{py}(pk+t)/(pk+t+1)^3\bigr)}
{N_y(k)/(k+1)^3}.
$$

This follows by multiplying the factorial ratios for $3(k+1)\le y$,
then clearing denominators and extending by density of such integer
pairs in $\mathbb Z_p^2$. Combining with the two shift identities
proves periodicity on the annulus, hence on the disc by uniqueness.
An analytic function constant on the nonnegative integers is constant
on the disc. Shifting by $t$ now gives the assertion.

## 4. Residues and the sign

Write $\Lambda_y(u)=[k^{-1}]K_y(k)u(y,k)$. The shift identity for
$K_y$ and translation invariance of the Laurent residue give
$\Lambda_y(\mathcal D Q)=0$ (first for polynomials, then by continuity).
For a linear polynomial $P$ we have

$$
C_y\Lambda_y\left(\sum_t P(pk+t)W_t\right)
=\frac1p[z^{-1}]_\infty P(z)G(z).
$$

Here the right side uses the Laurent coefficient at infinity without
a minus sign. Truncate all $F$ factors in $G$. The rational function
has poles only at the digits, so its local residues sum to that
coefficient by partial fractions. Substitution $z=pk+t$ divides a
local residue by $p$. The truncations converge in Laurent norm on
fixed intermediate radii $1/p<|z-t|_p<1$, proving the formula.

For $y\ge1$ the right side vanishes for both $P=1$ and $P=y-3z/p$.
At $y=j+1$ the functional kills powers below $k^{j+2}$ and sends
that monomial to one. Thus all $e_j$ vanish for both reductions.
Otherwise the last one of maximum absolute value would be expressed
as a sum of strictly smaller terms with integral multipliers.

At $y=0$ the residue at infinity for $P=-3z/p$ is $-3/p$. We need
the exact constant $C_0$. Since $W_0(0,0)=1$, it is $p^{-2}$ times
the product of all nonzero digit factors evaluated at zero.
The three residues $d_i$ are $0,l,p-1-l$ with $l=\lfloor p/3\rfloor$.
The index $i=0$ has length zero for $s>0$. The other two lengths
at $s$ match their negatives at $p-s$ after swapping indices, since
their $q_i$ sum to $-1$. The identity

$$
F_b(w) F_{-b}(-w/(1+w))=(1+w)^{-b}
$$

follows by cancellation for nonnegative integers and by continuity.
Taking $w=-p/s$ shows that the paired factors, including
$(-s)^{-b_s}(s-p)^{b_s}$, multiply to $(-1)^{b_s}$.
For $1\le s\le(p-1)/2$ the integer $b_s$ is one through $l$ and
zero afterwards. Therefore

$$
C_0=p^{-2}(-1)^l=p^{-2}\chi,\qquad
\Lambda_0(g)=-3\chi .
$$

## 5. Matrix and interpolation

Expand each $P_u$ in the basis $1,y-3k$. In the first row multiply
the second coefficient by $y$, and in the second row divide the first
coefficient by $y$. This gives the transfer matrix $H$ for
$V(py)=H(y)V(y)$ by the digit identity. To justify the division,
$g$ has zero constant and linear part proportional to $y-3k$.
The same is true of $\mathcal D Q$ since $N_y$ contains $k-y/3$.
Hence the first coefficient of $P_g$ is divisible by $y^2$.

At zero, $P_f(0,0)=1$. Also $K_0$ starts with $k^{-2}$, so
$\Lambda_0(g)$ is precisely the slope of $P_g(0,k)$.
It follows that $H(0)=J=\operatorname{diag}(1,\chi)$.
The congruences in Section 1 survive reduction because the displayed
polynomials already have degree at most one. Consequently
$H\equiv J\pmod p$, including after exact division by $y$.

Shrink $R>1$ so that $\|H-J\|_R<1$. Both $H$ and its inverse have
norm at most one. Put $V_r=V(mp^r)$. The vectors $J^{-r}V_r$
converge to some integral $v$ since successive differences have norm
at most $p^{-r}$. Also the ordered products

$$
L(z)=\lim_{b\to\infty}H(mz)^{-1}\cdots H(mp^{b-1}z)^{-1}J^b
$$

converge in Gauss norm, since the added inverse times $J$ differs
from the identity by at most $p^{-b}$. At $z=p^r$ this gives
$V_r=L(p^r)J^r v$ by replacing $v$ in the finite product by
$J^{-(r+b)}V_{r+b}$ and canceling. Split $v$ into its two coordinates
to get the asserted series. In particular $L(0)=I$.

## 6. The sign is necessary at five

No single power series centered at zero interpolates $B_{5^r}$ even
for all sufficiently large $r$. To prove this, suppose such a series
exists. On even $r$ it agrees with the first component of $\Phi_1+\Psi_1$
and on odd $r$ with that of $\Phi_1-\Psi_1$. Both sets accumulate at
zero, so uniqueness forces the first component of $\Psi_1$ to vanish.
Thus the unsigned series from Section 5 must work at **every** level
and have all positive degree coefficients divisible by 5.

Let $E$ shift the level forward by one. At level $r=2$ the operator
$(E-1)(E-5)(E-25)$ kills degrees zero through two. For each degree
$a\ge3$ the evaluation contributes $2a$ powers of 5, the factors
contribute $0+1+2$, and the coefficient contributes at least one.
The result must therefore vanish modulo $5^{10}$.

But the defining finite sums at $r=2,3,4,5$ give respectively

$$
8\,975\,953,\quad 8\,397\,828,\quad
3\,319\,703,\quad 3\,319\,703\pmod{5^{10}} .
$$

Applying the operator gives $1\,953\,125=5^9$ modulo $5^{10}$,
a contradiction. The checker also reproduces the four integers before
modular reduction via the recurrence with $B_0=1,B_1=3$ and
$n^2B_n=(9n(n-1)+3)B_{n-1}-27(n-1)^2B_{n-2}$.
The finite obstruction uses the analytic bound proved above. By itself
a finite list of values can always be interpolated by a polynomial.

## Replay

Run [the integer checks](verify.py) from the repository root.

```sh
python3 -B conjectures/zagier-b/verify.py
```

The script compares 100 vectors to direct sums, approximates $p^2 C_0$
modulo $p^4$ by integral lengths at six primes, and checks 156 signed
differences. Integral approximations of lengths modulo $p^4$ suffice
since only the first three nonconstant coefficients of $F_b$ contribute
and these have denominators prime to $p\ge5$ by power summation.
For coordinate $i$ and forward shift $E$ the tested operator is

$$
(E-J_{ii})\prod_{a=1}^{h-1}(E^2-p^{2a}).
$$

It kills the constant contribution and degrees below $h$. At level $r$
the result is divisible by $p^{hr+h(h-1)+1}$ since every positive
degree coefficient is in $p\mathbb Z_p$. The checks sample consequences
of the argument and do not certify the analytic steps.
