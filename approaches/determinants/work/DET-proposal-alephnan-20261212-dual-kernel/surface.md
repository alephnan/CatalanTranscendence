# A finite trial for the four components

We adapt the interpolation and checker of [DET-20261212.double-controls][old] at
`1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580` (unreviewed) to four components with the terminal orders of [the mixed minors](analytic.md). The [energy lemma](energy.md) reduces the analytic estimate to finding weights. For the [four regular components](analytic.md) we give one set by interpolation from [a list of integers](trial.txt). Everything below is an upper bound. In particular the finite calculation does not need to find an energy minimizer.

## 1. Interpolation of flags

Use a complex vector space of dimension four whose elements are component functionals. A weighted flag is a basis with nondecreasing real weights $\lambda_i$. Identify presentations with the same weights and the same spans up to each strict gap. In a basis adapted to the flag, an element has weight the largest weight occurring with nonzero coefficient, with $-\infty$ for zero. The vectors of weight at most a given number recover the flag.

Any two flags $x,y$ have a common adapted basis, in possibly different orders. Indeed refine to two full flags $E_i,F_j$. In the array of intersections $E_i\cap F_j$ choose a complement to the sum of the two preceding neighbors. By induction these complements give direct sum decompositions of all intersections. Their dimensions have every row and column sum one. In the resulting basis, put
$$
       d(x,y)^2=\sum_i(\lambda_i-\mu_i)^2,\qquad
       x_s=[x,y]_s:\quad (1-s)\lambda_i+s\mu_i,\quad 0\le s\le1 .
$$
Here the two weights are on the same vector, without sorting them independently. These definitions are intrinsic. For the distance one can merge rows and columns of the dimension array at ties. For the interpolated flag, each sublevel space is the sum of all two-flag intersections whose combined level is at most the threshold. Jointly reordering the basis is harmless.

We give the distance estimates needed for interpolation. For a subspace $S$ define $l_S(x)$ as the sum of its induced weights, counting each level with the dimension increment of its intersection with $S$. In any fixed basis in which $x$ is diagonal, $l_S$ is the maximum of sums of weights over the nonzero maximal minors of a basis of $S$. Indeed eliminate with the largest weights first. For any other independent column choice, the number of columns above each threshold is bounded by the rank of the projection to those columns, which the greedy choice attains. Thus $l_S$ is convex on any such diagonal coordinate space. The pairing $\langle z,x\rangle$ given by the sum of products in a common basis is concave in $x$ there. For weights $\eta_i$ of $z$ in increasing order and its flag $F_i$, it equals
$$
          \eta_4\sum_i\lambda_i-\sum_{i=1}^3(\eta_{i+1}-\eta_i)l_{F_i}(x).
$$
Consequently
$$
     d(z,x_s)^2\le (1-s)d(z,x)^2+s d(z,y)^2-s(1-s)d(x,y)^2.           \tag{S1}
$$
The left side is nonnegative. Choosing $s=d(z,x)/(d(z,x)+d(z,y))$ gives the triangle inequality when both distances are positive. Distance zero is exactly the stated identification, by the common basis. The segments have constant speed in this metric. Applying (S1) first with $z=[x,w]_s$ and then to $d(y,[x,w]_s)^2$ gives
$d([x,y]_s,[x,w]_s)\le s\,d(y,w)$. By the triangle inequality,
$$
              d([x,y]_s,[z,w]_s)\le(1-s)d(x,z)+s d(y,w).             \tag{S2}
$$

Given flags $a,b,c,d_*$ at the lower left, lower right, upper left and upper right corners of a rectangle of width $l$ and height $h$, interpolate first across the two horizontal edges, then between them vertically. By (S2) and convexity of the square the integral of the squared gradient of the four ordered weights is at most
$$
 \frac h{2l}\left(d(a,b)^2+d(c,d_*)^2\right)
   +\frac l{2h}\left(d(a,c)^2+d(b,d_*)^2\right).                    \tag{S3}
$$
Indeed the horizontal speed is bounded by the linear interpolation of the lower and upper speeds, and the vertical speed by that of the two side speeds. The distance bounds the Euclidean difference of sorted lists by the rearrangement inequality. These statements also follow on the finitely many pieces on which the ordered weights are bilinear. There are finitely many such pieces because the horizontal flags change only at level crossings, and in each resulting interval the common basis for vertical interpolation can be fixed. This description proves local Lipschitz continuity of the weights and constancy of each subspace wherever its gap stays open in a fixed flat chart. For the latter statement, at a limit where the gap is positive the subspace must agree by continuity, since only finitely many flags occur. Two adjacent rectangles have the same restriction to a shared edge.

