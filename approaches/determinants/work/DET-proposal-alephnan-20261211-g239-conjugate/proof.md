# The second conjugate of the G239 determinant

## 1. Rate check

Let $G=L(2,\chi_{-4})$, with the primitive odd character modulo four. All logarithms are natural. Litsey's G239 sizes are $4\mid N$. The prime reduction uses $N=4p$, where the matrix has $n=58N=232p$ rows and degree bound $m=dN=211p$, $d=211/4$. Write
$$
 \Delta_N(X)=\det(A_N^0+XL_N),\quad
 Q_N=m!\,\mathcal D_N\Delta_N\in\mathbb Z[X],\quad
 C_N=\gcd_j|[X^j]Q_N|,\quad P_N=\pm Q_N/C_N .
$$
Choose the sign giving positive leading coefficient. In the paper $\mathcal D_N$ clears the values at integers. Integer-valued polynomials of degree at most $m$ have integral coefficients after multiplication by $m!$, as follows by finite differences in the binomial basis. Its logarithmic cost is $O(N\log N)$. The formal development estimates coefficient valuations directly. Both arguments supply the upper budget used below. [Pinned preprint, construction, denominators and formal verification](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex)

**Source statement checked, used as hypotheses.** Theorem 3.2 gives $\limsup N^{-2}\log\mathcal D_N\le\Lambda<6461.151039$. Theorem 8.2 gives $|\Delta_N(z)|\le e^{-(D-\delta)N^2}$ for $|z-G|\le e^{-(\rho+\delta)N}$, every $\delta>0$ and all sufficiently large admissible $N$, including complex $z$. Here $D=6519.75127$, $\rho=265.483$. Thus $\limsup N^{-2}\log|Q_N(G)|\le-\eta$, where $\eta=58.600231$. These are one-sided bounds. $N^2=16p^2$. [Paper, Table 1 and the decay theorem](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex) · [Formal declaration g239_decay and final constants](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Root/G239/Decay.lean)

For a fixed primitive quadratic minimal polynomial $A$ of $G$ with leading coefficient $a>0$ and other root $\alpha$, the exact test on the primes of §2 is
$$
 1\le|\operatorname{Res}(A,P_N)|
 =a^m |Q_N(G)Q_N(\alpha)|/C_N^2. \tag{1}
$$
The leading-coefficient cost is exactly $m\log a=(211/4)N\log a=O_A(N)$. A strict $\liminf N^{-2}(\log|Q_N(\alpha)|-2\log C_N)<\eta$ for each hypothetical $A$ would suffice. The subsequence can depend on $A$. In fact (1) forces $\log|Q_N(\alpha)|\ge-\log|Q_N(G)|+2\log C_N-m\log a$ at each good prime under that hypothesis. An upper bound in the opposite direction must come from separate estimates on the actual pencil. [DET-0001, resultant product](../../README.md)

*Direct estimate.* Cauchy's coefficient bound on the source disk, followed by summation of the Taylor series through degree $m$, gives for each fixed $x\ne G$ the upper exponent $d\rho-\eta=13945.628019$ for $Q_N(x)$. Indeed the sum of the powers of $|x-G|e^{(\rho+\delta)N}$ costs at most $d(\rho+\delta)N^2+O_x(N+\log N)$. Let $\delta$ decrease to zero. On a real interval alone the same exponent follows by expanding in Chebyshev polynomials, whose coefficients are bounded by twice the supremum by cosine orthogonality. A more competitive comparison takes the archived all-design weighted coefficient estimate (1) as a separate unreviewed input. At the G239 parameters its raw upper exponent is $W\simeq893.081526155$, giving a published-normalization upper budget of about $7354.232565$ before content. Neither upper estimate locates a pointwise growth rate. [All-design bound (1) at the audited base](https://github.com/alephnan/CatalanTranscendence/blob/911a02b79f7af729b75ed60541571262508b1b17/approaches/determinants/work/DET-proposal-alephnan-20261125-prime-parameters/envelope.md)

*Coefficient obstruction.* Sections 2–3 instead bound the actual primitive polynomial from below. If $M(P)=|\operatorname{lc}P|\prod_{P(\beta)=0}\max(1,|\beta|)$ counts multiplicity, then
$$
 \liminf_{p\to\infty}\frac{\log M(P_{4p})}{(4p)^2}\ \ge\
 L_*=\frac{S(S/\rho-1/8)}{2d}>1325.46063,\qquad
 S=D+\frac{3961\log 2-6027}{8}. \tag{2}
$$
Jensen on the unit circle gives $M(P)\le\|P\|_1\le(m+1)H(P)$ for the largest absolute coefficient $H(P)$. A length estimate meeting the sufficient budget $\log(\|Q_N\|_1/C_N^2)\le(\eta-\epsilon)N^2$ therefore needs $\log C_N/N^2\ge L_*-\eta+\epsilon-o(1)$ on those primes, where $L_*-\eta>1266.86040$. A single signed evaluation can be much smaller than the length.

