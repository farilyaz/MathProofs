# A sharp boundary for real-rooted parking excedances

Let $E_{m,n}(t)$ be the strict preference-excedance polynomial. The [half-density theorem](HALF-DENSITY.md) proves all roots real for $n\ge2m-1$. At the next street length, $n=2m-2$, a positive fraction of the roots are nonreal.

**Theorem.** Let $y_*>4$ be the unique solution of
```math
\log 2-1+\frac{y_*-2}{y_*}\log\frac{y_*-2}{2}=0.
```
For $m\to\infty$, the proportion of nonreal roots of $E_{m,2m-2}$, counted with multiplicity, tends to $1-2/y_*\approx0.621066$. In the coordinate $y=1-1/t$, the full limiting root measure is $(2\pi)^{-1}\Delta U$, where $\Delta$ is the distributional plane Laplacian and
```math
U(y)=\max\{0,G(y)\},\qquad G(y)=\int_0^1\log|2-xy|\,dx.
```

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

## The limiting root measure

Off the ray $[2,\infty)$, the factors $q_i$ are bounded away from zero uniformly on compact sets for large $m$. The first two terms are their product times the factor
```math
H_m(y)=1-\frac1m\sum_i q_i(y)^{-1}
\ \longrightarrow\ H(y)=1-\int_0^1\frac{dx}{2-xy}.
```
The logarithm of the product's modulus divided by $m$ converges locally uniformly there to $G(y)$. Where $G>0$ and $H\ne0$, the product contribution dominates $y/m^2$ exponentially. Where $G<0$ and $y\ne0$, the correction dominates. Accordingly $m^{-1}\log|P_m(y)|\to U(y)$ locally uniformly on these two open sets. Their union has full plane measure: the ray has measure zero, $H$ is analytic and nonzero at zero, and the zero set of the nonconstant harmonic function $G$ off the ray has area zero.

On every compact set $m^{-1}\log|P_m|$ is uniformly bounded above, by the polynomial formula. It does not tend locally uniformly to minus infinity, since $G(0)=\log2$ and $H(0)=1/2$. Subharmonic compactness gives an $L^1_{\rm loc}$ convergent subsequence from every subsequence. Its limit must equal $U$ almost everywhere by the convergence on the full-measure open set. This proves $L^1_{\rm loc}$ convergence for the entire sequence, and applying the distributional Laplacian shows vague convergence of the normalized root measures to $(2\pi)^{-1}\Delta U$. [Subharmonic compactness, Dinh and Sibony, Theorem 2.4.5](https://people.math.harvard.edu/~demarco/Math274/DinhSibony_Introduction.pdf#page=28)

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

For the matching lower bound, evaluate $P_m$ at the real product poles $y_i=(2m-1)/i$. The determinant contribution at $y_i$ is $-\prod_{j\ne i}q_j(y_i)/m$. Its sign alternates with $i$ and its modulus before division by $m$ is
```math
\left(\frac{y_i}{m}\right)^{m-1}(i-1)!(m-i)! .
```
On any fixed interval $[y_*+\epsilon,L]$, Stirling's formula shows that its logarithm divided by $m$ tends uniformly to $G(y_i)>0$. Thus the determinant contribution dominates the correction term at every pole in that interval for large $m$. Consecutive such poles have opposite signs of $P_m$, putting a real zero in each interval between them. The count of poles divided by $m$ tends to $2/(y_*+\epsilon)-2/L$. Letting $\epsilon$ decrease to zero and $L$ increase to infinity gives the matching lower bound $2/y_*$. Subtracting from one proves the limit for the nonreal proportion.
