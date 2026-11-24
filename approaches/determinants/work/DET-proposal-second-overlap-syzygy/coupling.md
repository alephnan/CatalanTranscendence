# One set of moment constraints for two fine cells

Let $N\ge79$ be an integer, $(n,b,q,g,h)=(58,9,3,5,3)N$, $L=70N,C=75N,H=78N,d=n-g=53N$. For $G=L(2,\chi_{-4})$ use Litsey's **unshifted**, rational pencil $A_N^0+XL_N$ and his specific integer polynomial $Q_N(X)=d!D_N\det(A_N^0+XL_N)=\sum_j a_{N,j}X^j$ in (3.5). At an off-index prime $p$ let $K=\mathbb F_p(Y)$ and $B(Y)=p^2A_N^0+YL_N$, with $Y$ an indeterminate. Write $D_6(N,p)$ for the six-cell gain of [#28, (1)](../DET-proposal-alephnan-20261124-six-cell-graded-content/cells.md), *not* the denominator $D_N$.

**Theorem (two cells coupled).** For every prime $70N/47<p<3N/2$, the reduction of $B$ over $K$ has corank at least $43p-64N$. In particular, for every prime $N<p\le2N$ and $j\ge0$,
\[
 v_p(a_{N,j})\ \ge\ v_p(d!)+2j+D_6(N,p)+e(N,p),\qquad
 e(N,p)=\max(0,\min(47p-70N,3N-2p)).                 \tag{1}
\]
At $(101,151)$ and $(109,163)$ this gives corank at least 29 and 33 respectively. The family theorem below does not depend on either finite computation. The second case also has a matching minor, an explicit minimal degree-70 row, and equality at the two endpoints of the coefficient grading; see the [finite certificate](finite.md).

## 1. Remove the fine row factor, then recover the original rows

In the open interval put $r=3N-2p>0$. Then $h=q=2p+r$, $2r<p$. A row combination $v$ is indexed by $m=-g,\ldots,d-1$ (original row $g+m$). Its two Chebyshev polynomials are the corresponding sums of $T_m(1/x)$ and $U_{m-1}(1/x)$, both with the prefactor $(1-x)^h x^{C-1}$. Extend the Chebyshev indices to all integers using $T_{-m}=T_m$, $U_{-m-1}=-U_{m-1}$, $U_{-1}=0$. For either sequence $F_m$ the three-term recurrence gives the exact identity
\[
 (1-x) F_m(1/x)=\tfrac{x}{2}(F_{m-1}-2F_m+F_{m+1})(1/x).
\]
Shift the factor $(1-x)^r$ from the row polynomial to the index weights. If $V(z)=\sum v_m z^m$ and
\[
 U(z)=\sum u_m z^m=2^{-r}z^{-r}(z-1)^{2r}V(z),                 \tag{2}
\]
the same two polynomials are obtained with weights $u_m$, prefactor $(1-x)^{2p}x^{C+r-1}$, and extended range $-g-r\le m\le d-1+r$. This is a row identity, not a change to the column range or to the denominator in the source.

Conversely, an extended vector $u$ comes from a unique original $v$ exactly when $(z-1)^{2r}\mid U(z)$ in $K[z,z^{-1}]$: the inverse $2^rz^r U(z)/(z-1)^{2r}$ has support in $[-g,d-1]$ by its low and high exponents. Since $2r<p$, divisibility is equivalent to $\sum_m m^j u_m=0$ for $0\le j<2r$. Indeed the derivatives at one are the falling-factorial moments, related to power moments by a unit triangular change of basis; the factorials through $2r-1$ are units. The Laurent shift does not affect divisibility.

Take the row pairs $e_{k,t}=e_{kp+t}-e_{kp-t}$ in the **extended $m$ coordinates**, $-3\le k\le35$, $1\le t\le M'=8N-5p=5N-3p+r$. They are disjoint: $2M'<p$ since $p>16N/11$. The lowest endpoint is $-3p-M'=-g-r$; the upper endpoint has slack $d-1+r-(35p+M')=16r-1\ge0$. For any linear combination of these pairs, $\sum m^j u_m=0$ holds automatically for **all even** $j$, since $kp\equiv0$ and $t^j=(-t)^j$. Therefore (2) costs at most $r$ linear conditions on the **whole space of paired vectors**, regardless of how many independent coarse profiles generated it. We do not assume those $r$ conditions have full rank.

