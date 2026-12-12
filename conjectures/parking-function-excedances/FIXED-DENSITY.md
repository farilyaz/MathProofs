# Excedance roots when the parking density is fixed

Let $E_{m,n}(t)$ count parking functions with $m$ cars and $n$ spaces, with one factor of $t$ for each strict preference excedance $w_i>i$. Suppose $m/n\to\rho\in(0,1)$, and define
```math
Q_{m,n}(t)=\prod_{i=1}^m (i+(n-i)t),
\qquad
\Lambda_\rho(t)=\int_0^\rho \frac{t}{x+(1-x)t}\,dx.
```

**Theorem.** For every real $t_0>0$ with $\Lambda_\rho(t_0)<1$, the parking polynomials are eventually zero-free in a fixed complex neighborhood of $t_0$. On a possibly smaller neighborhood,
```math
\frac{E_{m,n}(t)}{Q_{m,n}(t)}
\ \longrightarrow\ (1-\Lambda_\rho(t))e^{\Lambda_\rho(t)}
```
locally uniformly. In particular there is a fixed zero-free disk about $1$.

If $\rho>1-e^{-1}$, there is a unique $t_c>1$ with $\Lambda_\rho(t_c)=1$. Every fixed disk about $t_c$ contains at least $c n$ nonreal roots of $E_{m,n}$ for all sufficiently large $n$, for a positive constant $c$ depending on the disk and $\rho$. Roots are counted with multiplicity. For $\rho\le 1-e^{-1}$, every fixed positive real point has an eventually zero-free neighborhood.

The fixed disk about $1$ and the [near-capacity root theorem](EXTRA-SPACES.md) give different behavior at the two density scales. The positive-real accumulation point occurs at the tilt where the expected number of preferences per spot at the end of the street reaches one. The [exponential-rate theorem](FIXED-DENSITY-RATE.md) gives the exact rate of successful parking beyond that point. The [critical-window theorem](FIXED-DENSITY-WINDOW.md) locates individual nonreal roots on the $1/\sqrt n$ scale about the finite-size transition. The [endpoint theorem](MAXIMUM-EXCEDANCES.md) gives the leading-coefficient transition and bounds all roots when the occupancy is below $1-e^{-1}$.

## A limit for the parking constraint

