# The square-root zero-free scale with a growing surplus

Let $E_{m,n}(t)$ be the strict preference-excedance polynomial for $m$ cars and $n$ spaces, and write $r=n-m$. For a uniform parking word let $X$ count its strict preference excedances.

**Theorem.** Suppose $r/\sqrt n\to\infty$ and $r/n\to0$. Put $c_{m,n}=m-m(m+1)/(2(n+1))$. Then $(X-c_{m,n})/\sqrt n$ tends in distribution to $N(0,1/6)$, and the entire transforms satisfy
```math
e^{-c_{m,n}z/\sqrt n}\frac{E_{m,n}(e^{z/\sqrt n})}{E_{m,n}(1)}
\ \longrightarrow\ e^{z^2/12}
```
locally uniformly in $z\in\mathbb C$. Consequently for every fixed $R>0$, the disk $|t-1|\le R/\sqrt n$ eventually contains no roots. In this regime $\mathbb EX=c_{m,n}+o(\sqrt n)$ and $\operatorname{Var}(X)\sim n/6$.

Together with the [bounded-surplus-ratio theorem](EXTRA-SPACES.md), this gives a threshold at the square-root scale among sequences with $r=o(n)$. The distance from $1$ to the nearest root, multiplied by $\sqrt n$, tends to infinity exactly when $r/\sqrt n$ tends to infinity. If $r/\sqrt n$ fails to diverge, it has a subsequence converging to a finite value, along which the bounded-surplus-ratio theorem gives roots within a constant times $1/\sqrt n$.

## The rotated empirical bridge

Use the [uniform circular construction](EXTRA-SPACES.md#the-parking-deficiency) with $N=n+1$, $D=r+1$, and $m$ independent preferences on the $N$-circle. Write $C_j$ for the number of preferences in the first $j$ spaces, $S_j=C_j-j$ and $B_j^{(n)}=(C_j-mj/N)/\sqrt n$. Denote the minimum of $S$ by $M$. With an independent uniform $U\in[0,1)$, the cut $k$ is the first visit of $S$ to $M+\lfloor DU\rfloor$. In particular,
```math
-D-\sqrt n\,\|B^{(n)}\|_\infty\le M\le-D,\qquad
\left|\frac{k}{N}-(1-U)\right|
\le\frac{2\sqrt n\,\|B^{(n)}\|_\infty+1}{D}.
```
The first bound follows from $S_j=\sqrt n B_j^{(n)}-Dj/N$ and $S_N=-D$. The second follows by substituting the selected level for $S_k$ in the same identity. The uniform empirical-process limit gives $B^{(n)}\Rightarrow B$, a standard Brownian bridge, for the interpolated paths in uniform topology. Since $D/\sqrt n\to\infty$, the cut converges jointly with the bridge to $T=1-U$, uniform and independent of $B$. [Chassaing and Marckert, Theorem 4.2 and the circle construction](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_8/PDF/v8i1r14.pdf)

If $C'_i$ are the prefix counts of the rotated word, the centered bridge is $B_i^{\prime(n)}=(C'_i-mi/N)/\sqrt n$. It is the cyclic shift of $B^{(n)}$ by $k$ with its value at $k$ subtracted. This rotation is continuous on continuous bridges in the uniform topology when the cut locations converge, using periodic extension across the endpoints. Therefore $B^{\prime(n)}$ converges in distribution to the shifted bridge $B_T(s)=B((T+s)\bmod 1)-B(T)$.

The integrated bridge has the limit
```math
\frac1m\sum_{i=1}^m B_i^{\prime(n)}
\ \Longrightarrow\ \int_0^1 B(s)\,ds-B(T).
```
Here $m/N\to1$, so the omitted fraction of grid points contributes $o_{\mathbb P}(1)$, and the full grid sum is invariant under rotation before subtracting the value at the cut. For a fixed $s$, the Gaussian variable $\int B-B(s)$ has variance $1/12$. Indeed $\operatorname{Var}(\int B)=1/12$ and $\operatorname{Cov}(\int B,B(s))=s(1-s)/2$ from the bridge covariance $\min(s,t)-st$, while $\operatorname{Var}(B(s))=s(1-s)$. Since $T$ is independent of $B$, the mixture at $T$ has the same $N(0,1/12)$ law.

