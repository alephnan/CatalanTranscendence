# A single arc for all indices and offsets

We prove the uniform bounds used in [the determinant argument](rh.md).
The idea of excluding at most one bad value of $\alpha$ for each
choice of discrete phases is due to [Litsey, G239 §7][lit]. Here we
work directly with the four entries of a row from (9), rephasing them
locally and using the [local estimates](local.md) at all special
points. This avoids having to select a single limiting phase for
all scales.

## 1. Curve and normalization

Retain the nominal size $n=7424k$, actual size $m$, offsets and
$Z,d$ of [the row space](rh.md). Use the functions of
[the curve certificate](curve.md). In the lower half-plane use complex
conjugation by reflection. We record the precise properties needed
from the certificate. Write
$$
 u_L<-1<c_b<0<s_1<s_2<1<m_1<m_2 .
$$
The marked points are these eight points, zero and infinity. In
their listed order, the eight finite points other than zero divide
the real line into intervals $I_0,\ldots,I_8$. The upper boundary
derivatives are
$$
 g'_{1,2}=y_{1,2}\pm\gamma/d-\frac{h/n}{z-1}+\frac{H/n}{z},\qquad
 g'_3=y_3,\qquad g'_4=y_4+\frac{b/n}{z}+\frac{q/n}{z-1},
 \quad H=C+h,\quad \gamma=g/n .
$$
Here $g$ without subscript is the integer index. On an interval
the conjugates of the $y_i$ have labels given by the permutation
in the table.

| Intervals | Permutation |
|---|---|
| $I_0,I_2,I_6,I_8$ | identity |
| $I_1,I_7$ | $(1\,3)$ |
| $I_3,I_5$ | $(1\,2)$ |
| $I_4$ | $(1\,2)(3\,4)$ |

All $g_i$ are continuous up to the finite boundary on each side.
At infinity they are $\log z+l_1,l_2,l_3,-\log z+l_4$ respectively
up to analytic terms vanishing there. The constants $l_i$ are real,
and $\sum g_i=\sum l_i=0$.

Use the following three real phases, with the first two on the
exterior real axis and $(0,1)$ respectively.
$$
\begin{aligned}
 R &= \Re(g_1-g_3) -\gamma\log|Z|
             +(h/n)\log|1-1/z|-(C/n)\log|z|,\\
 S &= \Re(g_3-g_4)+(b/n)\log z+(q/n)\log(1-z),\\
 V &= \Re(g_2-g_1)+2\gamma\log|Z|.
\end{aligned}
$$
The first two vanish on the two row bands $I_1,I_7$ and on the
column band $I_4$ respectively. They are negative on the remaining
open pieces of their domains. Indeed their derivatives on real gaps
are the corresponding real differences of $y_i$, with signs given
by [the sheet ordering](curve.md). Their zeros on the bands follow
from conjugacy and the three normalizations. On the slit $[-1,1]$,
$V=0$ on $[c_b,1]$ and $V>0$ to its left, since there
$V'=\Re(y_2-y_1)<0$.

**A negative lens arc.** Extend $V$ evenly to
$\Omega=\mathbb C\setminus[-1,1]$. In the upper half-plane it is
the real part of a primitive of $y_2-y_1$, since the logarithmic
derivatives cancel. The same real values on the slit are obtained
from below. On each exterior real gap the upper derivative
$\partial_y V=-\Im(y_2-y_1)$ vanishes. On each row band it equals
$-\Im y_3<0$. In particular for every nonnegative smooth test
function $\varphi$ of compact support in $\Omega$,
$$
 \langle\Delta V,\varphi\rangle
   = -2\int_{I_1\cup I_7}\Im y_3(x)\,\varphi(x)\,dx\le0 .
$$
Indeed Green's formula on the two half-planes cancels the terms
containing $V\,\partial_y\varphi$ and adds the two copies of the
upper derivative. At $u_L,m_1,m_2$ the sheets, hence $\nabla V$,
are bounded by their square-root expansions. Excising circles of
radius $\epsilon$ about them adds $O(\epsilon)$ to the formula.
Thus the continuous extension is superharmonic on $\Omega$.

