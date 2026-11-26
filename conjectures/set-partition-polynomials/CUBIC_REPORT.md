# Cubic real-rootedness and a range of unbounded degree

26 November 2026

Let $P_{n,j}(t)$ count the set partitions of $[n]$ by their number of blocks of size at least $j$. All block sizes are allowed.

**Analytic theorem.** If $n\ge j\ge1024$ and $j^2\ge16n(1+\log n)$, then $P_{n,j}$ has simple negative roots. In particular, for every fixed degree $d\ge1$, all sufficiently large cutoffs $j$ give simple negative roots throughout $dj\le n<(d+1)j$. This also covers growing degrees. For example, at $n=\lfloor j^{3/2}\rfloor$, the inequality holds for all sufficiently large $j$ and the degree tends to infinity.

**Cubic theorem.** For every $j\ge4$ and $3j\le n<4j$, the polynomial has three distinct negative roots. The analytic theorem covers all $j\ge1024$ in this range. An exact finite certificate covers the remaining cutoffs. Together with the [quadratic proof](QUADRATIC_REPORT.md), this gives real-rootedness whenever $j\ge4$ and $n<4j$. Consecutive interlacing remains unresolved by these arguments.

## Exact marked-block coefficients

Write $c_m=B_m/m!$, where $B_m$ is the ordinary Bell number. Put $A_j(z)=\sum_{r\ge j}z^r/r!$ and $H_j(z)=j!z^{-j}A_j(z)$. If $P_{n,j}(1+x)=\sum_k M_k x^k$, counting partitions with an unordered choice of $k$ marked large blocks gives

$$
\frac{M_k}{n!} = \frac{1}{k!(j!)^k}[z^{n-kj}] H_j(z)^k\sum_{m\ge0}c_m z^m.
$$

