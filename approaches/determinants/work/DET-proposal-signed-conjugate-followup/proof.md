# A lower bound after adding the top two Taylor orders

Let $G=\beta(2)=L(2,\chi_{-4})$, where $\chi_{-4}$ is the odd character of conductor four. Suppose $G$ has exact degree two over $\mathbb Q$, primitive minimal polynomial $M$ with positive leading coefficient $a$, rational trace $r$, and conjugate $\alpha=r-G$. Write $\sigma$ for conjugation. Take Litsey v7's design $(n,b,q,g,h)=(58,9,3,5,3)N$, $d=n-g$, $L=n+b+q$, $C=L+g$, $H=C+h$. At $N=p$ prime use exactly
$$
 \Delta_p(X)=\det(A_p^0+XL_p),\quad \lambda_p=d!D_p,\quad
 Q_p=\lambda_p\Delta_p,\quad C_p=\gcd_j |[X^j]Q_p|,\quad P_p=\pm Q_p/C_p .
$$
Here $D_p$ is the denominator **constructed** in the proof of Proposition 3.4, and $P_p$ has positive leading coefficient. The letter $C$ inside the design is distinct from the content $C_p$. By the top-coefficient result in #17, $m=\deg Q_p=d=53p$ at every sufficiently large prime. The few possible exceptional indices do not enter limits below. [Litsey v7, §§2–3](https://hexagonmath.org/pdf/2610.00187v7) · [#17, §§1–3](../DET-proposal-alephnan-20261123-conjugate-minors/proof.md)

For a fixed center $t\in\mathbb Q$, or for $t=G$, let $T_p(t;r)$ be the contribution of orders $m-1,m$ at the actual conjugate.
$$
 T_p(t;r)=\sum_{j=m-1}^m [Y^j]Q_p(t+Y)\,(\alpha-t)^j .
$$

**Theorem (conditional on exact degree two).** At each such center and for the same fixed hypothetical trace, the signed sum satisfies
$$
 \liminf_{p\ {\rm prime}}\frac{\log |T_p(t;r)|}{p^2}
 \ \ge\ \kappa
 =\frac{29061}{7}-1560-597\log2
 =2177.76256177\ldots .                                      \tag{1}
$$
Before inserting the size of $D_p$, the bound is
$\log(|T_p(t;r)|/\lambda_p)\ge-(1560+597\log2+o(1))p^2$.
This second form is intrinsic to the rational determinant. Both terms at $t=G$ are nonzero for large $p$.

Put $\eta=54.68745$. If for a fixed $\epsilon>0$ the signed block itself obeys
$\lvert T_p(G;r)\rvert/C_p^2\le e^{(\eta-\epsilon)p^2}$ on an infinite prime subsequence, then on that same subsequence
$$
 \liminf\frac{\log C_p}{p^2}
 \ \ge\ \frac{\kappa-\eta+\epsilon}{2}
 =1061.53755588\ldots+\epsilon/2 .                           \tag{2}
$$
This is a necessary condition for paying for the block separately with the published bound at $G$. Sections 1–4 prove (1). Section 5 gives the exact cancellation required of the other orders.

## 1. Ranks, signs and the projected matrix

