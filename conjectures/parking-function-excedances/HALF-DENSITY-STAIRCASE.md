# When does the number of nonreal parking roots increase?

**Research draft.** Fix a positive integer $d$. Let $Q_m$ count nonreal zeros with multiplicity of the parking excedance polynomial for $m$ cars and $2m-1-d$ spaces. As $m$ increases by one, the number of spaces increases by two. The [real-root count](HALF-DENSITY-REAL-COUNT.md) leaves a bounded error. Here we resolve its oscillations.

**Theorem.** For every sufficiently large $m$ (depending on $d$), $Q_{m+1}-Q_m$ is either zero or two. The indices at which it is two are eventually separated by **three or four**. Among consecutive gaps the limiting fraction of fours is $2/\alpha-3$, about 22%. Here $\alpha=0.6210658223953869\ldots$ is the [limiting proportion of nonreal roots](HALF-DENSITY-BOUNDARY.md). This concerns counts across different polynomials, without matching individual roots.

## Rounding law

Let $Y=y_*>4$ be the large zero of $G$, so $\alpha=1-2/Y$. Set
$$
r=(Y-2)/2,\quad \lambda=Y^2G'(Y)/2=Y/2+\log r,
\quad A=1+\log(r)/Y,\quad B=\pi/Y.
$$
Define
$$
H=\sqrt{A^2+B^2},\quad \phi=\arctan(B/A),\quad
\eta=\arctan(\pi/\lambda),\quad K=2r^{1/2+d/Y},
\quad L=\frac{e^{1-d}Y(-r)^{d-1}}{(d-1)!}.
$$
Use natural logarithms. The continuous predictor is
$$
X_m=\alpha m+\frac{d-3}{\lambda}\log m
+\frac dY-d+\frac{\phi+\eta}{\pi}
+\frac1\lambda\log\frac{|L|}{KH\sin\eta}.
$$
There exist real $e_m\to0$ such that, eventually,
$$
Q_m=2\left\lfloor\frac{X_m+e_m}{2}\right\rfloor.
$$
In particular the formula with zero error holds outside a set of natural density zero. The empirical distribution of $Q_m-X_m$ tends to the uniform distribution on $[-2,0]$. The vanishing error inside the floor matters near even integers.

## Counting away from the transition

Use the normalization $P_m=T_m+C_m$ and coordinate $y=1-1/t$ of the [real-root proof](HALF-DENSITY-REAL-COUNT.md). It counts real roots on $y>1$. The original polynomial has degree $m$ eventually, since the preference word $(2,3,\dots,m+1)$ succeeds. Write
$$
u=m-(2m-d)/y,\qquad U=\alpha m+d/Y+(d-3)\log(m)/\lambda.
$$
The coordinate $u$ increases with $y$. We count the real roots on either side of a bounded window in $u-U$.

