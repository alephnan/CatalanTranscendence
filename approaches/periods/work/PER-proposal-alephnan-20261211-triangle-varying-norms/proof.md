# Six integer points near the inverse triangle moment

## 1. Rate and quadratic target

Fix the order at one. Write $m=h+k$, $P_{m,h}(X)=AX-B$, $A>0$ and $\gcd(A,B)=1$. Put $r_{m,h}=B/A=G-\lambda(m,h)$. Let $T=aX^2+bX+c\in\mathbb Z[X]$ be primitive and irreducible with two real roots $\alpha,\beta$ and $a>0$. Choose a root $\alpha<G$ and define $x$ by $F(x)=G-\alpha$. This specifies one $0<x<1/4$. For every shift,
\[
 R_{m,h}=\operatorname{Res}(T,P_{m,h})
 =aB^2+bAB+cA^2=aA^2(r_{m,h}-\alpha)(r_{m,h}-\beta)\ne0.
\]
If $\beta=G$, put $g=G-\alpha=\sqrt{b^2-4ac}/a$. Then $R=aA^2\lambda(\lambda-g)$, whose sign is that of $H_m(x)-h$ whenever $H_m$ is defined. Under this hypothesis a quadratic exclusion from the integer norm would require a contradiction, for example $0<|R|<1$. A large value of $|R|$ measures the obstruction to that construction.

**Claim, conditional on the pinned triangle inputs below.** There is a set $E_x$ of totals with at most five elements in $[M,c_xM^2]$ for all sufficiently large $M$, for some $c_x>0$. Along **every** sequence $m\to\infty$, $h/m\to x$, $m\notin E_x$,
\[
 \log|R_{m,h}|=2\log A_{m,h}+O_{x,T}(\log m),\qquad
 \liminf \frac{\log|R_{m,h}|}{m}\ \ge\ 4x .
 \tag{1}
\]
Along sequences with $m\in E_x$ and $h/m\to x$, the same conclusion holds for every shift apart from the unique nearest integer to $H_m(x)$. The denominator in (1) always belongs to the shift evaluated. The counting statement applies to every real $x$ in the open interval.

**Finite rate check.** Take $T=X^2-2X-1$ and the comparison root $\alpha=1-\sqrt2$. Its ascending coefficients are $(-1,-2,1)$, its height is 2 and its coefficient length is 4. The bounds $8/9<G<1$ give $-2<T(G)<-161/81$. Each row gives the two shifts bracketing $H_m(x)$, in order. An entry $q$ in a base-two column certifies the natural logarithmic rate between $q\log(2)/m$ inclusive and $(q+1)\log(2)/m$ exclusive. The final column retains the sign in the factor left after removing $A^2$.

| $m$ | $h$ | $\lfloor\log_2 A\rfloor$ | $\lfloor\log_2\lvert R\rvert\rfloor$ | $\lfloor1000R/A^2\rfloor$ |
| ---: | --- | --- | --- | --- |
| 24 | 3, 4 | 172, 169 | 345, 338 | 682, −518 |
| 48 | 7, 8 | 377, 377 | 751, 753 | 141, −447 |
| 72 | 10, 11 | 577, 577 | 1154, 1145 | 429, −2 |

The integer identity $R=(B-A)^2-2A^2$ and $B<A$ determine the side of $\alpha$ exactly. The affine moment recurrence and an independent beta normalization produce each $B/A$. The exact polynomial coefficients are in ascending order. The intervals for $P(G)$ use the elementary alternating-series bounds above. These checks exercise sign, primitive content and scale. [All six primitive witnesses](witnesses.json)

## 2. Inputs and the inverse coefficients

For the triangle density relative to the arcsine measure write
\[
 F(t)=\tfrac\pi2\operatorname{artanh}\sqrt{1-\tfrac{2t}{1-\sqrt t}}
 \quad(0<t<1/4),\qquad F(t)=0\quad(1/4\le t\le1).
\]
The input from #89 is that $\lambda(m,h)=\mathbb E F(Y)$ for $Y$ beta with parameters $h+1/2,m-h+1/2$, and that the primitive denominator has $v_p(A)=2$ at every $p>11$ with $\max\{\max(h,k)+1,\,2(\min(h,k)+1)\}<p<m$. Thus $h/m\to x$ implies $\lambda\to F(x)$ and $\liminf \log A/m\ge 2x$ by the prime number theorem in fixed proportional subintervals. The hypotheses and pinned blobs are recorded in the [source audit](audit.md).

