# Analytic estimate on a common arc

## 1. Quantifiers and notation

This note gives a proposed derivation of (2) of [the main proof](proof.md)
from the fixed curve and local estimates below. It uses Sean Litsey's
four-component Riemann–Hilbert method, in particular the deformation
of the positive weights, the choice of six determinant ratios and
the limit argument in [G239, §§5–7][lit]. We give the details since
a bound on the unperturbed determinant by itself does not control
the deleted minors or the larger disk used here.

Write $k=N/128$, $n=7424k$ and use the other nominal integers of
[§2](proof.md) at the same scale. In this note an actual tuple
$(m,B,Q,G_0,H_0,C_0)$ differs from $(n,b,q,g,h,C)$ by one of a
fixed finite set of integer offsets. In particular $G_0$ is an
index. We write $G$ for Catalan's constant only. For large $k$,
$2G_0+1<m$, $B,Q,H_0\ge1$ and $C_0>m+G_0+1$. Write
$$
 d(z)=\sqrt{z-1}\sqrt{z+1},\qquad Z(z)=z+d(z),\qquad
 J(X)=(X+X^{-1})/2,
$$
where $d(z)\sim z$ at infinity off $[-1,1]$.
Thus $J(Z)=J(Z^{-1})=z$.

**Analytic implication under review.** Fix one zero-period
curve with (C1)–(C6), the edge and infinity expansions and
the rate inequality of [the curve proof](curve.md). Assume
the [marked-disk lemma](local.md) for each fixed $\sigma>0$
and finite offset set $\mathcal O$ containing the prefixes
specified below. In particular its comparison holds on both
faces of each fixed annulus with constants independent of all
offsets and parameters in these ranges. Then on
$$
             \mathcal A=\{e^{i\theta}:\pi/4\le\theta\le3\pi/4\}
$$
for each fixed $\sigma>0$ the following hold for all sufficiently
large $k$, uniformly in $\alpha\in\mathcal A$,
$|\beta|\le e^{-\sigma N}$ and every offset in $\mathcal O$.

* Each offset matrix defined below is nonsingular. At the nominal
  size $|\det A|\le\exp((-D+o(1))N^2)$, with $D=6548.63082$.
* At the nominal size the kernel numerator of (2) has modulus at
  most $C_* \exp(N(r(\xi)+c(\zeta)))$ for nonreal arguments in
  each fixed compact set away from the marked points. The constant
  and first index can depend on the compact set.

The empty prefix is the nominal tuple. The full prefix is the
next nominal tuple, still viewed as an offset at the old scale.
The [compactness proof](compact.md) and [local charts](local.md)
supply the one analytic bound used in the finite identities below.

## 2. The row space

For any Laurent polynomial $p$ supported in $[-1,m]$, set
$$
 \begin{aligned}
  \lambda(t)&=(1-1/t)^{H_0}t^{-C_0}/d(t),\qquad
  W(s)=s^B(1-s)^Q,\\
  \mathcal R_t(p)&=\lambda(t)
   \left(w_o Z(t)^{-G_0}p(Z(t))
           +w_i Z(t)^{G_0}p(Z(t)^{-1})\right),\\
  u(z)&=c_0+\int_{|t|>1}\frac{\mathcal R_t(p)}{t-z}\,dt,\qquad
  v(z)=\frac1{2\pi i}\int_0^1\frac{W(s)u(s)}{s-z}\,ds .
 \end{aligned}                                                       \tag{9}
$$
Take $(w_o,w_i)=(-1/2,-1/2)$ on the left and
$(-\alpha/4,-\alpha\beta/4)$ on the right. Integrals over the real
line are in increasing order. Use $u_p$ when $c_0=0$ and write
$$
 M_j(p)=\int_0^1 s^j W(s)u_p(s)\,ds,\qquad
        A_{ij}=M_j(X^i)\quad(0\le i,j<m).
$$
This is the matrix of [the main proof](proof.md) at these offsets.
Indeed the change to $t=J(X)$ in the two real branches sends the
inner kernel argument there to $1/t$. Its measure becomes
$dt/(t^2|d(t)|)$ on each branch, and division by $1-s/t$
provides $t/(t-s)$. The sign of $d$ on the left accounts for the
minus signs of the two left weights.

