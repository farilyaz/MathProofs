# The leading coefficient and the density threshold at infinity

Let $m<n$, let $E_{m,n}(t)$ be the strict preference-excedance polynomial, and write
```math
A_{m,n}=[t^m]E_{m,n}(t),\qquad
V_{m,n}=\prod_{i=1}^m(n-i),\qquad \rho_* = 1-e^{-1}.
```
The degree is $m$, since the distinct preferences $w_i=i+1$ form a parking word. Thus $A_{m,n}/V_{m,n}$ is the probability of successful parking when each car independently chooses uniformly from spots strictly beyond its own index.

**Theorem.** If $m/n\to\rho\in(0,1)$ and $\ell=1-\rho$, then:

- For $\rho<\rho_*$, $A_{m,n}/V_{m,n}\to(1+\log\ell)/\ell$. Moreover, all the roots of $E_{m,n}$ lie in a fixed bounded disk for sufficiently large $n$.
- For $\rho>\rho_*$, the exact exponential rate is
```math
\lim_{n\to\infty}\frac1n\log\frac{A_{m,n}}{V_{m,n}}=\log\ell+2-e\ell.
```
- In the boundary window $m=\rho_* n+\beta\sqrt n+o(\sqrt n)$,
```math
\sqrt n\,\frac{A_{m,n}}{V_{m,n}}\longrightarrow e f(e\beta),
\qquad f(u)=\phi(u)-u\Phi(-u).
```
In particular the constant at $\beta=0$ is $e/\sqrt{2\pi}$. Here $\phi,\Phi$ are the standard Gaussian density and distribution function. The case $\rho>\rho_*$ also has an explicit limiting conditioned preference density.

## Reciprocal coordinates below the threshold

