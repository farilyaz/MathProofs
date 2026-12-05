# Erdős #677 — equal LCMs of disjoint intervals

For positive starts $a,b$ and length $k$, an exact counterexample satisfies $b\ge a+k$ and
\[
\operatorname{lcm}(a,\ldots,a+k-1)=\operatorname{lcm}(b,\ldots,b+k-1).
\]
The catalog starts are $n=a-1$ and $m=b-1$. The public sources checked still describe this equal-length problem as open. Erdős's examples at unequal lengths do not meet this specification. [Statement](https://www.erdosproblems.com/677) · [Recent status and literature](https://erdosproblems.ai/problems/677)

## Exact search with no upper bound on the later start

Let $P_k(a)=\prod_{i=0}^{k-1}(a+i)$ and let $g_k(a)$ be the product divided by the LCM. If $c_q(a)$ counts multiples of $q$ in the interval, then
\[
v_p(g_k(a))=\sum_{e:\,p^e<k}\max(0,c_{p^e}(a)-1).
\]
Indeed, the valuation of the product counts every multiple at every power, and the valuation of the LCM counts one at each power that occurs. Powers at least $k$ cannot occur twice. For each prime the scanner tabulates the expression over one period, the largest power $p^e<k$. These periods are pairwise coprime, so the Chinese remainder theorem gives the possible values of $g_k$ by combining the prime contributions. This uses the classical product-to-LCM quotient. [Farhi and Kane](https://cseweb.ucsd.edu/~dakane/lcm.pdf)

For a given earlier start $a$, compute its LCM $L=P_k(a)/g_k(a)$. A later match must satisfy $P_k(b)=Lg$ for one of the possible quotients $g$. The scanner rejects targets that are too small, that fail divisibility by $k!$, or that miss a modular image of the product polynomial. It inverts each surviving target by exact integer search, using
\[
b\le \lfloor P_k(b)^{1/k}\rfloor\le b+k-1.
\]
The product is strictly increasing on positive starts. Recomputing both LCMs from the original intervals verifies any match before the program saves a witness.

## First search

| Lengths | Earlier start $a$ | Later start $b$ |
| --- | --- | --- |
| 5–16 | 1–100,000 | All $b\ge a+k$ |
| 17–24 | 1–10,000 | All $b\ge a+k$ |

No counterexample was found. The bounded search covered 1,280,000 earlier-start and length pairs. The quotient and product inversion agreed with direct evaluations in 800 checks. An independent exhaustive comparison on small intervals tested all later starts permitted by the largest quotient. The historical unequal-length example was rejected.

## Extended search

For each earlier LCM $L$, a target product $Lg$ must be divisible by $k!$. Thus the later quotient $g$ must be divisible by $k!/\gcd(L,k!)$. It must also satisfy $Lg\ge P_k(a+k)$ since the later interval is disjoint. The scanner caches quotient lists matching the divisibility condition and uses binary search to skip the values below the lower bound. The optimized search agreed with independent brute-force checks at lengths 1–24 for earlier starts through 30. The brute-force upper bound uses $g_k(b)\mid(k-1)!$, which follows by bounding the number of multiples of each prime power in a window.

| Lengths | Earlier starts covered cumulatively | Later start |
| --- | --- | --- |
| 5–8 | 1–500,000 | All $b\ge a+k$ |
| 9–16 | 1–100,000 | All $b\ge a+k$ |
| 17–24 | 1–50,000 | All $b\ge a+k$ |

No counterexample was found in the cumulative 3,200,000 length and earlier-start pairs.

Run from this directory with Python 3.

```sh
python3 -B search.py --last-start 10000
python3 -B search.py --first-start 10001 --last-start 100000 --last-length 16
python3 -B search.py --first-length 5 --last-length 8 --first-start 100001 --last-start 500000
python3 -B search.py --first-length 17 --last-length 24 --first-start 10001 --last-start 50000
python3 -B search.py --replay counterexample.json
```

The final command is for a saved certificate.