Consider rows
$$
        Y=(p(Z),\,p(1/Z),\,u,\,v)
$$
satisfying $\int_0^1 s^jW(s)u(s)\,ds=0$ for $0\le j<m-1$.
Their values at infinity are the four limits of
$$
       Y\,\operatorname{diag}(z^{-m},z^{-1},1,z^m).
$$
The limits are $2^m[X^m]p,2[X^{-1}]p,c_0$ and
$-\int_0^1 s^{m-1}Wu/(2\pi i)$. The last expression uses the
Laurent expansion of the second Cauchy transform. The first
Cauchy transform is $c_0+O(1/z)$ on either side at infinity by
the decay of its density, also justified by the chart at infinity
in [the local proof](local.md).

A singular matrix $A$ gives a nonzero such row with value zero
by taking a left null vector as the coefficients of $p$ and $c_0=0$.
For nonsingular $A$, prescribing the four limits first fixes the
two extreme coefficients and $c_0$, then gives $m$ equations with
matrix $A^t$ for the remaining coefficients. In this case use $Y$
also for the matrix of four rows with values the four unit rows.

Across the real axis, denote upper and lower boundary values by
$+,-$. On the two exterior intervals only $u$ jumps, by
$u_+-u_-=2\pi i\mathcal R_t(p)$. On $(-1,1)$ the first two
entries interchange. On $(0,1)$ one also has $v_+-v_-=Wu$.
For analytic densities these identities follow by subtracting the
density at the evaluation point and integrating $1/(t-z)$, or
by deforming a short piece of contour and taking a residue. They
are identities of analytic continuations locally.

**Endpoint contour.** Write $t=e+\eta s$ on a segment of the support
issuing from $e$, with $\eta=1$ or $-1$ directed into the segment.
Up to its orientation and the constant in (9), its contribution is
$\int_0^\ell h(s)/(s-w)\,ds$, where $w=(z-e)/\eta$. Fix
$\theta=\pi/4$. Suppose $h$ continues into $0<|s|\le\ell$,
$|\arg s|\le\theta$ with $|h(s)|\le A|s|^\nu$, $\nu>-1$. Take
$0<\ell<1/4$ and $0<|w|<\ell/2$. For $\Im w>0$ put $\phi=-\theta$, and for
$\Im w<0$ put $\phi=\theta$. Replace the segment by
$$
 s=r e^{i\phi}\quad(0\le r\le\ell),\qquad
 s=\ell e^{it}\quad(t\text{ from }\phi\text{ to }0).
$$
The pole stays outside the swept sector. Cauchy's theorem on the
sector truncated at $\epsilon<|w|/2$ gives the equality on letting
$\epsilon\downarrow0$, since the inner arc contributes
$O(A\epsilon^{\nu+1}/|w|)$. Either boundary value on the original
cut is given by the corresponding deformed contour. The angular
separation on the ray is at least $\theta$, hence
$|r e^{i\phi}-w|\ge\sin(\theta/2)(r+|w|)$ by the cosine rule.
The circular connector is at distance at least $\ell/2$ from $w$.
The absolute bound for the whole integral is therefore
$$
 A\left(\frac1{\sin(\theta/2)}\int_0^\ell\frac{r^\nu}{r+|w|}\,dr
          +2\theta\ell^\nu\right).
$$
For $\nu=-1/2$ splitting at $|w|$ bounds the integral by
$4|w|^{-1/2}$. For $\nu>0$ it is at most $\ell^\nu/\nu$. Thus
one absolute constant times $A|w|^{-1/2}$ works for $\nu=-1/2$,
and one times $A$ works for every $\nu\ge1/2$. In each application
below the remaining contour is at distance at least $\ell/2$,
so its contribution is bounded by $2/\ell$ times the integral of
the absolute density on that remainder.