Let $d=\lfloor n/j\rfloor$ and $q_m=c_m/c_{m-1}$ for positive $m$. Normalized Bell log-concavity says $q_m$ is nonincreasing. This follows from the Bender–Canfield theorem, as applied in Lemma 2 of Asai, Kubo and Kuo. [Bell-number log-concavity](https://arxiv.org/pdf/math/0104137)

Define $h=1/((j+1)q_n)$. The coefficient of $z^\ell$ in $H_j$ is at most $(j+1)^{-\ell}$. For $m=n-kj$ and $0\le\ell\le m$, monotonicity of $q$ gives $c_{m-\ell}\le c_m q_n^{-\ell}$. Thus when $h<1$, the constant term of $H_j^k$ gives the lower bound and the geometric series gives the upper bound

$$
L_k\le M_k\le L_k(1-h)^{-k},
\qquad L_k=\frac{n!c_{n-kj}}{k!(j!)^k},
\qquad 0\le k\le d.
$$

Applying these bounds to successive coefficients gives, for $1\le k<d$ and $N=n-(k-1)j$,

$$
\frac{M_k^2}{M_{k-1}M_{k+1}}
\ge \frac{k+1}{k}\frac{(1-h)^{2k}}{R_N(j)},
\qquad
R_N(j)=\frac{c_N c_{N-2j}}{c_{N-j}^2}.
\tag{1}
$$

We use the polynomial criterion $M_k^2>4M_{k-1}M_{k+1}$ for every interior coefficient. For completeness, at $x=-u_k$ with $u_k=\sqrt{M_{k-1}/M_{k+1}}$, the combined magnitudes of the terms adjacent to term $k$ are strictly smaller than its magnitude. The successive ratios $M_{i-1}/M_i$ increase, so the magnitudes farther from term $k$ decrease on each side. Each remaining alternating tail, starting two places from term $k$, contributes with its sign or contributes zero. The sign at $-u_k$ is therefore $(-1)^k$. The $u_k$ increase with $k$, and the signs at 0 and sufficiently negative $x$ are $+1$ and $(-1)^d$. The intermediate value theorem yields $d$ distinct negative roots in $x$. This is the standard Kurtz criterion. [A published application and statement](https://pmc.ncbi.nlm.nih.gov/articles/PMC8388949/)

Translation gives simple real roots in $t$. The coefficients of $P_{n,j}$ are nonnegative and its constant term is positive, since the all-singleton partition contributes to it. All these roots are therefore strictly negative.

## Proof of the analytic theorem

Theorem 5.2 of Grunwald and Serafin gives the bounds

$$
\frac{1-8/(7m)}{W(m)}\le q_m\le\frac{1+8/(7m)}{W(m)},
$$

where $W(m)e^{W(m)}=m$. We apply these bounds only at indices within the analytically proved range $m\ge743$. [Explicit bounds for Bell numbers and their ratios, §5](https://arxiv.org/html/2408.14182v1#S5)

Since $n\ge1024$, the lower estimate gives $q_n\ge1/(2\log n)$. In fact, $W(n)\le\log n$ since $W(n)\ge1$, and $1-8/(7n)>1/2$. Hence $h\le2\log n/j$. The hypothesis and $n\ge j$ imply $j\ge16(1+\log n)$, so $h<1/2$. For $k\le d$,

$$
2k\log(1-h)\ge-4kh\ge-8n\log n/j^2>-1/2.
$$

Write $R_N(j)=\prod_{i=1}^j q_b/q_a$, with $a=N-2j+i$ and $b=a+j$. All factors are at most 1. For the at least $j/4$ indices $i>\lfloor3j/4\rfloor$, we have $a>3j/4\ge768$ and $b\le n$. The estimate above and the elementary logarithmic bounds give

$$
\log(q_b/q_a)\le -\log\bigl(W(b)/W(a)\bigr)
+\frac{8}{7b}+\frac{8}{7a-8}.
$$

The two error terms sum to at most $3/a<4/j$. Also $d\log W(x)/d\log x=1/(1+W(x))$ and $W(b)\le\log n$, so integration gives

$$
\log\bigl(W(b)/W(a)\bigr)
\ge\frac{\log(b/a)}{1+\log n}
\ge\frac{j}{n(1+\log n)}
\ge\frac{16}{j}.
$$

The second inequality follows from integrating $1/x\ge1/b$ from $a$ to $b$. Each selected factor contributes less than $-12/j$ to the log, so $R_N(j)<e^{-3}$. Inequality (1) is then strictly stronger than $M_k^2/(M_{k-1}M_{k+1})>e^{5/2}>4$, proving the analytic theorem. For degree one, real-rootedness follows directly from the coefficients.

For the cubic strip $3j\le n<4j$, it suffices that $64(1+\log(4j))/j<1$. The left-hand side decreases on $j\ge1024$. At $j=1024$ it is less than $640/1024$, using $\log(4096)<9$. This proves the cubic strip for all $j\ge1024$. For any fixed $d$, the same comparison with $n<(d+1)j$ applies once $j$ is large enough.

## Exact coverage for cutoffs 4 through 1023

For any fixed cutoff $j$ and interval $\ell\le n\le u$ in the cubic strip, apply (1) for both $k=1$ and $k=2$. By monotonicity of $q$, $h$ is at most its value at $u$. Write $a=\ell-(k-1)j$ and $b=u-(k-1)j$. The product comparison from the quadratic proof yields

$$
R_{n-(k-1)j}(j)\le \frac{c_a/c_{a-j}}{c_{b-j}/c_{b-2j}}.
$$

The verifier tests the strict factor-4 inequalities at these worst-case bounds using exact rationals. Failed interval tests are subdivided down to singleton, if necessary. At any singleton where this sufficient test fails, the verifier computes the ordinary cubic coefficients by both existing exact recurrences and tests the cubic discriminant. A real cubic has three distinct real roots exactly when its discriminant is positive. Positive coefficients then make them negative.

The two Bell generators agreed through index 4091. The computation covered 523,770 parameter pairs with 2,050 certified intervals and 51 direct cubic discriminants. The result file records the intervals and the coefficients and discriminants for the direct cases. The verifier checks that the intervals and direct cases partition each strip exactly. [Verifier](verify_cubic.py) · [Certificate data](results/cubic_verification.json)

Reproduce from this directory with `.venv/bin/python verify_cubic.py`. The recorded verification took 52.87 wall seconds and 52.59 CPU seconds, using one of eight logical cores. The analytic theorem requires no computation, and the earlier quadratic report supplies the verification of the quadratic strip.

A separate replay checked all 4,100 interval inequalities by integer cross multiplication. It used SymPy to confirm the discriminant and count three negative roots in each of the 51 direct cases. It also checked complete coverage and the source hash.

The unrestricted conjecture and its known cases are described in the author's catalog. The analytic range here is derived from the cited Bell bounds and the marked-block argument. The literature search has not established priority for this extension. [Author's open-problem catalog](https://www.symmetricfunctions.com/realRootedOpenProblems.htm)
