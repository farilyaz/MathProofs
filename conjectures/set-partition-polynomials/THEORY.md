# Mathematical specification and certificate argument

Let `P(n,j;t)` enumerate all set partitions of `[n]` by the number of blocks of size at least `j`. The empty set has its unique empty partition, so `P(0,j;t)=1`. Coefficients are nonnegative integers and the degree is `floor(n/j)`.

## Two coefficient constructions

The block containing label 1 has size `r`. Its other labels can be chosen in `binom(n-1,r-1)` ways, and the remaining labels have any partition. Therefore

```text
P(n,j;t) = sum_{r=1}^n binom(n-1,r-1) t^[r>=j] P(n-r,j;t).
```

For the second construction, divide the author's published derivative/delay recurrence for `Q=tP` by `t`. This uses `d(tP)/dt=P+tP'` and yields:

```text
P(n+1,j;t) = P(n,j;t)+t*dP(n,j;t)/dt
           + sum_{k=1}^{j-2} binom(n,k) P(n-k,j;t)
           + t*binom(n,j-1) P(n-j+1,j;t),
```

omitting negative-index terms. The program implements these through different loops and requires coefficient equality. They are related combinatorial identities, so agreement alone is not proof of correctness; direct enumeration and a third binomial-moment construction supply additional checks.

## Exact consecutive-root certificate

For the earlier polynomial `f=P(n,j)` and later `g=P(n+1,j)`, form the symmetric real matrix `B` whose `(i,k)` entry is the coefficient of `x^i y^k` in

```text
(g(x)f(y)-g(y)f(x))/(x-y).
```

Indices start at zero; its dimension is `max(deg f,deg g)`. Both leading coefficients are positive, and the degrees are either equal or increase by one.

If the degree increases by one, positive definiteness of this Bezout matrix is the classical strict-interlacing criterion: `g` has simple real zeros and `f` has one zero strictly between each adjacent pair. See the author's [Bezout-matrix discussion](https://www.symmetricfunctions.com/realRootedInterlacing.htm).

For equal degrees, put `c=lc(f)/lc(g)>0` and `h=f-cg`. Then `B(g,h)=B(g,f)`. A positive definite matrix has positive bottom-right entry, which here is `lc(g)*[t^(d-1)]h`; hence `deg h=d-1` with positive leading coefficient. The preceding criterion gives simple real zeros of `g`, with `h` strictly interlacing `g`. At a zero `r_i` of `g`, `f(r_i)=h(r_i)`. These alternating signs force one zero of `f` between consecutive zeros of `g`, with its remaining zero to the left of the least zero of `g` (use the positive leading coefficient at negative infinity). Thus `f` alternates left of `g`, exactly as required by the source's oriented convention. This argument also covers degree one; constant/constant pairs are vacuous.

For a symmetric matrix, Sylvester's criterion says positive definiteness is equivalent to positivity of every leading principal determinant. The search computes these with exact integer fraction-free elimination and records them. Consequently, each successful strict certificate establishes BOTH real-rootedness and the required oriented interleaving for that finite pair. It does not depend on approximate roots.

A failed positive-definiteness check is not a disproof: common or repeated roots may permit weak interleaving. The implementation therefore has a separate exact fallback, using squarefree Sturm counts and algebraic root ordering with multiplicities. Unresolved comparisons raise an error rather than being classified as counterexamples.

## Sturm cross-check

For the squarefree part `s` of a polynomial, build the classical chain `s,s',-rem(s,s'),...`. The difference in sign variations at negative and positive infinity counts its distinct real roots. All roots of the original polynomial are real exactly when that difference equals `deg(s)`. Squaring a real factor does not cause a false failure. The search runs this distinct algorithm on the specified sample, separately from the matrix criterion used on every pair.

## Scope and trust

The mathematical criteria above are exact, but their execution is an ordinary software computation using Python and SymPy, not a Lean proof or an independently audited theorem-prover certificate. Stored coefficients and determinants support replay; testing and independent constructions reduce implementation risk without eliminating it. Finite successful pairs give a finite theorem subject to the implementation, and never establish the general infinite conjecture.
