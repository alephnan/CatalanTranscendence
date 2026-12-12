# A finite trial for the five components

The [energy lemma](../energy.md) reduces the analytic estimate to finding weights. For the [five regular components](matrix.md) we give a system for each real $\kappa\ne0$ using one [list of integers](trial.txt). This adapts the [trial proof in #185][base] to new terminal data and a refined grid with the bilinear correction for two flags and a quadratic correction for one flag. Everything below is an upper bound. In particular the finite calculation does not need to find an energy minimizer.

## 1. Interpolation of flags

Use a complex vector space of dimension five whose elements are component functionals. A weighted flag is a basis with nondecreasing real weights $\lambda_i$. Identify presentations with the same weights and the same spans up to each strict gap. In a basis adapted to the flag, an element has weight the largest weight occurring with nonzero coefficient, with $-\infty$ for zero. The vectors of weight at most a given number recover the flag.

Any two flags $x,y$ have a common adapted basis, in possibly different orders. Indeed refine to two full flags $E_i,F_j$. In the array of intersections $E_i\cap F_j$ choose a complement to the sum of the two preceding neighbors. By induction these complements give direct sum decompositions of all intersections. Their dimensions have every row and column sum one. In the resulting basis, put
$$
       d(x,y)^2=\sum_i(\lambda_i-\mu_i)^2,\qquad
       x_s=[x,y]_s:\quad (1-s)\lambda_i+s\mu_i,\quad 0\le s\le1 .
$$
Here the two weights are on the same vector, without sorting them independently. These definitions are intrinsic. For the distance one can merge rows and columns of the dimension array at ties. For the interpolated flag, each sublevel space is the sum of all two-flag intersections whose combined level is at most the threshold. Jointly reordering the basis is harmless.

We give the distance estimates needed for interpolation. For a subspace $S$ define $l_S(x)$ as the sum of its induced weights, counting each level with the dimension increment of its intersection with $S$. In any fixed basis in which $x$ is diagonal, $l_S$ is the maximum of sums of weights over the nonzero maximal minors of a basis of $S$. Indeed eliminate with the largest weights first. For any other independent column choice, the number of columns above each threshold is bounded by the rank of the projection to those columns, which the greedy choice attains. Thus $l_S$ is convex on any such diagonal coordinate space. The pairing $\langle z,x\rangle$ given by the sum of products in a common basis is concave in $x$ there. For weights $\eta_i$ of $z$ in increasing order and its flag $F_i$, it equals
$$
          \eta_5\sum_i\lambda_i-\sum_{i=1}^4(\eta_{i+1}-\eta_i)l_{F_i}(x).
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

Given flags $a,b,c,d_*$ at the lower left, lower right, upper left and upper right corners of a rectangle of width $l$ and height $h$, interpolate first across the two horizontal edges, then between them vertically. By (S2) and convexity of the square the integral of the squared gradient of the five ordered weights is at most
$$
 \frac h{2l}\left(d(a,b)^2+d(c,d_*)^2\right)
   +\frac l{2h}\left(d(a,c)^2+d(b,d_*)^2\right).                    \tag{S3}
$$
Indeed the horizontal speed is bounded by the linear interpolation of the lower and upper speeds, and the vertical speed by that of the two side speeds. The distance bounds the Euclidean difference of sorted lists by the rearrangement inequality. These statements also follow on the finitely many pieces on which the ordered weights are bilinear. There are finitely many such pieces because the horizontal flags change only at level crossings, and in each resulting interval the common basis for vertical interpolation can be fixed. This description proves local Lipschitz continuity of the weights and constancy of each subspace wherever its gap stays open in a fixed flat chart. For the latter statement, at a limit where the gap is positive the subspace must agree by continuity, since only finitely many flags occur. Two adjacent rectangles have the same restriction to a shared edge.

**Bilinear correction.** Suppose the four vertices together use at most two distinct ordered bases. Then there are at most two full flags on the cell. Use a single joint basis for them, permuting all weight vectors into the order of that basis. In these coordinates the interpolation is simply bilinear. Write $a,b,c,d_*$ also for the weight vectors in this common order. For every cell with at most two codes subtract from (S3) the amount
$$
        \frac16\left(\frac hl+\frac lh\right)\|a-b-c+d_*\|^2 .       \tag{S3a}
$$
Indeed $\int_0^1\|(1-s)v+sw\|^2ds=(\|v\|^2+\|w\|^2)/2-\|v-w\|^2/6$. Apply this to each derivative. Sorting within the cell preserves the sum of squared gradients almost everywhere. The relative permutation is important when the two flags differ.

## 2. Real intervals and their boundary requirements

Work in the upper $z$ half-plane in [the flat components (M2)](matrix.md), for fixed nonzero real $\kappa$. Use conjugate flags in the lower half-plane. For the subspaces to agree by continuation across a real interval, the flag in the upper basis must be invariant under the following antilinear transformation. Conjugate the coefficients and make the indicated substitutions, leaving other components unchanged. These follow from (M3), expressing the lower values in upper components.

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

We work with centered weights per $n=126N$. Write $\operatorname{ctr}(a)=a-(\sum_i a_i/5){\bf1}$. At the end $s=T_j$ of each finite strip the flag $x_j$ is constant in $\theta$, with centered ordered weights $w_j$. In the table put $C=p-D+\kappa R$, $W=p+iR$, $B=p-iu+iR$. Entries between parentheses have equal weights. The fourth column gives the negatives of the local orders $d_{ai}$ per $N$, with a common shift $-25$ on the first strip. Define $s_j$ to be that column centered and divided by $126$.

| $j$ | $z$ | Terminal ordered basis | Raw entries |
| ---: | ---: | --- | --- |
| 0 | $0$ | $u,v,W,(p,D)$ | $(0,16,16,157,157)$ |
| 1 | $\infty$ | $v,C,(p,D),u$ | $(-142,-142,-35,-35,0)$ |
| 2 | $1$ | $(D,p),(u,v),R$ | $(-9,-8,0,0,0)$ |
| 3 | $-1$ | $v,B,R,D,p$ | $(-25,-25,-25,-25,0)$ |

These flags agree at every strict gap with regular frames. At $z=0$, replace $v$ by $v-Tu$, $W$ by $R-ip$ and $p$ by $P$ using (M4). At $z=\infty$, replace the tied pair by $P,D$ and the last component by $U$. At $z=1$ the low spans of sizes 2 and 4 are those of $D,P$ and $D,P,U,V$ respectively. The first pair splits immediately after $T_2$ with $D$ lowest, a line preserved on both adjacent real edges. Indeed the undivided flat $D$ is itself the regular component $D$. At $z=-1$ use the fourth frame of (M4) before the row change in §4 of the elimination, since $B=-i(u+i p-R)$ in the upper half-plane. The $B$ in this table is a functional, distinct from the support index in [the rank proof](rank.md). These replacements involve only equality of the strict-gap subspaces on neighborhoods punctured at the real points. The regular charts themselves are holomorphic and invertible at the points. The end values extend for $s\ge T_j$ with these same flags and weights
$$
                            w_j+2(s-T_j)s_j .
$$
The raw entries are nondecreasing and agree at every tie except the first pair on strip 2 just discussed. That pair has a continuous extension as weighted flags since the new gap decreases to zero at the finite terminal point. All previously strict gaps persist.

Before the quadratic correction in §6 the centered objective is
$$
  \frac1{2\pi}\sum_{\rm cells}\text{bound (S3) with (S3a) when applicable}
             +\sum_{j=0}^3
        \left[\left(T_j-\tfrac12\log C_j\right)\|s_j\|^2-s_j\cdot w_j\right].
                                                                        \tag{S5}
$$
To check this, restore the uncentered weights by multiplying by $126$ and adding the trace (E1) divided by five to every component. In (E3) the trace contributes $17\cdot100\,(\log 2)/5$ per $N^2$. [The elimination, §4](matrix.md), then subtracts $25\cdot9\log 2$ in those units. Thus to bound the physical determinant per $n^2$ add to (S5)
$$
       \frac{\log 2}{126^2}\left(\frac{17\cdot100}{5}-25\cdot9\right)
                   =\frac{115\log 2}{126^2}.                    \tag{S5a}
$$
Before this multiplication, the centered slopes at a mark in (E4) are $-s_j$ and the regular parts are $w_j+(\log C_j-2T_j)s_j$ by (S4). The upper and lower halves contribute equally. Integrating from $T_j$ to $s=S$ gives $(S-T_j)\|s_j\|^2$ after both halves and the factor $1/(4\pi)$. Adding the endpoint and divergent terms in (E4), with $\log\epsilon=\log C_j-2S+o(1)$, gives the displayed end term. The $o(1)$ is uniform in angle, so the change from a coordinate circle costs $o(1)$.

## 5. Smooth approximation

We explain why one can use (S5) with the smooth energy lemma. Keep the prescribed end formulas in smaller punctured neighborhoods, where the regular parts already extend smoothly. On the remaining compact set the ordered weights are Lipschitz. Their nonnegative successive gaps determine the lists with the prescribed trace. Wherever a gap is positive the corresponding subspace is locally constant in flat components, by §1, including across seams by §2. Around exceptional points use the regular charts just described. We may approximate these lists with the same trace in the Dirichlet integral, retaining a gap only where its original subspace is defined.

Here are details of the approximation. For each gap $g$ use $(g-\epsilon)_+$ on the compact region. The gradients converge in squared integral as $\epsilon\downarrow0$ since the gradient vanishes almost everywhere on a level set of a Lipschitz function. In the present finite pieces this also follows directly from the piecewise smooth description. Approximate this truncation by a nonnegative smooth function with support compactly inside $\{g>0\}$ in the region under consideration. One can use a finite cover by coordinate disks, a nonnegative smooth partition and convolution with a smaller-radius nonnegative bump. Ordinary translation continuity of square-integrable functions applied to the function and its piecewise gradients proves convergence in first-order squared norm. Equivalently integrate on the pieces and let thin neighborhoods of the boundaries shrink, using the uniform Lipschitz bounds. The convolutions for a fixed radius can in turn be replaced in $C^2$ by finite positive Riemann sums of translates of the bump. Use bumps of the form $\exp(-1/(1-|x|^2))$ inside the unit disk, zero outside, with dilations and translations. They and their finite positive sums and products satisfy (E2), by differentiation and the exponential factor. In an end collar each gap is either identically zero or bounded below by a positive constant. Join to the original gaps there by a smooth partition, leaving them unchanged near the endpoint. The approximation may be taken uniformly close as well, so the positive gaps in the transition collar stay bounded below. This supplies (E2) wherever needed.

Choose the approximations so that on the compact set a slightly enlarged neighborhood of the support of each new gap lies inside the old positive set. A small disk about each point can then use one holomorphic frame compatible with all the subspaces needed there. In flat charts take a basis of the nested spaces, which on the disk are fixed. This is possible by taking the disk small enough that every gap whose new support meets it has its original gap positive throughout the disk. In the regular end charts take the basis just identified. A finite subcover and smaller charts give the hypotheses of [the energy lemma, §1](../energy.md). The new lists converge in first-order squared norm on the compact region by the linear dependence on gaps and trace. Thus the centered part of (E4) has upper limit bounded by $126^2$ times (S5), including the modification in §6. We can first fix the smoothing, take the determinant limsup, then let the smoothing error tend to zero.

## 6. Checking the integers

Run `python3 -B surface.py` with assertions enabled. The [checker](surface.py) reads [trial.txt](trial.txt). Remove whitespace, decode Base64, then apply zlib decompression. The resulting ASCII file has one line per distinct vertex, in order of first use by strip, then by increasing time index, then by increasing angle index. Use the identifications of §3 and a single terminal vertex for each strip. A letter names an ordered basis from `CODES`. Lower-case letters in that table index `ROWS` from `a`, in the component order $p,D,u,v,R$. For each of the next four integer columns $d_i$ form
$$
              f_i=f_{i-129}+d_i,\qquad w_i=w_{i-1}+f_i
$$
starting at $i=0$ with zero at negative indices. This recovers the four differences from the first weight of the vertex. Prepend zero, divide by $10^6$ and center. The checker works with denominator $5\cdot10^6$.

The time and angle units are $\pi/(2\cdot10^9)$. Use `TIMES` through index $160,160,256,160$ in the four strips. Use `ANGLES` shifted by $5\cdot10^8$ to put the first angle at zero. The checker needs just angle differences. The vertex values arose from relaxation of the squared distances with the linear end terms, followed by solving a quadratic problem with flags held fixed and further relaxation. The encoded integers alone suffice.

Use $K$ as a real indeterminate for $\kappa$, and the thirteen rows given in `at(K)` together with $p$. The checker determines each needed rank over $\mathbb C$ for **all** real $K\ne0$. Each row, including the reflected rows with $\bar K=K$ and the prescribed end bases, has degree at most two in $K$. Each minor has degree at most ten. With Gaussian integer elimination at $K=1$ choose pivot rows and columns giving a minor of maximal order $m$. The checker verifies two statements using $K=1,\ldots,11$.

1. At every one of the eleven samples the rank is at most $m$. Hence every $(m+1)$-minor is identically zero.
2. Either the real part or the imaginary part of the **same** $m$-minor is a nonzero constant times one of $1,K,1+9K^2$ at all eleven samples. This polynomial identity also holds everywhere by the degree bound. That minor is therefore nonzero at every real $K\ne0$.

The relative permutation follows by testing the first span containing each next row modulo its predecessors. This proves all the asserted side and end incidences, including ties, without a genericity condition. The energy calculation uses (S3) and, for cells with at most two codes, (S3a). Use $\pi>3.14159265358$ in the integral and upper bounds on $\pi,\log2$ in the end terms and (S5a). The enclosures follow from the alternating arctangent series in $\pi=16\arctan(1/5)-4\arctan(1/239)$ and the positive series for $2\operatorname{atanh}(1/3)$. The first identity follows by the tangent addition formula with the angle in $(0,\pi)$.

**Quadratic correction.** Use [the four-component construction, §6](../m1/surface.md#6-quadratic-interpolation-on-interior-edges) with the same formulas (S6) and (S7) in five coordinates. Its derivation only uses inner products. Both cells of any modified edge have all six vertices in the same ordered basis. Thus the two polynomial pieces agree on the edge and sorting preserves the squared gradient sum almost everywhere. The strict-gap argument and smooth approximation in §5 still apply. Keep all strip boundary edges unchanged. In strip 3 leave unchanged the edges at fixed time index $34$ and those at fixed angle index $37$, so the path in §7 is untouched.

As in that construction, `solve_strip` selects integer corrections of sum zero with denominator $5\cdot10^6\cdot10^4$. The exact evaluation in `patches` uses integer multipliers $10,3,15$ and denominator $90$ times the squared correction denominator, accounting separately for the two aspect ratios. Add (S7) and its transpose inside the first term of (S5) before multiplying by $1/(2\pi)$. The correction is negative, so use the upper bound on $\pi$ in this contribution.

For the 94,689 distinct vertices, 94,208 cells and 26 codes, the integral term before this correction is at most $13.04786548$ and the sum of the end terms at most $-15.07863777$. The 179,173 modified edges improve the objective by more than $0.00028280868$. Using the underlying rationals before rounding and including (S5a), the objective for the physical determinant is **below $-2.02603420$**. This proves the bound used in [the matrix argument](matrix.md).

## 7. A curve separating infinity

Enlarge the square of strip 1 by the closed rectangle of strip 3 with time indices $0$ through $34$ and angle indices $0$ through $37$. This rectangle meets the square of strip 1 along its time-zero edge and meets the real axis along its angle-zero edge. Take the inner boundary path of the enlarged region together with its reflection in the lower half-plane. In coordinates (strip, time index, angle index), use the following path in the upper square.
$$
 (3,34,0)\to(3,34,37),\qquad
 (3,34,37)\to(3,0,37),\qquad
 (1,0,37)\to(1,0,128).
$$
The last two ends at angle index $37$ on the two time-zero edges agree by §3. This is a simple path, meeting the real boundary only at its two ends. Its reflected closure separates $z=\infty$ from $0,1,-1$ because the added rectangle stays away from the corner of strip 3.

On this curve the largest weight minus the smallest, per $n$, is at most $4.386868$. The checker bounds this spread at the boundary vertices. On each edge segment it is a maximum of differences of affine functions in one joint basis, so the maximum occurs at an endpoint. Centering preserves the spread. Both the interpolation and the smoothing in §5 are continuous, and the latter converges uniformly on a neighborhood of the curve. Hence for sufficiently close smooth approximations one has a collar with spread below $4.38687$ per $n$, with strictly positive slack. This allows [§6 of the energy lemma](../energy.md) with $\rho=126\cdot4.38687$ per $N$.

[base]: https://github.com/alephnan/CatalanTranscendence/blob/f08cd0420bacaf192b92a1e1f81e7ae52856b3f3/approaches/determinants/work/DET-proposal-alephnan-20261212-all-slopes/surface.md
