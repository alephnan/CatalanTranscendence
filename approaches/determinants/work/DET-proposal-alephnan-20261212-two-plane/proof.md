# Short graph columns on an exact prefix

## 1. Rate check

Write $G=L(2,\chi_{-4})=\sum_{k\ge0}(-1)^k/(2k+1)^2$,
$c_k=4^{-k}\binom{2k}{k}$ and
$\eta=\frac12\sum_{k\ge0}1/((2k+1)^2c_k)\in\mathbb Q_2$.
We use the [rational pencil (L1)](local.md) on $0,\ldots,n-1$,
$H(X)=H_0+XH_1$, with $H_1=4\operatorname{diag}(1/c_i)$.
Let $M=-H_1^{-1}H_0$, $D_0=\operatorname{diag}(i)$ and
$\nu=\nu_2$ with array valuation the minimum entry valuation.
Let $k=\lceil\sqrt n\rceil$, $m=\lfloor\tau n\rfloor$ and
$L=\log 2$. All real norms are Euclidean unless specified.
For the parameter choices $\tau,r,\ell,a$ below define $\mathcal C_n$ to consist of
all $(v,u)\in\mathbb Z[1/2]^{2n}$ with
$$
\begin{aligned}
 Mv&=u,\quad MD_0v=D_0u,\qquad v_i=u_i=0\quad(i\ge m),\\
 \nu(v)&\ge k-\lfloor\ell n\rfloor,\qquad \nu(u-\eta v)\ge k,\\
 \|(e^{-rn}v,u-Gv)\|&\le e^{-an}.                                    \tag{1}
\end{aligned}
$$
Thus the missing labels are exact simultaneous zeros in two
rational vectors. The volume criterion before any dimension
feedback is
$$
\begin{aligned}
 A&=D_\tau-(8/3+L)+L_\tau+B_\tau(\ell)L,\\
 Q&=A-(2\tau-1)a>0,\qquad H=r-a+\ell L .                             \tag{2}
\end{aligned}
$$
Here $D_\tau$ is the certified real gain, $L_\tau$ the reduction
of the odd cost and $B_\tau$ the dyadic gain in
[(S1)–(S3)](support.md). At $\tau=1$ use
$D_1=D(r)$ in [(A1)](real.md), $L_1=0$ and
$B_1(\ell)=5-(10-\ell)^2/24$. We give exact comparisons in
[the rate check](rates.py), and [finite-size rates](checks.md)
with primitive content at four sizes.

**Theorem (proved here).** Each row below is valid for every
sufficiently large integer $n$. In that row,
$\log|\mathcal C_n|\ge q n^2$ and the rational span of its
columns has dimension at least $qn/(H+o(1))$. For the two
full-support rows the label interval in (1) allows all labels.

| row | $\tau$ | $r$ | $\ell$ | $a$ | $D_\tau$ | $q$ |
|---|---:|---:|---:|---:|---:|---:|
| P | $4/7$ | 2.11 | $34/7$ | .035 | .750 | .0013 |
| Q | $7/12$ | 2.11 | 5 | .17 | .765 | .003 |
| R | $5/8$ | 2.11 | 5.5 | .51 | .822 | .004 |
| S | $2/3$ | 2.11 | 6 | .73 | .884 | .006 |
| A | 1 | 1.6 | 3.25 | .0247 | 1.233 | .00001 |
| B | 1 | 2.11 | 4 | .56 | 1.505 | .011 |

Rows P–S and B satisfy (2) with $Q>q$. Row A uses an improved
dimension in §4. It has $Q<0$ at the displayed $a$ with the
stated cap estimate and no feedback.

1. Every nonzero member of any row has $v,u$ independent.
2. In A all coordinates $i\ge .959n$ vanish simultaneously.
   In B the pairs $(v_i,u_i)$ for **all** columns and labels
   $i\ge .945n$ lie on one rational line through zero at each
   size. Moreover at arbitrarily large integers $N$ they all
   vanish throughout $N\le n\le1.002N$. Neither statement
   requires any hypothesis on the algebraic degree of $G$.
3. In B concatenate any finite selection of columns into two
   vectors $V,U$, including at least one nonzero column.
   The plane $\operatorname{span}_{\mathbb Q}\{V,U\}$ is the
   exact common kernel of the equations $y^t X=0$ over
   integer $y$ with $y^t U=0$, $\|y\|_1\le e^{2.19n}$ and
   at most three nonzero entries. One can choose a basis
   of equations from this set with two fixed pivot labels.

