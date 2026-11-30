# Real-rootedness of skew Schur Ehrhart numerators

For partitions $\mu\subseteq\lambda$ and an alphabet $[k]$, write $E(n)=s_{n\lambda/n\mu}(1^k)$. For a nonempty tableau polytope of dimension $d$, define $H(t)$ by

$$\sum_{n\ge0} E(n)t^n=\frac{H(t)}{(1-t)^{d+1}}.$$

Alexandersson asks whether $H$ is always real-rooted. A column taller than $k$ prevents tableaux at any positive stretch. The search considers the remaining shapes, for which the polytope is nonempty. [Conjecture and source example](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#openProblemsPolytopes)

## Proof for a two-letter alphabet

A tableau with entries $1,2$ is equivalent to a single intermediate partition $\nu$ between $\mu$ and $\lambda$, with a horizontal strip on either side. At stretch $n$ its coordinates satisfy

$$n\max(\mu_i,\lambda_{i+1})\le\nu_i\le n\min(\lambda_i,\mu_{i-1}),$$

where the $\mu_{i-1}$ restriction is dropped at $i=1$. The choices are independent because $\nu_i\ge n\lambda_{i+1}\ge\nu_{i+1}$. Thus $E(n)$ is a product of $1+a n$ over positive integer interval lengths $a$. Factors for singleton intervals are $1$.

For a product of $d$ such factors with numerator $F$, multiplication by $1+a n$ for $a\ge1$ replaces $F$ by

$$G(t)=[1+(a(d+1)-1)t]F(t)+a t(1-t)F'(t).$$

Start at $F=1$. If $F$ has $m$ simple negative roots and positive leading coefficient $c$, at each root $r$ of $F$ the sign of $G(r)$ is opposite to that of $F'(r)$. Also $G(0)=1$. This gives one root between every consecutive pair and one between the largest root and zero, for a total of $m$ roots. The prospective coefficient of degree $m+1$ is $c[a(d+1-m)-1]\ge0$. When it is positive, the sign at negative infinity gives one more root to the left of the smallest root. When it is zero, the $m$ already located roots exhaust the degree. If $F$ is constant, the formula gives a constant or a linear polynomial with negative root. This proves the result by induction. For one letter all nonempty counts are constant.

## Independent certificate for connected two-row shapes with three letters

Horizontal translation allows the inner shape to be written as $(c,0)$ and the outer shape as $(a+b+c,b+c)$. Here $b\ge1$ is the overlap and $a,c$ are the overhangs. If $c=0$ the shape is straight. If $a=0$ it is a rotation of a straight shape. Rotation through 180 degrees together with entry reversal preserves the tableau count at every stretch. The straight case is known. [Straight-shape criterion](https://www.symmetricfunctions.com/realRootedTableaux.htm)

For $a,b,c\ge1$, the $2\times2$ skew Jacobi–Trudi determinant gives

$$E(n)=\binom{n(a+b)+2}{2}\binom{n(b+c)+2}{2}-\binom{n(a+b+c)+3}{2}\binom{nb+1}{2}.$$

The coefficient of $n^4$ is $ac(2ab+ac+2b^2+2bc)/4>0$, so the denominator power is five. Let $Q=4H$ and write $A=a-1$, $B=b-1$, $C=c-1$. Form the symmetric coefficient matrix $M$ in the monomial basis of the bivariate polynomial

$$\frac{Q(x)Q'(y)-Q(y)Q'(x)}{x-y}.$$

The [symbolic verifier](two_rows_three_letters.py) checks the following statements over $\mathbb Z[A,B,C]$ by exact coefficient expansion.

1. All nonzero coefficients of each of the four leading principal minors of $M$ are positive. The first three minors have positive constant terms, and the coefficient of $t^3$ in $Q$ is positive throughout $A,B,C\ge0$.
2. For every monomial of the coefficient of $t^4$ in $Q$, the fourth minor contains a monomial using only variables from its support. Both polynomials have positive coefficients on their respective supports. Therefore whenever the degree-four coefficient is positive, the fourth minor is positive as well.

If $Q$ has degree four, Sylvester's criterion now gives positive definiteness. If its degree drops to three, the leading $3\times3$ submatrix is its actual Bézout matrix and remains positive definite. A nonreal root $z$ of $Q$ would imply $Q(\bar z)=0$ and hence $v(z)^*Mv(z)=0$ for the monomial vector $v(z)$, contradicting positive definiteness. The calculation is symbolic in all three parameters. [Replay](two_rows_three_letters.py)

## Symbolic proofs for two rows and four or five letters

For positive integer overhangs $a,c$ and overlap $b$, multiply the tableau count by $((k-1)!)^2$ and use the $2\times2$ skew Jacobi–Trudi determinant. Its four arguments before adding $1,\ldots,k-1$ are $n(a+b)$, $n(b+c)$, $n(a+b+c)+1$, and $nb-1$. The leading coefficient is positive for $k\ge2$ because $(a+b)(b+c)=b(a+b+c)+ac$. Hence the counting degree is $2(k-1)$. The [symbolic verifier](two_rows_symbolic.py) computes the Ehrhart numerator over integer polynomials and uses the Bézout certificate above.

For $k=4$, split each of $a,b,c$ into the cases equal to one or at least two. Swapping $a,c$ preserves the count, leaving six cases. In a case with a variable at least two, substitute two plus a nonnegative variable. On each face of the nonnegative orthant, set the zero variables to zero and examine coefficients in the positive variables. The coefficient support determines the specialized degree, which is five or six. The verifier checks that all the leading minors up to this degree have a positive term and no negative terms on the face. When the degree drops, the leading submatrix is exactly the Bézout matrix in the smaller dimension. The six cases and their faces establish positive definiteness throughout the domain, hence real-rootedness. Zero overhangs reduce to straight shapes or rotations, and rows without overlap have independent counts. This proves the four-letter conjecture for every shape with at most two nonempty rows. For $k=5$, split each parameter into $1,2,3,$ or at least $4$. The same calculation verifies all forty cases up to the overhang symmetry, with numerator degrees six through eight. The largest case uses radices exceeding the per-variable determinant degrees and a digit base exceeding twice the coefficient bound from the Leibniz expansion. Evaluating at powers of the base and recovering the balanced digits therefore gives the exact multivariate coefficients. The packed coefficients agree with direct multivariate expansion on the four-letter cases, including a case with negative coefficients before splitting.

## Reduction for larger shapes

The intermediate rows of the skew Gelfand–Tsetlin array record the shapes after each successive letter. Their adjacent entries interlace, with bottom and top marked rows $\mu$ and $\lambda$. At level $i$ and row $j$, the propagated lower and upper bounds are

$$\max(\mu_j,\lambda_{j+k-i}),\qquad \min(\lambda_j,\mu_{j-i}),$$

with $\lambda_s=0$ beyond the end and no $\mu_{j-i}$ restriction when $j-i\le0$. The arrays of lower and upper bounds each satisfy the interlacing inequalities. Taking their midpoint and perturbing the free coordinates in a linear extension gives strictness for all inequalities between free coordinates that are tied at the midpoint. Such a tie can only occur when both bounds coincide pairwise for the tied coordinates, so a small enough perturbation preserves their individual bounds and all previously strict inequalities. This proves that the dimension is the number of coordinates with distinct bounds. [Array model](https://www.symmetricfunctions.com/gtpatterns.htm)

For $k=3$, the unmarked coordinates form a single zigzag chain

$$\nu^{(2)}_1\ge\nu^{(1)}_1\ge\nu^{(2)}_2\ge\nu^{(1)}_2\ge\cdots$$

with bounds from the two marked rows. The intervals of nonadjacent coordinates have disjoint interiors, since the initial bounds for each fixed level are the intervals between successive marks in the corresponding partition. Write the resulting intervals as $[L_i,U_i]$ in descending order, let $w_i=U_i-L_i$, and put $o_i=\max(U_{i+1}-L_i,0)$. Begin with all independent choices of lattice coordinates in these intervals. A violation of the $i$th chain inequality, $x_i<x_{i+1}$, forces both values into the interval $[nL_i,nU_{i+1}]$. It contributes $\binom{no_i+1}{2}$ pairs. Consecutive violations are impossible, since $x_i\ge nL_i\ge nU_{i+2}\ge x_{i+2}$. All other simultaneous violations have disjoint pairs of coordinates. Inclusion–exclusion is therefore a sum over matchings on a path. If $F_j(n)$ counts choices in the first $j$ intervals, it gives

$$F_0=1,\quad F_1=1+nw_1,\quad F_j=(1+nw_j)F_{j-1}-\binom{no_{j-1}+1}{2}F_{j-2}.$$

This formula turns the entire three-letter problem into a recurrence with integer widths and overlaps, satisfying $o_{i-1}+o_i\le w_i$ with missing endpoint overlaps equal to zero. In an actual three-letter array there is an additional restriction. If both overlaps at a coordinate are positive, then $o_{i-1}+o_i=w_i$. To see this, first keep just the bounds coming from interlacing with the adjacent marked level. Before propagation the interval at each level is between two successive marks. The two neighbors of coordinate $i$ lie at the other level, where their raw lower and upper endpoints respectively equal the same mark $M$. The propagated endpoints are $L_{i-1}=\max(M,\text{raw lower bound at }i)$ and $U_{i+1}=\min(M,\text{raw upper bound at }i)$. Positive overlaps force $M$ between the current bounds, making these endpoints equal. Cutting at each zero overlap therefore leaves chains in which all interior widths are sums of the neighboring overlaps. Only the two endpoint widths can have extra length.

For one such block with $m\ge2$ intervals, let $\ell$ and $r$ be the endpoint extras. Define the prefix counts $F_j$ with the last width including the overlap $o_j$ with the next interval, and let $G_j$ be the same count with that part of the last width removed. At each step the last width enters linearly, so $F_j=G_j+no_jF_{j-1}$ before the final interval. Substitute this into the continuant to obtain the positive recurrence

$$G_1=1+n\ell,\quad F_0=1,\quad
(G_j,F_{j-1})=\left((1+x)G_{j-1}+\binom{x+1}{2}F_{j-2},\ G_{j-1}+xF_{j-2}\right),\quad x=no_{j-1}.$$

The full block count is $G_m+nrF_{m-1}$. In the binomial basis transform $\mathcal E(\binom{n}{j})=t^j$, multiplication by $n$ becomes the operator $D=t(1+t)\,d/dt+t$. Thus the recurrence is a two-component iteration with operators $1+aD$ and $aD$. A concrete invariant to test is interlacing of $U=\mathcal E(G_j)$ with $V=D\mathcal E(F_{j-1})$ at every step. For $a=o_j$, the next pair is

$$\bigl((1+aD)(U+(a/2)V),\ D(U+aV)\bigr).$$

### Interlacing lemma

Let $u,v$ have degree $m\ge1$ and positive leading coefficients. Assume $u(0)=1$ and that their roots, counted with multiplicity, satisfy

$$-1\le\alpha_1\le\beta_1\le\alpha_2\le\beta_2\le\cdots\le\alpha_m\le\beta_m=0,$$

where the $\alpha_i$ belong to $u$ and the $\beta_i$ to $v$. For $a\ge1$ set $f=u+(a/2)v$ and $g=u+av$. The output pair $\bigl(f+aDf,Dg\bigr)$ has degree $m+1$ and satisfies the same ordering.

It is enough to prove this with strict inequalities before $\beta_m=0$, including $-1<\alpha_1$. Any weakly ordered roots are limits of such ordered roots, and the input normalization and the positive output leading coefficients persist. In the strict case, the roots $r_i$ of $g$ lie in $(\alpha_i,\beta_i)$ by the signs at the alternating roots of $u,v$. The rational function $R(x)=v(x)/g(x)$ therefore has negative residues at the $r_i$ and vanishes at zero. It has a representation

$$R(x)=\sum_{i=1}^{m} w_i\frac{x}{x-r_i},\qquad w_i>0.$$

Indeed $v(r_i)/g'(r_i)<0$ by the alternating root order, and dividing each residue by the negative $r_i$ gives $w_i>0$. Matching residues and the value at zero suffices because the numerator and denominator have the same degree. At $x=-1$, the ratio $u(-1)/g(-1)$ is positive, so

$$a\sum_i\frac{w_i}{1+r_i}=aR(-1)<1.$$

For $-1<x<0$ and $r_i\ne x$, write $s=-x$ and $q=-r_i$. The contribution of the $i$th summand to $R+a x(1+x)R'$ divided by $w_i$ is

$$K=\frac{s}{s-q}-\frac{a s(1-s)q}{(s-q)^2}.$$

For $q>s$ both terms make $K<0$. For $0<q<s$, decreasing $a$ to $1$ increases $K$. With $y=(1-s)/(s-q)$ we obtain

$$(1-q)K\ \le\ s(1+y)(2-s(1+y))\ \le\ 1.$$

Consequently $a(R+a x(1+x)R')<1$ wherever $-1<x<0$ and $g(x)\ne0$.

Now $Dg=x((1+x)g)'$. Its negative roots are the $m$ critical points $x_1,\ldots,x_m$ of $(1+x)g$ between successive roots in the list $-1,r_1,\ldots,r_m$. At each such point, $Dv/g=x(1+x)R'$ since $Dg=0$. Hence

$$\frac{f+aDf}{g}(x_i)=1-\frac a2\bigl(R(x_i)+a x_i(1+x_i)R'(x_i)\bigr)>\frac12.$$

Thus $f+aDf$ has alternating signs at the $x_i$, with negative sign at $x_m$, and equals $1$ at zero. This locates $m$ roots between successive roots of $Dg$. At $x=-1$ it equals $(1-a)f(-1)$, while $f(-1)$ and $g(x_1)$ have the same sign $(-1)^m$. For $a>1$ there is one additional root in $(-1,x_1)$. For $a=1$ that root is $-1$. The output polynomials have positive leading coefficients and degree $m+1$ by the leading term of $D$. This proves the stated interlacing.

### Theorem for arbitrary skew shapes with three letters

For a block with left endpoint extra $\ell\ge1$, the initial pair is $(1+\ell t,t)$ and satisfies the lemma. When $\ell=0$, the first overlap $a\in\mathbb Z_{>0}$ gives

$$u_2=1+\tfrac{a(a+3)}2t+a^2t^2,\qquad v_2=(a+1)t+2at^2.$$

If $a=1$, these are $(1+t)^2$ and $2t(1+t)$. If $a\ge2$, $u_2(-1)=(a-1)(a-2)/2\ge0$, its value at the negative root $-(a+1)/(2a)$ of $v_2$ is $(1-a)/2<0$, and $u_2(0)=1$. These signs give the required interlacing. The lemma applies to every later update because all overlap lengths are positive integers. Adding $r v_m$ to $u_m$ for $r\ge0$ preserves real-rootedness in $[-1,0]$ by interlacing. This is $\mathcal E$ of the full block count. A single-interval block gives $1+w t$, which is constant or has its root in $[-1,0]$.

For a degree-$d$ counting polynomial $F$, summing the binomial basis gives $H(z)=(1-z)^d\mathcal E(F)(z/(1-z))$. The roots in $(-1,0]$ map to nonpositive real roots of $H$, and factors at $-1$ lower its degree. The block count has a real-rooted numerator, and the product closure below combines all blocks. This proves Alexandersson’s conjecture for every three-letter skew shape.

The [continuant replay](three_letters.py) agrees with the determinant in 4,032 checks. The additional experiment on prefix numerators checks 528 consecutive pairs through outer size 13. The proof above uses the interlacing of the transformed two-component state and does not depend on either experiment.

There is also a product reduction at a saturated column, meaning a column of height exactly $k$. Its entries must be $1,\ldots,k$. In a row $j$ meeting that column, any immediately adjacent cell on the left has an entry at most the corresponding forced entry, because its column extends at least as far down. Any immediately adjacent cell on the right has an entry at least the corresponding forced entry, because its column extends at least as far up. Thus the left and right diagrams can be filled independently. The same argument applies to the full width-$n$ band coming from a saturated column after stretching. This yields a product formula for the two lattice-point counts. Ordinary disconnected components also give products. Wagner's Hadamard closure for Pólya frequency sequences transfers real-rootedness from factors' Ehrhart numerators to the product count's numerator. Thus a general counterexample can be sought among connected shapes with no saturated columns. [Wagner's theorem](https://www.sciencedirect.com/science/article/pii/0022247X9290261B)

## Further reductions for four or more letters

A product cut can also occur between two columns without either one being saturated. Write their row ranges as $p_L+1,\ldots,b_L$ and $p_R+1,\ldots,b_R$. In a shared row $j$, the left letter is at most $k-b_L+j$, while the right letter is at least $j-p_R$. Consequently a cut is valid if $b_L-p_R\ge k$ or if there are no shared rows. The argument applies to each dilation because stretching duplicates columns horizontally. When all occupied columns have height $k-1$ or $k$, a change between distinct adjacent column geometries always meets this criterion. This splits such shapes into rectangles. Rectangles have real-rooted Ehrhart numerators by the straight-shape result, so this proves the conjecture for this family at every alphabet size. [Straight-shape result](https://www.symmetricfunctions.com/realRootedTableaux.htm)

There is a complementary shape with the same count at every stretch. Reverse the columns and send a column with coordinates $(p,b)$ to $(C-p,C+k-b)$, using any fixed $C\ge\max p$. Replace its entries by the increasingly ordered missing letters. If $N_i$ is the number of original entries at most $i$, the row inequalities across adjacent columns are equivalent to $p_L+N_i^L\ge p_R+N_i^R$ for every $i$. In the complementary column the corresponding quantity is $C+i-(p+N_i)$. It obeys the required inequality in the reversed column order. This is a bijection and commutes with stretching. A determinant comparison passed in 4,640 small shape, alphabet and stretch cases.

For independent checks, [column transfer](column_transfer.py) groups runs of identical row ranges and uses all increasing column fillings as states. Within a run, the weak-order transfer matrix is $I+N$ with $N$ strictly triangular. A run of stretched width $n w$ requires the power $(I+N)^{nw-1}$, evaluated by the finite binomial expansion. Interfaces between distinct row ranges use their shared rows. This computes the same count as Jacobi–Trudi without determinants. It agreed on 6,840 counts and 1,641 product-cut checks for four and five letters.

### A two-component recurrence for height-two strips over four letters

Consider shapes with every column of height two. Cut at upward shifts of two or more and group identical consecutive columns into runs. Consecutive runs in an uncut component shift up by one row. The sole forbidden combination at such an interface is a last column $(3,4)$ on the left followed by a first column $(1,2)$ on the right.

A run of length $N$ has $P(N)=(N+1)(N+2)^2(N+3)/12$ fillings by the straight two-row formula. Pinning its first column at the minimum or its last column at the maximum gives $P(N-1)$ choices. Pinning both gives $P(N-2)$, which is zero when $N=1$. If $X,M$ count the previous prefixes ending away from, or at, the maximum, respectively, the next vector is

$$\begin{pmatrix}X'\\M'\end{pmatrix}=
\begin{pmatrix}
(N+1)(N+2)(2N+3)/6 & (N+1)^2\\
N(N+1)^2(N+2)/12 & N(N+1)(2N+1)/6
\end{pmatrix}\begin{pmatrix}X\\M\end{pmatrix}.$$

Start at $(1,0)$ and use $N=nw$ for each run of width $w$. The entries are the finite differences $P(N)-P(N-1)$, $P(N)-2P(N-1)+P(N-2)$, $P(N-1)$, and $P(N-1)-P(N-2)$ in row order. The degree of the total count after $m$ runs is $3m+1$, since $X$ and $M$ have degrees $3m$ and $3m+1$ with positive leading coefficients. This gives a four-letter analogue of the positive recurrence used in the proof for three letters. The proof below settles these components for arbitrary positive run widths. Every matrix entry has the factor $N+1$, so factoring those terms would reduce the degree of the recurrence from $3m+1$ to $2m+1$. For widths from two through five, the reduced numerators passed 2,814 exact checks through six runs. Width one obstructs this proof route. Already for one run of width one, the numerator of $12P(n)/(n+1)$ is $12-12t+8t^2-2t^3$, which has just one real root because its derivative is everywhere negative. The [height-two verifier](four_letters_height_two.py) checks the formula against both determinant and column counts, then tests numerators by exact Sturm counts.

### Proof for height-two components with all run widths at least three

Write the preceding matrix as $(N+1)L(N)^2$, where

$$L(N)=\begin{pmatrix}1+N/2&1\\N(N+2)/12&N/2\end{pmatrix}.$$

Use $\mathcal E$ to work with the interval $[-1,0]$ again, so each occurrence of $N=nw$ becomes $wD$. The invariant is that $u=\mathcal E(X)$ has degree $d$ and $v=\mathcal E(M)$ has degree $d+1$, with positive leading coefficients and root order

$$-1\le\beta_1\le\alpha_1\le\beta_2\le\cdots\le\alpha_d\le\beta_{d+1}=0,$$

where $\alpha_i$ are roots of $u$ and $\beta_i$ roots of $v$. Also $u(0)=1$. Prove preservation under strict ordering in the interior first, then take limits. The initial pair $(1,0)$ is the limit of $(1,\epsilon x)$ as $\epsilon\downarrow0$.

Put $b=w/2\ge3/2$. One application of $L(wD)$ sends $(u,v)$ to $(f+v,bDg)$ with $f=(1+bD)u$ and $g=f/3+v$. Write $P=f/u$ and $Q=v/u$. For any polynomial pair under the strict invariant,

$$Q(x)=c x+\sum_i c_i\frac{x}{x-\alpha_i},\quad c>0,\quad c_i>0.$$

This follows by matching negative residues at the $\alpha_i$ and the value at zero. Also

$$P(x)=1+b\left((d+1)x+\sum_i (1+\alpha_i)\frac{x}{x-\alpha_i}\right).$$

The identity follows from the logarithmic derivative of $u$. Both ratios are strictly increasing between poles, and their residues are negative. Moreover $(P+Q)(-1)=1-b+Q(-1)<0$ and $(P+Q)(0)=1$. Hence $f+v$ has one simple root in each interval separated by the $\alpha_i$ between $-1$ and $0$.

At a root $x$ of $f+v$, we have $Q=-P$. The product rule and $P=1+b(Du)/u$ give

$$\frac{3Dg}{u}=x(1+x)(P'+3Q')-\frac{2}{b}Q(Q+1).$$

This expression is negative when $Q$ lies outside $(-1,0)$, using $P',Q'>0$. When $-1<Q<0$, we have $0<P<1$. Set $s=-x$ and $r=(1-P)/b$. The logarithmic derivative yields

$$-x(1+x)P'=b\left((s-r)^2+r(1-r)+x^2(1+x)^2\sum_i\frac{1}{(x-\alpha_i)^2}\right).$$

The partial fractions of $Q$ give $xQ'-Q=-\sum_i c_i x^2/(x-\alpha_i)^2\le0$, so $-x(1+x)Q'\ge P(1-s)$. It follows that $-3Dg/u$ is at least

$$b(s-r)^2+br(1-r)+3P(1-s)-2Pr.$$

The minimum over real $s$ is $[(b-1)(1+2P)-P+7P^2/4]/b$, which is positive for $b\ge3/2$. This proves $Dg/u<0$ at all roots of $f+v$. Since $(f+v)'=u(P'+Q')$ there, $Dg$ has the opposite sign to the derivative. The signs at $-1$ give a root before the first root of $f+v$: $Dg(-1)=-g(-1)$ has the same sign as $u(-1)$ because $(g/u)(-1)=(1-b)/3+Q(-1)<0$. The sign changes in the intervening intervals and the root at zero give the entire required interlacing. Positive leading coefficients give the expected degrees $d+1,d+2$. This proves preservation by each of the two factors $L(wD)$.

The remaining common factor $1+wD$ also preserves the invariant. In fact $(1+wD)u/u$ is the same increasing partial fraction sum as $P$, with $b$ replaced by $w$. For $w>1$ it gives one root of $(1+wD)u$ in each interval between $-1$, the $\alpha_i$, and $0$. At any such root the transformed ratio $(1+wD)v/u$ equals $wx(1+x)Q'$, which is negative. Its sign at $-1$ equals that of $u(-1)$ and the factor $x$ in $D$ preserves the zero at $0$. The same sign argument gives interlacing. All these arguments extend from strict to weak inequalities by continuous perturbation of the ordered roots. Finally, $\mathcal E(X+M)=u+v$ is real-rooted in $[-1,0]$ by the invariant. Transforming back proves real-rootedness of the strip numerator. Product closure combines the components.

The same half-step interlacing lemma cannot simply be extended to width two for arbitrary interlaced inputs. Take $u=(1+2x)^8$ and $v=(841/4851)xu$, which satisfy the weak input ordering. At $x=-99/100$ the first output $f+v$ vanishes, $P=841/4900$, and $(f+v)'/u=P'+Q'>0$. The second output instead satisfies $3Dg/u=32304/300125>0$, the wrong sign for the proposed ordering. At width one even the first half-step from $(1,0)$ gives $1+x/2$, with a root outside $[-1,0]$. These are obstructions to proving preservation separately for each factor $L(wD)$. The full run includes both factors and the common factor $1+wD$.

### Extension to arbitrary run widths

The half-step obstruction is resolved by carrying a common factor and an endpoint inequality. After every complete run write the two transformed states as $(1+x)^j u$ and $(1+x)^j v$, where $u,v$ satisfy the interlacing order above, $u(-1)\ne0$, and $Q(-1)=v(-1)/u(-1)\le-1$. Let $m=j+1$. Inside the common factor the operator becomes

$$D_j=x(1+x)\frac{d}{dx}+mx.$$

For a first run of width one, the two states after extracting $(1+x)^2$ are $1+2x$ and $x(1+2x)$. For a first run of width two, after extracting $1+x$ they are $16x^2+12x+1$ and $2x(4x+1)(4x+3)$. Both have the required interlacing, with endpoint ratios $-1$ and $-6/5$. For a first run of width $w\ge3$, the wide-run proof applies from $(1,0)$. At $x=-1$ the entire matrix evaluates at $N=-w$. Its first column gives $Q(-1)=-w(w-1)/(2(2w-3))\le-1$ and $u(-1)\ne0$.

**The shifted half-step.** For $b=w/2$, assume $b\ge1/2$, $bm\ge1$, and the endpoint inequality. Use $f=(1+bD_j)u$, $g=f/3+v$, and $P=f/u$ as before. In the partial fractions for $P$, the coefficient of $x$ inside the parentheses is now $d+m$. In particular $P(-1)=1-bm$, so both $(f+v)/u$ and $g/u$ are negative at $-1$. The same interval argument gives the roots of $f+v$. At any such root the sign identity for $3D_j g/u$ remains valid because $P=1+bD_j u/u$.

For $-1<Q<0$ write $P=-Q$, $s=-x$, and $r=(1-P)/b$. Besides $-x(1+x)Q'\ge P(1-s)$, the partial fractions also give

$$Q'(x)\ \ge\ \frac{Q(x)-Q(-1)}{1+x},\qquad -x(1+x)Q'(x)\ge s(1-P).$$

For the first inequality, the linear term gives equality. For a pole to the right of $x$, its derivative is at least the corresponding secant slope because the distance to the pole decreases from $-1$ to $x$. For a pole to the left of $x$, the secant slope is negative. The second inequality uses the endpoint bound. The logarithmic derivative now gives

$$-x(1+x)P'=b\left(ms^2+r(1-2s)+x^2(1+x)^2\sum_i\frac{1}{(x-\alpha_i)^2}\right).$$

Consequently, using $bm\ge1$ and $b\ge1/2$, a lower bound for $-3D_jg/u$ is

$$s^2-2(1-P)s+(1-P)-4P(1-P)+3\max\{P(1-s),s(1-P)\}.$$

For $s\le P$ the expression decreases with $s$. For $s\ge P$ it increases. Its value at $s=P$ is $(1-2P)^2$. At equality the omitted sum of squares is strictly positive when $d\ge1$, as holds after the first run. Thus the required sign is strict in the strict-root case. For $Q\notin(-1,0)$ use $P',Q'>0$ directly. The endpoint signs of $D_jg$ and the signs at roots of $f+v$ give interlacing just as in the wide-run proof. Again, limits handle weak interlacing. When taking such limits, the inequality on $Q(-1)$ can be preserved by a scale factor on $v$ tending to one, since $u(-1)\ne0$.

The endpoint inequality is preserved by this half-step. At $x=-1$ the matrix evaluates at $N=-wm$. Writing $q=-Q(-1)\ge1$ and $B=wm\ge2$, its new ratio in absolute value is

$$\frac{B(B-2)/12+(B/2)q}{B/2-1+q}\ \ge\ 1.$$

The denominator is positive and the difference between numerator and denominator is $B(B-2)/12+(B/2-1)(q-1)\ge0$. The new $u(-1)$ is nonzero. When $wm>1$, the common multiplier $1+wD_j$ preserves the interlacing by the same sign argument as before and leaves the ratio unchanged, because it multiplies both endpoint values by $1-wm$.

**Inserting a common factor at an interior width-one run.** The only case excluded by $bm\ge1$ is $w=1,j=0$. All factors in a particular run commute as operators in $D$, so first apply $1+D$. Its identity

$$(1+D)h=(1+x)(h+xh')$$

creates the common factor $1+x$. On extracting it, the remaining operator $W h=h+xh'$ preserves the invariant. In fact $Wu/u=1+xu'/u$ is strictly increasing between the poles, positive at $-1$, and equal to one at zero. Its roots lie in the successive intervals to the right of the roots of $u$. At these roots, $Wv/u=xQ'<0$. At $-1$ the ratio $Wv/Wu=Q-Q'/(Wu/u)\le Q\le-1$, and $Wv(0)=0$. These signs give the claimed interlacing and preserve the endpoint inequality. Weak cases follow by the same limit. Now set $j=1$ and apply the two shifted half-steps, for which $bm=1$.

This covers every positive integer run width after any first run. Summing $u$ and $v$, restoring the common factor, and transforming back gives a real-rooted Ehrhart numerator. Cutting at larger upward shifts and applying product closure proves the conjecture **for all four-letter skew shapes whose occupied columns have height two**.

### Theorem for column heights one, $k-1$, and $k$

For every alphabet size $k$, the conjecture holds when every occupied column has height in $\{1,k-1,k\}$. The two-letter case is already proved above. For $k\ge3$, cut beside saturated columns and at the forced boundaries described earlier. In a remaining component, group identical column geometries. Two consecutive distinct runs must alternate between height one and height $k-1$. At a height-one to height-$(k-1)$ boundary, their bottoms coincide. In the reverse transition, their tops coincide. These facts follow from the monotonicity of both column boundaries and the requirement that the two runs share a row and do not admit a forced cut.

Each column geometry has $k$ possible fillings ordered as a chain. For height one, order by entry. For height $k-1$, order by decreasing missing letter. At either interface the only forbidden combination is the left maximum followed by the right minimum. At a shared bottom row this is the single entry $k$ versus a column missing $k$. At a shared top row it is a column missing $1$ versus the single entry $1$. Thus this component has the same two-state transfer as before, now with $P(N)=\binom{N+q}{q}$ for $q=k-1$. Its matrix is

$$\binom{N+q-2}{q-2}\begin{pmatrix}
1+N/(q-1) & 1\\
(N/q)(1+N/(q-1)) & N/(q-1)
\end{pmatrix}.$$

This follows by substituting the four finite differences of $P(N)$ from the height-two transfer. For the proof, retain the interlacing invariant after extracting a common factor $(1+x)^j$, with $m=j+1$, $u(-1)\ne0$, and $Q(-1)\le-1$.

First consider any factor $i+wD_j$. If $i<wm$, it preserves interlacing and the ratio at $-1$ by the common-multiplier argument. If $i=wm$, use

$$(i+wD_j)h=w(1+x)(mh+xh').$$

After extracting one more $1+x$, the operator $mh+xh'$ preserves interlacing by the same sign proof as for $W$ above, with the positive constant $m$ in place of $1$. The endpoint ratio can only decrease. In either case the reduced value of $u$ at $-1$ stays nonzero. To apply $\binom{N+q-2}{q-2}$, use its factors $N+i$ for $i=1,\ldots,q-2$ in increasing order. Before each factor $wm\ge i$. If equality holds, increasing $m$ by one gives $wm\ge i+1$ for the next factor. If the inequality is strict, integrality gives the same bound. At the end $wm\ge q-1$. The scalar factors can be applied first, since all entries in one run are polynomials in the same operator.

For the remaining matrix put $b=w/(q-1)$, $\theta=(q-1)/q$, $f=(1+bD_j)u$, and $g=\theta f+v$. The new pair is $(f+v,bD_jg)$. We have $bm\ge1$, and the two endpoint signs at $-1$ hold as before. At a root $x$ of $f+v$, the sign identity is

$$\frac{D_jg}{u}=x(1+x)(\theta P'+Q')-\frac{1-\theta}{b}Q(Q+1).$$

For $Q$ outside $(-1,0)$ this is negative. For $P=-Q\in(0,1)$ and $s=-x\in(0,1)$, use the two derivative bounds for $Q$ and the logarithmic-derivative bound for $P$. The coefficient $(1-\theta)/(b\theta)$ is $1/w\le1$, and $1/\theta\ge1$. Therefore

$$-\frac{D_jg}{\theta u}\ \ge\ (s-(1-P))^2+\max\{P(1-s),s(1-P)\}>0.$$

The sign argument gives interlacing, including weak inputs by limits. For the endpoint ratio, write $B=wm$ and $p=B/(q-1)\ge1$, and let $r=-Q(-1)\ge1$. The ratio in absolute value becomes

$$\frac{(B/q)(p-1)+pr}{p-1+r}\ge1,$$

with a nonzero denominator. Thus the full update preserves the invariant.

For the first run the two counting polynomials are $A=\binom{N+q-1}{q-1}$ and $(N/q)A$. Apply the increasing factors $N+i$ for $i=1,\ldots,q-1$ to the constant one. The scalar argument gives a reduced $u$ with real roots in $[-1,0]$, nonzero value at $-1$, and $wm\ge q$. The other reduced polynomial is $v=(w/q)D_j u$. This has the required interlacing by Rolle applied to $(1+x)^m u$, followed by the extra root at zero. Its endpoint ratio is $-wm/q\le-1$. The induction now starts for every first width. The final sum has a real-rooted numerator, and product closure combines the components. This also gives an independent proof for three letters. The [counting implementation](column_transfer.py) agreed with Jacobi–Trudi in 30,492 comparisons for alphabets three through nine, both starting heights, up to five runs of widths one through three, and stretches zero through five.

### A height-two transfer for arbitrary alphabet size

The neighboring-run constraint for two-cell columns is that the final top entry of the left run be at most the first bottom entry of the right run. For a run of length $N$, let $C_{u,v}(N)$ count rectangles whose bottom entries are at least $u$ and whose top entries are at most $v$. The two-path determinant gives

$$C_{u,v}(N)=\binom{N+v-1}{v-1}\binom{N+k-u}{k-u}-\binom{N+1+v-u}{v-u}\binom{N+k-2}{k-1},$$

with the second term zero when $v<u$. To obtain it, use east and north lattice paths with starts $(0,1),(-1,u)$ and ends $(N,v),(N-1,k)$. The horizontal steps record the entries of both rows. The offset of one column makes a violation of strict column order into an intersection. Swapping tails at the first intersection accounts for the subtracted term. Thus the matrix entry from previous last top entry $u$ to new last top entry $v$ is $C_{u,v}(N)-C_{u,v-1}(N)$. The [implementation](column_transfer.py) agreed with Jacobi–Trudi in 5,760 comparisons for alphabet sizes two through nine. This extends the exact transfer to arbitrary alphabet size in this family. A further exact search passed 3,492 cases for alphabet sizes five through ten, using two through six runs of widths one through three and identifying reversed run sequences. A general interlacing theorem for its larger state spaces remains open.

For this height-two transfer, merge previous top entries $1,2$ because either imposes the same restriction. Index rows and columns by $i,j=0,\ldots,r-1$ for $r=k-2$, so state zero is the merged state. The resulting matrix is $A B^{\mathsf T}-cL$, with

$$A_0=N+1,\quad A_i=\binom{N+i}{i+1}\ (i>0),\quad B_j=\binom{N+r-j}{r-j},\quad c=\binom{N+r}{r+1},$$

and $L_{ij}=\binom{N+i-j}{i-j}$ for $i\ge j$, zero otherwise. Its determinant has the closed form

$$\det(A B^{\mathsf T}-cL)=c^{r-1}\binom{N+2}{r+1}.$$

Indeed $L^{-1}$ acts by multiplying the coefficient series by $(1-z)^{N+1}$. The series for $A$, before truncating, is $((1-z)^{-N}-1)/z+1$, so that of $L^{-1}A$ is $((1-z)-(1-z)^{N+2})/z$. To compute $B^{\mathsf T}L^{-1}A$, multiply by $(1-z)^{-N-1}$, take the coefficient of $z^r$, and subtract the term of degree $r$ in $L^{-1}A$ because the vector stops at $r-1$. This yields $c-(-1)^r\binom{N+2}{r+1}$. The determinant lemma and $\det L=1$ give the claim. The computation is valid for integer $N\ge1$ and therefore also as a polynomial identity. It identifies the transfer degeneracies at short run lengths when the alphabet grows.

A separate sufficient criterion, magic positivity of $E(n)$ in the basis $n^i(n+1)^{d-i}$, fails already at $(2,2)/(1)$ with four letters. The exact count is $(n+1)^3(n+2)(2n+3)/6$. Its basis coefficients are $1,-5/6,1/6,0,0,0$, although $H(t)=1+14t+21t^2+4t^3$ is real-rooted. [Magic positivity criterion](https://www.symmetricfunctions.com/polytopes.htm#magicPositiveEhrhart)

### Thin strips of complementary heights

The same two-state count applies when runs alternate between heights $h$ and $k-h$ and any two neighboring runs share exactly one row. The shared row is the top of the left column and the bottom of the right column. Their heights sum to $k$, so the maximum possible entry at the left top is one more than the minimum possible entry at the right bottom. The comparison fails exactly when both bounds are attained. Attaining the left upper bound forces the left column to be the maximum $h$-element subset. Attaining the right lower bound forces the right column to be the minimum complement-sized subset. The sole forbidden interface is again maximum followed by minimum. Either run height gives the same rectangular counting polynomial

$$P(N)=\prod_{i=1}^h\prod_{j=1}^{k-h}\frac{N+i+j-1}{i+j-1}.$$

Use the four finite differences of this $P$ in the two-state transfer. If $r=h(k-h)$ and there are $m$ runs, the two state degrees are $m(r-1)$ and $m(r-1)+1$, by the positive leading coefficients in the differences. This recovers both strip theorems above. For the next case $h=2$, $s=k-2\ge3$, removing the common factors of $P(N),P(N-1),P(N-2)$ reduces their degrees to four regardless of $k$. Up to one common constant, the residual polynomials are

$$\begin{aligned}
P_0&=(N+s-1)(N+s)^2(N+s+1),\\
P_1&=N(N+1)(N+s-1)(N+s),\\
P_2&=(N-1)N^2(N+1).
\end{aligned}$$

Thus the next interlacing problem involves a two-state matrix with degree at most four, with a scalar factor made of consecutive linear factors. The [complementary-strip implementation](column_transfer.py) uses the unsimplified transfer and passed 2,430 additional root counts for alphabets five through ten, widths one through three, two to five runs, and dimension at most 92. The next theorem proves real-rootedness for heights two and $k-2$ once every run is at least $k-3$ columns wide.

### Theorem for complementary heights two and $k-2$ with run widths at least $k-3$

Let $s=k-2\ge3$. For a thin strip with complementary heights $2,s$, whose neighboring runs share one row, assume each run width $w$ is at least $s-1$. Its Ehrhart numerator is real-rooted. The case $s=2$ was proved above for all widths.

**Paired shifts.** Write $N=wD_j$ and $p=wm$, with $m=j+1$. Suppose $h$ and $g$ have equal degree and positive leading coefficients, with roots in $[-1,0]$ ordered $h_1\le g_1\le h_2\le g_2\le\cdots$. If $0\le b<a\le p$ and $a-b\le w$, this ordering is preserved by $(h,g)\mapsto((N+a)h,(N+b)g)$. For strict interior roots, $R=h/g$ has the form $c+\sum_i c_i/(x+p_i)$, with $c,c_i>0$ and $0<p_i<1$, and $R(-1)>0$. At a negative root of $(N+b)g$, put $t=-x$ and $e=1-t$. There

$$\frac{(N+a)h}{g}=(a-b)R+w x(1+x)R'.$$

For $p_i>t$ the contribution of the $i$th term is positive. For $p_i<t$, it is bounded below by $-(a-b)c_i/(1-p_i)$. To see this, set $y=e/(t-p_i)$. Multiplying the negative of the contribution, divided by $c_i$, by $1-p_i$ gives $(1+y)[a-b-wty]\le a-b$, since $t(1+y)\ge1$ and $a-b\le w$. Thus the displayed ratio is positive. At each pole of $(Ng)/g$ the residue is negative, and the quotient is increasing between poles. The roots of $(N+b)g$ are one in each successive gap starting at $-1$, with the last at zero if $b=0$. Their alternating signs in $(N+a)h$, and the sign $(a-p)h(-1)$ at $-1$, give the required interlacing. If $a=p$, use the root at $-1$. Approximation of ordered roots gives the weak case, including identical inputs.

**Residual transfer.** Extract the scalar factor of the rectangular polynomial and its two shifts described above. Its linear factors have shifts $1,\ldots,s-1$, with repeat factors at $2,\ldots,s-2$. The increasing scalar-factor argument ensures $p\ge s$ after applying them. Put $R_i=P_i$ for the three residual quartics and let $T$ be the matrix of their differences, in the order of the two-state transfer. Its factorization is

$$T=2s^2\,\mathcal T L,\qquad L=
\begin{pmatrix}1+N/s & 1\\(N/(2s))(1+N/s)&N/s\end{pmatrix}.$$

Here $\mathcal T$ sends $(u,v)$ to $(H-G,G)$, where

$$\begin{aligned}
h&=\frac{s+1}{2s}u+v,&g&=\frac{s-1}{2s}u+v,\\
H&=(N+s)(N+s-1)h,&G&=N(N+1)g.
\end{aligned}$$

The factorization follows by multiplication, using $(N+s)(N+s-1)-N(N+1)=(s-1)(s+2N)$. For $L$, use the shifted half-step argument with $b=w/s$ and $g=f/2+v$ in the sign calculation. The assumption $p\ge s$ gives $bm\ge1$. At a root of $f+v$ with $P=-Q\in(0,1)$, the two bounds on $Q'$ give a lower bound for $-2D_jg/u$ of

$$(t-(1-P))^2+(1-s/w)P(1-P)+2\max\{P(1-t),t(1-P)\}>0.$$

Indeed the maximum is at least $P(1-P)$ and $s/w<3$. The endpoint ratio bound is preserved by the same fraction calculation as for the extreme-height theorem, with bottom-left parameter $1/2$. Therefore $(u,v)$ after $L$ still satisfies the invariant.

Now $h$ and $g$ in $\mathcal T$ have roots ordered with $h$ on the left because $u$ interlaces $v$ and $h$ has the larger coefficient of $u$. Apply paired shifts first with $(a,b)=(s,1)$ and then with $(a,b)=(s-1,0)$. Both differences are $s-1\le w$. Thus $H$ is on the left of $G$ in their interlacing order. The two leading terms agree, since $h-g=u/s$ has smaller degree. It follows by the signs at the roots of $G$ that $H-G$ interlaces $G$ with degree one lower. The degree is preserved under weak limits, since the expression $(N+s)(N+s-1)u/s+(s-1)(s+2N)g$ for $H-G$ has positive leading coefficient. The endpoint ratio for the full residual follows directly by evaluating $T$ at $N=-p$: its first column has $A\le0,C\ge0$, and its second has $B>0,D<0$ with $B=A-D$. Thus $r=-Q(-1)\ge1$ becomes $(C+|D|r)/(|A|+Br)\ge1$, and the new reduced first state is nonzero at $-1$.

**Initialization.** In the first run, $X=P(N)-P(N-1)$ and $M=P(N-1)$. Their common scalar factor $P(N-1)/(N(N+1))$ has shifts $1,\ldots,s$ and repeats at $2,\ldots,s-1$. Apply these in order to one to obtain a reduced real-rooted polynomial $f$, with $p\ge s+1$ and $f(-1)\ne0$. The reduced states are $2s(N+\alpha)f$ and $N(N+1)f$, with $\alpha=(s+1)/2$. At a root $x$ of $(N+\alpha)f$, write $l=Nf/f=-\alpha$ and $t=-x$. The logarithmic derivative gives

$$-w x(1+x)l'\ge w[p(t+l/p)^2-l-l^2/p]\ge w\alpha(1-\alpha/p).$$

Hence $N(N+1)f/f\le\alpha(\alpha-1)-w\alpha(1-\alpha/p)\le0$, since $w\ge2(\alpha-1)$ and $p\ge2\alpha$. Strict inequalities can be obtained by slightly increasing $w$ in these operators with $f,m$ fixed and then taking a limit. The endpoint signs and the root at zero give the required interlacing. The endpoint ratio in absolute value is $p(p-1)/(s(2p-s-1))\ge1$, since the numerator minus the denominator equals $(p-s)(p-s-1)$. The first state is nonzero at $-1$. This starts the induction and proves the theorem.

**Obstruction at smaller widths.** For $s=4,w=1,m=4$, the reduced input $u=1,v=x$ satisfies the endpoint and interlacing invariant, but the full residual fails to preserve interlacing on this larger class of abstract states. Up to a positive common factor, the outputs are $15(2x+1)(11x^2+11x+2)$ and $5x(63x^3+93x^2+41x+5)$. The first has a root below $-3/4$. The cubic factor of the second is increasing on $(-\infty,-3/4]$ and has value $-1/64$ at the endpoint, so the second has no root there. This rules out extending the residual proof to all widths using only that invariant. The failure persists at the reduced degree reached after a physical first run. For the same $s,w,m$, take $u=(1+3x)^3$ and $v=xu$. For $(A,B)=s\mathcal T L(u,v)$, the exact value of $A B'-B A'$ at $x=-87/100$ is $-731483174160322585593/39062500000000000000$. Thus a lower bound on the reduced degree alone does not repair the invariant. A separate exact grid check found no negative Wronskian from actual strip states in 2,456 cases for $s=3$ through $9$, two through five runs, and widths one through three with a narrow run. This leaves open whether actual strip states satisfy stronger constraints.

## Varying the widths of column runs

The [wide-run notes](WIDE_RUNS.md) derive the leading polynomial in a single width and an exact codegree cutoff for any skew shape. They give verified five-letter examples with unbounded widths, a proof for all shapes with at most three nonempty rows over four through seven letters, a proof for all two-row shapes over six through ten letters, and a column-transfer proof of eventual real-rootedness when all runs in a fixed geometry become wide.

## High-dimensional counterexample searches

[Search extensions](SEARCH_EXTENSIONS.md) give exact coefficient tests at either end of the numerator, plus a large-alphabet limit that can transfer a certified obstruction to arbitrarily large finite alphabets.

## Search results and reproduction

There were 32,078 passing pairs of shape and alphabet in the exact scan of connected nonstraight inputs through outer size 17 and alphabet size 8. The search enumerated all such shapes with nonempty tableau polytopes and normalized the inner partition to end in zero. The extra search at outer sizes 18 through 21 omitted saturated columns and checked another 98,209 instances. No counterexample appeared in those ranges. A separate seeded scan with larger, irregular row lengths and alphabets up to nine passed 1,514 exact checks. The targeted scan for alphabets nine and ten through outer size 13 passed 1,927 exact checks after excluding saturated columns and product cuts. The height-two scan passed 2,814 exact checks through six runs of widths one through four, identifying reversed run sequences. The certified scan for alphabets 11 through 16 and outer size through 12 passed 3,468 checks after excluding saturated columns and forced cuts. Another seeded irregular-shape scan passed 4,592 checks, with alphabets up to 18 and counting dimension at most 75. The scan at outer sizes 22 through 24 and alphabets four through six, after excluding saturated columns and forced cuts, passed 71,372 checks. A further scan at outer sizes four through twelve and alphabets 17 through 24, with the same exclusions, passed 4,624 checks.

```sh
python3 -B search.py --last-size 17 --max-alphabet 8
python3 -B search.py --first-size 18 --last-size 21 --max-alphabet 8 --skip-saturated
python3 -B search.py --last-size 13 --min-alphabet 9 --max-alphabet 10 --skip-saturated --skip-product-cuts
python3 -B verify.py 3,2 1 3
python3 -B two_rows_three_letters.py
uv run --with python-flint python -B two_rows_symbolic.py --alphabet 4 --threshold 2
uv run --with python-flint python -B two_rows_symbolic.py --alphabet 5 --threshold 4
uv run --with python-flint python -B search.py --last-size 12 --min-alphabet 11 --max-alphabet 16 --skip-saturated --skip-product-cuts --flint
uv run --with python-flint python -B search.py --first-size 22 --last-size 24 --min-alphabet 4 --max-alphabet 6 --skip-saturated --skip-product-cuts --flint
uv run --with python-flint python -B search.py --first-size 4 --last-size 12 --min-alphabet 17 --max-alphabet 24 --skip-saturated --skip-product-cuts --flint
uv run --with python-flint python -B verify_complementary_interlacing.py
python3 -B three_letters.py --interlacing-through 13
python3 -B column_transfer.py --alphabet 4
python3 -B four_letters_height_two.py --max-runs 6 --max-width 4
```

The search uses integer Jacobi–Trudi determinants, exact numerator coefficients, and integer Sturm chains. `verify.py` independently counts chains of horizontal strips and reconstructs the denominator exponent by finite differences. These verifiers need only Python’s standard library. The original three-letter symbolic certificate and optional prefix interlacing check use SymPy. The four-letter symbolic certificate uses python-flint. The accelerated search uses FLINT’s certified complex root balls and falls back to the integer Sturm count when it cannot classify a ball as real or nonreal. Both counts agreed on 400 test polynomials, including repeated roots. [FLINT root certification](https://flintlib.org/doc/tutorials/numerics/polynomial-roots.html)
