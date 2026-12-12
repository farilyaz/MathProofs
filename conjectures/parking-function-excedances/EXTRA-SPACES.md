# Nonreal excedance roots with extra parking spaces

Let $m=n-r$ cars park in $n$ spaces. A word $w\in\{1,\ldots,n\}^m$ is a parking function when its sorted entries $v_j$ satisfy $v_j\le r+j$ for $1\le j\le m$. Define
```math
E_{m,n}(t)=\sum_w t^{\#\{i\le m:w_i>i\}},
```
where the sum is over these parking functions.

**Theorem.** If $r/\sqrt n\to a$ for any finite $a\ge0$, then the number of distinct nonreal roots of $E_{m,n}$ tends to infinity. For every fixed $K$, a disk about $1$ of radius $C_{a,K}/\sqrt n$ contains at least $K$ distinct nonreal roots for all sufficiently large $n$ along the sequence.

The proof extends the [equal-size limit argument](ASYMPTOTIC.md). In the unequal-size case the law governing the zeros comes from a Brownian bridge cut at a random level of its drifted path.

## The parking deficiency

For a parking word define $A_{m,n}=\sum_{j=1}^m(r+j-v_j)$. Write $N=n+1$ and $D=r+1$. Start with $m$ independent uniform preferences on the circle of $N$ spaces. Let $C_j$ count preferences in its first $j$ spaces and put $S_j=C_j-j$ for $0\le j\le N$. The walk ends at $-D$ and each step is at least $-1$.

After cutting at $k\in\{1,\ldots,N\}$ and putting space $k+1$ first, write $S'_j$ for the rotated walk. The word is a parking function exactly when $S'_j>-D$ for $j<N$. Indeed, this condition is $C'_j\ge j-r$ for $j\le n$, equivalent to the sorted-entry test, and at $j=n$ it forces all preferences into the first $n$ spaces.

Let $M=\min_j S_j$. The valid cuts are the first visits to levels $M,\ldots,M+D-1$. For $k<N$, the condition before wrapping is $S_j>S_k-D$ for $k<j\le N$, and after wrapping it is $S_j>S_k$ for $0\le j<k$. Together these say that $k$ is a strict record minimum with $M\le S_k\le M+D-1$. For $k=N$, validity means $S_j>S_N$ for all $j<N$, which gives the same characterization. Each listed level is negative, and steps of size at least $-1$ force a first visit to each one.

Choose uniformly from the $D$ valid cuts. Every pair of a word and a valid cut has the same probability, and every linear parking word has exactly $N$ preimage pairs, one for each cut position. The resulting linear parking word is therefore uniform. Equivalently, pick the first visit to $M+\lfloor DU\rfloor$ with an independent uniform $U\in[0,1)$.

Use the centered grid bridge $B_j^{(n)}=(C_j-mj/N)/\sqrt n$. Its rotated version is the cyclic shift with $B_k^{(n)}$ subtracted. Summing the rotated walk gives
```math
\sum_{j=1}^n S'_j
=\sqrt n\left(\sum_{j=0}^{N-1} B_j^{(n)}-N B_k^{(n)}\right)-Dn/2.
```
Also, $\sum_{j=1}^n C'_j=m(n+1)-\sum_{j=1}^m v_j$, so $A_{m,n}=\sum_{j=1}^n(S'_j+r)-r(r-1)/2$. Consequently
```math
\frac{A_{m,n}}{n^{3/2}}
=\frac{N}{n}\left(\frac1N\sum_{j=0}^{N-1}B_j^{(n)}-B_k^{(n)}\right)
 +\frac{r-1}{2\sqrt n}-\frac{r(r-1)}{2n^{3/2}}.
```

Realize each circular preference by rounding a uniform point of $[0,1]$ up to the grid. The uniform empirical-process limit and $m/n\to1$ give convergence in distribution of the interpolated $B^{(n)}$ to a standard Brownian bridge $B$ in the uniform topology. On a Skorokhod coupling we can take this convergence uniform almost surely, using a common independent $U$. The interpolated walk $S/\sqrt n$ then converges uniformly to $H(t)=B(t)-at$. [Chassaing and Marckert, parking and the empirical-process limit](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_8/PDF/v8i1r14.pdf)

For $a>0$ set $\ell=\min H+aU$ and let $T$ be the first time $H$ reaches $\ell$. Almost surely $\min H<\ell<0$, since $H(1)=-a$. The first hitting time is monotone as a function of the level between $\min H$ and zero, so it has at most countably many discontinuities. Conditional on the bridge, $\ell$ is continuously distributed. By uniform convergence, the first hitting times for the discrete paths are squeezed between the hitting times of $\ell+\epsilon$ and $\ell-\epsilon$ for every sufficiently small $\epsilon>0$. The interpolated walk first hits its selected level at $k/N$, because the walk crosses integer levels downwards only in steps of size one. Thus $k/N\to T$. For $a=0$, the cut values converge to the minimum of $B$, and the almost surely unique minimum gives $k/N\to T=\operatorname{argmin}B$.

