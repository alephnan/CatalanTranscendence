# Algebraic slopes for the order-one triangle determinant

For $0<x<1/4$, write $r=\sqrt{x}>0$ and $t=[\mathbb Q(r):\mathbb Q]$ when $x$ is algebraic. The triangle density and its extension by zero are
\[
 F(y)=\frac{\pi}{2}\operatorname{artanh}\sqrt{1-\frac{2y}{1-\sqrt y}}
 \quad(0<y<1/4),\qquad F(y)=0\quad(1/4\le y\le1).
\]
For $m=h+k$ put
$\lambda(m,h)=\mathbb E[F(T)]$ for $T$ with beta parameters $h+1/2,m-h+1/2$. For large $m$, $H_m(x)$ is the unique real $h\in[0,m]$ with $\lambda(m,h)=F(x)$. All constants below may depend on the chosen slope.

**Theorem.** Fix a real algebraic $x\in(0,1/4)$. If $x$ is irrational, let $E=\max(2t-2,4)$. Some $c_x>0$ and $m_0(x)$ satisfy
\[
 \operatorname{dist}(H_m(x),\mathbb Z)\ge c_x m^{-E}
 \qquad (m\ge m_0(x)).
 \tag{1}
\]
For rational $x$ one can take $E=1$ by #90. Consequently, for all integer $h\in[0,m]$ and large $m$, $|\lambda(m,h)-F(x)|\gg_x m^{-E-1}$. The exponent in (1) is explicit. The constants from Siegel's theorem are ineffective.

The theorem applies regardless of the arithmetic nature of $F(x)$ or $G=L(2,\chi_{-4})$. In particular all slopes with infinitely many exponentially accurate order-one cancellations are transcendental. Its application to a hypothetical conjugate of $G$ is stated in §4.

## 1. Rational auxiliary equations

Use the following specific facts from #90, §§1–3. At each fixed $x$,
\[
 H_m(x)=mx+d_0+d_1m^{-1}+\cdots+d_Jm^{-J}
               +O_{x,J}(m^{-J-1})
 \tag{2}
\]
for every fixed $J$, and $d_1<0$. The derivative estimate around the unique root gives $\min_{0\le h\le m,\ h\in\mathbb Z}|\lambda(m,h)-F(x)|\asymp_x\operatorname{dist}(H_m(x),\mathbb Z)/m$. In (2) each $d_j$ lies in the *same* field $\mathbb Q(r)$. Indeed the centered beta-moment recursion is rational in $x$ and the shift, and the normalized derivatives $F^{(j)}(x)/F'(x)$ are rational functions of $r$. The new inverse coefficient enters with multiplier one after division by $F'(x)$. Section 3 gives the explicit recursion used for the conic test. [#90, fixed-order expansion and inverse, submitted at b37bf00c268ed0632f40b730d34f0919257468bf](https://github.com/alephnan/CatalanTranscendence/blob/b37bf00c268ed0632f40b730d34f0919257468bf/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/rounding.md)

Suppose $x$ is irrational and (1) fails. There is a sequence of integers $m\to\infty$ and nearest integers $h$ with $h-H_m(x)=o(m^{-E})$. Set $D=2t-1$. In a prospective $R(M,Y)\in\mathbb Q[M,Y]$ of total degree at most $D$, set to zero the coefficients of the powers $m^D,\ldots,m^0$ in $R(m,H_m(x))$ using (2). These are at most $(D+1)t$ rational linear conditions on $(D+1)(D+2)/2>(D+1)t$ unknowns. There is a nonzero solution, which we scale to have integer coefficients. This only uses finitely many terms of (2). Thus $R(m,H_m(x))=O(1/m)$. The derivative of $R$ in $Y$ is $O(m^{D-1})$ for $|Y|=O(m)$. Since $E\ge D-1$, $R(m,h)=o(1)$ on the sequence. The integer $R(m,h)$ vanishes eventually.

A rational irreducible factor of $R$ contains infinitely many of these distinct points, on passing to a subsequence. It is absolutely irreducible: otherwise each rational zero lies on two distinct Galois-conjugate geometric components, whose intersection is finite. Discard any of the finitely many singular points. Write $C$ for the resulting irreducible affine plane curve and view $M,Y$ as rational functions on its smooth projective normalization. A point at infinity here means a geometric point of the normalization above the complement of the affine curve.

We use Siegel's integral-points theorem in the following form: an absolutely irreducible affine curve over $\mathbb Q$ with infinitely many integer points has at most two geometric places at infinity. One may also apply the smooth $S$-integral formulation by lifting the nonsingular points to the normalization. Its coordinate ring before projective completion is finite integral over the affine coordinate ring, and inverting one fixed integer suffices to clear the coefficients in monic equations for finitely many generators. Thus the lifted rational points are $S$-integral for a fixed $S$. [Bilu, Fuchs, Luca and Pintér, §4, Theorem S](https://real.mtak.hu/10012/1/dectcf50305.pdf) · [Vojta, *Diophantine Approximation and Nevanlinna Theory*, Theorem 19.1](https://math.berkeley.edu/~vojta/cime/cime.pdf)

In plane coordinates $[M:Y:1]$, the limit at infinity is $[1:x:0]$. All conjugates of this projective point also lie on the projective curve defined over $\mathbb Q$. Hence there are at least $[\mathbb Q(x):\mathbb Q]$ distinct points at infinity. This already excludes all algebraic degrees at least three.

## 2. The quadratic case forces a conic identity

Suppose $x$ is quadratic with conjugate $x'\ne x$. There are exactly two geometric places at infinity. Each lies above a different direction $[1:x:0]$ or $[1:x':0]$. On a subsequence the normalized integer points approach the first place $P$. The function $M$ has a pole there, of order $e\ge1$. The two places are conjugate, so $M$ has the same pole order $e$ at the second place $P'$. The finite nonzero limits of $Y/M$ are $x,x'$, hence $Y$ also has pole order $e$ at both. Write $d=d_0$, and choose any algebraic automorphism carrying $x$ to $x'$. It takes $P$ to $P'$ and carries $d$ to a number $d'$.

