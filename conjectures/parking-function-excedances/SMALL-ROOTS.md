# The smallest parking excedance roots

**Theorem.** Let $m=m(n)\le n$ with $m\to\infty$ and $m/n\to\rho\in[0,1]$. For the strict preference-excedance polynomial,
```math
m^{-z}e^{\rho z}\frac{E_{m,n}(z/n)}{m!}\ \longrightarrow\ \frac1{\Gamma(1+z)}
```
locally uniformly on the complex plane. For any fixed $J$, the first $J$ roots in order of increasing modulus are eventually simple and negative, and the $j$th is $-j/n+o(1/n)$ for $1\le j\le J$. In particular this applies to the original $m=n$ polynomials. The result describes their roots near zero, alongside the [nonreal-root results](ASYMPTOTIC.md) at the other end of the scale.

## Product weights and grouped variation

For $t=z/n$, set $d_i=i+(n-i)t$ and $Q_{m,n}(t)=\prod_{i=1}^m d_i$. Away from the zeros of $Q_{m,n}$, the ratio $E_{m,n}/Q_{m,n}$ is the mass of successful parking under independent complex row weights: spot $v$ in row $i$ has weight $1/d_i$ if $v\le i$ and $t/d_i$ otherwise. Each row sums to one. Fix a compact set of $z$ avoiding the negative integers. Uniformly on it for all sufficiently large $n$, $|d_i|\ge c i$ for $1\le i\le n$. This follows directly for large $i$ from $d_i=i+O(1)$ and for bounded $i$ from $d_i\to i+z$.

For a set of spots kept as singletons, group all other spots into one category. To bound a grouped event's absolute mass, replace the category masses in each row by their absolute values, normalize them to obtain independent positive probabilities, and multiply by the product of the absolute row masses. The latter is at least one and at most the exponential of the summed absolute deviations from the grouped row law at $t=0$. Between the complex grouped law and its positive normalized version, comparison with the $t=0$ probabilities costs at most twice those absolute deviations in each row, by the triangle inequality and normalization.

Write $j$ for a prefix length and $k$ for a suffix length, both at most $\epsilon n$ where $\epsilon<1/4$ will be small. The following group estimates are uniform, with constants depending on the compact set.

- For prefix singletons, the summed singleton deviations in row $i$ are $O(1/i)$ if $i\le j$, and $O(j/i^2)$ if $i>j$. Indeed a lower spot has weight difference $|1/d_i-1/i|\le C/i^2$, and a higher spot has weight $|t/d_i|\le C/(ni)$.
- For suffix singletons, the summed deviations in row $i$ are at most $Ck/(ni)$ if $i\le n-k$, when every singleton exceeds the row index. For $i>n-k$ all row deviations on the suffix are at most $Ck/n^2$, by the same two singleton bounds and $i\ge3n/4$. Summed over all rows this gives $Ck\log(en)/n$.
- The deviation of the grouped complement is bounded by the sum of the singleton deviations, since the row mass stays one.

So for a partition that keeps both prefix and suffix singletons, the product of absolute row masses is at most
```math
C(j+1)^C\exp(C k\log(en)/n).
```
If only one end is kept, use zero for the length of the other end. For estimates on all individual spots, the total deviation in row $i$ is at most $C/i$, so the corresponding product is at most $Cn^C$.