On the left row ray take $e=-1$, $\eta=-1$. The equal weights make
$Z^{-G_0}p(Z)+Z^{G_0}p(1/Z)$ invariant under the exchange of roots.
It is analytic in $s$, and $1/d$ contributes $s^{-1/2}$ times a
unit. On the right row ray take $e=1$, $\eta=1$. There
$(1-1/t)^{H_0}/d(t)$ is $s^{H_0-1/2}$ times an analytic unit,
and the remaining density is analytic in $\sqrt{s}$ on the sector.
These choices give $u=O(|z+1|^{-1/2})$ at $-1$ and $u=O(1)$ at
$1$, uniformly in the angle up to either face. For the column
integral use $(e,\eta)=(0,1),(1,-1)$. The function $u$ is analytic
near zero. In the sector about the ray going left from one it is
holomorphic off the endpoint and bounded by the preceding row
estimate. Thus $W u$ obeys the same sector hypothesis with
$\nu=B,Q$, respectively, and $v=O(1)$ at both ends. The geometric
constants in the contour bound are absolute. The density bound $A$
can depend on the row and its size. This fixed-size estimate removes
the endpoint singularities of the local charts. Uniform control
in the size after normalization follows from [the local lemma](local.md).

The determinant of the matrix solution is $d(z)$. Indeed it
changes sign on the interior slit and has no other jump. Its first
two columns differ by $O(|z-e|^{1/2})$ at each $e=\pm1$, so even at
$-1$ the determinant is bounded. The quotient by $d$ has removable
singularities at the endpoints by its growth of order strictly
less than one, and tends to one at infinity.

## 3. Two evaluations of the inverse

Take $\xi\notin\mathbb R$, $i=3$ or $4$, and use the linear
combination of the rows with coefficients $e_i^tY(\xi)^{-1}$.
Call its Laurent polynomial $P$. Since $P$ vanishes at $Z(\xi)$
and $1/Z(\xi)$,
$$
               p(X)=P(X)/(J(X)-\xi)
$$
is an ordinary polynomial of degree at most $m-1$. Direct subtraction
in (9) gives
$$
            u(z)=u(\xi)+(z-\xi)u_p(z).
$$

For $i=4$ we have $u(\xi)=0$ and $v(\xi)=1$. Thus $M_0(p)=2\pi i$,
and the vanishing moments give $M_j(p)=2\pi i\,\xi^j$ for
$0\le j<m$. This determines $p$ by the inverse of $A$. Evaluating
$p$ at the two preimages of $\zeta$ and using
$2T_l(\zeta)=Z(\zeta)^l+Z(\zeta)^{-l}$ gives, at the nominal size,
$$
 (\zeta-\xi)K_N(\xi,\zeta)=
 \frac{1}{4\pi i}\, e_4^tY(\xi)^{-1}Y(\zeta)
       (Z(\zeta)^{-g},Z(\zeta)^g,0,0)^t .                           \tag{10}
$$
The identity continues to coincident arguments. With
$v_m(\xi)=(1,\xi,\ldots,\xi^{m-1})^t$ and
$M_j=(M_j(X^a))_{0\le a<m}$ the last value at infinity of the
combined row is
$$
 (Y^{-1})_{44}(\xi)=\xi^m-v_m(\xi)^t A^{-1} M_m .
$$
Indeed it is $-(M_m(p)-\xi M_{m-1}(p))/(2\pi i)$.

For $i=3$, $u(\xi)=1$ and $v(\xi)=0$. The same moment induction gives
$M_j(p)=\int_0^1 s^jW(s)/(\xi-s)\,ds$ for $0\le j<m$. The third value
at infinity is
$$
          (Y^{-1})_{33}(\xi)=1-\int_{|t|>1}\mathcal R_t(p)\,dt .
$$
Both inverse entries extend continuously to $\xi=1$ from off the
real line, using $Q>0$ for the last Cauchy integral in the moments.

## 4. Ratios

Write $\tau=2\pi i$. In the following table unlisted indices are
unchanged. The **signed** ratio $\det A_{\rm new}/\det A$ is the
multiplier times the entry, both computed at the old tuple with
$\alpha,\beta$ unchanged. In particular the powers of two here use
the actual size $m$.

