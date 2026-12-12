# Hermite roots near minus one for a fixed parking deficit

Fix an integer $d\ge1$ and set $n=2m-1-d$. Use $y=1-1/t$ and the normalized polynomial $P_m(y)=m^{-m}t^{-m}E_{m,n}(t)$ of the [half-density root law](HALF-DENSITY-BOUNDARY.md). Put $D=d-1$ and let $\operatorname{He}_D$ be the probabilists' Hermite polynomial.

**Theorem.** In a fixed sufficiently small disk about $t=-1$, there are exactly $D$ roots for all large $m$. They are simple and real. If $x$ ranges over the zeros of $\operatorname{He}_D$, the roots in this disk can be labelled by
```math
t=-1-\frac{2x}{\sqrt{3m}}+o(m^{-1/2}).
```
More precisely, locally uniformly for complex $u$,
```math
m^{2-D/2}P_m(2+u/\sqrt m)
\ \longrightarrow\
\frac{2e^{-D}}{3^{D/2}D!}\operatorname{He}_D(-\sqrt3\,u/2).
```
At the open nonreal arcs, the normal displacement also depends on the deficit: in the notation of the [root-location theorem](HALF-DENSITY-ROOT-LOCATIONS.md), the nearby roots satisfy $G(y)=(d-3)\log(m)/m+O(m^{-1})$ locally along either arc. The displacement is toward $G<0$ for $d=1,2$, of order at most $m^{-1}$ for $d=3$, and toward $G>0$ for $d\ge4$.

The [real-root counting refinement](HALF-DENSITY-REAL-COUNT.md) gives the logarithmic correction to the total number of real roots.

## Factorization by the unconstrained outside preferences

Use the transfer construction from the half-density proof. A move of weight $1-t$ sends a special car from outside the terminal $m-1$ spaces to a terminal spot at or below its index. The regular rows, indexed $1\le i\le M=m-d$, always assign weight $t$ to each terminal spot. Their total outside weight, divided by $t$, is $b_i=M-iy$. The remaining $d$ rows are special. For fixed choices of which regular rows are outside, the transfer loss on all other choices is invariant under permutation of the regular labels. Therefore the normalized correction can be grouped exactly by the number $r$ of regular rows outside the terminal block:
```math
C_m(y)=m^{-m}\sum_{r=0}^{D}B_{m,r}(y)e_r(b_1,\ldots,b_M).
```
Here $e_r$ is the elementary symmetric polynomial, with $e_0=1$, and $B_{m,r}$ includes the normalized weights of the special rows, the moving-cell factor $y$, and the sum over terminal choices. The sum stops at $D$ because a loss requires a newly failed suffix of size at least $M$ and at most $m-1$ other cars, leaving at most $D$ outside.

For fixed $d$ and on each fixed compact $y$-set, $\lvert B_{m,r}(y)\rvert\le C m^{m-r-2}$. To see this, fix the mover, a set of $r$ regular outside labels whose weights are already accounted for, and a newly failed suffix of length $k$. Before the move there are exactly $k$ of the other cars in that suffix, and they pass all the shorter tests inside it. So their terminal words form ordinary parking functions on $k$ spots, giving $(k+1)^{k-1}=O(m^{k-1})$ choices. Let $a$ denote the number of special cars outside the full terminal block, and $s$ the number of other cars in the terminal block but outside this suffix. Then $k=m-1-r-a-s$. There are at most $O(m^s)$ ways to choose the $s$ labels and put them in their permitted positions, since there are at most $d-1$ such positions. The identity of special outside cars has only boundedly many possibilities, and their outside weights after summation are $O(m^a)$. All other special factors are bounded on compacts, with the number of these factors bounded by $d$. Multiplying gives the uniform bound, and summing over the boundedly many possible moves and suffix lengths preserves it.

For $r=D$, a loss is possible only when $k=M$, with all $M$ remaining cars in that suffix. The smallest affected suffix of size $M$ starts at spot $m$, whose only exceptional cell is in row $m$. Thus the move must be the one at that cell. Every other car has weight $t$ at all spots of this suffix, irrespective of which artificial transfers have already been undone. The entire loss count in that case comes from parking these $M$ cars in the $M$ spots. It follows exactly that
```math
B_{m,D}(y)=y(M+1)^{M-1}.
```

