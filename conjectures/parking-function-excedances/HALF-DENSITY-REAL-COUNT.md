# The logarithmic correction to the real-root count

Fix $d\ge1$ and set $n=2m-1-d$. Let $N_{\mathbb R}(m,d)$ count the real roots of the strict parking preference-excedance polynomial $E_{m,n}$ with multiplicity. Let $G$ and its real zero $y_*>4$ be as in the [half-density limit](HALF-DENSITY-BOUNDARY.md).

**Theorem.** For every fixed $d$,
```math
N_{\mathbb R}(m,d)=
\frac{2m}{y_*}-\frac{2(d-3)}{y_*^2G'(y_*)}\log m+O_d(1).
```
The term in $\log m$ vanishes for $d=3$ and changes sign there. For one missing space the coefficient of $\log m$ is positive, about $0.63835$.

## The determinant on the real ray

Use $y=1-1/t$. Write the normalized polynomial as $P_m=T_m+C_m$, where $T_m$ is the determinant term and $C_m$ the correction. The [fixed-deficit estimate](HALF-DENSITY-HERMITE.md#the-two-scales-of-the-correction) gives
```math
m^{3-d} C_m(y)\longrightarrow L(y)=\frac{e^{1-d}}{(d-1)!}\,y(1-y/2)^{d-1}
```
locally uniformly. Also $\deg C_m\le 2d$, so for all $y\in\mathbb C$ we have $|C_m(y)|\le A_d m^{d-3}(1+|y|)^{2d}$, by bounding the coefficients on a fixed circle.

Set $a=(n+1)/y$, $q_i=(y/m)(a-i)$ and
```math
K_m(y)=(y/m)^m\Gamma(a)\Gamma(m+1-a)/\pi .
```
Near a compact interval of the real ray $y>2$, with $m$ sufficiently large, reflection for $\Gamma$ gives $\prod_i q_i=K_m(y)\sin(\pi(a-m))$. Differentiating the reflection formula in $a$ for the product $\prod_i(a-i)$ gives
```math
T_m(y)=K_m(y)\left[
\left(1-\frac{\psi(a)-\psi(m+1-a)}{y}\right)\sin(\pi(a-m))
-\frac{\pi}{y}\cos(\pi(a-m))
\right],
```
where $\psi=\Gamma'/\Gamma$. This formula extends across the integer values of $a$. On any compact real interval in $(2,\infty)$, Stirling's expansion yields $K_m(y)=\exp(mG(y)+O_d(1))$ uniformly, with positive $K_m(y)$. In fact, putting $s=2/y$, the order-$m$ term of its logarithm is $m[\log y+s\log s+(1-s)\log(1-s)-1]=mG(y)$. The bounded shifts from $a=sm-d/y$ and the paired half-powers in the two gamma factors leave no term of order $\log m$. The digamma difference is uniformly bounded there. Moreover, on disks $|z-y|\le B/m$ about points of such an interval with fixed $B$, the same formulas give $|T_m(z)|\le C_{B,d}\exp(mG(y))$. This follows from complex Stirling with both gamma arguments in the right half-plane, and the bounded sine and cosine when $\operatorname{Im}a=O(B)$. [Gamma reflection](https://dlmf.nist.gov/5.5) · [Stirling and digamma expansions](https://dlmf.nist.gov/5.11)

In particular, $|T_m(y)|\le A\exp(mG(y))$ on compact intervals in $(2,\infty)$. At the product poles $y_i=(n+1)/i$ on those intervals, $|T_m(y_i)|\ge c\exp(mG(y_i))$ and the signs alternate, because the sine vanishes and the cosine alternates.

## The moving transition point

Put $\gamma=G'(y_*)>0$ and
```math
b_m=y_*+\frac{(d-3)\log m}{\gamma m}.
```
For any bounded real $\delta$, $mG(b_m+\delta/m)=(d-3)\log m+\gamma\delta+o(1)$. Also $L(y_*)\ne0$. Therefore there is a fixed $B_0>0$ such that on $[y_*-\epsilon,b_m-B_0/m]$, for a fixed sufficiently small $\epsilon>0$, the correction has strictly larger modulus than the determinant. This uses the strict increase of $G$ near $y_*$ and the uniform upper bound for $T_m$. Hence this interval contains no real zeros for large $m$.

Below $y_*-\epsilon$, only $O_d(1)$ real zeros can occur. Indeed all real roots have $y>1$, since the original polynomial has positive constant term and nonnegative coefficients. On the compact real interval $[1,y_*-\epsilon]$, away from small neighborhoods of $h,y_0,2$, a single term in $P_m$ dominates by the [root-location proof](HALF-DENSITY-ROOT-LOCATIONS.md). The point $h$ contributes one isolated root and $2$ contributes $d-1$ by the [Hermite theorem](HALF-DENSITY-HERMITE.md). Near $y_0$ both terms have nonvanishing real amplitudes after removing $e^{mG}$ from $T_m$ and $m^{d-3}$ from $C_m$. Their logarithmic derivatives after that normalization are uniformly bounded, since the amplitudes converge analytically to nonzero limits there. Thus $\log|T_m/C_m|$ has derivative $mG'(y)+O_d(1)<0$ on a fixed real interval about $y_0$. A real zero requires the ratio in modulus to equal one, so there is at most one there and it is simple.

Choose a product pole $x_m$ just to the right of $b_m+B_1/m$, for a large fixed $B_1>0$. The poles are separated by $O(1/m)$ near $y_*$, so $x_m=b_m+O_d(1/m)$. By choosing $B_1$ large, $|T_m(x_m)|/m^{d-3}$ is greater than any prescribed fixed constant for all large $m$. The number of roots in the interval from $b_m-B_0/m$ to $x_m$ is $O_d(1)$: include this interval in an inner disk centered at $x_m$ of radius $R/m$ for fixed $R$, and apply Jensen's bound on the outer disk of radius $2R/m$. The complex determinant estimate above and the correction bound give $\sup|P_m|\le C_{R,d}m^{d-3}$ there, while $|P_m(x_m)|\ge c_d m^{d-3}$ by dominance. The ratio bound gives the claimed uniform count.

## The roots to the right

For the lower bound on the number of real roots, take consecutive product poles starting at $x_m$ and going to the right. On any fixed interval from $x_m$ up to a large constant $Y$, monotonicity of $G$ and the pole lower bound give dominance of $T_m$ at each pole if $B_1$ is large. For $y_i\ge Y$, the exact determinant modulus at a pole is
```math
|T_m(y_i)|=\frac1m (y_i/m)^{m-1}(i-1)!(m-i)! .
```
The factorial product is at least $(m-1)!/2^{m-1}$. For fixed $Y>2e$ the resulting bound grows exponentially with $m$, uniformly at those poles. The correction grows at most polynomially because $y_i\le n+1$. Thus the alternating signs hold all the way to the largest pole. Each successive pole interval contains a real root. The count is at least $(n+1)/x_m-O(1)$.

For the matching upper bound, $T_m$ has only real zeros. In the $y$ coordinate they are eigenvalues of the real symmetric matrix obtained from $(n+1)I-\mathbf1\mathbf1^{\mathsf T}$ by conjugating with $\operatorname{diag}(i^{-1/2})$. They interlace the poles by the rank-one perturbation, so the number to the right of $x_m$ differs from the pole count by at most one. At least $2d$ of these determinant roots lie within distance one of $x_m$ for large $m$, since the poles have spacing $O(1/m)$ near $x_m$. Factoring $T_m$ over its real roots now gives, on the vertical line through $x_m$,
```math
|T_m(x_m+iv)|\ge |T_m(x_m)|(1+v^2)^d.
```
Here all other factors can only increase in modulus. The bound on $C_m$ gives $|C_m(x_m+iv)|\le C_d m^{d-3}(1+v^2)^d$, since $x_m$ stays bounded. Thus $|T_m|>|C_m|$ on the entire line by choosing $B_1$ large enough. Close the right half-plane with arbitrarily large semicircles centered at $x_m$. For each fixed sufficiently large $m$, the same strict inequality holds on those arcs since $\deg T_m=m>\deg C_m$. Rouché's theorem gives the same total number of roots to the right for $P_m$ as for $T_m$, including multiplicities. This bounds the real count there by $(n+1)/x_m+O(1)$.

Combining the bounds and expanding $(n+1)/x_m=(2m-d)/(b_m+O_d(1/m))$ proves the theorem.
