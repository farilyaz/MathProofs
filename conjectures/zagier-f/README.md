# Signed analytic interpolation for Zagier’s sequence F

**Proof draft for review.** The $F$ case of
[Blanco Gómez’s conjecture](https://aixiv.online/abs/2611.01460)
is a binomial transform of the Franel numbers. The inner sum prevents
direct application of the single-sum criterion in the
[source paper](https://doi.org/10.5281/zenodo.23935071).
We keep two inner moments and pair the transforms giving $F$ and $C$.
Their two unknown factors have a fixed product. A calculation with
central binomial coefficients determines the factor for $C$, hence both.

## Claim

Let $p\ge5$ be prime and $\chi=1$ if $p\equiv1\pmod3$, $-1$ otherwise.
For $u=F,C$, every $m\ge1$ and every $r\ge0$ we have

$$
\begin{pmatrix}u(mp^r)\\u(mp^r-1)\end{pmatrix}
=\Phi_m(p^r)+\chi^r\Psi_m(p^r)
$$

with vector power series over $\mathbb Z_p$ of Gauss norm at most one
on a common closed disc of radius $R>1$ depending only on $p$.
The first coordinate of $\Psi_m(0)$ and second of $\Phi_m(0)$ may
be taken zero. For $F(5^r)$ the sign is indispensable (Section 8).
The original paper already gives signed interpolation for $C$.

## 1. Two transforms

Put $f_n=\sum_j\binom nj^3$ and $a(k)=7k(k+1)+2$. Write
$g_k=k^2 f_{k-1}$ with $g_0=0$. The Franel recurrence reads

$$
v(k+1)=A(k)v(k),\qquad
v(k)=\binom{f_k}{g_k},\qquad
A(k)=\begin{pmatrix}a(k)/(k+1)^2&8/(k+1)^2\\ (k+1)^2&0\end{pmatrix}.
$$

One check is to multiply
$x^2 f_x-a(x-1)f_{x-1}-8(x-1)^2 f_{x-2}$ by $x^3(x-1)$ for $x\ge2$.
After factoring out $\binom xj^3$ the summand becomes
$(x-j)^3 Q(j+1)-j^3 Q(j)$, where
$Q(j)=4j^3+(6-18x)j^2+(27x^2-15x)j-14x^3+10x^2$.
The sum telescopes and $f_0=1,f_1=2$.

Use $(\alpha,d,u)=(8,8,F)$ or $(-1,1,C)$ and put

$$
T(y,k)=d^y(-1/\alpha)^k\binom yk,\qquad
u(y)=\sum_k T(y,k) f_k .
$$

For $C$ this is also $\sum_k\binom yk^2\binom{2k}k$.
Indeed $f_k$ is the constant term of
$((1+x)(1+z)(1+1/(xz)))^k$. Adding one to the base gives
$(1+x+xz)(1+1/x+1/(xz))$, whose powers give the latter sum by
multinomial expansion and Vandermonde.

The recurrence for $u$ is

$$
(n+1)^2u(n+1)=(A_* n(n+1)+B_*)u(n)-C_* n^2u(n-1)
$$

where the triples $(A_*,B_*,C_*)$ are $(17,6,72)$ and $(10,3,9)$,
respectively. To verify, with $D=t\partial_t$ the Franel generating
function $Y$ satisfies
$[D^2-t(7D(D+1)+2)-8t^2(D+1)^2]Y=0$.
Substitute $U(t)=(1-dt)^{-1}Y(-dt/(\alpha(1-dt)))$ and apply the
chain rule. The resulting operator on $U$ is
$D^2-t(A_*D(D+1)+B_*)+C_*t^2(D+1)^2$.

## 2. Inner Frobenius matrix

We give details to specify the normalization of the Franel method
used in [Blanco Gómez’s paper](https://aixiv.online/abs/2611.01460).
All series below converge on some closed disc or bidisc of radius
greater than one, decreased finitely many times as needed.

There is a matrix $H(k)$ with $v(pk)=H(k)v(k)$, integral coefficients,
first row congruent to $(1,0)$ modulo $p$, and
$H(0)=\operatorname{diag}(1,p^2)$. Here is a construction.
Split the inner index as $pl+s$, $0\le s<p$. The ratio of the fine
binomial cube to $\binom kl^3$ is

$$
W_s=\left(\frac{U(k)}{U(l)U(k-l)}
\prod_{i=0}^{s-1}\frac{p(k-l)-i}{pl+i+1}\right)^3,
$$

where $U$ now denotes the normalized unit factorial from
[the unit block expansion](../zagier-b/README.md#1-splitting-into-digits).
That expansion gives integral coefficients, $W_0\equiv1\pmod p$,
and $W_s$ divisible by $p^3(k-l)^3$ for $s>0$.

Reduce $\sum W_s$ and $\sum(pl+s)^2W_s$ in $l$ modulo
$l^3 Q(l-1)-(k-l)^3Q(l)$, which sums to zero. The leading divisor is
2, so ordinary descending reduction is nonexpanding in Gauss norm
and leaves degrees at most two. The first moment is $kf_k/2$ by
symmetry. If $M_2$ is the second, symmetry of the third gives
$g_k=3M_2/2-k^2 f_k/4$ by absorbing $(k-l)^3$ into the binomial cube.
These rules give $H$. At $k=0$ all differences are divisible by $l^3$,
so the two remainders there are $1,p^2l^2$ since $U(l)U(-l)=1$
by reflection. This proves the assertions.

For $0\le t<p$ define $H_t(k)=A(pk+t-1)\cdots A(pk)H(k)$, with
$H_0=H$. These are integral analytic matrices whose first rows
reduce modulo $p$ to $(f_t,0)$ since the second row of $H$ is
divisible by $p^2$. We also have

$$
H(k+1)A(k)=A(pk+p-1)\cdots A(pk)H(k).
\tag{1}
$$

Indeed after clearing poles the difference kills $v(k)$ at all
nonnegative integers. No nonzero analytic row can do this. Absorb
$k^2$ into its second entry and divide out the common order at zero.
At $k=mp^r$ for $m=1,2$, the columns $(f_k,f_{k-1})$ reduce modulo
$p$ to $(f_m,f_{m-1})$ by Lucas and $f_{p-1}\equiv1$. Their determinant
is $-6$, a unit. Applying the row at these two arguments and taking
$r\to\infty$ forces its value at zero to be zero, a contradiction.
Consequently, by determinants and $\det A=-8$,

$$
\det H(k)=p^2((-8)^{p-1})^k .
\tag{2}
$$

The quotient is one-periodic, hence constant by continuity and density.
Powers with base in $1+p\mathbb Z_p$ always use the analytic branch.

## 3. Two exterior solutions

For each $\alpha$ define the reciprocal factorial series

$$
K_\alpha(z)=\sum_{j\ge0}\frac{u(j)}{9^j}
\frac{j!}{(z+1)\cdots(z+j+1)}.
$$

It converges wherever $|z-s|_p>1/p$ for every digit $s$, uniformly
on closed subdomains bounded away from those discs. At most
$\lceil(j+1)/p\rceil$ denominator factors can have norm below one
and $v_p(j!)=j/(p-1)+O(\log(j+2))$. At infinity its leading term
is $1/z$. It satisfies

$$
\alpha(z+1)^2K_\alpha(z+1)-a(z)K_\alpha(z)
-(8/\alpha)z^2K_\alpha(z-1)=0 .
\tag{3}
$$

To check this let $\rho(x)=\sum_{j\ge0}u(j)((1-x)/9)^j$.
The recurrence in Section 1, expanded at $x=1$, says exactly

$$
[x(\alpha x^2-7x-8/\alpha)\rho']'+(\alpha x-2)\rho=0 .
$$

Apply the formal integral against $x^z$, meaning on polynomials the
rational function sending $(1-x)^j$ to the factorial fraction above.
For polynomial truncations integrate twice by parts first at integers
$z\ge2$, then use rational identity. Boundary terms vanish as the
leading polynomial vanishes at both endpoints. The adjoint acting on
$x^z$ gives the three terms of (3). The truncated differential equation
has only terms of degrees at least the truncation index minus one in
$1-x$, with bounded integral coefficients and bounded number of terms.
Their integrals tend to zero by the same factorial estimate.

Set $w_\alpha(z)=(K_\alpha(z),z^2 K_\alpha(z-1)/\alpha)^t$.
Then $A(z)w_\alpha(z)=\alpha w_\alpha(z+1)$.
The determinant of the two columns $w_8,w_{-1}$ is a nonzero constant
on the exterior domain. Indeed it is periodic by (3), hence constant
on $|z|_p>1$ by its Laurent expansion, with value $-1-1/8$ at infinity.
On each digit annulus periodicity by $p$ makes the derivative zero
by taking difference quotients with shifts $p^n$, so all nonconstant
Laurent coefficients vanish. To identify the constants, truncate both
series. The rational determinants are bounded at infinity with the same
constant there. Their partial fractions consist of this constant and
the negative Laurent parts at the digits. The latter tend to zero in
Laurent norm on a fixed radius between $1/p$ and 1 around each digit,
hence also at every other digit annulus. This proves the assertion.

## 4. Two constants with a fixed product

On $1<|k|_p<R<p$ write $H(k)w_\alpha(k)$ in the basis
$w_\beta(pk)$ for $\beta=8,-1$. By (1) its coefficient $b_\beta$
satisfies $b_\beta(k+1)=(\beta^p/\alpha)b_\beta(k)$.
For $\beta\ne\alpha$ the multiplier differs from 1 by a unit.
On each radius $r>1$, translation by one minus the identity has
operator norm at most $1/r$ by expanding Laurent monomials. Hence
this coefficient vanishes. In the other case divide by
$(\alpha^{p-1})^k$ and use periodicity as above. Thus

$$
H_t(k)w_\alpha(k)=\lambda_\alpha
(\alpha^{p-1})^k\alpha^t w_\alpha(pk+t),
\qquad \lambda_8\lambda_{-1}=p^2,
\tag{4}
$$

the product following by (2) and the constant determinant.
We will determine both constants without assuming the predicted sign.

## 5. Outer reduction

Write $Y(y)$ for the column of sums against $T(y,k)f_k$ of $1,k/y$.
Its coordinates are integral, with $Y_0=u(y)$ and
$Y_0-Y_1=d\,u(y-1)$. Split the fine index as $pk+t$. The outer
weight ratio $B_t=T(py,pk+t)/T(y,k)$ extends as

$$
B_t=(d^{p-1})^y(\alpha^{p-1})^{-k}
\frac{U(y)}{U(k)U(y-k)}(-1/\alpha)^t
\prod_{i=0}^{t-1}\frac{p(y-k)-i}{pk+i+1}.
$$

For $i=0,1$ take the first row of
$\sum_t(k+t/p)^i B_t H_t(k)$ and denote it by $(b_i,c_i)$.
These rows are integral since $p(y-k)$ occurs for $t>0$.
Inside the sum replace the row by a scalar multiplying $f_k$,

$$
P_i=b_i+(k-y)(k+1)c_i(y,k+1)/\alpha .
$$

This follows by shifting the $g_k$ term. Modulo $p$, $P_0\equiv1$
and $P_1\equiv k+c(k-y)$ for a constant $c$ by Section 2.
Also the linear part of $P_1$ is exactly $k$ plus a multiple of
$k-y$ because $H(0)_{11}=1$ in one-based indexing.

The following operator has zero sum against $T(y,k)f_k$ by shifting
the Franel recurrence and then eliminating $g_k$ as above.

$$
\mathcal D Q=k^3Q(k-1)-\frac{(k-y)a(k)}\alpha Q(k)
-\frac8{\alpha^2}(k-y)(k+1-y)(k+1)Q(k+1).
$$

Its leading term on $k^j$ is
$(1+8/\alpha^2)(y-1-j)k^{j+2}$ with unit prefactor.
Use [descending reduction](../zagier-b/README.md#2-reduction):
split each current coefficient at $y=j+1$ and divide the difference
by the leading multiplier. This yields

$$
P_i=A_i(y)+D_i(y)k+\mathcal D Q_i+\sum_{j\ge0}e_{ij}k^{j+2}.
$$

It is nonexpanding at radius one and at $R>1$ because the operator
has norm at most $R^3$, division costs $1/R$, and degree drops by two.
In particular the reduction extends by continuity and $e_{ij}\to0$.

## 6. Cancellation at all exceptional parameters

For ordinary integers $y\ge0$ put
$L_y(k)=1/\prod_{j=0}^y(k-j)$ and define
$\Lambda_y(P)=[k^{-1}]L_y(k)K_\alpha(k)P(k)$ on the outer annulus.
This functional kills $\mathcal D Q$ by (3), the ratio
$L_y(k+1)/L_y(k)=(k-y)/(k+1)$ and translation invariance of the
Laurent residue. The elimination of $c_i$ in Section 5 likewise works
inside this residue, with $w_\alpha$ in place of $v$, since its second
entry is $k^2 K_\alpha(k-1)/\alpha$.

Separating the multiples of $p$ in $L_{py}$ gives

$$
L_y(k)B_t(k)(\alpha^{p-1})^k\alpha^t
=J_y L_{py}(pk+t),\qquad
J_y=p^{y+1}(d^{p-1})^y\prod_{1\le a\le py,\ p\nmid a}(-a).
$$

Indeed $U(y)/(U(k)U(y-k))=\prod_{1\le a\le py,\ p\nmid a}(1-pk/a)^{-1}$
by the unit block recurrence, including its backward extension.
The other digits follow by consecutive ratios. Hence (4) gives

$$
\Lambda_y(P_i)=
\frac{J_y\lambda_\alpha}{p^{i+1}}
[z^{-1}]_\infty z^i L_{py}(z)K_\alpha(z).
$$

To see this truncate the factorial series. All rational poles lie in
the digit discs, so the sum of the local residues is the coefficient
at infinity by partial fractions. The factor $1/p$ comes from
$z=pk+t$ and $p^{-i}$ from the normalized moment. Pass to the limit
by Section 3.

For $y\ge1$ this coefficient is zero for both rows. At $y=j+1$ the
functional kills degrees below $j+2$ and maps that monomial to one.
All higher multipliers are integral by the expansion at infinity.
Thus all $e_{ij}$ vanish, since otherwise the last of maximum absolute
value would be a sum of strictly smaller terms. At $y=0,i=1$ the
coefficient at infinity is one and $J_0=p$. Consequently
$D_1(0)=\Lambda_0(P_1)=\lambda_\alpha/p$.

## 7. Determining the signs

By Section 5, $A_1(0)=0$ and $A_1'(0)+D_1(0)=1$ since the linear
part of every difference is a multiple of $k-y$. Therefore the
analytic matrix taking $Y(y)$ to $Y(py)$ has rows
$(A_0,yD_0),(A_1/y,D_1)$. In coordinates $(u(y),u(y-1))$ its
conjugate $M_\alpha(y)$ satisfies

$$
M_\alpha(0)=\operatorname{diag}(1,\lambda_\alpha/p),\qquad
M_\alpha(y)\equiv M_\alpha(0)\pmod p.
$$

The congruence follows from the linear remainders modulo $p$ in
Section 5. Both diagonal entries are units by (4).

For $C$ we now prove $C(p^{r+1}-1)-\chi C(p^r-1)\to0$, and
$C(p^r-1)\equiv\chi^r\pmod p$. Fix precision $h\ge1$ and $r\ge2h$.
Modulo $p^h$, the square of $\binom{p^r-1}k$ depends only on
$b=\lfloor k/p^{r-h+1}\rfloor$. Indeed in
$\prod_{i=1}^k(1-p^r/i)^2$ only multiples of $p^{r-h+1}$
contribute, giving $\binom{p^{h-1}-1}b^2$.
Thus the only dependence on $r$ is in sums of central binomials
over blocks of length $p^{r-h+1}$.

Let $P=x+2+x^{-1}$. The sum up to but excluding $b p^s$ is the
constant term at zero of

$$
(P^{b p^s}-1)\frac{x}{1+x+x^2}.
$$

For $s\ge h-1$ we can replace $P^{b p^s}$ modulo $p^h$ by
$P(x^{p^{s-h+1}})^{b p^{h-1}}$ by Frobenius modulo $p$ followed by
$h-1$ powers of $p$. The coefficient of positive degree $j$ in
$x/(1+x+x^2)$ is the character modulo three evaluated at $j$.
Increasing $s$ by one therefore multiplies each such constant term
by $\chi$ modulo $p^h$. Take differences of endpoints and use the
fixed block weights to obtain the limit. At $h=1$ the one block
starts from the sum of length one, giving the asserted unit for all $r$.

Taking $y=p^r$ in the matrix recurrence and using integrality now
forces $\lambda_{-1}/p=\chi$. By (4), $\lambda_8/p=\chi$ as well.

Put $J=\operatorname{diag}(1,\chi)$ and shrink $R>1$ until
$\|M_\alpha-J\|_R<1$. Then $M_\alpha$ and its inverse have norm
at most one. For $X_r=(u(mp^r),u(mp^r-1))^t$,
$J^{-r}X_r$ converges to an integral vector $v_*$ since the
successive differences have norm at most $p^{-r}$. The products

$$
L(z)=\lim_{b\to\infty}M_\alpha(mz)^{-1}\cdots
M_\alpha(mp^{b-1}z)^{-1}J^b
$$

converge in Gauss norm by the same bound, with $L(0)=I$. Replacing
$v_*$ by $J^{-(r+b)}X_{r+b}$ in the finite product at $z=p^r$
gives $X_r=L(p^r)J^r v_*$ in the limit. Splitting the vector into
its two coordinates proves the claim.

## 8. A single series fails at five

Suppose a single power series at zero gave $F(5^r)$ even just for
all sufficiently large $r$. By uniqueness along the even and odd
subsequences it would equal the first coordinate of both
$\Phi_1+\Psi_1$ and $\Phi_1-\Psi_1$. Thus the unsigned interpolation
would hold at every level with all positive-degree coefficients
divisible by 5, by the norm bound.

For forward shift $E$, apply $(E-1)(E-5)(E-25)$ at level 3.
It kills degrees below three. Degree $a\ge3$ contributes valuation
at least $3a+1+0+1+2\ge13$. Yet $F(5^r)$ for $r=3,4,5,6$
reduces modulo $5^{13}$ to

$$
29\,715\,631,\quad426\,200\,006,\quad279\,715\,631,\quad279\,715\,631 .
$$

The operator gives $244\,140\,625=5^{12}$ modulo $5^{13}$, a contradiction.
This finite calculation depends on the analytic result above.

## Replay

From the repository root with Python 3.10+ and no external packages, run

```sh
python3 -B conjectures/zagier-f/verify.py
```

The [checker](verify.py) compares 202 transforms and 101 central-binomial
sums with the recurrences. It checks 280 differences at primes
5, 7, 11, 13 and 17 for $m=1,2$. For coordinate $i=0,1$ it applies

$$
(E-\chi^i)\prod_{a=1}^{h-1}(E^2-p^{2a}).
$$

The constant contribution and degrees below $h$ vanish, so the result
at level $r$ must be divisible by $p^{hr+h(h-1)+1}$. Finally the
checker recomputes the four residues of Section 8 from both the
$F$ recurrence and the binomial transform using the Franel recurrence.
These tests do not certify the analytic argument.