**Bilinear correction.** Suppose the four vertices together use at most two distinct ordered bases. Then there are at most two full flags on the cell. Use a single joint basis for them, permuting all weight vectors into the order of that basis. In these coordinates the interpolation is simply bilinear. Write $a,b,c,d_*$ also for the weight vectors in this common order. On such a cell subtract from (S3) the amount
$$
        \frac16\left(\frac hl+\frac lh\right)\|a-b-c+d_*\|^2 .       \tag{S3a}
$$
Indeed $\int_0^1\|(1-s)v+sw\|^2ds=(\|v\|^2+\|w\|^2)/2-\|v-w\|^2/6$. Apply this to each derivative. Sorting within the cell preserves the sum of squared gradients almost everywhere. The relative permutation is important when the two flags differ.

## 2. Real intervals and their boundary requirements

Work in the upper $z$ half-plane in [the flat components (M2)](analytic.md). Use conjugate flags in the lower half-plane. For the subspaces to agree by continuation across a real interval, the flag in the upper basis must be invariant under the following antilinear transformation. Conjugate the coefficients and make the indicated substitutions, leaving other components unchanged. These follow from (M3), expressing the lower values in upper components.

| Side | Real interval | Substitutions |
| --- | --- | --- |
| 0 | $(-1,0)$ | $p\mapsto-p$ |
| 1 | $(0,1)$ | $p\mapsto-p,\ v\mapsto v-2iu$ |
| 2 | $(-\infty,-1)$ | $u\mapsto u+2ip$ |
| 3 | $(1,\infty)$ | $u\mapsto u-2ip+3iD$ |

The transformations preserve intersections and dimensions, hence distances and segments. Thus checking the vertices on each such edge suffices.

## 3. Conformal coordinates

Map the upper half-plane to the unit square by
$$
 \zeta(z)=\frac1I\int_0^z\frac{dx}{\sqrt{x(1-x^2)}},
 \qquad I=\int_0^1\frac{dx}{\sqrt{x(1-x^2)}},
$$
with positive derivative on $(0,1)$. The four boundary points $0,1,\infty,-1$ map to $0,1,1+i,i$. This follows by continuation of the derivative and substitution $x\mapsto 1/x$ on the exterior rays. The boundary is traversed once without overlaps, so the argument principle gives the conformal bijection. The integrable endpoint singularities give continuous extension, including at infinity.

Divide the square into four squares of side $1/2$. In the small square at the origin use coordinates
$$
 \zeta=\frac1{2J}\int_0^\omega\frac{dx}{\sqrt{1+x^4}},
 \qquad \omega=e^{-s+i\theta},\qquad
   0\le s<\infty,\quad 0\le\theta\le\pi/2,\qquad
 J=\int_0^1\frac{dx}{\sqrt{1+x^4}} .
$$
Indeed the axes map to sides of length $1/2$. On the unit arc the derivative in $\theta$ is positive imaginary until $\pi/4$, then negative real. Reflection about the diagonal and the argument principle give the stated square. Substitution $x=y^2$ in $I$, then $y=\sqrt{2}x/\sqrt{1+x^4}$, gives $I=2\sqrt2 J$.

Use the same coordinates reflected in the horizontal or vertical midlines for the other three squares. Number the strips $j=0,1,2,3$ at the corners with $z=0,\infty,1,-1$, respectively. At $\theta=0$ their real sides are numbered $(1,2,1,2)$ and at $\theta=\pi/2$ they are $(0,3,3,0)$. At $s=0$ match equal $\theta$, pairing strips $(0,2),(1,3)$ below $\pi/4$ and $(0,3),(1,2)$ above $\pi/4$. All four meet at $\pi/4$. There are no frame changes on those interior seams. The Dirichlet integral is unchanged by these conformal and reflected coordinates, by the chain rule. Near the common center the inverse strip coordinate has vanishing derivative of order one from the square root in the integral, so a Lipschitz interpolant remains locally Lipschitz there.

For the coordinate $\xi$ at each corresponding $t$ point, so $\xi=z$ at the first corner, $\xi=1/z$ at the second and $\xi=1/z\mp1$ at the others, one has
$$
           \log|\xi|=-2s+\log C_j+o(1),
            \qquad C_0=C_1=1/2,\quad C_2=C_3=1.                     \tag{S4}
$$
Indeed the original square integral has leading modulus $2|\xi|^{1/2}/I$ at the first two corners and $\sqrt 2|\xi|^{1/2}/I$ at the other two. The small-square integral has leading modulus $|\omega|/(2J)$. The regular part in (S4) is smooth across the corner in the local $\xi$ chart. Locally $\omega$ or its conjugate is a constant times $\sqrt{\xi}$ times a holomorphic unit, by the odd series of both maps in the respective square roots and reflection across the real edges.

## 4. End values and the discrete objective

