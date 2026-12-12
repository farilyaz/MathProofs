# The square-root zero-free scale with a growing surplus

Let $E_{m,n}(t)$ be the strict preference-excedance polynomial for $m$ cars and $n$ spaces, and write $r=n-m$. For a uniform parking word let $X$ count its strict preference excedances.

**Theorem.** Suppose $r/\sqrt n\to\infty$ and $r/n\to0$. Put $c_{m,n}=m-m(m+1)/(2(n+1))$. Then $(X-c_{m,n})/\sqrt n$ tends in distribution to $N(0,1/6)$, and the entire transforms satisfy
```math
e^{-c_{m,n}z/\sqrt n}\frac{E_{m,n}(e^{z/\sqrt n})}{E_{m,n}(1)}
\ \longrightarrow\ e^{z^2/12}
```
locally uniformly in $z\in\mathbb C$. Consequently for every fixed $R>0$, the disk $|t-1|\le R/\sqrt n$ eventually contains no roots. In this regime $\mathbb EX=c_{m,n}+o(\sqrt n)$ and $\operatorname{Var}(X)\sim n/6$.

Together with the [bounded-surplus-ratio theorem](EXTRA-SPACES.md), this gives a threshold at the square-root scale among sequences with $r=o(n)$. The distance from $1$ to the nearest root, multiplied by $\sqrt n$, tends to infinity exactly when $r/\sqrt n$ tends to infinity. If $r/\sqrt n$ fails to diverge, it has a subsequence converging to a finite value, along which the bounded-surplus-ratio theorem gives roots within a constant times $1/\sqrt n$.

**Quantitative bound.** For absolute constants $c>0$ and $q_0>1$, if $1\le r<n$ and
```math
q=\min\{r/\sqrt n,\ n/r\}\ge q_0,
```
then $E_{m,n}$ has no roots in $|t-1|\le c\sqrt{\log(q)/n}$. For example, this gives a zero-free radius of order $\sqrt{\log n/n}$ when $r=\lfloor n^\alpha\rfloor$ with fixed $1/2<\alpha<1$.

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

## A uniform zero-free radius

Write $d=D/\sqrt n$ and $\overline B=N^{-1}\sum_{j=0}^{N-1}B_j^{(n)}$. Use the same independent $U$ as in the parking cut, and put $K=\lfloor N(1-U)\rfloor$ modulo $N$. The cut $K$ is uniform and independent of the input circular preferences. We compare
```math
Z=\frac{X-c_{m,n}}{\sqrt n},
\qquad
W=\frac{Y_0-\mathbb E Y_0}{\sqrt n}-\big(\overline B-B_K^{(n)}\big).
```
The unconditional $L^2$ norm of the centered permutation errors in $Z$ is $O(\sqrt{r/n+n^{-1/2}})$ by the variance and area bounds above, uniformly for $m\ge n/2$. Replacing the first $m$ rotated bridge values by the full average changes the conditional-mean term by at most $4(1-m/N)\|B^{(n)}\|_\infty$. It remains to compare $B_k^{(n)}$ and $B_K^{(n)}$.

Take $h=d^{-1/2}$. For $d$ larger than an absolute constant, the cut bound and Dvoretzky–Kiefer–Wolfowitz give $\mathbb P(|k-K|>Nh)\le C e^{-c_1 d}$, using $K$ in its unwrapped grid representative and absorbing the rounding error. On this event the fourth-moment bound on $\|B^{(n)}\|_\infty$ and Cauchy–Schwarz bound the contribution to $\mathbb E|B_k^{(n)}-B_K^{(n)}|^2$ by $C e^{-c_2 d}$.