Along the original sequence $Y-xM-d=O(1/M)$ by (2) and the assumed closeness. A function with a pole on a smooth curve is unbounded along every sequence tending to that place. Thus $M(Y-xM-d)$ is regular at $P$, so $Y-xM-d$ vanishes there to order at least $e$. After conjugation, $Y-x'M-d'$ vanishes to order at least $e$ at $P'$. At the other place each factor has pole order at most $e$, and both are regular on the affine normalization. Their product is a global regular function on a smooth projective curve, hence a constant $L$:
\[
 (Y-xM-d)(Y-x'M-d')=L .
 \tag{3}
\]
This argument uses both places, with no assumption that $M$ has a simple pole or that $d\in\mathbb Q(x)$.

Set $\Delta_x=x-x'\ne0$, $D_0=d-d'$ and $\zeta=h-mx-d$. Along the sequence, $E\ge4$ makes
$\zeta=\sum_{j=1}^4d_jm^{-j}+o(m^{-4})$. Match the powers $1,m^{-1},m^{-2},m^{-3}$ in $\zeta(\Delta_x m+D_0+\zeta)=L$. Since $d_1\ne0$, the necessary invariant is
\[
 \begin{aligned}
 \Delta_x d_1 &=L, &
 \Delta_x d_2 +D_0d_1 &=0,\\
 \Delta_x d_3+D_0d_2+d_1^2 &=0, &
 \Delta_x d_4+D_0d_3+2d_1d_2 &=0,\\
 \mathcal K(r)&=d_1^2 d_4+2d_2^3-3d_1d_2d_3=0 .
 \end{aligned}
 \tag{4}
\]
In particular, an indefinitely good approximation by integer points on a Pell-type conic is a real alternative that must be checked. The next calculation excludes it for these specific moments.

## 3. Rational certification of the obstruction

Write $z=1/m$, $\delta=h-mx$, $u=\delta+1/2-x$, $q=x(1-x)$ and $b=1-2x$. With $\mu_j=\mathbb E[(T-x)^j]$, integration by parts gives
\[
 (1+(j+1)z)\mu_{j+1}
   =z\big[(u+jb)\mu_j+jq\mu_{j-1}\big],\qquad \mu_0=1.
 \tag{5}
\]
At $j=0$ the second term on the right is absent. Put $R_j=F^{(j)}(x)/F'(x)$, $j\ge1$. If $\mathcal D=(2r)^{-1}d/dr$, the explicit density gives
\[
 R_1=1,\quad R_{j+1}=\mathcal D R_j+R_2 R_j,\quad
 R_2=\frac1{2r}\left(\frac1{r-2}-\frac2r-\frac1{2(r-1)}
              -\frac1{2(r+1)}-\frac1{2(r-1/2)}\right).
 \tag{6}
\]
For $s=1,\ldots,5$, insert $\delta=\sum_{i=0}^{s-2}d_i z^i$ in (5), taking the empty sum when $s=1$. Then
\[
 d_{s-1}=-[z^s]\sum_{j=1}^{2s}\frac{R_j\mu_j}{j!}.
 \tag{7}
\]
Indeed the missing term $d_{s-1}z^{s-1}$ contributes precisely $d_{s-1}z^s$ to the normalized expectation. Formula (7) is a finite computation with rational functions. It yields
\[
 \mathcal K(r)=
 -\frac{N(r)}
 {108716359680\,r^{11}(r-1)^4(r+1)^4(r-2)^{12}(2r-1)^{15}},
 \tag{8}
\]
where the degree-51 primitive $N$ is given by all its ascending integer coefficients in the [certificate](certificate.json). The positive leading coefficient is $1002456000$ and survives modulo $11$.

