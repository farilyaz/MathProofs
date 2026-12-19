# The first digit beyond Bala's modulus

**Proof draft.** Use the notation of the [proof of A397436, Conjecture 1](README.md).
Put $C_p=p^{-1}\sum_{i=1}^{p-1}i^{-2}$, a $p$-integral rational.
For $p\ge5$ prime, $r\ge2$ and $(p,r)\ne(5,2)$ we obtain

$$
\boxed{\frac{a(p^r)-a(p^{r-1})}{p^{3r+3}}\equiv168 C_p^2\pmod p.}
$$

At $(5,2)$ the digit is 1. In particular the full extra power holds at
**every** level for seven. For each prime $p\ge11$, it holds at one level
if and only if it holds at every level, precisely when
$\sum_{i=1}^{p-1}i^{-2}\equiv0\pmod {p^2}$.

We work one power deeper in the original argument. In addition to $(5,2)$
we set aside $(5,3)$, so throughout the proof $p\ge7$ or $r\ge4$.
Both small pairs are checked at the end.

## 1. Moments and endpoint

Keep $N=p^r,M=N/p,F_j,S,T,A,B,c,d,L_s,H_s(j)$ from the original proof.
In particular $c\equiv C_p\pmod p$. Write $X_i=\sum_{j=1}^M j^iF_{j-1}$
and $Q_i=\sum_{q=0}^{M-1}q^iF_q$, with $X_0=Q_0=S$.
For $i=0,1,2,3$ both moments are multiples of $M$.
Indeed summing $j^k(F_j-F_{j-1})$ gives

$$
\sum_{j=1}^M(j^k-(j-1)^k)F_{j-1}
=M^k F_M-4MX_{k-1}-3M^2 X_{k-2}
$$

where $MX_{-1}=T$. Induct on $k=1,\ldots,4$ using the leading coefficient
$k$ on the left. For $M=p$ this also gives, modulo $p^2$,

$$
S\equiv5p,\quad X_1\equiv5p/2,\quad X_2\equiv5p/6,\quad
Q_1\equiv-5p/2,\quad Q_2\equiv5p/6.
$$

Both fourth moments vanish modulo $p$ by summing fourth powers for
$p\ge7$, or by counting complete blocks for $p=5$ and $p^3\mid M$.

Modulo $p^4$ we have

$$
F_{M-1}\equiv1-7p^3c,\qquad a(M)\equiv4.
$$