We work with centered weights per $n=58N$. Write $\operatorname{ctr}(a)=a-(\sum_i a_i/4){\bf1}$. At the end $s=T_j$ of each finite strip the flag $x_j$ is constant in $\theta$, with centered ordered weights $w_j$. In the table put $C=p-D$. Entries between parentheses have equal weights. The fourth column gives the negatives of the local orders $d_{ai}$ of (E3), up to common shifts of $-3,0,3,0$ in strips $0,1,2,3$. Define $s_j$ to be that column centered and divided by $58$.

| $j$ | $z$ | Terminal ordered basis | Raw entries |
| ---: | ---: | --- | --- |
| 0 | $0$ | $u,v,(p,D)$ | $(0,9,78,78)$ |
| 1 | $\infty$ | $v,C,p,u$ | $(-70,-70,-22,0)$ |
| 2 | $1$ | $(p,D),u,v$ | $(-3,-3,0,3)$ |
| 3 | $-1$ | $v,(u,p),D$ | $(0,0,0,0)$ |

At each strict gap these flags have the same initial subspaces as [the regular frames (M4)–(M5)](analytic.md). At $z=0$ replace $v$ by $v-Tu$ and $p$ by $P$. At $z=\infty$ replace $p$ by $P$ and $u$ by $U$, since $D=p-C$ and the lower span already contains $p,C$. At $z=1$ the low spans of sizes 2 and 3 are those of $P,D$ and $P,D,U$ respectively. At $z=-1$ use (M5) in place of the tied pair. These replacements use equality of strict-gap subspaces on punctured neighborhoods. The regular charts themselves are holomorphic and invertible at the points. The end values extend for $s\ge T_j$ with these same flags and weights
$$
                            w_j+2(s-T_j)s_j .
$$
The raw entries are nondecreasing and agree at every required tie, so this keeps all strict gaps and does not split a tie.

The objective is
$$
  \frac1{2\pi}\sum_{\rm cells}\text{bound (S3) with (S3a) when applicable}
             +\sum_{j=0}^3
        \left[\left(T_j-\tfrac12\log C_j\right)\|s_j\|^2-s_j\cdot w_j\right].
                                                                        \tag{S5}
$$
To check this, restore the uncentered weights by multiplying by $58$ and adding the trace (E1) divided by four to every component. The latter contributes zero as in (E3). Before this multiplication, the centered slopes at a mark in (E4) are $-s_j$ and the regular parts are $w_j+(\log C_j-2T_j)s_j$ by (S4). The upper and lower halves contribute equally. Integrating from $T_j$ to $s=S$ gives $(S-T_j)\|s_j\|^2$ after both halves and the factor $1/(4\pi)$. Adding the endpoint and divergent terms in (E4), with $\log\epsilon=\log C_j-2S+o(1)$, gives the displayed end term. The $o(1)$ is uniform in angle, so the change from a coordinate circle costs $o(1)$. There is no singular term at $-1$.

## 5. Smooth approximation

We explain why one can use (S5) with the smooth energy lemma. Keep the prescribed end formulas in smaller punctured neighborhoods, where the regular parts already extend smoothly. On the remaining compact set the ordered weights are Lipschitz. Their nonnegative successive gaps determine the lists with the prescribed trace. Wherever a gap is positive the corresponding subspace is locally constant in flat components, by §1, including across seams by §2. Around exceptional points use the regular charts just described. We may approximate these lists with the same trace in the Dirichlet integral, retaining a gap only where its original subspace is defined.

Here are details of the approximation. For each gap $g$ use $(g-\epsilon)_+$ on the compact region. The gradients converge in squared integral as $\epsilon\downarrow0$ since the gradient vanishes almost everywhere on a level set of a Lipschitz function. In the present finite pieces this also follows directly from the piecewise smooth description. Approximate this truncation by a nonnegative smooth function with support compactly inside $\{g>0\}$ in the region under consideration. One can use a finite cover by coordinate disks, a nonnegative smooth partition and convolution with a smaller-radius nonnegative bump. Ordinary translation continuity of square-integrable functions applied to the function and its piecewise gradients proves convergence in first-order squared norm. Equivalently integrate on the pieces and let thin neighborhoods of the boundaries shrink, using the uniform Lipschitz bounds. The convolutions for a fixed radius can in turn be replaced in $C^2$ by finite positive Riemann sums of translates of the bump. Use bumps of the form $\exp(-1/(1-|x|^2))$ inside the unit disk, zero outside, with dilations and translations. They and their finite positive sums and products satisfy (E2), by differentiation and the exponential factor. In an end collar each gap is either identically zero or bounded below by a positive constant. Join to the original gaps there by a smooth partition, leaving them unchanged near the endpoint. The approximation may be taken uniformly close as well, so the positive gaps in the transition collar stay bounded below. This supplies (E2) wherever needed.

