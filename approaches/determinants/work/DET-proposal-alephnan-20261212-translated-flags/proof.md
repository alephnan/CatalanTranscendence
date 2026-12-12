# Comparing two shifts in growing symmetric powers

## 1. Rate check

The proposed test is to carry a determinant estimate for
$G=L(2,\chi_{-4})$ to all its conjugates under a hypothetical
algebraicity assumption. The [mixed moments](moments.md) have
two ordered flags of local data. Changing the scalar input
changes their relative position by a shear $v\mapsto v+\tau p$.
The idea is to use symmetric powers and distribute the directions
over a long grid of translates. Translation would lose only the
boundary of the grid. If this worked in the two flags, one could
try to preserve the leading analytic rate at all embeddings.

Here we test a prerequisite of **preserving the flag distances
up to lower order**. The sum of squared displacements for complete
reversal of the $v,p$ orders on all binary pieces in degree $m$ is
$$
              R_m=2\binom{m+4}{5}\sim m^5/60.                         \tag{1}
$$
This is also the scale on which a squared difference of two
centered weight lists in a common basis grows under the symmetric
power, as [calculated below](moments.md). We test for total
squared mismatch $o(R_m)$ at two different shifts. We allow
a loss of transversality with the opposite polynomial flag if
its squared cost is also $o(R_m)$. The closer predecessor
[on exact horizontal maps][shear] deals with a fixed pair of
marked subspaces or an exact change of the shear. We allow unrelated
bases at the two ends and errors growing with the dimension.

**Result (obstructed, rung none).** For the model of §§2–3 the
liminf of the sum of the three costs divided by $R_m$ is at least
$8/18117$. If transversality is exact, the two shift costs alone
give at least $4/6039$. If a transverse choice aligns one shift
exactly, every other shift incurs the **full** cost $R_m$.
All bounds hold for arbitrary nonzero differences of the shifts,
even differences tending to zero.

The following lower bounds use the actual integer block sizes in
§5, rounded down to parts per million of $R_m$.

| $m$ | Dimension | Two shifts and transversality | Two shifts if transverse |
| ---: | ---: | ---: | ---: |
| 36 | 9,139 | 840 | 1260 |
| 120 | 302,621 | 561 | 842 |
| 360 | 7,906,261 | 506 | 760 |
| 1080 | 211,120,381 | 489 | 734 |

These are bounds on **flag distances**. The determinant test itself
needs a negative sum of normalized log bounds over all places.
For example, the [four-component proposal, (1)][dual] gives a
physical surplus of $31.3$ per $N^2$ in a particular normalization.
There is no deduction here that the cost in the table consumes that
surplus. The full energy depends on the interpolation between the
flags, and finite places and rank must be checked again after
changing the construction. Stop the proposed strategy of making
all three distance errors negligible by increasing the symmetric
power. A strategy accepting a positive change in these distances
requires a new analysis.

## 2. Two systems of polynomial flags

All vector spaces in the proof are complex. For each $D\ge0$,
let
$$
          L_j=\mathbb C[z]/(z^{D-j+1}),\qquad 0\le j\le D.
$$
Set $d=D-j$ when discussing a single space. Let $F_j(k),G_j(k)$
be two complete increasing flags in $L_j$, indexed by dimension
$0\le k\le d+1$. The letter $G_j$ in this proof denotes a flag.
Write $\pi$ for truncation to the next space and use $z$ for
multiplication into the preceding space. Assume just
$$
 \pi F_j(k)\subseteq F_{j+1}(k),\qquad
           zG_{j+1}(k)\subseteq G_j(k+1),
 \qquad 0\le j<D,\quad 0\le k\le D-j.                              \tag{2}
$$
For $\tau\in\mathbb C$ let $G_j^\tau(k)=e^{\tau z}G_j(k)$ with the
exponential truncated in $L_j$. These flags also satisfy the
second inclusion. The [application](moments.md) gives one such
system for every $D=0,\dots,m$ from just two local unipotent
actions. There is **no compatibility required between different
$D$**.

At dimension $k$ use the defects
$$
 \delta_j^\tau(k)=k-\dim(F_j(k)\cap G_j^\tau(k)),\qquad
 b_j(k)=\dim(F_j(k)\cap z^k L_j).                                    \tag{3}
$$
In particular $b_j(k)=0$ means that the first $k$ coefficients
are free coordinates on $F_j(k)$.

For any two complete flags $F,G_*$ in dimension $d+1$, number
their successive increments $0,\ldots,d$. Take a basis in the
order of $F$ which after permutation is in the order of $G_*$.
Denote by $\rho(i)$ the position of vector $i$ in $G_*$. Such a
basis exists. In each intersection of prefix spaces, take a
complement to the sum of the intersections with one index
lower. Induction gives a direct sum decomposition on each
rectangle of indices, since the two preceding rectangles intersect
in their common preceding rectangle. The increments have every
row and every column sum one, and so determine the permutation
uniquely. Put
$$
   B(F,G_*)=\sum_{i=0}^d(i-\rho(i))^2,\qquad
   R(d)=\sum_{i=0}^d(2i-d)^2=2\binom{d+2}3 .
