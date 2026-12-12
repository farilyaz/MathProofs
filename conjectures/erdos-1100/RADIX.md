# An upper bound for binary digits in a larger radix

Fix integers $r\ge2$ and $m\ge1$. Set $q=2^r$ and take a radix $b$ with $q/2<b<q$. At each of the $m$ positions use $r$ primary weights $2^j b^i$ for $0\le j<r$ and $0\le i<m$. Order subsets by primary sum and break each tie using an additive secondary vector with distinct values in every tied group. This extends the [paired ternary case](TERNARY.md), which has $r=2$ and $b=3$.

**Theorem.** For fixed $r,b$, the number of disjoint adjacencies has upper exponential base strictly below $\varphi=(1+\sqrt5)/2$ per weight. Uniformly over $r,b,m$, there are at most $27\varphi^{rm}$ disjoint adjacencies. Thus allowing the digit size and radix to vary does not improve the golden-ratio base in this class.

## Counting the possible unions

A subset chooses a binary mask digit $d\in[0,q-1]$ at each position. Its ordinary radix-$b$ target digit $t$ and carries $c,c'$ satisfy $d+c=t+bc'$. Each carry is zero or one since $q-1<2b-1$. For a pair of disjoint subsets the two mask digits have disjoint bits, and their sum is the union digit. This sum is at most $q-1$. Both outgoing carries cannot be one, since the two mask digits would then sum to at least $2b-2\ge q$. The two possible states are therefore two zero carries and unequal carries.

For a fixed target, suppose two disjoint subsets have union $U$. Then the primary sum of $U$ is twice the target. Consider just the subsets of $U$ having that target. Complementation inside $U$ reverses their secondary order, because complementary secondary scores add to the secondary sum of $U$. Only the middle edge in that restricted order can join complements. An edge between those subsets in the full tied group remains adjacent in the restricted order. Consequently each union can account for at most one disjoint adjacency.

Let $C_r(d)$ count pairs of disjoint binary masks $(a,a+d)$ with both masks in $[0,q-1]$. For $d\ge q$ this count is zero. Define

```math
s_b=C_r(b),\qquad u_b=C_r(b-1)+C_r(b+1).
```

Let $h_b$ count the digits $0\le t<b$ for which at least one of the pairs $(t,t+b-1)$ and $(t+b,t-1)$ consists of valid mask digits with disjoint bits. In particular $h_b\le u_b$. For two representations of the same target, the matrix counting digit choices for the transitions between carry states is

```math
M=\begin{pmatrix}1&s_b\\ r&h_b\end{pmatrix},
```

with the state of two zero carries first. From zero carries the only way to stay at zero is $t=0$, and to split they use $(t,t+b)$. From unequal carries they reset to zero when $(t,t-1)$ is disjoint, which occurs exactly when $t$ is one of the $r$ powers of two below $b$. The two pairs defining $h_b$ account for the ways to keep the carries unequal. A digit counts only once in this last transition. For a fixed target digit and carry transition the union digit is determined by the sum of the two carry equations, even if both orientations of unequal carries are possible.

Every disjoint pair in a tied group has primary target below $b^m$. Indeed, the total primary weight is $(q-1)(b^m-1)/(b-1)<2(b^m-1)$ and the target cannot exceed half of it. The target's carry path therefore starts and ends at zero. Its digits and carry states determine the union, so the total number of disjoint adjacencies within tied groups is bounded by $(M^m)_{00}$.

## Consecutive primary sums

The primary sums fill an interval of integers. Ordinary radix digits cover $0$ through $b^m-1$, and complements cover the rest because the two intervals overlap. Thus an edge between groups joins targets $t$ and $t+1$. If the two subsets are disjoint, both targets are below $b^m$ by the same bound on the total primary weight.

Reading from the least significant position, adding one changes an initial run of $b-1$ digits to zeros, then increases the next digit by one. In the initial run the two representation carries stay zero. The only possible disjoint pair of digits is $(b-1,0)$ since $(b-1,b)$ shares a bit for a non-power-of-two radix $b$. At the first increased digit, an ordinary pair $(d,d+1)$ is disjoint for at most $r$ choices of $d$. If one outgoing carry is one, the mask digits differ by $b-1$ or $b+1$, giving at most $u_b$ choices. The remaining digits coincide and follow the matrix $M$. Each possible pair of consecutive targets allows at most one edge between their groups. With $e_0=(1,0)^{\mathsf T}$ the total number of edges between groups is therefore bounded by

```math
\sum_{k=0}^{m-1} (r,u_b)M^k e_0.
```

## Comparing the matrix with the golden ratio

Put $x=\varphi^r$. In all admissible cases we have

```math
x>\max(1,h_b),\qquad
(x-1)(x-h_b)>r s_b,\qquad
u_b\le 12(x-h_b).
```

For $r\ge9$, every shift in $s_b$ or $u_b$ is at least $q/2$. Its disjoint-pair count is at most $F_r$. To see this, the smaller mask has top bit zero, the larger has top bit one, and deleting those bits leaves a shift on $r-1$ bits. The [binary shift bound](GROWTH.md#a-bound-from-dyadic-intervals) gives $F_r$. It follows that $s_b\le F_r$ and $h_b\le u_b\le2F_r$. Binet's formula gives $x>(11/5)F_r-1$. Also $F_r>(5/2)(r+2)$ for $r\ge9$, by induction starting at $F_9=34$. Hence $x-1>2F_r$ and $x-h_b>F_r/5-1$, which prove the first two inequalities. Since $F_r\ge34$, the latter lower bound exceeds $F_r/6$, proving the third inequality.

For $2\le r\le8$, the following exact check covers every admissible radix. It uses the stricter comparison point $y=(8/5)^r<x$.

```python
from fractions import Fraction

for r in range(2, 9):
    q = 1 << r
    y = Fraction(8, 5) ** r

    def pairs(d):
        return sum(a & (a + d) == 0 for a in range(q - d))

    for b in range(q // 2 + 1, q):
        s = pairs(b)
        u = pairs(b - 1) + pairs(b + 1)
        h = sum(
            (t + b - 1 < q and t & (t + b - 1) == 0)
            or (t > 0 and t + b < q and (t + b) & (t - 1) == 0)
            for t in range(b)
        )
        assert y > max(1, h)
        assert (y - 1) * (y - h) > r * s
        assert u <= 12 * (y - h)
```

The characteristic polynomial of $M$ is $(z-1)(z-h_b)-rs_b$. Its larger root $\lambda$ is strictly below $x$ by the first two inequalities, and the smaller root has absolute value at most $\lambda$. Since $s_b,r$ are positive, the two roots are distinct and $\lambda>1$. The two edge bounds are therefore $O_{r,b}(\lambda^m)$ in total.

For the uniform estimate, use $v=(1,r/(x-h_b))^{\mathsf T}$. The inequalities give $e_0\le v$ and $Mv\le xv$ entrywise. Thus the within-group term is at most $x^m$. The between-group term is at most $13r\sum_{k=0}^{m-1}x^k$, since $(r,u_b)v\le13r$. Bernoulli's inequality gives $r/(x-1)\le1/(\varphi-1)<2$. The total is at most $27x^m$, as claimed.
