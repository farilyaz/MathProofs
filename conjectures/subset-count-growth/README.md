# Superpolynomial growth of the recursive subset counts A400093

Buyun Shentu's [OEIS A400093](https://oeis.org/A400093) sets $a_i=i$ for
$i=1,2,3$. For $n\ge4$, $a_n$ counts subsets of $\{1,\ldots,n-1\}$ whose
weights $a_i$ sum to $n$. Equal weights at different indices count separately.

**Theorem.** The following bounds hold.

- $a_n>n$ for every $n\ge8$.
- $a_{n+1}\le(21/20)a_n$ for every $n\ge78$.
- With natural logarithms, $\liminf_{n\to\infty}\log(a_n)/(\log n)^2\ge(\log 2)/16$.
  In particular $a_n/n^d\to\infty$ for every fixed $d>0$.

This proves the superpolynomial growth conjecture and the all-index linear
bound asked about in the [entry](https://oeis.org/A400093/internal).
We use Shentu's conditional four-term argument for the linear bound.
The new step is a coefficient inequality that establishes the required
ratio bound by simultaneous induction. A sparse subsequence then supplies
the growth result. The separate strict monotonicity conjecture remains open
here.

## 1. A coefficient inequality

Write $S_j=\sum_{i=1}^j a_i$ and
$p_j(r)=[x^r]\prod_{i=1}^j(1+x^{a_i})$, extending coefficients by zero
outside $[0,S_j]$. Thus $a_n=p_{n-1}(n)$ for $n\ge4$. Define

$$
D_j(r)=21p_j(r)-20p_j(r+1),\qquad
h_j(r)=\min(r,S_j-1-r).
$$

We will maintain, starting at $j=141$,

$$
D_j(r)\ge 230\max(0,h_j(r)-j)\quad(r\ge100),\qquad
D_j(r)\ge-230\quad(r<100). \tag{1}
$$

The [integer verifier](verify_seed.py) computes the entire initial polynomial
by repeatedly adding a shifted copy. It gives $S_{141}=569927$, minimum
$D_{141}(r)=-229$ for $r<100$, and minimum excess over the first bound
of 5 for $100\le r<S_{141}$. At and beyond the degree the first bound
is immediate. It also checks that $a_{78}=1972$, $a_{141}=19941$, and
$p_{141}(i)>20000$ for $142\le i\le20000$. Induction over these indices
therefore gives $a_i=p_{141}(i)$ throughout that range, since no new
weight can contribute there. The verifier checks the first two theorem
bounds through index 20000.

**Propagation lemma.** Suppose (1) holds at $j-1$ with $j\ge142$.
It holds at $j$ if $w=a_j>j$ and $S=S_{j-1}\ge5w$.

Indeed $D_j(r)=D_{j-1}(r)+D_{j-1}(r-w)$. For $r<100$ the second term
vanishes. For $r\ge100$ put $L=(S-1)/2$.

- If $r\le L$, then $h_{j-1}(r)=h_j(r)=r$. The first term alone
  suffices unless the second is negative. In that case $r-w\ge-1$,
  so $r\ge w-1\ge j$. The first term then has at least 230 to spare,
  covering the worst possible loss.
- If $r\ge L+w$, then $r-w\ge100$ and $h_{j-1}(r-w)=h_j(r)$.
  The second term suffices and the first is nonnegative.
- If $L<r<L+w$, both arguments are at least 100 because $S\ge5w$
  and $w\ge143$. The old distances add to $(S-1-r)+(r-w)=S-1-w$.
  Dividing the sum of the two lower bounds by 230 gives at least
  $S-1-w-2(j-1)$. This is at least $(S+w-1)/2-j$ since
  $S-3w-2j+3\ge0$. Both terms are nonnegative and
  $h_j(r)\le(S+w-1)/2$, as required.

## 2. Closing the induction

Put $C=21/20$. Whenever the ratio bound is known through $a_j$ with
$j\ge142$, the eight preceding weights give

$$
S_{j-1}\ge8C^{-8}a_j>5a_j.
$$

Thus the verified first two bounds propagate (1) through $j=20000$.

Now let $n>20000$ and assume both bounds and (1) through $n-1$.
Since $a_{n-1}>n-1$, we have $p_{n-1}(n-1)=p_{n-2}(n-1)=a_{n-1}$.
Applying (1) at $j=r=n-1$ gives $20a_n\le21a_{n-1}$.

For the linear bound, take the last $i$ from 78 through $n-2$ with
$a_i\le n/2$. It exists since $a_{78}=1972$. We have $i+4<n-1$,
since otherwise the known ratio bound would give
$a_{n-1}\le C^4 n/2<3n/4$, contradicting $a_{n-1}\ge n$.
Thus each of $a_{i+1},\ldots,a_{i+4}$ lies strictly between $n/2$ and
$3n/4$. For each corresponding index $t$, put $m=n-a_t$. The
$a_m>m>n/4$ subsets counted at $m$ omit $t$ because $a_t>m$.
Adjoining $t$ produces subsets counted at $n$. The four families are
disjoint because no such subset can contain two weights above $n/2$.
Hence $a_n>n$. The propagation lemma now gives (1) at $n$, completing
the simultaneous induction.

## 3. Reserving a sparse set of indices

First, for $t>0$ and $i\ge8$, the linear bound gives

$$
a_i\le e^{ti}\prod_{k<i}(1+e^{-t a_k})
\le 2^7\exp\left(ti+\sum_{k\ge1}e^{-tk}\right)
\le 2^7\exp(ti+1/t).
$$

Taking $t=i^{-1/2}$ yields $a_i\le128e^{2\sqrt i}$.

We next reserve $O(\log n)$ indices below $n$ whose subset sums cover
every integer from zero through $n$. Start with indices 1 through 141.
Their sums fill $[0,S_{141}]$ in integers, since each successive weight
is at most one plus the preceding total, as checked by the verifier.
Take $v=a_{141}$. Scan indices 142 through $n-1$, reserving an index
whenever its weight exceeds $5v/4$, and resetting $v$ to this new weight.
Stop as soon as the reserved sum reaches $n$.

Before each selection the preceding sequence term is at most $5v/4$,
so the selected weight $w$ satisfies

$$
5v/4<w\le 21v/16<2v.
$$

The reserved sum is initially at least $2v$. If it is at least $2v$
before a selection, it is at least $2w$ afterwards. Also $w$ is at
most the previous sum, so adding it preserves interval coverage by overlap.
If the scan ended without reaching $n$, then $a_{n-1}\le5v/4$ and
$a_{n-1}\ge n$, forcing the reserved sum to be at least $2v\ge8n/5$,
a contradiction. The geometric increase of $v$ before stopping bounds
the number of selections by $O(\log n)$.

Finally take $J=\lfloor(\log n)^2/16\rfloor$. For sufficiently large $n$
the first $J$ weights total at most $128J\sqrt n<n$. Choose any subset
of their unreserved indices. Its sum can be completed to exactly $n$
using only reserved indices. Distinct initial choices remain distinct
after completion, so

$$
a_n\ge2^{J-O(\log n)}.
$$

Taking logarithms proves the stated liminf and the conjecture.

## Reproduction

Run Python 3 from the repository root. No external packages are needed.

~~~sh
python3 -B conjectures/subset-count-growth/verify_seed.py
~~~

The computation is confined to the base cases in sections 1 and 3.
The induction and asymptotic argument are written proofs, open for review.
