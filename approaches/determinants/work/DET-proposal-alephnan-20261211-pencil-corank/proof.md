# A uniform rank bound for the Catalan mixed moments

## 1. Rate check and theorem

**Proved here.** Let $n\ge1$, $b,q,g,h\ge0$ be integers, $2g<n$. Set
$$
 L=n+b+q,\qquad C=L+g,\qquad H=C+h,\qquad A=b+q+2g.
$$
Write $\mathcal A(X)$ for the $n\times n$ pencil in §2 associated to Catalan's constant
$G=L(2,\chi_{-4})$, the odd primitive character of conductor four. Then
$$
 \operatorname{rank}_{\mathbb C}\mathcal A(x)\ge n-2
 \qquad\text{for every }x\in\mathbb C.
 \tag{1}
$$
Replace row $g-j$ by row $g-j$ minus row $g+j$ for $1\le j\le g$. At each $x$ there is a nonzero minor of the transformed matrix obtained by deleting at most two rows **all indexed at least $g$**, and a suitable set of equally many columns. The choices may depend on $x$. The empty minor equals one. For large $n$ this assertion always concerns positive size.

**Why this threshold matters.** [Litsey's G239, Proposition 2.1 and Remark 1.2][g239] need nonvanishing for rational approximations. For a design scaled by $N$, let $dN=n-g$ and suppose the available log clearing, log decay and negative log radius are $\Lambda N^2+o(N^2)$, $-DN^2+o(N^2)$ and $\rho N+o(N)$ respectively. For minor polynomials of degree at most $dN$, the same test needs
$$
 D>\Lambda,\qquad \mu>d\rho/(D-\Lambda).
$$
The [minor estimates](transfer.md) retain all three exponents under explicit source hypotheses. In particular the number of deleted rows is bounded independently of the stride and of the approximation denominator. Neither a prime dilation nor a computation of characteristic polynomials enters (1).

**Conditional control.** With $(n,b,q,g,h)=(232,35,12,21,15)N/4$ and $4\mid N$, take $D=6519.75127$, $\Lambda=6461.151039$, $\rho=265.483$ from [G239, §§2–3 and 8][g239]. Then $d=211/4$ and $d\rho/(D-\Lambda)<238.9791$. The gap $58.600231$ is positive, so it is worth transferring the estimates. Removing content after clearing can only help. The [replay](check.py) gives the following explicit parts of the cost divided by $N^2$. The second column uses the change in the dyadic quadratic expression of [the transfer, §2](transfer.md) with two deletions, multiplied by $\log 2$. The last uses the log of the coefficient-clearing factorial $(dN)!$. The unknown lower-order terms are excluded from these samples.

| $N$ | Dyadic change | Coefficient clearing |
| ---: | ---: | ---: |
| 4000 | 0.00901 | 0.14849 |
| 16000 | 0.00225 | 0.04169 |
| 64000 | 0.00056 | 0.01157 |

The result targets M1, with no new unconditional numerical bound. The input decay and clearing proofs remain separate. No higher degree is excluded.

## 2. Exact pencil

We use the polynomial rows and rational recurrences in [OpenAI, §2][oai] and [Litsey, §2][v7]. These formulas are definitions for (1). The proof below is independent of any analytic asymptotics or formal build.

With the Taylor branch at zero put
$$
 f(z)=\sqrt{1-z^2},\quad y=z/f,\quad w=z/(1+f),\quad
 U_r=(1-z)^h z^{C-1}w^{r-g},\quad 0\le r<n .
$$
Let $U_r^*$ use $w^{-1}$ instead of $w$. Define
$$
 P_r=(U_r+U_r^*)/2,\qquad D_r=y(U_r^*-U_r)/2,\qquad B_r=-3D_r/2.
$$
By the two Chebyshev recurrences these are $(1-z)^h z^{C-1}$ times, respectively for $P_r,D_r$, the polynomials $T_{|r-g|}(1/z)$ and $\mathrm{sgn}(r-g)U_{|r-g|-1}^{\rm Ch}(1/z)$, where $U^{\rm Ch}_{-1}=0$ and $U^{\rm Ch}$ denotes the second kind. Indeed $(w+w^{-1})/2=1/z$ and $(w^{-1}-w)/2=1/y$. The pairs $(P_r,B_r)$ are independent, since $P_r+2B_r/(3y)=U_r$ and the Laurent powers of $w$ are independent. Every combination $(P,B)$ has
$$
 \deg P,\deg B<H,\qquad (1-z)^h\mid P,B,\qquad
 P=O(z^A),\quad B=O(z^{A+1}),\quad B+\tfrac32 yP=O(z^L).
 \tag{2}
$$
For the last equality use $yP_r-D_r=yU_r$ of order $L+r$. The support follows from $|r-g|\le n-1-g$.

Fix $x\in\mathbb C$. Use $m_0=2$, $m_1=0$ and $(i+1)m_i=i m_{i-2}$ for $i\ge2$. Write $H_j^{(s)}=\sum_{l=1}^j l^{-s}$ and $H_j^{(1)}=H_j^*$. Define $\mathcal M,\mathcal Z$ on nonnegative indices by
$$
\begin{aligned}
 \mathcal M(i,0)&=a_i,\quad\mathcal M(0,j)=c_j,\quad
 a_0=c_0=4x,\quad a_1=2,\quad c_1=0,\\
 i a_i&=(i-1)a_{i-2}+m_{i-2}+m_{i-1}\quad (i\ge2),\\
 (j-1)c_j&=(j-2)c_{j-2}+2/(j-1)\quad (j\ge2),\\
 \mathcal M(i,j)&=\mathcal M(i-1,j-1)-m_{i-1}/j\quad(i,j\ge1),\\
 \mathcal Z(i,j)&=
 \begin{cases}
 (H_i^*-H_j^*)/(i-j)&i\ne j,\\
 -H_i^{(2)}&i=j .
 \end{cases}
\end{aligned}
$$
In particular $\mathcal Z(i,0)=H_i^*/i$ for $i>0$ and
$\mathcal Z(i,j)=\mathcal Z(i-1,j-1)-1/(ij)$ for $i,j\ge1$.
Extend each first argument linearly from $z^i$. Our matrix is
$$
 \mathcal A(x)_{rk}
 =\sum_{v=0}^q(-1)^v\binom qv
   \big(\mathcal M(P_r,b+k+v)+\mathcal Z(B_r,b+k+v)\big),
 \qquad 0\le r,k<n .
 \tag{3}
$$
The matrix is affine over $\mathbb Q$ in $x$. The old $G$ coefficient is recovered by propagating $4x$ in the recurrence for $a_i$, giving $4x\,4^{-l}\binom{2l}l$ at $i=2l$ and zero at odd $i$. At $x=G$ the suppressed starts $\pi^2/4$ in $c_1$ and $\pi^2/6$ in $\mathcal Z(0,0)$ would contribute $\frac{\pi^2}6[z^j]\left(\frac32yP_r+B_r\right)$ to raw column $j$, zero for $j<L$ by (2). This identifies the precise normalization of the source pencil.

**Pure rows.** The $g$ changed rows have $P=0$ and their $B$ polynomials span $z^L(1-z)^h$ times the polynomials of degree $<g$ by second-kind triangularity. They form the full space of combinations with $P=0$ by first-kind triangularity. They are independent as matrix rows for every $x$. Indeed, for $i\ge L>j$, $\mathcal Z(i,j)=\int_0^1\int_0^1 t^i s^j/(1-ts)\,dt\,ds$ by a telescoping sum. In the monomial basis just described the first $g$ columns give the mixed moments of $1/(1-ts)$ with weights $t^L(1-t)^h$ and $s^b(1-s)^q$. Expanding the determinant and averaging over the two permutations of integration variables gives the integral, divided by $(g!)^2$, of the product of weights times
$$
 \prod_{i<j}(t_j-t_i)(s_j-s_i)\det[1/(1-t_i s_j)].
$$
The Cauchy formula makes it strictly positive at distinct interior points. Absolute integrability follows by expanding, since $\int_0^1\int_0^1(1-ts)^{-1}dt\,ds<\infty$. For $g=0$ the assertion is vacuous.

## 3. Four functions controlling both ends

Consider the complex vector space of row combinations in the left kernel of (3). Every nonzero combination has $P\ne0$ by the pure-row argument. We associate to each combination a polynomial row and show that the space has dimension at most two.

Write $Q=(1-z)^q$, $l=\log(1-z)$ with $l(0)=0$, and
$$
 Z=\sum_{j\ge1}(H_j^*/j)z^j,\qquad M=\sum_{j\ge0}c_j z^j,\qquad
 F=(1,l,Z,M)^{\!t},\quad Y=(0,0,1,\tfrac32 y)^{\!t}.
$$
All are analytic near zero. Define the four series at infinity
$$
 u=\sum_{i\ge1}z^{-i}/i,\quad
 m=\sum_{i\ge1}m_{i-1}z^{-i},\quad
 v=\sum_{i\ge1}(H_i^*/i)z^{-i},\quad
 a=\sum_{i\ge1}a_i z^{-i}.
$$
A subscript $+$ takes the polynomial part, including the constant. Put
$$
 R=(Pm+Bu)_+,\qquad S=(Pa+Bv)_+ .
$$
Then
$$
 \sum_{j\ge0}\big(\mathcal M(P,j)+\mathcal Z(B,j)\big)z^j
 = S+Rl+BZ+PM .
 \tag{4}
$$
Indeed, on passing from monomial degree $i-1$ to $i$ the $\mathcal M$ series is multiplied by $z$ and one adds $a_i+m_{i-1}l$. For $\mathcal Z$ one adds $H_i^*/i+l/i$. This proves (4) inductively.

Let $T$ truncate $Q(S+Rl+BZ+PM)$ to degrees $<b+q$ and put
$$
 C_0=(QS-T,\ QR,\ QB,\ QP).
$$
The coefficient at $b+q+k$ is $(-1)^q$ times the filtered equation, so at zero and infinity respectively
$$
\begin{aligned}
 C_0 F&=O(z^L),& C_0 Y&=O(z^L),\\
 C_0 J&=O(z^{q-1}),& C_0 I&=O(z^{b+q-1}),\\
 J&=(0,1,-u,-m)^t,& I&=(1,0,-v,-a)^t .
\end{aligned}
\tag{5}
$$
The row $C_0$ depends linearly and injectively on the kernel combination. The first line uses (2) for $Y$. The second uses that subtracting a polynomial part leaves $O(z^{-1})$. At $b+q=0$ take $T=0$.

Define
$$
 K=z(1-z^2),\qquad
 N(z)=
 \begin{pmatrix}
 0&0&0&0\\
 -z(1+z)&0&0&0\\
 0&-(1+z)&0&0\\
 -4x&-2z&0&1
 \end{pmatrix},
 \qquad C_{i+1}=K C_i'+C_i N .
$$
Direct coefficient comparison gives
$$
 KF'=NF,\qquad KY'=NY,\qquad
 KJ'=NJ,\qquad NI-KI'=-z(1+z)J .
 \tag{6}
$$
For example $KM'=M-4x-2zl$, $KZ'=-(1+z)l$ and $Ky'=y$. At infinity the four identities are $Ku'=1+z$, $Km'=m+2z$, $Kv'=z(1+z)u$, $Ka'=a+4x+z(1+z)m$. These include the $z$ and constant terms since $a_1=m_0=2$ and $2a_2=4x+2$.

## 4. The determinant cannot vanish identically

We first treat $B\ne0$. Write $W=\det[C_i]_{i=0}^3$ with the four rows stacked. We prove $W\not\equiv0$ for **every** complex $x$, even when the row polynomials have common zeros.

On $0<z<1$ take four solution columns of $K V'=NV$, namely $F$, $e_3$, $y e_4$ and
$$
 V=(0,1,\log(1-z)-\log z,\ t(z))^t,\qquad Kt'=t-2z.
$$
Here $e_i$ denotes the $i$th standard column numbered from one. A solution $t$ exists on this interval by dividing by $y$, which yields
$$
 (t/y)'=-2/(z\sqrt{1-z^2}).
$$
These columns form an invertible matrix. For each column $V_*$ the successive products $C_i V_*$ are obtained from $C_0 V_*$ by applying $K\,d/dz$ repeatedly. Thus nonvanishing follows from linear independence over constants of the four analytic functions $C_0 V_*$. Indeed, the usual derivative Wronskian differs by a power of $K$. Independent analytic germs admit a constant basis change making their vanishing orders distinct at an interior point, giving a nonzero leading Wronskian coefficient by the Vandermonde formula.

The two products $QB$ and $yQP$ are independent since $y$ is not rational, as seen by the simple pole of $y^2$ at one. At zero $t=y(-2\log z+\text{analytic})$. The product with $V$ therefore has logarithmic coefficient $-Q(B+2yP)\not\equiv0$, whereas the three others are analytic at zero. It remains to exclude the product with $F$ from the span of the two algebraic products.

Near one set $s=\sqrt{1-z}$. The equation $Z'=-l/(z(1-z))$ gives $Z=\frac12 l^2+A_0(s)+A_1(s)l$ with $A_0,A_1$ analytic at zero. The equation for $(M-4x)/y$ has derivative $-2l/(z\sqrt{1-z^2})$, so in the $s$ coordinate its derivative is an analytic function times $l$. Integration gives a sum of terms meromorphic in $s$ times $1,l$ for $M$. In particular the coefficient of $l^2$ in $C_0F$ is $QB/2$, nonzero as a germ. No finite vanishing order of this coefficient suffices to remove the logarithm. Powers of $l$ are independent over meromorphic germs in $s$ since continuation around zero in $s$ translates $l$ by $4\pi i$. This proves the assertion for $B\ne0$.

If $B=0$, omit coordinate three and use $W=\det[C_i]_{i=0}^2$ in the three remaining coordinates. The equations close because the third component of each $C_i$ is zero. Use the three projected solutions $F,y e_4,V$. The argument at zero still removes $V$. At one the coefficient $T_1$ of $l$ in $M$ satisfies $K T_1'=T_1-2z$ by (6). It cannot be a rational function. A rational solution could have no pole at zero by comparing the leading negative powers, then comparison of the coefficient of $z$ gives the impossible equation $0=-2$. Hence $Q(R+PT_1)$ does not vanish identically. This gives independence and $W\not\equiv0$ in the three-coordinate case too.

## 5. The order count

Let $\mathscr V$ be the complex vector space of rows $C_0$ from §3. All derivatives below use $\nabla E=KE'+EN$. Set
$$
 B_0=2H+4q+b .
$$
We first give bounds valid for determinants formed with **different** elements of $\mathscr V$ and their derivatives. We will then take a single element with improved bounds at infinity.

At zero the products $C_i F,C_i Y$ retain orders at least $L$ by (5) and (6), since $K$ has a simple zero. The fourth component retains order at least $A$ since its recurrence is $K\,d/dz+1$. The columns $F,Y,e_2,e_4$ have determinant a unit at zero. At one, the third and fourth components retain order at least $h+q$ and the second retains order at least $q$ by its recurrence. Thus for any determinant of four such rows,
$$
 \operatorname{ord}_0\det\ge2L+A,\qquad
 \operatorname{ord}_1\det\ge2h+3q ,
$$
whose sum is $B_0$.

At infinity take columns $I,J,e_3,e_4$, of determinant one. By (5) the four products with $C_0$ have respective growth $O(z^{d_j})$ for
$$
 (d_1,d_2,d_3,d_4)=(b+q-1,q-1,H+q-1,H+q-1).
$$
After $i$ derivatives each exponent increases by at most $2i$. In fact
$$
 C_{i+1}J=K(C_iJ)',\qquad
 C_{i+1}I=K(C_iI)'-z(1+z)C_iJ
$$
and $b\ge0$. The last two components use $K\,d/dz$ and $K\,d/dz+1$ respectively. These bounds work also for negative exponents. A determinant with total derivative order $s$ therefore has degree at most $B_0-4+2s$.

**Rational span.** The dimension of the span of $\mathscr V$ over $\mathbb C(z)$ is at most two. Indeed, four independent rows would contradict the bounds with $s=0$. Suppose there are three. Any $\nabla E$ for $E\in\mathscr V$ lies in their rational span, since adjoining it gives $s=1$. By the product rule the span is then stable under $\nabla$. Any member with $B\ne0$ contradicts §4 by its four independent successive rows. If every member has $B=0$, omit coordinate three. By (2), $\operatorname{ord}_0 P\ge L-1$. Three independent rows with no derivatives have determinant orders at least $2L-1$ at zero and $h+2q$ at one, by taking columns $F,e_2,e_4$ at zero in the retained coordinates. Its degree at infinity is at most $H+3q+b-3$ using $I,J,e_4$. The order sum exceeds this by $n-g+2$.

**A simultaneous reduction at infinity.** Suppose now $\dim_{\mathbb C}\mathscr V\ge3$, so $n-g\ge3$ by the independent pure rows. For each $E\in\mathscr V$ take the limits as $z\to\infty$ of its four products with $I,J,e_3,e_4$, divided respectively by $z^{d_j}$. This complex linear map has rank at most two. Indeed every three-row minor after these column operations is identically zero as a Laurent series by the rational span bound, and remains zero on taking limits. Thus there is a nonzero $C_0$ for which all four exponents improve to $d_j-1$. The derivative bounds preserve the improvement, since $d_1\ge d_2$.

If $B=0$ use the three-row Wronskian in §4. Its degree is at most
$$
 H+3q+b-3-3+2(0+1+2)=H+3q+b ,
$$
and its orders at zero and one still sum to at least $2L-1+h+2q$, giving an excess of $n-g-1>0$.

Suppose instead $B\ne0$ and use the four-row Wronskian $W$ in §4. At zero there is **one more order**. Both $C_i F$ and $C_i Y$ arise by repeated application of $K\,d/dz$ to series of order at least $L$. In either column the coefficients of $z^L$ are a multiple of $(1,L,L^2,L^3)^t$, even if the first coefficient vanishes. Hence $\operatorname{ord}_0 W\ge2L+A+1$.

At $z=-1$ we claim $\operatorname{ord}_{-1}W\ge3$. Replace rows two through four by
$$
 C_1,\qquad B_*=(\nabla-1)C_1,\qquad (\nabla+2)B_* .
$$
This is unit triangular. The matrix $N(-1)$ has rank one and is idempotent. Therefore $C_1(-1)$ is in its row space and $B_*(-1)=0$. Since $K'(-1)=-2$, the last row is divisible by $z+1$ with quotient at $-1$ equal to $B_*'(-1)N(-1)$. Remove one factor $z+1$ from each of the last two rows. Row two and the new last row now both evaluate into the same line, giving the extra factor, including when either vector is zero.

Finally at infinity $d_3=d_4$. The leading coefficient pair of the last two components at exponent $d_3-1+2i$ is a scalar multiple of the initial pair at exponent $d_3-1$. Only the derivative contributes to the new top exponent, with multiplier $-(d_3-1+2(i-1))$ at step $i\ge1$. This includes zero or deficient leading terms. The two columns of leading coefficients are dependent. Thus
$$
 \deg W\le B_0-4-4+2(0+1+2+3)-1=B_0+3 .
$$
The orders at $0,1,-1$ total at least $B_0+4$, contradicting §4.

This proves (1). Extend the independent pure rows of §2 to a basis of the row space using unchanged rows. On the resulting full-row-rank submatrix choose independent columns. The retained square minor proves the stated deletion property. The finite family has no common complex zero at any fixed size. Neither one fixed minor nor the original determinant is asserted nonzero for every $x$.

**Sources and scope.** The historical formulas are [OpenAI, Proposition 2.1 and the preceding recurrences][oai] at `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, and [Sean Litsey, v7, §2][v7]. The comparison uses [Litsey's G239, §§2–4][g239] at `e0600b0eb920c02237c14515057b77f2638423e8`. The definitions and source statements were checked. No theorem about a prior pencil's nonvanishing or analytic behavior is used to prove (1).

[oai]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex
[v7]: https://hexagonmath.org/pdf/2610.00187v7
[g239]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
