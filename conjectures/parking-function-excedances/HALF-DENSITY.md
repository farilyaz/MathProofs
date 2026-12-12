# Real-rooted parking excedances at half density

Let $E_{m,n}(t)$ count parking functions of $m$ cars in $n$ spaces, with weight $t$ for each strict preference excedance $w_i>i$.

**Theorem.** For $1\le m<n$ and $n\ge 2m-1$, the polynomial $E_{m,n}$ has $m$ distinct, strictly negative roots. With $n$ held fixed, the roots for $m-1$ cars strictly interlace those for $m$ cars. The exact determinant is
```math
E_{m,n}(t)=\det\!\left(\operatorname{diag}(i+(n+1-i)t)_{i=1}^m-t\mathbf1\mathbf1^{\mathsf T}\right),
```
where $\mathbf1$ is the column vector of ones. This gives real-rootedness throughout a full density range for the same excedance statistic as the [square-case counterexample](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#counterexamplesParkingPeaks).

## Exact summation over the terminal spaces

Write $d_i=i+(n-i)t$ and $p_i=t/d_i$. For positive real $t$, choose each preference independently with weight one at spots at or below the car index and weight $t$ at spots above it. The parking success probability is $E_{m,n}(t)/\prod_i d_i$.

There are at most $m$ preferences, so the only suffix tests that can fail involve lengths at most $K=m-1$. These tests depend only on the last $K$ spaces. When $n\ge2m-1$, the smallest of those spaces is $n-m+2>m$, so each of them has probability $p_i$ in row $i$. For $m=1$ the polynomial is $1+(n-1)t$ directly. For $m\ge2$, let $J$ count the cars preferring a terminal space. It is a sum of independent Bernoulli variables with parameters $Kp_i$. Given the car set, the $J$ terminal preferences are independent and uniform among the $K$ spaces. Their conditional success probability is
```math
\frac{(K-J+1)(K+1)^{J-1}}{K^J}
=\left(1-\frac{J}{K+1}\right)(1+1/K)^J.
```
This is the ordinary circular count for $0\le J\le K$, and at the only other possible value $J=K+1$ it equals zero. [Kenyon and Yin, generalized parking counts and suffix characterization](https://arxiv.org/abs/2103.17180)

The generating function of $J$ is $\prod_i(1+Kp_i(u-1))$. Evaluating it and its derivative at $u=1+1/K$ gives
```math
\frac{E_{m,n}(t)}{\prod_i d_i}
=\prod_i(1+p_i)-\sum_i p_i\prod_{h\ne i}(1+p_h).
```
Multiplying by the denominator yields the determinant by the rank-one determinant identity. The identity holds at every positive $t$, hence as a polynomial identity. In particular the coefficient in degree $k$ is
```math
[t^k]E_{m,n}(t)=m!\sum_{\substack{S\subseteq\{1,\ldots,m\}\\|S|=k}}
\left(\prod_{i\in S}\frac{n+1-i}{i}\right)
\left(1-\sum_{i\in S}\frac1{n+1-i}\right).
```
This follows by taking principal minors of the matrix multiplying $t$ after dividing the determinant by $m!$.

## Real roots and strict interlacing

Set $A=\operatorname{diag}(i)$ and $B=\operatorname{diag}(n+1-i)-\mathbf1\mathbf1^{\mathsf T}$. The determinant is $\det(A+tB)$. The matrix $B$ is positive definite. Indeed, by Cauchy–Schwarz,
```math
(\mathbf1^{\mathsf T}x)^2\le\left(\sum_i\frac1{n+1-i}\right)\sum_i(n+1-i)x_i^2,
```
and the sum in parentheses is strictly less than one. For $m\ge2$ each denominator is at least $m$, and at least one is larger. For $m=1<n$ the sum is $1/n$.

The roots are therefore the negative reciprocals of the positive eigenvalues of $A^{-1/2}BA^{-1/2}$. For fixed $n$, these matrices are successive leading principal submatrices of
```math
\operatorname{diag}\!\left(\frac{n+1-i}{i}\right)-vv^{\mathsf T},
\qquad v_i=i^{-1/2}.
```
The diagonal entries are distinct and every $v_i$ is nonzero. The eigenvalue equation away from those diagonal entries is the secular equation
```math
1-\sum_{i=1}^m\frac{v_i^2}{(n+1-i)/i-\lambda}=0.
```
None of the diagonal entries is an eigenvalue, since evaluating the characteristic determinant at any of them leaves a single nonzero summand. The left side has strictly negative derivative between its poles, so its zeros are simple. Consecutive matrices share no eigenvalue: at a common eigenvalue the two secular equations would differ by the single nonzero term from the added row. Cauchy interlacing is thus strict, and the map $\lambda\mapsto-1/\lambda$ is strictly increasing on positive eigenvalues.

For example, this proves real-rootedness at every fixed limiting occupancy below one half. In comparison, the [fixed-density nonreal-root theorem](FIXED-DENSITY.md) gives linearly many nonreal roots near a positive real point at every fixed limiting occupancy above $1-e^{-1}$. The determinant also holds on the finite boundary $n=2m-1$. The [sharp-boundary theorem](HALF-DENSITY-BOUNDARY.md) proves that a positive fraction of the roots become nonreal at the very next length $n=2m-2$.