| Step | Multiplier | Entry |
|---|---:|---|
| $m\gets m+1$ | $-\tau\,2^m$ | $\lim_{z\to\infty}z^{m+1}Y_{14}(z)$ |
| $(m,G_0)\gets(m+1,G_0+1)$ | $(-1)^m(-2\tau)$ | $\lim_{z\to\infty}z^{m+1}Y_{24}(z)$ |
| $(B,C_0)\gets(B+1,C_0+1)$ | $1$ | $Y_{33}(0)$ |
| $B\gets B-1$ | $(-1)^m$ | $Y_{44}(0)$ |
| $Q\gets Q+1$ | $1$ | $(Y^{-1})_{44}(1)$ |
| $(Q,C_0,H_0)\gets(Q-1,C_0-1,H_0+1)$ | $(-1)^m$ | $(Y^{-1})_{33}(1)$ |

For the first two steps the old monomials acquire one extra row
and the column $M_m$. When $G_0$ increases, the new monomials in
the old weight are $X^{-1},1,\ldots,X^{m-1}$, so moving the extra
row to the end costs $(-1)^m$. Otherwise $X^m$ is already last.
Let $p_1,p_2$ be the first two row polynomials of $Y$.
Modulo the old rows $X^m=2^m p_1$ and $X^{-1}=2p_2$ because
$[X^m]p_1=2^{-m}$ and $[X^{-1}]p_2=1/2$, with the opposite
extreme coefficients zero. Their first $m$ moments vanish. The
last moment $M_m(p_j)$ is $-\tau\lim_{z\to\infty}z^{m+1}Y_{j4}$,
giving the first two multipliers.

For the third row the kernel acquires $s/t$, so the matrix changes
by subtracting the outer product of the column of $u_{X^a}(0)$ and
the row of $\int_0^1s^j W(s)\,ds$. The row-three polynomial has moment
row equal to the negative of this last row because $c_0=1$.
The rank-one determinant identity gives the indicated value.
Decreasing $B$ gives columns $M_{-1},M_0,\ldots,M_{m-2}$.
Moving the first to the end costs $(-1)^{m-1}$. The fourth row
polynomial kills columns $0$ to $m-2$, pairs with $M_{m-1}$ to
$-\tau$ and with $M_{-1}$ to $\tau Y_{44}(0)$. The replacement
therefore contributes the additional minus sign.

Increasing $Q$ changes the columns to $M_j-M_{j+1}$.
Relative to $A$ the forward shift on columns has last column
$A^{-1}M_m$. Its characteristic polynomial is the formula for
$(Y^{-1})_{44}$ in §3 by companion-matrix expansion. Evaluate at one.
In the last step the Cauchy kernel acquires $(t-1)/(1-s)$ and
becomes $1/(1-s)-1/(t-s)$. Factoring $-1$ from each row leaves
$A$ minus a rank-one matrix. Its first factor consists of the row masses
$\int\mathcal R_t(X^a)\,dt$ and its second of
$\int_0^1 s^j W(s)/(1-s)\,ds$. The formula for $(Y^{-1})_{33}(1)$
in §3 gives the result.

## 5. Using the compactness bound

Use [the common arc](compact.md) for the whole finite set at once.
At each offset the $j$-th matrix row scaled by $e^{nl_j}$ has
$h_\infty=1$. Use the ordinary bound on one fixed circle around
each of $\infty,0,1$, then the marked-disk comparison and maximum
principle inside. These three circles require only finitely many
constants and first indices. Thus [the coefficient estimates](local.md)
give (13) on this arc for all offsets. Taking absolute values in
§4, the log ratios are bounded above by nominal $n$ times the
corresponding entries in the list
$$
 \begin{aligned}
 l_4-l_1+\log2,\qquad &l_4-l_2,\qquad
 \Re g_3(0)-l_3,\\
 \Re g_4(0)-l_4,\qquad &l_4-\Re g_4(1),\qquad l_3-\Re g_3(1)
 \end{aligned}                                                       \tag{11}
