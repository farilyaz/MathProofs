# Real-rooted mixtures for semiorders of width at most three

**Prior work.** ProgramComputer publicly posted [the same width-three results](https://github.com/ProgramComputer/open-math-research/pull/441) on December 4, 2026, before this December 14 draft. Their [proof](https://github.com/ProgramComputer/open-math-research/blob/6355b2e2/topics/semiorders/width-three.md) also uses endpoint determinants and reduction to squares of paths. This write-up gives an alternative positivity certificate using a degree-12 truncated reciprocal. We make no priority claim.

**Theorem.** Label a unit interval order $P$ by increasing left endpoint and let
$W_P(t)$ count its linear extensions by ordinary descents. If deleting one
comparability gives a unit interval order $P'$ with the same label order and
width at most three, then

$$
(1-\lambda)W_P(t)+\lambda W_{P'}(t)
$$

has only negative real zeros for every $0\le\lambda\le1$.
The same conclusion holds for a single such order without any deletion.
For a connected incomparability graph with positive edge weights as described
below, the zeros are simple and strictly interlace those after removing either
end vertex.

This answers the [two semiorder questions in Alexandersson's catalog](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#semiorderEulerianZeros)
in this width range. The unrestricted questions remain outside the proof.
This is a computer-assisted proof draft with an exact integer certificate.

## From extensions to weighted graphs

Use the catalog's clique partition formula on the incomparability graph.
An edge $ij$ with $i<j$ forces the whole label interval $[i,j]$ to be a clique.
Split an extension just before each left-to-right maximum. Each block begins
with its largest label and hence its minimum and maximum are incomparable
unless the block is a singleton. Conversely, order clique blocks by increasing
maximum and put each maximum first. An inversion across blocks lies in the
label interval spanned by the later block, so it too is allowed. The boundaries
are ascents. Thus singleton, pair and triple blocks have weights $1,t,t+t^2$
respectively, accounting for all possible orders of the tails.

Write $W_G$ for the sum of products of block weights. Components multiply.
In a connected component all successive labels are adjacent, since an edge
crossing a gap forces that adjacency. Width at most three allows only additional
chords $(i,i+2)$. In the graph of $P'$ multiply the weight of any block
containing both ends of the new edge by $\lambda$. A partition uses at most
one such block, and those using none give exactly $W_P$. This realizes the
mixture. If the new edge joins successive labels it is a bridge, since any
chord across it would already force the edge in the old graph. Otherwise it
is a chord. At zero weight use the old graph directly.

## The endpoint determinant

Evaluate at $t=-x$ for $x>0$. For first and last vertices $L,R$ set

$$
\Delta_G=W_{G-L}W_{G-R}-W_G W_{G-L-R}.
$$

Use $W_\varnothing=1$ and the convention $\Delta_1=1$. We show
$\Delta_G>0$ for every connected component of size at least two with
at most one scaled chord or bridge of positive weight.

Whenever the chord across an interior vertex $c$ is absent, split into
left and right graphs $A,B$ meeting at $c$. Allow the singleton at $c$
to have arbitrary weight $s$ in the joined graph, using ordinary singleton
weights in the two pieces. Then

$$
W_G=W_A W_{B-c}+W_{A-c} W_B+(s-2)W_{A-c}W_{B-c}.
$$

Indeed a nonsingleton block at $c$ lies on exactly one side. The two terms
count the singleton twice before correction. The same formula holds after
removing either or both outer endpoints. The matrix with rows indexed by
keeping or deleting $L$ and columns by keeping or deleting $R$ therefore
factors as

$$
\begin{pmatrix}W_A&W_{A-c}\\W_{A-L}&W_{A-L-c}\end{pmatrix}
\begin{pmatrix}0&1\\1&s-2\end{pmatrix}
\begin{pmatrix}W_B&W_{B-R}\\W_{B-c}&W_{B-c-R}\end{pmatrix}.
$$

Taking determinants gives $\Delta_G=\Delta_A\Delta_B$. A single bridge
of weight $\lambda$ gives $\lambda x$. Splitting at all missing chords
leaves just squares of paths, possibly with one scaled chord.

## Squares of paths

Let $f_n=W_{P_n^2}(-x)$ for the graph joining labels at distance one or two.
Then $f_0=f_1=1$, $f_2=1-x$, $f_3=1-4x+x^2$ and for $n\ge4$,

$$
f_n=f_{n-1}-x f_{n-2}+(x^2-2x)f_{n-3}+x^2 f_{n-4}.
$$

The first block can be a singleton, the pair 12, the triple 123 or the
pair 13. In the last case 2 is alone or paired with 4, giving respectively
$-x f_{n-3}$ and $+x^2 f_{n-4}$.

Put $D_1=1$ and $D_n=f_{n-1}^2-f_n f_{n-2}$ for $n\ge2$.
Scale the chord across $c$ and write $a=c$, $b=n-c+1$. The determinant is
quadratic at most in $\lambda$. At zero it is $D_aD_b$ by splitting at $c$,
and at one it is $D_n$. Its quadratic coefficient is

$$
E=\begin{cases}
0 & \min(a,b)=2,\\
x^4 D_{a-2}D_{b-2} & a,b\ge3.
\end{cases}
$$

Indeed, take the endpoint determinant of the linear coefficients of the
four partition sums. If the chord touches an endpoint one row or column
vanishes. Otherwise each coefficient is $t$ times the partition sum after
removing $c-1,c+1$ and changing the singleton weight at $c$ to $2+t$.
The pair contributes the ordinary sum and the triple adds $1+t$ when $c$
is alone. The remaining graph consists of path squares of sizes $a-2,b-2$
linked to $c$ by one edge each. Splitting at $c$ eliminates the modified
weight. Each linking edge gives a factor $x$, including when a side is
just one vertex. The two factors of $t$ supply the other $x^2$.

Consequently the determinant equals

$$
(1-\lambda)^2 D_aD_b+\lambda^2 D_n+
\lambda(1-\lambda)(D_aD_b+D_n-E).
$$

It suffices to prove $D_n>0$ and, for $a,b\ge3$,

$$
H_{a,b}=D_aD_b+D_{a+b-1}-x^4D_{a-2}D_{b-2}\ge0.
$$

## A finite certificate for all indices

For $n\ge8$ we have $D_n=\sum_{i=1}^6 c_iD_{n-i}$ with

$$
(c_1,\ldots,c_6)=
(x,2x-2x^2,x^2(x^2-2x+3),x^3(2x-2),x^5,x^6).
$$

To see this, take the roots $z_i$ of
$z^4-z^3+xz^2+(2x-x^2)z-x^2$ over the splitting field of $\mathbb Q(x)$.
They are distinct since at $x=1$ the reduction modulo two is the square-free
fifth cyclotomic polynomial. Thus $f_n$ is a linear combination of $z_i^n$.
In $D_n$ the diagonal terms cancel, leaving powers $(z_i z_j)^{n-2}$ for
$i<j$. Expanding $\prod_{i<j}(1-z_i z_j u)$ by the elementary symmetric
functions $(1,x,x^2-2x,-x^2)$ gives $Q(u)=1-\sum_{i=1}^6 c_i u^i$.
The recurrence is a polynomial identity, valid also at specializations with
repeated roots.

**For $0<x\le1$**, set $B_n=D_n/x^n$. The certificate checks $D_n>0$
and $D_n-xD_{n-1}\ge0$ for $2\le n\le7$. Now

$$
B_n=B_{n-1}+(2/x-2)(B_{n-2}-B_{n-4})
+(x-2+3/x)B_{n-3}+B_{n-5}+B_{n-6}.
$$

Induction gives a positive nondecreasing sequence. Hence $D_a\ge x^2 D_{a-2}$
and the same holds for $b$, proving the required inequality.

**For $x\ge1$**, let $A$ be the truncation of $1/Q$ through degree 12 in $u$.
Write $AQ=1-\sum_{k=13}^{18} L_k u^k$. The certificate checks that all six
$L_k$ are nonnegative and $L_{18}>0$. Taking the corresponding linear
combination of the original recurrences gives

$$
D_n=\sum_{k=13}^{18}L_k D_{n-k}\qquad(n\ge20),
$$

since $n-12\ge8$. The certificate checks positivity for indices 2 through
19, so induction proves it for all indices. For fixed $b$, the same recurrence
holds for $H_{a,b}$ in $a$ starting at 22, since the smallest shifted index
is $a-2$. By symmetry it holds in $b$ as well. It therefore suffices to check
$3\le b\le a\le21$, exactly 190 initial polynomials.

[The verifier](verify_width_three.py) uses integer coefficient lists.
On each interval $[h,h+1]$ with $h=0,1,2,3$ as applicable, it checks
nonnegative coefficients of

$$
(1+v)^{\deg p}p\left(h+\frac1{1+v}\right).
$$

For $v\ge0$ this covers the interval except the left endpoint, obtained
by continuity. For strict signs the constant term must be positive and the
left endpoint is checked separately when $h>0$. On $[4,\infty)$ the check
uses $p(4+v)$. The zero polynomial is allowed only for weak inequalities.

## From determinants to zeros

Removing either end preserves the connected graph class, allowing a
singleton. The degree is the number of vertices minus the smallest number
of blocks in a clique partition, because every block of size $s$ has degree
$s-1$ and positive leading coefficient. Thus adding an end vertex increases
degree by zero or one, by restricting a partition or appending a singleton.

Induct simultaneously for both ends, starting with a singleton and a single
edge. Write the zeros of $W_{G-R}$ as $0>r_1>\cdots>r_d$. By induction
$W_{G-L-R}(r_j)$ has sign $(-1)^{j-1}$, since the smaller polynomial has
constant term one and its zeros alternate with those of the larger, starting
with a zero of the larger nearest zero. The positive determinant forces
$W_G(r_j)$ to have sign $(-1)^j$. Since $W_G(0)=1$, there is a root between
zero and $r_1$ and in each successive gap. If the degree is $d+1$, the
positive leading coefficient gives one more root to the left of $r_d$.
These exhaust the degree, proving simplicity and the asserted alternation.
Reversing the roles of the ends proves the other interlacing. Finally take
products over components, which may introduce repeated roots.

## Reproduction

Run from this directory with Python 3.10 or later.

~~~sh
python3 -B verify_width_three.py
python3 -B test_width_three.py
~~~

The second command is a separate regression check using order ideals. It
tests all connected cases through ten vertices at seven rational weights
and the chord determinant formula through fifteen vertices at those weights.
Only the first command is needed for the finite inequalities in the proof.