For the product remove the factors with indices divisible by $p$ recursively.
At level $m=p^t$, $t\ge2$, the remaining product is one modulo $p^4$:
its linear term is $4mH_1(m/p)$ and higher terms have a factor $m^2$.
At level $p$ the product is $1+4pL_1-5p^2 L_2$ modulo $p^4$
(the cubic coefficient vanishes modulo $p$ by Newton's identities).
Reflection gives $2L_1\equiv-pL_2\bmod p^3$, proving the first claim.
For $a(M)$ the original theorem reduces the calculation to $a(p)$.
Before its endpoint the positive-index terms contribute
$3p^2(L_2+4pd)\equiv21p^3c$ by Section 5 of that proof, canceling
the endpoint correction. Thus by (2) of the original argument,

$$
c(F_M-8T)=c(2a(M)-F_M)\equiv56p^3c^2\pmod {p^4}. \tag{5}
$$

## 2. Keeping the correction terms

Use $b,e$ for the exact cubic and quartic coefficients in (4) after
removing $p^2,p^3$, respectively. For $p\ge7$,

$$
b\equiv L_4,\qquad e\equiv-L_4/4\pmod {p^2}.
$$

Indeed in the block expansion the leading terms come from summing
$3p^2 L_4 q^2$ and $-p^3 L_4 q^3$. The next terms contain $L_5$
and vanish to the required precision. The coefficient bound of Section 2
of the original proof handles all later terms (for $p=7,h=6$ it gives
valuation five). We also have $H_3(j)\in p^2 j^2\mathbb Z_p$ for $p\ge7$
by the same expansion using $p\mid L_4$.

Retain the next monomials in (4): the remainders after the cubic and
quartic are respectively $p^4 u j^5$ modulo $p^5j^5$ and $p^5 v j^6$
modulo $p^6j^6$ for integral $u,v$. To see this, use parity and the
power-sum bound for degrees at least seven and eight, respectively.
Here $h\ge6$ gives valuation at least five and $h\ge7$ gives at least six.
After division in the proof these two monomials only give multiples
of $p^3$ times $X_4$, $MX_3$ or $M^4 F_M$, all zero modulo $p^4$.

Set
$E=H(2,2)+2H(1,3)$ and $Z=H(3,2)+2H(2,3)+3H(1,4)$
with strict increasing indices as in Section 4 of the original proof.
The two lines of (3), now added together, become modulo $p^4$

$$
\begin{aligned}
\frac{A+B}{3N^3}\equiv{}&
 c(F_M-8T)+(4d-6c)S\\
 &+4p(e-b)X_2-8p b M X_1+p b M^2 F_M\\
 &-4p E Q_1+4p^2 Z Q_2. \tag{6}
\end{aligned}
$$

Here are the precision details for this step.

- **Multiples.** The cubic coefficient in the product of Section 3
  is divisible by $p^2j^2$ for $p\ge7$, enough after division.
  For $p=5$ the old bound suffices since $r\ge4$.
  The quartic coefficient matters only for $r=2,3$ and $p\mid j$.
  For $p\ge7$ it is divisible by $p^2$ there: by Newton's identities
  it suffices to check $H_4(j)$, whose linear coefficient is a multiple
  of $p$ and whose higher terms are multiples of $j^2$. Degrees five
  and above already have valuation at least $2r$ after division.
  The two corrections retained are $4pe X_2-5Nb X_1$.
- **Constant term on the units.** Summation by parts as in Section 4
  gives $pb(M^2 F_M-4X_2-3MX_1)$ in addition to the linear slope.
- **Linear term on the units.** The expansion of $D(q)$ has coefficients
  $d,-pE,p^2 Z$ and a cubic term with a factor $p^3$ that sums to
  zero by $Q_3$. The product $H_1(q)(H_2(q+1)-H_2(q))$ is a constant
  times $p^3 q^2$ modulo $p^4$ and also sums to zero.
- **Quadratic term on the units.** After division this has a factor
  $N$, so it suffices to treat $p\ge7$. Its remaining coefficient
  summed over one block, before multiplying by $F_q$, is affine in $q$
  modulo $p^2$. Indeed each within-block reciprocal has a first-order
  expansion in $pq$. The preceding complete blocks enter via $H_1(q)$
  and $H_2(q)$, respectively zero and linear modulo $p^2$.
  The slope is divisible by $p$ and the constant is
  $16H(1,1,2)+3H(2,2)$, zero modulo $p$ by the original proof.
  Summation against $F_q$ gives a multiple of $p^2$. All higher terms
  have a factor $N^2$.

For $p=5,r\ge4$ all corrections to (5) in (6) vanish by the moment
bounds and $p\mid 4d-6c$. For $p\ge7,r\ge3$ the same follows from
$p^2\mid4d-6c$ and $p\mid b,e,E$. Only $p\ge7,r=2$ remains.

## 3. Weight five and the bottom level

Assume $p\ge7$. Abbreviate $H(1,4)$ by $H_{14}$ and similarly for
other lists of at least two indices. Write $U=H_{14}$. We first work
modulo $p$. Reflection reverses a list of weight five with a minus sign.
Also $H_{23}=-2U$: replace inverse powers by ordinary powers modulo $p$
and sum the inner variable first. In
$\sum_{i=1}^{j-1} i^{p-1-a}$ for $a=1,2$ only the coefficient of
$j^{5-a}$ survives multiplication by $j^{-(5-a)}$ and summation over
$1\le j<p$. The power-sum formula gives this coefficient as

$$
\frac1{p-a}\binom{p-a}{5-a}B_{p-5},
$$

where $B_i$ are Bernoulli numbers with $B_1=-1/2$. Both polynomials
have integral coefficients at $p$ by the falling factorial argument.
The two factors of $B_{p-5}$ reduce to $-1$ and $2$, respectively.

Thus $H_{212}=H_{131}=0$. Expanding $L_1H_{13}$ and $L_2H_{12}$
by inserting the extra index or merging it with an existing one gives

$$
2H_{113}+H_{131}+H_{23}+U=0,\qquad
H_{212}+2H_{122}+H_{32}+U=0.
$$

Hence $H_{113}=U/2$ and $H_{122}=-3U/2$. We also need $H_{1112}=U$.
For this use the polynomial identity of Section 5 of the original proof,
applying the operation $f(m)\mapsto\sum_{i=1}^m f(i)/i$ three times
and taking the coefficient of $x$ at $m=p-1$. The left side is
$-U$ since each operation inserts a factor $1/k$ on the binomial side.
On the right the first two indices are strictly increasing and the
next three are weakly increasing starting at the second. Group equal indices
to obtain the negative of

$$
H_{11111}+H_{1112}+H_{1121}+H_{1211}+H_{113}+H_{122}+H_{131}+U.
$$

The first vanishes by the elementary symmetric polynomial identity,
and the third and fourth cancel. The assertion follows.

We next lift the double and triple sums to modulus $p^2$. Reflection
and $H_{13}+H_{31}=L_1L_3-L_4$ give

$$
2H_{13}\equiv-L_4+p(H_{32}+3H_{41})\equiv-L_4-pU.
$$

Applying the same summation operation **twice** to the polynomial
identity and taking the constant coefficient gives the complete
symmetric sum of degree three on the right. Thus modulo $p^3$,

$$
-L_3+p(H_{13}+L_4)-p^2(H_{113}+U)
\equiv (L_1^3+3L_1L_2+2L_3)/6\equiv L_3/3 .
$$

Here $2L_3\equiv-3pL_4\bmod p^3$ by reflection since $p\mid L_5$.
Substitution yields $pU\equiv5L_4/4\bmod p^2$.

For the triple sum take the coefficient of $x^2$ after **one**
summation operation, expanding the signed binomial coefficient to
first order. Modulo $p^2$ this gives

$$
-H_{112}+p(3H_{1112}+H_{212}+H_{122}+H_{113})
\equiv H_{1111}+H_{112}.
$$

The factor three counts insertion of an extra distinct index below
the largest. Newton's identities give $H_{1111}\equiv-L_4/4$ here,
so $H_{112}\equiv pU+L_4/8\bmod p^2$.

Finally take the constant term after one summation as in the original
proof, keeping one extra power:

$$
-L_2+p(d+L_3)-p^2(H_{112}+H_{13})+p^3(H_{1112}+H_{113})
\equiv L_2/2\pmod {p^4}.
$$

Consequently $d\equiv3L_2/(2p)-pL_4/8\bmod p^3$.
Using $c\equiv L_2/p-pL_4\bmod p^3$ from (4), together with
$2H_{22}=L_2^2-L_4$, gives

$$
4d-6c\equiv11pL_4/2\pmod {p^3},\quad
E\equiv-11L_4/4\pmod {p^2},\quad Z\equiv U\pmod p.
$$

For $M=p$ the terms $(4d-6c)S$ and $-4pE Q_1$ in (6) therefore
cancel modulo $p^4$. The terms $4p(e-b)X_2$ and $4p^2 Z Q_2$
cancel since $4(e-b)\equiv-5L_4\equiv-4pU\bmod p^2$ and
$X_2\equiv Q_2\bmod p^2$. The two remaining corrections contain
$p b M^2$ or $p b M X_1$ and vanish. This proves that (6) reduces
to (5) in every case under consideration. Multiplication by three
gives the stated digit.

## 4. Small cases and replay

Direct integer summation gives the digits $1,3$ respectively at
$(5,2),(5,3)$, and $C_5\equiv4\bmod 5$, as required.
Run from the repository root:

~~~sh
python3 -B conjectures/bala-supercongruence/check_harmonics.py
python3 -B conjectures/bala-supercongruence/check_digit.py
~~~

The [harmonic checks](check_harmonics.py) replay eight congruences in Section 3
for each prime from 7 through 499. The [digit checker](check_digit.py) evaluates all 110 eligible prime powers
through 200,000 using modular products and repeats the check through
500 using direct binomial sums. The proof for arbitrary exponents is
the argument above.