## 2. The extended nullspace before integration

Write $C'=C+r$, $z=x^p$ in the Chebyshev identities (this $z$ is separate from the row-index variable in (2)). The polynomials $B_t=2x^{C'-1}U_{t-1}(1/x)$ form a basis for all polynomials supported in $[C'-M',C')$; their lowest coefficients are $2^t$ at the distinct exponents $C'-t$. For two profiles $w^{(c)}=(w^{(c)}_k)_{k=-3}^{35}$ and two choices $T_c=\sum\gamma_{c,t}B_t$ use
\[
 u=\sum_{c=49,50}\sum_{k,t} w^{(c)}_k\gamma_{c,t}e_{k,t}.
\]
With $l=70N-46p$, choose $T_{49}$ supported on $49p+[l,p)$ and $T_{50}$ on $50p+[0,3r)$. Here $0<3r<l<p$: $l-3r=61N-40p>N$, $l<p$ follows from $70N<47p$, and $3r<p$. The first interval begins at $C'-M'=70N+3p$; the second ends at $50p+3r\le C'=50p+26r$. Thus the two **independently chosen** polynomials have dimensions $47p-70N$ and $3r$ and disjoint supports.

For clarity about the coarse equations, put $W=(1-x^2)^{(p-1)/2}$. With the stripped prefactor, [#25, (2)–(3)](../DET-proposal-alephnan-20261124-off-index-content/proof.md) gives, for a single pair of profile and shape $T$,
\[
 xW P_u=(1-z)^2 T\sum_kw_k(z^{-1}-z)U_{k-1}(z^{-1}),\qquad
 D_u=(1-z)^2 T\sum_kw_kT_k(z^{-1}).                        \tag{3}
\]
Indeed $(1-x)^{2p}=(1-z)^2$. In the raw column at $Jp+i$, Litsey's digit formula applied to these two polynomials is, at fixed cell $c$, $[x^{cp+i}]T_c$ times a linear functional of $w$ depending only on $J,c,Y$. This holds for the entire pencil: the rational multipliers are $M(j-1,J),-3Z(j,J)/2$ and the slope adds $4Y(-1)^{(p-1)/2}[t^{j-J-1}]\,(1-t^2)^{-1/2}$ to the first multiplier. These are the same coarse pencils as [#28, §1](../DET-proposal-alephnan-20261124-six-cell-graded-content/cells.md). Only the row prefactor and the allowed fine amplitudes changed. We have $H<p^2$ and all coarse-moment denominators used in these cells are units as in #28.

After the column difference $(1-S)^{2p}=(1-S^p)^2$ the input positions run from $b=6p+3r$ up to, but not including, $L-2p=44p+l$. At cell 49 the active fine indices $l\le i<p$ see just $J=6,\ldots,43$; at cell 50 the indices $0\le i<3r$ see just $J=7,\ldots,44$. These are 38 homogeneous equations in 39 weights separately in each cell, over $K$. Choose a nonzero $w^{(c)}$ in each kernel. Equation (3) then gives zero in every coarse-differenced column, for **both** independent choices of $T_c$. The remaining $r$ column differences preserve zero.

The map from the two choices of $T_c$ to $u$ is injective. Disjoint row pairs make the combined coefficient $w^{(49)}_k\gamma_{49,t}+w^{(50)}_k\gamma_{50,t}$ zero at every $k,t$ if $u$ vanishes. The $B_t$ basis then gives $w^{(49)}_kT_{49}+w^{(50)}_kT_{50}=0$ for each $k$. The two fine intervals are disjoint and each profile has a nonzero coordinate, so both polynomials vanish. Intersecting this space with (2)'s $r$ possibly nontrivial odd-moment conditions leaves dimension at least
\[
             (47p-70N)+3r-r=43p-64N.                            \tag{4}
\]
Every such $u$ integrates to an **actual original** left kernel row by §1; no rectangular extension is used to assert a rank bound on its own.

## 3. What the coupling buys, and what it does not

From the integer endpoint formula in #28, for $70N/47<p<3N/2$ the separated bounds for these cells are $(47p-70N-r)_+$ and $2r$. To see this directly, their limiting fine intervals above have lengths $47p-70N$ and $3r$, while the old row filter requires a factor $(1-x)^r$ separately on each; the old common halfwidth is $M'-r=5N-3p$. The other four cells have zero gain in this interval by #28's exact endpoint table. Thus (4) improves the old sum by $\min(47p-70N,r)$, and agrees with (1) after the elementary Gauss valuation argument: over the Gauss DVR at $p$ a residue corank $k$ implies $v_p^*(\det B)\ge k$. Here $Q_N(X)=d!D_Np^{-2n}\det B(p^2 X)$ and Litsey's constructed denominator has $v_p(D_N)=2n$ in this window. Outside it use #28 unchanged.

In particular $E'_N=\prod_{N<p\le2N}p^{D_6(N,p)+e(N,p)}$ is an explicit divisor that preserves every $p^{2j}$ grade. The new tent has zero endpoints $70/47,3/2$, meeting point $73/49$, and height $1/49$. By the weighted prime number theorem ([Litsey v7, (3.4)](https://hexagonmath.org/pdf/2610.00187v7#page=14)), its log contribution divided by $N^2$ tends to its triangular area, **$1/9212$**. If one keeps only the interval $73/49<p/N<3/2$ where **both** old gains are positive, the corresponding smaller area is $1/9604$. This calculation integrates the proved all-prime bound (1), not the two numerical ranks. The new full rate is #28's $293172431280257/25025499251142390$ **plus** $1/9212$. It is a lower bound for graded content, not the growth of the full gcd. No primitive witness or quadratic-conjugate bound changes just by multiplying by a scalar.

## 4. The $r=1$ coupling explicitly

For $r=1$ the sole possibly nonzero moment for (2) is $\sum m u_m$. Since $\sum_m m(e_{k,t})_m=2t$ and $B_t(1)=2t$,
\[
 \sum_m m u_m=s_{49}T_{49}(1)+s_{50}T_{50}(1),\qquad
 s_c(Y)=\sum_{k=-3}^{35} w^{(c)}_k(Y).                       \tag{5}
\]
The old construction imposes both summands' fine-shape values zero separately. Instead take the two polynomial cofactor profiles of their respective $38\times39$ pencils and set $T_{49}=s_{50}x^{49p+l}$ and $T_{50}=-s_{49}x^{50p}$. These choices satisfy (5) identically. In the two tested cases both $s_c(2)$ are nonzero, so neither amplitude vanishes. The integrated row is independent of the separated rows: their stripped amplitudes are multiples of $1-x$, hence evaluate to zero in each cell, and the fine-cell parametrization is injective. Equivalently the two old families vanish at all center rows, whereas the coupled row has a nonzero center coordinate at $Y=2$ in both cases.

The cofactor degrees are 35 in both cells at the two primes. Taking one profile times the sum of the other gives an upper bound of 70 for this row; (2) divides only in the row-coordinate variable, **not** in $Y$. The [finite verification](finite.md) shows the bound is attained and is minimal at $(109,163)$. No claim is made that every pair in (1) has these minimal indices or attains the corank bound.

There is a concrete row-space signature. At $r=1$, an extracted $u$ is antisymmetric around each $a=kp$ on the half-cell, with $u_a=0$. By the centered second-difference equation, the symmetric part of $v$ satisfies $v_{a+t}+v_{a-t}=2v_a$ wherever both indices lie in the original row range and $0\le 2t<p$: the second differences of the left side vanish and its values at $t=0,1$ agree. A separated row has $v_a=0$, but the coupled row can retain a nonzero center. This is a **row-side** coupling: the construction already annihilates the columns before the last fine column difference.
