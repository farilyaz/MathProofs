# The exact exponential rate for tilted parking

Let $m/n\to\rho\in(0,1)$ and fix a real tilt $t\ge1$. Write $R_{m,n}(t)=E_{m,n}(t)/Q_{m,n}(t)$ for the probability of successful parking under the [independent tilted preference model](FIXED-DENSITY.md#a-limit-for-the-parking-constraint). Set $w(x,y)=1$ for $y\le x$ and $w(x,y)=t$ for $y>x$.

**Theorem.** There is a unique continuous function $a:[0,1]\to(0,1]$ satisfying
```math
D(x)=\int_0^1 w(x,y)a(y)\,dy,\qquad
H(y)=\int_0^\rho\frac{w(x,y)}{D(x)}\,dx,\qquad
a(y)=\min\{1,H(y)^{-1}\}.
```
The exact exponential rate is
```math
\lim_{n\to\infty}\frac1n\log R_{m,n}(t)
=\int_0^\rho\log\frac{D(x)}{x+(1-x)t}\,dx-\int_0^1\log a(y)\,dy.
```
It is zero when $\Lambda_\rho(t)\le1$ and strictly negative when $\Lambda_\rho(t)>1$, where $\Lambda_\rho$ is the [fixed-density intensity](FIXED-DENSITY.md). In the latter case $a(y)=1$ up to a unique cutoff $b\in(0,\rho)$, decreases exponentially on $[b,\rho]$, and is constant on $[\rho,1]$. A scalar equation below determines the cutoff and the rate.

## The finite optimal tilt

Write $p_{ij}=w(i/n,j/n)/(i+(n-i)t)$ for the original preference probabilities. For $u_j\le0$, define
```math
F_n(u)=\sum_{i=1}^m\log Z_i-\sum_{j=1}^n u_j,
\qquad Z_i=\sum_j p_{ij}e^{u_j}.
```
This is a convex function. It attains a minimum when $m<n$. In fact if $U=\max_j u_j$ and $p_{\min}=\min_{ij}p_{ij}$, then $F_n(u)\ge m\log p_{\min}+(n-m)(-U)+\sum_j(U-u_j)$, which tends to infinity when $\|u\|_\infty$ tends to infinity on the feasible set.

At a minimizer let $a_j=e^{u_j}$, $q_{ij}=p_{ij}a_j/Z_i$, and $L_j=\sum_i q_{ij}$. The partial derivative is $L_j-1$. It vanishes for $u_j<0$ and is nonpositive at the upper boundary $u_j=0$. Consequently
```math
a_j=\min\left\{1,\left(\sum_i p_{ij}/Z_i\right)^{-1}\right\}.
```
The sum inside the inverse is nondecreasing in $j$ since $t\ge1$. Hence $u_j$ is nonincreasing in $j$. Also at most $m$ columns have $a_j<1$, because each of them has load $L_j=1$ and the loads sum to $m$. Thus $Z_i\ge(n-m)/(nt)$, and the displayed formula bounds all $a_j$ away from zero uniformly in $n$ at fixed $\rho,t$. In particular $q_{ij}$ is bounded above and below by positive constants times $1/n$.

Let $P$ and $Q$ be the product laws with row probabilities $p_{ij}$ and $q_{ij}$, and write $N_j$ for the number of preferences at spot $j$. Their likelihood ratio is
```math
\log(dP/dQ)=\sum_i\log Z_i-\sum_j N_ju_j .
```
For a successful word, $\sum_{j=k}^n(N_j-1)\le0$ for every $k$, by the suffix criterion. Summation by parts gives
```math
\sum_j (N_j-1)u_j=u_1(m-n)+\sum_{k=2}^n (u_k-u_{k-1})\sum_{j=k}^n (N_j-1)\ \ge0 .
```
Each term is nonnegative. So the parking probability is at most $e^{F_n(u)}$.

For a lower bound fix $\epsilon\in(0,1/2)$ and take the product law $Q^\epsilon$ with row probabilities $(1-\epsilon)q_{ij}+\epsilon/n$. Each column load is at most $1-\epsilon(1-m/n)$. For fixed $\epsilon$, success has probability bounded below by a positive constant under $Q^\epsilon$, uniformly for large $n$. To see this, require the last $K$ spaces to have no preferences, where $K$ is a sufficiently large fixed integer. Each row assigns them probability at most $CK/n$, so this event has probability at least $e^{-2CK}$ for large $n$. Conditional on the event, the rows stay independent and each probability on the remaining spaces is increased by a factor at most $(1-CK/n)^{-1}$. Thus the mean count in every suffix of size $k>K$ is at most $\beta k$ for some $\beta<1$ depending on $\epsilon,\rho$ and all sufficiently large $n$. The exponential Markov bound gives a failure probability at most $e^{-c_\epsilon k}$ for that suffix. Choosing $K$ so the sum over $k>K$ is below $1/2$ proves the positive lower bound.

Under $Q^\epsilon$ the mean of $\sum_j N_j u_j$ differs from $\sum_j u_j$ by at most $C\epsilon n$. This uses $L_j=1$ whenever $u_j\ne0$ and the uniform bound on $|u_j|$. Its variance is $O(n)$ by row independence, so with probability tending to one the difference is bounded by $C\epsilon n+n^{2/3}$. Also $dQ/dQ^\epsilon\ge e^{-C\epsilon n}$ pointwise, using the lower bound on $q_{ij}$. Intersecting the concentration event with successful parking now gives
```math
\liminf_{n\to\infty}\frac{\log R_{m,n}(t)-\min F_n}{n}\ge-C\epsilon.
```
The constant does not depend on $\epsilon$. Sending $\epsilon$ to zero and using the upper bound proves that $\log R_{m,n}(t)=\min F_n+o(n)$.

## Passage to the continuum

Put $D_i=n^{-1}\sum_j w(i/n,j/n)a_j$, so $Z_i=D_i/(i/n+(1-i/n)t)$. The finite equation for $a_j$ uses $H_j=n^{-1}\sum_{i=1}^m w(i/n,j/n)/D_i$. The $D_i$ are uniformly bounded away from zero, and increasing $j$ by one changes $H_j$ by at most $(t-1)/(n\min_i D_i)$. The function $h\mapsto\min(1,1/h)$ on $h>0$ is $1$-Lipschitz. Thus the linearly interpolated $a_j$ are equicontinuous and bounded away from zero. Extend the interpolants constantly to $y=0$. Along any uniformly convergent subsequence, Riemann sums for $D_i$ and $H_j$ converge uniformly to their respective integrals. This follows by splitting at the single jump of $w$ in each sum and using the uniform convergence of the profiles. Every limit therefore satisfies the displayed equations. The Riemann sums for $F_n/n$ give the claimed expression along that subsequence.

For uniqueness, write $u(y)=\log a(y)$. The expression for the rate is a convex functional of $u\le0$, as it is an integral of logarithms of positive exponential averages minus a linear term. Its directional derivative is the integral of the variation times $a(y)H(y)-1$. The equation gives derivative zero where $u<0$ and nonpositive where $u=0$. Thus every solution minimizes the functional. If two continuous solutions differ by more than a constant, strict Hölder inequality for each positive kernel $w(x,\cdot)$ makes the functional strictly smaller at their midpoint, contradicting minimality. A constant difference $c$ changes the functional by $(\rho-1)c$, so two minimizers also cannot differ by a nonzero constant. Hence all subsequential limits agree, and the full rate converges.

At the constant profile $a=1$, the maximum of $H$ is $\Lambda_\rho(t)$, attained throughout $[\rho,1]$. Thus $a=1$ solves the equations exactly when $\Lambda_\rho(t)\le1$, and its rate is zero. If the intensity is larger, decreasing $u$ from zero in a continuous nonnegative direction supported in the interior of $[\rho,1]$ strictly decreases the functional, so its minimum is negative.

## Scalar evaluation above the transition

Suppose $\Lambda_\rho(t)>1$. The function $H$ is strictly increasing up to $\rho$ and constant thereafter, since $H'(y)=(t-1)/D(y)$ for $0<y<\rho$. The column loads $aH$ have integral $\rho$ by the row normalizations, so $H(0)<1$. The profile cannot be identically one, so $H(\rho)>1$. Let $b$ be the unique solution of $H(b)=1$ and put $J=D(b)$ and $s=D(0)/J$. On $[0,b]$, $D(y)=J+(t-1)(b-y)$ by $D'=-(t-1)a$. Integrating $H'$ gives $H(0)=1-\log s$. On $[b,\rho]$, $D' H+D H'=0$, so $DH=J$ and
```math
a(y)=\exp(-(t-1)(y-b)/J).
```
For $y\ge\rho$, $a(y)=1/H(\rho)$. Finally $H(\rho)=tH(0)$ and $D(\rho)=D(0)/t+(t-1)(1-\rho)/H(\rho)$. In terms of $v=(t-1)/J$ these identities give
```math
v(1-\rho)=1-s+s\log s,\qquad
v\rho=s-1+\log\!\big(t(1-\log s)\big).
```
This is one scalar equation for $s\in(1,e^{1-1/t})$ after eliminating $v$. The left side $\rho(1-s+s\log s)/(1-\rho)$ is strictly increasing, and the right side $s-1+\log(t(1-\log s))$ is nonincreasing there since $s(1-\log s)\le1$. Existence follows from the continuum solution. Recover $b=(s-1)/v$, and insert the resulting profile into the rate integral.
