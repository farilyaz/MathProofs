# Zero density for the excursion transform and parking excedance polynomials

Let $E_n(t)$ count the original strict excedance statistic on length-$n$ parking functions. Let $A$ be the area of a standard Brownian excursion and $L(z)=\mathbb E e^{-zA}$.

**Limiting transform.** The number of zeros of $L$ in $|z|\le R$, counted with multiplicity, is asymptotic to $R^2/(24\pi)$. After dividing locations by $R$ and masses by $R^2$, the zero measures converge locally to a measure on the two rays of arguments $\pm3\pi/4$, with radial density $r/(24\pi)$ on each ray.

**Parking polynomials.** There exists an absolute $\eta_0>0$ such that for every fixed $0<\eta<\eta_0$, the number of roots of $E_n$ in the window
```math
|\sqrt n \log t|\le\eta\sqrt{\log n}
```
is asymptotic to $\eta^2\log n/(24\pi)$. Here the logarithm is the principal branch, and roots are counted with multiplicity. These roots are nonreal for sufficiently large $n$. With the rescaling $\sqrt n\log t/(\eta\sqrt{\log n})$, their zero measures have the same limit on the unit disk as those of $L$. This makes the [unbounded-root result](ASYMPTOTIC.md) quantitative in a shrinking neighborhood of $1$.

## Logarithmic growth of the excursion transform

For $x>0$ the real-axis growth is
```math
\lim_{x\to\infty} x^{-2}\log L(-x)=\frac1{24}.
```
The standard excursion has the law of the norm of three independent Brownian bridges. Its area is therefore at least the integral of the first bridge, a centered Gaussian of variance $1/12$. This gives $L(-x)\ge e^{x^2/24}$. The logarithmic right-tail estimate $\log\mathbb P(A>s)\sim-6s^2$ gives the matching upper bound. For any $0<\delta<6$, bounding the tail by $C_\delta e^{-(6-\delta)s^2}$ and integrating gives $L(-x)\le 1+C'_\delta x e^{x^2/(4(6-\delta))}$ by completing the square. Let $\delta$ tend to zero. This also gives a global bound $|L(z)|\le C e^{C|z|^2}$. [Excursion as a Bessel bridge](https://www.stat.berkeley.edu/~aldous/206-Exch/Papers/pitman_CSP.pdf#page=8) · [Janson and Louchard, equation (1.3)](https://arxiv.org/pdf/0707.0991#page=2)