$$
Let $P_j$ list $z^d,z^{d-1},\ldots,1$ in that order. Define
$$
   B_j^\tau=B(F_j,G_j^\tau),\qquad
   A_j=R(d)-B(F_j,P_j).
$$
The latter equals $\sum_i (i-(d-\rho(i)))^2$ for the permutation
relative to $P_j$, by expansion. This measures departure from
opposition, with zero the transverse case.

For two distinct shifts $\lambda,\mu$ the sum to be bounded is
$$
        \mathcal D_m=\sum_{D=0}^m\sum_{j=0}^D
                       (B_j^\lambda+B_j^\mu+A_j).                  \tag{4}
$$
The data can all depend on $m$. In the inner sum we suppress $D$.
The normalization is
$\sum_{D=0}^m\sum_{j=0}^D R(D-j)=R_m$ by summing binomial
coefficients. By replacing $G$ throughout by $G^\lambda$ we may
use the two shifts $0,\tau$ with $\tau\ne0$.

## 3. A finite inequality

For a block starting at any index $a$, relabel $a,\ldots,a+h-1$
by $0,\ldots,h-1$ and replace $D$ by $D-a$. Thus on this block
the dimensions are $D+1,\dots,D-h+2$. Let $h\ge1$ and $D\ge6h$.
For $h\le k\le4h$ put $\ell_j=k+h-1-j$. We claim
$$
 \sum_{j=0}^{h-1}\big(
 \delta_j^0(k)+\delta_j^\tau(k)+2b_j(k)
       +\delta_j^0(\ell_j)+\delta_j^\tau(\ell_j)\big)
   \ \ge\
   \left\lfloor\frac{(h+1)^2}4\right\rfloor
    -\left\lfloor\frac{(2h-k)_+^2}4\right\rfloor .                  \tag{5}
$$
Here $r_+=\max(0,r)$. The proof uses the following operators on
$\oplus_{j<h} L_j$. Represent a tuple by
$f(w,z)=\sum_{j<h}w^j f_j(z)$, discarding terms of total degree
above $D$. Let $C$ multiply by $e^{-\tau w}$ and discard powers
$w^j$ with $j\ge h$. Let $Y$ substitute $w+z$ for $w$ on
representatives of $w$-degree below $h$. These are well-defined
linear maps with the stated order of operations. Consider
$$
                    M=e^{\tau z}YC-CY .                            \tag{6}
$$
In the untruncated formal identity the two terms cancel. Truncation
in $w$ leaves a matrix whose low coefficients have a large defect
while it is injective on sufficiently short initial segments.

The [matrix calculation](matrix.md) proves both facts we need.

1. Requiring $Mf=0\bmod z^k$ on every component imposes at most
   $hk-L$ equations, where $L=\sum_{i=0}^{h-1}\min(k,2i+1)$.
2. If $Mf=0$ in the indicated direct sum, then each $f_j$ is
   divisible by $z^k$.

## 4. Proof of (5)

Begin with $f\in U_k:=\oplus_{j<h}F_j(k)$, of dimension $hk$.
For any common dimension $r$ used below, $C U_r=U_r$ by the
first inclusion of (2) and triangularity. Require that $f$ and
$Cf$ both belong to $\oplus G_j(k)$. This costs at most
$2\sum_j\delta_j^0(k)$ equations. By the second inclusion of (2),
$Yf$ and $YCf$ now have component $j$ in $G_j(\ell_j)$.
Indeed a term from component $i\ge j$ multiplies by $z^{i-j}$
and a scalar. Require further that $Yf$ and $e^{\tau z}YCf$ both
belong to
$$
                         W=\bigoplus_{j<h} F_j(\ell_j).
$$
This costs at most $\sum_j(\delta_j^0(\ell_j)+\delta_j^\tau(\ell_j))$.
Then $Mf\in W+CW$.

For $r=\lfloor h/2\rfloor$, both $W$ and $CW$ have at most
$\sum_{i=0}^{h-1}(i-r)_+$ dimensions modulo $U_{k+r}$. Hence
$$
        \dim(W+CW)\le hk+T,\qquad
        T=hr+2\sum_{i=0}^{h-1}(i-r)_+
          =\sum_{i=1}^{h-1}\min(h,2i).
$$
Projection onto the first $k$ coefficients of each component
has rank at least $hk-\sum_j b_j(k)$ on $W+CW$ since it contains
$U_k$. After imposing $Mf=0\bmod z^k$ at a cost of at most $hk-L$
equations, the remaining possibilities for $Mf$ therefore have
dimension at most $T+\sum_j b_j(k)$. Use that many more equations
to make $Mf=0$. The surviving input space has dimension at most
$\sum_j b_j(k)$ by the second fact after (6).