Number rows from zero. Write $R_i(X)$ for original row $i$. Order the upper rows by $s=0,\ldots,d-1$. Use $R_g$ at zero, $(R_{g+s}+R_{g-s})/2$ for $1\le s\le g$, and $R_{g+s}$ for $g<s<d$. Below these put $R_{g-s}-R_{g+s}$, $s=1,\ldots,g$. The added half-differences preserve the determinant after the original reordering. The upper paired rows cancel the companion moment, and the lower rows cancel both the slope and the first rational moment. The lower rows carry $+3$ times the $U_{s-1}$ companion moment. These statements follow from $T_{-s}=T_s$ and $U_{-s-1}=-U_{s-1}$. [Litsey v7, (2.1)–(2.4), Lemma 2.1 and §4.1](https://hexagonmath.org/pdf/2610.00187v7)

Put $M_0=h+q$, $s_0=2g+M_0$. Use zero-based indices in the two monomial blocks below. Section 1 of #17 gives the triangular row changes and their signed multiplier. Apply the very same changes to **both** arrays in the pencil. Denote the upper rational block after those changes by $W$. Then
$$
 \Delta_N(X)=u_N\det\begin{pmatrix}XS+W\\ E\end{pmatrix},\qquad
 u_N=(-1)^{gd+\binom d2+hd}3^g2^{2d+\binom{d-1}2+\binom g2},               \tag{3}
$$
where
$$
 S_{ik}=[z^{s_0+i-k}]\,(1-z)^{M_0}(1-z^2)^{-1/2}, \qquad
 E_{ik}=\sum_{v=0}^h\sum_{w=0}^q(-1)^{v+w}\binom hv\binom qw
 \frac{H^{(1)}_{L+i+v}-H^{(1)}_{b+k+w}}{L+i+v-b-k-w}.
$$
Here $0\le k<n$, $0\le i<d$ in $S$ and $0\le i<g$ in $E$. A negative coefficient index gives zero. The superscript on $H^{(1)}_j=\sum_{l=1}^j1/l$ denotes a harmonic number. To construct upper row $i$ of $W$ explicitly, express $x^{d-1-i}$ in $T_0,\ldots,T_{d-1}$, apply those weights to the upper rational rows above and divide by $4(-1)^h$. The bottom row change is identical to the one in (1) of #17. [Signed row multipliers and monomial ordering in #17](../DET-proposal-alephnan-20261123-conjugate-minors/proof.md)

**The lower block is strictly totally positive.** For $A>B\ge0$,
$$
 \frac{H^{(1)}_A-H^{(1)}_B}{A-B}
   =\sum_{l=1}^{\infty}\frac{1}{(l+A)(l+B)} .
$$
All entries here have $A>B$, even at the ends of the two filters. Their differences give
$$
 E_{ik}=\sum_{l\ge1}
 \frac{h!}{(l+L+i)_{h+1}}\,\frac{q!}{(l+b+k)_{q+1}},                     \tag{4}
$$
where $(v)_j=v(v+1)\cdots(v+j-1)$. Each factor is a beta integral
$\int_0^1 x^{v-1}(1-x)^h\,dx$ or its $q$-analogue. For increasing $i$ and $l$, every minor of the first kernel is positive. Expanding the determinant under the integrals on the ordered simplex gives a product of two generalized Vandermonde determinants with increasing exponents at increasing points in $(0,1)$. Both are positive (the ordinary Vandermonde times a Schur polynomial with nonnegative coefficients). The same reasoning applies to the second kernel with increasing $k,l$. Cauchy–Binet for a finite cutoff in $l$ gives a sum of positive terms once there are enough $l$'s. Taking the cutoff to infinity preserves strict positivity because any one such term gives a fixed positive lower bound. In particular ${\rm rank}\,E=g$. Also $0<E_{ik}\le\sum_{l\ge1}(l+1)^{-2}<1$, by the beta factors and $L,b\ge1$.

**The slope block has minors of opposite signs even after removing its entry signs.** Its row rank is $d$ for every $N$ by #17, §2. Multiply rows and columns by the signs making the entry at $j=s_0+i-k$ equal to
$c_j=[z^j]\,(1+z)^{M_0}(1-z^2)^{-1/2}$. Then $c_j>0$ for $j\ge0$. Consecutive rows $0,1$ and columns $k,k+1$ give $c_j^2-c_{j-1}c_{j+1}$, $j=s_0-k$. At $k=s_0$ the minor is 1. At $k=2g-1$, it is strictly negative. Indeed, for $j\ge M_0$,
$$
 c_j=\int_{-1}^1 x^{j-M_0}(1+x)^{M_0}\frac{dx}{\pi\sqrt{1-x^2}}.
$$
At $j=M_0+1$ strict Cauchy–Schwarz for $1,x$ in this positive measure gives the assertion. These column pairs lie in the actual matrix for every $N$. The two witnesses rule out total nonnegativity in this basis. They do not by themselves determine a maximal minor or its sign.

**The top two coefficients.** Set $K=\binom{S}{E}$, $k_N=\det K$. At a prime where $k_N\ne0$, let $B_t$ be the first $d$ columns of $(W+tS)K^{-1}$. Multiplication on the right by $K^{-1}$ gives
$$
 \Delta_N(t+Y)=u_N k_N\det(YI_d+B_t),\qquad B_t=B_0+tI_d.                 \tag{5}
$$
In fact, the bottom rows become $[0\ I_g]$ and $S K^{-1}=[I_d\ 0]$. Selecting all $d$ slope rows gives $u_N k_N$. Replacing just upper slope row $i$ by rational-center row $i$ gives $u_N k_N(B_t)_{ii}$, including its sign. Each replacement stack has rank $n$ when this diagonal entry is nonzero and $n-1$ otherwise. The sum of the replacements gives $u_N k_N{\rm tr}\,B_t$. Replacing a lower row with a slope gives zero. The projected matrix $B_t$ has full rank $d$ for every fixed rational $t$ and all sufficiently large primes, since $\Delta_p(t)\ne0$ there. The penultimate order can vanish at just one rational center per prime, $t=-{\rm tr}\,B_0/d$. At $t=G$ it survives by irrationality. Individual diagonal signs depend on the chosen upper basis. The replay records them in the original paired Chebyshev basis above. [Eventual nonvanishing in #10, §§1–2](../DET-proposal-alephnan-20261122-prime-factors/proof.md)

Write $w_N=[X^{d-1}]\,(\Delta_N/u_N)$, so $w_N=k_N{\rm tr}\,B_0$. Substituting $y=\alpha-t$ in the two orders of (5) gives their **signed** sum
$$
 T_p(t;r)=\lambda_p u_p\,y^{m-1}\{k_p z+w_p\},\qquad
 z=\alpha+(m-1)t.                                                        \tag{6}
$$
In particular $z=r+(m-2)G$ at the natural center. Put $h_t={\rm tr}\,B_t$. Dividing the magnitude of (6) by the sum of the two term magnitudes gives the exact ratio
$
 \frac{|y+h_t|}{|y|+|h_t|}.
$
Equal signs give ratio 1. Opposite signs give $\big||y|-|h_t|\big|/(|y|+|h_t|)$. The next step bounds how accurately the rational number $-w_p/k_p$ can cancel this particular $z$.

## 2. A common denominator for just the top two orders

Define $\mathcal L_H={\rm lcm}(1,\ldots,H)$, $F_H=(H+1)!$, and
$$
 J_N=2^{d s_0+2d+4}\mathcal L_H^{\,2g}F_H^2 .
$$
We claim that $J_N k_N,J_N w_N\in\mathbb Z$ at all positive integer indices, allowing either coefficient to be zero.

1. Every $E_{ik}$ has denominator dividing $\mathcal L_H^2$. Both harmonic indices are below $H$, and their positive difference divides $\mathcal L_H$. The $g$ lower rows thus cost at most $\mathcal L_H^{2g}$ in every determinant product.
2. A nonzero slope entry of offset $j$ has denominator dividing $2^j$, by the binomial expansion of $(1-z^2)^{-1/2}$. In a term with all $d$ slopes, the sum of offsets is at most $d s_0$, since the distinct columns have sum at least $\binom d2$. With $d-1$ slopes, omitting row $i_0$, the sum is at most $(d-1)s_0+\binom d2-i_0-\binom{d-1}2\le d s_0+d$. Zero entries need no denominator.
3. Only **one** row of $W$ occurs at order $d-1$. All its denominators divide $2^{d+4}F_H^2$. To see this, first work before the monomial row change. For the first-moment rational array in (2.4), each entry has denominator dividing $F_H^2$. In the source recurrence the moments satisfy $m_0=2,m_1=0,\ m_i=i\,m_{i-2}/(i+1)$, so their denominators divide $F_H$. The minus boundary divides its preceding boundary times $i-1$, plus $m_{i-2}+m_{i-1}$, by $i$. Unwinding introduces a product of distinct integers $\le H$ in addition to a moment denominator. The plus boundary recurrence is $((i-2)v_{i-2}+2/(i-1))/(i-1)$ with integer initial values. Its outer denominators likewise form a product of distinct integers and its inhomogeneous term costs at most one further factor of $F_H$. Along a diagonal the correction is $m_{i-1}/j$, also cleared by $F_H^2$. The companion array, including its diagonal harmonic square sum, is cleared by $\mathcal L_H^2\mid F_H^2$. The coefficient $3/2$ and the paired averages cost at most a factor of 4. Finally $x^l=2^{-l}\sum_{j=0}^l\binom lj T_{|l-2j|}(x)$, as follows by setting $x=\cos\theta$, with $l\le d-1$. Dividing by $4(-1)^h$ in (3) gives the claimed bound. [OpenAI, mixed-moment recurrences preceding Proposition 2.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex) · [Rational reconstruction in #10](../DET-proposal-alephnan-20261122-prime-factors/base_matrices.py)

Every term in the one-row replacement determinants has this **same** clearing integer. Addition incurs no further cost. By the prime number theorem $\log\mathcal L_H=H+o(H)$ (prime powers of exponent at least two contribute $o(H)$). Also $\log F_H=O(N\log N)$. Consequently
$$
 \log J_N\le(848\log2+780+o(1))N^2,\quad
 \log|u_N|=(1417\log2+o(1))N^2.                                         \tag{7}
$$
For the required *upper* bound on the leading determinant, $|S_{ik}|\le2^{M_0}$ follows from its binomial convolution, and $|E_{ik}|<1$ follows from (4). Thus
$$
 |k_N|\le n!\,2^{dM_0},\qquad \log|k_p|\le(318\log2+o(1))p^2.            \tag{8}
$$
This estimate does not require an upper bound on $w_p$.

## 3. Quadratic separation after the two orders have been added

Let $A=J_p k_p\in\mathbb Z\setminus\{0\}$, $B=J_p w_p\in\mathbb Z$. For $t\in\mathbb Q$ take $b_*=a\,{\rm den}(t)>0$. For $t=G$ take $b_*=a$. Both $aG$ and $a\alpha$ are algebraic integers. Thus $Z=b_*(Az+B)$ is an algebraic integer in the quadratic field. For rational $t$, $z=\alpha+(m-1)t$ is irrational. For $t=G$, $z=r+(m-2)G$ is irrational since $m>2$. Hence $Z\ne0$ and $|Z Z^\sigma|\ge1$. If $|Z|<1$, the triangle inequality gives $|Z^\sigma|\le1+b_*|A||z-z^\sigma|$. The resulting lower bound also holds if $|Z|\ge1$.
$$
 |k_p z+w_p|\ \ge\
 \frac{1}{b_*J_p(1+b_*J_p|k_p|\,|z-z^\sigma|)} .                       \tag{9}
$$
Here $|z-z^\sigma|=|\alpha-G|$ for rational $t$, and $(m-2)|\alpha-G|$ at $t=G$. The fixed real number $|y|=|\alpha-t|$ is positive in both cases. Since $J_p|k_p|\ge1$, the logarithmic loss from $b_*,m,|y|^{m-1}$ in (6) and (9) is $O_{a,r,t}(p+\log p)$. Equations (7)–(9) yield
$$
 \log\frac{|T_p(t;r)|}{\lambda_p}
 \ \ge\ \log|u_p|-2\log J_p-\log|k_p|-O_{a,r,t}(p+\log p)
 \ \ge\ -\big(1560+597\log2+o(1)\big)p^2 .
$$
In the last line the binary cost is $2\cdot848+318-1417=597$. The argument takes the norm of the surviving **linear** expression. A quadratic or higher expression in its place would require its own nonvanishing proof.

## 4. Size of the specific clearing used by Litsey

The definition in Proposition 3.4 also gives a lower bound on $D_N$. For odd primes $\ell$ with $\sqrt H<\ell\le H$, the exponent in the constructed $D_N$ is
$e_N(\ell)=\min(\ell_N(\ell),2n-\nu_N^*(\ell))$. Use the following lower envelope for $\ell_N(\ell)/N$ away from its finitely many breakpoints, writing $\theta=\ell/N$. Endpoint or integer-rounding corrections of $O(1)$ in $\ell_N$ do not affect the limit.

| Range of $\theta$ | Lower envelope $f_*(\theta)$ | Area |
| --- | --- | ---: |
| $(0,59/2]$ | $116$ | $3422$ |
| $(59/2,44]$ | $84$ | $1218$ |
| $(44,70]$ | $148-2\theta$ | $884$ |
| $(70,78]$ | $78-\theta$ | $32$ |

For the first range §3.4 gives $2n$. For the second, the first two branches of its pole count give either $2n$ or at least $2\min(n/2,H-\ell)+L-\ell\ge84N$. For the third range, up to $2\ell=C+b+g$ the same lower bound dominates $148N-2\ell$. Above that point the two contributions $H-\ell$ and $L-\ell$ suffice. For the last range use $H-\ell$. The table is also below every corresponding branch of the author's versioned eight-piece formula. For example, at $\theta=35$ the PDF's prose gives 116 while the author's eight-piece formula gives 106. The minorant uses 84 there. The four stated areas suffice for (10). [Litsey v7, §3.4](https://hexagonmath.org/pdf/2610.00187v7#page=13) · [Author's explicit pole counts, versioned source, §3.4](https://github.com/slitsey/catalan-irrationality-measure/blob/1afb01bed3b3cc15af87dd75456210b39711f364/paper/sec3.tex)

Since $f_*\le116$, $e_N(\ell)\ge N f_*(\ell/N)-\nu_N^*(\ell)-O(1)$. The subtraction is supported in $(16N/7,53N/2]$ and $0\le\nu_N^*(\ell)\le n$, since it is a lower bound for an $n$-row matrix's corank. Applying the weighted prime number theorem (3.4) gives
$$
 \liminf_{N\to\infty}\frac{\log D_N}{N^2}\ \ge\
 5556-58\!\left(\frac{53}{2}-\frac{16}{7}\right)
 =\frac{29061}{7}.                                                       \tag{10}
$$
Discard primes below $\sqrt H$ for this lower bound. Their part of the bounded-envelope sum is $o(N^2)$, and $O(1)$ per large prime costs $O(N)$ after weighting. This uses the trivial upper bound $n$ on the existing corank subtraction. Adding $\log(d!)=o(p^2)$ and applying §3 proves (1). The rational rate enclosures use the positive series $2\,{\rm arctanh}(1/3)=\log2$. [Litsey v7, Proposition 3.4, its construction of $D_N$ and (3.4)–(3.5)](https://hexagonmath.org/pdf/2610.00187v7#page=14) · [Exact rate checks](certificate.json)

## 5. The primitive resultant and the remaining orders

For the hypothesized $M$, #10 gives $Q_p(G)Q_p(\alpha)\ne0$ eventually. Indeed, for all sufficiently large $p$, $p^2 A_p^0$ has unit determinant modulo $p$ and $L_p$ is integral at $p$. At $p\nmid a$ both roots of $M$ are integral at every place above $p$. The addition of $p^2 G L_p$ or $p^2\alpha L_p$ preserves the unit determinant after reduction. The primitive integer resultant therefore satisfies
$$
 1\le|\operatorname{Res}(M,P_p)|
 =a^m\,\frac{|Q_p(G)Q_p(\alpha)|}{C_p^2}.
$$
The contradiction sought is a strict upper bound below 1 on infinitely many primes for each fixed hypothetical $M$. The published estimate $|Q_p(G)|\le e^{-\eta p^2}$ and $m\log a=O_a(p)$ would suffice together with $|Q_p(\alpha)|/C_p^2\le e^{(\eta-\epsilon)p^2}$. Applying (1) to a separate estimate of that size for $T_p(G;r)$ proves (2). The full expression uses one original content for both evaluations, including when the conjugate is expanded at $G$. [DET-0001](../../README.md) · [Litsey v7, Theorem 5.1 and §8(d)](https://hexagonmath.org/pdf/2610.00187v7#page=52)

More precisely, suppose $\log C_p\le(\gamma+o(1))p^2$ on the candidate primes. Put $R_p=Q_p(\alpha)-T_p(G;r)$, the sum of orders $0,\ldots,m-2$. Wherever the sufficient conjugate bound holds,
$$
 \left|1+\frac{R_p}{T_p(G;r)}\right|
 \le\exp\!\left[-(\kappa-\eta-2\gamma+\epsilon-o(1))p^2\right].           \tag{11}
$$
When the exponent in parentheses is positive, this quantifies the cancellation the remaining orders must supply. It places no lower bound on the complete $Q_p(\alpha)$. The six-cell divisor in #28 is only a lower bound for part of $C_p$, so it cannot supply an upper bound on $\gamma$. A stronger estimate for $|Q_p(G)|$ could also change the sufficient conjugate budget. The first missing estimate is a signed bound for $R_p+T_p$ on the same primes, or arithmetic information about the actual $C_p$ strong enough to pay for the separated block and the remaining orders. Exact degree two and transcendence remain open. [#28, six-cell divisor and its scope](../DET-proposal-alephnan-20261124-six-cell-graded-content/cells.md)

There is an exact first test for extending this obstruction through order $m-2$. Write $s=G\alpha$ and $v_p=[X^{m-2}]\,(\Delta_p/u_p)$. After removing $\lambda_p u_p(\alpha-G)^{m-2}$, the top **three** orders at $G$ evaluate to $A_p+B_pG$, where
$$
 A_p=v_p+r w_p+k_p\!\left(r^2-\frac{m^2-5m+8}{2}s\right),\qquad
 B_p=(m-3)\left(w_p+\frac{mr}{2}k_p\right).
$$
Indeed, insert $y=r-2G$ into $k_p(y^2+mGy+\binom m2G^2)+w_p(y+(m-1)G)+v_p$ and use $G^2=rG-s$. Thus an exact zero needs both rational coordinates to vanish. Computing $v_p/k_p$, the sum of the order-two principal minors of $B_0$, gives the next coefficient to test. A three-order obstruction would still require quantitative separation after that test. Estimate (11) concerns the entire remainder.