Set $s=1/t$, and consider the polynomial $s^m E_{m,n}(1/s)$ divided by $\prod_i((n-i)+is)$. In this reciprocal tilt, a preference greater than the car index has weight one, while a preference at or below it has weight $s$. The probability at $s=0$ is $A_{m,n}/V_{m,n}$. The corresponding limiting terminal intensity is
```math
\lambda_\rho(s)=\int_0^\rho\frac{dx}{1-x+xs}.
```
For $\rho<\rho_*$ this is less than one at $s=0$. The exponential truncation argument in the [fixed-density theorem](FIXED-DENSITY.md#a-limit-for-the-parking-constraint) applies on a complex disk about $s=0$. In detail, at zero every singleton probability is at most $1/(n-i)$ for row $i$, so the expected count in a suffix of length $k$ is at most $k\sum_i1/(n-i)\le\eta k$ with $\eta<1$ for large $n$. Singleton masses have complex derivatives bounded by $C/n$ near zero since $n-i\ge n-m$ and $\rho<1$. Grouping each suffix with its complement therefore gives the same absolute Chernoff bound for the event of a first violation at $k$ as in that proof. For any fixed truncation length, the terminal counts converge to independent Poisson variables by the same generating-function argument. Thus the locally uniform limit on a smaller disk is $(1-\lambda_\rho(s))e^{\lambda_\rho(s)}$, determined on a positive real interval by the Poisson survival formula. This is nonzero near zero. The denominator has no zeros there for large $n$. Hence the reversed polynomial is zero-free on a fixed disk about zero, giving the boundedness of the original roots and the stated value of the leading-coefficient ratio.

## The endpoint rate above the threshold

For the product law $P$ at $s=0$, write $p_{ij}=\mathbf1_{\{j>i\}}/(n-i)$. The [finite optimal tilt](FIXED-DENSITY-RATE.md#the-finite-optimal-tilt) uses the same functional $F_n(u)=\sum_i\log(\sum_j p_{ij} e^{u_j})-\sum_j u_j$, $u_j\le0$. We justify the bounds needed with the zeros in the kernel.

Choose an integer $L$ with $L/n\to(1-\rho)/2$. A strictly feasible comparison law in row $i$ is uniform on the $L$ consecutive spots starting at $\lfloor i(n-L)/m\rfloor+1$. All belong to the support $j>i$, and lie within the street. Each spot belongs to at most $L m/(n-L)+1$ such intervals, since the real numbers $i(n-L)/m$ are equally spaced and the floor condition puts them in a half-open interval of length $L$. Thus the column loads are at most $\eta<1$ for large $n$. The row divergences of this comparison law from $P$ are at most $\log(n/L)$. Applying Jensen's inequality in each row gives $F_n(u)\ge-Cn+(1-\eta)\sum_j|u_j|$, which ensures existence of a minimizer and $\sum_j|u_j|\le C'n$, since $F_n(0)=0$.

The optimality equation $a_j=e^{u_j}=\min(1,(\sum_i p_{ij}/Z_i)^{-1})$ still holds, with $a_j=1$ when the sum vanishes. It gives a nonincreasing profile, constant on the last $n-m$ spots. The bound on $\sum_j|u_j|$ now bounds $|u_j|$ uniformly, since the minimum value is attained on that whole interval. Hence every optimal row probability is between positive multiples of $1/n$ on its support. The upper likelihood bound on successful parking follows as before by suffix summation by parts. For the lower bound, mix the optimal rows with the strictly feasible comparison law by a proportion $\epsilon>0$. This preserves their support, bounds their probabilities by $C/n$, and gives a load gap at least $\epsilon(1-\eta)$. The proof of the [matching lower bound](FIXED-DENSITY-RATE.md#the-finite-optimal-tilt) then applies with this mixture in place of the uniform-row mixture. The tilted law succeeds with probability bounded below for fixed $\epsilon$, and the likelihood lower bound on a set of typical weighted counts loses only $O(\epsilon n)+o(n)$ in the logarithm. Thus $\log(A_{m,n}/V_{m,n})=\min F_n+o(n)$ again.

Uniform lower bounds on $a_j$ and on the normalized row sums give equicontinuity and the same Riemann-sum passage as in the finite-tilt theorem. In the limit the equations and rate are
```math
D(x)=\int_x^1 a(y)\,dy,\qquad H(y)=\int_0^{\min(y,\rho)}\frac{dx}{D(x)},\qquad a(y)=\min(1,H(y)^{-1}),
```

```math
I_\infty=\int_0^\rho\log\frac{D(x)}{1-x}\,dx-\int_0^1\log a(y)\,dy.
```
The solution is unique by convexity. Equality in the convexity inequality requires any two minimizing log profiles to differ by a constant on almost every row's support $[x,1]$. These supports overlap and include sets approaching all of $(0,1]$ as $x$ tends to zero, so the difference is constant everywhere by continuity. A nonzero constant changes the functional by $(\rho-1)$ times that constant, contradicting minimality.

At $\rho>\rho_*$ the inactive profile $a=1$ violates the equation at the tail. Thus $H$ crosses one at some $b\in(0,\rho)$, because $H(0)=0$ and $H$ increases strictly until $\rho$. On $[0,b]$ we have $a=1$, and $H(b)=\log(D(0)/D(b))=1$. On $[b,\rho]$, $D'=-1/H$ and $H'=1/D$, so $DH$ is constant. At $\rho$ it equals $\ell$, because $a$ is constant after $\rho$. This gives $b=(e-1)\ell$, and
```math
a(y)=\exp\big(-(\min(y,\rho)-b)_+/\ell\big),\qquad
D(x)=
\begin{cases}
e\ell-x,&x\le b,\\
\ell\exp(-(x-b)/\ell),& b\le x\le\rho.
\end{cases}
```
Substitution yields $I_\infty=\log\ell+2-e\ell$. The same entropy argument as in the finite-tilt case also gives the conditioned empirical preference density $\mathbf1_{\{y>x\}}a(y)/D(x)$, with exponential concentration for each fixed bounded continuous test.

## The real boundary window

More generally, let $m=\rho_*n+\beta\sqrt n+o(\sqrt n)$ and take reciprocal tilt $s=z/\sqrt n$ for fixed real $z\ge0$. Under this real product law, write $J$ for the number of preferences in the terminal $r=n-m$ spots. Its mean is $r\sum_{i=1}^m1/(n-i+is)$. Writing $\ell_*=e^{-1}$, Taylor expansion and the Riemann-sum error $O(1/n)$ give
```math
\frac{\mathbb E J-r}{\sqrt n}\ \longrightarrow\ \beta-\ell_*(e-2)z.
```
Indeed, $\partial_\rho\lambda_{\rho_*}(0)=1/\ell_*$ and $\partial_s\lambda_{\rho_*}(0)=-\int_0^{\rho_*}x/(1-x)^2\,dx=-(e-2)$. The limiting Bernoulli probabilities are $\ell_* /(1-x)$, so $\operatorname{Var}(J)/n\to \int_0^{\rho_*}(\ell_* /(1-x))(1-\ell_* /(1-x))\,dx=\ell_*^2$.

The [terminal-suffix argument](FIXED-DENSITY-WINDOW.md#the-terminal-spaces) now applies. Given the terminal cars, their preferences there are uniform, so the truncated success probability is the expectation of the same circular factor $b_r(J)$. The surplus of its Bernoulli mean above $r$ is $O(\sqrt n)$. The expected load in the $j$th spot for $j\le m$ drops below the terminal intensity by $(1-s)\sum_{i=j}^m1/(n-i+is)$, which has the same positive lower slope used to bound earlier-space failures. Thus [the Bernstein estimate](FIXED-DENSITY-WINDOW.md#the-earlier-spaces-contribute-a-smaller-error) also applies, with the full success probability differing from the truncated one by $o(n^{-1/2})$. The normal limit gives
```math
\sqrt n\,\frac{s^m E_{m,n}(1/s)}{\prod_i(n-i+is)}
\ \longrightarrow\ e f(e\beta-(e-2)z),
```
where at $s=0$ the quotient denotes its polynomially continued value. This yields the leading-coefficient limit by taking $z=0$.
