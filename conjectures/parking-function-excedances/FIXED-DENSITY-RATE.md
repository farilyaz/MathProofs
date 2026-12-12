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

## Preferences conditioned on successful parking

For fixed $t\ge1$, let $\mathcal P_n$ be the law of the preference word conditional on success. Thus each successful word has weight proportional to $t^X$ for its excedance count $X$. The empirical measure of pairs $(i/n,w_i/n)$, with mass $1/n$ at each pair, converges to the measure of total mass $\rho$ on $[0,\rho]\times[0,1]$ with density
```math
q(x,y)=\frac{w(x,y)a(y)}{D(x)}.
```
For any fixed bounded continuous test function, deviations from the limiting integral by more than a fixed positive tolerance have exponentially small probability. The same conclusion holds for the indicator $y>x$, so this gives the limiting excedance count per space. The preference marginal has density $a(y)H(y)$. Above the transition this equals exactly one on the full terminal interval $[b,1]$.

In fact, the conditional law and the finite optimal product law $Q$ satisfy $D_{\rm KL}(\mathcal P_n\|Q)=o(n)$. On success the likelihood bound above gives $d\mathcal P_n/dQ\le\exp(\min F_n)/R_{m,n}(t)=\exp(o(n))$. Taking the expectation of its logarithm proves the entropy bound. The empirical average of a bounded test function concentrates exponentially around its expectation under $Q$ by independence and the bounded-sum inequality. The same likelihood bound transfers the concentration to $\mathcal P_n$. Finally, uniform convergence of the profile and the Riemann-sum argument give the asserted limit of the expectations under $Q$. For the indicator $y>x$ the only additional jump lies on the same diagonal as the kernel.

As a consequence, for any fixed $k$ one can draw a uniform $k$-element subset of the car indices independently of the word. The joint law of the selected indices and their preference values is asymptotically the same in total variation under $\mathcal P_n$ and under $Q$. Indeed, if $S$ is a subset, write $\mathcal P_{n,S}$ and $Q_S$ for the marginals. List the indices in increasing order and expand $D_{\rm KL}(\mathcal P_{n,S}\|Q_S)$ by the chain rule against the product reference. Each summand is at most the corresponding divergence conditioned on all the earlier coordinates, by convexity in the first argument. Averaging over $S$, each index appears with probability $k/m$. Hence the mean divergence is at most $(k/m)D_{\rm KL}(\mathcal P_n\|Q)=o(1)$. Pinsker's inequality and Jensen's inequality give the joint total-variation conclusion.

## The quadratic onset of the exponential rate

Fix $\rho>1-e^{-1}$, and write $I(t)=\lim_n n^{-1}\log R_{m,n}(t)$ and $\delta=t-t_c$. With $\kappa$ and $\sigma^2$ from the [critical-window theorem](FIXED-DENSITY-WINDOW.md),
```math
I(t)=
\begin{cases}
0,&1\le t\le t_c,\\[2mm]
-\dfrac{\kappa^2}{2\sigma^2}(t-t_c)^2+O((t-t_c)^3),&t\downarrow t_c\text{ from above}.
\end{cases}
```
Thus the limiting normalized log-polynomial $n^{-1}\log(E_{m,n}(t)/n^m)$ is continuously differentiable at $t_c$ but its one-sided second derivatives differ by $-\kappa^2/\sigma^2$ (right minus left). This coefficient matches the Gaussian in the critical window.

To prove the expansion, use $\ell=1-\rho$, $\gamma=\log H(\rho)$, and $d_t(x)=x+(1-x)t$. As $t$ decreases to $t_c$, the profiles converge uniformly to $a=1$. For example, each profile is nonincreasing and is one on a set of measure at least $1-\rho$, because the integral of $aH$ is $\rho$ and it is one where $a<1$. This bounds $D$ away from zero uniformly, so the profiles are equicontinuous, and every subsequential limit solves the unique equations at $t_c$. In particular $\gamma\to0$. On the active band $[b,\rho]$, $H'=(t-1)/D$ is bounded above and away from zero. The band thus has width $O(\gamma)$. The logarithmic profile $u=\log a$ is $-\gamma$ on $[\rho,1]$, zero on $[0,b]$, and between these values on the band.

Using this profile in $D$ gives, uniformly in $x\le\rho$,
```math
D(x)=d_t(x)-\gamma\ell t+O(\gamma^2).
```
The added error from the active band is $O(\gamma^2)$ since its amplitude and width are both $O(\gamma)$. Expanding the tail column equation $e^{-\gamma}H(\rho)=1$ now gives
```math
1=\Lambda_\rho(t)-\gamma\left(\Lambda_\rho(t)-\ell\int_0^\rho\frac{t^2}{d_t(x)^2}\,dx\right)+O(\gamma^2).
```
At $t_c$, the coefficient of $\gamma$ inside the parentheses is $\sigma^2/\ell>0$. Therefore $\gamma=O(\delta)$ and then $\gamma=\kappa\delta/\sigma^2+O(\delta^2)$.

For the rate itself, let $P_{x,t}$ denote the probability density $w(x,y)/d_t(x)$ in $y$. Expanding its log moment of $u$ to second order gives
```math
I(t)=\int_0^1 \big(H_{0,t}(y)-1\big)u(y)\,dy
  +\frac12\int_0^\rho \operatorname{Var}_{P_{x,t}}(u)\,dx+O(\gamma^3),
\qquad
H_{0,t}(y)=\int_0^\rho \frac{w(x,y)}{d_t(x)}\,dx .
```
The linear term on $[\rho,1]$ is $-\gamma\ell(\Lambda_\rho(t)-1)$. On the band it is $O(\gamma^2(\delta+\gamma))$, since $H_{0,t}(\rho)-1=O(\delta)$ and $H_{0,t}$ is uniformly Lipschitz. In the quadratic term, replacing $u$ by $-\gamma\mathbf1_{[\rho,1]}$ changes the variance integral by $O(\gamma^3)$ using bounded densities and the band's width. The resulting variance integral is $\gamma^2(\sigma^2+O(\delta))$. Thus
```math
I(t)=-\kappa\gamma\delta+\tfrac12\sigma^2\gamma^2+O(\delta^3).
```
Substitution gives the claimed expansion. To see that it determines the actual one-sided derivatives, the scalar equation above has a strictly positive derivative in $s$ after bringing the right side to the left, even at the endpoint $s(t_c)=e^{1-1/t_c}>1$. It extends analytically about that endpoint. The implicit function theorem and the explicit piecewise profile give an analytic extension of the right-hand rate to $t_c$, using integrals over the intervals with analytic endpoints. The left-hand rate is identically zero. The unconditioned contribution $\int_0^\rho\log d_t(x)\,dx$ is analytic on both sides. This proves the asserted differentiability and jump.
