# The weighted Morse-link valuation formula fails even for n ≥ 7

**Theorem.** For every positive integer $k\equiv93\pmod{32768}$, the indices
$7,8,2055$ rule out a single 2-adic parameter and additive constant in the
Gao–Gu valuation formula. In particular, starting the formula at $n=4$
does not repair it.

## Which question this settles

[Gao and Gu, Conjecture 4.12](https://arxiv.org/pdf/1908.03914#page=26)
proposed the formula for all $n\ge2$. The
[November 27 counterexample](https://doi.org/10.5281/zenodo.24579593)
uses $k=2$ and indices $2,3,19$. Its authors
[explicitly left the version starting at 4 open](https://github.com/KenWuqianghao/kenwu-lab/blob/91d81a869ebcb23f3c53bd85183a44a3409fa428/results/morse-link-2adic-conjecture/README.md)
and reported that their data suggested failure on the original range exactly
for $k\equiv2\pmod4$. The odd exponent parameter $k=93$ refutes both
suggestions. Postnikov's separate $k=1$ question remains outside this result.

## Proof

For a Dyck path of length $2n$, give a step up from height $h$ weight
$(2h+1)^{2k}$ and a step down weight one. Write $L_n^{(k)}$ for the sum
of path weights, $C_n=\binom{2n}{n}/(n+1)$ for the Catalan number, and
$s_2(n)$ for the binary digit sum. The proposed formula is

$$
d_k(n):=v_2(L_n^{(k)}-C_n)-s_2(n)=c_k+v_2(n-\alpha_k).
$$

At $k=93$, the following residues are computed modulo $2^{18}=262144$.
The differences are nonzero modulo this modulus, so their valuations are exact.

| $n$ | $L_n^{(93)}$ | $C_n$ | Difference modulo $2^{18}$ | $v_2$ of difference | $s_2(n)$ | $d_{93}(n)$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 7 | 197037 | 429 | 196608 | 16 | 3 | 13 |
| 8 | 63886 | 1430 | 62456 | 3 | 1 | 2 |
| 2055 | 91470 | 222542 | 131072 | 17 | 4 | 13 |

Exactly one of $7-\alpha$ and $8-\alpha$ is odd. Hence $c=\min(13,2)=2$.
The first and last rows now require

$$
v_2(7-\alpha)=v_2(2055-\alpha)=11.
$$

Dividing both differences by $2^{11}$ would give two odd 2-adic integers
differing by one. This is impossible. Equivalently the first row forces
$\alpha\equiv2055\pmod{4096}$ and the last forces $\alpha\equiv7\pmod{4096}$.

For every odd integer $a$, $a^2\equiv1\pmod8$. Each squaring increases
the guaranteed power of two in the difference from one by at least one.
After 15 squarings, $a^{2\cdot32768}\equiv1\pmod{2^{18}}$. Thus replacing
93 by $93+32768t$ for any nonnegative integer $t$ preserves each edge weight,
each path product and all three residues. This proves the theorem.

## Reproducing the finite calculation

Run the [standard-library verifier](verify_tail.py) from the repository root.

~~~sh
python3 -B conjectures/gao-gu-4-12/verify_tail.py
~~~

The first calculation starts with a single walk at height zero. To reach
height $h$ it adds a down-step from $h+1$ or a weighted up-step from $h-1$,
discarding heights above the number of steps remaining. The final entry at
height zero is the required sum.

The second calculation decomposes an excursion above level $h$ at its first
return. With $z$ marking semilength and $b_h=(2h+1)^{186}$, the excursion
series satisfies $G_h=1+b_h zG_{h+1}G_h$. Impose a height ceiling $N=2055$,
so $G_N=1$. No path of semilength at most $N$ can exceed the ceiling.
Starting with $Q_N=Q_{N+1}=1$ and computing

$$
Q_h=Q_{h+1}-b_h zQ_{h+2}
$$

gives $G_h=Q_{h+1}/Q_h$ by backward induction. The code divides $Q_1$ by
$Q_0$ as a power series through degree $N$. Each denominator has constant
term one, so this calculation works modulo $2^{18}$ without any precision
loss. Each of the three coefficients must agree with the walk calculation.