## The two fluctuations in excedances

Sort the rotated word as $v_1\le\cdots\le v_m$ and then permute it by an independent uniform permutation $\pi$. This gives the same uniform law on parking words. Given $v$, the probability of a strict excedance at position $i$ is $(m-C'_i)/m$. Thus the conditional mean is exactly
```math
\mathbb E[X\mid v]=m-\frac1m\sum_{i=1}^m C'_i
=c_{m,n}-\frac{\sqrt n}{m}\sum_{i=1}^m B_i^{\prime(n)}.
```

Let $Y_0=\#\{i:\pi(i)>i\}$ and $Y=\#\{i:r+\pi(i)>i\}$. By the [double-centering formula for permutation sums](ASYMPTOTIC.md#the-limiting-distribution), the variance of $Y-Y_0$ is at most $mr/(m-1)$, since its matrix has at most $mr$ ones. The matrix of $Y-X$ conditional on $v$ has at most $A_{m,n}=\sum_{j=1}^m(r+j-v_j)$ ones and thus conditional variance at most $A_{m,n}/(m-1)$. The [exact circular area identity](EXTRA-SPACES.md#the-parking-deficiency) gives $A_{m,n}\le nr/2+2N\sqrt n\,\|B^{(n)}\|_\infty$ once $r\ge1$. The uniform empirical suprema have bounded expectations by the Dvoretzky–Kiefer–Wolfowitz inequality. Consequently the variances of the two centered errors, divided by $n$, tend to zero because $r=o(n)$ and $m/n\to1$. This proves
```math
\frac{X-\mathbb E[X\mid v]}{\sqrt n}
=\frac{Y_0-\mathbb E Y_0}{\sqrt n}+o_{L^2}(1).
```
The Eulerian central limit theorem gives $N(0,1/12)$ on the right. This term is independent of the conditional mean for every $n$, because $\pi$ is independent of the rotated word. Adding the independent limits gives variance $1/6$. [Eulerian central limit theorem](https://www.symmetricfunctions.com/eulerian.htm) · [Massart's empirical bound](https://doi.org/10.1214/aop/1176990746)

The empirical bound also gives uniform sub-Gaussian tails for the scaled conditional-mean fluctuation, whose absolute value is at most $2\|B^{(n)}\|_\infty$. Swapping two entries of $\pi$ changes $X$ by at most two, so the [permutation exposure bound](ASYMPTOTIC.md#convergence-for-complex-arguments) gives the same tail bound for $(X-\mathbb E[X\mid v])/\sqrt n$, uniformly in $v$. The sum therefore has uniform sub-Gaussian tails. Truncation gives convergence of each complex transform and uniform bounds on derivatives on compact sets, which imply locally uniform convergence. The same tail bound gives convergence of the first two moments.

The limiting Gaussian transform is nonzero everywhere, so uniform convergence excludes zeros on any fixed closed $z$-disk for all sufficiently large $n$. If $|t-1|\le R/\sqrt n$, then for large $n$ the principal logarithm has $|\sqrt n\log t|\le 2R$. Substitution gives the asserted zero-free disk.

## Connection with the critical limiting laws

For the [Brownian law at a finite surplus ratio](EXTRA-SPACES.md#the-parking-deficiency), write $A_a=\int B-B(T_a)+a/2$, where $T_a$ first reaches $\min_{s}(B(s)-as)+aU$. For $a>0$ the same drift estimate gives $|T_a-(1-U)|\le 2\|B\|_\infty/a$. Thus $A_a-a/2$ tends to $N(0,1/12)$ as $a\to\infty$. The centered Laplace transforms converge locally uniformly, since $|A_a-a/2|\le2\|B\|_\infty$ and the bridge supremum has sub-Gaussian tails. In particular the zeros of these centered transforms escape every fixed compact set as $a$ grows, matching the transition in the polynomial theorem.
