# One shared cutoff gives an exact real-root transition

**Research draft.** Fix $1\le m\le n$. Label the cars from 1 to $m$ and the spaces from 1 to $n$. Each car tries its preference and takes the first free space at or to its right. Sum over preference words $w$ for which everyone parks. For a single integer cutoff $1\le a<n$ put
$$
P_a(t)=\sum_w t^{\#\{i:w_i>a\}},\qquad M=n-m+1.
$$
Every car uses the same cutoff. The [strict excedance polynomial](README.md) instead uses cutoff $i$ for car $i$.

## Theorem

- For $a\le M$ all roots are negative real, with multiplicities given by
$$
P_a(t)=(a+(M-a)t)\,(a+(n+1-a)t)^{m-1}.
$$
- For $a>M$, the degree is $D=n-a$. If $D$ is even there are **no real roots**. If $D$ is odd there is **exactly one**, simple, in $(-a/(D+1),-1/(D+1))$.

In particular for every even $m\ge4$, moving the cutoff from $M$ to $M+1$ takes a polynomial with one real root of multiplicity $m-1$ to a degree-$m-2$ polynomial with no real roots. This changes the statistic on the same set of parking words, without changing the number of spaces. For six cars on six spaces,
$$
P_1(t)=(1+6t)^5,\qquad
P_2(t)=63+744t+3375t^2+7000t^3+5625t^4.
$$
Both evaluate to $16807$ at one.

## Splitting the street

Write $D=n-a$ in both cases. A successful word has at most $k$ preferences in the last $k$ spaces for each $k$. Conversely these suffix tests suffice. Sorting preferences from largest to smallest and assigning spaces from right to left proves that a feasible assignment exists. First-vacancy parking preserves feasibility by exchanging the current car into its earliest available feasible spot and moving any displaced car to the vacated spot.

Fix the $r$ labels preferring the last $D$ spaces. For $0\le r\le D$, their preferences must themselves park in those spaces. The count is
$$
(D+1-r)(D+1)^{r-1}.
$$
Indeed, on a circle with $D+1$ spots, each word leaves $D+1-r$ vacancies. By rotation symmetry the number of words leaving a specified spot empty is the displayed quantity. Cutting there identifies them with the successful linear words. This includes $r=0$. For background see [Kenyon and Yin](https://arxiv.org/abs/2103.17180).

The other $h=m-r$ preferences lie in $[a]$. Their sorted values must satisfy $w_{(i)}\le M+i-1$ for $1\le i\le h$, by the same suffix tests. These constraints and the test on the last $D$ spaces together suffice, since the last $r$ sorted values have exactly the bounds for parking $r$ cars on $D$ spaces after subtracting $a$.

If $a\le M$ the first $h$ bounds are automatic. Thus the coefficient of $t^r$ is
$$
\binom mr a^{m-r}(D+1-r)(D+1)^{r-1}.
$$
Here $D\ge m-1$, and when $r=D+1=m$ the formula gives zero as required. Binomial expansion proves the first case.

## The positive integral

Suppose $a>M$. Put $\ell=a-M=m-D-1\ge1$. For $r\le D$ we have $h\ge\ell+1$. Only the first $\ell$ sorted preferences in the initial block impose nontrivial constraints. Define
$$
\Omega=\{0<x_1<\cdots<x_\ell,\quad x_i\le M+i-1\}.
$$
The number of valid assignments for the $h$ initial labels equals
$$
\frac{h!}{(h-\ell)!}\int_\Omega (a-x_\ell)^{h-\ell}\,dx.
$$
To see this, give each integer preference $j$ a unit interval $(j-1,j]$. Every word has volume one and taking ceilings preserves the order bounds. Order the continuous coordinates, ignoring ties of measure zero. The first $\ell$ coordinates range over $\Omega$ and the remaining ordered coordinates have simplex volume $(a-x_\ell)^{h-\ell}/(h-\ell)!$. Multiply by $h!$ for the labels. This uses the classical [parking-function volume method of Pitman and Stanley](https://arxiv.org/abs/math/9908029).

Multiply the last formula by the late count and $\binom mr$. The identity $h-\ell=D+1-r$ cancels the factor $D+1-r$ against the factorial. Summing the coefficients now gives
$$
P_a(t)=\frac{m!}{(D+1)!}\int_\Omega
v\,[v+(D+1)t]^D\,dx,\qquad v=a-x_\ell.
$$
Here $1<v<a$ almost everywhere and $v$ varies over an interval. The leading coefficient is positive. For even $D$ the integral is strictly positive for every real $t$. For odd $D$ its derivative is strictly positive by the same argument applied to $D-1$. The endpoint signs at $-a/(D+1)$ and $-1/(D+1)$ are negative and positive respectively. This proves the theorem.

## Probability interpretation

For a uniform successful word with $a\le M$, the count is the sum of independent variables with laws $\mathrm{Bernoulli}((M-a)/M)$ and $\mathrm{Binomial}(m-1,(n+1-a)/(n+1))$. For $a>M$ it is a mixture of binomials. Sample a point of $\Omega$ with density proportional to $v(v+D+1)^D$, then draw from $\mathrm{Binomial}(D,(D+1)/(v+D+1))$. Both claims follow by dividing the generating functions by $P_a(1)$.

## Exact checks

Run `python3 -B verify_common_cutoff.py` with Python 3.10 or later and assertions enabled. The [script](verify_common_cutoff.py) compares the formula to a suffix dynamic program for all 2,660 triples through 20 spaces and to enumeration of the actual words in 70 cases through six spaces. The [Sturm routine](verify_root_counts.py) also checks all 1,140 cases above the cutoff boundary in this range. These tests are separate from the proof.

For the integral, write $V_{\ell,j}=\int_\Omega x_\ell^j\,dx$ with $M$ fixed. Integrating the last coordinate gives
$$
(j+1)V_{\ell,j}=(M+\ell-1)^{j+1}V_{\ell-1,0}-V_{\ell-1,j+1},
\qquad V_{0,j}=\mathbf1_{j=0}.
$$
The checker uses rational arithmetic and expands powers of $a-x_\ell$.
