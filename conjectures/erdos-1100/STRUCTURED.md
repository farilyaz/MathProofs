# A structured lower bound for Erdős problem #1100

For each $n\ge4$, set $m=n-3$ and $R=2^m$. Use the positive integer weights $R,2R,4R$ and $2R-3\cdot 2^i$ for $0\le i<m$. All subset sums are distinct. The [prime transfer](README.md#integer-weight-certificates-at-fourteen-through-sixteen-primes) turns each disjoint adjacency in this order into a coprime consecutive divisor pair of a squarefree integer with exactly $n$ prime factors.

| Prime factors | Pairs from this family | Yi Yu's lower bound |
| ---: | ---: | ---: |
| 13 | 598 | 476 |
| 14 | 938 | 765 |
| 15 | 1,470 | 1,232 |
| 16 | 2,304 | 1,987 |
| 17 | 3,633 | 3,208 |
| 18 | 5,726 | 5,183 |
| 19 | 9,036 | 8,378 |
| 20 | 14,297 | 13,547 |
| 21 | 22,654 | 21,910 |
| 22 | 35,916 | 35,441 |
| 23 | 57,002 | 57,334 |

The comparison uses Yi Yu's bound $2F_n+n-3$ with $F_1=F_2=1$. These are finite lower bounds on the extremal function, and the growth question remains open. [Problem and source discussion](https://aixiv.online/problems/erdos-1100)

## Exact enumeration

Encode a subset by the mask $a$ for the $m$ weights indexed by $i$ and the three-bit digit $j$ for $R,2R,4R$. Thus $0\le a<R$ and $0\le j\le7$. Its sum is

```math
S(a,j)=R(2\,\mathrm{popcount}(a)+j)-3a.
```

Reducing modulo $R$ gives $-3a$. As $3$ is invertible modulo $R$, equal sums force equal masks $a$ and then equal digits $j$. This proves distinctness.

Write each potential sum as $Rb+t$ with $0\le t<R$. The residue gives the unique mask $a\equiv -3^{-1}t\pmod R$ in the allowed range. Since $b=2\,\mathrm{popcount}(a)+j-\lceil 3a/R\rceil$, recover $j$ from $b$ and $a$. A pair $(b,t)$ occurs as a subset sum exactly when the recovered digit is between $0$ and $7$. Scanning first by increasing $b$ and then by increasing $t$ visits each subset in order. Two consecutive masks are disjoint precisely when their bitwise AND is zero.

The total weight is $R(2m+7)-3(R-1)$. Complementation reverses the strict order, so the middle edge joins complementary subsets and contributes one. Both sums of any edge strictly above the middle exceed half the total weight, which precludes disjointness. The count therefore only needs the previous mask and stops at half the total weight. The algorithm takes $O(n2^n)$ time and a constant number of machine words for these sizes.

## Replay

The [C++20 checker](structured_orders.cpp) defaults to four through twenty-two weights. Pass `28` to replay the extended counts. A separate direct sort of all subset sums agreed with the streamed results through twenty weights. The [Python replay](verify_divisors.py) cross-checks the family by direct sorting through sixteen weights and checks the separate 2,578-pair witness at sixteen weights.

```sh
proof=conjectures/erdos-1100
c++ -O3 -std=c++20 "$proof/structured_orders.cpp" -o /tmp/erdos-1100-structured
/tmp/erdos-1100-structured
```
