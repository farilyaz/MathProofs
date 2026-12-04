# High-dimensional counterexample searches

The unrestricted conjecture asks whether the Ehrhart numerator has only real zeros for every skew shape and alphabet. These tests can disprove it using a few coefficients, even when the dimension makes computing the complete numerator expensive. Passing a test gives a necessary condition for real-rootedness. [Conjecture and proved families](README.md)

## Exact coefficients at both ends

Let $d$ be the dimension, $c$ the codegree, $e=d+1-c$, and $E(n)=s_{n\lambda/n\mu}(1^k)$. Let $H(z)$ be the numerator with denominator $(1-z)^{d+1}$. Ehrhart reciprocity gives

$$ z^e H(1/z)=(1-z)^{d+1}\sum_{j\ge0}(-1)^d E(-c-j)z^j. $$

Thus the first few coefficients at either end can be recovered from just a few evaluations of $E$, even if $e$ is very large. To evaluate the counting polynomial at negative integers, use polynomial continuation of the Jacobi–Trudi determinant. In entry $(i,j)$, write $a=\lambda_i-\mu_j$ and $b=j-i$. If $a>0$, the entry agrees for sufficiently large positive $n$ with the polynomial

$$ \frac{(an+b+1)(an+b+2)\cdots(an+b+k-1)}{(k-1)!}. $$