Comparing total costs with the initial dimension $hk$ gives
$$
 \sum_{j<h}\big(
   2\delta_j^0(k)+2b_j(k)+\delta_j^0(\ell_j)+\delta_j^\tau(\ell_j)
             \big)\ge L-T .
$$
Repeat with $G^\tau$ and $-\tau$, then average. The identities
$h^2-T=\lfloor(h+1)^2/4\rfloor$ and
$h^2-L=\lfloor(2h-k)_+^2/4\rfloor$ follow by summing odd integers
or their excess over $k$. This proves (5).

## 5. Summing the inequality

Let $S_h$ be the sum of the right side of (5) from $h$ through
$4h$. Then
$$
 S_h=(3h+1)\left\lfloor\frac{(h+1)^2}4\right\rfloor
            -\sum_{i=1}^h\left\lfloor\frac{i^2}4\right\rfloor
              \ \ge\ \frac23 h^3 .
$$
For the inequality use $h^2/4+h/2$ in the positive term and
$h(h+1)(2h+1)/24$ in the subtracted term.

For each permutation in §2 the defect at position $k$ counts the
indices $i<k$ with $\rho(i)\ge k$. Summing over $k$ gives
$\tfrac12\sum_i|i-\rho(i)|$, since the total displacement is zero.
For $b_j(k)$ use the reversed positions $d-\rho(i)$ relative to $P_j$,
since its prefix of dimension $d+1-k$ is $z^k L_j$. As $k$ varies,
each defect in (5) occurs at most twice counting its coefficient.
Consequently the sum of the absolute displacements for the three
comparisons on the block is at least $S_h$. Cauchy–Schwarz gives
$$
 \sum_{j<h}(B_j^0+B_j^\tau+A_j)\ \ge\
 \frac{S_h^2}{r_*\,(h(D+1)-h(h-1)/2)} ,
 \qquad r_*=
 \begin{cases}
 2&\text{if every } b_j(k)=0,\\
 3&\text{in general}.
 \end{cases}                                                       \tag{7}
$$

For one layer with original parameter $D$, take $h=\lfloor D/6\rfloor$
and apply (7), then repeat on the unused slots with $D-h$ in place of
$D$. Stop when $h=0$. For $r_*=3$, the first block alone gives
at least $4 h^5/(27(D+1))$. For each fixed successive block the
remaining input size is asymptotic to $(5/6)^aD$ as $D\to\infty$,
where $a$ counts the blocks used previously. Divide by
$\sum_{d=0}^D R(d)=2\binom{D+3}4\sim D^4/12$. Taking any fixed
number of blocks, then the limit inferior, then letting the number
of blocks tend to infinity gives a lower bound on the ratio of
$$
             \frac{12\cdot4}{27\cdot 6^5}
                   \frac{1}{1-(5/6)^4}=\frac8{18117}.             \tag{8}
$$
The finite right sides are uniform over systems and nonzero shifts,
so summing the layers gives the same lower bound on
$\liminf \mathcal D_m/R_m$. Indeed the bounded initial layers have
vanishing relative weight. The transverse case multiplies the
bound by $3/2$. The [replay](replay.py) uses (7) without the two
relaxations in (8), rounding each block contribution down to
millionths before the final division. See [the output](output.txt).

## 6. Exact alignment

Suppose in one layer that $F_j=G_j$ at every $j$ and $F_j$
is transverse, meaning every $b_j(k)=0$. For $d=D-j>0$ and
$1\le k\le d$, the two inclusions of (2) give
$$
                         zF_j(k)\subset F_j(k+1)
$$
in the ring $L_j$. A generator $f$ of $F_j(1)$ has nonzero
constant term. Thus $F_j(k)$ is exactly the span of $f,zf,\ldots,
z^{k-1}f$, since these vectors already have rank $k$. After
dividing both flags by $f$, the second flag shifted by $\tau\ne0$
lists $e^{\tau z}z^i$ against the ordinary monomials.

These flags are opposite. For $1\le k\le d$ a relation between the
first $k$ ordinary powers and the first $d+1-k$ shifted powers
would give
$P(z)+e^{\tau z}Q(z)=0\bmod z^{d+1}$ with
$\deg P<k$ and $\deg Q<d+1-k$. Differentiate $k$ times.
The result forces $(\partial_z+\tau)^k Q=0$ because that polynomial
of degree $<d+1-k$ vanishes to order at least $d+1-k$. The operator
is triangular with nonzero diagonal. Hence $Q=P=0$. This gives
$B_j^\tau=R(d)$ including the vacuous case $d=0$, proving the exact
claim of §1.

[dual]: https://github.com/alephnan/CatalanTranscendence/blob/caac4ed7867edf26f0407ce74e529fd7b5f8e1aa/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/proof.md
[shear]: https://github.com/alephnan/CatalanTranscendence/blob/aed896787ca0e7009e19f0d5b129fc7172e46b26/approaches/determinants/work/DET-proposal-alephnan-20261212-shear/proof.md