These are short simultaneous approximations in a restricted
graph. An individual coordinate can be zero. In particular the
independence in 1 does not establish nonvanishing against a
second graph subject to trace conditions. The [comparison
in §6](#6-use-and-limits) gives the resulting rate test.

## 2. Primitive volume

Retain just the first $m$ slots of each vector, deleting the
prescribed zeros. We temporarily omit the $D_0$ equation.
The remaining graph is the kernel of
$R_m=[(H_0)_{:,P}\ \ (H_1)_{:,P}]$, $P=[0,m-1]$, of
dimension $d=2m-n$ by [the rank calculation](support.md).
Let $g>0$ be the rational gcd of its maximal minors, whose
prime valuations are the respective minima. The integral
kernel lattice is saturated and its basis extends to an
integral unimodular basis by integer elimination.
Its exterior vector is therefore primitive. It is the Hodge
star of $W(R_m)/g$ up to sign by orthogonality and
primitivity, where $W$ denotes the array of maximal minors.

Here is the local index rule used below. Take an integral basis
matrix $V$ of the kernel lattice, written in columns. Its
$\mathbb Z[1/2]$-span consists of all dyadic rational vectors
in the corresponding space. Apply an invertible linear change
$Q_\infty$ at infinity and restrict at two by
$\nu(Q_2 x)\ge t$ for an invertible dyadic matrix $Q_2$ and
integer $t$. The real volume after the change is
$$
  \left\|\bigwedge^d(Q_\infty V)\right\|_{\mathrm{Eucl}}
       \,2^{dt}\left\|\bigwedge^d(Q_2V)\right\|_2 ,                 \tag{3}
$$
where the exterior arrays consist of $d$-row minors.
Indeed diagonal elimination of $Q_2V$ over the valuation
ring gives elementary divisor valuations $e_i$, with
$\sum e_i$ the minimum valuation of the minors by invariance
under integral invertible operations. The allowed coefficients
form a dyadic lattice of volume $2^{\sum e_i-dt}$ when
$\mathbb Z_2^d$ has volume one. To see the reciprocal real
factor, enclose this lattice between $2^M\mathbb Z_2^d$ and
$2^{-M}\mathbb Z_2^d$ for large $M$. Each allowed residue
class modulo the smaller lattice has a representative in
$2^{-M}\mathbb Z^d$ and gives one coset of $2^M\mathbb Z^d$.
Counting these classes proves (3).

Take
$$
 Q_\infty(v,u)=(e^{-rn}v,u-Gv),\qquad
 Q_2(v,u)=(2^{\lfloor \ell n\rfloor}v,u-\eta v),\qquad t=k .
$$
For an invertible $Q$ acting on the kernel, its exterior
minors are complementary, up to signs, to those of
$R_m Q^{-1}$ times $\det Q/g$. This follows from the
complementary minor formula, or by applying $Q$ to a
pair of complementary exterior vectors. Therefore the two
norms in (3) are those of the arrays
$$
 e^{(n-m)rn}W(R_m(G,e^{-rn})),\qquad
 2^{-(n-m)\lfloor\ell n\rfloor}
           W(R_m(\eta,2^{\lfloor\ell n\rfloor}))
$$
divided by $g$ and $|g|_2$, respectively. Indeed the first
pool in $R_m Q^{-1}$ has scaling $e^{rn}$ or
$2^{-\lfloor\ell n\rfloor}$, respectively. Factoring this
out of all $n$ rows and including $\det Q$ leaves the two
scalars displayed. The arithmetic factor by the product
formula is
$$
              \frac1{g|g|_2}=\prod_{p>2}\|W(R_m)\|_p .
$$
By the [rectangular estimates](support.md), or for $m=n$ by
[(A1)](real.md), [(L3) and (L5)](local.md), the volume is at
most $\exp((-A+o(1))n^2)$, since $dk=o(n^2)$.

## 3. Counting and rank

In a dimension $d$ Euclidean lattice of volume $V_0$, a ball
of radius $R_0/4$ has a translate containing at least its volume
divided by $V_0$ lattice points, by integration over a fundamental
cell. Taking differences against a fixed member gives that many
distinct lattice points of norm at most $R_0/2$. With
$R_0=e^{-an}$ the log volume of the ball is
$-adn+O(n\log(n+2))$ by comparison with cubes.
This gives log count at least $(Q+o(1))n^2$.

Impose the rational equation $[D_0,M]v=0$, equivalent here
to the second equation of (1) on the original $n$ labels.
It suffices to set $\sum v_i=\sum T_i v_i=0$, since
$(i-j)(H_0)_{ij}=T_i-T_j$ and $D_0$ commutes with $H_1$.
The two sums have at most $\exp(O(n))$ joint values by (1)
and the common denominators in [the local proof](local.md#2-odd-primes).
Thus taking differences within a largest fiber gives (1)
with the same lower log rate. All linear conditions imposed
at finite primes are preserved. This proves the claimed counts
directly when $Q>q$. If the span has dimension $b$, there
are $b$ coordinates of $v$ that distinguish all its members
since $u=Mv$. Each has at most
$\exp((H+o(1))n)$ values by the dyadic denominator and real
size in (1), giving the dimension bound from the count.

Here is an independence check for each column. Put
$f(i)=\nu(i!)$, $w_i=i+f(i)$. For the coefficient of $Y^j$
in $\det H(\eta+Y)$, set $t=n-j$. Its valuation equals
$$
 \sum_{i<j}(2+w_i)+t(2t-1)+\sum_{i<t}(w_i+4f(i)).
$$
Indeed among the subsets of $j$ slope columns the unique
minimum occurs at the first $j$ labels, leaving consecutive
remaining rows and columns, by (L4)'s proof. Consecutive
valuation differences are strictly increasing in $j$, since
$w_i$ is strictly increasing and $f(i)$ nondecreasing.
Any dyadic root must therefore be simple. At the root,
which is nonzero by (L4), the minimal term valuation must
occur twice and the two minimizing indices are consecutive.
Applying $Y\,d/dY$ minus the smaller index times the identity
leaves just one term of minimal valuation, so the derivative
does not vanish. In particular each rational eigenvalue
of $M$ is simple, since $H(X)=H_1(XI-M)$.
If $u$ is proportional to nonzero $v$, both $v$ and $D_0v$
lie in the same eigenspace, so $v$ would be supported on one
label. This is impossible because the off-diagonal entries
of $H_0$ are strictly positive by (L2).

## 4. Large labels and volume feedback

Use the two products $E_n,E_n(t)$ of (P1) in
[the coordinate proof](profile.md), with $h=1/128$.
Each input in (1) qualifies since $MD_0v=D_0u$.
For a fixed $1/2\le t\le1$, a nonzero $v_i$ at $i\ge tn$
must therefore satisfy
$$
 \log|v_i|\ge(4t-h-\ell L+o(1))n.
$$
Consequently if $4t-h>H$, then $v_i=0$ on this suffix.
At $a\ge0$ that also forces $u_i=0$, since it lies in
$2^k\mathbb Z$ and has modulus at most one.

For A first apply §3 at $a=0$, giving a set of log count at
least $(A+o(1))n^2$ inside the radius-one ball. At $t=.9655$
we have $4t-h>r+\ell L$, giving the simultaneous zero suffix.
These columns therefore span dimension at most
$(2t-1)n+O(1)$ by the rank proof for $R_m$ with
$m=\lceil tn\rceil$ (that proof needs just $n/2<m\le n$).
Cover their unit ball in the transformed real coordinates by
at most $(1+4e^{an})^{(2t-1)n+O(1)}$ balls of radius
$e^{-an}/2$, now taking $a=.0247$. Indeed use a maximal
separated set at that distance and bound its cardinality by
the disjoint balls of half that radius. Differences in a
largest part give (1) with log rate at least
$A-(2t-1)a>q$. The threshold applies again at $t=.959$,
as claimed.

For B take $t=.945$ and $c=1.002$. Consider any two columns
at sizes $n\le n'\le cn$, the second denoted by primes.
For $i\ge tn,\ j\ge tn'$ let $Z=v_i u'_j-u_i v'_j$.
It is divisible in $\mathbb Z[1/2]$ by
$\gcd(E_n(t),E_{n'}(t))$ and
$$
 \nu(Z)\ge k+k'-\lfloor\ell n'\rfloor,\qquad
 |Z|\le 2e^{(r-a)n'-an}.
$$
Indeed subtract $\eta$ times the first coordinate from the
second at two, and $G$ times the first at infinity.
By (P2) a nonzero result requires
$4t-ch\le cH-a+o(1)$, contradicted by the strict numerical
inequality. This proves collinearity, including across sizes.

Call a size active if there is a nonzero pair on this suffix.
If every sufficiently large integer $N$ had an active size
in $[N,cN]$, we could take a slightly larger constant $c'>c$
still satisfying the strict inequality. Then consecutive
active sizes have ratio at most $c'$ eventually by taking
$N$ one more than the preceding active size. All large active
sizes would share a fixed rational line. Every nonzero pair
on the suffix has $v_i\ne0$. Moreover
$$
     \nu(v_i)L\le (r-a-4t+h+o(1))n ,
$$
since its ordinary modulus is at least $2^{\nu(v_i)} E_n(t)$.
Thus $\nu(v_i)$ tends to minus infinity. The common rational
ratio $u_i/v_i$ converges dyadically to $\eta$, contradicting
the [irrationality proved at the end of the local calculation](local.md).
This proves the assertion about intervals of inactive sizes.

## 5. Equations for the common plane

In B set $\beta=2.19$. For any integer $y$ with
$\|y\|_1\le e^{\beta n}$ and $y^t U=0$, let $z=y^t V$.
By (P1) we have $E_n\mid z$
in $\mathbb Z[1/2]$. We also have
$\nu(z)\ge k+1$ since $\nu(\eta)=-1$ and (1) holds.
But $|Gz|\le e^{(\beta-a)n}$ and
$\beta-a<5/3-h$, so $z=0$ for sufficiently large $n$.

Choose two pivot positions whose pairs are independent,
available by §3. For each other position use it and the
pivots, and consider sums of these three $U$ entries with
coefficients from zero through $\lfloor e^{\beta n}/3\rfloor$.
All entries of $U$ have dyadic denominator at most
$2^{\lfloor\ell n\rfloor+1}$ and modulus at most
$O(e^{(r-a)n})$. The possible sums number at most
$\exp((H+\beta+o(1))n)$. As $2\beta>H$, two triples give
the same sum. Their difference is a nonzero equation of
the required size annihilating $U$, hence also $V$. The
third coefficient must be nonzero by independence at the
pivots. These equations are therefore independent and cut
out exactly the claimed plane. All bounds are uniform in
the number of concatenated columns.

## 6. Use and limits

The simultaneous zeros let one restrict any second-graph
pairing to a prescribed prefix. If $b$ is an opposite input,
even linear independence of $v,u$ says nothing by itself
about $b^t v$ under an exact relation
$2b^t u-r_0 b^t v=0$ for fixed rational $r_0$. When that
pairing vanishes both products vanish. The plane in §5
locates the short integer relations involving arbitrary
column entries, without assuming that $b$ is short at this
scale.

Here is also a numerical comparison to the concurrent
[design II](scope.md) using the full-support estimate.
Use the following two-volume inequalities as a benchmark,
with $C=5.268$, $\kappa=21/4$, $r=3.67$, $\ell=10$:
$$
\begin{aligned}
 A_* &= D(r)-\Lambda+5L,\qquad
 B_*=2\log3-\Lambda+(5/6-\kappa/6-\kappa^2/24)L,\\
 \delta&=a+b-.01,\qquad T=r+C+10L-\delta,\\
 J &= (A_*-a)/(r+10L-a)-3/M_0,\\
 K &= (B_*-b-T/M_0)/(C-b)-3/(4M_0).
\end{aligned}
$$
These ratios compare the rates left after the height and
trace budgets with the required dimension fractions.
The dyadic terms are the two weights in (L5).
Taking $a=2.11$, $b=-2.02$ and $M_0=800$ gives
$\delta=.08$, $J>.00035$, $K>.0008$ and
$\kappa L>r-\delta$. This increases the numerical error
exponent from .04 and the dimension target from $3/1000$
to $3/800$ in that comparison. The older real lower bound
$2\log3(2r/C-(r/C)^2)$ in place of $D(r)$ gives $J<0$ here.
Only inequalities are compared. No existence or rank
result from that manuscript is assumed, and the smaller
support parameters are separate designs. A nonzero product
at the required real and dyadic sizes remains open. No
degree of $G$ is excluded by this theorem.
