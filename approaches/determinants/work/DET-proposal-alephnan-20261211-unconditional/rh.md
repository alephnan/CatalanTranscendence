# Analytic estimate on a common arc

## 1. Quantifiers and notation

This note proves (2) of [the main proof](proof.md) with the curve
certified in [the curve note](curve.md). It uses Sean Litsey's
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

**Analytic theorem.** For every fixed $\sigma>0$ there is a closed
arc of positive length of $|\alpha|=1$ such that the following hold
for all sufficiently large $k$, uniformly for $\alpha$ on this arc
and $|\beta|\le e^{-\sigma N}$.

* Each offset matrix defined below is nonsingular. At the nominal
  size $|\det A|\le\exp((-D+o(1))N^2)$, with $D=6548.63082$.
* At the nominal size the kernel numerator of (2) has modulus at
  most $C_* \exp(N(r(\xi)+c(\zeta)))$ for nonreal arguments in
  each fixed compact set away from the marked points. The constant
  can depend on the compact set.

Include among the offsets all prefixes of the word in §5 below.
There are finitely many even though the word is long.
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
are identities of analytic continuations locally. At $-1$ the
two left weights are equal, so the density is analytic times
$(t+1)^{-1/2}$. At $1$ the row density vanishes to order at least
$H_0-1/2$. Hence $u=O(|z+1|^{-1/2})$ near $-1$ and it is bounded
near $1$. The column density vanishes at both endpoints with
positive order, and $v$ is bounded there. One can check these
estimates uniformly up to the cuts by deforming a short endpoint
segment to a ray at a fixed angle away from $z$ and adding the
residue if crossed. The half powers use the continued local
branches of the roots. On the deformed segment the bound is the
integral of a constant times $r^\nu/(r+|z-e|)$ for density order
$\nu$, with $e$ the endpoint. The same argument applies to the
column integral using the bounded continuation of $u$ just proved.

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

In this table unlisted indices are unchanged. The middle column
is the absolute determinant ratio after one step, with the entry
in the last column taken in absolute value.

| Step | Multiplier | Entry |
|---|---:|---|
| $m\gets m+1$ | $2\pi\,2^m$ | $\lim_{z\to\infty}z^{m+1}Y_{14}(z)$ |
| $(m,G_0)\gets(m+1,G_0+1)$ | $4\pi$ | $\lim_{z\to\infty}z^{m+1}Y_{24}(z)$ |
| $(B,C_0)\gets(B+1,C_0+1)$ | $1$ | $Y_{33}(0)$ |
| $B\gets B-1$ | $1$ | $Y_{44}(0)$ |
| $Q\gets Q+1$ | $1$ | $(Y^{-1})_{44}(1)$ |
| $(Q,C_0,H_0)\gets(Q-1,C_0-1,H_0+1)$ | $1$ | $(Y^{-1})_{33}(1)$ |

For the first two rows the extra monomial is $X^m$ or $X^{-1}$,
respectively, in the old weight. Replace it by the first or second
row polynomial having the required leading coefficient $2^{-m}$ or
$1/2$. Its first $m$ moments vanish. The last moment is $-2\pi i$
times the displayed limit, giving the factors in the table.

For the third row the kernel acquires $s/t$, so the matrix changes
by subtracting the outer product of the column of $u_{X^a}(0)$ and
the row of $\int_0^1s^j W(s)\,ds$. The row-three polynomial has moment
row equal to the negative of this last row because $c_0=1$.
The rank-one determinant identity gives the indicated value.
Decreasing $B$ replaces the last column, up to permutation, with
$M_{-1}$. The fourth row polynomial kills columns $0$ to $m-2$,
pairs with the last column to $-2\pi i$ and with $M_{-1}$ to
$2\pi i Y_{44}(0)$.

Increasing $Q$ changes the columns to $M_j-M_{j+1}$.
Relative to $A$ the forward shift on columns has last column
$A^{-1}M_m$. Its characteristic polynomial is the formula for
$(Y^{-1})_{44}$ in §3 by companion-matrix expansion. Evaluate at one.
In the last step the Cauchy kernel acquires $(t-1)/(1-s)$ and
becomes $1/(1-s)-1/(t-s)$. Up to overall sign this subtracts
a rank-one matrix. Its first factor consists of the row masses
$\int\mathcal R_t(X^a)\,dt$ and its second of
$\int_0^1 s^j W(s)/(1-s)\,ds$. The formula for $(Y^{-1})_{33}(1)$
in §3 gives the result.

## 5. Using the compactness bound

The [uniform estimate](compact.md) gives bounded normalized rows
at every offset, including the local coefficient bounds at infinity,
zero and one. In the order of the table this bounds the log ratios
above by $n$ times the corresponding entries in the list
$$
 \begin{aligned}
 l_4-l_1+\log2,\qquad &l_4-l_2,\qquad
 \Re g_3(0)-l_3,\\
 \Re g_4(0)-l_4,\qquad &l_4-\Re g_4(1),\qquad l_3-\Re g_3(1)
 \end{aligned}                                                       \tag{11}
$$
plus $O(\log(n+2))$. Here $l_i$ are the curve constants, and
$m=n+O(1)$. Use the respective multiplicities
$$
 n_*-g_*,\quad g_*,\quad H_*,\quad H_*-b_*,\quad q_*+h_*,\quad h_* ,
$$
where stars denote the nominal integers at $k=1$ and
$H_*=n_*+b_*+q_*+g_*+h_*$. This takes the tuple to its next scale.
All intervening offsets belong to a fixed finite list. For fixed
$\sigma$, the weights allowed at the last scale are allowed at all
earlier scales, with a common arc. Start at a fixed sufficiently
large scale, whose determinant is bounded on the compact weight set.
Summing (11) over the word and then over scales uses
$\sum_{j<k}j=k^2/2+O(k)$. The negative of the resulting coefficient
of $N^2$ is exactly the rate in [the curve note, §4](curve.md).
The log error is $O_\sigma(N\log(N+2))$. This proves the determinant
estimate.

Finally, [the same uniform estimate](compact.md) bounds the two
factors in (10). The fourth inverse row contributes $e^{-n\Re g_4}$
and the combined columns contribute
$\exp(n\max(\Re g_1-\gamma\log|Z|,\Re g_2+\gamma\log|Z|))$, after
cancelling the constant diagonal factors. This is (2), since $n=58N$.

[lit]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