The three finite samples below use the exact factors in (4), evaluated with logarithms for display. The middle column gives a lower bound for the rational leading coefficient, rounded to four decimals. The last column illustrates the full leading-coefficient cost in (1) for $a=2$. No full determinant of dimension $232p$ is expanded.

| $p$, $N=4p$ | $N^{-2}\log$ of the bound in (4) | $N^{-2}m\log 2$ |
| --- | ---: | ---: |
| 317, 1268 | −410.4402 | 0.028836 |
| 331, 1324 | −410.1795 | 0.027616 |
| 1429, 5716 | −410.1498 | 0.006397 |

## 2. Fixed algebraic inputs

**Lemma, conditional on the source pencil identity.** For every fixed algebraic $x$, all sufficiently large rational primes $p$ and every place above $p$, one has $v(\Delta_{4p}(x))=-2n$ when $v(p)=1$. This holds simultaneously on any fixed finite set of inputs.

Put $T_p(Y)=p^{2n}\Delta_{4p}(Y/p^2)\in\mathbb Z_{(p)}[Y]$. For $p>315$ Proposition 4.1 reduces $T_p$ to a nonzero scalar times
$$
 \bar F_0(eY)\,[\bar F_+(eY)\bar F_-(eY)]^{(p-1)/2},
 \qquad e=(-1)^{(p-1)/2}. \tag{3}