As $|z|\to\infty$, $V=-(1-2\gamma)\log|z|+O(1)$ uniformly by the
expansions of $g_i$ and $Z$. Fix $R>1$ with $V<-1$ on $|z|>R$.
Every component of $U=\{z\in\Omega:V(z)<0\}$ is unbounded. Indeed
on its boundary in $\Omega$ the value is zero, and its boundary
limits on the slit are nonnegative by the real signs above. A
bounded component would attain a negative minimum in its interior.
The strong minimum principle would make it constant there, contrary
to the boundary values. Every component therefore meets the connected
set $|z|>R$, so $U$ is connected. Also $U\cap\{\Im z>0\}$ is path
connected. For two points there, join them in the open connected
set $U$ and fold the path by $x+iy\mapsto x+i|y|$. Its compact
image has positive distance from $\mathbb C\setminus U$. Translate
it upwards by less than that distance and join its endpoints to
the original two points by vertical segments. The resulting path
stays in the open upper half-plane and in $U$.

At $c_b$ the simple pair gives a primitive of $y_2-y_1$, zero at
$c_b$, of the form $(c_b-z)^{3/2}a(z)$. Here $a$ is analytic and
real on the real line, and $a(c_b)>0$ by $y_2-y_1<0$ in the left
gap. Its real part is $V$, including its boundary values. With
the locally positive branch put
$$
 f(z)=(c_b-z)(3a(z)/4)^{2/3},\qquad V=\tfrac43\Re f(z)^{3/2}.
$$
The power is principal off the negative $f$-axis. This conformal
coordinate maps the gap to $f>0$, the band to $f<0$, and the
upper side to $\Im f<0$. Start the arc along
$f^{-1}(t e^{-2\pi i/3})$, $0\le t\le t_0$ small. It has initial
direction $e^{i\pi/3}$ and $V=-4t^{3/2}/3$ for $t>0$.

Choose $x_L<\min(u_L,-R)$ and a short vertical segment upwards
from $x_L$ in $|z|>R$, disjoint from the initial arc. Join the
upper endpoints of these two pieces by a simple polygonal path
in $U\cap\{\Im z>0\}$. Subdivide a connecting path finely enough
that each subpath lies in a disk in this open set and replace the
subpaths by chords. Perturb the interior vertices within the open
set to avoid overlapping edges, subdivide at the finitely many
intersections and take a simple path in the resulting finite graph. Stop at its first meeting with the terminal
segment and start at its last meeting with the initial arc before
that stop. These times exist by compactness. Append the portions of
the initial arc from $c_b$ and of the terminal segment to $x_L$.
The three interiors are disjoint and the middle piece is compact
in the upper half-plane. Thus the simple arc retains the specified
germ at $c_b$, stays in $V<0$ through $x_L$, and $V<-1$ on the
real ray $(-\infty,x_L]$.

The arc and its reflection form a Jordan curve. The real ray to the
right of $c_b$ runs to infinity in its exterior, and the open
interval $(x_L,c_b)$ lies in its interior by the crossing at $c_b$.
Let $a(z)$ be $1$ in the bounded region and $\beta$ outside. Boundary values on the arcs may
be taken from either side. For a row $Y$ put
$$
 \begin{aligned}
  \widetilde Y_1&=Y_1+a(z) Z^{2G_0}Y_2,\qquad
  \widetilde Y_j=Y_j\quad (j>1),\\
  F_j&=\widetilde Y_j e^{-n g_j}.                                    \tag{12}
 \end{aligned}
$$
Switching between two choices for $a$ changes $F_1$ by a multiple
of $F_2$ of modulus
$|\Delta a|\, |Z|^{2(G_0-g)}e^{nV}$. The switch is exponentially
small in each fixed neighborhood with $V$ strictly negative and
bounded away from zero on its closure. One can also switch from
$\beta$ to zero wherever $V<\sigma/58$ with strict room, since
$|\beta|\le e^{-\sigma n/58}$. In particular either side admits
the switch to zero near the interior of $(c_b,1)$ on the exterior
side of the chosen lens. We use these switches on fixed compact
subsets, with the offsets held fixed.

## 2. Bounds to prove

Let $v_\infty$ be the four values at infinity of the original row.
Use
$$
            h_\infty=\max_i |v_{\infty,i}|e^{-nl_i}.