The following degree bound certifies the numerator identity through rational point evaluations alone. Put
$W=r(r-1)(r+1)(r-2)(2r-1)$ and $\mathcal A_j=\{P/W^j:P\in\mathbb Q[r],\ \deg P\le6j\}$. These classes are nested. Addition uses the larger index, multiplication uses the sum, and $\mathcal D$ increases an index by at most two. Equation (6) gives $R_j\in\mathcal A_{2j-2}$. In (5), a term reaching $\mu_j$ with $l$ single steps and $k$ double steps satisfies $l+2k=j$. The $l$ single steps bring one factor from $u$ or $b$, and each double step brings a factor $q\in\mathcal A_4$. If the extra powers from the series in $u$ sum to $v$, the term starts at a power at least $l+k+v$. The numeric inverse factors $1/(1+(i+1)z)$ can only add powers. Inductively the coefficient of $z^i$ in $u$ lies in $\mathcal A_{6+8i}$ for the known $d_i$ used in (7). Including $R_j$, any contribution at order $s$ then has index at most
\[
 (2j-2)+6l+4k+8v=8(l+k+v)-2\le8s-2 .
\]
This proves $d_i\in\mathcal A_{6+8i}$ from (7), starting with the empty shift. Therefore $\mathcal K\in\mathcal A_{66}$. The right side of (8) belongs to the same class by its displayed denominator and numerator degree. After multiplication by $W^{66}$ both sides have degree at most $396$. The standard-library [replay](replay.py) checks them at the $397$ distinct rationals $r=j/(2j+2)$, $1\le j\le397$. It obtains its $\mu_j$ independently from the raw rising-factorial beta moments. This proves (8) over $\mathbb Q(r)$ by polynomial identity. An optional [symbolic regeneration](conic_check.py) uses (5) directly.

Finally, over $\mathbb F_{11}$ the replay computes
\[
 \deg\gcd\big(\bar N,X^{11^j}-X\big)=0,\qquad 1\le j\le4.
 \tag{9}
\]
Every irreducible polynomial over $\mathbb F_{11}$ of degree $j$ divides $X^{11^j}-X$, as can be seen in the field of $11^j$ elements. Gauss's lemma and the nonvanishing leading coefficient show that any rational factor of $N$ of degree at most four would yield a nonconstant finite-field factor of degree at most four. Equation (9) excludes every such factor. If $x$ is quadratic, $\sqrt x$ has degree at most four. Its denominator in (8) is nonzero on $0<r<1/2$. Thus $\mathcal K(r)\ne0$, contradicting (4) and proving (1).

## 4. Consequences for the Catalan resultant

Conditionally suppose $G$ has degree $D_G\ge2$, with primitive minimal polynomial $T$, positive leading coefficient, and a smaller real conjugate $\alpha$. Let $x$ solve $F(x)=G-\alpha$. For the positive-leading primitive order-one polynomial $P_{m,h}=AX-B$, the affine moment identity gives $B/A=G-\lambda(m,h)$. If $x$ is algebraic and $h/m\to x$, then
\[
 \log|\operatorname{Res}(T,P_{m,h})|=D_G\log A+O_{x,T}(\log m),
 \qquad
 \liminf_{m\to\infty}\frac{\log|\operatorname{Res}(T,P_{m,h})|}{m}
 \ge 2D_Gx.
 \tag{10}
\]
Indeed, at $\alpha$ the distance of $B/A$ is $|\lambda(m,h)-F(x)|$, bounded below by the polynomial bound above and bounded above along the sequence. The distances at the other conjugates tend to nonzero constants because $B/A\to\alpha$. Use the exact formula $|\operatorname{Res}(T,P)|=A^{D_G}|T(B/A)|$ and the primitive denominator rate from #89. [#89, (9)–(10) and exceptional slopes, at b441884d4bcfa520e344fdad63728950203e37c5](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/primitive.md)

In the quadratic case, zero exponential growth at an exceptional slope now requires that slope itself to be transcendental. The statement concerns the slope. Its nature at a hypothetical quadratic conjugate of the actual $G$ is unknown. Generic exponential cancellations do occur on some real slopes by the dense-set construction in #90. The present theorem places every one of those slopes outside $\overline{\mathbb Q}$.