$$
plus $O(\log(n+2))$, since $m-n$ is a bounded offset. Call the list
$L_i$, $1\le i\le6$. The word uses the six steps in the order of
the table with multiplicities
$$
 (t_1,\ldots,t_6)=(n_*-g_*,g_*,H_*,H_*-b_*,q_*+h_*,h_*)
                =(6748,676,10113,8995,895,490),
$$
where stars denote nominal integers at $k=1$ and
$H_*=n_*+b_*+q_*+g_*+h_*$. The net increment in the order
$(m,B,Q,G_0,H_0,C_0)$ is
$$
 (t_1+t_2,t_3-t_4,t_5-t_6,t_2,t_6,t_3-t_6)
   =(7424,1118,405,676,490,9623).
$$
There are $27918$ prefixes including both ends. The
[finite checks](ratios.py) enumerate their increments.
Along the word
$B,Q,H_0$ never drop below their starting values,
$m-2G_0\ge6072k$, and $C_0-m-G_0\ge1523k-8100$ with the
minimum just after the second block. Hence $k\ge6$ suffices for
the elementary size restrictions. The first index for the analytic
bounds may be much larger. At the last prefix we change nominal
scale only after finishing the word. No comparison of differently
normalized rows at this junction is needed.

Let $\Delta_j$ denote the unnormalized determinant at scale $j$.
For fixed $\sigma$ choose one $j_0\ge6$ beyond the thresholds for
nonsingularity, the three coefficient circles and (13) for all
27,918 prefixes. This maximum is finite. No first index has to be
uniform as $\sigma$ decreases. At terminal scale $k>j_0$ choose
$\alpha\in\mathcal A$ and $|\beta|\le e^{-128\sigma k}$ once.
At each earlier scale $j$ use the nominal $7424j$ in the phases
and the actual pre-step size $m$ in the signed ratios.
For $j_0\le j\le k$ we have
$|\beta|\le e^{-128\sigma k}\le e^{-128\sigma j}$. Every denominator
is therefore nonzero, and $|\Delta_{j_0}|$ is bounded above on
the fixed compact parameter set at $j_0$. Stop there. No ratio
at $j<j_0$ is used. The full prefix at $j$ gives exactly
$\Delta_{j+1}$ before normalization. Only the coefficients in (13)
are needed along this sum. Any growing Taylor block is taken
at the terminal empty prefix, never imposed on earlier matrices.
With $T=\sum_i t_i L_i$,
$$
 \log|\Delta_k|\le O_\sigma(1)+
 \sum_{j=j_0}^{k-1}\big(n_*j\,T+O_\sigma(\log(j+2))\big)
 =\frac{n_*T}{2\cdot128^2}N^2+O_\sigma(N\log(N+2)).
$$
All constants may also depend on $\mathcal O$. For $i=3,4$
and $x=0,1$, $\Re g_i(x)-l_i=B_i(x)$ by the finite parts in
[the curve note](curve.md). Thus $L_3,L_4$ contribute the values
at zero and $L_5,L_6$ the **negatives** at one in reversed order.
Consequently $-n_*T/(2\cdot128^2)$ is the rate of §4 there,
strictly greater than $D$.

For (10) use the same arc at the empty prefix. With
$D_l=\operatorname{diag}(l_i)$ and $\mathcal S$ from
[the matrix normalization](compact.md),
$$
\begin{aligned}
 e_4^tY(\xi)^{-1}e^{-nD_l}
   &= e^{-ng_4(\xi)}e_4^t\mathcal S(\xi)^{-1},\\
 e^{nD_l}Y(\zeta)(Z^{-g},Z^g,0,0)^t
   &=\mathcal S(\zeta)
     (e^{ng_1}Z^{-g},(1-a)e^{ng_2}Z^g,0,0)^t ,
\end{aligned}
$$
where $Z,g_i,a$ on the second line are evaluated at $\zeta$.
The inverse shear fixes row four, and $|1-a|\le2$. Cancelling
the constant diagonals and using $n=58N$ gives the numerator
bound of (2) uniformly on each prescribed compact set.

[lit]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
