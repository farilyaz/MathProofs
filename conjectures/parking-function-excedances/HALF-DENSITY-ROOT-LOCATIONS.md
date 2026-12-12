# Root locations at the half-density boundary

Use $y=1-1/t$ and the functions from the [half-density root law](HALF-DENSITY-BOUNDARY.md):
```math
G(y)=\int_0^1\log|2-xy|\,dx,\qquad
H(y)=1-\int_0^1\frac{dx}{2-xy}.
```
Let $y_0\in(1,2)$ and $y_*>4$ be the two real zeros of $G$, and let $h\in(1,2)$ be the unique zero of $H$ below $2$. Define $\mathcal A$ to be the two conjugate arcs of $G=0$ joining $y_0$ and $y_*$, including their endpoints.

**Theorem.** If $n=2m-1-d_m$ with $1\le d_m=o(m)$, the root of largest modulus of $E_{m,n}$ is eventually unique, simple and negative. It tends to $(1-h)^{-1}$, about $-1.68457$. The second-largest modulus tends to $(y_0-1)^{-1}\approx1.35608$. On the all-real side, with $n\ge2m-1$ and $n/m\to2$, the same limit holds for the largest root, while the second-largest modulus tends to $1$.

For $d_m=1$, the finite accumulation set of the roots in the $y$ plane is exactly
```math
\{h\}\ \cup\ \mathcal A\ \cup\ [y_*,\infty).
```
The nonreal limiting root measure on either open arc has arclength density $|\nabla G|/(2\pi)$. For $d_m=1$, individual roots in the interior of the arcs are spaced by $2\pi/(m|\nabla G|)$ to leading order and lie on the $G<0$ side at normal distance $2\log m/(m|\nabla G|)$ to leading order, uniformly on compact subarcs.

The [fixed-deficit theorem](HALF-DENSITY-HERMITE.md) gives the extra roots near $t=-1$ and the change in arc displacement as more spaces are removed.

## The arcs and the isolated limit

For $y=a+ib$ with $b>0$, the derivative $\partial_b G$ is positive, since each integrand has derivative $x^2b/|2-xy|^2$. As $b\to\infty$, $G(a+ib)$ tends to infinity. Thus for each $a\in(y_0,y_*)$ the upper arc contains exactly one point with real part $a$, and for other real parts there are no upper-arc points. The implicit function theorem gives smoothness off the real line. Continuity of $G$ and strict increase in $b$ give height tending to zero at both endpoints. For the endpoint assertion the heights stay bounded by the uniform growth estimate for $G$ at infinity. Reflecting gives the lower arc. Off the real ray $[2,\infty)$, $G$ is harmonic, so distributional integration by parts across the smooth level set gives $\Delta\max(0,G)=|\nabla G|$ times arclength there. This proves the stated density and shows that every neighborhood of an open-arc point or an endpoint contains positive limiting mass.

For nonreal $y$, the integrand of $1-H(y)$ has imaginary part of the same strict sign as $\operatorname{Im}y$ for $x>0$. Hence $H$ has no nonreal zeros. On $(-\infty,2)$, $H$ decreases strictly, $H(1)=1-\log 2>0$, and $H(y)\to-\infty$ as $y\uparrow2$. Its zero $h$ is simple. At $h$, strict Jensen inequality for the nonconstant positive function $(2-xh)^{-1}$ gives
```math
G(h)=-\int_0^1\log\frac1{2-xh}\,dx>-\log\int_0^1\frac{dx}{2-xh}=0.
```
Thus $h<y_0$. Equivalently, $h$ solves $\log(2/(2-h))=h$. The location of $y_0$ above one follows from $G(1)>0$.

Recall the normalized determinant product $\prod_i q_i(y) H_m(y)$ and the correction $C_m(y)$, with $q_i=(n+1-iy)/m$. For sublinear deficits the correction is subexponentially bounded on each compact set. On compact subsets of $\{G>0\}\setminus[2,\infty)$ where $H\ne0$, the product term dominates and there are eventually no roots. On a small disk about $h$, divide the polynomial by the nonvanishing product: it tends locally uniformly to $H$, so there is exactly one simple root there for all large $m$. Conjugation makes it real. These arguments also apply on the all-real side by taking the correction zero.

