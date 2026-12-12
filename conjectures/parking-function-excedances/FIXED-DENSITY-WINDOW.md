# The critical window of the fixed-density root transition

Let $E_{m,n}(t)$ be the strict preference-excedance polynomial and $Q_{m,n}(t)=\prod_{i=1}^m(i+(n-i)t)$. Suppose $m/n\to\rho\in(1-e^{-1},1)$ and put $r=n-m$. The [fixed-density transition](FIXED-DENSITY.md) occurs at the solution $t_c>1$ of $\Lambda_\rho(t_c)=1$. For finite $n$ use the center $t_{c,n}$ defined for all sufficiently large $n$ by
```math
\lambda_n(t_{c,n})=1,\qquad \lambda_n(t)=\sum_{i=1}^m\frac{t}{i+(n-i)t}.
```
Set
```math
\kappa=(1-\rho)\Lambda_\rho'(t_c)>0,\qquad
\sigma^2=\int_0^\rho p(x)(1-p(x))\,dx>0,\qquad
p(x)=\frac{(1-\rho)t_c}{x+(1-x)t_c}.
```
Let $\phi$ and $\Phi$ be the standard normal density and distribution function, with their entire extensions, and define $f(u)=\phi(u)-u\Phi(-u)$.

**Theorem.** Locally uniformly for complex $z$,
```math
\sqrt n\,\frac{E_{m,n}(t_{c,n}+z/\sqrt n)}{Q_{m,n}(t_{c,n}+z/\sqrt n)}
\ \longrightarrow\ \frac{e\sigma}{1-\rho}\,f\!\left(\frac{\kappa z}{\sigma}\right).
```
The function $f$ has infinitely many zeros. All are simple and lie in the open left half-plane off the real axis. Each gives a unique nearby nonreal root of the finite polynomial on the $1/\sqrt n$ scale about $t_{c,n}$. In particular the nearest-root distance from $t_{c,n}$ is asymptotic to $\sigma d_*/(\kappa\sqrt n)$, where $d_*=\min\{|u|: f(u)=0\}$. At the center the real parking probability is asymptotic to $e\sigma/((1-\rho)\sqrt{2\pi n})$. At 80% occupancy this is approximately $2.09366/\sqrt n$, and $t_c\approx1.86641$.

## The terminal spaces

The functions $\lambda_n$ and their first derivatives converge locally uniformly near the positive real point $t_c$ to $\Lambda_\rho$ and its derivative, by Riemann sums. Because $\Lambda_\rho'(t_c)>0$ and each $\lambda_n$ is strictly increasing on the positive real line, $t_{c,n}$ exists uniquely for large $n$ and tends to $t_c$.

Take real $z$ and set $t=t_{c,n}+z/\sqrt n$. Under the tilted product law for preferences, let $J$ count the cars preferring one of the last $r$ spots. Every such spot exceeds all car indices, so $J$ is a sum of independent Bernoulli variables with parameters $r t/(i+(n-i)t)$. Its mean is $r\lambda_n(t)$ and its variance divided by $n$ tends to $\sigma^2$ by Riemann sums. The bounded summands and the variance tending to infinity give the Lindeberg condition. Hence
```math
(J-r)/\sqrt n\ \Longrightarrow\ N(\kappa z,\sigma^2).
```
The scaled variables have bounded second moments. In particular these conclusions use the finite-$n$ center even when $m/n-\rho$ decays more slowly than $1/\sqrt n$.

