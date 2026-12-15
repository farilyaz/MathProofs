# Erdős #677 search and replay

Can two disjoint intervals of consecutive positive integers with the same length have the same least common multiple? A counterexample consists of positive integers $a,b,k$ with $b\ge a+k$ and
$$
\operatorname{lcm}(a,\ldots,a+k-1)=\operatorname{lcm}(b,\ldots,b+k-1).
$$
The catalog uses starts $n=a-1$ and $m=b-1$. The equal-length problem remains open. [Problem statement](https://www.erdosproblems.com/677) · [Literature and status](https://erdosproblems.ai/problems/677)

[Verified ranges](README.md)

## Why the search covers every later start

Write $P_k(a)=\prod_{i=0}^{k-1}(a+i)$ and $g_k(a)=P_k(a)/\operatorname{lcm}(a,\ldots,a+k-1)$. If $c_q(a)$ counts multiples of $q$ in the interval, then
$$
v_p(g_k(a))=\sum_{e\ge1,\ p^e<k}\max(0,c_{p^e}(a)-1).
$$
The product counts every multiple at each power. The LCM counts that power once when a multiple occurs. Powers at least $k$ occur at most once, so each prime's contribution depends only on the start modulo its largest power below $k$. These moduli are pairwise coprime. The Chinese remainder theorem therefore gives all possible quotients by combining their prime contributions. [Farhi and Kane on the product-to-LCM quotient](https://cseweb.ucsd.edu/~dakane/lcm.pdf)

Given the earlier LCM $L$, a later match must have $P_k(b)=Lg$ for one of these quotients. The program keeps quotients divisible by $k!/\gcd(L,k!)$, rejects products below $P_k(a+k)$, and checks modular product residues. For each remaining product it searches for $b$ using the bound $b\le\lfloor P_k(b)^{1/k}\rfloor\le b+k-1$ and the strict increase of $P_k$. A match is accepted only after both LCMs are recomputed from the intervals.

The quotient and inversion passed 800 direct checks. The search also matched exhaustive comparisons over lengths 1–24 and earlier starts through 30. Those comparisons bounded the later start independently using $g_k(b)\mid(k-1)!$, which follows from $c_q(b)-1\le\lfloor(k-1)/q\rfloor$.

## Reproduce

From this directory, run with Python 3.

```sh
python3 -B search.py --first-length 5 --last-length 8 --last-start 500000
python3 -B search.py --first-length 9 --last-length 16 --last-start 100000
python3 -B search.py --first-length 17 --last-length 24 --last-start 50000
```

If the search finds a witness, it writes a JSON certificate. Verify it with `python3 -B search.py --replay counterexample.json`.


### Check the quotient tables

Run `python conjectures/erdos-677/test_quotient.py` from the repository root.
For each length from 5 to 24 and start from 1 to 200, this compares the table
lookup with the product of the interval divided by its LCM. The first mismatch
reports both coordinates. This checks 4,000 intervals without running the search.
