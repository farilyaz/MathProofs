# A sharp boundary for real-rooted parking excedances

Let $E_{m,n}(t)$ be the strict preference-excedance polynomial. The [half-density theorem](HALF-DENSITY.md) proves all roots real for $n\ge2m-1$. Remove at least one and $o(m)$ spaces from that boundary, and a positive fraction of the roots are nonreal.

**Theorem.** Let $y_*>4$ be the unique solution of
```math
\log 2-1+\frac{y_*-2}{y_*}\log\frac{y_*-2}{2}=0.
```
Suppose $m\to\infty$, $n=2m-1-d_m$, and $1\le d_m=o(m)$. The proportion of nonreal roots of $E_{m,n}$, counted with multiplicity, tends to $1-2/y_*\approx0.621066$. This includes $n=2m-2$ and any fixed larger deficit. In the coordinate $y=1-1/t$, the full limiting root measure is $(2\pi)^{-1}\Delta U$, where $\Delta$ is the distributional plane Laplacian and
```math
U(y)=\max\{0,G(y)\},\qquad G(y)=\int_0^1\log|2-xy|\,dx.
```

The [root-location theorem](HALF-DENSITY-ROOT-LOCATIONS.md) describes the arcs, local spacing, and the isolated largest-modulus root.

## The correction at one terminal spot

There are $K=m-1$ relevant terminal spots. For $n=2m-2$ they start at spot $m$, so exactly one row has weight one at a terminal spot: the last car at spot $m$. Use the terminal argument of the [determinant proof](HALF-DENSITY.md#exact-summation-over-the-terminal-spaces) with artificial weight $t$ there and with the complementary category adjusted to keep the row total $d_m=m+(n-m)t$. The determinant sum remains valid for these grouped weights, for instance first on $0<t<1$ where they are positive. Recovering the true weights moves mass $1-t$ from the complement to spot $m$ in the last row.

Fix the preferences of the other cars. Moving the last car from outside the terminal block to its first spot changes only the suffix test of length $K$. A word is lost exactly when the other $K$ cars all prefer the terminal block and their terminal word parks in those $K$ spots. There are $(K+1)^{K-1}=m^{m-2}$ such words by the ordinary circular count, and each of those $K$ preferences has weight $t$. Hence, as a polynomial identity,
```math
E_{m,2m-2}(t)
=\det\!\left(\operatorname{diag}(i+(2m-1-i)t)-t\mathbf1\mathbf1^{\mathsf T}\right)
 -(1-t)m^{m-2}t^{m-1}.
```
Equivalently, put $q_i(y)=2-1/m-(i/m)y$ and
```math
P_m(y)=m^{-m}t^{-m}E_{m,2m-2}(t)
=\prod_{i=1}^m q_i(y)-\frac1m\sum_{i=1}^m\prod_{j\ne i}q_j(y)+\frac{y}{m^2},
\qquad t=(1-y)^{-1}.
```
The right side defines a degree-$m$ polynomial. Its leading term comes from the constant coefficient of $E_{m,2m-2}$, and $y=1$ is not a root for $m\ge3$ because the all-excedance word $(2,3,\ldots,m+1)$ succeeds when $2m-2\ge m+1$. Thus the two polynomials' zeros correspond with multiplicity and preserve reality.

## An exact six-car counterexample

For $m=6$ and $n=10$, the correction gives
```math
E_{6,10}(t)=720+13320t+83376t^2+230376t^3+295091t^4+157736t^5+24636t^6.
```
Writing $F=E_{6,10}$, evaluation at $t=-1/2$ gives $F=47/8$, $F'=-585/4$, and $F''=25499/2$. In particular $FF''-(F')^2=214057/4>0$. For a real-rooted polynomial at a real point off its roots, the same difference divided by $F^2$ is the derivative of $F'/F$, equal to minus the sum of the inverse squared distances to the roots. Thus $E_{6,10}$ has a nonreal conjugate pair.

## A growing deficit from the all-real boundary

