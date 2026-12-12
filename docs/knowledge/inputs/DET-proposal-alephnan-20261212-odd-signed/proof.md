# Odd-prime cost of the signed Catalan determinant

## 1. Rate check

For $G=L(2,\chi_{-4})=\sum_{k\ge0}(-1)^k/(2k+1)^2$, with
$\chi_{-4}$ the primitive character modulo four, use $n=4a$ and the rational determinant $\Delta_n$ specified below.
Let $P_n=f_n\Delta_n$ be primitive in $\mathbb Z[X]$ with positive
leading coefficient. The test is to lower
$$
  L_n=\frac1{n^2}\sum_{p>2}\nu_p(f_n)\log p
$$
below the upper rate $\Lambda_0=197/96+(5/8)\log 2$ in
[#163, (8)](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/odd.md).
Here $\nu_p(p)=1$ and the sum runs over odd primes. This cost
occurs twice in the simultaneous quadratic test. In that test
the powers of two in $f_n$ cancel exactly.

**Theorem 1 (proved here, rung none).** Through all positive
multiples of four, $\Delta_n\ne0$ and
$$
 \limsup_{4\mid n,\ n\to\infty} L_n\ \le\
 \Lambda=\frac{53}{24}-\frac{15}{8}\log2
                    +\frac9{32}\log3+\frac{25}{32}\log5
          =2.475040445\ldots .                                      \tag{1}
$$
Thus $\Lambda_0-\Lambda=0.010259876\ldots$. A rank bound
at each large prime uses the recurrence on the quotient labels
and partial fractions across complementary sets of residues.
The bound includes content in every coefficient, with no
primitivity assumption on an entry or a leading term. The exact
limit of $L_n$ remains open.

The [application](application.md) gives a **conditional**
simultaneous estimate at $G$ and its dyadic companion $\eta$.
For large heights $H$, it excludes simultaneous errors at most
$H^{-71}$ and $H^{-125}$ for a nonzero integer polynomial of
degree at most two. Its real inputs are stated explicitly there.
For $n/\log H\to q=16.43$, the test needs
$$
  q\gamma<71,\qquad q t\log2<125,\qquad
  D-U+(119/24-(11-t)^2/24)\log2-2\Lambda>1/q
$$
at $t=10.97$. The last margin exceeds $0.000055$.
Theorem 1 has no dependency on a pending result.

**Finite certificate.** The [replay](controls.md) verifies the
primitive multiplier, coefficients and signed real values. The
first three columns after $n$ give $L_n$, $\log\|P_n\|_1/n^2$
and $\log|P_n(G)|/n^2$. The last two give the sum of the
certified pole savings times $\log p/n^2$ from the small band
in §4 and the excess over that saving there. The comparison
uses the exact discrete counts before integration.

| $n$ | odd cost | length | value | saved | excess |
|---:|---:|---:|---:|---:|---:|
| 16 | 1.680994 | 1.794180 | 0.717184 | 0.007601 | 0.000000 |
| 24 | 1.888296 | 1.928215 | 0.801449 | 0.004163 | 0.020815 |
| 28 | 1.950074 | 1.971842 | 0.831256 | 0.006885 | 0.015293 |
| 32 | 2.000479 | 2.009340 | 0.858537 | 0.005380 | 0.005217 |
| 40 | 2.093008 | 2.078921 | 0.912466 | 0.008945 | 0.000000 |

## 2. The pencil and nonvanishing

Start with $T_0=0$, $T'_0=4X$, $T_{-1}=1-2X$.
Use the recurrence
$$
 T(z+1)=\frac{2z+2}{2z+1}\left(T(z)+\frac1{2z+1}\right)              \tag{2}
$$
and its derivative forwards at nonnegative integers, and
(2) alone backwards to obtain the negative indices. Put
$$
 I=[-a,3a-1],\qquad J=[-2a,-a-1]\cup[0,3a-1]
$$
with integer endpoints included and labels increasing. Take
$$
 H_{ij}=\begin{cases}(T_i-T_j)/(i-j),&i\ne j,\\
                      T'_i,&i=j,\end{cases}
 \qquad
 \Delta_n(X)=\det(H_{ij})_{i\in I,j\in J}.                           \tag{3}
$$
This fixes the normalization of the pencil in
[#163](https://github.com/alephnan/CatalanTranscendence/pull/163)
at `367daea6635e5a5f8a515489177fc821bbc53aeb`, unreviewed.
Every entry is affine. Nonvanishing as a polynomial follows
from the [dyadic identity](dyadic.md) at $\eta$. Thus
$\nu_p(f_n)=-\nu_p(\Delta_n)$, with the valuation of a
polynomial defined to be the minimum of the valuations of
its coefficients. In particular (1) needs only a lower bound
on this latter valuation.

## 3. Removing small primes and the upper band

Write $c_j=\binom{2j}j/4^j$. For $i\ge0$ and $j\ge1$, (2)
telescopes to
$$
  c_iT_i=\sum_{h=0}^{i-1}\frac{c_h}{2h+1},\qquad
  \frac{T_{-j}}{j c_j}=2-4X+\sum_{h=2}^j\frac1{h c_h(2h-1)} .
$$
In $c_i T'_i$ the corresponding formula has the term $4X$
and each summand in $c_iT_i$ is multiplied by
$$
  -\frac2{2h+1}
   +\sum_{\ell=h}^{i-1}\left(\frac1{\ell+1}-\frac2{2\ell+1}\right).
$$
Indeed the multiplier product in the contribution of $h$
runs from $h$ to $i-1$, with one extra factor $1/(2h+1)$
differentiated. The homogeneous derivative uses $T_0=0$.
For odd $p$, the factorial formula gives
$0\le\nu_p(c_j)=O(1+\log_p n)$ in this range. The pole order
of any entry satisfies the same upper bound, so primes
$p\le\sqrt{2n+1}$ cost at most $O(n^{3/2}\log(n+2))$ in the
unnormalized sum. No prime above $3n/2$ is needed by these
formulas and the node differences. Possible numerator content
can only improve either upper bound.

Take $\sqrt{2n+1}<p\le3n/2$. Put $b=(p-1)/2$. Call residues
$r=0,\ldots,b$ low and $s=b+1,\ldots,p-1$ high.
For each label write $i=kp+r$ using least nonnegative residue.
Then $-\nu_p(T_i)\le 1$ on low residues and $\le 2$ on high
residues. Indeed $\nu_p(c_i)=\mathbf1_{r>b}$ for $i\ge0$,
by the factorial formula. For $i=-j<0$ the valuation
of $j c_j$ is one on low residues of $i$ and zero on high
residues. The displayed sums give the bounds. At
$-b\le i\le b$ the values are integral, as are the
nonnegative derivatives there. Elsewhere the derivative
costs at most one additional power.

For $x=p/n\ge2/3$ give the central labels $|i|\le b$
weight zero and the remaining labels weight one on low
residues and two on high residues. Pay all row and column
weights. They cover every term of any determinant permutation,
except possibly for one additional unit when precisely one
weight is positive in a common residue. Indeed distinct labels
differ by less than $p^2$, and two zero weights in the same
residue can only occur on an integral diagonal. Two positive
weights in one residue already cover the extra unit.

There are $(3a-b-1)_+$ positive labels outside the center
on each side, of which $(3a-p)_+$ have low residue. Here
$z_+=\max(z,0)$. The $(2a-b)_+$ negative labels outside the
center are all low. Charge at most one extra unit per
noncentral low label. On the high half count the residues
with both a positive label and a negative label, the latter
occurring on just one side. This proves
$$
 \begin{aligned}
 \nu_p(f_n)&\le 4(3a-b-1)_++2(2a-b)_+
                 +(\min(p,3a)-\max(b+1,p-2a))_+\\
       &=n B(x)+O(1),\\
 B(x)&=4(3/4-x/2)_++2(1/2-x/2)_+
      +(\min(x,3/4)-\max(x/2,x-1/2))_+ .                            \tag{4}
 \end{aligned}
$$
This function is affine between the vertices at
$2/3,3/4,1,5/4,3/2$, with values $7/3,17/8,5/4,1/2,0$.
Its integral over the band is $8/9$.

## 4. The smaller band

Let $x=p/n\le2/3$ and $\tau=a/p=1/(4x)$. Write
$d(y)=\operatorname{dist}(y,\mathbb Z)$ and $z=d(\tau)$.
The [local computation](local.md) and [rank bound](rank.md)
give the following [count](count.md), including all cases of
an integer or half-integer endpoint,
$$
 \begin{aligned}
 \nu_p(f_n)&\le n\big(5/2-x F(\tau)\big)+O(1+n/p),\\
 F(y)&=\tfrac12\big(d(y)+d(3y)\big)+g(d(y)).                         \tag{5}
 \end{aligned}
$$
Here $g$ is the continuous piecewise affine interpolation
between the following points.

| $z$ | $0$ | $1/8$ | $1/6$ | $1/5$ | $1/4$ | $3/8$ | $2/5$ | $1/2$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $g(z)$ | $0$ | $0$ | $1/6$ | $1/5$ | $0$ | $0$ | $1/10$ | $0$ |

It is the extra term $g$ that lowers the rate. The errors in
(4)–(5), even summed over all integers up to $3n/2$ with
weight $\log p$, cost $o(n^2)$. The arithmetic input is the
classical [prime number theorem, DLMF §25.16(i), (1) and (3)](https://dlmf.nist.gov/25.16),
source statement checked. Removing powers of order at least
two from $\psi(y)$ costs at most $\sqrt y\log y$, so
$\sum_{p\le y}\log p=y+o(y)$. Apply this by step approximation
to the two bounded rate functions. In (5) the upper bound
extends continuously to $x=0$ with value $5/2$. We obtain
$$
 \limsup L_n\le \frac89+\frac53
                     -\frac1{16}\int_{3/8}^\infty\frac{F(t)}{t^3}\,dt .
$$

To evaluate the integral take $c=3/8$. Then $F(c)=1/4$ and
$F'(c-)=2$. The jumps $J_q$ of $F'$ occur at reduced fractions
of denominator $q$ and depend only on $q$, as follows from the
table and reflection.

| $q$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $8$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $J_q$ | $4$ | $-2$ | $3$ | $4$ | $-5$ | $-6$ | $4$ |

Integrate by parts twice between jumps and truncate at positive
integers $N\to\infty$. Boundary terms at infinity vanish. Including
the jump at $c$ gives
$$
 2\int_c^\infty\frac{F(t)}{t^3}\,dt
   =\frac{F(c)}{c^2}+\frac{F'(c-)}c
      +\lim_{N\to\infty}\sum_{\substack{c\le k/q\le N\\(k,q)=1}}
                  \frac{q J_q}{k}.
$$
For fixed $q$ the sum of $q/k$ over $1\le k\le qN$ coprime
to $q$ is, by inclusion and exclusion on its prime divisors,
$$
 \varphi(q)\left(\sum_{j=1}^N\frac1j+
       \log q+\sum_{\ell\mid q,\ \ell\ {\rm prime}}\frac{\log\ell}{\ell-1}\right)
 +o(1).
$$
The table gives $\sum_q J_q\varphi(q)=0$. The jumps strictly
between $0$ and $c$ contribute $32-36-25+16+9=-4$ to the
unrestricted weighted sum. Thus twice the integral equals
$$
 \frac{100}{9}+60\log2-9\log3-25\log5 .
$$
This proves (1).
