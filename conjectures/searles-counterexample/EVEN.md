# Both Fibonacci bounds fail in every even dimension from eight onward

**Theorem.** Let $F_0=0,F_1=1$ and $F_{i+2}=F_{i+1}+F_i$. For every even
$n\ge8$ there is a single strictly representable comparative probability order
on $n$ atoms with at least

$$
F_{n+1}+F_{n-6}
$$

distinct flippable pairs whose flips are representable, and at least as many
distinct chamber facets. In particular, neither equality in
[Searles' conjecture](https://arxiv.org/abs/1103.3938) can hold for all
sufficiently large dimensions. The ratio of this lower bound to the conjectured
value tends to $1+\varphi^{-7}$ along even dimensions, where $\varphi=(1+\sqrt5)/2$.

This is an elementary proof. Run the optional [replay](verify_even.py) with
`python3 -B conjectures/searles-counterexample/verify_even.py` from the repository root.
It sorts subset sums through dimension 18 and verifies each constructed wall
and flipped order through dimension 12.

## Construction

Set $m=n-3$, $R=2^m$. Take the $m$ weights $6\cdot 2^i$ for $0\le i<m$
and three more weights

$$
x=R+1,\qquad y=3R+2,\qquad z=3R+4.
$$

At $n=8$ these are the [compact witness](MINIMUM.md) after sorting.
The binary block gives each multiple of six from $0$ to $6(R-1)$ once.
Since $m$ is odd, $R\equiv2\pmod6$, so the extra weights have residues
$3,2,4$. The only repeated residues among their eight subset sums come
from exchanging the empty subset with the pair $y,z$, with or without $x$
on both sides. That changes the sum by $6R+6$, beyond the binary range.
All subset sums are therefore distinct.

## A unit gap yields a facet and a flip

Write $w$ for the weight vector. A vector $v\in\{-1,0,1\}^n$ with
$w\cdot v=1$ specifies an oriented disjoint pair via its negative and
positive coordinates. Every common translate of the pair is adjacent
because all sums are integers. Put $s=v\cdot v$. For any other signed
vector $u$ oriented by $w\cdot u>0$, we have $v\cdot u\le s$.
If equality holds, $u$ agrees with $v$ on its support. In that case
$w\cdot u=1$ would force $w\cdot(u-v)=0$ for a nonzero signed vector,
contradicting distinctness. Thus

$$
w_0=w-v/s
$$

is positive, lies on the comparison wall for $v$, and satisfies every
other oriented inequality strictly. Positivity follows also from
$\min w_i\ge6$. This gives a relative interior point of a facet.
Distinct signed vectors with $w\cdot v=1$ give distinct walls,
since proportional signed vectors of that orientation must coincide.

For an explicit flip take $(s+1)(s w-v)-v$. Its dot product with $v$ is
$-s$. For every other oriented $u$, the integer $(s w-v)\cdot u$ is at
least one, so the new dot product is at least $(s+1)-s=1$. The new weights
are positive and reverse exactly the comparisons with difference vector $v$.

## Counting the unit gaps

Use Stern's sequence $S(0)=0$, $S(1)=1$,

$$
S(2k)=S(k),\qquad S(2k+1)=S(k)+S(k+1).
$$

The number of signed binary expansions of $d$ on $m$ bits with digits
$-1,0,1$ is $S(R-|d|)$ for $|d|\le R$. Indeed, negate all digits for
negative $d$. At $m=0$ the assertion is immediate. For even $d$ the low
digit is zero, and for odd $d$ the low digit is either sign, reducing the
target to $(d-1)/2$ or $(d+1)/2$. The two Stern recursions give the claim,
including the zero count at the endpoint.

The extra coordinates must contribute one modulo six. Thus the coefficient
of $x$ is $\pm1$, and the other two coordinates contribute $-y,z$ or $y-z$.
For extra contribution $e$, set $d=(1-e)/6$. Direct substitution gives
the following arguments of Stern's sequence.

| Contribution from $y,z$ | With $+x$ | With $-x$ |
| --- | --- | --- |
| $-y$ | $A$ | $B$ |
| $z$ | $B$ | $A$ |
| $y-z$ | $C$ | $D$ |

Here the four arguments $R-|d|$ are

$$
A=(2R-1)/3,\quad B=(R-2)/3,\quad C=(5R+2)/6,\quad D=C-1.
$$

For every odd $m\ge3$,

$$
(S(A),S(B),S(C),S(D))=(F_{m+1},F_{m-1},F_{m+1},F_m).
$$

To verify this start at $m=3$, with arguments $(5,2,7,6)$ and values
$(3,1,3,2)$. Increasing $m$ by two replaces the arguments by
$(4A+1,2A,4D+3,4D+2)$. Since $A=2B+1$, we have
$S(A+1)=S(A)-S(B)$. Applying the Stern recursions twice therefore maps
the four values $(a,b,c,d)$ to

$$
(3a-b,\ a,\ 2c+d,\ c+d),
$$

which advances the displayed Fibonacci indices by two. The total number
of unit gaps between disjoint pairs is exactly

$$
2S(A)+2S(B)+S(C)+S(D)
=3F_{m+1}+2F_{m-1}+F_m
=F_{m+4}+F_{m-3}.
$$

Substitution of $m=n-3$ proves the theorem. The first lower bounds are
35, 92, 241, 631 and 1652 for dimensions 8, 10, 12, 14 and 16.
The proof counts unit gaps only. It does not assert optimality or address
odd dimensions.