Let $d=d_m$ and $K=m-1$. The last $K$ spots start at $m-d+1$. For all but the last $d$ cars these spots all have weight $t$. For the last $d$ cars, the exceptional cells (weight one) lie among the first $d$ spots of the block. Each such spot belongs to a suffix of length at least $m-d$.

Begin with artificial terminal weights all equal to $t$, with the same total weight $d_i=i+(n-i)t$ per row. This is done by changing the weight in each exceptional cell from one to $t$ and adding $1-t$ to a distinct outside spot in the same row. The outside spots are at or below that car's index, and there are $m-d\ge d$ of them for large $m$. Their original weight is one, so the adjusted weight is $2-t$. The artificial model again has the determinant sum, by the terminal argument in the half-density theorem.

Undo these moves one at a time. For $0<t<1$, each move transfers positive mass $1-t$ from the complement to an exceptional terminal cell. With the other cars fixed, this can only destroy success. The difference between the artificial and actual sums is $(1-t)$ times a sum of weighted assignments of the other $m-1$ cars, over the list of moves. An assignment contributes precisely when the move creates a failure. A newly failed suffix contains the exceptional cell, so has length at least $m-d$. That suffix must already contain at least $m-d$ of the other $m-1$ cars. Thus at most $d-1$ of their preferences are outside the full terminal block. This description is a polynomial identity since it holds for $0<t<1$.

In the coordinate $y=1-1/t$, write
```math
P_m(y)=m^{-m}t^{-m}E_{m,n}(t)
=\prod_{i=1}^m q_i(y)-\frac1m\sum_i\prod_{j\ne i}q_j(y)+C_m(y),
\qquad q_i(y)=\frac{n+1-iy}{m}.
```
For large $m$, $n\ge m+1$, so the all-excedance word still succeeds and the change of coordinates preserves all $m$ roots. The polynomial $C_m$ is the negative of the normalized loss just described. When dividing a loss term by $t^m$, each terminal factor $t$ becomes one, each weight one becomes $1-y$, an adjusted outside weight $2-t$ becomes $1-2y$, and the factor $1-t$ becomes $-y$. At most $d$ of the other rows have exceptional terminal cells, and at most $d-1$ preferences are outside. Every term therefore has degree at most $2d$ in $y$.

For each move the number of contributing assignments is at most
```math
\sum_{s=0}^{d-1}\binom{m-1}{s}n^s(m-1)^{m-1-s}=m^{m-1}e^{o(m)},
```
where the equality is at exponential scale, using $d=o(m)$ and $n/m\to2$. There are at most $d^2$ moves and each normalized term has size at most $B^{2d}$ on any fixed compact set, for a constant $B$ depending only on the set. It follows that $\sup |C_m|\le e^{o(m)}$ on each compact set. In the other direction, at $t=1/2$ (that is, $y=-1$) no terms cancel. One move alone loses every parking word of the other $m-1$ cars in the terminal $m-1$ spaces. Before the move all those words succeed, and afterwards the full terminal suffix is over capacity. Such words have weight at least $t^{m-1}$ each. The circular count consequently gives $C_m(-1)\ge m^{-2}$.

These bounds imply $m^{-1}\log|C_m|\to0$ in $L^1_{\rm loc}(\mathbb C)$. Indeed, subharmonic compactness applies by the local upper bounds and the lower bound at $-1$. Any subsequential limit is subharmonic and at most zero. The submean inequality on every disk centered at $-1$, followed by $L^1$ convergence, forces its disk average to be at least zero. Thus the limit is zero almost everywhere on every such disk. Uniqueness gives convergence of the full sequence.

## The limiting root measure

Off the ray $[2,\infty)$, the factors $q_i$ are bounded away from zero uniformly on compact sets for large $m$. The first two terms are their product times the factor
```math
H_m(y)=1-\frac1m\sum_i q_i(y)^{-1}
\ \longrightarrow\ H(y)=1-\int_0^1\frac{dx}{2-xy}.
```
The logarithm of the product's modulus divided by $m$ converges locally uniformly there to $G(y)$. Where $G>0$ and $H\ne0$, the product contribution dominates $C_m$ exponentially, locally uniformly. From every subsequence, extract one along which $m^{-1}\log|C_m|\to0$ almost everywhere. Where $G<0$, the correction then dominates almost everywhere along that subsequence. Thus $m^{-1}\log|P_m|\to U$ almost everywhere along it. The excluded ray has area zero, $H$ is analytic and nonzero at zero, and the zero set of the nonconstant harmonic function $G$ off the ray has area zero.

