# A smooth oscillation law for Shentu's triangular binary word

[Buyun Shentu's A401154](https://oeis.org/A401154) starts with 0. At step
$k=1,2,\ldots$ append the first $k$ bits, changing the last bit of the
copy. Thus the first blocks are

~~~text
0 | 1 | 00 | 011 | 0101 | 01001 | 010000 | 0100010 | 01000111
~~~

The [OEIS comments](https://oeis.org/A401154/internal) prove that the density of
ones does not converge and suggest that its oscillation repeats when the
logarithm of the prefix length doubles. We prove a precise version of that
suggestion, including the fundamental period and an expansion to arbitrary order.

## Result

For a nonempty finite binary word $w$, let $C_w(N)$ count its occurrences
wholly inside the first $N$ bits, including overlaps. Use natural logarithms
except where a base is indicated. There is a strictly positive, smooth,
one-periodic function $P_w$ such that

$$
\frac{C_w(N)}{N}=P_w(\log_2\log N)+O_w(1/\log N).
$$

For $w=1$ the least positive period is **exactly one**. In particular,
the proportion at $N$ and at $N^2$ differs by $O(1/\log N)$, and for
every real $u$ the limiting proportion along
$N_j=\lfloor\exp(2^{j+u})\rfloor$ is $P_1(u)$.
We obtain $\min P_1\le0.3963$ and $\max P_1\ge0.4059$ using the two
finite windows from OEIS.

More precisely, write $G(x)=P_w(\log_2 x)$ for $x>0$. For every fixed
integer $m\ge0$ there are universal constants $b_k$ such that

$$
\frac{C_w(N)}N=\sum_{k=0}^m b_k G^{(k)}(\log N)
  +O_{w,m}((\log N)^{-m-1}),\qquad b_0=1,\quad b_1=1-\log 2.
$$

The derivative is with respect to $x$. The argument for the expansion is
analytic. The period and numerical extrema bounds use the finite
checks in [verify_windows.py](verify_windows.py).

## 1. The averaging equation

Suppress the subscript $w$ and put $l=|w|$. Set $C(0)=0$ and interpolate
$C$ linearly between integers. It is nondecreasing and 1-Lipschitz. Write
$T(k)=k(k+1)/2$ and $N=1+T(k)+r$ with $0\le r\le k$.
Each full block of length $i$ contributes $C(i)$ up to an error of one
from its final bit. Each join contributes at most $l-1$ further occurrences.
The partial block contributes at most $k$. Hence

$$
C(N)=\sum_{i=1}^k C(i)+O_l(k+1)
=\int_0^{\sqrt{2N}} C(t)\,dt+O_l(\sqrt N).
$$

The latter estimate follows from the Lipschitz bound and
$\sqrt{2N}=k+O(1)$, and extends to real $N\ge1$ by interpolation.

Let $f(x)=e^{-x}C(e^x)$ for all real $x$. For $x<0$ this is the constant
$C(1)$. Write $Y=(\log 2)/2-E$, where $E$ is exponential of rate two.
Changing variables $t=\sqrt{2N}e^{-v}$ in the integral gives

$$
f(x)=(Tf)(x)+r(x),\qquad
(Tg)(x)=\mathbb E\,g(x/2+Y),\qquad |r(x)|\le K_l e^{-x/2}.
$$

Here $r$ denotes the error function, bounded on the whole line and zero
for $x\le-\log2$. The displayed exponential bound also holds on the
negative half-line by increasing $K_l$.

## 2. Smoothing and exact scaling

For independent copies $Y_i$ let
$Z_j=\sum_{i=0}^{j-1}2^{-i}Y_i$, $Z_0=0$, and $Z=\lim Z_j$.
The series converges absolutely almost surely by summability of the
expected absolute values. All sums are bounded above by $\log2$ and
have uniformly bounded negative exponential moments of any order
$0<s<2$, since $\prod_{i\ge0}(1-s2^{-i}/2)^{-1}$ converges.
Write $B_j g(x)=\mathbb E g(x+Z_j)$ and $Bg(x)=\mathbb E g(x+Z)$.

For each $k\ge0$, uniformly for $j\ge k+1$,

$$
|(B_j r)^{(k)}(x)|+|(B r)^{(k)}(x)|\le K_{l,k} e^{-x/2}.
\tag{1}
$$

Indeed the averaging operator for one summand $2^{-i}Y_i$ has the form
$A_i g(x)=\int_0^\infty \lambda e^{-\lambda v}g(x+c-v)\,dv$
where $\lambda=2^{i+1}$ and $c=2^{-i}(\log2)/2$. For continuous bounded
$g$, differentiation gives $(A_i g)'=\lambda(g(x+c)-A_i g(x))$.
All these operators and translations commute. Use one derivative on each
of the first $k$ factors. The resulting finite sum has the claimed bound by
the exponential moment estimate for the remaining averages. The same
argument gives uniform constant bounds using boundedness of $r$.

Set $h=Bf$ and $H=Br$. Since $Y+Z'/2$ has law $Z$ for an independent
copy $Z'$, the equation for $f$ becomes $h(x)=h(x/2)+H(x)$.
Here $h$ is smooth by the same argument as (1). For $x>0$ define

$$
G(x)=h(x)+\sum_{i\ge1} H(2^i x).
$$

By (1) this converges smoothly on every compact subinterval of $(0,\infty)$.
The equation for $h$ gives $G(2x)=G(x)$, and $P_w(u)=G(2^u)$ is smooth
and one-periodic. For every fixed $k$, $h^{(k)}(x)-G^{(k)}(x)=O_{l,k}(e^{-x})$
as $x\to\infty$, and scaling gives $G^{(k)}(x)=O_{l,k}(x^{-k})$.

## 3. Removing the smoothing

Iterating the original equation gives

$$
f(x)=\mathbb E f(Z)+\sum_{j\ge0}(B_jr)(2^{-j}x).
$$

Indeed $T^j g(x)=(B_jg)(2^{-j}x)$ by independence and reversal of the
summands, and $T^j f(x)\to\mathbb E f(Z)$ by bounded convergence.
For $J=m+2$ put $g=T^J f$. Then $f-g$ is the sum of the first $J$
error terms and is bounded by a constant times $e^{-x/2^J}$ everywhere.
The expansion for $g$ consists of the constant and the terms with $j\ge J$.
For $1\le k\le m+1$ its derivatives converge locally uniformly by (1), with

$$
|g^{(k)}(x)|\le K\sum_{j\ge J}2^{-jk}\exp(-2^{-j}x/2)=O(x^{-k})
\quad(x\ge1).
$$

To see the last bound, split at $2^j=x$. The larger scales give a geometric
tail. On smaller scales, after multiplying by $x^k$, the quantities
$(x/2^j)^k e^{-x/(2^{j+1})}$ sum to a uniform constant by exponential decay.
All these derivatives are also globally bounded by the constant version of (1).
The same differentiation argument applied to $B(f-g)$ shows that its first
$m$ derivatives, including order zero, are exponentially small at positive infinity.

Let $\mu_i=\mathbb E Z^i/i!$ and define $b_k$ by the formal reciprocal
$\sum_{k\ge0}b_k t^k=(\sum_{i\ge0}\mu_i t^i)^{-1}$.
For $0\le k\le m$, Taylor expansion of $g^{(k)}(x+Z)$ gives

$$
h^{(k)}(x)=\sum_{i=0}^{m-k}\mu_i g^{(k+i)}(x)+O(x^{-m-1}).
$$

On $|Z|\le x/2$ the remainder is bounded by a constant times
$|Z|^{m-k+1}x^{-m-1}$. The complementary event contributes exponentially
little by the moment bounds and bounded derivatives. Multiply by $b_k$ and
sum over $k$. The reciprocal identity leaves $g(x)+O(x^{-m-1})$.
Replacing $g$ by $f$ and $h$ by $G$ costs exponentially small errors.
This proves the expansion, with $b_1=-\mathbb E Z=1-\log2$.

## 4. The last new word and positive lower density

OEIS gives the first ending index $e_l$ of a run of $l$ ones (starting
at index zero), and observes for $l\le5$ that this is the last new word
of length $l$. This holds for **every** length. Indeed $e_1=1$ and
$e_{l+1}=T(e_l+2)$ by the OEIS argument. A new longer run cannot cross
a join since blocks after the first start with zero. It must end on a
flipped bit, and the bit immediately following the first run of $l$
ones in the original sequence must be zero (otherwise that first run
would continue past the end of its block).

Inductively each word of length $l$ first ends at some $j\le e_l$.
One extension occurs at $j+1$ and the other at $T(j+2)$ by the flipped
copy. Both are at most $e_{l+1}$, proving the induction from length one.
Only one word can end at the final index.

Now $C(N)\to\infty$ since arbitrarily many distinct continuations of
$w$ occur. Choose $M\ge1$ so $C(M)\ge4$, and choose $0<\delta\le1/4$
small enough that $C(i)\ge\delta i+3$ for all integers from $M$ through
$1+T(M^2+10)$. For larger $N=1+T(k)+r$, induction using only occurrences
inside complete blocks gives

$$
C(N)\ge\sum_{i=M}^k(C(i)-1)
\ge\delta(T(k)-T(M-1))+2(k-M+1)\ge\delta N+3.
$$

Indeed $k\ge M^2+10$ gives $2(k-M+1)\ge k$ and
$\delta(1+k+T(M-1))+3\le k$. Taking limits along the subsequences
in the statement gives $P_w(u)\ge\delta$ for all $u$.

## 5. Certifying the least period for ones

Set $w=1$. We may take $K_1=12$ in Section 1. For real $N\ge1$ split
$\lfloor N\rfloor$ as before. The sum differs from $C(N)$ by at most
$2k+1$ including interpolation, and from the integral up to $k$ by
at most $k$. The remaining integral is at most $3\sqrt{2N}$ since
$k\le\sqrt{2N}\le k+3$. For negative $x$ use $|r(x)|\le1$.

We have $\mathbb E e^{-Z/2}\le2$ since
$\prod_{i\ge0}(1-2^{-i}/4)\ge1-\sum_{i\ge0}2^{-i}/4=1/2$.
Thus for $x\ge30$,

$$
|G(x)-h(x)|\le24\sum_{i\ge1}e^{-2^{i-1}x}\le25e^{-x}.
$$

Also $\Pr(Z<\log2-t)\le4e^{-2t}$ for $t>0$. Indeed write
$\log2-Z=E_0+V$ with $V=\sum_{i\ge1}2^{-i}E_i$ for independent
rate-two exponentials. Conditioning on $V$ gives the bound
$e^{-2t}\mathbb E e^{2V}$. The moment is
$\prod_{i\ge1}(1-2^{-i})^{-1}\le(8/3)/(1-1/4)<4$ by separating
the first two factors.

Run `python3 conjectures/triangular-word/verify_windows.py` from the repository
root. It reproduces the following OEIS bounds using only integer arithmetic.

| $L$ | $U$ | Bound for $L\le N\le U$ |
| --- | --- | --- |
| $5\cdot10^{11}$ | $2\cdot10^{15}$ | $C(N)/N<0.3943$ |
| $2\cdot10^{17}$ | $8\cdot10^{20}$ | $C(N)/N>0.4079$ |

For reproducibility, put $S(n)=\sum_{i=1}^n C(i)$. Counting the flips
gives $C(1+T(k)+r)=D(k)+C(r)$ with $D(k)=S(k)+k-2C(k)$.
Summing over $0\le r\le k$ gives $(k+1)D(k)+S(k)$, allowing prefix
sums to be tabulated a second level down. Between checkpoints $a,b$
use $C(a)/b\le C(N)/N\le C(b)/a$, valid also for the interpolation.

For $\log(20L)\le x\le\log(U/2)$ the argument $e^{x+Z}$ lies in
$[L,U]$ except with probability at most $4/40^2$ by taking $t=\log40$.
Since $0\le f\le1$, the window bounds transfer to $G(x)$ with error
less than $0.0026$ for $x\ge30$. In particular

$$
G(x)<0.3969\quad(30\le x\le34.5),\qquad
G(x)>0.4053\quad(43\le x\le47.4).
$$

The script checks these inclusions by bounding $e$ between the sum of
$1/j!$ through $j=10$ and that sum plus $2/11!$, then raising to
integer powers to clear fractional exponents.

At $32$ and $32\sqrt2$ respectively we can use $\log(25L)$ as the
lower endpoint and $t=\log50$, giving error below $0.002$ and the
stronger extrema bounds stated above.

The two values at $32$ and $32\sqrt2$ exclude period $1/2$ for $P_1$.
A continuous nonconstant function of period one has least period $1/q$
for an integer $q\ge1$ since its periods form a closed proper subgroup
of the real line. The two displayed intervals in $\log_2 x$ must project
to disjoint arcs modulo $1/q$. Neither can cover the circle. Their total
length exceeds $1/3$ since $((34.5/30)(47.4/43))^3>2$. Thus $q\ge3$
is impossible too, proving the claim.