$$
On a common closed arc of positive length in $|\alpha|=1$, for all
large scales and all allowed $\beta$, the following assertions hold.

1. If $h_\infty=0$ the row is zero. Consequently the matrix solution
   of [§2](rh.md) exists.
2. On any fixed compact subset away from the marked points,
   $|F|\le C h_\infty$ up to both sides of the cuts. For the matrix
   solution use the normalization
   $$
       \mathcal S=e^{n\operatorname{diag}(l_i)}
                Y(I+a Z^{2G_0}E_{21})e^{-n\operatorname{diag}(g_i)} .
   $$
   Then $\mathcal S$ and its inverse are bounded on these compact
   sets. The latter follows from $\det\mathcal S=d$.
3. At the marked points the entries needed for the six ratios obey
   $$
   \begin{aligned}
     |\lim_{z\to\infty} z^{m+1}Y_{j4}| &\le C e^{n(l_4-l_j)}
                                               &&(j=1,2),\\
     |Y_{jj}(0)| &\le C e^{n(\Re g_j(0)-l_j)} &&(j=3,4),\\
     |(Y^{-1})_{jj}(1)| &\le C(1+n)e^{n(l_j-\Re g_j(1))}
                                               &&(j=3,4).
   \end{aligned}                                                       \tag{13}
   $$
   Limits at zero and one use the original matrix before (12).

At the nominal size the normalized fourth inverse row in (10) is
unchanged by the shear in (12). For the two direct columns of (10)
undoing the shear replaces the coefficients $(Z^{-g},Z^g)$ by
$(Z^{-g},(1-a)Z^g)$. As $|1-a|\le2$, conclusion 2 gives precisely
the two-point estimate used in [§5](rh.md).

## 3. Ordinary neighborhoods and their limits

We will normalize a sequence of rows so that $F$ is bounded on
compact sets away from marked points. On a subsequence with fixed
offset and parity of integer powers, $\alpha$ converges to a unit
$\alpha_0$ and the finite set of constant phases below also converges.
Each local operation uses holomorphic rows on a full neighborhood.
Thus boundedness gives convergent subsequences on smaller compact
sets by Montel's theorem. We spell out the limiting jumps. A
permutation with weights means
$$
     f_{j,+}=w_{I,j} f_{\pi_I(j),-}.
$$
Each weight is locally analytic and nowhere zero. All the products
$\prod_j w_{I,j}$ are constant of modulus one. For fixed offset and
parities, weights of two limits differ by constant factors of
modulus one. On $I_1$ the weights in positions $1,3$ are identical
for any two limits. On $I_7$ they depend on the limit only through
$\alpha_0^{-1},\alpha_0$, respectively.

Off the real line (12) is holomorphic locally, after using a single
choice near each switching arc where the difference is exponentially
small. A compact limiting row is consequently holomorphic in each
half-plane. At ordinary real points use the following charts.

* On exterior intervals use the first choice of $a$ on the left
  and the second on the right. Near and to the left of $x_L$ this
  is permitted by strict negativity of $V$. The row jump in (9)
  is a shear from the first modified entry into the third with
  coefficient $2\pi i\,\lambda w_o Z^{-G_0}$. On interior intervals
  to the right of $c_b$ set $a=0$ locally. The first two columns
  then simply interchange, and on $(0,1)$ the shear is from the
  third into the fourth with coefficient $W$.
* On $I_2$ use $A_1=Z^{-G_0}Y_1$ and $A_2=Z^{G_0}Y_2$. The
  combinations $A_1+A_2$ and $(A_2-A_1)/2$ continue with signs
  $+1,-1$. The first is the first entry of (12) before its
  exponential and the factor $Z^{G_0}$. For the second, undo the
  factor $Z^{G_0}$ and normalize by $e^{-ng_2}$. It differs from
  $F_2$ by an exponentially small multiple of $F_1$, by $V>0$.
  The two phases after taking out $Z^{\pm g}$ are
  $g_1-\gamma\log Z$ and $g_2+\gamma\log Z$. Their derivatives are
  real there. The weights thus have only constant phases, signs
  and reciprocal factors $Z_+^{\pm2(G_0-g)}$.
