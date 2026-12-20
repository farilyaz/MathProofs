# Varying the widths of column runs

A run consists of consecutive columns with identical top and bottom rows. Fix the geometry of all runs and allow the widths to vary over positive integers. Let $E_{\mathbf W}(n)$ be the number of semistandard tableaux after horizontal stretch by $n$, and let $H_{\mathbf W}(z)$ be its Ehrhart numerator. The dimension $d$ depends only on the order and equalities of the marked boundaries, so it is constant for positive widths. [Dimension and the conjecture](README.md)

## Leading coefficient in one width

For a height-$h$ run over $[k]$, its possible fillings are the $h$-element increasing tuples, ordered by coordinatewise comparison. Let $S$ be the strict-order matrix on these tuples. The transfer for a run of length $N$ is

$$ (I+S)^{N-1}=\sum_{j=0}^{r}\binom{N-1}{j}S^j,\qquad r=h(k-h). $$

Indeed, the excess of the entry sum over its minimum is a rank function. Its range is $0$ through $r$, and maximal chains increase it by one at every step. The only nonzero entry of $S^r$ goes from the minimum tuple $(1,\ldots,h)$ to the maximum tuple $(k-h+1,\ldots,k)$. When $r=0$ there is just one tuple. The coefficient of $N^r$ in its transfer entry is

$$ C^{-1},\qquad C=\prod_{i=1}^{h}\prod_{j=1}^{k-h}(i+j-1). $$

This follows by taking the leading coefficient of the rectangular count $\prod_{i,j}(N+i+j-1)/(i+j-1)$, since summing every transfer entry has the same leading coefficient as the minimum-to-maximum entry.

For a selected run of width $W$, let $L(n)$ count the stretched segment to its left with the minimum tuple as its fixed right neighbor. Let $R(n)$ count the right segment with the maximum tuple as its fixed left neighbor. The interfaces constrain only shared rows. With $N=nW$, the highest coefficient is therefore

$$ [W^r]E_W(n)=\frac{n^r}{C}L(n)R(n). $$

The formula includes $n=0$ with the empty-tableau convention. At every positive $n$ the minimum tableau on the left and the maximum tableau on the right show $L(n),R(n)>0$. Thus the degree in $W$ is exactly $r$ when $n>0$. This proves that $C W^{-r}H_W(z)$ tends coefficientwise to the numerator formed from $n^r L(n)R(n)$ using denominator $(1-z)^{d+1}$. The [independent verifier](wide_run.py) checks this leading coefficient by taking $r$ finite differences of Jacobi–Trudi evaluations in $W$.

If the limit polynomial has a nonreal zero, then $H_W$ does as well for every sufficiently large $W$. One can take a closed disk around a nonreal root with no real points in the disk and no root on its boundary, then use coefficientwise convergence and Rouché's theorem. The search doubles $W$ to find a finite witness and replays any witness by both tableau-counting methods. A real-rooted limit with simple roots also gives eventual real-rootedness when the numerator degrees agree. The next section gives the exact cutoff for degree agreement.

## Exact codegree and the stabilization width

