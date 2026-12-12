# A finite trial for the four components

We use the four-component field of [#147][four] and [#182][previous], including the latter’s polynomial correction and separating curve, with new terminal data at four marks. We reproduce the geometric estimates below. The [energy lemma](energy.md) needs a single trial, with no minimization hypothesis. All coefficients are determined by [the integer data](trial.txt) and [surface.py](surface.py).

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

We work with centered weights per $n=58N$. Write $\operatorname{ctr}(a)=a-(\sum_i a_i/4){\bf1}$. At the end $s=T_j$ of each finite strip the flag $x_j$ is constant in $\theta$, with centered ordered weights $w_j$. In the table put $C=p-D$. Entries between parentheses have equal weights. The fourth column gives the negatives of the local orders $d_{ai}$ of (E3), up to common shifts of $-964,0,380,0$ in strips $0,1,2,3$, per unit $M=N/128$. Define $s_j$ to be that column centered and divided by $7424$.

| $j$ | $z$ | Terminal ordered basis | Raw entries |
| ---: | ---: | --- | --- |
| 0 | $0$ | $u,v,(p,D)$ | $(0,1113,9881,9881)$ |
| 1 | $\infty$ | $v,C,p,u$ | $(-8917,-8917,-2963,0)$ |
| 2 | $1$ | $p,D,u,v$ | $(-588,-454,0,380)$ |
| 3 | $-1$ | $v,u+i p,D,p$ | $(-584,-584,-584,0)$ |

At each strict gap these flags have the same initial subspaces as [the regular frames (M4)–(M5)](analytic.md). At $z=0$ replace $v$ by $v-Tu$ and $p$ by $P$. At $z=\infty$ replace $p$ by $P$ and $u$ by $U$, since $D=p-C$ and the lower span already contains $p,C$. At $z=1$ the low spans of sizes 1, 2 and 3 are those of $P$, then $P,D$, then $P,D,U$ respectively. This uses the unequal orders directly, including the first strict gap. In particular the first line spanned by $p$ equals the line spanned by $P$ in a punctured chart. At $z=-1$ replace the last $p$ by $P$ and use the last row of (M4), with the lower chart using $u-i p$. These replacements use equality of strict-gap subspaces on punctured neighborhoods. The regular charts themselves are holomorphic and invertible at the points. The end values extend for $s\ge T_j$ with these same flags and weights
$$
                            w_j+2(s-T_j)s_j .
$$
The raw entries are nondecreasing and agree at every required tie, so this keeps all strict gaps and does not split a tie.

Before the correction of §6 the centered objective is
$$
  \frac1{2\pi}\sum_{\rm cells}\text{bound (S3) with (S3a) when applicable}
             +\sum_{j=0}^3
        \left[\left(T_j-\tfrac12\log C_j\right)\|s_j\|^2-s_j\cdot w_j\right].
                                                                        \tag{S5}
$$
To check this, restore the uncentered weights by multiplying by $7424$ and adding the trace (E1) divided by four to every component. The contribution in (E3) from this trace, per $M^2$, is $2182\cdot1752\,(\log 2)/4$. To bound the physical determinant one must also subtract the basis factors of [§4 of the elimination](analytic.md). Hence add to (S5)
$$
    \frac{\log 2}{7424^2}
        \left(\frac{2182\cdot1752}{4}-(454+2\cdot380)584\right).     \tag{S5a}
$$
This correction is positive. Before this multiplication, the centered slopes at a mark in (E4) are $-s_j$ and the regular parts are $w_j+(\log C_j-2T_j)s_j$ by (S4). The rate per $N^2$ is $58^2$ times the sum of (S5) and (S5a), since $n=58N=7424M$ and the energy lemma uses $M$ iterations. The upper and lower halves contribute equally. Integrating from $T_j$ to $s=S$ gives $(S-T_j)\|s_j\|^2$ after both halves and the factor $1/(4\pi)$. Adding the endpoint and divergent terms in (E4), with $\log\epsilon=\log C_j-2S+o(1)$, gives the displayed end term. The $o(1)$ is uniform in angle, so the change from a coordinate circle costs $o(1)$.

## 5. Smooth approximation

We explain why one can use (S5) with the smooth energy lemma. Keep the prescribed end formulas in smaller punctured neighborhoods, where the regular parts already extend smoothly. On the remaining compact set the ordered weights are Lipschitz. Their nonnegative successive gaps determine the lists with the prescribed trace. Wherever a gap is positive the corresponding subspace is locally constant in flat components, by §1, including across seams by §2. Around exceptional points use the regular charts just described. We may approximate these lists with the same trace in the Dirichlet integral, retaining a gap only where its original subspace is defined.

Here are details of the approximation. For each gap $g$ use $(g-\epsilon)_+$ on the compact region. The gradients converge in squared integral as $\epsilon\downarrow0$ since the gradient vanishes almost everywhere on a level set of a Lipschitz function. In the present finite pieces this also follows directly from the piecewise smooth description. Approximate this truncation by a nonnegative smooth function with support compactly inside $\{g>0\}$ in the region under consideration. One can use a finite cover by coordinate disks, a nonnegative smooth partition and convolution with a smaller-radius nonnegative bump. Ordinary translation continuity of square-integrable functions applied to the function and its piecewise gradients proves convergence in first-order squared norm. Equivalently integrate on the pieces and let thin neighborhoods of the boundaries shrink, using the uniform Lipschitz bounds. The convolutions for a fixed radius can in turn be replaced in $C^2$ by finite positive Riemann sums of translates of the bump. Use bumps of the form $\exp(-1/(1-|x|^2))$ inside the unit disk, zero outside, with dilations and translations. They and their finite positive sums and products satisfy (E2), by differentiation and the exponential factor. In an end collar each gap is either identically zero or bounded below by a positive constant. Join to the original gaps there by a smooth partition, leaving them unchanged near the endpoint. The approximation may be taken uniformly close as well, so the positive gaps in the transition collar stay bounded below. This supplies (E2) wherever needed. To keep the sum unchanged, recover the entire ordered list by centering the cumulative gaps and restoring the prescribed trace.

Choose the approximations so that on the compact set a slightly enlarged neighborhood of the support of each new gap lies inside the old positive set. A small disk about each point can then use one holomorphic frame compatible with all the subspaces needed there. In flat charts take a basis of the nested spaces, which on the disk are fixed. This is possible by taking the disk small enough that every gap whose new support meets it has its original gap positive throughout the disk. In the regular end charts take the basis just identified. A finite subcover and smaller charts give the hypotheses of [the energy lemma, §1](energy.md). The new lists converge in first-order squared norm on the compact region by the linear dependence on gaps and trace. Thus the centered part of (E4) has upper limit bounded by $7424^2$ times (S5), including the modification below. We can first fix the smoothing, take the determinant limsup, then let the smoothing error tend to zero.

## 6. Quadratic interpolation on interior edges

Here is a refinement of (S3a). It contributes more than $1.0548$ to the decay rate per $N^2$. Use it only within cells whose four corners are written in exactly the same ordered basis. Call a common interior edge of two such cells eligible if all six vertices use that same ordered basis. Give selected eligible edges a vector in $\mathbb R^4$ of sum zero. All other edges get the zero vector. No strip boundary, terminal edge or edge of the path in §8 is selected.

Take the horizontal axis to be increasing strip time, the vertical axis increasing angle. Use normalized coordinates $x,y\in[0,1]$ in a cell of width $l$ and height $h$. Its old weights are bilinear in the common basis, with values $a,b,c,d_*$ as in §1. Add
$$
 x(1-x)((1-y)A+yB)+y(1-y)((1-x)C+xD),                              \tag{S6}
$$
where $A,B,C,D$ are the bottom, top, left and right edge vectors. Then sort the weights together with their vectors. The new flag agrees from either cell along the edge, including at a weight crossing. This follows from the single ordered basis on both sides of every modified edge and the zero change on other edges. The sums do not change. Sorting is Lipschitz on numerical lists and preserves the sum of squared gradients almost everywhere. Locally at a strict gap the same subspace persists, since the only permutations within a level do not affect it. This also holds across a cell boundary by continuity at the strict gap and the finite list of subspaces. The piecewise polynomial lists therefore admit the smoothing of §5.

The **exact change** in the integral of the sum of squared gradients on this cell from $A,B$ is
$$
 \frac h{9l}\big(\|A\|^2+A\cdot B+\|B\|^2\big)
   +\frac l{30h}\|A-B\|^2+\frac l{6h}(a+b-c-d_*)\cdot(A-B).
                                                                    \tag{S7}
$$
Add the same expression with $l,h$ interchanged, $A,B$ replaced by $C,D$ and $b,c$ exchanged. Indeed the derivatives of the first addition in (S6) with respect to $x,y$ are $(1-2x)((1-y)A+yB)$ and $x(1-x)(B-A)$. Integrate their squares using
$\int_0^1(1-2x)^2\,dx=1/3$ and $\int_0^1x^2(1-x)^2\,dx=1/30$. In the cross term with the old weights, the first derivative has zero average in $x$. For the second use
$\int_0^1 x^2(1-x)\,dx=1/12$ and the identical reflected integral. The cross terms between the two additions vanish separately since the $x$ derivative of the second addition is independent of $x$ while the $x$ derivative of the first has the factor $1-2x$ with integral zero, and likewise with $x,y$ exchanged. The aspect factors come from undoing the coordinate normalization.

We add the sum of (S7) and its transpose **inside** the first term of (S5), after subtracting (S3a) where applicable and before multiplying by $1/(2\pi)$. The two directions can be chosen independently. For edges parallel to a given axis at fixed longitudinal index, (S7) is a quadratic expression coupling only adjacent transverse indices. The checker uses integer elimination to choose trial vectors for this expression. Its calculation of the final energy does not require any optimality or error estimate for the elimination.

## 7. Integer data and replay

Run `python3 -B surface.py` in this directory. [trial.txt](trial.txt) has one whitespace-delimited entry per distinct vertex, in order of first use, first by strip, then by increasing time index, then increasing angle index. The two ends of a seam at the same physical vertex have just one entry, as do all angular indices of each terminal cross-section. A capital letter names the ordered basis in `CODES`. Lowercase letters in the code index `ROWS` starting from `a`, in component order $p,D,u,v$. The remaining four comma-separated integers are **second differences**. Starting with a zero step and a zero vector, add the entry to the step, then the step to the vector. Divide the vector by $10^6$ and center. These data suffice independently of the relaxation and sparse linear solves that suggested them.

Both axes have units $\pi/(2\cdot10^9)$. The seed time intervals and the angular intervals defined by `KNOTS` in the checker are bisected twice, rounding each midpoint down in grid units. The angular list is translated by $5\cdot10^8$ to start at zero. The interval lengths are checked to be positive. Use time indices $0,\ldots,256$ in each strip and angle indices $0,\ldots,128$. The trial therefore has 131,841 distinct vertices and 131,072 cells. The checker obtains the relative permutation of two flags by computing ranks over $\mathbb Q(i)$ with Gaussian integer arithmetic. The $j$th additional row of one flag first belongs to the sum of its preceding rows with the first $i$ rows of the other flag precisely for the matched $i$. It checks ordering, side invariance, all terminal flags and ties. It also tests the path bounds described below.

The vertex denominator is $4\cdot10^6$. For the suggested edge vectors from `solve_strip` use this same denominator multiplied by $10^4$. The function `patches` checks the common bases and zero sums before adding (S7) with integer multipliers $10,3,15$ and denominator $90$ times the squared edge denominator, grouping each term by the appropriate aspect ratio. There are 253,777 nonzero edge vectors. Only integer and rational arithmetic enters the upper bounds. The checker encloses $\pi$ using Machin's formula
$\pi=16\arctan(1/5)-4\arctan(1/239)$, from the tangent addition formula and the range of the angles, and the alternating series. For $\log 2$ it uses $2\operatorname{atanh}(1/3)$ with the positive tail bounded by a geometric series.

After conversion to the rate per $N^2$, the decay including (S5a) and before the edge correction exceeds $7348.543392$ and the edge gain exceeds $1.054848$. The **combined decay exceeds $7349.59824$**, so sufficiently close smoothings retain this bound. See [the exact replay](output.txt).

## 8. A separating curve

Take the following path of mesh edges in the upper half-plane, in (strip, time index, angle index) coordinates. The end of each segment equals the start of the next by the seam identifications.
$$
 \begin{array}{cc|c}
 \text{from}&\text{to}&\text{maximum spread per }n\\ \hline
 (0,0,0)&(0,0,64)&4.422749\\
 (3,0,64)&(3,0,39)&4.566381\\
 (3,0,39)&(3,80,39)&4.566520\\
 (3,80,39)&(3,80,128)&4.528295
 \end{array}
$$
The spreads are bounded by those at the vertices. Indeed the maximum of weights in a common basis is convex on an edge, and the minimum is concave. Formula (S6) leaves all these edges unchanged. The first two segments lie on seams and `solve_strip` omits the last two sets of edges in strip 3.

To see separation, the upper half-plane square has the four smaller squares of §3. Take the closed square of strip 0 and the rectangle
$0\le x\le80$, $39\le y\le128$ in the grid indices of strip 3. The rectangle joins the first square along the seam $x=0$, $64\le y\le128$, leaving the other part of its $x=0$ edge adjacent to strip 1. The boundary of this union away from the real axis is exactly the listed path except for its endpoints. It is simple, going from $(0,1)$ to $(-1,0)$ on the real $z$ axis. It encloses $z=0$ upon reflection, with $z=1,-1,\infty$ outside. In particular a branch of $(1-z^2)^{-1/2}$ equal to one at zero is holomorphic on a neighborhood of the closed interior. Equivalently that neighborhood can be chosen disjoint from the two exterior real rays.

Use $\rho=7424\cdot4.56653$ per $M$. The gap $0.000010$ per $n$ in the numerical spread permits an open collar about the curve and sufficiently close smoothings with strictly positive slack, by continuity. The trace terms cancel in each spread. Thus the [holomorphic perturbation estimate](energy.md#6-a-uniform-perturbation-on-one-side-of-a-curve) applies with the same smoothing as the decay estimate.

[four]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/surface.md
[previous]: https://github.com/alephnan/CatalanTranscendence/blob/51ea4920733476746eb6a6169dfea8c5080ccb3f/approaches/determinants/work/DET-proposal-alephnan-20261212-deformed-energy/surface.md
