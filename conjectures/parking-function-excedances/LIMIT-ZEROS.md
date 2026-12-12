# Certified locations of limiting parking-function roots

Let $A$ be the area under a standard Brownian excursion and $L(z)=\mathbb E e^{-zA}$. The [parking-function limit theorem](ASYMPTOTIC.md) transfers each zero of $L$ to a limiting location of the scaled roots of the strict excedance polynomial.

**Result.** Each of the following disks contains exactly one zero of $L$, counted with multiplicity. Both radii are $10^{-22}$. The conjugate disks give two more simple zeros.

| Real part of center | Imaginary part of center |
| ---: | ---: |
| −10.224234561606938774040810 | 12.808187418948978168302451 |
| −14.535566109365955862502080 | 16.063031915507048040655477 |

For either isolated zero $z_*$, the degree-$(n-1)$ parking-function excedance polynomial has a simple root $\zeta_n$ with $\sqrt n(\zeta_n-1)\to z_*$. The two pairs are nonreal and inside the unit circle for all sufficiently large $n$. This certificate isolates the stated disks and leaves open which zeros have smallest modulus.

## Bounding the Taylor terms

Use the Takács moment formula and its recursion, as collected in Janson's equations (6)–(7). If $a_k$ is the coefficient of $z^k$ in $L(z)$, then
```math
a_k=\frac{(-1)^k4\sqrt\pi\,2^{-k/2}K_k}{\Gamma((3k-1)/2)},\qquad
K_0=-\tfrac12,\qquad
K_k=\frac{3k-4}{4}K_{k-1}+\sum_{j=1}^{k-1}K_jK_{k-j}.
```
For even $k$ the coefficient is rational, because the half-integer gamma value contains the same factor $\sqrt\pi$. For odd $k$ the coefficient is rational times $\sqrt{2\pi}$. The [exact verifier](verify_limit_zeros.py) generates the polynomial $P$ through degree 600 in this form. It encloses $\pi$ with alternating arctangent sums in Machin's identity and encloses its required square root by integer square roots. [Janson's formulas for excursion-area moments](https://arxiv.org/pdf/0704.2289#page=5)

For a uniform remainder bound, write the excursion as the norm of three independent standard Brownian bridges. At each $t$ its value divided by $\sqrt{t(1-t)}$ has the chi distribution with three degrees of freedom. Write $h=\int_0^1\sqrt{t(1-t)}\,dt=\pi/8<2/5$. Jensen's inequality with the probability density $\sqrt{t(1-t)}/h$ gives
```math
\mathbb E e^{2A^2}\le (1-4h^2)^{-3/2} <5.
```
Here we used the moment generating function of a chi-square variable with three degrees of freedom. Completing the square now gives $|L(z)|\le5\exp((\operatorname{Re} z)^2/8)$. This bound holds for complex $z$ because the absolute value of the integrand is at most $e^{|\operatorname{Re}z|A}$. [Brownian excursion and three-dimensional Bessel bridge](https://www.stat.berkeley.edu/~aldous/206-Exch/Papers/pitman_CSP.pdf#page=8)

Apply Cauchy's coefficient estimate on $|z|=46$. On $|z|\le23$ the degree-600 remainder is at most
```math
T=5\cdot 3^{265}\cdot 2^{-600}.
```
Indeed, $5e^{46^2/8}<5\cdot3^{265}$ and the geometric sum of $(23/46)^k$ for $k\ge601$ is $2^{-600}$. The two unit disks around the listed centers lie inside $|z|<23$, so the error in $P'(c)$ at either center $c$ is also at most $T$, by Cauchy's derivative estimate.

## Rouché's comparison

For each rational center $c$, the verifier bounds $|L(c)|$ above and $|L'(c)|$ below by evaluating $P(c)$ and $P'(c)$ in exact rational arithmetic with the square-root enclosure and the error $T$. Let $M$ bound $|L|$ on the unit circle around $c$. The bound above allows $M=5\cdot3^{18}$ at the first center and $M=5\cdot3^{32}$ at the second. Cauchy's estimate there bounds the terms of degree at least two on $|z-c|=r$ by $Mr^2/(1-r)$. The verifier checks the strict inequality
```math
|L(c)|+\frac{Mr^2}{1-r}<r|L'(c)|.
```
Thus $L$ and $L'(c)(z-c)$ have the same number of zeros in the disk. The local uniform convergence from the [limit theorem](ASYMPTOTIC.md) then gives a unique simple parking-polynomial root in the image of the disk under $z\mapsto e^{z/\sqrt n}$, for sufficiently large $n$. Applying the same argument to arbitrarily small disks about $z_*$ proves the stated limit.

## A sector restriction for large limit zeros

If $0<\alpha_1<\alpha_2<\cdots$ are the magnitudes of the negative real zeros of the Airy function, the Darling–Louchard formula gives
```math
L(z)=\sqrt{2\pi}\,z\sum_{j\ge1}\exp(-2^{-1/3}\alpha_j z^{2/3})
\qquad (|\arg z|<3\pi/4,\ z\ne0),
```
using the principal power. The formula on positive reals extends to this sector by the identity theorem. The series converges locally uniformly there since $\alpha_j$ grows on the order of $j^{2/3}$ and $\operatorname{Re}(z^{2/3})>0$. On every closed subsector $|\arg z|\le3\pi/4-\epsilon$, that real part tends to infinity with $|z|$. After dividing out the first summand, the remaining summands have total absolute value tending to zero by dominated convergence. Hence each such closed subsector contains only finitely many zeros of $L$. [Airy zero growth and the spectral Laplace formula](https://arxiv.org/pdf/0704.2289#page=15)

## Replay

```sh
python3 conjectures/parking-function-excedances/verify_limit_zeros.py
```