On every compact set $m^{-1}\log|P_m|$ is uniformly bounded above, by the polynomial formula. It does not tend locally uniformly to minus infinity, since $G(0)=\log2$ and $H(0)=1/2$. Subharmonic compactness gives a further $L^1_{\rm loc}$ convergent subsequence, whose limit must equal $U$ almost everywhere by the pointwise comparison. This proves $L^1_{\rm loc}$ convergence for the entire sequence, and applying the distributional Laplacian shows vague convergence of the normalized root measures to $(2\pi)^{-1}\Delta U$. [Subharmonic compactness, Dinh and Sibony, Theorem 2.4.5](https://people.math.harvard.edu/~demarco/Math274/DinhSibony_Introduction.pdf#page=28)

To see that no mass escapes, write
```math
G(y)=-1+\int_2^\infty\frac{2}{s^2}\log|y-s|\,ds.
```
This follows by substituting $s=2/x$. It also shows that $G$ is continuous, by local integrability of the logarithm against the bounded density and integrability at infinity. Further, $G(y)=\log|y|-1+o(1)$ uniformly as $|y|\to\infty$. For this estimate one can write $G(y)-\log|y|=\int_0^1\log|x-2/y|\,dx$, whose limit is $-1$. On $x\le4/|y|$ the difference of the integrals from $\log x$ tends to zero by rescaling and the uniform integrability of the one-dimensional logarithmic singularity. On the remaining interval the integrand difference is bounded by $C/(|y|x)$. Thus $U-G$ has compact support. Its distributional Laplacian has total mass zero, as is seen by testing with a smooth cutoff equal to one on a neighborhood of that support. Since $(2\pi)^{-1}\Delta G$ has mass one, so does $(2\pi)^{-1}\Delta U$. The convergence of the root measures is therefore weak.

## Counting the real roots

On the real axis below $2$, $G$ decreases from positive values to $G(2)=\log2-1<0$, crossing zero once. Above $2$, direct integration gives
```math
G(y)=\log2-1+\frac{y-2}{y}\log\frac{y-2}{2}.
```
It is negative on $[2,4]$, strictly increases for $y>4$, and crosses zero exactly at $y_*$. Near every real point outside the ray where $G>0$, $U=G$ is harmonic. Where $G<0$, $U=0$ locally. Near points of the ray above $y_*$, $U=G$ and its Laplacian gives the density $2/y^2$ on that ray. There is no atom at either real zero of $G$, since a continuous subharmonic function has an atom-free Laplacian (a positive atom would force a logarithmic singularity by the circular mean formula). Hence the limiting measure assigns mass $2/y_*$ to the entire real axis. By the closed-set bound for weak convergence, this bounds the upper limit of the proportion of real roots.

For the matching lower bound, evaluate $P_m$ at the real product poles $y_i=(n+1)/i$. The determinant contribution at $y_i$ is $-\prod_{j\ne i}q_j(y_i)/m$. Its sign alternates with $i$ and its modulus before division by $m$ is
```math
\left(\frac{y_i}{m}\right)^{m-1}(i-1)!(m-i)! .
```
On any fixed interval $[y_*+\epsilon,L]$, Stirling's formula shows that its logarithm divided by $m$ tends uniformly to $G(y_i)>0$. Thus the determinant contribution dominates the subexponentially bounded correction term at every pole in that interval for large $m$. Consecutive such poles have opposite signs of $P_m$, putting a real zero in each interval between them. The count of poles divided by $m$ tends to $2/(y_*+\epsilon)-2/L$. Letting $\epsilon$ decrease to zero and $L$ increase to infinity gives the matching lower bound $2/y_*$. Subtracting from one proves the limit for the nonreal proportion.