Given which cars prefer these spots, their preferences are independent and uniform among the $r$ spots. By the circular parking count, the conditional probability of passing the first $r$ suffix tests, given $J=j$, is
```math
b_r(j)=
\begin{cases}
(r-j+1)(r+1)^{j-1}/r^j,&0\le j\le r,\\
0,&j>r.
\end{cases}
```
For $j=0$ this equals one. [Kenyon and Yin, generalized parking-function enumeration](https://arxiv.org/abs/2103.17180)

Write $R_{n,r}(t)=\mathbb E b_r(J)$ for the truncated success probability. On $J\le r$ the formula equals $(r-J+1)(1+1/r)^{J-1}/r$. Since $J/r\to1$ in probability, the exponential factor tends to $e$, and it is bounded by $e$ on $J\le r$. Bounded second moments and the normal limit therefore give
```math
\sqrt n R_{n,r}(t)\ \longrightarrow\
\frac{e}{1-\rho}\,\mathbb E[(-G)_+]
=\frac{e\sigma}{1-\rho}f(\kappa z/\sigma),\qquad G\sim N(\kappa z,\sigma^2).
```

## The earlier spaces contribute a smaller error

For $1\le\ell\le m$ let $T_\ell$ count the preferences in the $\ell$ spots immediately preceding the last $r$ spots. The full suffix count there is $J+T_\ell$. The expected number of preferences at spot $j\le m$ is
```math
\lambda_n(t)-(t-1)\sum_{i=j}^m\frac1{i+(n-i)t}.
```
It follows, uniformly in $\ell$, that $\mathbb E T_\ell\le \ell+C\ell/\sqrt n-c\ell^2/n$ with $c>0$. The bound uses $t$ in a compact interval about $t_c>1$, so the denominators are at most a constant times $n$. Also $T_\ell$ is a sum of independent Bernoulli variables with variance at most $C\ell$. The constants can be chosen uniformly for real $z$ in a fixed compact interval.

Fix $\epsilon>0$. For $\ell\le n^{4/5}$, the mean excess over $\ell$ is bounded by a constant, by maximizing the quadratic in $\ell$. The event $T_\ell>\ell+\epsilon\sqrt n$ therefore requires an upward deviation of at least $\epsilon\sqrt n/2$. Bernstein's bound gives probability at most $\exp(-c_\epsilon n^{1/5})$ there. For $\ell>n^{4/5}$ the mean is below $\ell$ by at least $c\ell^2/(2n)$ for all large $n$. Using variance at most $Cn$ and the resulting deviation of order at least $n^{3/5}$ gives the same exponential bound, by applying Bernstein at a fixed constant times $n^{3/5}$. A union bound shows
```math
\mathbb P\big(T_\ell>\ell+\epsilon\sqrt n\text{ for some }\ell\big)=o(n^{-1/2}).
```
This estimate is unconditional. On $J\le r-\epsilon\sqrt n$, any failure beyond the first $r$ tests requires that event. For $r-\epsilon\sqrt n<J\le r$, the conditional probability $b_r(J)$ of passing the first $r$ tests is at most $e(\epsilon\sqrt n+1)/r$. Thus the difference between the truncated and full success probabilities, multiplied by $\sqrt n$, has upper limit at most $e\epsilon/(1-\rho)$. Sending $\epsilon$ to zero proves the real limit for the full probability.

## Complex convergence and root locations

For complex $z$ in a fixed compact disk put $t=t_{c,n}+z/\sqrt n$. Positivity of the coefficients gives
```math
\left|\frac{E_{m,n}(t)}{Q_{m,n}(t)}\right|
\le R_n(|t|)\prod_{i=1}^m\frac{i+(n-i)|t|}{|i+(n-i)t|},
\qquad R_n=E_{m,n}/Q_{m,n}.
```
The product is bounded on that disk uniformly in $n$. In fact, $\operatorname{Re}t$ stays bounded away from zero and $|t|-\operatorname{Re}t=O(1/n)$, so each factor is at most $1+C/n$. Also $\sqrt n R_n(|t|)$ is uniformly bounded there, because it is at most $\sqrt n R_{n,r}(|t|)$ and $b_r(j)\le e(r-j+1)_+/r$ for integer $j$. Cauchy–Schwarz and the Bernoulli mean and variance bounds give $\mathbb E|J-r|=O(\sqrt n)$ for these real tilts. The rescaled analytic family is therefore locally bounded. Every subsequential holomorphic limit agrees on the real axis with the derived formula, so the identity theorem gives locally uniform convergence to that formula.

For the limiting function the Gaussian integral gives, by continuation from real $u$,
```math
f(u)=\phi(u)\int_0^\infty x e^{-x^2/2-u x}\,dx.
```
It is positive on the real axis, tends to zero as $u\to+\infty$, and satisfies $f(u)\sim -u$ as $u\to-\infty$ by its real Gaussian formula. It is entire of order at most two by the integral bound. If it had finitely many zeros, Hadamard factorization would write it as a polynomial times the exponential of a quadratic polynomial. Since $f$ is real on the real line, one can choose the polynomial factor real with conjugate pairs of zeros, and the quadratic and linear coefficients in the exponential are real. The polynomial growth on the negative real axis forces both coefficients to vanish. A nonzero polynomial cannot tend to zero on the positive real axis. Thus there are infinitely many zeros. Moreover $f'(u)=-\Phi(-u)$, so $f$ and $f'$ cannot have a common zero because $\phi$ has no zeros.

To locate their half-plane, write $u=a+ib$ with $a\ge0$ and $b>0$. The imaginary part of the integral is minus the sine transform of $x e^{-x^2/2-a x}$, which is strictly positive before the minus sign. For $a=0$, differentiate the Gaussian cosine transform to get this positivity. For $a>0$ use the elementary Gaussian mixture identity
```math
e^{-a x}=\frac{a}{\sqrt{2\pi}}\int_0^\infty s^{-3/2}\exp\!\left(-\frac{a^2}{2s}-\frac{s x^2}{2}\right)ds\qquad(x\ge0).
```
After Fubini, each Gaussian component again has strictly positive sine transform, by differentiating its cosine transform. Conjugation handles $b<0$, and positivity on the real line handles $b=0$. Thus all zeros have strictly negative real part.

Take disjoint small disks about any finite collection of rescaled limiting zeros. Rouché's theorem puts exactly one zero of the rescaled polynomial in each disk for large $n$, as $Q_{m,n}$ has no zeros there. On every closed disk about zero of radius less than $\sigma d_*/\kappa$ the limit is nonzero. This proves the nearest-root asymptotic as well as convergence at each particular zero. The finite centers $t_{c,n}$ can be replaced by $t_c$ when $m/n-\rho=o(n^{-1/2})$, since then the Riemann-sum error and strict derivative give $t_{c,n}-t_c=o(n^{-1/2})$.