It follows that $A_{m,n}/n^{3/2}$ converges in distribution to
```math
A_a=\int_0^1 B(t)\,dt-B(T)+a/2.
```
At $a=0$ this is the Brownian excursion area by Vervaat's transformation. For each finite $a$ the limit is nonnegative. It is nondegenerate because a Brownian bridge has positive probability in every uniform ball about a continuous path vanishing at the endpoints. Take a path equal to zero except for a downward piecewise linear tent of depth $h$ at time $1/2$, supported on an interval of length $1/4$. Within a ball of radius $\epsilon$ about that path, $\int B\ge -h/4-\epsilon$ and $\min H\le-h+\epsilon$. Also $B(T)\le\min H+2a$. Hence $A_a\ge3h/4-2\epsilon-3a/2$ on an event of positive probability for every $h>0$. [Vervaat's transformation and parking functions](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_8/PDF/v8i1r14.pdf)

The Dvoretzky–Kiefer–Wolfowitz inequality applied to the uniforms gives a uniform Gaussian tail bound for $\max_j|B_j^{(n)}|$. The displayed identity bounds $A_{m,n}/n^{3/2}$ by $2(N/n)\max_j |B_j^{(n)}|+O(1)$. This proves a uniform sub-Gaussian tail bound for the scaled deficiency and the same bound for its limit. [Massart's DKW inequality](https://doi.org/10.1214/aop/1176990746)

## Excedances and the limiting zeros

Let $\pi$ be a uniform permutation of $\{1,\ldots,m\}$, independent of $v$. The word $(v_{\pi(i)})_{i=1}^m$ is uniform after averaging over the sorted entries, including when entries repeat. Let $X=\sum_i\mathbf1\{v_{\pi(i)}>i\}$ be its excedance count. Compare with $Y=\sum_i\mathbf1\{r+\pi(i)>i\}$ and $Y_0=\sum_i\mathbf1\{\pi(i)>i\}$. Eventually $r\le m$. The matrix for $Y-Y_0$ has $mr-r(r-1)/2$ ones, as column $j$ includes rows $j$ through $\min(m,r+j-1)$. Its permutation sum has mean $r-r(r-1)/(2m)$ and variance at most $mr/(m-1)$ by the [double-centering variance formula](ASYMPTOTIC.md#the-limiting-distribution). The Eulerian central limit theorem for $Y_0$ then gives
```math
\frac{Y-(m-1)/2-r}{\sqrt n}\ \Longrightarrow\ G,\qquad G\sim N(0,1/12).
```

Conditionally on $v$, the matrix for $Y-X$ has an entry one when $v_j\le i<r+j$. It has $A_{m,n}-Q$ ones, where $0\le Q\le r(r-1)/2$ counts the entries excluded by $i>m$. Its mean is $(A_{m,n}-Q)/m$ and its variance is at most $A_{m,n}/(m-1)$ by the same formula. Since $A_{m,n}/n^{3/2}$ is tight, conditional Chebyshev shows that $(Y-X)/\sqrt n-A_{m,n}/n^{3/2}$ tends to zero in probability. Here $Q/(m\sqrt n)\to0$ and $n/m\to1$. Independence of $Y$ and $v$ now gives
```math
\frac{X-c}{\sqrt n}\ \Longrightarrow\ G-A_a,\qquad c=(m-1)/2+r,
```
with $G$ independent of $A_a$.

Swapping two entries of $\pi$ changes $X$ by at most two. The [permutation exposure argument](ASYMPTOTIC.md#convergence-for-complex-arguments) gives uniform sub-Gaussian tails for $(X-\mathbb E[X\mid v])/\sqrt n$. Also $\mathbb E[X\mid v]=\mathbb EY-(A_{m,n}-Q)/m$, with $\mathbb EY-c=O(1)$. The scaled deficiency tail bound therefore gives uniform sub-Gaussian tails for $(X-c)/\sqrt n$. Exponential integrability at every fixed real parameter yields convergence of the transforms locally uniformly for complex $z$:
```math
e^{-cz/\sqrt n}\frac{E_{m,n}(e^{z/\sqrt n})}{E_{m,n}(1)}
\ \longrightarrow\ e^{z^2/24}\mathbb E e^{-zA_a}.
```
In detail, one may truncate the scaled variables with a continuous cutoff and use weak convergence for the truncated expectations. The tail bounds make the truncation error uniformly small on each compact set, and also bound the derivatives there to give equicontinuity.

By the [Hadamard factorization argument](ASYMPTOTIC.md#zeros-of-the-limiting-transform), the Laplace transform of any nonnegative, nondegenerate law with sub-Gaussian tails has infinitely many distinct nonreal zeros. Briefly, with finitely many zeros it would be a polynomial times the exponential of a real quadratic polynomial. On the positive real axis its logarithm grows at most linearly in absolute value, eliminating the quadratic term. Boundedness on the imaginary axis forces the polynomial factor to be constant, and the remaining exponential is the transform of a point mass.

Take disjoint closed disks about any $K$ distinct zeros of $\mathbb E e^{-zA_a}$, avoiding the real axis and zeros on the boundaries. Rouché's theorem puts a zero of the transformed parking polynomial in each disk for sufficiently large $n$. The map $z\mapsto e^{z/\sqrt n}$ is injective on the bounded union of these disks for large $n$, and takes each point there to a nonreal point at distance at most $C_{a,K}/\sqrt n$ from $1$. This proves the theorem.
