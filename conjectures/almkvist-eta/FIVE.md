# At five, one integral series cannot interpolate η

This finite argument is independent of the [analytic draft for primes at least seven](README.md).
It concerns the positive convention $\eta(1)=5$.

**Claim.** No $f(z)\in\mathbb Z_5[[z]]$ satisfies $f(5^r)=\eta(5^r)$
for all $1\le r\le9$. In particular an integral interpolation with the
quadratic character modulo five cannot cover the prime five. That
character evaluates to zero at five, so its term vanishes for $r\ge1$.

The [separate analytic draft](EXCEPTION.md) addresses arbitrary
coefficients and infinite subsequences, beyond this finite test. Blanco Gómez’s
[original conjecture](https://aixiv.online/abs/2611.01460) allows finitely
many exceptional primes and does not require integral coefficients.

## A necessary divisibility condition

Write $E$ for forward shift in the exponent $r$ and set
$D=\prod_{i=0}^7(E-5^i)$. Evaluating the monomial $z^a$ at the nine
arguments and applying $D$ starting at level one gives

$$
5^a\prod_{i=0}^7 (5^a-5^i).
$$

This vanishes for $a<8$. Otherwise its valuation is
$a+0+1+\cdots+7=a+28\ge36$. By linearity and convergence at all
nine points, the result for any integral series must vanish modulo
$5^{36}$. More generally the degree-seven interpolation polynomial on
the first eight points misses the ninth value by this same operator,
since the leading shift coefficient is one.

## Counterexample to divisibility

The formula for the left arm of the sum is

$$
\eta(n)=\frac{5}{3n}\sum_{k=0}^{\lfloor n/5\rfloor}
(-1)^k(n-2k)\binom nk^3\binom{4n-5k-1}{3n-1}.
$$

Using this formula gives the following residues.

| $r$ | $\eta(5^r)\bmod 5^{36}$ |
| --- | ---: |
| 1 | 19255 |
| 2 | 13018019003508440072441130 |
| 3 | 11835638690449819466972380 |
| 4 | 11817647170285329720878630 |
| 5 | 3826143848160848519706755 |
| 6 | 4617321001748189828300505 |
| 7 | 3220337139824972054863005 |
| 8 | 3220337139824972054863005 |
| 9 | 3220337139824972054863005 |

Successively replace the row by adjacent differences $b-5^i a$ for
$i=0,\ldots,7$. The final residue is

$$
8\,731\,149\,137\,020\,111\,083\,984\,375=3\cdot5^{35}
\pmod{5^{36}}.
$$

This proves the claim. The loss is exactly one power of five for these
nine values. Indeed $D$ on the degree-eight monomial has valuation 36,
so the leading coefficient of the unique degree-at-most-eight
interpolation polynomial has valuation $-1$.

## Reproduce the calculation

Run from the repository root with Python 3.10 or later.

```sh
python3 -B conjectures/almkvist-eta/check_five.py
```

The [factorial implementation](check_five.py) stores each needed factorial
as a valuation and a unit. The [second implementation](verify.py) starts
with the first term and updates it by the ratio of consecutive terms.
Both retain $36+r$ digits through the final division by $5^r$ and
check that the division is exact. They agree at all nine nodes.