A word fails to park exactly when some prefix of length $j$ contains fewer than $j-(n-m)$ preferences, or equivalently the complementary suffix contains more preferences than its length. [Kenyon and Yin, suffix criterion](https://arxiv.org/abs/2103.17180) In bounding any such event using positive grouped probabilities, append independent rows for the missing indices up to $n$. A violated prefix still contains fewer than $j$ preferences after appending at most $n-m$ of them. A violated suffix still contains more than its length. The extra rows are used only for the positive probability bounds.

## The three regions of possible failure

**Short prefixes.** Under the positive grouped law for both ends, the expected count in the prefix from rows $i>j$ is at least
```math
j\sum_{i=j+1}^n\frac1i-C-Ck\log(en)/n.
```
At zero the row probabilities in these rows are $j/i$. The errors follow from the tail of the prefix deviations and the total suffix deviations above. For $j\ge1$ an exponential Markov bound with exponent $-1$, ignoring all earlier rows, therefore bounds the probability of a prefix violation by
```math
C\,e^j\left(\frac{j+1}{n+1}\right)^{c_0 j}\exp(C k\log(en)/n),\qquad c_0=1-e^{-1}.
```
Here $\sum_{i=j+1}^n1/i\ge\log((n+1)/(j+1))$. For $k=0$, after including the absolute row mass bound, the sum over $1\le j\le\epsilon n$ tends to zero. For each fixed $j$ the bound tends to zero, and for sufficiently small $\epsilon$ the terms are dominated by a summable geometric sequence times a polynomial in $j$.

**Short suffixes.** Under the positive grouped law for both ends, the expected count in the suffix is at most the sum of the unnormalized absolute singleton masses there. At zero the suffix count has mean at most $Ck^2/n$, since only the last $k$ rows contribute, each with probability at most $k/(n-k)$ in the suffix. The additional absolute mass is at most $Ck\log(en)/n$. Put $b_k=C(k/n+\log(en)/n)$ with the constant chosen so that the mean is at most $k b_k$. For small $\epsilon$ and large $n$, $b_k<1$. The exponential Markov bound with exponent $\log(1/b_k)$ gives
```math
\mathbb P(\text{suffix count}>k)\le e^{k} b_k^{k+1}.
```
The absolute row mass factor with $j=0$ again leaves a summable geometric bound when $\epsilon$ is small, and each fixed-$k$ bound tends to zero.

**Middle prefixes.** For $\epsilon n<j<(1-\epsilon)n$, use the full absolute product law. The mean prefix count in the enlarged system of $n$ rows at $t=0$ is $j+j\sum_{i=j+1}^n1/i$, exceeding $j$ by $c_\epsilon n$ for large $n$. At the tilted absolute law the expected count changes by at most $C\log n$ from the full row-deviation bound. Hoeffding's inequality then bounds the probability of any such violation by $n e^{-c'_\epsilon n}$. Even after multiplying by $Cn^C$, this contribution tends to zero.

To combine the regions, first take the union of short-prefix violations and the union of short-suffix violations. In each union partition into disjoint events by the first violated length in increasing order. For length $j$ or $k$, the event is measurable in that end's singleton partition, so its absolute complex mass is bounded by the corresponding probability times the absolute row mass. For the intersection of the two unions, partition by the pair of first violated lengths $(j,k)$. This corresponding event depends only on the joint singleton partition, and its positive probability is bounded by the geometric mean of the two single-violation bounds above. Multiplying by the absolute row mass gives a bound by the product of the same summable sequences for the two lengths, with smaller geometric exponents and increased constants. For example the extra factors $\exp(Ck\log(en)/n)$ can be absorbed into $e^{C'k}$, which is dominated by the suffix factor for sufficiently small $\epsilon$. These bounds tend to zero for fixed $(j,k)$, so summing gives $o(1)$. Finally the correction from middle violations outside that union is bounded by the full absolute mass of all middle violations. This decomposition is needed because the product weights are complex. It proves $E_{m,n}(z/n)/Q_{m,n}(z/n)\to1$ uniformly on compact sets avoiding the negative integers.

## The gamma limit

The full product has the identity
```math
\frac{Q_{m,n}(z/n)}{m!}=(1-z/n)^m\prod_{i=1}^m\left(1+\frac{z}{(1-z/n)i}\right).
```
By the Euler product for the reciprocal gamma function, $m^{-w}\prod_{i=1}^m(1+w/i)\to1/\Gamma(1+w)$ locally uniformly for $w\in\mathbb C$. Here $w=z/(1-z/n)=z+O(1/n)$ on compacts and $m^{w-z}\to1$, while $(1-z/n)^m\to e^{-\rho z}$. Thus the normalized $Q_{m,n}$ tends locally uniformly to the asserted limit. [Euler product for the gamma function](https://dlmf.nist.gov/5.8)

The normalized $E_{m,n}$ now has the same limit on compact sets avoiding the negative integers. Both sides of the claimed convergence are entire in $z$, so apply the maximum modulus principle to their difference on any circle centered at zero of noninteger radius. This extends convergence across the omitted points. The simple zeros of $1/\Gamma(1+z)$ are precisely the negative integers. Rouché's theorem gives one zero counted with multiplicity in a small disk about each of the first $J$ such integers, and exactly $J$ zeros inside $|z|<J+1/2$ for all large $n$. Conjugation forces the zero in each small disk to be real, and shrinking the disks gives the asserted asymptotics.