## The two scales of the correction

For bounded $y$, $m^{-2r}e_r(b_1,\ldots,b_M)=(1-y/2)^r/r!+O(1/m)$ for each fixed $r$. Indeed, $\sum_i b_i/m^2=1-y/2+O(1/m)$ and the terms with repeated indices in the $r$th power of this sum are $O(1/m)$ after normalization. Also $(M+1)^{M-1}=e^{-D}m^{m-D-2}(1+O(1/m))$. Using the coefficient bounds, every term with $r<D$ is at most $O(m^{r-2})$. Hence, locally uniformly,
```math
m^{2-D}C_m(y)=\frac{e^{-D}}{D!}\,y(1-y/2)^D+O(m^{-1}).
```
In a small fixed disk about $y=2$, the determinant term decays exponentially, as follows from the [uniform truncated-log estimate](HALF-DENSITY-ROOT-LOCATIONS.md#the-complete-accumulation-set-for-one-missing-space). That estimate uses the factors $q_i=(n+1-iy)/m$ and remains valid for every fixed deficit. Rouché's theorem and the last display therefore give exactly $D$ roots near $y=2$.

To locate them, set $y=2+u/\sqrt m$. Then
```math
\sum_{i=1}^M\frac{b_i}{m^{3/2}}\to-u/2,\qquad
\sum_{i=1}^M\frac{b_i^2}{m^3}\to\int_0^1(1-2x)^2\,dx=\frac13,\qquad
\max_i|b_i/m^{3/2}|=O(m^{-1/2}).
```
These statements are uniform on compact sets of $u$. Expanding the logarithm of the generating product shows
```math
\prod_{i=1}^M(1+v b_i/m^{3/2})\ \longrightarrow\ \exp(-uv/2-v^2/6)
```
locally uniformly in $(u,v)$. Taking coefficients in $v$ gives $e_r=O(m^{3r/2})$ and
```math
m^{-3D/2}e_D\longrightarrow \frac{1}{3^{D/2}D!}\operatorname{He}_D(-\sqrt3\,u/2).
```
This is the Hermite generating function with argument $-\sqrt3\,u/2$ and generating variable $v/\sqrt3$. The bound on $B_{m,r}$ makes every $r<D$ term $O(m^{r/2-2})$, negligible compared with the $m^{D/2-2}$ scale. Substituting the exact top coefficient and the exponentially small determinant proves the claimed limit. Since the Hermite zeros are simple and real, small conjugation-invariant disks about them each contain exactly one simple real root of the rescaled polynomial by Rouché. These account for all $D$ roots near $y=2$. Finally $t=-1+u/\sqrt m+O(m^{-1})$ on the stated scale. [Hermite generating functions](https://dlmf.nist.gov/18.12) · [Zeros of orthogonal polynomials](https://dlmf.nist.gov/18.2)

## Displacement of the nonreal arcs

Off the ray near an open arc, write the determinant term as $e^{mg(y)}A_m(y)$ with $g$ from the [arc phase equation](HALF-DENSITY-ROOT-LOCATIONS.md#individual-roots-along-the-arcs). The same log expansion now uses $q_i=2-d/m-(i/m)y$, replacing the integral term of the first correction by $-d\int_0^1(2-xy)^{-1}\,dx$. In particular $A_m$ tends to a nonzero analytic function there. The first correction limit above writes $C_m=m^{D-2}L_m$, with $L_m$ tending to a nonzero analytic function off the real points $0,2$. Thus near the nonreal arc, the zero equation becomes
```math
g(y)+m^{-1}\operatorname{Log}(A_m(y)/L_m(y))
=\frac{(d-3)\log m+(2j+1)\pi i}{m},\qquad j\in\mathbb Z .
```
As in the one-space case, the analytic change of coordinate on the left is locally invertible for all large $m$, since $g'$ is nonzero on the arcs. Taking real parts gives the signed displacement; the spacing remains $2\pi/(m|\nabla G|)$ to leading order.