If $a<0$, the matrix entry is eventually zero. If $a=0$, use the constant entry associated with $b$, including zero for $b<0$. These choices give the right determinant on infinitely many nonnegative integers, so the determinant is identically $E(n)$. The codegree can be computed by a binary search from $1$ through $d+1$ using the earliest allowed integer value at each free Gelfand–Tsetlin coordinate. The greedy test is feasible precisely when every earliest value fits below its strict upper bound. [Path formula for codegree](WIDE_RUNS.md#exact-codegree-and-the-stabilization-width)

Suppose a polynomial of degree $e$ with coefficients $a_i$ and $a_0>0$ has only negative real roots. Write it as $a_0\prod_{i=1}^e(1+z\beta_i)$, where $\beta_i>0$. Newton identities recover the moments $p_j=\sum_i\beta_i^j$ from the first coefficients, with $p_0=e$. The ordinary and shifted Hankel matrices with entries $p_{i+j}$ and $p_{i+j+1}$ are positive semidefinite because their quadratic forms are sums of squares with nonnegative weights. The integer implementation instead uses $a_0^j p_j$, the moments of $a_0\beta_i$. A negative principal minor is a finite exact obstruction. Applying the test to the reversed polynomial checks the opposite end of the root distribution.

The [tail search](tail_search.py) agreed with the ordinary numerator and path-codegree implementations in 2,292 cross-checks. The seeded search passed 2,991 shapes using the first seven coefficients at each end, with maximum dimension 910 and alphabets from five through 32. A separate sample of 250 shapes in dimensions 76 through 160 passed complete certified root counts.

## The large-alphabet limit

Fix a skew shape with $S\ge2$ cells, and let the alphabet size $k$ tend to infinity. For each fixed $n$, the coefficient of $k^{nS}$ in $E_k(n)$ is

$$ A_n=\det\left[\frac{1}{(n(\lambda_i-\mu_j)+j-i)!}\right]_{i,j}, $$

where a negative factorial argument gives zero. In the Jacobi–Trudi determinant, every nonzero product uses indices summing to $nS$. Each factor with index $m$ has leading coefficient $1/m!$ as a polynomial in $k$. Equivalently, $A_n$ is the number of standard tableaux of the stretched shape divided by $(nS)!$, by isolating the semistandard tableaux with distinct entries.

The dimension is $O(k)$ at fixed row count. In the expression for $[z^j]H_k(z)$, the contribution from $E_k(j-i)$ has order at most $k^{i+(j-i)S}$, so every $i>0$ disappears after division by $k^{jS}$. Consequently

$$ [z^j]H_k(z/k^S)\longrightarrow A_j. $$

This induces necessary conditions on the entire series $G(z)=\sum_{n\ge0}A_nz^n$. For example, a negative shifted moment minor from the $A_j$ gives counterexamples at every sufficiently large finite alphabet, by continuity of Newton identities and the determinant. The ordinary moment $p_0$ depends on the degree and is omitted in this limit. Alternatively, if a sequence of arbitrarily large alphabets has real-rooted numerators, those scaled polynomials converge uniformly on compact sets. Indeed, the coefficients of each are bounded above by $b_1^j/j!$, where $b_1$ is its bounded scaled linear coefficient. Thus a verified nonreal zero of $G$ would also disprove the original conjecture for all sufficiently large alphabets.

The [alphabet-limit search](alphabet_limit.py) uses exact factorial determinants and shifted moment matrices. It found no obstruction in 1,626 connected shapes through outer size 14 using the first eight coefficients, or in 600 seeded irregular shapes. The complex-zero search uses the independent bound $A_n\le\prod_i (n(\lambda_i-\mu_i))!^{-1}$, obtained by dropping column comparisons on a random ordering of the cells. It gives a geometric bound on the series tail on each fixed disk after a sufficiently large truncation.

### Direct complex-zero search

The [Rouché replay](alphabet_limit_zeros.py) isolates the roots of the exact truncation $P_m(z)=\sum_{n=0}^{m}A_nz^n$. For each upper-half-plane root it tries disks centered at the midpoint of its enclosure. A disk must lie wholly above the real axis and contain just the chosen enclosure. The reverse triangle inequality bounds the distance from its boundary to each root enclosure, and multiplying those lower bounds gives a lower bound for $|P_m|$ on the whole boundary.

For row lengths $\ell_i$ and $|z|\le R$, the first omitted row-bound term is $R^{m+1}/\prod_i((m+1)\ell_i)!$. The ratio of successive row-bound terms is at most $R/\prod_i\prod_{j=1}^{\ell_i}((m+1)\ell_i+j)$ throughout the tail. When that ratio is below one, the corresponding geometric series bounds $|G-P_m|$. The replay uses rigorous Arb intervals for both bounds. If the lower bound exceeds the upper bound, Rouché's theorem certifies a nonreal zero of $G$ and hence falsifies the real-rootedness claim at every sufficiently large finite alphabet for that shape.

The replay tested truncation degrees 12, 20, 36, and 60 for all 1,626 connected skew shapes in the earlier search through outer size 14. Across 23,368 upper-half-plane truncation roots, none gave a certified nonreal zero of the infinite series. This leaves open the possibility of zeros outside the tested disks or where the remainder bound is inconclusive.

#### Sharper remainder bounds

Partition the cells into disjoint rectangles, each with height $h$ and width $w$ before stretching. A uniform random ordering restricts independently to the blocks, and any standard skew tableau must respect the row and column comparisons inside each block. The hook-length formula therefore bounds $A_n$ by
$$ B_n=\prod_{(h,w)}\prod_{i=0}^{h-1}\frac{i!}{(nw+i)!}. $$
For any fixed testing radius $R$, the ratio of terms $B_nR^n$ is
$$ \frac{R}{\prod_{(h,w)}\prod_{i=0}^{h-1}\prod_{j=1}^{w}(nw+i+j)}. $$
It decreases in $n$, so its first value in the omitted tail gives a geometric bound whenever that value is below one.

The replay includes 12 exact terms beyond each truncation before applying the geometric bound. It takes the smallest certified bound from three partitions: single rows, groups of equal consecutive row spans, and column runs. The three rectangle bounds dominated the exact coefficients at stretches one through three in 14,634 comparisons. For shape $(3,3,2)/(1)$ at truncation degree 12 and radius 12, the combined bound was about 8.91 times smaller than the original row bound. The full replay with the sharper bound finished with the same 23,368 candidates and no certified nonreal zero.

#### Ruling out truncation artifacts

A disk centered on a root of $P_m$ can also be checked against a longer truncation. The replay isolates the roots of $P_{84}$ and counts how many enclosures lie entirely inside the disk. Each enclosure must lie strictly inside or strictly outside. The same product of boundary-distance lower bounds then applies to $P_{84}$, and the tail after degree 84 is bounded using twelve additional exact terms and the rectangle estimate. Rouché's theorem transfers the disk root count to $G$ whenever the boundary bound dominates this tail. In particular, it can certify a zero-free disk around an apparent root of the shorter truncation.

Every one of the 23,368 candidate centers in the 1,626-shape replay had a certified zero-free disk of positive radius. The replay certifies these disks only. It leaves the rest of the complex plane untested. A separate check certified an artifact disk for the quadratic Taylor polynomial of the exponential and found a genuinely nonreal root of a quartic using the same refined count.

## Shifted Jensen polynomials

Write $\gamma_j=j!A_j$. A second exact obstruction is a nonreal root of any shifted Jensen polynomial

$$ J_{m,s}(z)=\sum_{j=0}^m \binom{m}{j}\gamma_{s+j}z^j. $$

To see the necessity, let $F$ be a finite scaled numerator with only negative real roots. Its nonzero derivative $F^{(s)}(t)$ factors as a positive constant times products of $(1+\beta t)$ with $\beta>0$. Acting on $x^m$ by $F^{(s)}(D)$ gives a real-rooted polynomial because each operator $1+\beta D$ preserves real-rootedness by interlacing with the derivative. Reversing the resulting polynomial gives $J_{m,s}$ for the coefficients of $F$. Coefficientwise convergence gives the stated limiting necessity. A nonreal root in the limit therefore rules out real-rooted numerators for all sufficiently large alphabets, just as a negative moment minor does.

Exact Sturm counts verified the largest available Jensen degree for every shift with degree at least two, using coefficients $A_0$ through $A_9$ for each of the 1,626 shapes through outer size 14. Every polynomial tested had all roots real.

A deeper replay computed $A_0$ through $A_{16}$ for the same 1,626 shapes. It found no obstruction in the moment matrices or in the 24,390 shifted Jensen polynomials, including degree 16. The replay uses exact FLINT determinants and certified root isolation. For symmetric moment matrices with positive leading principal minors, Sylvester's criterion lets the scanner skip the remaining minors. If a leading minor is zero, it still checks all principal minors. The original and accelerated tests agreed on whether an obstruction existed in 2,010 comparisons with generated coefficient sequences, including powers of $1+z$.

The [finite-alphabet replay](tail_jensen_search.py) applies the same necessary condition to both ends of $H$ and to its reversal. It uses 11 coefficients at each end and tests degree $10-s$ for shifts $s=0,\ldots,8$. Across 300 seeded shapes with 6 to 16 rows and alphabets of 24 to 90 letters, all 5,400 Jensen polynomials had certified real roots. The largest underlying numerator degree was 1,293. No complete root counts were required.

## Neighborhood of the interlacing counterexample

For two successive height-two runs sharing one row, the [focused search](nine_letter_neighborhood.py) certified all 273 complete numerators with alphabet sizes 8 through 20 and unordered width pairs from 1 through 6. Rotation exchanges the widths. This includes the nine-letter interlacing failure. Each individual numerator in this range has only real roots.

The three-run replay starts with heights two and two, sharing one row as above, and takes the two original widths from $(1,1),(2,1),(1,2)$. It appends every distinct third run that shares a row with its neighbor and avoids a forced product cut. Rotation accounts for extensions at the other end. For each geometry over $8,9,10,12,16,20$ letters, the appended width independently ranges over all positive integers.

All 360 such families passed. The verifier computes the stabilization width for the codegree, uses the leading width polynomial to propose rational separators, and checks the signs of all forward differences at those separators to certify the unbounded tail. It certified all 10,422 individual widths in the finite prefixes by sign changes or exact root counts. The largest threshold used was 64. Ten additional cases matched the plain Python numerator and exact Sturm counts. [Width certificate argument](WIDE_RUNS.md#certifying-all-widths-by-forward-differences)

## Five rows over four letters

After the four-row proof, the [five-row search](five_row_search.py) enumerated all 169 connected, nonstraight five-row geometries up to rotation that have no forced product cut. In each geometry it tested every assignment of widths from $\{1,2\}$ and, separately, every assignment from $\{1,17\}$. Omitting the duplicated all-one assignment gave 39,687 certified full root counts. Every tested numerator had only real roots. The follow-up search below handles mixed assignments.

For each of those 169 geometries, the [single-run replay](five_row_rays.py) also fixes every width at one except for one selected run. All 1,084 choices of geometry and selected run passed the exact certificate for **every positive integer width** of that run. The verifier isolates the roots of the limiting numerator, certifies alternating signs for all widths above a computed threshold using forward differences, and checks each smaller width by Sturm. Thus a four-letter counterexample in one of these five-row geometries requires at least two runs of width greater than one. [Certificate argument](WIDE_RUNS.md#certifying-all-widths-by-forward-differences)

The [two-width replay](five_row_pairs.py) extends this result to every pair of runs. It certified all 3,052 choices of geometry and run pair with both selected widths independently ranging from two to infinity and every other width equal to one. Each pair is partitioned by a finite cutoff. A width below that cutoff is fixed, and a width at its cutoff ranges independently to infinity. Numerical roots supply candidate separating points, which the verifier checks using exact rational signs and mixed forward differences. Fixed corners use Sturm counts. Together with the single-run result, this requires a five-row four-letter counterexample to have at least three runs wider than one.

Allowing three independently chosen runs to widen, the same verifier certified every one of the 4,951 choices of geometry and triple. All selected widths range from two to infinity, with all other widths fixed at one. Combining the zero-, one-, two-, and three-run cases shows that a five-row four-letter counterexample requires at least four runs wider than one.

The four-width replay certified all 5,103 choices of geometry and four selected runs, with each selected width independently ranging over all integers at least two. All other runs have width one. Combined with the smaller cases, any five-row counterexample over four letters must have at least five runs of width greater than one.

The mixed-width search then checked every remaining assignment from $\{1,2,17\}$ that uses both 2 and 17 and has at least five nonunit widths. Across 161 eligible geometries this gave 280,606 additional full numerators, all certified real-rooted. For a geometry with $m$ runs, the expected count is $\sum_{j=5}^m \binom{m}{j}(2^j-2)$, which independently reproduces the total. Together the scans and certificates cover every five-row four-letter shape whose run widths belong to this three-element set.

The [diagonal-width verifier](diagonal_widths.py) allows any subset of runs to have the same arbitrary positive width $W$, with all remaining widths one. For subsets of size at least five, all 5,569 families passed. Subsets of smaller size are covered above. Thus a five-row four-letter counterexample needs at least five nonunit runs, and at least two of their widths must differ.

For the diagonal certificate, each numerator coefficient is polynomial in $W$ of degree at most the polytope dimension $d$, by the total-degree bound in the [column-transfer expansion](WIDE_RUNS.md#all-runs-wide-at-arbitrary-relative-rates). Paths whose gaps are independent of $W$ give the eventual codegree. Once the numerator reaches the corresponding degree, it keeps that degree because all path gaps are nondecreasing. At each candidate rational separator the verifier uses $d+1$ consecutive widths to compute all forward differences of the signed evaluation. A positive starting value and nonnegative differences certify the sign at every later integer width. Sturm counts handle the finite prefix.

## Six and seven rows over four letters

The [frontier search](four_letter_frontier.py) enumerates the connected run geometries up to rotation, discarding straight shapes and forced product cuts. For each geometry it tests 15 periodic width assignments, including the all-one assignment and patterns with narrow runs between widths as large as 47. For each row count it then takes the weakest initial normalized Newton ratio in each geometry, selects the 16 weakest geometries, and perturbs one run or an adjacent pair at a time. Common integer dilations are omitted.

| Rows | Geometries | Initial cases | Additional perturbations | Maximum numerator degree |
| --- | ---: | ---: | ---: | ---: |
| 6 | 585 | 8,775 | 2,199 | 18 |
| 7 | 2,188 | 32,820 | 2,440 | 21 |

All 46,234 numerators had as many certified sign changes as their degree. The smallest normalized Newton ratios were approximately $1.47281292$ and $1.40061853$, respectively. In both row counts the minimum occurred for the all-one strip with single-cell end columns and height-two interior columns shifting up by one row each. The width perturbations did not lower either minimum. Sixteen separate checks agreed with the plain Python determinant and Sturm count.

### Longer strips with height-one ends

The [capped-strip replay](four_letter_capped_strips.py) extends the weakest geometry from the six- and seven-row search. Each interior run has height two and shifts up one row from its neighbor. The ends have height one. With $N$ paired columns and $M$ single columns, an end together with its adjacent paired run is a straight shape up to rotation. Its count over four letters is
$$
P(N,M)=\frac{(M+1)(N+1)(N+2)(N+M+2)(N+M+3)}{12}.
$$
The first end gives the starting state $(P(N,M)-P(N-1,M),P(N-1,M))$. Pinning the last paired column to $(3,4)$ permits deleting it, which gives the second entry. For the opposite end, rotation and complement turn a pinned last maximum into a pinned first minimum. The final end therefore acts by the row vector $(P(N,M),P(N,M)-P(N-1,M))$. The usual two-state height-two transfer applies between these ends.

For $r$ rows there are $r-1$ height-two runs and two height-one runs. At the left end the two state degrees in the stretch are four and five. Each of the $r-3$ middle transfers adds three to both degrees. The right-end weights have degrees five and four, so the count has degree $3r$. The new formula agreed with both Jacobi–Trudi and the generic column transfer in 4,212 small comparisons. Each longer case also matched the generic column transfer at three stretches.

All 22 full numerators were certified real-rooted. The replay used four width patterns at 8, 16, 32, 64, and 128 rows, followed by the all-one pattern at 256 and 512 rows. The weakest normalized Newton ratio was 1.00521374 at 512 rows, where all 1,535 roots were real. The all-one pattern had the smallest tested ratio at each row count.

#### Interior insertions and limits of the two-state transfer

Between consecutive height-two spans $(p,p+2)$ and $(p-1,p+1)$, insert either the height-one span $(p,p+1)$ or the height-three span $(p-1,p+2)$. The height-one insertion creates two gap-two interfaces, and the height-three insertion creates two gap-one interfaces.

Even at gap one, the height-two and height-three matrices from the individual proofs cannot be composed using only the maximum/nonmaximum state. At a height-two to height-three boundary the forbidden pairs are $(14,123)$, $(24,123)$, $(34,123)$, and $(34,124)$, where each string lists a column from top to bottom. This follows from the minimum-prefix and maximum-suffix criterion $s+m\ge4$. In particular, the left columns $14$ and $12$ both belong to the nonmaximum state but give different permissions for the right column $123$. For shape $(2,2,2)/(1)$, Jacobi–Trudi and the generic column count both give 20 at stretch one. A transfer forbidding only the maximum-to-minimum pair would give 23.

The [insertion replay](four_letter_capped_strips.py) uses the full profile transfer. It tests a single insertion at width one or eleven, two alternating three-insertion clusters, and a pattern of spaced alternating insertions. Over 16, 32, 64, and 128 rows, all 28 numerators had complete sign certificates, up to degree 383. The weakest Newton ratio at each length came from the single unit-width height-one insertion and was slightly larger than for the unmodified all-one strip.

#### Exact three-state transfer for mixed heights two and three

At a gap-one interface over $k$ letters, let the two nonsaturated heights be $h_L$ and $h_R$. The compatibility matrix in maximum-suffix and minimum-prefix lengths has entry $C_{s,p}=\mathbf 1_{s+p\le k-1}$. Its rank is
$$
1+\max(0,h_L+h_R-k+1).
$$
The first row is all ones. Each subsequent distinct row drops its rightmost one. Differences of successive distinct rows provide different coordinate vectors, each with zero first coordinate, while the all-ones row has first coordinate one. This proves independence of the distinct rows. The formula also matched 506 computed ranks over alphabets through twelve.

Over four letters, the mixed height-two/three interface has rank three. Thus a linear transfer through two states cannot represent every pair of endpoint profiles. Three states suffice for strips with no cuts, heights two and three, and gap one at each interface. For height two retain the lengths $0,1,2$. For height three combine lengths $0,1$ and keep $2,3$ separately. Two three-height runs cannot be distinct with gap one. At a mixed boundary the compatibility matrix in these groups is
$$
\begin{pmatrix}1&1&1\\1&1&0\\1&0&0\end{pmatrix}.
$$
At a height-two to height-two boundary only the last entry is zero. The transfer sums exact chain counts within each run in these groups, using binomial weights for jump locations.

The [three-state replay](four_letter_mixed_heights.py) matched the determinant, generic column transfer, and uncompressed endpoint transfer in 2,144 stretch counts. It then certified all 24 numerators with height patterns $(2,3)$ and $(2,2,3)$, 12 through 128 runs, and three width patterns. The maximum degree was 258, and the lowest normalized Newton ratio was approximately $1.03101457$. There were no nonreal roots in this scan.

## Staggered runs with periodic widths

The [staggered search](staggered_search.py) tests runs of equal height 2, 3, or 4 whose top and bottom rows move by the same step at each transition. It uses 5, 7, or 9 runs and alphabets of 5, 7, or 9 letters. Steps are positive, smaller than the height, and have step plus height smaller than the alphabet size, ensuring overlap without a forced product cut. The widths repeat a three-entry pattern from $\{1,2,7,31\}$ containing both a 1 and an entry of at least 7. Identifying reversed width lists leaves 663 cases. All complete numerators were certified real-rooted, through degree 158.

## Long strips of complementary heights

The [long-strip search](long_strip_search.py) evaluated the polynomial two-state recurrence at positive and negative stretches, locating the codegree by reciprocity. It applied exact moment tests to the first and last five numerator coefficients in 90 strips with 16, 47, or 128 runs. The strips alternate complementary column heights over alphabets of six through ten letters, with five periodic width patterns. Both tails passed in every case, including a numerator of degree 3,065. Six shorter cases agreed at both ends and in degree with complete Jacobi–Trudi numerators. The tail tests leave the middle coefficients and the full real-root counts undetermined. [Transfer and degree formula](README.md#thin-strips-of-complementary-heights)

A follow-up computed the complete numerators for all 30 strips with 16 runs in this experiment. Exact polynomial multiplication recovers the numerator from the transfer counts, and certified root isolation found only real roots in every case, through degree 378. The complete numerators for six shorter strips agreed with the independent Jacobi–Trudi calculation. Each 16-run numerator also agreed with the separate coefficient-tail calculation at both ends.

The middle-coefficient scan computes complete numerators for the 47- and 128-run strips and tests every interior Newton inequality and consecutive $3\times3$ Toeplitz minor. If all roots are real, the nonnegative coefficients and positive constant term force every root to be negative. The coefficient sequence is then a convolution of positive two-term sequences. Its Toeplitz matrix is a product of nonnegative bidiagonal Toeplitz matrices, and Cauchy–Binet gives nonnegative minors. A violation of either test would certify a nonreal root after independently replaying the numerator. All 60 numerators passed both tests, through degree 3,065.

The full-count replay then certified all 30 strips with 47 runs and all 30 with 128 runs. Each complete numerator had as many certified sign changes as its degree. The maximum degrees were 1,121 and 3,065, respectively. Together with the earlier 16-run root isolation, this certifies all 90 strips in the original two-ended experiment.

## Three rows beyond the proved alphabet range

The [three-row search](three_row_large_alphabets.py) checks the twelve connected, nonstraight geometries up to rotation over alphabets of 8, 11, 16, and 24 letters. Every run width takes values in $\{1,2,13\}$. A geometry fixed by rotation needs only one of each pair of reversed width lists. The 672 shapes per alphabet gave 2,688 complete root counts, all real-rooted through degree 69. The computation leaves unrestricted widths outside the four-through-seven-letter proof undecided.

## Four rows over five and six letters

The same [search](three_row_large_alphabets.py) checked all 90 connected nonstraight four-row geometries up to rotation over five letters and again over six letters. Each run width ranged over $\{1,2,13\}$. All 46,992 complete numerators were certified real-rooted, through degree 20. An independent orbit count gave 23,496 assignments per alphabet after identifying reversed width lists for rotation-symmetric geometries. The [single-run verifier](five_row_rays.py) also certified all 408 choices of geometry and widened run per alphabet. It keeps every other width equal to one and allows the selected width to be any positive integer. The verifier uses alternating exact signs and forward differences for the infinite range and Sturm counts below its cutoff. The [two-run verifier](five_row_pairs.py) then certified all 778 choices of geometry and run pair per alphabet, with both chosen widths independently ranging over every integer at least two and the other widths fixed at one. Candidate separators come from numerical roots. When rounding would move a separator out of its root gap, the program keeps the exact rational representation of the floating-point midpoint and verifies its signs with integer arithmetic. The previous five-row two-run replay still certified all 3,052 families. The three-run replay certified all 813 choices of geometry and three selected runs per alphabet. Each selected width ranges independently over all integers at least two, with the remaining widths equal to one. The four-run replay certified all 507 choices of geometry and four runs with independently varying widths for each of the two alphabets. Each selected width ranges over all integers at least two, with all other widths equal to one. Thus a four-row counterexample over five or six letters needs at least five runs wider than one. The six-letter replay used four local Python worker processes and exact arithmetic.

The follow-up finite search used widths $\{1,3,8\}$ and required at least five nonunit runs over five letters or at least four over six letters. These thresholds skip the previously certified families. The search certified all 7,240 remaining five-letter numerators and all 14,138 remaining six-letter numerators in this width set, through degree 20. Combined with the unbounded-width certificates, this covers every four-row shape over five or six letters whose widths belong to $\{1,3,8\}$.

The [linear-width replay](diagonal_widths.py) also tested families whose wide runs alternate between $W$ and $2W$, in both phases, with the other runs fixed at one. It checked every choice of at least five selected runs over five letters and at least four over six letters. The exact signs and Sturm counts certified all positive integer $W$ in 472 five-letter families and 1,486 six-letter families.

## Interior coefficient windows

For $H(z)=\sum_{j=0}^d a_jz^j$, take $s$ derivatives, reverse the resulting polynomial, take $d-s-m$ derivatives, then reverse again. Up to a positive scalar the result is
$$
\sum_{j=0}^{m} \binom{s+j}{s}\binom{d-s-j}{d-s-m}a_{s+j}z^j.
$$
Differentiation and reversal preserve real-rootedness. Thus a certified nonreal root of this degree-$m$ window certifies a nonreal root of $H$. The two derivatives give the binomial weights above after dividing by $s!(d-s-m)!$.

The [window search](coefficient_window_search.py) checked every degree-six window of 24 complementary strips with 24 or 32 runs and two periodic width patterns. It certified all 9,952 windows, with underlying numerator degrees up to 761. The complete polynomials matched the independently calculated coefficient tails. The window conditions alone leave their full root counts undetermined.

The finite-alphabet follow-up took every thirteenth shape from the seeded 300-shape Jensen search, starting with the first. It used exact Jacobi–Trudi determinants and polynomial multiplication to compute all 24 numerators, then checked both ends against the separate reciprocity calculation. Certified root isolation passed all 13,845 degree-six windows, through underlying numerator degree 1,226.

Both batches were replayed at window degree twelve. All 9,808 strip windows and all 13,701 irregular-shape windows were certified real-rooted. A degree-six window is a further derivative-and-reversal reduction of a degree-twelve window containing it, up to a positive scalar, so the larger windows test more coefficients together.

## Generalized Laguerre inequalities

If a real polynomial $H$ has only real roots $r_i$ and leading coefficient $a$, then $|H(x+iy)|^2=a^2\prod_i((x-r_i)^2+y^2)$ has nonnegative coefficients in $y^2$ for every real $x$. Writing $b_j=H^{(j)}(x)/j!$, the coefficients of $y^2$ and $y^4$ are $b_1^2-2b_0b_2$ and $b_2^2-2b_1b_3+2b_0b_4$. The [search](laguerre_search.py) checks both signs exactly at $x=-m10^k$, where $m$ is 1, 2, or 5 and $-10\le k\le10$. At a rational point with positive denominator $q$, the scaled derivative evaluations give a common positive power of $q$ in each expression.

All 6,048 inequalities passed across the 24 complementary strips and 24 irregular shapes also used for the window tests, through numerator degree 1,226. The finite rational grid gives necessary conditions.

## Complete root counts for all 48 screening cases

A follow-up isolated every root of the numerators of degree at most 350 from the two window and Laguerre batches. All ten eligible complementary strips (degrees through 348) and all five eligible irregular shapes (degrees through 315) had only real roots. A disjoint follow-up covered degrees 351 through 500. All eight eligible complementary strips (degrees through 475) and all seven eligible irregular shapes (degrees through 497) again had only real roots. Together the two replays certified complete counts for 30 numerators in the screening batches. A third replay covered degrees 501 through 650. All four eligible complementary strips (degrees 569 and 602) and all three eligible irregular shapes (degrees 521, 568, and 588) had only real roots. These replays certify 37 of the 48 numerators in the two screening batches. A fourth replay covered degrees 651 through 800. Both eligible strips had degree 761, and the four eligible irregular shapes had degrees 711, 734, 787, and 799. All six numerators had only real roots. Through degree 800, complete root isolation covered 43 of the 48 screening cases. The final replay certified the five remaining irregular numerators, of degrees 910, 920, 952, 1,164, and 1,226. This completes the root counts for all 48 screening cases.

For the final replay, adjacent coefficient ratios guide the choice of dyadic points on the negative axis. Arb evaluates the polynomial at each point with rigorous interval arithmetic. An interval strictly above or below zero certifies its sign, and ambiguous intervals are skipped. A sign change between consecutive retained points gives a root in that open interval. The signs at zero and towards negative infinity can supply the two outer intervals. Each of the five numerators had as many sign changes as its degree, certifying that every root is real and simple. The verifier falls back to certified root isolation when the signs alone give a smaller count.

## Complete root counts for all 300 seeded irregular shapes

The verifier applied the alternating-sign test to three fresh samples from the 300 seeded finite-alphabet shapes. Using zero-based indices, the samples start at 1, 2, and 3 and each advances by 13. All 69 numerators had as many certified sign changes as their degree, with degrees up to 1,164. These samples and the original offset-zero sample contain 93 distinct shapes, all with certified complete real-root counts. Offsets 4 through 12 supplied the remaining 207 shapes, in nine batches of 23. Every numerator had as many certified sign changes as its degree. An independent enumeration confirmed 300 distinct shapes and maximum numerator degree 1,293. The complete counts therefore cover the entire seeded sample.

## Interfaces one row away from a product cut

Let $b$ be the bottom mark of the left column and $t$ the top mark of the right column, with $b-t=k-1$ for alphabet size $k$. At a shared row $i$, the maximum left entry is $k-b+i$, exactly one above the minimum right entry $i-t$. The comparison fails precisely when both extrema are attained in the same row. In an increasing column, entries attaining their upper bounds occupy a suffix, and entries attaining their lower bounds occupy a prefix. If those lengths are $s$ on the left and $m$ on the right, the two extremal segments intersect precisely when $b-s+1\le t+m$, or $s+m\ge k$. Thus only the two extremal lengths determine each interface.

The [search](near_cut_search.py) tested 96 shapes with varying column heights, 6 or 10 runs, and alphabet sizes 6, 8, 10, or 12. Every adjacent pair was one row away from a forced product cut. All numerators had as many certified sign changes as their degree, up to degree 261. Independent column counts checked the first positive stretch of one shape per alphabet.

The [compressed transfer](near_cut_transfer.py) records the initial minimum-prefix length and final maximum-suffix length of each run. To compute a run of length $N$, it tabulates strict chains of column fillings grouped by those lengths and weights each chain with $j$ strict jumps by $\binom{N-1}{j}$. Consecutive run matrices compose by summing over compatible lengths $s+m<k$. The strict chains are computed once per height and alphabet, independently of the widths and stretch.

This transfer passed 80 direct comparisons on short strips. The [long replay](near_cut_search.py) certified all 24 numerators from 24- and 48-run shapes over alphabets of six, eight, and ten letters, through degree 861. For each shape, independent Jacobi–Trudi counts matched the transfer at stretches $1$, $2$, and $d+1$, where $d$ is its polytope dimension.

## Interfaces two rows away from a product cut

More generally, write $g=k-(b-t)$ for the gap from the forced-product condition. At a shared row, let the left slack be its maximum minus its entry, and the right slack be its entry minus its minimum. The comparison fails when the two slacks sum to less than $g$. Left slacks are weakly decreasing down their column, and right slacks are weakly increasing. For every threshold $e$ from zero to $g-1$, let $s_e$ count the suffix whose left slack is at most $e$, and let $m_{g-1-e}$ count the prefix whose right slack is at most $g-1-e$. The interface is compatible exactly when $s_e+m_{g-1-e}\le b-t$ for every $e$.

The compressed transfer now groups columns by these profiles. It uses the same strict-chain counts and weights as before and composes successive matrices by the profile criterion. The generalized implementation matched 160 direct column counts over gaps one and two. Over alphabets of eight and ten letters, all 16 tested 24- and 48-run numerators had certified full real-root counts. The eight twelve-letter cases also had complete real-root certificates, through degree 1,123. Each numerator matched independent Jacobi–Trudi counts at stretches $1$, $2$, and $d+1$.

The twelve-letter replay uses FLINT integer matrices for the transfer. It forms each run matrix by multiplying its binomial-weight row by the precomputed chain-count matrix. The resulting entries use the same exact sums as the plain Python transfer. The FLINT path agreed with all 160 short direct column counts and with the plain transfer at four stretches of a 48-run twelve-letter shape.

## Mixed interface gaps

A single strip can use different gaps $g$ at different interfaces. The transfer stores separate prefix and suffix depths for each run. Each depth equals the gap at the corresponding interface, and a free endpoint uses an empty profile. A transition only compares profiles at its own gap, so a single deep interface does not enlarge the state spaces elsewhere. Both integer backends agreed with 216 direct tableau counts on three-run test shapes with gaps from one through three.

The [mixed-gap replay](near_cut_search.py) tested 16 strips with 12 or 18 runs over eight and ten letters. The interface gaps repeat either $(1,3,2)$ or $(3,3,1,2)$, and each gap pattern was paired with two uneven width patterns. All numerators had as many certified sign changes as their degree, through degree 321. For each shape the transfer matched Jacobi–Trudi counts at stretches $1$, $2$, and $d+1$.

A further replay tested 16 strips with 12 or 24 runs and one strongly coupled central interface. The central gap ranged from three to five, and every other gap was one. All 16 numerators had full real-root certificates over ten and twelve letters, through degree 779. Both backends agreed with 384 direct column counts for short shapes using gaps from one through four.

Reversing and complementing every column in a strict chain, then reversing the chain order, exchanges the initial prefix and final suffix profiles. The transfer uses this identity to construct a kernel with the smaller profile depth on the initial side and transpose it when needed. The optimization agreed with direct column counts in 48 checks and with Jacobi–Trudi at stretches 2 and 300 for two twelve-letter strips.

The clustered-gap replay placed three consecutive deeper interfaces at the center of each strip. Over eight letters the central gaps were $(3,3,3)$ or $(3,2,3)$, and over ten letters they were $(4,4,4)$ or $(4,3,4)$. All other gaps were one. For 8- and 12-run shapes with the two uneven width patterns above, all 16 numerators had full real-root certificates, through degree 219. Each shape matched the independent determinant at stretches $1$, $2$, and $d+1$.

## Palindromic numerators and their dilations

For a palindromic numerator $H(t)$ of degree $e$, write $H(t)=(1+t)^e\Gamma(t/(1+t)^2)$. The coefficients of $\Gamma$ are obtained by triangular subtraction from the first $\lfloor e/2\rfloor+1$ coefficients of $H$. If $H$ has only real roots, its nonnegative coefficients and positive constant term imply that all roots are negative. Every reciprocal pair contributes a factor
$$
(1+\alpha t)(1+\alpha^{-1}t)=(1+t)^2+(\alpha+\alpha^{-1}-2)t
\qquad(\alpha>0).
$$
The remaining roots are at $-1$. Conversely, each factor $1+bz$ of $\Gamma(z)$ with $b>0$ lifts to $(1+t)^2+bt$, with two negative roots. Thus $H$ is real-rooted exactly when $\Gamma$ has only negative real roots, allowing a constant $\Gamma$. This reduces the root-count degree by at least half. [Gal's gamma transform](https://arxiv.org/abs/math/0501046)

If the Ehrhart codegree is $c$, the reciprocity formula above implies that palindromicity is equivalent to $E^\circ(n)=E(n-c)$ for all $n\ge c$, with $E^\circ$ zero at positive integers below $c$. For a positive divisor $q$ of $c$, the stretched shape has interior count $E^\circ(qn)=E(q(n-c/q))$ for $n\ge c/q$. Its codegree is $c/q$, and its numerator is again palindromic.

The [search](palindromic_search.py) uses reciprocity to compare opposite ends before computing the full numerator. The screening range uses connected skew shapes through outer size 18, alphabets 4 through 24, and numerator degree at least four. It skips product cuts, saturated shapes, and rotated duplicates. Full coefficient symmetry is checked before each gamma root count. The replay also counts the roots for the palindromic dilations. Ten independent direct Sturm counts on the original numerators agreed with the gamma test and its full coefficient reconstruction.

Of 171,253 screened pairs, 787 were monic and 285 matched the first two coefficients at both ends. All 285 also matched the first three and were fully palindromic. The search added 517 new dilations as it ran, some of which later reappeared in the initial scan. All 789 distinct verified pairs were real-rooted, through numerator degree 107. The agreement of the first two coefficients did not have a false positive in this range.

### Asymmetric monic numerators

The same screening run found 502 monic numerators with unequal ends. These have exactly one interior lattice point at the first stretch admitting an interior point. The replay counted every root of those numerators and, as cross-checks, of their dilations by two and three. All 1,472 distinct pairs had complete sign certificates, through degree 149.

### Removing common width factors

Let $r$ be the greatest common divisor of the positive column-run widths. Dividing those widths by $r$ gives another integral skew shape. Its stretch polynomial $E_0(n)$ and the original one satisfy $E(n)=E_0(rn)$, so the original numerator is the Veronese transform
$$
H(t)=\left((1+t+\cdots+t^{r-1})^{d+1}H_0(t)\right)^{\langle r,0\rangle},
$$
where the section keeps coefficients at indices divisible by $r$ and divides their exponents by $r$. Integral dilation preserves real-rootedness of lattice-polytope numerators. Consequently any counterexample implies one with coprime column-run widths at the same alphabet size. [Liu, Corollary 9.6](https://arxiv.org/html/2610.06338v1)

The [exhaustive scanner](search.py) applies this reduction with `--primitive-widths`. Its enumerated diagrams are anchored at zero, so the gcd of their boundary marks equals the gcd of their widths. A replay verified 1,080 retained cases at outer sizes through 10 and alphabet sizes 11 through 16, skipping saturated columns and forced product cuts. The Veronese identity also matched 33 direct numerator computations for scaled shapes.

### Perturbations near reciprocal roots

The [perturbation replay](near_palindrome_search.py) starts from the 504 distinct palindromic pairs and dilations found with outer size at most 16 before dilation and alphabets at most 18. The multiplicity of $-1$ in a numerator of degree $e$ is $e-2\deg\Gamma$. No seed had a repeated root at $-1$.

For a negative root $\rho$ of $\Gamma$, the two corresponding roots of $H$ are $-\exp(a)$ and $-\exp(-a)$ with $a=2\operatorname{arsinh}(1/(2\sqrt{-\rho}))$. The replay ranks seeds by the closest logarithmic gap at the center of the reciprocal roots, including the root $-1$ when present. The smallest observed central gap was approximately $0.11613087$. It chooses the 48 closest seeds, then changes one alphabet size, partition boundary, or run width at a time.

All 928 distinct retained perturbations were nonpalindromic and had as many certified sign changes as their degree, through degree 105. A separate group of 21 perturbations agreed with the plain Python numerator and direct Sturm root count.

## Deep overlaps at every interface

The [deep-overlap search](deep_overlap_search.py) tests strips whose neighboring runs share at least two rows and are at least three rows away from the forced-product condition at every interface. At each of 6, 10, and 16 runs and each of 10, 14, and 18 letters, it draws eight distinct geometries from a fixed seed. Each geometry gets three width patterns. One favors narrow runs, one inserts widths 31 or 127 at every third run, and one makes the central run 127 columns wide with all other widths at most three.

All 216 complete numerators had as many certified sign changes as their degree. The maximum degrees over 10, 14, and 18 letters were 181, 287, and 403, respectively. For every numerator the first and last five coefficients agreed with direct calculations using Ehrhart reciprocity and independently computed codegree. The plain Python determinant and coefficient transform also matched the FLINT output on a separate six-run check for each alphabet.

## Adaptive width search

The [adaptive search](adaptive_width_search.py) starts with 36 seeded skew shapes over alphabets of eight through sixteen letters, with four through nine rows. At each of six rounds it chooses the twelve shapes with the smallest normalized Newton ratios. It then tries eight changes per chosen shape, replacing one through three run widths by values from $\{1,2,3,7,17,63\}$. The column geometry and alphabet stay fixed during each change. For degree $d$ and coefficients $a_j$, the score is the minimum of
$$
\frac{j(d-j)a_j^2}{(j+1)(d-j+1)a_{j-1}a_{j+1}}
$$
over interior indices with positive denominator. Real-rootedness requires these ratios to be at least one.

All 565 distinct numerators were certified by alternating signs, through degree 115. The lowest ratio fell from approximately $1.067055$ among the initial shapes to $1.066019$ in the full search. The ratios guided candidate selection, and the exact sign certificates verified every candidate.

The root-spacing mode chooses candidates by the smallest distance between neighboring logarithms of root magnitudes. It starts with 20 seeded shapes, then spends four rounds proposing changes to widths, outer and inner partition boundaries, or alphabet size from the seven best-scoring shapes. The ranking uses approximations to the logarithms after a certified root count. Invalid diagrams and forced product cuts are filtered before counting.

All 156 distinct numerators in this mode had every root real, through degree 101. Refinement reduced the smallest observed logarithmic spacing from approximately 0.132561 to 0.084994. The degree-101 shape with the closest roots also passed an independent alternating-sign certificate.

The relative-spacing mode divides each log-root gap by the average of its neighbors, or by its sole neighbor at an endpoint. This prioritizes an unusually close pair relative to nearby roots. After the same four mutation rounds, the search checks every legal unit change in width, partition boundary, or alphabet size around the seven lowest-scoring shapes. All 277 distinct numerators were certified real-rooted. The smallest relative spacing fell from approximately 0.236608 to 0.188586. The closest relative pair occurred at degree 24 over eight letters, and that numerator independently passed the alternating-sign certificate.

The closest relative-spacing shape has outer partition $(220,220,206,159,47,47)$ and inner partition $(219)$. For each of its five runs at alphabet sizes eight and nine, the verifier fixed all other run widths and allowed the chosen width to take any positive integer value. All ten families passed. The sign certificate began at width ten or earlier, so only 24 finite root counts were needed. The largest remaining width ranges are covered by the exact signs.

The replay uses certified FLINT bounds to choose dyadic separators for each limiting polynomial. It checks the separator signs with integer arithmetic before taking forward differences. This avoids the slow symbolic separator search on this example. [Width certificate argument](WIDE_RUNS.md#certifying-all-widths-by-forward-differences)

The [two-width follow-up](close_shape_pairs.py) searches around the same shape with two selected widths varying and the remaining three fixed. Over eight and nine letters, it certified all 9,902 distinct numerators on the grid $\{1,\ldots,16,24,32,47,64,112,128,256\}$, through degree 36.

Four eight-letter pairs also passed exact certificates for every point in their large-width regions. Numbering runs from zero at the left, the pairs $(0,1)$, $(0,2)$, $(0,3)$, and $(1,3)$ have certified common lower bounds 256, 128, 128, and 512, respectively. The two widths in each region can increase independently. None of the 20 complete two-width families passed the attempted common-separator partitions up to cutoff 16. The finite search found no nonreal root.

The [quadratic-width replay](diagonal_widths.py) tested the same 20 pairs over eight and nine letters with widths $(W,W^2)$ and $(W^2,W)$, fixing the other runs at their original widths. All 40 families were certified for every positive integer $W$. Separators from finite samples covered 24 families. The other 16 involved the last run and required candidate separators from the leading polynomial in $W$.

If $D$ bounds the total degree in the two selected widths and $D_2$ bounds the degree in the squared width, the substitution has degree at most $D+D_2$ in $W$. The verifier uses the free-coordinate bounds for both terms. Its highest nonzero forward difference gives the leading polynomial up to a positive factor. Certified FLINT bounds on that polynomial propose separators, and exact forward differences along the parameter then certify the infinite tail. Exact root counts cover the finite prefix. The earlier linear-width benchmark still certified all 5,569 earlier families with the tighter degree bound.

The [limit-guided two-width replay](close_shape_pairs.py) completed all 20 independent-width families around the same shape over eight and nine letters. It tried separators from the leading polynomials along $(W,W)$, $(W,W^2)$, and $(W^2,W)$. For every pair, the exact mixed differences certified the entire region where both widths are at least 16.

The complement consists of the boundary rays with one width fixed in $\{1,\ldots,15\}$. Along each ray, the verifier uses the one-width leading polynomial to find separators, certifies the unbounded tail, and counts the roots of each earlier polynomial exactly. For some rays the coarsest dyadic separators lay too close to a limiting root. Choosing separators from the middle half of each certified gap resolved the remaining rays. This covers every positive integer pair of widths, with the other three fixed at their original values.

The three-width replay checked all ten choices of three runs at each of the two alphabet sizes. For all 20 choices, limit separators gave exact certificates throughout the region where each selected width is at least 16. All three widths can vary independently there.


The boundary-face replay fixes one of the three selected widths at each integer from 1 through 15. It certifies the other two widths independently from 16 upward by exact mixed forward differences. The two unselected widths stay at their original values. All 450 labeled faces per alphabet passed, corresponding to 447 distinct faces per alphabet after merging duplicates. Together with the all-large regions, this covers every point of the 20 three-width families with at least two selected widths at least 16.


The edge replay fixes two selected widths at values from 1 through 15 and lets the remaining selected width range over all positive integers. It uses limit separators and integer forward differences to certify each unbounded tail, then checks the finite prefix by certified sign changes or root counts. Every point with at least two selected widths below 16 is on at least one of these rays, including the points where all three are below 16.

All 6,660 distinct rays passed at each alphabet size, covering 6,750 labeled rays per alphabet. The replay also certified 15,450 distinct finite points over eight letters and 15,354 over nine letters. Together the three replays prove real-rootedness for all 20 three-width families with arbitrary positive selected widths and the other two widths fixed at their original values.

For a potential counterexample, the verifier recovers the first $d+2$ stretch counts from the candidate numerator and checks them against both Jacobi–Trudi and column transfer. It then requires a strict deficit in the Sturm root count.

## Continuous prime-alphabet search

The [worker](prime_alphabet_search.py) samples three shape generators deterministically from the seed and candidate index. It varies row and column-run geometry and samples narrow and uneven widths. Alphabet sizes emphasize primes, with some composite controls and additional primes sampled above 1,024. It removes product cuts and common factors from the widths.

For each candidate it computes up to nine coefficients at each end by reciprocity. It checks Newton inequalities, moment minors, and shifted Jensen polynomials using integer arithmetic. For small dimensions it also computes the complete numerator and certifies every root. It periodically performs complete counts in a larger dimension range, where it prioritizes cases whose end coefficients come close to a Newton violation. Passing the end tests alone gives no full real-root count. At alphabet sizes 8,192 and above the worker checks only the first nine coefficients, so large reflected binomial determinants cannot dominate the run. It uses the dimension as an upper bound on degree for the Newton test and uses shifted moment matrices that do not require the exact degree. Violations in this leading-only pass still give rigorous certificates. The checkpoint counts these cases separately.

An apparent failure triggers a separate replay using the plain Python determinant and exact arithmetic. For end obstructions, the replay also recomputes the codegree by the path formula. For full numerators, it reconstructs the coefficients and requires a strict deficit in the Sturm count. A verified witness writes `counterexample.json` and stops the worker. The checkpoint records verified work after every candidate. The worker resumes from it when invoked with the same directory, seed, and dimension limit. An exclusive file lock prevents concurrent workers from writing to the same directory.

## Replay

```sh
uv run --with python-flint python -B prime_alphabet_search.py --directory "$HOME/Library/Application Support/math-proofs/prime-alphabet-search"
uv run --with python-flint python -B three_row_large_alphabets.py
uv run --with python-flint python -B three_row_large_alphabets.py --rows 4
uv run --with python-flint python -B three_row_large_alphabets.py --rows 4 --uncovered
python3 -B long_strip_search.py
uv run --with python-flint python -B long_strip_search.py --full
uv run --with python-flint python -B long_strip_search.py --full --full-runs 47
uv run --with python-flint python -B long_strip_search.py --full --full-runs 128
uv run --with python-flint python -B long_strip_search.py --middle
uv run --with python-flint python -B coefficient_window_search.py
uv run --with python-flint python -B coefficient_window_search.py --irregular
uv run --with python-flint python -B coefficient_window_search.py --width 12
uv run --with python-flint python -B coefficient_window_search.py --width 12 --irregular
uv run --with python-flint python -B laguerre_search.py
uv run --with python-flint python -B coefficient_window_search.py --full-through 350
uv run --with python-flint python -B coefficient_window_search.py --full-through 350 --irregular
uv run --with python-flint python -B coefficient_window_search.py --full-from 351 --full-through 500
uv run --with python-flint python -B coefficient_window_search.py --full-from 351 --full-through 500 --irregular
uv run --with python-flint python -B coefficient_window_search.py --full-from 501 --full-through 650
uv run --with python-flint python -B coefficient_window_search.py --full-from 501 --full-through 650 --irregular
uv run --with python-flint python -B coefficient_window_search.py --full-from 651 --full-through 800
uv run --with python-flint python -B coefficient_window_search.py --full-from 651 --full-through 800 --irregular
uv run --with python-flint python -B coefficient_window_search.py --full-from 801 --full-through 1226 --irregular
for offset in 1 2 3 4 5 6 7 8 9 10 11 12; do
  uv run --with python-flint python -B coefficient_window_search.py --irregular --irregular-offset "$offset" --full-through 1500
done
uv run --with python-flint python -B staggered_search.py
uv run --with python-flint python -B near_cut_search.py
uv run --with python-flint python -B near_cut_search.py --long
uv run --with python-flint python -B near_cut_search.py --long --deficit 2 --alphabet 8
uv run --with python-flint python -B near_cut_search.py --long --deficit 2 --alphabet 10
uv run --with python-flint python -B near_cut_search.py --long --deficit 2 --alphabet 12 --flint-transfer
uv run --with python-flint python -B near_cut_search.py --mixed
uv run --with python-flint python -B near_cut_search.py --single-gap
uv run --with python-flint python -B near_cut_search.py --cluster-gaps
uv run --with python-flint python -B adaptive_width_search.py
uv run --with python-flint python -B adaptive_width_search.py --root-gap
uv run --with python-flint python -B adaptive_width_search.py --relative-gap
uv run --with python-flint python -B close_shape_pairs.py
uv run --with python-flint python -B close_shape_pairs.py --limit-tails
uv run --with python-flint python -B close_shape_pairs.py --three-width-tails
uv run --with python-flint python -B close_shape_pairs.py --three-width-faces
uv run --with python-flint python -B close_shape_pairs.py --three-width-edges 8
uv run --with python-flint python -B close_shape_pairs.py --three-width-edges 9
uv run --with python-flint python -B deep_overlap_search.py
uv run --with python-flint python -B four_letter_frontier.py 6
uv run --with python-flint python -B four_letter_frontier.py 7
uv run --with python-flint python -B four_letter_capped_strips.py
uv run --with python-flint python -B four_letter_capped_strips.py --insertions
uv run --with python-flint python -B four_letter_mixed_heights.py
uv run --with python-flint python -B palindromic_search.py --last-size 18 --max-alphabet 24
uv run --with python-flint python -B palindromic_search.py --last-size 18 --max-alphabet 24 --monic-asymmetric
uv run --with python-flint python -B search.py --last-size 10 --min-alphabet 11 --max-alphabet 16 --skip-saturated --skip-product-cuts --primitive-widths --flint
uv run --with python-flint python -B near_palindrome_search.py
for alphabet in 8 9; do
  for run in 0 1 2 3 4; do
    uv run --with python-flint python -B certify_wide_run.py 220,220,206,159,47,47 219 "$alphabet" "$run" --flint
  done
done
uv run --with numpy python -B diagonal_widths.py
uv run --with numpy python -B diagonal_widths.py --unequal
uv run --with numpy --with python-flint python -B diagonal_widths.py --quadratic-pairs
uv run --with numpy python -B five_row_pairs.py
uv run --with numpy python -B five_row_pairs.py --count 3
uv run --with numpy python -B five_row_pairs.py --count 4
uv run --with numpy python -B five_row_pairs.py --four-rows
uv run --with numpy python -B five_row_pairs.py --four-rows --count 3
uv run --with numpy python -B five_row_pairs.py --four-rows --alphabet 5 --count 4
uv run --with numpy python -B five_row_pairs.py --four-rows --alphabet 6 --count 4 --jobs 4
uv run --with sympy python -B five_row_rays.py
uv run --with sympy python -B five_row_rays.py --four-rows
uv run --with python-flint python -B five_row_search.py
uv run --with python-flint python -B five_row_search.py --mixed
uv run --with python-flint python -B nine_letter_neighborhood.py
uv run --with python-flint python -B nine_letter_neighborhood.py --extensions 8 9 10 12 16 20
uv run --with python-flint python -B tail_search.py --trials 3000 --flint
uv run --with python-flint python -B tail_jensen_search.py
python3 -B alphabet_limit.py --last-size 14 --length 8 --random-cases 600
python3 -B alphabet_limit.py --last-size 14 --length 10 --jensen
uv run --with python-flint python -B alphabet_limit.py --last-size 14 --length 17 --jensen --flint
uv run --with python-flint python -B alphabet_limit_zeros.py
```