$$
Here $F_\sigma=\det(B_\sigma+YB'_\sigma)$ uses the 232 rows formed from consecutive pairs of the 233-row base matrices with sign $\sigma=0,+1,-1$. Their constants at 1429 are respectively $399,742,491$. They are therefore nonzero rationals. Exclude the finite support of their numerators and denominators and primes dividing a denominator of $x$ (the leading coefficient of its primitive minimal polynomial suffices). Then $p^2x$ reduces to zero at every place above $p$, even with ramification. Equation (3) at zero is a unit. Multiplication by $p^{-2n}$ gives the valuation. The finite exceptional set can depend on $x$. For instance, $x=\sqrt2/317^2$ gives the nonzero residue $\sqrt2$ at 317, where 2 is a nonsquare. At 331 and 1429 its scaled input reduces to zero. Neither a splitting condition on $p$ nor a residual-root search for $x$ enters this argument. [Source pencil identity det_pencilRes](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/GNV/GTheoremK.lean) · [Three literal coefficient lists](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/GNV/Witness/Stored.lean) · [Bindings to the rational seeds](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/GNV/Witness/HLFinal.lean)

Two additional facts establish the degree and root multiplicity used in (2). At 1429 the degree-211 coefficients are $1310,669,877$, and the degree-633 product has gcd 1 with its derivative. Hence the rational product is squarefree and all three degrees persist outside a finite set. There the leading coefficient in (3) is a unit, so $\deg\Delta_{4p}=211p$. Dividing $T_p$ by its leading unit gives a monic locally integral polynomial. Its roots are locally integral, and a characteristic-zero root of multiplicity $w$ reduces to a root with multiplicity at least $w$. Squarefreeness of the seed product outside finitely many primes therefore gives $w\le(p-1)/2$. Embedding the splitting field into $\overline{\mathbb Q}_p$ transports this bound to complex roots. The replay reconstructs both ends of all three seeds at three primes and checks the gcd on all 634 product coefficients at 1429. The independent monomial minor in §3 recovers the first leading entry in each row. [Finite field calculation](base_residues.py) · [Replay](replay.py)

| Prime | Constants in order $0,+,-$ | Leading coefficients in order $0,+,-$ |
| ---: | --- | --- |
| 317 | 72, 209, 267 | 10, 50, 103 |
| 331 | 98, 135, 319 | 60, 134, 262 |
| 1429 | 399, 742, 491 | 1310, 669, 877 |

## 3. Primitive coefficient height

The proof adapts the top-coefficient calculation of PR #17 and the discriminant argument of PR #94. Those packages treated the 58-row integer design at prime size. Here a unit of size is one fourth of the 232-row design and the relative multiplicity bound is $1/8$. We give the estimates used here explicitly. [Mixed minor, §1](https://github.com/alephnan/CatalanTranscendence/blob/911a02b79f7af729b75ed60541571262508b1b17/approaches/determinants/work/DET-proposal-alephnan-20261123-conjugate-minors/proof.md) · [Earlier primitive bound, §§1–3](https://github.com/alephnan/CatalanTranscendence/blob/911a02b79f7af729b75ed60541571262508b1b17/approaches/determinants/work/DET-proposal-alephnan-20261128-prime-transfer/proof.md)

In the following finite formulas $n,b,q,g,h=(232,35,12,21,15)p$, $m=n-g$, $\ell=n+b+q$, $s=2g+h+q$ and $\mathcal L_j=\operatorname{lcm}(1,\ldots,j)$. The row definitions use Chebyshev $T_j$ and the signed companion $U_{j-1}$ with common weight $(1-t)^ht^{\ell+g-1}$. Subtract the row at $g+j$ from the row at $g-j$ for $1\le j\le g$. The equal first terms cancel and the companions give $3U_{j-1}$ up to sign. At degree $m$ all the remaining $m$ rows supply their slopes. Passing from Chebyshev to monomial rows has diagonal products $2^{\binom{m-1}2}$ and $2^{\binom g2}$. Each slope also has the scalar $4$. The resulting upper entry in row $i$, column $k$ (numbered from zero) is, up to sign,
$$
 [z^{s+i-k}]\,(1-z)^{h+q}(1-z^2)^{-1/2}.
$$
Indeed the upper monomial power before the weight $(1-t)^h$ is $\ell+g-m+i$. Subtracting $b+k$ in the central coefficient kernel and reversing the $h$ filter adds $h$, producing $s+i-k$. The lower row $i$ consists of integral finite differences of $(H_A-H_B)/(A-B)$ with $A=\ell+i+u$, $B=b+k+v$, $0\le u\le h$, $0\le v\le q$, where $H_j=\sum_{h'=1}^j1/h'$. Here $A>B$. [Pinned raw moments, filters and polynomial](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanMeasure/Parametric/Polynomial.lean)

A nonzero upper entry of offset $v$ has denominator dividing $2^v$ by the central binomial expansion. The $m$ distinct chosen columns have sum at least $\binom m2$, hence the sum of their offsets is at most $ms$. Lower row $i$ is cleared by $\mathcal L_{\ell+i+h}\mathcal L_{\ell+i+h-b}$, accounting separately for the harmonic sum and $A-B$. The determinant remaining after the scalar factors is nonzero by §2. Therefore
$$
 |\operatorname{lc}\Delta_N|\ \ge\
 \frac{3^g\,2^{\,2m+\binom{m-1}2+\binom g2-ms}}
 {\prod_{i=0}^{g-1}\mathcal L_{\ell+i+h}\mathcal L_{\ell+i+h-b}}. \tag{4}
$$
Using the prime number theorem in the standard form $\log\mathcal L_j=j+o(j)$ uniformly over the displayed range, the dyadic exponent divided by $N^2$ tends to $3961/8$. The two row costs total $(6027/8+o(1))N^2$. Thus $\liminf N^{-2}\log|\operatorname{lc}\Delta_N|\ge S-D$.

Let $\delta>0$, $r=e^{-(\rho+\delta)N}$ and $t_\beta=\min(\rho+\delta,\max(0,-N^{-1}\log|\beta-G|))$ for each root, including the capped value at $\beta=G$. Count multiplicities and set $V=\sum_\beta t_\beta$. The circular mean of $\log|z-\beta|$ on $|z-G|=r$ is $\log\max(r,|\beta-G|)$ by Jensen, also on the boundary by integration. This is at least $-Nt_\beta$. Applying the upper disk estimate to $\Delta_N$ and (4) to its leading coefficient gives $V/N\ge S-\delta-o(1)$. A real-interval version loses at most $m\log2=o(N^2)$. Indeed choose $|w|\ge1$ with $(w+w^{-1})/2=(\beta-G)/r$. The cosine average is $\log(r|w|/2)$ by factoring on the unit circle, and $|w|\ge\max(1,|\beta-G|/r)$.

For clarity, factor $P_N=\prod_i A_i^{e_i}$ into distinct primitive irreducibles with positive leading coefficients $a_i$. Give each distinct root of $A_i$ weight $w_\beta=e_i$. The integer
$$
 \left|\prod_i\operatorname{disc}(A_i)^{e_i^2}
     \prod_{i<j}\operatorname{Res}(A_i,A_j)^{2e_i e_j}\right|\ \ge 1
$$
is nonzero (a linear discriminant is 1). Its logarithm equals $\sum_i 2e_i(m-e_i)\log a_i$ plus the sum of $w_\beta w_\gamma\log|\beta-\gamma|$ over ordered distinct pairs. Each distance is at most
$2\max(1,|\beta|)\max(1,|\gamma|)e^{-N\min(t_\beta,t_\gamma)}$
by the triangle inequality. Write $K(v)=\sum_{t_\beta\ge v}w_\beta$ over distinct roots and $w_*=\max w_\beta$. Integrating over $0\le v\le\rho+\delta$ gives
$$
 2m\log M(P_N)\ge N\!\left(\int K(v)^2\,dv-w_*V\right)-O(m^2)
 \ge N\!\left(\frac{V^2}{\rho+\delta}-w_*V\right)-O(m^2).
$$
Here the omitted equal-root contribution is at most $w_*V$, and the last step is Cauchy–Schwarz. Now $w_*/N\le1/8$, $m/N=d$, and $v(v/(\rho+\delta)-1/8)$ is increasing near and above $S-\delta$ for small $\delta$. Take the lower limit and then $\delta\downarrow0$. This proves (2). The replay checks the decimal cutoffs using rational bounds for $\log 2$ from the $\operatorname{atanh}(1/3)$ series.

The remaining pointwise question is whether a strictly smaller signed budget holds for $Q_N(\alpha)/C_N^2$ along infinitely many primes for each hypothetical quadratic minimal polynomial. The following result tests exactly how much the full modular polynomial and the disk estimate can contribute to that question. [Quadratic comparison with prescribed reduction](quadratic-control.md)