For the other event, condition on $K$ alone. Consider the next $L=\lceil Nh\rceil$ spots around the circle and the number $J$ of input preferences in those spots. Then $J\sim\operatorname{Bin}(m,L/N)$. Conditional on $J$, the preferences in the arc are uniform on its $L$ spots. If $H_\ell$ counts those in the first $\ell$ spots of the arc, the empirical bound gives
```math
\mathbb E\!\left[\max_{0\le\ell\le L}|H_\ell-J\ell/L|^2\mid J\right]\le C J.
```
The case $J=0$ is immediate, and for $J\ge1$ the inequality follows by integrating the empirical tail bound after representing the spots by rounded uniforms. Adding the drift $(J-mL/N)\ell/L$ gives
```math
\mathbb E\max_{0\le\ell\le L}
 \big|B^{(n)}_{(K+\ell)\bmod N}-B_K^{(n)}\big|^2
 \le C(L/N).
```
Here the centered bridge difference is $(H_\ell-m\ell/N)/\sqrt n$, including at wraparound, and both $\mathbb E J$ and $\operatorname{Var}(J)$ are at most $mL/N$. The same calculation for the preceding arc bounds the backward maximum. Thus $\|B_k^{(n)}-B_K^{(n)}\|_2=O(d^{-1/4})$. Combining the three errors yields
```math
\|Z-W\|_2\le C\left(\sqrt{r/n+n^{-1/2}}+d^{-1/4}\right)
\le C q^{-1/4}.
```
For the last bound, $d\ge r/\sqrt n$, $q\le n/r$, and $q\le n^{1/4}$.

The comparison variable $W$ has an explicit product transform. The word obtained by rotating the original independent preferences by $K$ still consists of independent uniform preferences $\xi_i$ on $\{1,\ldots,N\}$, since this is true for each value of the independent $K$. Its centered bridge average is
```math
\overline B-B_K^{(n)}
=\frac1{\sqrt n}\sum_{i=1}^m\frac{(N+1)/2-\xi_i}{N},
```
by counting how many grid prefixes include each rotated preference. This is independent of $Y_0$. The law of $Y_0$ is a sum of independent Bernoulli laws by the negative real zeros of its Eulerian generating polynomial. Indeed a negative zero $-a$ contributes a factor $(a+t)/(a+1)$ after normalization at $t=1$. Thus $W$ has the distribution of a sum of at most $2n$ centered independent variables, each bounded in absolute value by $1/\sqrt n$. [Pitman, Eulerian polynomials and Bernoulli sums](https://statistics.berkeley.edu/sites/default/files/tech-reports/453.pdf)

For any centered real random variable $\eta$ with $|\eta|\le1$, the Taylor bound $|\mathbb E e^{w\eta}-1|\le |w|^2e^{|w|}/2$ gives $|\mathbb E e^{w\eta}|\ge e^{-C|w|^2}$ for sufficiently small complex $|w|$. By multiplying these bounds, there are absolute constants $\delta,C>0$ with
```math
|\mathbb E e^{zW}|\ge e^{-C|z|^2}\qquad (|z|\le\delta\sqrt n).
```

Both $Z$ and $W$ have uniform sub-Gaussian tails, by the bounds above for $Z$ and the bounded independent sum for $W$. These tails imply $\mathbb E e^{s|Z|}+\mathbb E e^{s|W|}\le C e^{C s^2}$ for real $s\ge0$. Integrating the exponential derivative on the segment from $W$ to $Z$ and applying Cauchy–Schwarz therefore gives
```math
|\mathbb E e^{zZ}-\mathbb E e^{zW}|
\le C |z| e^{C|z|^2}\|Z-W\|_2
\le C |z| e^{C|z|^2}q^{-1/4}.
```
For a small enough absolute $\eta_0>0$ and all $q\ge q_0$ with $q_0$ large enough, this error is strictly less than $e^{-C|z|^2}$ throughout $|z|\le\eta_0\sqrt{\log q}$, taking the constant from the lower bound. That radius also lies below $\delta\sqrt n$ because $q\le n^{1/4}$. Hence the transform of $Z$ is nonzero there. Substituting $z=\sqrt n\log t$ proves the quantitative bound.

## Connection with the critical limiting laws

For the [Brownian law at a finite surplus ratio](EXTRA-SPACES.md#the-parking-deficiency), write $A_a=\int B-B(T_a)+a/2$, where $T_a$ first reaches $\min_{s}(B(s)-as)+aU$. For $a>0$ the same drift estimate gives $|T_a-(1-U)|\le 2\|B\|_\infty/a$. Thus $A_a-a/2$ tends to $N(0,1/12)$ as $a\to\infty$. The centered Laplace transforms converge locally uniformly, since $|A_a-a/2|\le2\|B\|_\infty$ and the bridge supremum has sub-Gaussian tails. In particular the zeros of these centered transforms escape every fixed compact set as $a$ grows, matching the transition in the polynomial theorem.