For positive real $t$, independently give car $i$ a preference $w_i$ with weight $1$ if $w_i\le i$ and weight $t$ otherwise. Normalize by $d_i(t)=i+(n-i)t$. If $S_k$ counts preferences in the last $k$ spaces, parking succeeds exactly when $S_k\le k$ for all $1\le k\le n$. The ratio $R_n(t)=E_{m,n}(t)/Q_{m,n}(t)$ is this probability. For complex $t$ near a positive real number, the same product weights define a finite complex measure of total mass one, and the event formula still holds. [Kenyon and Yin, generalized parking and the suffix test](https://arxiv.org/abs/2103.17180)

Fix a positive real $t_0$ with $\Lambda_\rho(t_0)<1$. For each $1\le k\le n$, group the choices for each car into its $k$ singleton categories in the last $k$ spaces and one category for all other spaces. Let $a_i(t)$ be the absolute mass of the latter category and $b_i(t)$ the sum of absolute masses of the singletons. Uniformly in $k,n,i$, each singleton mass is analytic near $t_0$ with derivative bounded by $C/n$ on a fixed disk there. This follows from $d_i(t)/n=i/n+(1-i/n)t$ being bounded away from zero, with the numerator equal to $1$ or $t$. The derivative of the grouped mass is the negative sum of the derivatives of the $k$ singleton masses. Thus for $|t-t_0|\le\delta$,
```math
a_i(t)+b_i(t)\le 1+C\delta k/n,\qquad
b_i(t)\le b_i(t_0)+C\delta k/n,
```
after increasing $C$.

For $t_0\ge1$, each singleton for car $i$ has mass at most $t_0/d_i(t_0)$. Therefore
```math
\frac1k\sum_i b_i(t_0)\le \sum_{i=1}^m \frac{t_0}{d_i(t_0)}
\ \longrightarrow\ \Lambda_\rho(t_0).
```
For $t_0\le1$, each car's preference probabilities decrease as one moves from the first space to the last. Its average probability per space over a suffix is at most $1/n$, so $\sum_i b_i(t_0)\le(m/n)k$. In either case, for all large $n$ the sum is at most $\beta k$ for some $\beta<1$, uniformly in $k$.

For $\theta>0$, the absolute mass of any event determined by those grouped choices and contained in $S_k>k$ is at most
```math
e^{-\theta k}\prod_i(a_i(t)+e^\theta b_i(t))
\le \exp\!\left(k[-\theta+(e^\theta-1)\beta+C\delta e^\theta]\right).
```
Here $\log(1+y)\le y$ bounds the product, and $m/n\le1$. First take $\theta$ small enough that $-\theta+(e^\theta-1)\beta<0$, and then take $\delta$ small enough to retain a strictly negative exponent $-ck$. Decomposing parking failure by its first violating suffix thus gives
```math
|R_n(t)-R_{n,K}(t)|\le\sum_{k>K}e^{-ck},
```
where $R_{n,K}$ checks just the first $K$ suffixes. Using the first violation is important because the complex measure need not be positive. The events in this decomposition are disjoint and each depends only on the grouped choices for its own suffix.

For fixed $K$, eventually $n-K\ge m$. All $K$ singletons then have car $i$ mass $p_i=t/d_i(t)$. The joint generating function of the counts in those spaces is
```math
\prod_i\left(1+p_i\sum_{j=1}^K(z_j-1)\right)
\ \longrightarrow\ \exp\!\left(\Lambda_\rho(t)\sum_{j=1}^K(z_j-1)\right).
```
Indeed $\max_i|p_i|=O(1/n)$ and the sum of the $p_i$ converges locally uniformly to the integral by Riemann sums. The convergence is uniform for bounded $z_j$ and on a closed disk in $t$ as above. The event of passing all $K$ tests uses only finitely many joint coefficients, since the total count is at most $K$. Cauchy's formula gives locally uniform convergence of $R_{n,K}$, so the exponential truncation bound gives a holomorphic limit of $R_n$. On a real interval about $t_0$ this limit is the probability of passing all suffix tests for independent Poisson counts of mean $\lambda=\Lambda_\rho(t)<1$.

To evaluate it, take independent Poisson variables $P_j$ of mean $\lambda$, and put $W=\sup_{k\ge0}\sum_{j=1}^k(P_j-1)$. Its tail decays exponentially by the exponential Markov inequality and a geometric sum, since for small positive $\theta$ one has $\mathbb E e^{\theta(P_1-1)}<1$. Deleting the first increment shows $W$ has the same law as $\max(0,W'+P-1)$ with $W'$ an independent copy of $W$ and $P$ independent Poisson of mean $\lambda$. Since $W'$ and $P$ are nonnegative integers, taking expectations gives
```math
0=\lambda-1+\mathbb P(W'=0,\ P=0).
```
Thus $\mathbb P(W=0)=(1-\lambda)e^\lambda$. The identity theorem extends the formula to the complex neighborhood. The limit takes a positive value at $t_0$, so uniform convergence on a sufficiently small closed disk gives the claimed eventual zero-free neighborhood. At $t=1$ the limit agrees with the usual circular count $(n-m+1)(n+1)^{m-1}/n^m\to(1-\rho)e^\rho$.

## A positive-real accumulation point

The integrand defining $\Lambda_\rho(t)$ is strictly increasing in real $t>0$ for $x>0$. It gives $\Lambda_\rho(1)=\rho$ and tends to $1/(1-x)$ pointwise as $t$ increases to infinity. Hence the limiting integral is $-\log(1-\rho)$. This proves the criterion for a finite $t_c$. For example, at $\rho=4/5$ the defining integral gives $t_c\approx1.86641$.

Fix real $t>t_c$ and take $k=n-m$. Every preference in the last $k$ spaces has weight $t$ for every car. Thus $S_k$ is a sum of independent Bernoulli variables with means $k t/d_i(t)$, whose sum divided by $k$ tends to $\Lambda_\rho(t)>1$. For any small positive $\theta$,
```math
R_n(t)\le\mathbb P(S_k\le k)
\le \exp\!\left(\theta k-(1-e^{-\theta})\mathbb E S_k\right).
```
Choosing $\theta$ small enough shows that $R_n(t)\le e^{-c_t n}$ for all large $n$ with $c_t>0$, since $k/n\to1-\rho>0$.

Suppose some disk centered at $t_c$ contained $o(n)$ zeros along a subsequence, counted with multiplicity. Take a smaller concentric disk $D$ with closure in $\operatorname{Re}t>0$ and with no zeros on the boundary for any $n$ in the subsequence. There are only countably many radii to avoid. In this disk $Q_{m,n}$ is nonzero. Factor out the zeros of $R_n$ in $D$ with the disk Blaschke product $B_n$. In coordinates $\zeta=(t-t_c)/\operatorname{rad}(D)$ the factor at a zero $\alpha$ in the unit disk is $(\zeta-\alpha)/(1-\overline\alpha\zeta)$. Each factor has modulus one on the circle and at most one in the disk. The functions
```math
u_n=(1/n)\log|R_n|,\qquad h_n=(1/n)\log|R_n/B_n|
```
satisfy $u_n\le h_n$. Each $h_n$ is harmonic in $D$ and uniformly bounded above by the maximum principle. Indeed, on the boundary the total absolute mass of the preference words is at most $\prod_i(i+(n-i)|t|)/|d_i(t)|\le C^m$. At a fixed real point of $D$ below $t_c$, $u_n$ tends to zero by the subcritical limit. Harnack's inequality applied to a positive constant minus $h_n$ gives local two-sided bounds, and harmonic compactness gives a further subsequence on which $h_n$ converges locally uniformly to a harmonic function $h$.

On any compact real subinterval of $D$, the integral of minus the logarithm of the modulus of a single Blaschke factor is uniformly bounded over all zeros in $D$. In unit coordinates the denominator has modulus at most two, and $|\zeta-\alpha|\ge|\zeta-\operatorname{Re}\alpha|$ on the real line. The negative logarithm of this last distance has integrable positive part with uniformly bounded integral over any interval. Since the number of factors is $o(n)$, $u_n-h_n$ tends to zero in $L^1$ on each such interval.

Below $t_c$ the subcritical limit gives $u_n\to0$ uniformly on compact real intervals. Thus $h$ vanishes on the diameter below $t_c$. Its restriction to that diameter is real analytic, so it vanishes on the whole diameter. On any compact interval strictly above $t_c$, the $L^1$ convergence of $u_n$ to $h$ has an almost-everywhere convergent subsequence. Yet the exponential parking bound gives $\limsup u_n(t)\le-c_t<0$ at each point of the interval. This contradiction rules out every subsequence with $o(n)$ zeros in a fixed disk. Hence the count divided by $n$ has positive lower limit. The coefficients of $E_{m,n}$ are nonnegative and its constant term is positive, so the roots in the smaller disk are all nonreal.