* For untouched entries the upper and lower exponents differ only by
  imaginary constants when the derivative is real on the interval.
  For a pure interchange the exponents match after permutation up
  to imaginary constants by the conjugacy of the derivatives and
  equality of real parts. This includes the interchange on $I_4$,
  simultaneous with the column shear.

For clarity, consider a shear on positions $i,j$, $(1,3)$ for the
rows and $(3,4)$ for the columns. Write its coefficient as
$a_0(z)e^{nD(z)}$, taking analytic logs real on the interval for
the factors of the nominal weight. The real part of $D$ on the row
interval is $-\gamma\log|Z|+(h/n)\log|1-1/z|-(C/n)\log|z|$,
and on the column interval it is $(b/n)\log z+(q/n)\log(1-z)$.
The amplitude $a_0$ contains the fixed offsets and signs, $2\pi i w_o/d$
for rows and the corresponding powers for columns. On a sufficiently
small disk its modulus is bounded above and below away from zero.
It has a fixed analytic form up to parity and a factor $\alpha$ on
the right row interval. Write $E_i=g_i+D$, $E_j=g_j$.

In a gap $\Re(E_i-E_j)<0$. Subtract the shear on the upper side
before normalization, so the entries glue without it. This changes
the normalized entries by exponentially small multiples on a small
disk. On a band instead let $X=(a_0e^{nD}\widetilde Y_i,\widetilde Y_j)$.
Replace $X_1$ by $X_1-X_2$ on the upper side and $X_1+X_2$ on the
lower. These two rows now glue by $(b_1,b_2)\mapsto(-b_2,b_1)$.
Dividing the first entry by $a_0$ and normalizing the pair by
$e^{-n E_i},e^{-n E_j}$ gives a weighted interchange. The normalized
change from (12) is a shear with multiplier
$\mp a_0^{-1}e^{-n(E_i-E_j)}$. It and its inverse are bounded up to
the band and the correction tends to zero locally off the band.
Indeed the upper normal derivative of $\Re(E_i-E_j)$ is $2\Im y_3$
on a row band and $2\Im y_4$ on a column band, both strictly positive.
Use reflection below.

The resulting weights at $i,j$ are
$$
       -a_0^{-1} e^{n(E_{j,-}-E_{i,+})},\qquad
        a_0       e^{n(E_{i,-}-E_{j,+})}.
$$
Both exponential factors are the same constant of modulus one
on the band, since the sum of the imaginary parts is constant
and the real parts agree. For a row band this sum on the upper
side is $\pi$ on the left and zero on the right, by continuing
from the adjacent exterior gap at infinity. Here the logarithms
in $D$ were chosen real on the band. This proves the asserted
dependence on the limiting phases. The common product assertion
also follows immediately from the determinants of the jump
matrices, the determinant-one shears and $\sum g_i=0$.

In each case a weighted interchange or diagonal jump on a small
interval can be removed by multiplying on one side by its analytic
inverse. The multipliers and inverses are uniformly bounded there
after shrinking the disk. This proves the claimed compactness and
transmission statements for ordinary points.

## 4. Passing to a nonzero limit

Set $\nu=m-n$, fixed on the subsequence. Apply the **marked-disk
lemma** of [the local proof](local.md) with the $\sigma$ and the
finite offset set of §2. At each mark $e$ choose its disk $D_e$,
with coordinate $w=z-e$ or $1/z$ at infinity. For each row $Y$ of
(9) the lemma constructs one holomorphic row $H_e$ on $D_e$.
For every closed annulus $A=\{r\le |w|\le R\}\subset D_e$, $r>0$,
there are $C_A,n_A$ such that on each side of every cut, up to
its boundary,
$$
 C_A^{-1}|F(z)|_\infty\le |H_e(z)|_\infty\le C_A|F(z)|_\infty
 \qquad(z\in A,\ n\ge n_A).
$$
The constants work for every allowed $\alpha,\beta$, offset and row.
The fixed powers at infinity are already included in $H_e$. If the
$H_e$ stay bounded on smaller disks and $h_\infty\to0$, the inverse
formulas of the lemma give the following orders for every ordinary
limit $f$. An entry with bound $s$ is $O(|z-e|^s)$ at a finite
point and $O(|z|^s)$ at infinity.

