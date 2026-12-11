# A bound for Fibonacci-style block repetition

Consider the repeated-block construction for disjoint subset-sum adjacencies. Fix an integer $r\ge2$. The primary weights $p_i$ begin with $1,2,4,\ldots,2^{r-1}$, and each subsequent weight is the sum of the previous $r$. Within a fiber of equal primary sum, use bitmask order, with larger indices more significant. This is the order induced by secondary weights $1,2,4,\ldots$.

Let $D_n$ count fibers in the first $n$ weights whose first and last masks are disjoint. This includes the empty fiber. Define $E_j=0$ for $j\le0$ and $E_j=1$ for $1\le j\le r$. Then
```math
E_j=\sum_{k=r}^{2r-1} E_{j-k}\quad(j>r),\qquad
D_n=1+\sum_{j=1}^{n-r}E_j .
```
The sum is empty for $n\le r$. For fixed $r$, the exponential rate of $D_n$ is the positive solution of $\sum_{k=r}^{2r-1}\rho_r^{-k}=1$. It is at most $\rho=1.324717\ldots$, the positive root of $\rho^3=\rho+1$, uniformly over $r$. In particular this family does not furnish a block whose disjoint endpoint rate exceeds the golden-ratio lower bound for [Erdős #1100](https://www.erdosproblems.com/1100).

## Exact recurrence

Write $S_m=\sum_{i=1}^m p_i$. The attainable primary sums fill $[0,S_m]$ because $p_m\le S_{m-1}+1$. The identity $p_m\ge p_{m-1}+p_{m-2}$ for $m\ge3$ gives $p_m>S_{m-2}$ by induction. Also, $S_m-2p_m=S_{m-r-1}$ for $m\ge r+1$. It holds at $m=r+1$, when $S_{r+1}=2p_{r+1}$, and its two sides then have the same successive differences by $p_m=2p_{m-1}-p_{m-r-1}$.

Write $L_m(t)$ and $H_m(t)$ for the least and greatest masks representing $t$. The least mask omits index $m$ whenever $t\le S_{m-1}$, and the greatest includes it whenever $t\ge p_m$. Interpret $E_m$ as the number of integers $0\le u\le\lfloor S_{m-1}/2\rfloor$ for which $L_m(p_m+u)$ and $H_m(u)$ are disjoint. The initial powers of two give $E_1=\cdots=E_r=1$, since only $u=0$ works in that range.

For a good fiber of the $n$-weight block, $2t\le S_n$. At $t<p_n$ both masks omit index $n$, giving the old $D_{n-1}$ good fibers. At $t=p_n+u$, for $n>r$, the greatest mask contains $n$, and the least omits it because $t\le S_n/2\le S_{n-1}$. The least mask must then include indices $n-1$ down through $n-r+1$. At each such index $i$, the remaining target is at least $p_i+p_{i-1}>S_{i-1}$. The greatest mask's residual $u$ is below $p_{n-r+1}$ because $2u\le S_{n-r-1}$. Removing those forced, mutually disjoint indices leaves $L_{n-r}(p_{n-r}+u)$ and $H_{n-r}(u)$. This proves $D_n-D_{n-1}=E_{n-r}$, since $0\le u\le\lfloor S_{n-r-1}/2\rfloor$.

Now split the $E_m$ count for $m>r$ at $u=S_{m-r-1}$.

- Below or at the split, the least mask at $p_m+u$ omits $m$ and again uses $m-1$ down through $m-r+1$. The greatest mask at $u$ uses none of those indices since $u\le S_{m-r-1}<p_{m-r+1}$. After removing the forced indices, disjointness requires $p_{m-r}+2u\le S_{m-r}$, exactly the $E_{m-r}$ range.
- Above the split, the least mask at $p_m+u$ uses $m$, and the greatest mask at $u$ omits it since $u\le S_{m-1}/2<p_m$. What remains is an equal-sum fiber of the first $m-1$ weights. Of its $D_{m-1}$ good fibers, exactly $D_{m-r}$ are at or below the split. All masks there omit indices above $m-r$, and every good fiber of the $m-r$ block has $t\le\lfloor S_{m-r}/2\rfloor\le S_{m-r-1}$.

Thus $E_m=E_{m-r}+D_{m-1}-D_{m-r}$. Substituting the difference identity gives the stated recurrence.

## Rate of the construction

For fixed $r$, compare the positive terms $E_m$ with $\rho_r^m$. The two sequences obey the same homogeneous recurrence beyond the initial indices, so fixed positive multiples of the exponential bound $E_m$ from below and above. The difference formula then gives the same rate for $D_n$.

At $\rho$ the characteristic sum equals one for both $r=2$ and $r=3$, using $\rho^3=\rho+1$ and $\rho^5=\rho^2+\rho+1$. For $r\ge3$, the change in the sum from $r$ to $r+1$ is $\rho^{-2r}+\rho^{-(2r+1)}-\rho^{-r}<0$. This proves $\rho_r\le\rho$. It also gives a uniform bound $E_m\le\rho^{m-1}$ by induction, hence $D_n=O(\rho^n)$ with an absolute constant even if $r$ depends on $n$. For the finite-block bound, let $\varphi=(1+\sqrt{5})/2$. When $n>r$, the added term $E_{n-r}\le\rho^{n-r-1}<\varphi^{n-2}$. Starting from $D_n=1$ for $n\le r$, induction using $\varphi^{n-1}+\varphi^{n-2}=\varphi^n$ proves $D_n<\varphi^n$ for every positive $n$. For $r=2$, the endpoint counts start $1,1,2,3,4,6,8,11,15$. [Related recurrence in OEIS A020716](https://oeis.org/A020716)

To see the relevance to repetition, place $b$ identical blocks in lexicographic order of primary-sum tuples, then break ties lexicographically by their secondary masks. Suitable radix scales realize this order by positive weights. Inside a primary tuple, a disjoint adjacency has empty prefixes and disjoint endpoint fibers on every block after the first differing secondary mask. Between primary tuples, the unchanged primary prefix requires disjoint endpoint fibers, and the suffix rolls from full masks to empty masks. Each type thus counts a constant times $1+D_n+\cdots+D_n^{b-1}$. The exponential base per weight is $D_n^{1/n}$ when $D_n>1$, so repetition of any fixed block in this family falls short of the golden ratio.

The [direct replay](verify_repetition.py) computes the minimum and maximum masks at every sum for $2\le r\le8$ and up to 18 weights, and compares with both recurrences.
