# Two-place trace products from ordinary shifts

## 1. Rate check and decision

For $G=L(2,\chi_{-4})=\sum_{j\ge0}(-1)^j/(2j+1)^2$
with the nontrivial character modulo four, take a fixed rational
$r$ and put $\theta=G^2-rG$. Our target is M3 and the attained
rung is **none**. We construct many simultaneous integer forms
$p-\theta q$. Their values can be zero. In one design, excluding
a proposed quadratic for $G$ with trace $r$ and missing a
specified dyadic period would require only one nonzero pairing
at unbounded indices.

Take the [rational pencil](local.md) on the labels
$0,\ldots,n-1$ with $n\ge1$. The two places are the real $G$
and
$$
              \eta=\frac12\sum_{k\ge0}
                \frac{4^k}{\binom{2k}k(2k+1)^2}\in\mathbb Q_2 .
$$
Write $\theta_2=\eta^2-r\eta$. We use a column graph over
$\mathbb Z[1/2]$ and its integral opposite. Let
$$
 D=2\log 3,\qquad C=5.268,\qquad
 D(x)=D(2x/C-(x/C)^2),\qquad \Lambda=8/3+\log2 .
$$
For real caps $0<\rho,\rho'\le C$ and dyadic parameters
$0\le l,\kappa\le10$, the negative log volume rates per $n^2$
are bounded below by
$$
 \begin{aligned}
 A&=D(\rho)-\Lambda+(5-(10-l)^2/24)\log2,\\
 B&=D(\rho')-\Lambda+(5/6-\kappa/6-\kappa^2/24)\log2.              \tag{1}
 \end{aligned}
$$
These include the common content of the maximal minors.
For decay parameters $a,b$ with $a<\rho+l\log2,\ b<\rho'$,
put $\delta=a+b-.01$ and $S=\rho+\rho'+l\log2-\delta$.
The first test asks for $\delta>0$ and positive margins
$$
    J=\frac{A-a}{\rho+l\log2-a}-\frac3m,\qquad
    K=\frac{B-b-S/m}{\rho'-b}-\frac{3}{4m}.                         \tag{2}
$$
Here $n/m+o(n)$ is the first operator count. The cost per
trace equation is at most $(S+o(1))n$ in natural logs. At a
fixed quadratic missing $\eta$ we can additionally force $q=0$
if $\kappa\log 2>\min(\rho,\rho')-\delta$.

Use $\rho'=C,\ l=10$ in the two designs.

| Design | $\rho$ | $\kappa$ | $a$ | $b$ | $m$ | $\delta$ | $\rho-\delta$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| I | 5.268 | $1/8$ | 1.88 | −.87 | 80 | 1 | 4.268 |
| II | 3.67 | $21/4$ | 2.07 | −2.02 | 1000 | .04 | 3.63 |

Both have $J,K>0$. In I the two margins exceed $.00350,.00110$.
In II they exceed $.0006,.0015$, and
$(21/4)\log2-3.63>.009$. This warrants proving the two-place
and rank estimates. [Rate controls](checks.md) include the
finite operator counts, rank losses and norm costs at three
sizes. In the following [finite controls](rates_output.txt)
the limiting counts in (2) are replaced by the actual numbers
of operators, with the rank losses of (R1) and (C2) deducted,
keeping the leading volume rates. Values are rounded.

| $n$ | I first | I second | II first | II second |
| ---: | ---: | ---: | ---: | ---: |
| $10^{12}$ | .003261 | .000979 | .000561 | .001502 |
| $10^{14}$ | .003476 | .001086 | .000622 | .001532 |
| $10^{16}$ | .003501 | .001099 | .000629 | .001536 |

[Separate controls](output.txt) evaluate the primitive volumes
at $n=8,16,24,32$ with dyadically rounded caps.
The estimates are asymptotic and give no effective starting
index.

## 2. Statement

Let $M=-H_1^{-1}H_0$, $D_0=\operatorname{diag}(-j)$ and
$(Uv)_j=v_{j+1}$ with $v_n=0$. Set
$$
 \mathcal K=\{(v,u):u=Mv\},\qquad
 \mathcal L=\{(a',b'):a'=-M^t b'\},
$$
viewed as rational spaces with scalar extension when indicated.
They annihilate one another under the ordinary bilinear pairing.
Write $w=(v,u),\ z=(a',b')$ and
$$
 d=\left\lfloor\sqrt{n/(4m)}\right\rfloor,\qquad
 \mathcal B_j=\{D_0^i U^s:0\le i,s\le j\}.
$$
The notation $Ow$ means apply the same matrix to both components.
Use Euclidean norms at infinity, and at two use the minimum
coordinate valuation $\nu$, with $\nu(2)=1$ and $\nu(0)=+\infty$.
Let $k=\lceil\sqrt n\rceil$ and $k'=\lceil\kappa n\rceil$.

**Theorem (proved here).** For either design, all sufficiently
large integers $n$ and the fixed rational $r$, there are a pair
$w\in\mathcal K\cap\mathbb Z[1/2]^{2n}$ and a pair
$z\in\mathcal L\cap\mathbb Z^{2n}$ as follows.

1. For every $O\in\mathcal B_{2d}$ the pair $(v_1,u_1)=Ow$
   belongs to $\mathcal K$ and satisfies
   $$
   \begin{aligned}
      \|v_1\|&\le e^{(\rho-a+.005)n},&
      \|u_1-Gv_1\|&\le e^{-(a-.005)n},\\
      \nu(v_1)&\ge k-10n,&
      \nu(u_1-\eta v_1)&\ge k .
   \end{aligned}
   $$
   For every $P\in\mathcal B_d$ the pair
   $(a_1,b_1)=P^t z$ belongs to $\mathcal L$ and satisfies
   $$
        \|b_1\|\le e^{(\rho'-b+.005)n},\qquad
        \|a_1+G b_1\|\le e^{-(b-.005)n},\qquad
        \nu(a_1+\eta b_1)\ge k' .
   $$
   In particular a real row error may grow.
2. For fixed $w$, the $3(2d+1)^2$ tests
   $$
                  b'^t Ov,\qquad b'^t Ou,\qquad a'^t Ou,
                    \quad O\in\mathcal B_{2d}                    \tag{3}
   $$
   are jointly independent on the **full** opposite space
   $\mathcal L_{\mathbb C}$. For fixed $z$, the corresponding
   $3(d+1)^2$ tests for $O\in\mathcal B_d$ are jointly
   independent on $\mathcal K_{\mathbb C}$.
3. For the chosen two pairs,
   $$
                  2b'^t Ou-r b'^t Ov=0
                       \quad(O\in\mathcal B_{2d}).                 \tag{4}
   $$
   Use $(v_1,u_1)=Qw$ and $(a_1,b_1)=P^tz$ either with
   $P,Q\in\mathcal B_d$ or with $P=I_n,Q\in\mathcal B_{2d}$.
   Then
   $$
       p=a_1^t u_1,\quad q=b_1^t v_1 \quad\text{are integers},\qquad
       |p-\theta q|\le e^{-\delta n},\qquad
       \nu(p-\theta_2 q)\ge k+k'.                                 \tag{5}
   $$
   For $2G\ne r$ their sizes are
   $O_r(e^{(\rho-\delta)n})$.
4. The choice of $w$ may be made in at least
   $\lfloor 3n/m\rfloor$ linearly independent ways. For each
   such choice there are at least $\lfloor3n/(4m)\rfloor$
   linearly independent choices of $z$. The row choices can
   depend on $w$.

**Conditional test.** Suppose $F(X)=X^2-rX+\sigma$, with
$r,\sigma\in\mathbb Q$, were the minimal polynomial of $G$.
Then all the products in (5) satisfy $p+\sigma q=0$. If
$F(\eta)\ne0$, then
$$
                  \nu(q)\ge k+k'-\nu(F(\eta)).                    \tag{6}
$$
In II this forces $p=q=0$. In particular **all three** tests
in (3) vanish for every selected pair, despite their independence
on the full opposite space. The same necessity holds for
**any** pairs meeting the size, membership and trace conditions.
A nonzero $b'^t Ov$ at unbounded indices under those conditions
would exclude that proposed quadratic. We prove no such
nonvanishing. The [auxiliary test](relations.md) also treats
short linear combinations of products without imposing (4) on
the individual inputs.

## 3. The two lattice volumes

Let $R=[H_0\ H_1]$ and $W(R)$ its full array of maximal
minors. Its rational row space is $\mathcal L$, since $H_1$
is invertible, and its kernel is $\mathcal K$. Let $g>0$
be the rational gcd of $W(R)$, with prime valuations equal
to the respective minima. Thus $W(R)/g$ is a primitive
integer vector. It is the exterior vector, up to sign, of
a basis of the integral row lattice $\mathcal L\cap\mathbb Z^{2n}$.
Indeed this lattice is saturated and its basis extends to a
unimodular one by integer elimination. The exterior vector of
the integral kernel lattice is the complementary array, the
Hodge star of $W(R)/g$ up to sign, by orthogonality and
primitivity.

Here is the local index rule used below. Take an integral basis
matrix $V$ of either lattice, written in columns. Its
$\mathbb Z[1/2]$-span consists of all dyadic rational vectors
in the corresponding space. Apply an invertible linear change
$Q_\infty$ at infinity and restrict at two by
$\nu(Q_2 x)\ge t$ for an invertible dyadic matrix $Q_2$ and
integer $t$. The real volume after the change is
$$
  \left\|\bigwedge^n(Q_\infty V)\right\|_{\mathrm{Eucl}}
       \,2^{nt}\left\|\bigwedge^n(Q_2V)\right\|_2 ,                 \tag{7}
$$
where the exterior arrays consist of $n$-row minors.
Indeed diagonal elimination of $Q_2V$ over the valuation
ring gives elementary divisor valuations $e_i$, with
$\sum e_i$ the minimum valuation of the minors by invariance
under integral invertible operations. The allowed coefficients
form a dyadic lattice of volume $2^{\sum e_i-nt}$ when
$\mathbb Z_2^n$ has volume one. To see the reciprocal real
factor, enclose this lattice between $2^M\mathbb Z_2^n$ and
$2^{-M}\mathbb Z_2^n$ for large $M$. Each allowed residue
class modulo the smaller lattice has a representative in
$2^{-M}\mathbb Z^n$ and gives one coset of $2^M\mathbb Z^n$.
Counting these classes proves (7).

For the column side take
$$
 Q_\infty(v,u)=(e^{-\rho n}v,u-Gv),\qquad
 Q_2(v,u)=(2^{\lfloor l n\rfloor}v,u-\eta v),\qquad t=k .
$$
In $\lfloor l n\rfloor$, $l$ is the dyadic parameter in (1).
For an invertible $Q$ acting on the kernel, its exterior
minors are complementary, up to signs, to those of
$R Q^{-1}$ times $\det Q/g$. This follows from the
complementary minor formula, or by applying $Q$ to a
pair of complementary exterior vectors. Therefore the two
norms in (7) are those of the maximal minors of
$$
       [H(G)\ \ e^{-\rho n}H_1],\qquad
       [H(\eta)\ \ 2^{\lfloor l n\rfloor}H_1]
$$
divided by $g$ and $|g|_2$, respectively. The scalar factor
$1/(g|g|_2)=\prod_{p>2}\|W(R)\|_p$ includes the entire joint
content. Since $nk=o(n^2)$, (A1), (L3) and (L5) give the
volume bound $\exp((-A+o(1))n^2)$.

For the row side use
$$
 Q_\infty(a',b')=(a'+G b',e^{-\rho'n}b'),\qquad
 Q_2(a',b')=(2^{-k'}(a'+\eta b'),b'),\qquad t=0 .
$$
The arrays now come directly from the rows,
with matrices $[H(G)\ \ e^{-\rho'n}H_1]$ and
$[2^{-k'}H(\eta)\ \ H_1]$, and the same divisors as before.
This gives $\exp((-B+o(1))n^2)$. Impose also integrality
of $a'$ at two by requiring $b'\equiv0\bmod2$, sufficient
since $\nu(\eta)=-1$. This costs index at most $2^n$ and
ensures the complete row pair is integral. The needed estimates
are proved in [real.md](real.md) and [local.md](local.md).

## 4. Selecting the pairs

In a Euclidean lattice of volume $V_0$ in dimension $n$, a
ball of radius $R_0/2$ has a translate containing at least its
volume divided by $V_0$ lattice points, by integration over a
fundamental cell. Taking differences from a fixed member
gives distinct lattice points of norm at most $R_0$.
The log volume of the ball is $n\log R_0+O(n\log(n+2))$
by comparison with cubes.

Use $R_0=e^{-an}$ on the column side and $R_0=e^{-bn}$ on
the row side after the corresponding real change. This gives
sets with log counts at least $(A-a+o(1))n^2$ and
$(B-b+o(1))n^2$. On each impose the [boundary conditions](boundary.md#1-boundary-conditions)
of the appropriate weight, retaining the largest common
fiber of their values and taking differences. There are
$O(\sqrt n)$ conditions, each with integral coefficients
of size $\exp(O(n))$. The points have real size $\exp(O(n))$
and common denominator at most $2^{10n+1}$ by their dyadic
restrictions. Each value has $\exp(O(n))$ possibilities.
The loss is $o(n^2)$ in the log count. All imposed local
conditions persist under differencing and integer combinations.
The real norms after this step increase by at most a factor two.

The projection onto $v$ is injective on the graph. After
multiplying by $2^{10n}$ the projected points are integral with
norm at most $2e^{(\rho+10\log2-a)n}$. An integral set of
norm at most $L$ in a real span of dimension $s$ has cardinality
at most $(1+2L)^s$ by disjoint balls of radius $1/2$.
The span here thus has rational dimension at least
$$
                 \left(\frac{A-a}{\rho+10\log2-a}-o(1)\right)n.
$$
By (2) this exceeds $3(2d+1)^2$ plus the $o(n)$ nullity
allowance in [the selection argument](boundary.md#2-the-three-tests).
Apply that argument to a basis from these points. It supplies
the claimed number of independent choices of $w$, each with
independent tests and obtained using coefficients at most
$3(2d+1)^2+1$. The selection and all operators used cost at
most $8n(2d+1)^2 n^{2d}$ in real norm including the preceding
factor two, with log $o(n)$. This is absorbed by $.005 n$ in
the log bounds. The operator matrices are integral.

Fix such a $w$. On the row set, the $(2d+1)^2$ left sides in
(4) lie in $(\operatorname{den}(r)\,2^{10n+1})^{-1}\mathbb Z$.
Their absolute values are at most
$O_r(e^{(\rho+\rho'-a-b+.005)n})$. Thus the number of
possibilities for each has log at most $(S+o(1))n$.
Retain the largest common fiber and take differences once
more. This gives (4) and a log count at least
$(B-b-S/m+o(1))n^2$. The injective projection onto integral
$b'$ now has norm at most $4e^{(\rho'-b)n}$.
The same packing and selection arguments, using $K>0$ in
(2), give the required independent choices of $z$ and the
row bounds. In this case a factor $16n(2d+1)^2 n^{2d}$
also accommodates the extra differencing. All test
independences extend to the complex spaces by a nonzero minor.

## 5. Products and nonvanishing

The products $PQ$ are in the integral span of $\mathcal B_{2d}$
by [the boundary proof](boundary.md). Thus the transformed
pairs in item 3 obey
$$
     b_1^t u_1=-a_1^t v_1=r q/2 .
$$
For either local target $X$ one has
$$
\begin{aligned}
 (a_1+X b_1)^t(u_1-Xv_1)&=p-(X^2-rX)q,\\
 2 b_1^t(u_1-Xv_1)&=(r-2X)q,\\
 2(a_1+X b_1)^t v_1&=(2X-r)q .
\end{aligned}                                                       \tag{8}
$$
At $X=\eta$ the second line and the integrality of $b_1$
give $\nu(q)\ge k+1-\nu(r-2\eta)$ since $\eta$ is
irrational by [the local proof](local.md#3-two-dyadic-weights).
The first line then gives integrality of $p$ at two for large
$n$. Both are dyadic rationals, hence integers. The first
line at both places proves (5), and at $X=G$ the last
line gives the claimed size of $q$ for $2G\ne r$.

If $F(G)=0$ as in the conditional test, then
$p+\sigma q$ is in $(\operatorname{den}\sigma)^{-1}\mathbb Z$
and tends to zero. Hence it vanishes for all sufficiently
large $n$. The dyadic part of (5) now gives (6).
In II the lower bound $|q|\ge2^{k+k'-\nu(F(\eta))}$
for nonzero $q$ contradicts its size bound, since $2G\ne r$
for an irreducible quadratic. This proves the test.

**A limitation even before the quadratic hypothesis.**
In II assume $2G\ne r$. All nonzero pairs $(p,q)$ at large
sizes $n\le n'\le1.013n$ have a common ratio. Indeed any
nonzero pair has $q\ne0$ by (5). For two such pairs the
integer $pq'-p'q$ has ordinary size
$O_r(e^{3.63n'-.04n})$ by (5), and valuation at least
$(21/4)n$ by the same formula. Since
$$
             3.63\cdot1.013-.04<(21/4)\log2,
$$
it vanishes. Consequently nonzero pairs along an unbounded
increasing sequence with successive size ratios at most
$1.013$ would imply that $\theta$ and $\theta_2$ both equal
a fixed rational value. For $\theta$ use (5) and $|q|\ge1$.
For $\theta_2$ use $\nu(q)\le3.63n/\log2+O_r(1)$ in (5).

**Conditional strengthening.** The same conclusions hold
with ratio $1.93$ if the $v,b'$ coordinates have a common
positive odd divisor $D_n$ at each size in $\mathbb Z[1/2]$,
with $\log\gcd(D_n,D_{n'})\ge(5/3-o(1))n$ uniformly for
$n\le n'\le1.93n$. In fact $q$ is then divisible by $D_n^2$.
The cross determinant has an additional odd divisor of
log size at least $(10/3-o(1))n$ and
$3.63\cdot1.93-.04<10/3+(21/4)\log2$.
The missing nonvanishing test for a proposed unmatched
quadratic only requires unbounded indices and uses
neither this extra hypothesis nor upper bounds on gaps.
