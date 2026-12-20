# Analytic interpolation of the Apéry numbers for ζ(2)

**Proof draft for independent review.** This addresses sequence $D$ in
[Roberto Blanco Gómez's conjecture on fifteen sporadic sequences](https://doi.org/10.5281/zenodo.23935071)
(see the [abstract and theorem statements](https://aixiv.online/abs/2611.01460)).
It uses his moment method and the same difference operator.
The issue identified there is genuine: reducing individual monomials
requires division at a dense set of exceptional parameters.
Here we reduce the **combined** weight for all residue classes.
At each exceptional parameter its obstruction is a sum of residues
of a single rational function, and that sum is zero.

## Statement

For $n\ge1$ define

$$
T(n,k)=\binom nk^2\binom{n+k}k,\qquad
D(n)=\sum_{k=0}^n T(n,k),\qquad
J(n)=\frac1n\sum_{k=0}^n kT(n,k).
$$

These are integers since $(k/n)\binom nk=\binom{n-1}{k-1}$ for $k>0$.
The first sequence starts $D(0)=1,D(1)=3,D(2)=19,D(3)=147$.

**Theorem.** For every odd prime $p$ and integer $m\ge1$ there are
two series $\Phi_m,\Psi_m$ over $\mathbb Q_p$ such that for all $r\ge0$,

$$
D(mp^r)=\Phi_m(p^r),\qquad J(mp^r)=\Psi_m(p^r).
$$

For either series $\sum c_i z^i$ we have $|c_i|_p\le p^{-i/8}$,
uniformly in $m$. In particular a single analytic function suffices
for $D$ on a disc of radius greater than one. There is no alternating
character required. This statement concerns one sequence of the fifteen.

## 1. Analytic weights

Use the closed disc of radius $R=p^{1/8}$ for each variable.
The norm of a series is the supremum of the absolute values of
its coefficients times $R$ to the total degree. We work in the completion
of the polynomials for this norm, so these weighted coefficients tend
to zero. Translation by an integer has norm at most one.

For nonnegative integral $y$ start with

$$
W_0(y,k)=\prod_{\substack{1\le i\le py\\p\nmid i}}
\frac{1+pk/i}{(1-pk/i)^2}.
$$

This extends to the bidisc and $\|W_0-1\|\le p^{-3/2}$.
Indeed its logarithm is

$$
\sum_{a\ge1}(2+(-1)^{a-1})\frac{(pk)^a}{a} H_a(y),
\quad H_a(y)=\sum_{\substack{1\le i\le py\\p\nmid i}}i^{-a}.
$$

Expand $(pq+u)^{-a}$ for $1\le u<p$, $0\le q<y$.
The term of degree $b$ in $q$ has coefficient divisible by $p^b$.
Summing $q^b$ gives a polynomial with zero constant and degree $b+1$,
losing at most $\lfloor\log_p(b+1)\rfloor$ powers of $p$ by expansion
in falling factorials (a falling factorial of order $j$ sums to the
one of order $j+1$ divided by $j+1$).
Thus the coefficient of $y^n$ has valuation at least
$n-1-\lfloor\log_p n\rfloor$ for $n\ge1$. For $a=n=1$ the bound
improves to one since the sum of the nonzero residues' inverses is
zero modulo an odd prime. Consequently each logarithm coefficient has
valuation minus $(a+n)/8$ at least $3/2$:
for $a=1,n=1$ use the improvement, for $a=1,n=2,3$ use the direct
bound, and for $a\ge2,n=1$ use $a-v_p(a)\ge2$ and
$a-v_p(a)\ge(a+1)/2$. In the remaining cases use
$n-1-\lfloor\log_p n\rfloor\ge(n-1)/2$ and
$a-v_p(a)\ge(a+1)/2$.
These estimates grow without bound with total degree. Exponentiation
preserves the claimed norm bound since $v_p(l!)\le l/2$.

For $1\le t<p$ put

$$
W_t=W_0\prod_{i=1}^t
\frac{(pk+i-1-py)^2(pk+i+py)}{(pk+i)^3}.
$$

All denominators are units on the bidisc. The factor at $i=1$
gives $\|W_t\|\le p^{-2}R^2$. For integers $0\le k\le y$,

$$
T(py,pk+t)=T(y,k)W_t(y,k)
$$

by canceling multiples of $p$ in the factorials at $t=0$, then taking
successive ratios. At $k=y,t>0$ the zero factor implements the cutoff.
Define $f_i(y,k)=\sum_{t=0}^{p-1}(pk+t)^i W_t(y,k)$ for $i=0,1$.
Then $\|f_0-1\|,\|f_1-pk\|\le p^{-3/2}$.

## 2. A division algorithm that retains the obstructions

Set

$$
\mathcal D_y Q=k^3 Q(y,k-1)-(k-y)^2(k+y+1)Q(y,k).
$$

The coefficient of $k^{j+2}$ in $\mathcal D_y k^j$ is $y-j-1$,
and higher powers cancel. For every polynomial $f$ we obtain

$$
f=A(y)+kB(y)+\mathcal D_y Q+\sum_{n\ge1}e_n k^{n+1},
\qquad e_n\in\mathbb Q_p. \tag{1}
$$

Indeed work downwards in $k$. At degree $n+1$ write the current
coefficient $g(y)$ as $g(n)+(y-n)q(y)$ and subtract
$\mathcal D_y(q(y)k^{n-1})$, retaining $e_n=g(n)$.
This algorithm is linear, and the four output norms, with $kB$ and
the whole obstruction series measured in the bidisc norm, are bounded
by $\|f\|$. In fact $\|q\|\le\|g\|/R$ by polynomial division, so
$\|q k^{n-1}\|\le\|f\|/R^3$ and $\|\mathcal D_y\|\le R^3$.
No step increases the norm. Therefore (1) extends by continuity to
all series on the bidisc, with the same bounds.

For an integer $n\ge1$ define the rational function

$$
R_n(k)=\frac{\prod_{i=1}^n(k+i)}{\prod_{i=0}^n(k-i)^2}.
$$

Let $\Lambda_n(g)$ be the sum of the residues of $R_n(k)g(k)$
at $0,1,\ldots,n$. Here residue means the coefficient of the inverse
first power in the local expansion. This functional is continuous on
our disc because it uses finitely many evaluations and first derivatives.
Since $R_n$ starts at $k^{-n-2}$ at infinity,
$\Lambda_n(k^j)=0$ for $j\le n$ and $\Lambda_n(k^{n+1})=1$.
Also $\Lambda_n(\mathcal D_n Q)=0$: the ratio
$R_n(k+1)/R_n(k)=(k-n)^2(k+n+1)/(k+1)^3$
makes the two terms translates, with no leftover boundary residue
because $k^3$ and $(k-n)^2$ cancel the respective endpoint poles.
Equivalently check on polynomials and pass to the norm limit.

It follows from (1), evaluated at $y=n$, that if
$\Lambda_n(f(n,\cdot))=0$ for **every** positive integer $n$, then
all $e_n$ vanish. Indeed the equations give
$e_n=-\sum_{l>n}e_l\Lambda_n(k^{l+1})$. The multipliers are integers,
being coefficients in the expansion of $R_n$ at infinity. If some
$e_n$ were nonzero, take the last one of maximal absolute value,
which exists since $e_l\to0$. Its equation would be impossible.

## 3. The residue cancellation

For fixed $y=n\ge1$ we have the rational identity

$$
R_n(k)W_t(n,k)=\frac{p^2(pn)!}{n!}R_{pn}(pk+t).
\tag{2}
$$

At $t=0$ separate multiples of $p$ in the numerator and denominator
of $R_{pn}(pk)$, extracting the constant factors from the remaining
terms. The ratio in Section 2 proves the other cases by induction.
For each $t$, the residues on the left at $0,\ldots,n$ correspond
on the right to the poles numbered $t,p+t,\ldots$ up to $pn$,
with the common change-of-variable factor $1/p$. Thus

$$
\Lambda_n(f_i(n,\cdot))=\frac{p(pn)!}{n!}
 \sum_{a=0}^{pn}\operatorname{Res}_{z=a} z^i R_{pn}(z)=0
\qquad(i=0,1).
$$

The last equality follows from decay at infinity of order at least two.
Each pole is included exactly once. No individual residue class has
to vanish by itself. This removes **all** the obstructions in (1).

## 4. Removing the apparent singularity at zero

Denote the first two coefficients in the reduction of $f_i$ by
$A_i,B_i$. Summation against $T(y,k)$ kills $\mathcal D_y Q$ for
positive integral $y$: shift the first term by one using the consecutive
ratio of $T$, with both endpoint terms zero. Consequently

$$
\binom{D(py)}{J(py)}
=\Theta(y)\binom{D(y)}{J(y)},\qquad
\Theta(y)=\begin{pmatrix}
A_0(y)&y B_0(y)\\
A_1(y)/(py)&B_1(y)/p
\end{pmatrix}. \tag{3}
$$

The identity holds on integers, and the matrix extends to the whole
disc. Indeed at $k=0$ every $W_t$ for $t>0$ contains $y^2$ and
$W_0=1$. The constant in $k$ of $\mathcal D_y Q$ is
$-y^2(y+1)Q(y,0)$. Hence $A_0-1,A_1$ are divisible by $y^2$.
At $y=0$ we have $W_0=1$ and $W_t$ divisible by $k^2$ for $t>0$.
Also $\mathcal D_0 Q$ is divisible by $k^2$. Thus
$B_0(0)=0$, $B_1(0)=p$, and $\Theta(0)=I$.

By the norm bounds in Sections 1–2,
$\|A_0-1\|,\|kB_0\|,\|A_1\|,\|k(B_1-p)\|\le p^{-3/2}$.
Dividing a series with zero constant by $y$ reduces its norm by $R$.
Therefore $\|\Theta-I\|\le p^{-1/2}<1$, and $\Theta$ has an analytic
inverse on the disc with norm at most one.

## 5. Constructing the interpolants

Write $Y_r=(D(mp^r),J(mp^r))^{\mathsf T}$.
Since $\Theta(0)=I$, (3) implies $Y_{r+1}-Y_r\to0$.
The entries are integral and the field is complete and ultrametric,
so $Y_r$ converges to an integral column $Y_\infty$.
Define

$$
\binom{\Phi_m(z)}{\Psi_m(z)}
=\Theta(mz)^{-1}\Theta(mpz)^{-1}\Theta(mp^2z)^{-1}\cdots Y_\infty.
$$

The factors approach the identity in the disc norm (the deviation
after scaling by $p^j$ is at most $p^{-j-1/2}$), so this ordered
product converges and has norm at most one, independently of $m$.
At $z=p^r$ the product recovers $Y_r$ by iterating (3) backwards.
The asserted coefficient bound follows from $R=p^{1/8}$.

## 6. Verification

For either coordinate $Y_r$, let $E$ shift $r$ forward by one.
The theorem gives for every $d\ge1$ and $r\ge0$

$$
\left(\prod_{i=0}^{d-1}(E-p^i)\right)Y_r
\equiv0\pmod{p^{rd+d(d-1)/2+\lceil d/8\rceil}}.
$$

The operator kills all degrees below $d$ and on every higher degree
the factors have valuations $0,1,\ldots,d-1$. Run from the repository root:

~~~sh
python3 -B conjectures/apery-zeta-two/verify.py
~~~

The [checker](verify.py) tests (2) at a rational point, computes the
residue sums by exact fractions and checks the displayed congruences
on both coordinates using direct integer recurrences. These tests are
independent of the analytic reduction. The proof for all indices is
in Sections 1–5 above. This is not a Lean verification.

A separate [reduction checker](check_reduction.py) constructs both
weights modulo $p^{10}$, performs polynomial division as in Section 2
and checks that all obstruction coefficients vanish after summation
although some individual classes have nonzero obstructions. It tests
the resulting two rows on the first 30 positive inputs for each prime.

~~~sh
python3 -B conjectures/apery-zeta-two/check_reduction.py
~~~

For the truncation in that checker the coefficient of $y^n k^a$
in $W_0$ has valuation at least $\max(n,a)/2$. Indeed the logarithm
bound before subtracting the radius contribution is at least
$(a+n)/2$ for $a,n\ge1$. Dividing a product of $l$ such terms by
$l!$ loses at most $l/2$, with $l\le\min(a,n)$.
The rational factors for other classes preserve the bound.
This permits reconstruction by forward differences in $y$ with
extra precision for factorial denominators. The checker keeps powers
of $k$ through twice the precision before forming the moments.

## Scope and sources

- [OEIS A005258](https://oeis.org/A005258) identifies the sequence.
- [Blanco Gómez, sporadic sequences](https://aixiv.online/abs/2611.01460)
  supplies the conjecture and the obstruction for the first representation
  of $D$. The proof here uses the combined Frobenius weights. It does
  not invert the reduction on arbitrary monomials at a singular parameter.
- [The subsequent seven-sequence paper](https://aixiv.online/abs/2611.01458)
  includes the other Apéry sequence attached to $\zeta(3)$.