On the left, for any sufficiently large fixed $D$, the region $1<y$ with $u\le U-D$ contains exactly $d+1$ real roots for all sufficiently large $m$. Indeed the [isolated root](HALF-DENSITY-ROOT-LOCATIONS.md) at the limit $h$ contributes one and the [Hermite cluster](HALF-DENSITY-HERMITE.md) at 2 contributes $d-1$. At the smaller zero $y_0$ of $G$ there is exactly one more. In a small fixed neighborhood of $y_0$, $T_m$ is negative since $h<y_0<2$ and the limiting rational factor is negative. The correction is positive by its limiting amplitude. Their modulus ratio $|T_m/C_m|$ decreases strictly from above one to below one by the logarithmic derivative estimate in the real-root proof. Elsewhere the exclusions there apply because
$$
y(U+v)=Y+\frac{(d-3)\log m}{mG'(Y)}+\frac{Y^2v}{2m}+o(1/m)
$$
uniformly for bounded $v$.

On the right choose an integer $J\equiv d-1\pmod2$ in $[U+D,U+D+2)$. At $u=J$ the point $y$ is the product pole indexed by $i=m-J$. The vertical-line Rouché estimate of the real-root proof applies here for large fixed $D$. The determinant has exactly $i-1$ roots to its right by pole interlacing. The alternating signs of $P_m$ at this and all larger poles give at least $i-1$ real roots there. Thus exactly $m-J-1$ real roots lie strictly to the right, with none at the cut.

## The bounded window

On every fixed bounded $v=u-U$ interval the determinant formula gives
$$
m^{3-d}P_m(y(u))= L-KH e^{\lambda v}\sin(\pi u+\phi)+o(1).
$$
The error tends uniformly to zero with two derivatives in $v$. To check the constant, set $s=2/y$, $a=ms-d/y$. In the reflection formula the two gamma factors have arguments $ms-d/y$ and $m(1-s)+1+d/y$. After removing $e^{mG(y)}$ the prefactor tends at the transition to $2((1-s)/s)^{1/2+d/y}$ evaluated at $Y$. The digamma difference tends to $-\log r$. The sine in that formula is $-\sin(\pi u)$ and the cosine is $\cos(\pi u)$. Finally $mG(y)=(d-3)\log m+\lambda v+o(1)$. For the derivative assertion the same expansions hold on a fixed complex neighborhood of the bounded interval, using the analytic continuation of the real expression for $G$ near $Y$. The gamma arguments stay in a sector around the positive axis and the [correction converges locally uniformly](HALF-DENSITY-HERMITE.md). Apply Cauchy's estimates to the error.

A cancellation requires the sine to have the sign of $L$. The eligible lobes are
$$
p-\phi/\pi < u < p+1-\phi/\pi,\qquad p\equiv d-1\pmod2.
$$
On each such lobe the absolute oscillating term has a unique nondegenerate maximum at $u=p+1-(\phi+\eta)/\pi$. Its height equals $|L|$ exactly when
$$
p=P_*=U-1+(\phi+\eta)/\pi+\lambda^{-1}\log(|L|/(KH\sin\eta)).
$$
The height divided by $|L|$ is $e^{\lambda(p-P_*)}$.

For precision, begin at a sine zero between $U-D-2$ and $U-D$ and end at $J$. Increase $D$ if necessary so the first full eligible lobe is strictly below threshold and the last full one is strictly above. On each full eligible lobe the expression $-\operatorname{sgn}(L)m^{3-d}P_m$ is negative at the endpoints and has a unique interior maximum for large $m$. Indeed after translating to a unit interval the unperturbed oscillation is a positive multiple of $e^{\lambda x}\sin(\pi x)$, with that multiple bounded above and away from zero for fixed $D$. Its derivative is bounded away from zero outside a small neighborhood of the maximum and its second derivative is strictly negative inside that neighborhood, uniformly. The two-derivative estimate preserves both properties. Ineligible lobes have no roots. The final partial lobe $p=J$ has exactly one root before the cut, since its value after the sign change is positive at the cut and the full lobe is unimodal.

Each full eligible lobe gives two real roots with multiplicity if its perturbed maximum is nonnegative, zero otherwise. Consecutive eligible peak heights before subtracting $|L|$ differ by a factor $e^{2\lambda}$ in the model. Only a lobe with $p-P_*=o(1)$ can be ambiguous. Consequently the first successful label can be written
$$
p_0=d-1+2\left(1+\left\lfloor (P_*-(d-1)+e_m)/2\right\rfloor\right)
$$
for some $e_m=o(1)$. Indeed away from a vanishing band one takes zero error, and within it one moves the threshold just to the appropriate side of the single ambiguous label. The window therefore contributes $J-p_0+1$ real roots. Adding both outer counts gives $m+d+1-p_0$ real roots. Since $P_*-(d-1)=X_m$, subtraction from $m$ proves the rounding law.

## Gaps and fluctuations

Write $Z_m=X_m+e_m$. Its successive differences tend to $\alpha$, which lies strictly between $1/2$ and $2/3$. Thus eventually every increment is positive and less than two, every three increments total less than two, and every four total more than two. The floor law gives only steps zero and two, with consecutive jumps three or four indices apart. Their frequency is $\alpha/2$ by telescoping, so the mean gap tends to $2/\alpha$, proving the claimed fraction of fours.

Finally $\alpha$ is irrational. Otherwise $Y$ would be rational and $G(Y)=0$ would give $e=2r^{\alpha}$ algebraic, contrary to the transcendence of $e$. The sequence $X_m/2$ is uniformly distributed modulo one. For each nonzero integer Fourier mode the linear phase has bounded geometric partial sums, and the logarithmic phase multiplier has total variation $O(\log M)$ up to $M$. Partial summation and Weyl's criterion give the assertion. Adding $e_m/2$ preserves it, and a vanishing neighborhood of integers has zero asymptotic frequency. Now $Q_m-X_m=e_m-2\{Z_m/2\}$, proving the distribution claim.

## Reproducible check

Run `python3 -B verify_staircase.py 200` with python-flint. For $d=1$ it constructs the exact integer polynomial in $y$ and counts positive roots by Descartes subdivision. The two substitutions cover $(0,1)$ and $(1,\infty)$ and a root at the split causes an explicit stop. All real roots are positive by the parking interpretation. Floating point enters only the predictor.

From 6 through 200 cars there were no increments outside zero and two. The 58 gaps between observed jumps consisted of 42 threes and 16 fours. The [Sturm implementation](verify_root_counts.py) agreed on all 35 counts from 6 through 40 cars using [separately constructed coefficients](verify_perturbation.py). The uncorrected floor prediction missed at 9, 13, 16, 23, 33, 43, 56, 79, 92, 105, 118, 131, 186 and 199. At 200 cars the exact nonreal count was 120. These finite checks do not establish a starting index for the eventual gap law.

### More than one missing space

The [longest-suffix identity](PARKING-FLOW.md) gives an exact polynomial for each deficit. Run `python3 -B verify_deficits.py 200` with python-flint. Each scan starts at $m=d+2$ so the degree is $m$. This includes three earlier sizes in the first row compared with the run starting at six.

| Deficit | Nonreal at 200 | Gaps of 3 | Gaps of 4 | Other gaps | Uncorrected rounding misses |
| ---: | ---: | ---: | ---: | --- | ---: |
| 1 | 120 | 42 | 17 | None | 14 |
| 2 | 120 | 45 | 14 | None | 8 |
| 3 | 120 | 45 | 14 | None | 6 |
| 4 | 122 | 48 | 12 | None | 4 |
| 5 | 122 | 47 | 11 | 12 to 17 and 17 to 19 | 12 |
| 6 | 122 | 49 | 11 | None | 13 |

Here a jump is indexed by the new car count. All 1,167 comparisons had increment zero or two. The gaps of five and two at deficit five show why the eventual qualification matters. A separate Sturm count on the same polynomials agreed from 7 through 35 cars at deficit five.