The #90 analytic input is the following statement for each fixed $x$. For all sufficiently large $m$, the real shift $H_m(x)$ with $\lambda(m,H_m)=F(x)$ is unique. The function $\lambda$ decreases strictly in $h$, and on bounded strips about $H_m$ its derivative equals $F'(x)/m+O_x(m^{-3/2})$. With $z=1/m$,
\[
 H_m(x)=mx+d_0(x)+d_1(x)z+\cdots+d_L(x)z^L+O_{x,L}(z^{L+1})
 \tag{2}
\]
for **each fixed** $L$, and $d_1(x)<0$. Fixed-order beta expansions suffice throughout this proof. For the covariance sign one may pair two independent copies of $Y$ against the increasing function $\log(t/(1-t))$. The local Taylor expansion comes from the centered moment recurrence below and exponentially decaying tails away from $x$. The closed expression for $d_1$ has a strictly negative denominator and the transformed numerator has 13 positive coefficients on this interval. [Pinned analytic source, §§1–3](https://github.com/alephnan/CatalanTranscendence/blob/131af6aedef296d8cdae23be742b4daa10c40c5e/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/rounding.md)

Put $r=\sqrt x$. The coefficients in (2) belong to $\mathbb Q(r)$. We require two of their combinations,
\[
 K=d_1^2d_4+2d_2^3-3d_1d_2d_3,\qquad
 J=d_1^3d_5-d_1^2d_2d_4-(d_1d_3-d_2^2)(2d_1d_3+d_2^2).
 \tag{3}
\]
The first occurs already in #96. The two have **no common zero** in $0<r<1/2$. Section 4 gives an exact certificate using the defining moment recurrence alone. This allows every real slope in the counting argument.

## 3. The integer determinant

Define $E_x=\{m:\operatorname{dist}(H_m(x),\mathbb Z)\le m^{-80}\}$ for totals at which (2) and the definition of $H_m$ apply. The exponent 80 is a convenient fixed precision. Suppose six such totals $m_i$ lie in $[M,cM^2]$, with $0<c<1$ fixed. Choose their nearest integers $h_i$. Evaluate the six integer columns
\[
 (m^2,\ m,\ 1,\ h,\ h^2,\ mh).
\]
Their determinant $D$ is an integer. At each row set $s=h-xm-d_0$ and replace these columns by
\[
 (m^2,m,1,s,s^2,w),\quad
 w=ms-d_1-\frac{d_2}{d_1}s-\frac{d_1d_3-d_2^2}{d_1^3}s^2 .
\]
The translation of $h$ acts triangularly in the monomials after putting $mh$ before $h^2$, with diagonal one. The last replacement subtracts a fixed linear combination of other columns. Together they preserve $D$, including sign in the displayed ordering. By (2), $s=O_x(m^{-1})$, and subtraction gives
\[
 w=(K/d_1^2)m^{-3}+(J/d_1^3)m^{-4}+O_x(m^{-5}).
 \tag{4}
\]
The rounding error changes $w$ by $O_x(m^{-79})$. Bounding the six column maxima in the determinant expansion gives
\[
 |D|\le C_x(cM^2)^3 M^{-1}M^{-2}M^{-3}=C_xc^3 .
 \tag{5}
\]
Here $C_x$ can be chosen independently of $c\le1$. It remains essential to prove $D\ne0$ for the six distinct rows.

Set $z_i=1/m_i$ and multiply each row by $z_i^2$. The six resulting columns have leading terms
\[
 1,\quad z,\quad z^2,\quad d_1z^3,\quad d_1^2z^4,\quad
 \begin{cases}(K/d_1^2)z^5&K\ne0,\\
 (J/d_1^3)z^6&K=0.
 \end{cases}
\]
Use (2) to replace each column by its fixed polynomial expansion through degree 70. All entry errors are $O_x(M^{-71})$. The extra multiplication by $m$ in $w$ is absorbed by the row factor $z^2$. Boundedness of these entries makes the determinant error $O_x(M^{-71})$.

Let $V=\prod_{i<j}(z_j-z_i)$ and $t=\max_i z_i$. The polynomial determinant is alternating, hence divisible by $V$. Its quotient is $d_1K+O_x(t)$ if $K\ne0$. If $K=0$, its quotient is $J\sum_i z_i+O_x(t^2)$. Indeed the leading degrees of the six columns are distinct, and for powers $(0,1,2,3,4,6)$ the alternant is $V\sum_i z_i$. Reducing $Z^6$ modulo $\prod_i(Z-z_i)$ gives coefficient $\sum_i z_i$ on $Z^5$, which verifies that identity and its sign. All remaining homogeneous degrees in the quotient are higher. Positivity gives $\sum_i z_i\ge t$, so the leading term also dominates in the second case.

Distinct integer totals give $|z_i-z_j|\ge c^{-2}M^{-4}$, whence $|V|\ge c^{-30}M^{-60}$. Also $t\ge(cM^2)^{-1}$. By (3) the polynomial determinant has magnitude $\gg_{x,c}M^{-62}$, which exceeds the actual error for all sufficiently large $M$. This proves $D\ne0$. Choose $c=c_x$ small enough that (5) is below one. This contradicts integrality and proves the five-total bound.

If $m_j$ lists an infinite $E_x$ in order, then $m_{j+5}>c_xm_j^2$ eventually. Along each of the five progressions of indices modulo five the quantity $\log(c_xm_j)$ at least doubles at every step once positive. In particular
\[
 \#(E_x\cap[1,X])\le \frac{5}{\log 2}\log\log X+O_x(1).
 \tag{6}
\]
The synthetic curve $H_m=\sqrt{(m^2-1)/17}$ has infinitely many exact integer hits on $m^2-17h^2=1$ and has $d_1\ne0$. Its conic determinant vanishes. It checks why the second condition (3) matters and illustrates the distinction between a counting bound and finiteness.

## 4. Exact check on the two inverse coefficients

Write $q=x(1-x)$, $b_0=1-2x$, $\delta=h-mx$, $u=\delta+1/2-x$ and $\mu_j=\mathbb E(Y-x)^j$. For $\mathcal D=(2r)^{-1}d/dr$ the moment recurrence and normalized derivatives are
\[
 (1+(j+1)z)\mu_{j+1}=z[(u+jb_0)\mu_j+jq\mu_{j-1}],\quad \mu_0=1,
\]
\[
 R_1=1,\quad R_{j+1}=\mathcal D R_j+R_2R_j,\quad
 R_2=\frac1{2r}\left(\frac1{r-2}-\frac2r-\frac1{2(r-1)}
                       -\frac1{2(r+1)}-\frac1{2(r-1/2)}\right).
\]
Here $R_j=F^{(j)}(x)/F'(x)$, distinct from the integer resultant $R$. For $n=1,\ldots,6$ insert $\delta=\sum_{i=0}^{n-2}d_i z^i$ and evaluate
\[
 d_{n-1}=-[z^n]\sum_{j=1}^{2n}R_j\mu_j/j! .
\]
The unknown $d_{n-1}$ enters the residual at degree $n$ with coefficient one. These recurrences are the pinned #96 formulas (5)–(7) extended by one order. [Recursion and original first invariant](https://github.com/alephnan/CatalanTranscendence/blob/b11839ddb2275fd3b51fc6406d08d671f2c5905c/approaches/periods/work/PER-proposal-alephnan-20261128-algebraic-slopes/proof.md)

For the degree certificate take $W=r(r-1)(r+1)(r-2)(2r-1)$ and the nested classes $\mathcal A_e=\{P/W^e:\deg P\le6e\}$ over $\mathbb Z[1/(2\cdot3\cdot5\cdot7\cdot11)]$. Products add indices, and $\mathcal D$ raises the index by at most two. Thus $R_j\in\mathcal A_{2j-2}$. To reach $\mu_j$ take $l$ single and $k$ double steps, so $j=l+2k$. If the single steps supply $v$ extra powers of $z$ through $u$, they cost index at most $6l+8v$ assuming earlier $d_i\in\mathcal A_{6+8i}$. The double steps cost $4k$. Including the derivative, the index is at most $8(l+k+v)-2\le8n-2$ at order $n$. This induction proves $d_i\in\mathcal A_{6+8i}$, starting with $1/2-x$ in $\mathcal A_6$. The factorials used are at most $12!$. In particular $W^{66}K$ and $W^{88}J$ are polynomials of degrees at most 396 and 528.

Let $N$ be the archived primitive, positive-leading degree-51 polynomial and let
\[
 D_K=108716359680\,r^{11}(r-1)^4(r+1)^4(r-2)^{12}(2r-1)^{15}.
\]
The replay checks $K=-N/D_K$ at 397 distinct rationals $r=i/(2i+2)$. Both sides cleared by $W^{66}$ have degree at most 396, so the identity holds over $\mathbb Q$. For $p=2017$ the leading coefficient of $N$ reduces to 949. The 529 evaluations of $W^{88}J$ at $r=3,\ldots,531$ determine that polynomial modulo $p$ by the degree bound. The denominators are units at all sites. Newton interpolation modulo $N$ gives a remainder of degree 50, and Euclid gives gcd degree zero. If $N$ and $W^{88}J$ shared a factor over $\mathbb Q$, a primitive integral choice of factor of $N$ would retain positive degree modulo $p$ since its leading coefficient divides that of $N$. It divides $W^{88}J$ over $\mathbb Z_{(p)}$ by division with its unit leading coefficient. Its nonconstant reduction would contradict this gcd. Since $W\ne0$ in the interval, (3) follows. The optional centered-moment symbolic replay gives reduced numerator/denominator degrees $(51,46)$ and $(77,69)$ and obtains the gcd directly in characteristic zero. [Standard-library and symbolic replays](replay.py)

## 5. Return to the actual signed resultant

Monotonicity and the derivative bound on $[H_m-1,H_m+1]$ give
\[
 |\lambda(m,h)-F(x)|\ \ge\ C_x m^{-1}\min(1,|h-H_m(x)|)
\]
for every integer shift once $m$ is sufficiently large. Thus it is $\gg_x m^{-81}$ outside $E_x$, and $\gg_x m^{-1}$ for any other shift at an exceptional total. Along $h/m\to x$, $\lambda\to F(x)>0$, $r_{m,h}\to\alpha$, and $|r_{m,h}-\beta|\to|\alpha-\beta|>0$. The signed factorization in §1 proves (1).

There is also a fixed-neighborhood version of the rate test. For each $0<\epsilon<4x$, choose $\delta>0$ sufficiently small relative to $x,1/4-x,\epsilon$, making the second root uniformly separated by monotonicity and the two endpoint slope limits. For $|h/m-x|\le\delta$ the forced interval contains $((1-x+2\delta)m,(1-\delta)m)$ eventually. Consequently $2\log A\ge(4x-12\delta+o(1))m$ uniformly. Take $12\delta<\epsilon$. At most five totals in $[M,c_xM^2]$ can have any shift in this neighborhood satisfying $|R|<\exp((4x-\epsilon)m)$ for sufficiently large $M$.

For a specified quadratic candidate with a smaller root $\alpha$, if assuming $T(G)=0$ forced six such distinct totals in arbitrarily late windows, (1) would refute that candidate. The first unresolved bound here is a positive lower exponential rate at the nearest shifts in $E_x$ themselves. A proof of that lower bound would close the order-one cancellation question for that candidate. Excluding quadratic $G$ needs a contradiction for every candidate, including the case where $G$ is the smaller root. For each fixed degree $d\ge3$, #90 already reports the rate $2x(d-2)>0$ at an interior conjugate slope by Roth's theorem. The higher-degree exclusion and a method covering every degree remain open. [Pinned higher-degree comparison and its hypotheses](https://github.com/alephnan/CatalanTranscendence/blob/131af6aedef296d8cdae23be742b4daa10c40c5e/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/rounding.md)