| Point | Upper growth bounds on the four entries |
|---|---|
| $u_L,m_1,m_2$ | $(-1/4,0,-1/4,0)$ |
| $c_b$ | $(-1/4,-1/4,0,0)$ |
| $s_1,s_2$ | $(0,0,-1/4,-1/4)$ |
| $-1$ | $(0,1/2,-1/2,0)$ |
| $0,1$ | $(0,0,0,0)$ |
| $\infty$ | $(\nu-1,0,-1,-\nu-1)$ |

Suppose that, along a sequence with the same offset and parity data,
either nonzero rows with zero value at infinity exist or conclusion 2
fails for rows. Normalize a row in either case by its supremum in
(12) on the sphere outside smaller disjoint open disks at the marked
points. Take the smaller disks strictly inside the chart disks and,
in the second case, small enough that the offending compact set is
in the remaining region. The supremum is finite and positive for
every nonzero row by analyticity, the jumps and the explicit form
(9). After division it is one, and $h_\infty$ tends to zero.

For each disk choose a circle in the normalization region, strictly
outside the removed disk and strictly inside $D_e$. On that circle
the lemma gives $|H_e|_\infty\le C_A$. The maximum modulus principle
bounds each component by the same constant throughout the enclosed
disk. On any fixed annulus farther in, the other inequality of the
lemma bounds $F$. Together with the normalization these bounds cover
every compact set away from the marks. Extract
subsequences on a countable compact exhaustion in the ordinary
charts of §3. Their limits give a row $f$ with the jumps of §3
and the growth in the table. This row is nonzero. Otherwise near
any possible accumulation point of points with $|F|\ge1/2$ the
corresponding holomorphic chart limit would vanish, first on its
off-real part and hence identically. Uniform convergence there
and bounded inverse changes on that neighborhood contradict the
choice of points. These points stay away from the marks by the
initial normalization.

## 5. Only finitely many bad arc parameters

No component of a nonzero limit vanishes identically on either
half-plane. Otherwise the identity jumps and the other permutations
in §1 propagate that identity to every component, since they
generate a transitive group. Put $P=\prod_i f_i$. Its absolute
value agrees across all ordinary intervals, with analytic
continuations differing by constant unit factors. The function
$$
         \log |P|+\tfrac12\sum_{e\in E}\log|z-e|,\qquad
          E=\{u_L,c_b,s_1,s_2,m_1,m_2\},
$$
is subharmonic and bounded above near every finite exceptional point
by the table. It extends subharmonically there. At infinity the
four exponents sum to $-3$, so it is bounded above there too.
Liouville's theorem for subharmonic functions makes it constant.
It is finite somewhere since $P$ is not identically zero.
Consequently $P$ never vanishes at ordinary points and each component
has a matching lower bound near every mark. Indeed the upper powers
multiply to the exact order of $|P|$ there.

For two such nonzero limits with the same offset and parity data,
take ratios component by component. They are bounded at each mark
and transform by permutations and constant factors of modulus one.
The maximum of their four moduli is subharmonic across ordinary
intervals, since on a disk it is the maximum of the moduli of
four holomorphic continuations. As above it is constant. At an
interior point a ratio attains this constant, hence is constant by
the maximum modulus principle. Transitivity then makes all four
ratios constant on each half-plane. The left row band equates the
upper first ratio to the lower third ratio. The right band gives
the same equality multiplied by the quotient of the two limiting
$\alpha$ values or its inverse. The ratios are nonzero, so the two
values of $\alpha$ agree.

For each of finitely many offsets and parities there is thus at
most one limiting unit $\alpha$ admitting a nonzero limiting row,
even if the other phases vary. Take a closed arc of positive length
omitting all of them. The contradiction in §4 proves conclusions
1 and 2 uniformly on this arc. Apply the same marked charts to
the rows of the matrix solution scaled by $e^{nl_i}$, which have
$h_\infty=1$. The ordinary bounds, annular comparison and maximum
principle give bounded holomorphic rows there. The coefficient
estimates at the end of [the local proof](local.md) give (13),
finishing the uniform estimate.

[lit]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
