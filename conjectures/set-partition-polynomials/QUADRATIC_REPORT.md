# Real-rootedness in the quadratic range

26 November 2026

**Result.** For every integer $j\ge4$ and $2j\le n<3j$, the polynomial $P_{n,j}(t)$ counting ordinary set partitions of $[n]$ by the number of blocks of size at least $j$ has two distinct negative roots. The proof applies a published Bell-number estimate for $j\ge1024$ and verifies the remaining 523,770 parameter pairs with exact integer and rational arithmetic. For $n<2j$ the polynomial is constant or linear. The result therefore establishes real-rootedness up to $n<3j$ for every $j\ge4$. Higher degrees and consecutive interlacing remain outside the result.

## Literature check

The author's January 2024 question and current catalog give the same unrestricted block statistic. The catalog reports a proof for cutoff 3 and proofs for two variants that restrict the allowed sizes of blocks. Those results have different hypotheses from the quadratic range considered here. Searches for the original title, the cutoff statistic, and the quadratic or discriminant case did not locate a proof of this exact range. The literature check does not establish priority. [Original question](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials) · [Author’s catalog](https://www.symmetricfunctions.com/realRootedOpenProblems.htm)

The proof uses two established results about ordinary Bell numbers. Asai, Kubo and Kuo prove log-concavity of $B_m/m!$ in Lemma 2 by applying Bender–Canfield with weights $1/(m-1)!$. Grunwald and Serafin give the explicit ratio estimate in Theorem 5.2. We use it only for indices at least 769, within the range $m\ge743$ handled analytically in their proof. [Asai, Kubo and Kuo, Lemma 2](https://arxiv.org/pdf/math/0104137) · [Grunwald and Serafin, Theorem 5.2](https://arxiv.org/html/2408.14182v1#S5.Thmtheorem2)

## From the discriminant to Bell-number ratios

Write $B_m$ for the Bell number and $c_m=B_m/m!$. If a partition $\pi$ has $X(\pi)$ large blocks, define $M_1=\sum_\pi X(\pi)$ and $M_2=\sum_\pi\binom{X(\pi)}{2}$. In the quadratic range, $X$ is at most two. Expanding $t^{X}=(1+(t-1))^X$ gives

$$P_{n,j}(t)=B_n+M_1(t-1)+M_2(t-1)^2.$$

Translation preserves the discriminant, which is $M_1^2-4B_nM_2$. Counting ordered choices of one or two large blocks gives the exact identities

$$
\frac{M_1}{n!}=\sum_{r=j}^n\frac{c_{n-r}}{r!},\qquad
\frac{2M_2}{n!}=\sum_{\substack{r,s\ge j\\r+s\le n}}\frac{c_{n-r-s}}{r!s!}.
$$

It suffices to prove $2c_n c_{n-r-s}<c_{n-r}c_{n-s}$ for each pair in the second sum. Multiplying each comparison by $(n!)^2/(r!s!)$ and summing gives $4B_nM_2<M_1^2$. The terms of $M_1^2$ whose sizes sum to more than $n$ are positive and can be omitted from the comparison.

Put $q_m=c_m/c_{m-1}$ for $m\ge1$. By normalized Bell log-concavity, $q_m$ is nonincreasing. The ratio

$$R_n(r,s)=\frac{c_nc_{n-r-s}}{c_{n-r}c_{n-s}}$$

is nonincreasing in $r$ at fixed $s$. Indeed, the factor $c_{n-r-s}/c_{n-r}$ is the reciprocal of the product of $q_m$ for $m=n-r-s+1,\ldots,n-r$. Increasing $r$ shifts this interval to smaller indices and increases the product weakly. Symmetry gives the same monotonicity in $s$. It is enough, therefore, to show

$$R_n(j,j)=\frac{c_nc_{n-2j}}{c_{n-j}^2}=\prod_{i=1}^{j}\frac{q_{n-j+i}}{q_{n-2j+i}}<\frac12.$$

## Analytic proof for every cutoff from 1024 onward

Let $W(x)>0$ solve $W(x)e^{W(x)}=x$. Theorem 5.2 of Grunwald and Serafin, divided by $m$, gives

$$\frac{1-8/(7m)}{W(m)}\le q_m\le\frac{1+8/(7m)}{W(m)}.$$

For $i>\lfloor3j/4\rfloor$, write $a=n-2j+i$ and $b=a+j$. Then $a>3j/4\ge768$, $a\le2j-1$, $b<3j$, and $b/a>3/2$. Both Bell-ratio indices are in the analytic range of the cited theorem. The other factors of the product are at most 1 by log-concavity.

Logarithmic differentiation of $We^W=x$ yields $d\log W(x)/d\log x=1/(1+W(x))$. Throughout $[a,b]$, $W(x)\le W(b)\le\log(3j)$, where the second inequality follows from $W(b)\ge1$ and $b=W(b)e^{W(b)}<3j$. Integrating gives

$$\log\frac{W(b)}{W(a)}\ge\frac{\log(b/a)}{1+\log(3j)}>\frac{2/5}{1+\log(3j)}.$$

Here $\log(3/2)>2/5$ follows from $\log x>2(x-1)/(x+1)$ for $x>1$, by differentiating their difference. The logarithmic error from the two ratio estimates is at most

$$\log(1+8/(7b))-\log(1-8/(7a))\le\frac{8}{7b}+\frac{8}{7a-8}\le\frac{3}{a}<\frac4j.$$

The middle bound holds for $a\ge5$ and $b\ge a$. The function $(1+\log(3j))/j$ decreases for $j\ge1024$. At $j=1024$, $\log(3072)<9$ since $e>8/3$ and $(8/3)^9>3072$. Consequently $(2/5)/(1+\log(3j))>40/j$ for every $j\ge1024$. Each of the selected factors thus has $\log(q_b/q_a)<-36/j$. There are $j-\lfloor3j/4\rfloor\ge j/4$ such factors, so $R_n(j,j)<e^{-9}<1/2$.

## Exact proof for the remaining cutoffs

For $4\le j\le1023$, all $n\in[2j,3j-1]$ are covered by a list of integer intervals. On a given interval $L\le n\le U$, monotonicity of $q_m$ bounds the two products in the ratio as follows:

$$
R_n(j,j)=\frac{c_n/c_{n-j}}{c_{n-j}/c_{n-2j}}
\le\frac{c_L/c_{L-j}}{c_{U-j}/c_{U-2j}}.
$$

The numerator product is largest at $L$, and the denominator product is smallest at $U$. For each interval, the verifier checks $2c_Lc_{U-2j}<c_{L-j}c_{U-j}$ by cross multiplication. If an interval is too wide to pass this sufficient test, the verifier bisects it. The saved result contains 2,041 intervals with no gaps or overlaps and an independent rational check of each inequality. Two independent procedures, the Bell triangle and a Stirling-number recurrence, agreed on every $B_m$ up to $m=3068$. The original project's block recurrence also agreed with the direct marked-block coefficient formulas for all 814 pairs in the quadratic range with $4\le j\le40$. [Verification code](verify_quadratic.py) · [Exact verification results](results/quadratic_verification.json)

Combining the two ranges gives a strictly positive discriminant throughout. The coefficients of $t^0$ and $t^2$ are positive because there is an all-singleton partition and a partition with two blocks of size $j$. All coefficients are nonnegative, so there are no roots on $[0,\infty)$. The two real roots are therefore distinct and negative.

## Reproduction

Run the following from the `partition_polynomial_research` directory with the existing Python environment. The verifier uses standard-library integers and rationals for the finite proof. The coefficient cross-check also uses the existing `research.py` and its pinned SymPy dependency.

```sh
.venv/bin/python verify_quadratic.py
```

The recorded verification took 14.14 seconds wall time and 13.62 seconds CPU time. The preliminary exploration took 2.63 wall seconds. These ran sequentially as single Python workers on eight logical cores, with the computational share bounded by one core, or 12.5% of reported CPU capacity. The proof extends the earlier finite sweep by treating every cutoff through a finite exact check and an analytic bound for the infinite tail. [Environment and prior study](README.md)