For a small fixed $\eta>0$, the closed disk $|y-1|\le y_0-1-\eta$ lies to the left of $y_0$. There $G>0$, since $G(a+ib)\ge G(a)$ and $G(a)>0$ for $a<y_0$. Choose $\eta<y_0-h$. The disk contains $h$, and the preceding argument shows there is exactly one zero in it. Under $t=(1-y)^{-1}$, larger modulus means smaller $|y-1|$, so this proves eventual uniqueness and the limit for the largest-modulus root. On the deficit side the root measure puts positive mass in every neighborhood of $y_0$, yielding other roots with $|y-1|$ arbitrarily close to $y_0-1$. Taking $\eta$ arbitrarily small gives the second-largest limit.

On the all-real side, the poles of $H_m$ are $(n+1)/i$ for $1\le i\le m$. The function decreases between poles, with opposite infinite limits at the ends of each interior interval. It has exactly one root below the smallest pole by the same monotonicity and its limit one at minus infinity. Thus the second smallest $y$ is between $(n+1)/m$ and $(n+1)/(m-1)$, both tending to two. All these roots have $y>1$, since the original roots are negative, so this gives the second-largest modulus in $t$.

## The complete accumulation set for one missing space

For $d_m=1$ the correction is exactly $y/m^2$. On a compact subset of $\{G<0\}$, including portions of the real ray, the determinant contribution decays exponentially uniformly. To see this, bound each log factor from above by $\log\max(\epsilon,|q_i(y)|)$. For fixed $\epsilon>0$ the corresponding normalized sums converge uniformly on compacts to $\int_0^1\log\max(\epsilon,|2-xy|)\,dx$. The integrals decrease to the continuous function $G$ and hence converge uniformly on compacts by Dini's theorem. Omitting one log factor for each determinant minor costs at most $-\log\epsilon$ in this upper bound. Taking $\epsilon$ small enough proves the exponential estimate on the given compact set. Since $G(0)>0$, the correction is bounded below there by a positive constant times $m^{-2}$. This excludes zeros from $\{G<0\}$ in the limit. The positive region off the ray has already been handled, including the isolated root at $h$. The arc and real ray segment $[y_*,\infty)$ are all in the support of the limiting root measure. This proves that the stated set contains exactly the finite accumulation points.

## Individual roots along the arcs

Fix a point of an open arc, and work in a small simply connected neighborhood off the real ray. Take
```math
g(y)=\int_0^1\operatorname{Log}(2-xy)\,dx,\qquad
g_m(y)=\frac1m\sum_i\operatorname{Log}(q_i(y)),
```
so $\operatorname{Re}g=G$. The logarithms can use the principal branch there. For $d_m=1$, $q_i=2-1/m-(i/m)y$; Taylor expansion and the first Riemann-sum correction give
```math
m(g_m-g)=\frac12\big(\operatorname{Log}(2-y)-\log 2\big)-\int_0^1\frac{dx}{2-xy}+O(m^{-1})
```
locally uniformly. The estimate follows by expanding the log at $2-(i/m)y$ and applying the trapezoidal rule to the analytic integrands in the integration variable $x$. Write $A_m=H_m e^{m(g_m-g)}$, which tends locally uniformly to an analytic nonvanishing function near the arc point. The exact equation is $e^{m g(y)}A_m(y)=-y/m^2$. Taking any local analytic logarithm of $A_m/y$ rewrites it as
```math
g(y)+\frac1m\operatorname{Log}\!\big(A_m(y)/y\big)
=\frac{-2\log m+(2k+1)\pi i}{m},\qquad k\in\mathbb Z .
```
Here the logarithm may use any single branch on the neighborhood, since changing branches only shifts the indices. The left side and its derivative tend locally uniformly to $g$ and $g'$. At the arc point $g'\ne0$ because $\partial_bG\ne0$. On a small disk the functions on the left are eventually one-to-one, by making their derivatives uniformly close to the same nonzero number and integrating along straight segments. Their inverse functions exist on a common smaller neighborhood of the image point, by Rouché's theorem, and there they and their derivatives converge to the inverse of $g$ and its derivative. This gives one simple root for each lattice value in that neighborhood, and these are all the roots in the corresponding inverse neighborhoods. Consecutive lattice values differ by $2\pi i/m$, yielding local spacing $2\pi/(m|g'|)$ to leading order along the arc. The real part of the equation gives $G(y)=-2\log m/m+O(1/m)$ for these roots. Since $|g'|=|\nabla G|$, the asserted inward normal distance follows by Taylor expansion about the level set. Finitely many such neighborhoods cover any compact subarc.