The codegree is the first positive integer stretch with a relative-interior lattice point. Use the propagated lower and upper marks $L_v,U_v$ of the [skew Gelfand–Tsetlin array](README.md#reduction-for-larger-shapes). Remove all the fixed coordinates. The remaining inequalities are the box bounds and the order edges between free coordinates. A free-to-fixed comparison is absorbed in a propagated bound. Along a directed edge $u\to v$, the coordinate of $u$ is at most the coordinate of $v$.

For a directed path from $u$ to $v$ of length $\ell$, including a path of length zero, a relative-interior lattice point at stretch $n$ requires

$$ n(U_v-L_u)\ge \ell+2. $$

The two additional units give strictness at the lower and upper bounds. Conversely, process the vertices in topological order and assign to $v$ the maximum of $nL_u+1+\ell$ over paths from $u$ to $v$. This satisfies each strict order edge and every strict lower bound. The path inequalities ensure it satisfies the strict upper bounds. All the strict inequalities used here can be satisfied over the reals at stretch one by perturbing the midpoints of the free bounds in a linear extension. Thus they describe the relative interior. The [codegree verifier](codegree.py) computes

$$ c=\max\left(1,\max_{u\rightsquigarrow v}\left\lceil\frac{\ell(u,v)+2}{U_v-L_u}\right\rceil\right). $$

Here $\ell(u,v)$ is the longest path. By Ehrhart reciprocity, $\deg H=d+1-c$. The graph remains the same for all positive widths. Each denominator $U_v-L_u$ is the sum of the run widths between its marks. When one run varies, the denominators spanning that run become $g+W$ for a fixed integer $g\ge0$. The other paths fix the eventual codegree $c_\infty$. The first positive width attaining it is

$$ W_*=\max\left(1,\max_{\text{paths spanning the widened run}}
\left\{\left\lceil\frac{\ell+2}{c_\infty}\right\rceil-g\right\}\right). $$

To check that the limit numerator has the eventual degree, use reciprocity at each fixed positive $n$. If $n<c_\infty$, then $E_W(-n)$ is zero at every large $W$, so its leading coefficient in $W$ is zero. At $n=c_\infty$, start with an interior lattice array at one width attaining this codegree. Delete the free coordinates whose intervals span the selected gap and retain all coordinates below it. Translate the retained coordinates above it by the growth of the gap. The deleted coordinates can be put at distinct interior lattice positions in the gap, respecting a linear extension. Comparisons between different groups automatically go in the appropriate direction by monotonicity of propagated bounds. There are $r$ deleted coordinates. At a column with occupied rows $p+1,\ldots,p+h$, they are the positions $(i,j)$ with $p<j\le p+h$ and $j-p\le i<j-p+k-h$. Thus the number of interior lattice points grows at least on the order of $W^r$, and the leading coefficient at $n=c_\infty$ is nonzero. The degree of the limit numerator is therefore $d+1-c_\infty$ as well.

## Certifying all widths by forward differences

Suppose the limit numerator has $e$ simple real roots. Pick $e-1$ separating rational points and use the signs at positive and negative infinity, which depend only on the stable degree and positive leading coefficient. For each separating point $x$, let $\sigma$ be the sign of the limit there. The signed evaluation $\sigma H_W(x)$ is a polynomial in $W$ of degree at most $r$. At any integer $W_0\ge W_*$ all of its coefficients in the Newton basis $\binom{W-W_0}{j}$ are recovered from $r+1$ integer widths. If the constant coefficient is positive and the others are nonnegative, the sign holds for every $W\ge W_0$. Such a check eventually succeeds because this signed polynomial has positive leading coefficient, as does each of its nonzero forward differences. The alternating signs certify one real root per interval. Only widths below $W_0$ need separate Sturm counts. The [certificate program](certify_wide_run.py) performs all of these checks exactly.

For example, over five letters take

$$\lambda=(w+4,w+2,w+1),\qquad \mu=(w+1,1,0).$$

Here $d=12$, $r=6$, and the codegree is two from $w=2$. The sign certificate starts at $w=2$ using the points

$$-574,\ -35,\ -8,\ -3,\ -1,\ -\tfrac12,\ -\tfrac14,\ -\tfrac1{16},\ -\tfrac1{64},\ -\tfrac1{1024}.$$

The remaining width $w=1$ passes an exact Sturm count. This proves the conjecture for every positive $w$ in this family.

### A complete four-width geometry

The transfer product is polynomial in the widths separately, with degree at most $h_i(k-h_i)$ in width $i$. Mixed forward differences at the starting corner of a box are the coefficients in a product of Newton bases. If the signed constant is positive and all mixed coefficients are nonnegative at each separating point, the sign holds throughout the integer box above that corner. The path formula certifies constant numerator degree there by checking that the codegree at the corner already equals the maximum from paths whose denominators depend only on fixed widths.

Over five letters take

$$\lambda=(a+b+c+e,a+b+c,a+b),\qquad \mu=(a+b,a,0),$$

with all four parameters independent positive integers. These parameters are the widths of the four runs, of respective heights $1,2,2,1$. The dimension is twelve. Partition each width into the four choices $1,2,3,$ or at least $4$. This gives 256 disjoint regions covering all positive values of the four widths. The 81 regions consisting of one point are checked by Sturm. In each of the other 175 regions, the verifier computes the degree from the path formula and checks alternating signed mixed differences at the rational points listed for that region. A varying height-one run uses at most five evaluations along its axis, and a varying height-two run uses at most seven. The [total width degree bound](#all-runs-wide-at-arbitrary-relative-rates) also limits the sum of sample offsets to the polytope dimension. Indeed, each forward difference reduces total degree by at least one, and an exact mixed difference of a given order uses only offsets componentwise bounded by that order. For a subset of varying runs, the degree bound is tighter. Whenever the filling changes between consecutive columns inside a run, some row entry increases past a threshold $i$. The corresponding Gelfand–Tsetlin coordinate records that cut position as the last column in its row with entry at most $i$. A coordinate records just one cut. Its lower and upper marks must span the run because the cut is interior to that run. Thus the total number of jumps in varying runs is at most the number of free coordinates whose intervals span at least one of those runs. In the column-transfer expansion each binomial factor has degree equal to its jump count, so this also bounds the total degree in the selected widths for each numerator coefficient. At unit widths, run $j$ spans marks $j$ and $j+1$, so the verifier counts coordinates with $L\le j<U$ for at least one varying $j$. The replay uses 5,697 distinct exact coefficient rows, down from 5,958 with the dimension bound and 6,400 on the rectangular grid. The points were found numerically and are checked with integer arithmetic on replay. [Exact verifier](certify_width_geometry.py) · [Separating points](width_geometry_signs.json)

This proves real-rootedness for the entire four-parameter geometry, including cases in which some widths are fixed at one and others grow at different rates. Setting $b=c=1$ gives the two-parameter subfamily $(a+e+2,a+2,a+1)/(a+1,a,0)$.

### All three-row shapes over four letters

The same method gives a computer-assisted proof for **every skew shape with at most three nonempty rows over four letters**. Two-row shapes were already proved by the symbolic Bézout certificate. Disconnected components can be handled separately by the product closure. For a connected shape with three rows, translate the diagram so that its lowest row begins in column one. In its sequence of distinct column geometries $(p_i,b_i)$, the first bottom is three, the last top is zero, and both coordinates are nonincreasing. Adjacent runs share a row, so $p_i<b_{i+1}$. Conversely, any finite sequence satisfying these conditions, with $0\le p_i<b_i\le3$, produces a connected three-row skew shape for any positive run widths. Either constant boundary gives a straight shape or its rotation, covered by Brenti's criterion. Rotation reverses the run order and replaces each $(p,b)$ by $(3-b,3-p)$, preserving the tableau counts by also reversing the alphabet. [Straight-shape criterion](https://doi.org/10.1090/memo/0413) · [Product closure](https://www.sciencedirect.com/science/article/pii/0022247X9290261B)

The [atlas verifier](verify_three_row_atlas.py) enumerates the 12 remaining geometries up to rotation and checks that the [certificate data](three_row_atlas_signs.json) cover each exactly once. It splits every width into $1,2,3,$ or at least $4$, computes the stable numerator degree from the path formula in every nontrivial region, and replays all root signs there using integer arithmetic. The 3,408 regions use 58,199 exact coefficient rows. Each varying width is unrestricted above its region cutoff.

### All four-row shapes over four letters

For four letters, every skew shape with at most four nonempty rows has a real-rooted Ehrhart numerator. For a connected four-row shape, enumerate column geometries by the same monotone boundary conditions as in the three-row proof. Remove straight shapes and their rotations. If a boundary forces all row comparisons, cutting there factors the tableau count at every stretch. Product closure then applies by induction on the number of runs. Components with fewer rows are covered above.

The [verifier](verify_three_row_atlas.py) enumerates the 44 remaining geometries up to rotation and checks the [certificates](four_row_atlas_k4_signs.json) for every combination of positive widths. The replay covered 106,496 regions and 5,631,816 exact coefficient rows.

### All three-row shapes over five letters

The same 12 geometries give a computer-assisted proof for **every skew shape with at most three nonempty rows over five letters**. The [two-row symbolic proof](README.md#symbolic-proofs-for-two-rows-and-four-or-five-letters) handles the smaller connected components. The geometric classification, rotation, straight-shape criterion, and product closure are as above.

For each geometry the [verifier](verify_three_row_atlas.py) splits every width into $1,2,3,4,$ or at least $5$. The [five-letter certificates](three_row_atlas_k5_signs.json) cover all 9,400 regions. The replay uses 196,053 exact coefficient rows, down from 243,012 on the rectangular grid, including exact Sturm counts in the regions consisting of one point. In the other regions the codegree is constant and the mixed forward differences certify alternating numerator signs at ordered rational points for the entire region. Widths marked at least five vary independently without upper bounds.

### All three-row shapes over six letters

The [six-letter certificates](three_row_atlas_k6_signs.json) use the same 12 geometries. They partition each width into $1,2,3,4,5,$ or at least $6$, for a total of 21,852 regions and 733,371 exact coefficient rows. The same integer sign checks and Sturm counts prove real-rootedness with no upper bound on any width. The two-row certificates below cover shapes and components with fewer than three rows.

### All three-row shapes over seven letters

The [seven-letter certificates](three_row_atlas_k7_signs.json) cover all 12 three-row geometries. For each geometry, they start with width choices $1,2,3,$ or at least $4$. A certified region at that cutoff covers the entire corresponding range. The remaining regions are partitioned using the finer choices $1,2,\ldots,6,$ or at least $7$. The verifier projects each finer region to its coarser region and checks disjointness and coverage before certifying the signs. This uses 10,155 regions instead of the 44,982 required by using the finer cutoff everywhere, with 753,899 exact coefficient rows. The two-row result below supplies the smaller components.

### All two-row shapes over six through ten letters

Up to translation, a connected two-row shape with two varying boundaries has exactly three runs $((1,2),(0,2),(0,1))$. The middle run is the overlap, and the outer runs are the two overhangs. Straight shapes, their rotations, and disconnected shapes are covered by the existing closure arguments.

The [two-row certificates](two_row_atlas_signs.json) prove real-rootedness for this geometry over every alphabet size from five through ten. For alphabet size $k$, the [verifier](verify_three_row_atlas.py) splits each run width into the choices $1,2,\ldots,k-1,$ or at least $k$ and replays the signs for all $k^3$ regions. Across the six alphabet sizes this covers 2,925 regions and uses 25,991 exact coefficient rows. Together with the existing results for smaller alphabets, this gives real-rootedness for all two-row shapes over at most ten letters.

## Consecutive widths can fail to interlace

Over nine letters, the two-run family $(w+1,w+1,w)/(w,0,0)$ has constant dimension $22$ and codegree $8$ for every $w\ge1$. Let $F$ and $G$ be the degree-$15$ Ehrhart numerators at $w=1$ and $w=2$. They both have 15 real roots, counted by Sturm. Their Wronskian has opposite signs at two real inputs.

$$
(FG'-F'G)(-30)=-49242156603338183244949651810866623991062458834815612,
\qquad (FG'-F'G)(0)=14868.
$$

Two degree-matched real-rooted polynomials whose zeros alternate must have a Wronskian of constant weak sign on the real line. For simple alternating zeros this follows by differentiating the partial fractions of $G/F$, whose residues have the same sign. A limit of strict alternations gives the same condition in the weak case. The opposite signs therefore disprove consecutive-width interlacing even when the numerator degree is stable. Both individual numerators satisfy the original real-rootedness conjecture. The [integer replay](verify_width_interlacing_obstruction.py) obtains the same numerators from the column transfer and Jacobi–Trudi determinant.

A second check isolates the roots directly. The [root-order verifier](verify_width_interlacing_roots.py) reconstructs the same numerators by column transfer and Jacobi–Trudi, then bisects with an exact rational Sturm chain until all 30 isolating intervals are pairwise separated. In increasing powers of the variable the coefficients are

```
F = [1, 1147, 176491, 7880510, 141128504, 1199766260, 5331800496, 13099529091,
     18322851261, 14718357731, 6717860171, 1686156086, 218430352, 13012168, 284284, 1287]
G = [1, 16015, 9187354, 1001615978, 36121871852, 558134715710, 4255955858748,
     17399221114836, 40026527258619, 53110026588377, 40869749196980, 17998482654668,
     4375413191656, 547344546034, 30750696262, 561196350]
```

Write $f_1<\cdots<f_{15}$ and $g_1<\cdots<g_{15}$ for the roots in ascending order. The merged order is `FFGFGGFGFGFGFGFGFGFGFGFGFGFGFG`. In particular $f_1<f_2<g_1$ and $f_3<g_2<g_3<f_4$, so the orientation $f_i<g_i<f_{i+1}$ fails exactly at $i=1$ and $i=2$, while it holds for $3\le i\le14$ and $f_{15}<g_{15}$ also holds. The same-label adjacencies $F_1F_2$ and $G_2G_3$ in the merged order rule out strict alternation in either orientation, independently of the Wronskian signs above. All 30 isolating intervals are recorded in [width_interlacing_roots.json](width_interlacing_roots.json); the intervals at the first failure are $f_2\in(-121/4,-30)$, $g_1\in(-119/4,-59/2)$, and at the second $f_3\in(-183/16,-91/8)$, $g_2\in(-181/16,-45/4)$, $g_3\in(-723/128,-361/64)$, $f_4\in(-721/128,-45/8)$.

## All runs wide at arbitrary relative rates

For a fixed geometry and $n\ge1$, the expansion of each transfer gives

$$E_{\mathbf W}(n)=\sum_{\mathbf j} c_{\mathbf j}\prod_i \binom{nW_i-1}{j_i},\qquad c_{\mathbf j}\ge0.$$

Here $c_{\mathbf j}$ counts the compatible choices of chains of $j_i+1$ distinct column fillings in the runs, before choosing their jump locations. Every supported $\mathbf j$ is coordinatewise dominated by a supported $\mathbf t$ with $\sum_i t_i=d$. To see this, realize any supported collection by choosing sufficiently large run widths and placing the jumps at distinct interior cut positions. A jump corresponds to at least one free array coordinate at that cut. Perturb the array towards a generic relative-interior point, so distinct free coordinates become different from one another and from the marks. A sufficiently small perturbation keeps at least one coordinate for each old jump in the same run. Every free coordinate now supplies a distinct jump. The perturbation can be rational, and clearing denominators produces an integer tableau at a suitable stretch with exactly these jump counts. Consequently the coordinatewise-maximal support is entirely in total degree $d$.

Let $V(\mathbf W)=\sum_{|\mathbf j|=d}c_{\mathbf j}\prod_i W_i^{j_i}/j_i!$. For fixed $n\ge1$, each lower-degree monomial is eventually negligible relative to a dominating degree-$d$ term as $\min_i W_i\to\infty$, even at unequal growth rates. Every top-degree binomial product divided by its leading monomial approaches $n^d$ uniformly in the relative widths. Therefore $E_{\mathbf W}(n)/V(\mathbf W)\to n^d$. Taking the finite differences for $H_{\mathbf W}/V$ yields convergence to $z A_d(z)$, with $A_d$ the Eulerian polynomial on $d$ letters. Its $d$ roots are simple and real when $d>0$. The eventual numerator degree is $d$ from the nonzero leading coefficient of the limit, so all sufficiently wide shapes in this geometry have real-rooted numerators. This recovers the qualitative large-width conclusion in this setting via the support of the column transfer. [Large width for lattice polytopes](https://arxiv.org/abs/2608.03635)

## Replay

```sh
python3 -B wide_run.py --verify-through 8
python3 -B codegree.py --verify-through 9
python3 -B certify_wide_run.py 5,3,2 2,1 5 1
python3 -B certify_width_geometry.py
python3 -B verify_width_interlacing_obstruction.py
python3 -B verify_width_interlacing_roots.py
python3 -B verify_three_row_atlas.py --alphabet 4
python3 -B verify_three_row_atlas.py --rows 4 --alphabet 4
python3 -B verify_three_row_atlas.py --alphabet 5
python3 -B verify_three_row_atlas.py --alphabet 6
python3 -B verify_three_row_atlas.py --alphabet 7
for k in 5 6 7 8 9 10; do python3 -B verify_three_row_atlas.py --rows 2 --alphabet "$k" || exit; done
uv run --with python-flint python -B wide_run.py --verify-through 0 --search-through 12 --max-alphabet 8 --flint
```

The leading-coefficient check matched 2,205 determinant comparisons. The codegree check matched 534 numerator degrees, 1,267 width cutoffs, and 460 minimality checks. The last command checked 7,759 limit numerators for connected skew inputs through outer size 12 and alphabets up to eight, excluding saturated columns. Every tested limit had only real roots. A separate exact check found real-rooted first width differences at the degree cutoff in 4,271 cases through outer size 12 and alphabet size six. Adjacent width numerators at the cutoff interlaced in all 461 checked cases through outer size nine and alphabet size five. The nine-letter example above disproves the general adjacent-width statement. The full conjecture remains open.