In the sector $|\arg z|<3\pi/4$, the [Darling–Louchard series](LIMIT-ZEROS.md#a-sector-restriction-for-large-limit-zeros) gives, locally uniformly away from the boundary rays and the origin,
```math
L(Rz)=\sqrt{2\pi}\,Rz\exp(-2^{-1/3}\alpha_1(Rz)^{2/3})(1+o(1)).
```
In particular $R^{-2}\log|L(Rz)|\to0$ there. On any compact set in this sector away from zero, the modulus is at least $e^{-C R^{2/3}}$ for all sufficiently large $R$.

In the sector about the negative real axis, put $w=-z$. Fix $a>1/24$ and $\pi/4<\alpha<\pi/2$. On the positive $w$-axis, $L(-w)e^{-a w^2}$ is bounded by real-axis growth. On the ray $\arg w=\alpha$, the Airy series bounds $L(-w)$, and $\operatorname{Re}((1+i\cot(2\alpha))w^2)=0$. Therefore
```math
L(-w)\exp\!\bigl(-a(1+i\cot(2\alpha))w^2\bigr)
```
is bounded on both rays of the sector $0\le\arg w\le\alpha$. Its growth is at most exponential in $|w|^2$, and $\alpha<\pi/2$. The sector Phragmén–Lindelöf principle gives the same bound throughout. For $0\le\theta=\arg w<\pi/4$, we obtain
```math
\log|L(-w)|\le a|w|^2(\cos(2\theta)-\cot(2\alpha)\sin(2\theta))+O_{a,\alpha}(1).
```
Conjugation gives the corresponding bound for negative $\theta$. Sending $a$ to $1/24$ and $\alpha$ to $\pi/4$ gives the asymptotic upper envelope $\operatorname{Re}(z^2)/24$ on the whole open west sector. [Sector Phragmén–Lindelöf principle](https://people.math.osu.edu/costin.9/pages/p117.pdf#page=31)

## From logarithms to zeros

Define $u(z)=\operatorname{Re}(z^2)/24$ on $|\arg(-z)|<\pi/4$, and $u(z)=0$ outside that sector. We claim
```math
R^{-2}\log|L(Rz)|\ \longrightarrow\ u(z)\qquad\text{in }L^1_{\mathrm{loc}}(\mathbb C).
```

For a sequence $R\to\infty$, the subharmonic logarithms are locally bounded above by the global growth estimate. They are zero at the origin. Subharmonic compactness therefore gives a subsequential limit $v$ in $L^1_{\mathrm{loc}}$, represented by a subharmonic function. The Airy series gives $v=0$ on the open complementary sector. In the west sector, the upper envelopes from Phragmén–Lindelöf give $v\le u$ almost everywhere and hence everywhere by the sub-mean inequality, since $u$ is harmonic there. At $-1$, the disk sub-mean inequality for the approximating logarithms gives $v(-1)\ge1/24$: first pass to the limit in the disk averages, then shrink the disk. The maximum principle applied to $v-u$ makes it identically zero on the west sector. This identifies the limit almost everywhere and proves the claim for the full family. [Subharmonic compactness, Lemma 4.1](https://www.math.mcgill.ca/toth/Eigenfunctions%28Zelditch%29.pdf#page=37)

The distributional Laplacian of $\log|L(Rz)|/(2\pi)$ counts zeros of $L(Rz)$ with multiplicity. Taking Laplacians of the normalized logarithms therefore gives local weak convergence of the zero measures divided by $R^2$ to $(2\pi)^{-1}\Delta u$. Inside each sector $u$ is harmonic. On either boundary ray $u$ is continuous and its interior outward normal derivative is $-r/12$. Integration by parts gives the measure $r\,dr/(24\pi)$ on each ray. The vertex creates no point mass, since $u=O(r^2)$ and its sectorwise gradient is $O(r)$. The unit circle has zero mass under the limit measure, so the normalized disk count tends to $2\int_0^1 r\,dr/(24\pi)=1/(24\pi)$.

The same proof applies on a disk $|z|<2$ to holomorphic functions $J_R(z)$ with $J_R(0)=1$ and
```math
\sup_{|z|\le2}|J_R(z)-L(Rz)|\le e^{-cR^2}
```
for some fixed $c>0$ and all sufficiently large $R$. The Airy series gives a relative approximation on compact subsets of the complementary sector away from the origin. The west-sector upper envelopes and the limiting value at $-1$ are also preserved. Thus the unit-disk zero count of $J_R$ is asymptotic to $R^2/(24\pi)$.

## A growing approximation window for parking functions

Use the random variables from the [parking-function coupling](ASYMPTOTIC.md#the-limiting-distribution). Let $X_n$ be the parking excedance count, $Y_n$ the independent-permutation excedance count in the coupling, and $A_n$ the parking area. Set
```math
Z_n=\frac{X_n-(n-1)/2}{\sqrt n},\quad
V_n=\frac{Y_n-(n-1)/2}{\sqrt n},\quad
W_n=\frac{A_n}{n^{3/2}}.
```
Here $V_n$ and $W_n$ are independent. The conditional variance bound for $Y_n-X_n$ gives $\|Z_n-(V_n-W_n)\|_2=O(n^{-1/4})$, since $\mathbb E A_n=O(n^{3/2})$ from the uniform area tail bound. Both $Z_n$ and $V_n-W_n$ have uniform sub-Gaussian tails. For $Z_n$ and $W_n$ this was shown in the [complex convergence proof](ASYMPTOTIC.md#convergence-for-complex-arguments); for $V_n$ it follows from the Eulerian real-rootedness theorem and the resulting representation as a centered sum of independent Bernoulli variables divided by $\sqrt n$. [Eulerian zeros and variance](https://www.symmetricfunctions.com/eulerian.htm)

We also have a coupling of $W_n$ with $A$ for which
```math
\|W_n-A\|_2=O((\log n)/\sqrt n).
```
To see this, put $N=n+1$ and represent circular preferences by rounding $n$ independent uniforms upwards to the grid $j/N$. Let $g_j$ be the centered empirical process at $j/N$, namely the number of preferences in the first $j$ spots minus $nj/N$, divided by $\sqrt n$. The rotation to a parking function starts at a grid point where $g_j$ is minimal. Indeed, the rotated centered prefix differences are all nonnegative, since the corresponding parking surpluses are nonnegative and the centered differences add $j/(N\sqrt n)$ to each scaled surplus. Summing the rotated surpluses gives the exact identity
```math
W_n=\frac{N}{n}\left(\frac1N\sum_{j=0}^{N-1}g_j-\min_{0\le j<N}g_j\right)-\frac1{2\sqrt n}.
```
The KMT approximation couples the full empirical process to a standard Brownian bridge $B_n$ with supremum error $O((\log n)/\sqrt n)$ in $L^2$, by integration of its exponential probability bound. The grid average and minimum change by at most twice this error. Replacing the bridge grid average and grid minimum by the integral and the continuous minimum has $L^2$ error $O(\sqrt{\log n/n})$: write the bridge as Brownian motion minus its linear endpoint term, and apply the reflection principle and a union bound to the maximum increment within the $N$ grid intervals. Finally $\int_0^1B_n(s)\,ds-\min B_n$ has the law of $A$ by the Vervaat transform. [Chassaing and Marckert, Theorems 4.3 and 4.7](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_8/PDF/v8i1r14.pdf#page=10)

For real random variables $S,T$ with uniform sub-Gaussian tails, the inequality
```math
|e^{zS}-e^{zT}|\le |z|\,|S-T|\bigl(e^{|z|\,|S|}+e^{|z|\,|T|}\bigr)
```
and Cauchy–Schwarz bound the difference of their transforms by $C|z|e^{C|z|^2}\|S-T\|_2$. Apply it to the two couplings above. For $V_n$, the Bernoulli factorization gives
```math
\log\mathbb E e^{z V_n}=\frac{n+1}{24n}z^2+O(|z|^3/\sqrt n),
\qquad |z|\le n^{1/8}.
```
Each centered Bernoulli factor has a log expansion at zero with quadratic term equal to half its variance and cubic remainder uniform over its probability parameter. The Eulerian variance is $(n+1)/12$. The displayed bound implies an error at most $C n^{-1/2}(1+|z|^3)e^{C|z|^2}$ when replacing $\mathbb E e^{zV_n}$ by $e^{z^2/24}$ on this range.

Independence of $V_n,W_n$ and the two transform comparisons now give
```math
\left|e^{-z^2/24}\mathbb E e^{zZ_n}-L(z)\right|
\le C n^{-1/4} e^{C|z|^2},
\qquad |z|\le n^{1/8}.
```
Let $R_n=\eta\sqrt{\log n}$ and put $J_{R_n}(w)=e^{-(R_n w)^2/24}\mathbb E e^{R_n w Z_n}$. If $\eta$ is sufficiently small, the last bound is at most $e^{-c R_n^2}$ uniformly on $|w|\le2$ for some $c>0$. The preceding zero-measure argument applies to $J_{R_n}$.

Finally, $\mathbb E e^{zZ_n}=e^{-(n-1)z/(2\sqrt n)}E_n(e^{z/\sqrt n})/E_n(1)$. The exponential change of variable is injective on the disks under discussion for large $n$ and preserves multiplicities. A real image there would be positive, where $E_n$ has no zeros. The parking-polynomial count and its angular distribution follow.
