# Three extra powers of p in Bala's binomial sum

[Conjecture 3 and the two-factor threshold](PRODUCTS.md) · [Next digit](NEXT_DIGIT.md) · [General comparison](TRANSFER.md)

**[All orders at a fixed prime](INTERPOLATION.md)** · An extension to signed
products of any length, with a convergent interpolation when the sign
after expanding the binomial factors alternates. Includes the prime 3.
[Level checks](check_levels.py) · [Auxiliary checks](check_states.py)

**Proof draft for independent review.** For integers $n\ge1$ put

$$
a(n)=\sum_{k=0}^n \binom{n+k-1}{k}\binom{3n+k-1}{k}.
$$

We prove [Peter Bala's Conjecture 1, OEIS A397436](https://oeis.org/A397436).
For every prime $p\ge5$ and every integer $r\ge2$,

$$
\boxed{a(p^r)\equiv a(p^{r-1})\pmod {p^{3r+3}}.}
$$

**[General comparison theorem](TRANSFER.md)** · A second argument uses
the central binomial coefficient to treat arbitrary integer pairs.
It gives a formula modulo $p^{5r}$ for $p\ge7$ and $5^{5r-1}$ for $p=5$.
[Exact binomial checks](check_family.py)

The exponent is sharp already at $(5,2)$. The [next-digit theorem](NEXT_DIGIT.md)
gives a criterion for gaining one further power at every level, including
an unconditional extra factor of seven for $p=7$.

The
[proof of Conjecture 2](https://github.com/A-guy-with-AI/A397436-supercongruence-proof/tree/9b1aef08fe4ec8322a7ef060e777681d1a95ed04)
uses a split into multiples and nonmultiples of $p$ and identifies the
need for cancellation in Conjecture 1. We use the same split. The key
step here is to express both contributions using **the same two moments**
and eliminate them with a double harmonic sum identity. The argument
below is self-contained. The linked Lean verification concerns Conjecture 2.

## 1. Reduction to two moments

Write $N=p^r$, $M=N/p$. All congruences are in the rationals with
denominators prime to $p$, or in their completion. The pair $(5,2)$
is handled directly in Section 6. Hence $p\ge7$ or $p^2\mid M$.

Define

$$
F_j=\prod_{i=1}^j(1+M/i)(1+3M/i),\quad
S=\sum_{j=1}^M F_{j-1},\qquad T=\sum_{j=1}^M (M/j)F_{j-1}.
$$

Empty products equal one. All $F_j$ up to $j=M-1$ equal one modulo $p$,
so $S\equiv0\pmod p$. We will also use

$$
\sum_{j=1}^M j^i F_{j-1}\equiv0\pmod {p^2}
\quad(i=0,1,2;\ p^2\mid M). \tag{1}
$$

In consecutive blocks $j=bp+1,\ldots,bp+p$ the weight is constant
modulo $p^2$, since the intervening factors have $p\nmid j$.
The unweighted sum of powers in each block vanishes modulo $p$.
Thus we can replace the common weight by one modulo $p^2$ in the sum.
The full unweighted sums vanish modulo $p^2$ by the elementary formulas.

We have $F_{M-1}\equiv1$ and $a(M)\equiv4$ modulo $p^3$.
Indeed, among $i<M$ only $i=uM/p$ for $1\le u<p$ have $v_p(M/i)=1$.
For $v_p(M/i)=2$ the sum of $M/i$ vanishes modulo $p^3$ by pairing
$i$ with $M-i$. The valuation-one factors have product one modulo $p^3$
by $\sum 1/u\equiv0\pmod{p^2}$ and $\sum 1/u^2\equiv0\pmod p$
over $1\le u<p$ (pair $u,p-u$ for the first and sum powers for the second).
The $j$th positive-index summand of $a(M)$ is $3(M/j)^2F_{j-1}$.
Before $j=M$ these sum to zero modulo $p^3$ by the same inverse-square
sum. The endpoint contributes $3F_{M-1}$.

Telescoping $F_j-F_{j-1}=(4M/j+3M^2/j^2)F_{j-1}$ now gives

$$
4T=F_M-a(M),\qquad F_M=8F_{M-1},\qquad T\equiv1\pmod{p^3}. \tag{2}
$$

Let $A$ be the sum of the terms of $a(N)$ with $p\nmid k$, and $B$
the sum with $p\mid k$ minus $a(M)$. We will exhibit $p$-integral
constants $c,d$ such that, modulo $p^3$,

$$
\begin{aligned}
 A/(3N^3)&\equiv c(F_M-4S-3T)+4dS,\\
 B/(3N^3)&\equiv -c(2S+5T).
\end{aligned} \tag{3}
$$

Their sum reduces to $(4d-6c)S$ by (2). We prove $2d\equiv3c$
modulo $p^2$ for $p\ge7$ and modulo $p$ for $p=5$. This suffices
since $p\mid S$ and (1) applies when $p=5$.

## 2. Unit harmonic sums with uniform precision

For $s\ge1$ write $L_s=\sum_{a=1}^{p-1}a^{-s}$ and

$$
H_s(j)=\sum_{\substack{1\le i<pj\\p\nmid i}}i^{-s}.
$$

In particular $L_s\equiv0\pmod p$ unless $p-1$ divides $s$,
by summing powers in the multiplicative group of the field.
We need the following expansions with **integral** remainder functions
for all nonnegative integers $j$:

$$
\begin{aligned}
 H_2(j)&=pcj+p^2 b j^3+p^4 j^3 R_2(j),\\
 H_1(j)&=-p^2 c j^2/2+p^3 e j^4+p^5 j^4 R_1(j),\\
 H_3(j)&\in pj^2\mathbb Z_p .
\end{aligned} \tag{4}
$$

Here $b,e$ are integral and both vanish modulo $p$ for $p\ge7$.
In particular $c\equiv L_2/p$ modulo $p^2$ for $p\ge7$, and modulo
$p$ for $p=5$.

To prove (4), expand each block in powers of $pq/a$:

$$
H_s(j)=\sum_{h\ge0}(-p)^h\binom{s+h-1}{h} L_{s+h}
 \sum_{q=0}^{j-1}q^h .
$$

The last power-sum polynomial has degree $h+1$, zero constant term,
and coefficients of valuation at least $-\lfloor\log_p(h+1)\rfloor$.
Indeed expand $q^h$ in falling factorials with integer coefficients,
then sum each falling factorial of order $i$ to the falling factorial of
order $i+1$ at $j$ divided by $i+1$. Thus the series converges
coefficientwise with tails uniformly small on integral arguments.
Reversing the blocks and replacing $a$ by $p-a$ gives
$H_s(-j)=(-1)^{s+1}H_s(j)$, using the negative of the sum from $-j$
to $-1$ for negative limits. This is a power series identity since a
nonzero first coefficient would dominate at sufficiently small nonzero
arguments $j=p^t$.

For $H_2$ the linear coefficient is divisible by $p$, and the cubic
starts at $h=2$ with a multiple of $p^2 L_4$. Terms of degree at
least five require $h\ge4$. For $p=5,h=4$ the possible denominator
is canceled by $\binom{5}{4}$, and otherwise the coefficient bound gives
at least four powers of $p$. For $H_1$ the quartic starts with a
multiple of $p^3 L_4$. Degrees at least six require $h\ge5$ and have
valuation at least five, using $5\mid L_6$ when $p=h=5$.
For $H_3$ evenness and the bound for $h\ge1$ suffice.
Finally pairing $i$ with $pj-i$ yields

$$
2H_1(j)=-\sum_{t\ge1}(pj)^t H_{t+1}(j).
$$

Only $t=1$ contributes to the quadratic coefficient, giving (4).

## 3. Multiples of p

Let $V(j)$ be the product of $(1+N/i)(1+3N/i)$ over $1\le i<pj$
with $p\nmid i$. Factoring the remaining indices gives exactly

$$
B/(3N^3)=\sum_{j=1}^M F_{j-1}\frac{V(j)-1}{Np^2 j^2}.
$$

In the numerator the linear and quadratic terms in $N$ are
$4NH_1(j)+N^2(8H_1(j)^2-5H_2(j))$. After division the square of
$H_1$ is negligible modulo $p^3$ by (4). The cubic coefficient is
a linear combination over $\mathbb Z_p$ of $H_1^3,H_1H_2,H_3$
by Newton's identities, hence divisible by $pj^2$.
Higher terms have integral coefficients and after division have
valuation at least $3r-2-2v_p(j)\ge r$. When $r=2$ and $p\mid j$,
the quartic coefficient is also zero modulo $p$ since each complete
unit block has the same product polynomial modulo $p$, and raising it
to the $j$th power leaves only powers divisible by $p$. Degrees at
least five already give valuation at least $2r$.

Substituting (4), the quotient is therefore congruent to

$$
-2c-5cM/j+4pej^2-5N b j\pmod {p^3}.
$$

The omitted $H_2$ remainder contributes a multiple of $Np^2j$.
The last two displayed corrections sum to zero with weights $F_{j-1}$:
for $p\ge7$ use $p\mid b,e$ and $\sum j^2 F_{j-1}\equiv0\pmod p$,
and for $p=5$ use (1) and $r\ge3$. This proves the second line of (3).

## 4. Nonmultiples of p

For $k=pq+a$ with $0\le q<M$ and $1\le a<p$, the summand divided by
$3N^2$ equals $F_q/k^2$ times the product of $(1+N/i)(1+3N/i)$
over units $i<k$. Expand this last product in $N$. After division by
one further $N$, degrees at least three vanish modulo $p^3$. The
quadratic term contributes $N$ times an integral sum. Modulo $p$ its
coefficient summed over each block is independent of $q$: $F_q\equiv1$
and every preceding complete block has product polynomial with zero
linear and quadratic coefficients modulo $p$ by $L_1,L_2\equiv0$.
Since $p\mid M$, the quadratic contribution also vanishes.

The constant part after division is

$$
\begin{aligned}
\frac1N\sum_{q=0}^{M-1} F_q(H_2(q+1)-H_2(q))
&=\frac{F_M H_2(M)}N-
\sum_{j=1}^M F_{j-1}(4M/j+3M^2/j^2)\frac{H_2(j)}N\\
&\equiv c(F_M-4S-3T)\pmod {p^3}.
\end{aligned}
$$

Indeed the cubic correction at the endpoint is $pbM^2 F_M$.
Inside the sum it is $pb$ times the weighted sum of $4j^2+3Mj$,
zero modulo $p^3$ after multiplication by $pb$, by the same reasoning
as in Section 3. The remainder in (4) has three spare powers after
canceling $M$ and the denominators.

For the linear part put

$$
D(q)=\sum_{1\le i<a<p}\frac1{(pq+i)(pq+a)^2},\qquad d=D(0).
$$

The linear contribution to $A/(3N^3)$ is

$$
4\sum_{q=0}^{M-1} F_q
\left(D(q)+H_1(q)(H_2(q+1)-H_2(q))\right).
$$

The product of harmonic sums vanishes modulo $p^3$ by (4).
Write $H(s_1,\ldots,s_k)$ for the sum of
$i_1^{-s_1}\cdots i_k^{-s_k}$ over $1\le i_1<\cdots<i_k<p$.
Expansion gives

$$
D(q)\equiv d-pq(H(2,2)+2H(1,3))+p^2q^2 z\pmod {p^3}
$$

for a fixed integral $z$. For $p\ge7$ both double sums vanish modulo
$p$: reversing indices interchanges the exponents modulo $p$, and
$H(i,j)+H(j,i)=L_i L_j-L_4$ when $i+j=4$.
Now $\sum q^i F_q\equiv0\pmod p$ for $i=1,2$ by summing powers.
For $p=5$ these moments even vanish modulo $p^2$ by (1), with $q=j-1$.
Hence the linear part is $4dS$, completing (3).

## 5. Matching the slopes

We prove $2d\equiv3L_2/p$ modulo $p^2$ for $p\ge7$ and modulo $p$
for $p=5$. We first show $H(1,1,2)\equiv0\pmod p$ for $p\ge7$.

For $m\ge1$ use the polynomial identity

$$
\sum_{k=1}^m \frac{(-1)^{k-1}}k\binom mk
 \prod_{i=1}^{k-1}(1+x/i)
=\frac{1-\prod_{i=1}^m(1-x/i)}x .
$$

Multiplication by $x$ reduces this to Vandermonde's identity for
$\sum_{k=0}^m\binom mk\binom{-x}k$. Divide by $m$, then sum over
$m=1,\ldots,p-1$. Since $\sum_{m=k}^{p-1}\binom mk/m=\binom{p-1}k/k$,
comparison of coefficients of $x^2$ modulo $p$ gives

$$
-H(1,1,2)\equiv H(1,1,1,1)+H(1,1,2).
$$

Here $(-1)^k\binom{p-1}k\equiv1$, and the right side separates whether
the largest of three indices equals $m$. The fourfold sum is zero
modulo $p$ since $\prod_{i=1}^{p-1}(1+x/i)\equiv1-x^{p-1}$.
This proves the assertion.

The constant coefficient of the same summed identity is

$$
\sum_{k=1}^{p-1}\frac{(-1)^{k-1}}{k^2}\binom{p-1}k
=\frac{L_1^2+L_2}2.
$$

Expanding $(-1)^k\binom{p-1}k=\prod_{i=1}^k(1-p/i)$ gives

$$
-L_2+p(d+L_3)-p^2(H(1,1,2)+H(1,3))
\equiv L_2/2\pmod{p^3}.
$$

For $p\ge7$ both sums multiplying $p^2$ vanish modulo $p$ and
$2L_3\equiv-3pL_4\equiv0\pmod{p^2}$ by reflection.
For $p=5$ reduce the identity modulo $p^2$ and use $p\mid L_3$.
Dividing by $p$ proves the claimed congruence, and (4) replaces
$L_2/p$ by $c$. Section 1 now completes the cancellation.

## 6. Exceptional pair and reproducibility

Direct summation gives

$$
a(25)-a(5)=5^9\cdot6749465229551631015816048502396.
$$

Run the following from the repository root with Python 3.10 or later.

~~~sh
python3 conjectures/bala-supercongruence/verify.py
python3 conjectures/bala-supercongruence/check_modular.py
~~~

The first script computes the exceptional pair both from binomial coefficients
and by the exact ratio of consecutive summands. For the other prime
powers through 5500 it checks the two lines of (3) **separately** and
the harmonic congruence, as well as the final divisibility. It extracts
$c$ modulo $p^3$ from $H_2(p^2)/p^3$ using (4).
The second script checks all 62 eligible prime powers through 50,000
by canceling the powers of $p$ before modular inversion.
The general proof is the argument above. These finite checks do not
constitute formal verification.


## Source history

The [November research attempt](https://github.com/the-omega-institute/trureturing/issues/27712)
reports Conjecture 1 unresolved at its deadline. The
[Lean4Human problem statement](https://github.com/lean4human/L4H-20261212-000928-76A1-BalaBinomialSupercongruenceAtSuccessivePrimePowers)
uses negative upper binomial indices. The two signs cancel since
$\binom{-m}{k}=(-1)^k\binom{m+k-1}{k}$.
The [counterexample to Conjecture 3](https://github.com/the-omega-institute/trureturing/pull/23786)
concerns a different, more general statement.