Choose the approximations so that on the compact set a slightly enlarged neighborhood of the support of each new gap lies inside the old positive set. A small disk about each point can then use one holomorphic frame compatible with all the subspaces needed there. In flat charts take a basis of the nested spaces, which on the disk are fixed. This is possible by taking the disk small enough that every gap whose new support meets it has its original gap positive throughout the disk. In the regular end charts take the basis just identified. A finite subcover and smaller charts give the hypotheses of [the energy lemma, §1](energy.md). The new lists converge in first-order squared norm on the compact region by the linear dependence on gaps and trace. Thus (E4) has upper limit bounded by $58^2$ times (S5). We can first fix the smoothing, take the determinant limsup, then let the smoothing error tend to zero.

## 6. Checking the integers

Run `python3 -B surface.py`. The [checker](surface.py) reads [trial.txt](trial.txt), with one line per distinct vertex. The lines are in order of first use, first by strip, then by increasing time index, then by increasing angle index, with the identifications of §3 and a single terminal vertex for each strip. A letter names an ordered basis from `CODES`. Lower-case letters in that table index `ROWS` from `a`, in the component order $p,D,u,v$. The other four entries on a line are differences of integers from the preceding line, starting at zero. Divide the accumulated integers by $10^6$ and center the resulting vector. The checker uses a common denominator $4\cdot10^6$.

The time and angle units are $\pi/(2\cdot10^9)$. Use `TIMES` through index $40,40,64,40$ in the four strips. Use `ANGLES` shifted by $5\cdot10^8$ to put the first angle at zero. The checker needs just angle differences. The vertex values arose from relaxation of the squared distances with the linear end terms, followed by solving a quadratic problem with flags held fixed and further relaxation. The rounded integers, independent of that search, suffice.

The checker computes the relative permutation by rank in $\mathbb Q(i)$ using Gaussian integer elimination. Each new row of the second flag first belongs to the preceding rows plus the first $i$ rows of the first flag at its paired increment $i$. It checks all side invariances, end flags, required ties and ordering. It accumulates (S3) with (S3a) by rational interval lengths, using $\pi>3.14159265358$ in the integral and upper bounds for $\pi,\log2$ in the end terms. The enclosures follow from the alternating arctangent series in $\pi=16\arctan(1/5)-4\arctan(1/239)$ and the positive series for $2\operatorname{atanh}(1/3)$. The first identity follows by the tangent addition formula with the angle in $(0,\pi)$.

For the 6,009 distinct vertices, 5,888 cells and 15 ordered bases, the integral term is at most $13.02362283$ and the sum of the end terms at most $-15.22695097$. In particular (S5) is **below $-2.203328$**. The upper bound, including the factor $58^2$ for $E(U)$, can therefore be retained for sufficiently close smoothings.

## 7. The ordinary evaluation circles

Use the circles $|t|=2$ and $|t|=1/2$. We verify that the centered weights **per $n$** on both circles lie strictly between $-3.4$ and $2.1$.

Put $A(z)=2z/(1-z^2)$. In the first square the maps of §3 give $\omega^2=A(z)$. Indeed substituting $\omega=\sqrt{A(z)}$ near the first corner on the positive real axis gives
$$
   \frac{d\omega}{\sqrt{1+\omega^4}}
          =\frac{dz}{\sqrt{2z(1-z^2)}} ,
$$
so the identity holds throughout by continuation. The two midline reflections in $z$ are
$$
       z\longmapsto\frac{1-\bar z}{1+\bar z},
       \qquad z\longmapsto-\frac{1+\bar z}{1-\bar z}.
$$
They have the required actions on the four corners, which determine the antiholomorphic automorphisms. Both send $A$ to $1/\bar A$. Hence on all the strips $s=\tfrac12|\log|A(z)||$. At the stated radii $4/5\le|A(z)|\le4/3$ and $s<0.15$, using $1+0.3+0.3^2/2>4/3$.

The checker bounds the extremes at all corners of every cell meeting $s\le0.15$. The lower bound on $\pi$ tests the left endpoint of each preceding time interval, including all possible right endpoints. Along each segment of §1 the maximum weight is convex and the minimum concave, by using a common basis. Applying this twice gives the bounds on the whole cell. The strict inequalities survive sufficiently close smoothings as in §5.

The trace from (E1) restores the following common addition to each weight per $n$,
$$
              c(t)=\frac{162\log|t|+15\log|1-t|}{232}.             \tag{S6}
$$
In particular [the energy lemma](energy.md) with $r=4$ permits the uniform estimates
$$
 \begin{aligned}
 L_3(t)/58 &\le 3.4 + 3c(t)  &&(|t|=1/2),\\
 L_1(t)/58 &\le 2.1 + c(t)   &&(|t|=2).
 \end{aligned}                                                       \tag{S7}
$$
The first follows by subtracting the least centered weight from the centered sum zero.

[old]: https://github.com/alephnan/CatalanTranscendence/blob/1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/surface.md
