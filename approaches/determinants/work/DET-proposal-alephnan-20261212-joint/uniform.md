# A fixed disk for the two faces at one

## 1. Conditional input and conclusion

This is a supporting estimate for DET-20261212.slit-reduction.
Fix the zero-period curve with (C1)–(C6) and the local expansions
of [curve.md](curve.md), including the branch point brackets, and
the two Rouché bounds of [J5](jets.md#3-a-fixed-circle-about-one).
Use $k=N/128$, $(n,b,q,g,h,C,H)=(7424,1118,405,676,490,9623,10113)k$,
$\kappa=74k$ and $R=(17/10000)^2$. For a prefix $o$ write the actual
indices as $(m,B,Q,G_0,H_0,C_0)$ in the notation of
[the row problem](rh.md#2-the-row-space). In particular
$\Delta h=H_0-h$, $\Delta C=C_0-C$, $\Delta g=G_0-g$.
Put $\Lambda_l=\operatorname{diag}(e^{nl_i})$, the matrix $D_l$
of [the endpoint argument](jets.md), and
$L(w)=\log(w)/(2\pi i)$ with the principal log.

For each fixed $\sigma>0$ assume existence and
[the normalized matrix bounds](compact.md#2-bounds-to-prove)
on one closed arc of positive length and $|\beta|\le e^{-128\sigma k}$
for all large $k$. The bounds apply on both faces of each fixed
compact set avoiding the marks. For the nominal conclusion assume
only the empty prefix. For the simultaneous extension assume them
for every one of the 27,918 prefixes, on that same parameter set.
The proposed [reflection argument](compact.md#reflection-fixes-the-offset-and-parity)
uses $\pi/4\le\arg\alpha\le3\pi/4$ under the stated curve and
marked-chart hypotheses. These estimates remain subject to
independent review.

The conclusion holds for every $k\ge k_0(\sigma)$, all allowed
prefixes, all those $\alpha,\beta$ and both closed faces.
The threshold includes the finitely many fixed circles and annuli
used below. Constants may depend on the fixed curve, $\sigma$
and the chosen compact sets. They are independent of the size,
face, parameter pair and derivative order. At scale $k$ the
Taylor row has common coefficients through $H_0-1$ and
uniform derivative estimates on $|w|\le R/16384$. In particular
the nominal orders for all four blocks are covered. The physical
disk is fixed as $k$ increases. The $\beta$-disk is the terminal
one from the determinant telescope.

## 2. A disk at one that works at every prefix

The following strengthens [J6–J8a](jets.md#4-from-a-fixed-circle-to-both-faces-of-the-slit) from the nominal tuple to all prefixes of the specified word. Only the empty prefix is needed for J9. To avoid confusing the index $B$ with the inverse row, set
$$
 R_j=e_j^tY^{-1}\Lambda_l^{-1}\quad(j=3,4),\quad
 \mathcal B_o(w)=d(z)(Z^{G_0},-Z^{-G_0},0,0)Y(z)^{-1}\Lambda_l^{-1},
 \qquad z=1+w.
$$
The nominal $\mathcal B_0$ is $\widehat B$ in jets.md. Write $W=z^B(1-z)^Q$. The right shear has zero last two rows in its increment. The left jump is $P_{12}(I+WE_{34})$. Inverting gives zero jump of $R_4$ everywhere, zero jump of $R_3$ on the positive ray, and $-WR_4$ on the negative ray. Therefore $R_4$ and $J_3=R_3+LWR_4$ are holomorphic through zero. For fixed size the cofactor estimate $O(|w|^{-1/2})$ suffices to remove the isolated singularity.

Use the analytic primitive $G_3$ of the unique bounded third sheet on this disk, rephased so $\Re G_3=\Re g_3$. Let $M_3=\max_{|w|\le R}\Re G_3$ and $M_4=\max_{|w|=R}(-\Re g_4)$. The outer circle and the maximum principle give $\|R_4\|\le C e^{nM_4}$. For $k\ge6$ every prefix satisfies
$$
 B/n\le (1118+10113/6)/7424<1,\qquad Q/n\ge405/7424.
$$
Choose a single $r_*>0$ smaller than $R$, the radius of the chart at one and $R/16384$, such that
$$
 M_3+M_4+\log(1+R)+\frac{405}{2\cdot7424}\log r_*<-1 .
$$
Then $\|e^{nG_3}LWR_4\|\le C e^{-n}$ on both faces for $0<|w|\le r_*$. Indeed $|L(w)||w|^{Q/2}$ is bounded for $Q\ge2$ and the other half of the power gives the displayed inequality. On the **fixed** circle $|w|=r_*$ the compact estimate controls $e^{nG_3}R_3$. Apply the maximum principle to $e^{nG_3}J_3$ inside and subtract the small term. On $r_*\le|w|\le R$ use the compact estimate directly. This proves
$$
 \|R_3(1+w)\|\le C e^{-n\Re G_3(1+w)}
$$
on both sides and through the tip with constants uniform over all the stated data.

The auxiliary disk can be as small as needed for fixed $\sigma$. The annulus bridges the distance to the extraction circle of radius $R$.

## 3. Fixed-radius control of growing derivatives

### Retain the phase margin

Put $r_0=17/10000$, $R=r_0^2$, $a_3=10113/7424$, $\tau=5.72r_0$ and $c_0=\Re g_1(1)=\Re g_2(1)$. The radial calculation in [J5](jets.md#3-a-fixed-circle-about-one) gives the stronger tolerance
$$
 \tau_0=r_0\big(2\cdot 2.704+r_0(180+a_3/(1-R))\big),\quad
 \tau-\tau_0=\frac{121088570717}{19333277460000000}>6\cdot10^{-6}.
$$
This uses $|v|\le2.704+180|u|$ and integration of $2v+2a_3u/(1+u^2)$ from $0$ to $\sqrt w$. Set $M_0=e^{n(-c_0+\tau_0)}$, $M=e^{n(-c_0+\tau)}$ and $\nu=.06n$. On $|w|=R$ the shear gives inverse coefficients $d((1-a)Z^{G_0},-Z^{-G_0})$. The finite extra factors $Z^{\pm\Delta g}$ are bounded, so $\|\mathcal B_o\|\le C M_0$.

The negative ray has no jump of $\mathcal B_o$ because $d$ changes sign and $Z$ inverts under the coordinate swap. On the positive ray its jump is
$$
 \Delta_o(u)=-2\pi i(w_o-w_i)\,u^{H_0}(1+u)^{-C_0-H_0}R_3(1+u).
$$
It continues into $0<|u|\le R/4$, $|\arg u|\le\pi/4$. The extra factor relative to the nominal powers is $u^{\Delta h}(1+u)^{-\Delta C-\Delta h}$, of modulus at most one there and on $0<u\le R$, since $\Delta h,\Delta C\ge0$ at all prefixes. For the remaining phase put
$$
 J(u)=-\Re G_3(1+u)+(490/7424)\log|u|-a_3\log|1+u|.
$$
The gap sign on $I_6$ gives $J(R)\le-c_0+\tau_0$. On $0<t\le R$, $tJ'(t)\ge490/7424-(1000+a_3)R>.06$. On the sector, $|G'_3|\le1000$ gives
$$
 J(u)-J(R)\le(490/7424)\log(|u|/R)+2R(1000+a_3/(1-R))
 \le .06\log(|u|/R).
$$
The last inequality follows from $\log(R/|u|)\ge\log4>1$ and the exact positive difference $490/7424-.06-2R(1000+a_3/(1-R))=41427658687/193332774600000$. Thus
$\|\Delta_o(u)\|\le C M_0 (|u|/R)^\nu$ throughout the sector and on the real segment.

### Differentiate on the two fixed detours

For a fixed size the factor $d$ cancels $\det Y$, so $\mathcal B_o$ is bounded at the tip. The slit-disk Cauchy formula is the outer circle plus the positive-ray integral of $\Delta_o$, divided by $2\pi i$. For the upper half-disk move the initial quarter of the ray to angle $-\pi/4$ and return by the circular connector. For the lower half-disk use $+\pi/4$. The swept sector contains no evaluation pole. The small closing arc disappears by the preceding power estimate. These formulas give the corresponding boundary values up to the positive ray.

Take **all** $|w|\le R/16384$ in either closed half-disk and $0\le j\le149k$. After $j$ derivatives and division by $j!$ the kernel is $(u-w)^{-j-1}$. For $|u|\ge R/4$ its cost relative to $|u|^{-j-1}$ is bounded by
$$
 (1-1/4096)^{-j-1}\le e^{(j+1)/4095}
 \le e^{150k/4095}
 =e^{(5/1013376)n}<e^{5\cdot10^{-6} n}.
$$
The outer circle, connector and remaining straight segment before this loss cost at most $C M_0 R^{-j}(1+4^{j-\nu}+1/(\nu-j))$. On the short ray $|u-w|\ge|u|/2$ by angular separation. Its cost is bounded by
$$
 C M_0 R^{-j} \frac{2^{j+1}4^{j-\nu}}{\nu-j}.
$$
That quotient is bounded since $\nu=445.44k>2(149k)$. The difference between the available margin and the first loss is $47725091153/35904658140000000>10^{-6}$. Therefore on this **fixed** disk
$$
 \boxed{\displaystyle
 \max_{0\le j\le149k}
   R^j \frac{\|\mathcal B_{o,\pm}^{(j)}(w)\|}{j!}
 \le C M e^{-10^{-6}n}.}
$$

At $w=0$ the derivatives mean the one-sided limits. Dominated convergence on each detour for fixed $k$ is legitimate because $\nu-j>0$. At zero the two contours return to the same straight slit against $u^{-j-1}$, with an inner arc of order $O(\epsilon^{\nu-j})$ for fixed size. Denote the common coefficients by $b_{o,j}$. As $74(k+1)+1\le149k$, integrating the next normalized derivative along the radius gives
$$
 \max_{j\le74(k+1)}
 R^j\big\|\mathcal B_{o,\pm}^{(j)}(w)/j!-b_{o,j}\big\|
 \le C M |w|/R.
$$
Here $(j+1)e^{-10^{-6}n}$ is uniformly bounded. Taylor's integral remainder along a radius through order $\kappa-1$ is at most $C M(|w|/R)^\kappa$. For the larger original range $|w|\le R/8$ use the undifferentiated remainder $w^\kappa/(u^\kappa(u-w))$. The contour separation now costs at most two, the ray and straight segment at most $2/(\nu-\kappa)$ after scaling, and the connector at most a constant times $4^{\kappa-\nu}$. This recovers all of J8 without changing the extraction radius $R$.

### Exact removal of the slit jump

Here is a second proof, giving a holomorphic representative on the whole extraction disk. This distinguishes the fixed holomorphic chart from the original row and locates the first obstructed order exactly. Beyond the assumed matrix bounds, it uses only the two numerical majorants in J5 and the curve hypotheses. The new rational inequalities are checked in [uniform.py](uniform.py).

Use $P(w)=-\log(-w)/(2\pi i)$ and the left logarithm $L$ of §1. Set
$$
 \begin{aligned}
 \Phi(w)&=-2\pi i(w_o-w_i)w^{H_0}(1+w)^{-C_0-H_0},\\
 \mathscr U(w)&=\Phi(w)J_3(1+w),\qquad
 \mathscr V(w)=\Phi(w)W(1+w)R_4(1+w),\\
 \mathscr A(w)&=\mathcal B_o(w)-P(w)\mathscr U(w)
                                  -\tfrac12P(w)^2\mathscr V(w).
 \end{aligned}
$$
Here $J_3(1+w)$ denotes the corrected row at $z=1+w$. On the positive ray $P_+-P_-=1$ and $(P_++P_-)/2=-L$. Thus the jump of the terms subtracted is exactly $\mathscr U-L\mathscr V=\Phi R_3$. On the negative ray $P$ has no jump. The last two rows used in $\mathscr U,\mathscr V$ are holomorphic by §2. The apparent singularity of $\mathscr A$ at zero is bounded at each fixed size, hence removable. These three functions are holomorphic throughout $|w|<R$ with continuous boundary values. Moreover $\mathscr U,\mathscr V$ vanish to orders at least $H_0,H_0+Q$, respectively.

**Uniform bounds on the whole circle.** Write $a=490/7424$, $b_0=1118/7424$, $q_0=405/7424$ and $R'=1.1R$. Let $G_4$ denote the rephased fourth primitive with $\Re G_4=\Re g_4$ on either face. Its derivative is $y_4+b_0/z+q_0/(z-1)$, regular at $1$. No other branch point lies in $|w|\le R'<10^{-5}$ by the curve brackets. In the following derivative estimates the argument is $1+w$.

1. On $|w|\le R$ the unique ordinary third root satisfies $|y_3|<450$. Indeed the J5 sum of other moduli is below $.2128$ also on $|y|=450$, whereas the linear term is larger than $.4752\cdot.45=.21384$. On $|w|\le R'$ the same argument gives $|y_3|<1000$ since $.2128(1.1)^7<.4752$ and the largest polynomial degree in $w$ is seven.
2. For $w=u^2$ write $y_{1,2}=a/w+v_\pm/u$. Both $|v_\pm|<4$ on the larger disk. In the J5 expansion the positive powers $u^i v^m$ have $i\le10,m\le4$ by the coefficient degrees $7,6,5,4,2$ in descending powers of $y$. As $|u|\le1.05r_0$, the total error on $|v|=4$ is bounded by
$$
 13.947\,r_0(1.05)^{10}
       \left(\frac4{2.704+180r_0}\right)^4
  < .121 < .138 < .01591(16-2.704^2).
$$
The last expression bounds the modulus of the leading quadratic from below. Rouché gives the pair inside, identified by continuation from zero.
3. The identity $G_4'=-y_3-(v_++v_-)/u-2a_3/(1+w)$ follows by summing the four phase derivatives. On the original disk the two J5 centers are opposite, so $|v_++v_-|\le360|u|$ and $|G_4'|<813$. On $R\le|w|\le R'$ use $|v_++v_-|\le8$, giving $|G_4'|<5710$.

To compare the two gaps, let $\mathfrak R,\mathfrak S$ denote the real row and column phases of compact.md. Put $d_R=R'-R$. Both gaps are strictly negative at their outer points $1+R'$ and $1-R'$. On $R\le t\le R'$, the derivatives of $\mathfrak R(1+t)$ and $\mathfrak S(1-t)$ are $y_1-y_3$ and $y_4-y_3$ at the respective points. Consequently
$$
 \begin{aligned}
 -\mathfrak R(1+R)&> d_R(a/R'-4/r_0-1000)>.005,\\
 -\mathfrak S(1-R)&> d_R(q_0/R'-5710-1000-b_0/(1-R'))>.003 .
 \end{aligned}
$$
Define on the original circle
$$
 S(w)=\Re(G_3-G_4)(1+w)+b_0\log|1+w|+q_0\log R .
$$
Thus $J(R)\le -c_0+\tau_0-.005$ and $S(-R)<-.003$. Along chords of the original disk,
$$
 \begin{aligned}
 J(w)-J(R)&\le 2R(450+a_3/(1-R)) < .0027,\\
 J(w)+S(w)-J(R)-S(-R)&\le
    2R(450+813+(a_3+b_0)/(1-R)) < .0074 .
 \end{aligned}
$$
For the second line $G_3(1+w)$ cancels. The two differences left are $G_3(1+R)-G_3(1-R)$ and $G_4(1-R)-G_4(1+w)$, up to taking real parts and the indicated logs. Thus both $J$ and $J+S$ are at most $-c_0+\tau_0-.0006$ around the entire circle. In evaluating $J$ here use its formula with $\log|w|=\log R$, without needing to continue any slit jump through the negative ray.

The compact estimates bound $\Phi R_3$ by $C e^{nJ}$ and $\Phi W R_4$ by $C e^{n(J+S)}$ on either face. The extra factors from the finite offset set are bounded on this fixed circle. Since $L,P$ are also bounded there, it follows that
$$
 \|\mathscr A\|\le C M_0,\qquad
 \|\mathscr U\|+\|\mathscr V\|\le C M_0 e^{-.0006n}.
$$
This argument uses $R'$ only for ordinary real gaps and the curve. There is no demand that the matrix chart at the tip contain the larger circle.

**One disk, including the order at the join.** With $x=|w|/R$, the maximum principle keeps the first bound everywhere. Dividing by the known powers of $w$ gives extra factors $x^{H_0},x^{H_0+Q}$ in the two respective small terms. Hence $\mathscr A$ supplies the common Taylor coefficients, and the geometric tail together with $x^{H_0}(1+|\log x|)^2\le Cx^\kappa$ proves J8 for $x\le1/8$.

For $0<x\le1/8$ take the continuation of the chosen logarithm on the disk of radius $|w|/2$ about $w$, including either determination at a cut. There $|P|\le C(1+|\log x|)$. By Cauchy's estimate for that disk the error after $j$ derivatives and multiplication by $R^j/j!$ is at most
$$
 C M_0 e^{-.0006n}(2/x)^j(3x/2)^{H_0}(1+|\log x|)^2 .
$$
This is bounded by $C M_0 e^{-.0006n}$ for $j\le149k$. Indeed $x^2(1+|\log x|)^2$ is bounded, and $64[16^{149}(3/16)^{490}]^k<1$ for $k\ge1$. The error vanishes at zero for every fixed size and every $j<H_0$.

For the analytic part use the circle of radius $R$ in Cauchy's formula, giving $C M_0(1-x)^{-j-1}$. Thus the stronger derivative estimate proved above on $R/16384$ holds even on **$R/4096$**, since the same exponential cost $e^{150k/4095}$ applies. For $j\le\kappa$ and $x\le1/(8\kappa)$ the last power of $(1-x)^{-1}$ is bounded by an absolute constant as well. Both approaches use a size-independent extraction circle and do not require an analytic continuation of the uncorrected row across both faces.

### All orders strictly below the first jump order

The same proof reaches the **last possible order** on a slightly smaller fixed disk. For $k\ge\max(6,k_0)$ and $0<|w|\le R/16384$ put $y=w/R$, $x=|y|$ and $D_j(w)=R^j\mathcal B_{o,\pm}^{(j)}(w)/j!$. On either closed side one has
$$
 \begin{aligned}
 \max_{0\le j<H_0}\|D_j(w)\|&\le C M e^{-10^{-6}n},\\
 \max_{0\le j<H_0}\|D_j(w)-D_j(0)\|&\le C M x(1+|\log x|),\\
 \max_{0\le j<H_0-1}\|D_j(w)-D_j(0)\|&\le C M x .
 \end{aligned}
$$
The common values are $D_j(0)=[y^j]\mathscr A(Ry)$. Here is the proof, including uniformity as $j$ approaches $H_0$.

The power series of $\mathscr U(Ry),\mathscr V(Ry)$ have coefficients bounded by $C M_0 e^{-.0006n}$ and start in degrees at least $H_0,H_0+Q$ respectively. Let $\ell=\log(-Ry)$ with the chosen face determination. For integers $m\ge j$, differentiating $y^m e^{\lambda\ell}$ in $y$ and then in $\lambda$ at zero gives
$$
 \frac{\partial_y^j(y^m\ell^d)}{j!}
  =\binom mj y^{m-j}
  \begin{cases}
     \ell+u_{mj},&d=1,\\
     (\ell+u_{mj})^2-v_{mj},&d=2 ,
  \end{cases}
 \quad
 u_{mj}=\sum_{a=m-j+1}^{m}a^{-1},\quad
 v_{mj}=\sum_{a=m-j+1}^{m}a^{-2}.
$$
Indeed the coefficient before differentiating in $\lambda$ is $\binom{m+\lambda}{j}y^{m-j}e^{\lambda\ell}$. The sums are zero for $j=0$, otherwise $u_{mj}\le1+\log(j+1)$ and $v_{mj}\le2$. Termwise differentiation is legitimate on each compact subdisk of $0<|y|<1$ carrying that logarithm. The formula gives the boundary values on the ray as well.

For $j<H_0$ the degree differences $m-j$ begin at least at $1$ for the first series and at $2$ for the second. For $s=1,2$ the positive binomial tail satisfies
$$
 \sum_{m\ge j+s}\binom mj x^{m-j}
 \le \binom{j+s}{s} x^s (1-x)^{-j-s-1}.
$$
Apply Taylor’s theorem through degree $s-1$ to $(1-x)^{-j-1}$ at zero, bounding its $s$th derivative by the value at $x$. Thus the sum of the differentiated logarithmic terms, in the $D_j$ units, is bounded by
$$
 C M_0 e^{-.0006n}(1-x)^{-j-3}
       \left((j+1)xL_j+(j+2)^2 x^2 L_j^2\right),
 \qquad L_j=1+\log(j+1)+|\log x|.
$$
The analytic part costs at most $C M_0(1-x)^{-j-1}$. Since $H_0\le490(k+1)$,
$$
 \frac{j+3}{16383n}\le
 \frac{490\cdot7+2}{6\cdot7424\cdot16383}
 =\frac{143}{30406848}<5\cdot10^{-6}.
$$
Consequently $(1-x)^{-j-3}\le e^{5\cdot10^{-6}n}$. The available phase margin exceeds $6\cdot10^{-6}$. The additional exponential $e^{-.0006n}$ absorbs the polynomial and logarithmic factors in $j$. The factor $x(1+|\log x|)$ is bounded, and $x^2(1+|\log x|)^2\le Cx$. This proves the first estimate and bounds the difference from the analytic part by $C M x(1+|\log x|)$. Integrating the next derivative of that analytic part gives $C M x$ because its factor $(j+1)e^{-10^{-6}n}$ is bounded. Integrating the full next derivative when $j<H_0-1$ gives the last estimate. These arguments extend the derivatives to zero separately for each size, with the asserted uniform modulus.

In particular, the full polynomial of degree $H_0-1$ has remainder bounded by $C M x^{H_0}(1+|\log x|)$ on that fixed disk. This follows directly from the Taylor tail of $\mathscr A$ and the orders $H_0,H_0+Q$ of $\mathscr U,\mathscr V$. It proves the common coefficients at every admissible order and recovers the smaller requested range with room to spare.

### A sharp distinction at the endpoint

A single holomorphic continuation of the uncorrected $\mathcal B_o$ through both faces would be false. For fixed size, $R_3(1)$ is nonzero. Indeed the operation replacing column two by its difference from column one divided by $d$ in [local.md §4](local.md#4-coefficients-for-the-ratios) gives a limiting matrix of determinant one with finite entries, and it leaves inverse row three unchanged. The two weights differ by $-\alpha(1-\beta)/4\ne0$. Consequently
$$
 \lim_{x\downarrow0}x^{-H_0}\big(\mathcal B_{o,+}(x)-\mathcal B_{o,-}(x)\big)
 =-2\pi i(w_o-w_i)R_3(1)\ne0.
$$
The logarithmic decomposition supplies common coefficients through $H_0-1$ at fixed size. Since $\mathscr U(w)/w^{H_0}$ has a nonzero value at zero, a nonzero $w^{H_0}\log(-w)$ term is present. The faces cannot have a common Taylor polynomial with remainder $o(x^{H_0})$. The assertion actually needed is safely below $H_0\ge490k$. The corrected chart, $J_3$ and $R_4$ are holomorphic. The original row has common **finite** coefficients to the required orders.

**The two individual inverse rows have different thresholds.** For a common spatial disk take $|w|\le r_*/4$ with the radius of §2. Define
$$
 A_3^{\circ}=e^{nG_3}J_3,\qquad T_3^{\circ}=e^{nG_3}W R_4,\qquad A_4^{\circ}=e^{nG_4}R_4,
 \qquad \mathscr R_3=e^{nG_3}R_3=A_3^{\circ}-LT_3^{\circ} .
$$
On $|w|\le r_*$ the first three expressions are holomorphic and bounded by $C,C e^{-n},C$ respectively. The estimate for $T_3^{\circ}$ follows directly from the radius inequality in §2 without the logarithm. For $A_4^{\circ}$ use the compact bound on a circle and the maximum principle. With $x_*=|w|/r_*$, set $\mathcal D_j=(r_*/2)^j\partial_w^j/j!$. Then
$$
 \sup_{j\ge0}\|\mathcal D_j A_4^{\circ}(w)\|
 +\max_{0\le j<Q}\|\mathcal D_j \mathscr R_3(w)\|\le C .
$$
Indeed both analytic terms cost at most $C2^{-j}(1-x_*)^{-j-1}\le (4C/3)(2/3)^j$ by Cauchy's formula. The power series of $T_3^{\circ}$ in $w/r_*$ starts in degree $Q$. The preceding one-log estimate with $s=1$ bounds $\mathcal D_j(LT_3^{\circ})$ by
$$
 C e^{-n}(2/3)^j(j+1)x_*
       (1+\log(j+1)+|\log x_*|)\qquad (j<Q).
$$
The constant includes $|\log r_*|$. This tends to zero at the tip with a uniform $C x_*(1+|\log x_*|)$ modulus. Integrating the analytic derivative gives $C x_*$ there since $(j+1)(2/3)^j$ is bounded. Thus the normalized third inverse row itself has common coefficients at all needed orders. This auxiliary check does not replace $R$ by $r_*/2$ in any of the four block costs.

At fixed size the column operation at one also leaves inverse row four unchanged, so $R_4(1)\ne0$. It follows that $T_3^{\circ}/w^Q$ is nonzero at zero. Hence $\mathscr R_3$ has a genuine $w^Q\log w$ term. Even on the positive ray, where both its values agree, it cannot have a polynomial approximation with error $o(w^Q)$ through degree $Q$. The same holds after undoing its analytic phase. The first obstructed order is $Q$ for this inverse row and $H_0$ for $\mathcal B_o$. Since $Q\ge405k$ and $H_0\ge490k$, both exceed $149k$. The corrected chart and the fourth inverse row have no such obstruction.

**Quantifier check.** This gives a concrete failure of an overly strong quantifier. Take any sufficiently large earlier scale $s$, its empty prefix, terminal scale $k=7s$, $\alpha=i$ and $\beta=0$. Requiring **all terminal orders at every earlier scale** would demand common coefficients through $74k-1=518s-1\ge490s=H_0$ at the earlier solution. The positive-ray jump of $\mathcal B_o$ rules that out. What holds is one fixed spatial disk for all scales, a fixed terminal parameter pair through the entire telescope, and all orders needed at each scale **indexed by that scale**. Each ratio uses only (13). The four large blocks use the terminal empty prefix.

## 4. Use in the four blocks

At the empty prefix the coefficients $b_{0,j}$ are $B_jD_l^{-1}$
in [J8](jets.md#estimates-up-to-and-along-either-face). Only
$0\le j<74k$ and the remainder through this range enter J4.
The gain $e^{-10^{-6}n}$ absorbs $i/R$ in the sum of $i\le74k$
terms for the appended rows. Apply the ordinary kernel estimate
on the same arc and parameter disk. The two blocks of endpoint columns
are obtained by Cauchy extraction on $|w|=R$
from the kernel and the polynomial in J4, respectively.
[Section 5 of jets.md](jets.md#5-costs-in-a-bordered-determinant)
gives the four products and the determinant bound. The smaller
disk used for the derivatives does not enter the endpoint cost.
The determinant bound on this very arc remains a separate input.
