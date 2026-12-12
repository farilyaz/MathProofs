# Unboundedly many nonreal roots of parking-function excedance polynomials

Let $E_n(t)=\sum_w t^{\operatorname{exc}(w)}$ for parking functions $w$ of length $n$, with the original strict preference-word statistic $\operatorname{exc}(w)=\#\{i:w_i>i\}$.

**Theorem.** The number of distinct nonreal roots of $E_n$ tends to infinity. For every fixed $k$, there is a constant $C_k$ such that, for all sufficiently large $n$, at least $k$ distinct nonreal roots lie within $C_k/\sqrt n$ of $1$.

More precisely, let $A$ be the area under a standard Brownian excursion and $L(z)=\mathbb E e^{-zA}$. If $z_0$ is a zero of $L$ of multiplicity $d$, then for every sufficiently small disk about $z_0$ the normalized entire function
```math
F_n(z)=e^{-(n-1)z/(2\sqrt n)}\,E_n(e^{z/\sqrt n})/E_n(1)
```
has exactly $d$ zeros there for all sufficiently large $n$. This extends [Meena's length-17 counterexample](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#counterexamplesParkingPeaks) to the unweighted asymptotic regime. The proof does not require the [finite root-count computations](README.md).

## The limiting distribution

Let $v_1\le\cdots\le v_n$ be the sorted preferences of a uniform parking function. Independently choose a uniform permutation $\pi$ of the $n$ indices. The word $(v_{\pi(i)})_{i=1}^n$ is a uniform parking function, since all arrangements of its content have the same number of preimages under permutation. Write
```math
X_n=\sum_i\mathbf 1_{\{v_{\pi(i)}>i\}},\qquad
Y_n=\sum_i\mathbf 1_{\{\pi(i)>i\}},\qquad
A_n=\sum_{j=1}^n(j-v_j).
```
Then $Y_n$ is a permutation excedance count and is independent of $A_n$. By the classical equidistribution with descents and the Eulerian central limit theorem, $(Y_n-(n-1)/2)/\sqrt n$ tends to $G\sim N(0,1/12)$. The parking-function displacement limit gives $A_n/n^{3/2}\Rightarrow A$. The area $A_n$ is exactly the total displacement after parking, since every spot from $1$ to $n$ is occupied. [Eulerian limit theorem](https://www.symmetricfunctions.com/eulerian.htm) · [Chassaing and Marckert, §4.1](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_8/PDF/v8i1r14.pdf#page=9)

To compare the two counts, condition on the sorted preferences. Since $v_j\le j$, their difference is $\sum_i B_{i,\pi(i)}$, where $B_{ij}=\mathbf 1_{\{v_j\le i<j\}}$. The number of ones in $B$ is $A_n$, so its permutation sum has conditional mean $A_n/n$.

For an $n$-by-$n$ array $B$, let $\widetilde B$ be obtained by subtracting the row and column averages and adding the grand average. The centered permutation sum is $\sum_i\widetilde B_{i,\pi(i)}$. Its variance is $\sum_{i,j}\widetilde B_{ij}^{\,2}/(n-1)$: the square terms give $\sum_{i,j}\widetilde B_{ij}^{\,2}/n$, and the cross terms give $\sum_{i,j}\widetilde B_{ij}^{\,2}/(n(n-1))$ by the zero row and column sums. Double centering is an orthogonal projection in the sum-of-squares norm. Hence
```math
\operatorname{Var}(Y_n-X_n\mid v_1,\ldots,v_n)\le \frac{A_n}{n-1}.
```
As $A_n/n^{3/2}$ is tight, conditional Chebyshev gives $(Y_n-X_n-A_n/n)/\sqrt n\to0$ in probability. Indeed, on $A_n\le M n^{3/2}$ its conditional variance after division by $\sqrt n$ is at most $M\sqrt n/(n-1)$, and the complementary probability can be made arbitrarily small. The independence of $Y_n$ and $A_n$ then gives
```math
Z_n=\frac{X_n-(n-1)/2}{\sqrt n}\ \Rightarrow\ G-A,
```
with $G$ independent of $A$.

## Convergence for complex arguments

We need exponential integrability uniformly in $n$. For the area, take $n$ independent uniform preferences on a circle of $n+1$ spots. Rotating all preferences so that the unique empty spot is $n+1$ produces a uniform parking function. Every circular word lies in a free orbit of $n+1$ rotations, with one parking representative. If $N_i$ is the occupancy count of preferences at spot $i$ in the original word, put
```math
U_n=\max_{0\le j\le n+1}\left|\sum_{i=1}^j N_i-\frac{nj}{n+1}\right|.
```
The centered preference count on any circular interval has absolute value at most $2U_n$, by subtracting two centered prefixes. This remains true for a wrapped interval because the centered total is zero. If $S_j$ counts the preferences in the first $j$ spots after rotation, then $A_n=\sum_{j=1}^n(S_j-j)\le2nU_n$. The Dvoretzky–Kiefer–Wolfowitz inequality gives
$\mathbb P(U_n>x\sqrt n)\le2e^{-2x^2}$, by realizing the discrete preferences as rounded independent uniform variables on $[0,1]$ and using the empirical distribution at grid points. [Circular parking and the displacement](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_8/PDF/v8i1r14.pdf#page=9) · [Massart's DKW inequality](https://doi.org/10.1214/aop/1176990746)

The conditional mean of $X_n$ is $\mu_n=(n-1)/2-A_n/n$. Conditional on the preferences, swapping two entries of $\pi$ changes $X_n$ by at most two. Expose $\pi$ sequentially in the Doob martingale of $X_n$. For two possible values at the next position, couple their completions by swapping those values. The conditional expectations thus differ by at most two, so each martingale increment has absolute value at most two. Azuma's inequality gives $\mathbb P(|X_n-\mu_n|>x\sqrt n\mid v_1,\ldots,v_n)\le2e^{-x^2/8}$.

Combining these bounds, $\sup_n\mathbb P(|Z_n|>x)\le4e^{-x^2/32}$. In particular $\sup_n\mathbb E e^{R|Z_n|}$ is finite for every $R>0$. Weak convergence and uniform integrability give convergence of $\mathbb E e^{zZ_n}$ for each $z$, and the same bound gives equicontinuity on compact sets via $\sup_n\mathbb E[|Z_n|e^{R|Z_n|}]<\infty$. Therefore
```math
F_n(z)=\mathbb E e^{zZ_n}\ \longrightarrow\ e^{z^2/24}L(z)
```
locally uniformly on $\mathbb C$.

## Zeros of the limiting transform

The area bound passes to $A$ and gives a sub-Gaussian upper tail. Hence $L$ is entire and has order at most two, by bounding $\mathbb E e^{|z|A}$ using that tail. It is positive on the real axis. Suppose it has only finitely many zeros. By Hadamard factorization, $L(z)=Q(z)e^{az^2+bz}$ with $Q$ a real polynomial normalized by $Q(0)=1$. The exponential is normalized at zero, and $a,b$ are real by the reality of a local logarithm of $L/Q$ near zero. [Hadamard factorization theorem, Theorem 3.16](https://people.math.harvard.edu/~ctm/home/text/class/harvard/101/16/html/www/math213a/home/course/course.pdf#page=93)

There exist finite $M$ and $p>0$ with $\mathbb P(A\le M)=p$. For real $x\ge0$, we have $pe^{-Mx}\le L(x)\le1$, so $\log L(x)/x^2\to0$. The factorization now forces $a=0$, because $\log|Q(x)|=O(\log x)$ as $x\to\infty$. On the imaginary axis $|L(it)|\le1$, and with $a=0$ and $b$ real this bounds $|Q(it)|$. Thus $Q$ is constant. The remaining transform $e^{bz}$ would make $A$ deterministic, but the Brownian excursion area has variance $5/12-\pi/8>0$. It follows that $L$ has infinitely many distinct zeros, all nonreal. [Janson, Brownian excursion area moments](https://projecteuclid.org/journals/probability-surveys/volume-4/issue-none/Brownian-excursion-area-Wrights-constants-in-graph-enumeration-and-other/10.1214/07-PS104.pdf#page=12)

For any finite set of distinct zeros of $L$, take disjoint disks about them avoiding the real axis, with no other zeros on or inside their boundaries. Local uniform convergence and Rouché's theorem give the corresponding counts for $F_n$ in those disks. On their bounded union $z\mapsto e^{z/\sqrt n}$ is injective for large $n$ and maps nonreal $z$ to nonreal points. These images are roots of $E_n$ and lie within $O(n^{-1/2})$ of $1$. Choosing as many distinct limit zeros as desired proves the theorem.
