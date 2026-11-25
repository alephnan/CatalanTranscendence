# Unconditional homogeneous and odd lifts at larger budgets

Use all profiles of the full band, the zonotope $\mathcal Z_m$ and its exponents $S,F$ from [Theorem 3](box.md). The sharp full-band bounds of PR 75 give
$$
   S=h_d+\log2-c_d,\quad F=-h_d/2+\log2-c_d,\quad
   c_d=\pi/4-(\log2)/2,\quad h_d=h(1/2).
$$
In particular $-F=0.868342\ldots$. The following formulas for the volume continue to hold using the variational definitions of $S,F$. [PR 75, full-band extremizers](https://github.com/alephnan/CatalanTranscendence/blob/cf36d6708dfcad17d6cce22043927c9e7abc72ee/approaches/periods/work/PER-proposal-alephnan-20261125-multiindex-rates/full-band.md)

Let $\Gamma_m$ consist of all $(u,V,P)\in\Lambda_m$ with $L^2\mid P$, in the real coordinates $(u,V/L-(\pi/4)u,P/(2L^2)-G u)$. The restriction on $P$ adds index $L^2/g_m$ with $g_m=\gcd(L^2,(P_b)_b)$. Each prime power dividing $g_m$ divides all projected minors, so $g_m\le\operatorname{oddpart}(\Delta_m)=e^{O(\sqrt m)}$. The change of real coordinates has determinant $1/(2L^3)$. Thus
$$
 \det\Gamma_m=\Delta_m^{012}/(2L g_m),\qquad
 \frac{\log\det\Gamma_m}{m}\longrightarrow 5\log2+d_3-2,\qquad
 d_3=\frac{27653}{16380}.
$$
By the two-sided box calculation, $\log\operatorname{vol}(\mathcal Z_m)/m\to S+2F$. The compact, convex, origin-symmetric zonotope has nonempty interior, and the lattice has full rank. If $\lambda_1\le\lambda_2\le\lambda_3$ are its successive minima for $\Gamma_m$, Minkowski's second theorem consequently gives
$$
  \log(\lambda_1\lambda_2\lambda_3)/m\longrightarrow
  3\tau_{\rm vol}=5\log2+d_3-2-S-2F .
$$
Here $\tau_{\rm vol}=(2\log2+d_3+3c_d-2)/3=0.79\ldots$, about $1.15$ bits per unit of total degree. [Minkowski's successive minima theorem, Theorem 4.1](https://cs.nyu.edu/~mishra/PUBLICATIONS/LectureNotesLatticesBasesReduction.pdf)

For every fixed $\tau<\tau_{\rm vol}$ and all sufficiently large even $m$, all homogeneous triples with $L^2\mid P$ obtained at coefficient bound $e^{\tau m}$ lie in a common rational subspace of dimension at most two. Three independent vectors in the box would give three successive minima at most $e^{\tau m}$. Rationality refers to the original integer moment coordinates. Conversely for every fixed $\tau>\tau_{\rm vol}$ and every sufficiently large even $m$ there exists a nonzero integer triple with $L^2\mid P$ at coefficient bound $e^{\tau m}$. Indeed $\lambda_1\le e^{(\tau_{\rm vol}+o(1))m}$ and the integral rounding cost is $e^{O(\sqrt m)}$.

The latter can be chosen with $u\ne0$ and $P/L^2\ne0$. First choose the coefficient exponent between $\tau_{\rm vol}$ and $\min(\tau,-F)$. If $u=0$, the half-integer $P/(2L^2)$ tends to zero by the real weight-two bound and hence vanishes. The only possible nonzero triple left is vertical. Its first-weight size is at least $W_m/L=e^{(2\log2+d_3-2+o(1))m}$, whereas the box's first-weight error tends to zero. If $P=0$ and $u\ne0$, the weight-two error is at least $G$. These contradictions leave both coordinates nonzero.

This observation also removes the parity assumption from a sufficient two-place criterion. Write $\tau_*=(3\log2-S-F)/2=(\pi-h_d)/4$. If the homogeneous first minimum is $\le e^{(\tau_*-\epsilon)m}$ at unbounded even totals for any fixed $\epsilon>0$, then $G$ or $\eta$ is transcendental. The statement permits a negative upper exponent. Take a nonzero triple at this real coefficient cost and use the integral rounding of Theorem 3 if necessary, with a positive exponent strictly below $\tau_*$. The argument of the preceding paragraph gives a nonzero pair $p=P/L^2,2u$. Its two-place product, for real forms $X-GY,Y$ and dyadic forms $X-\eta Y,Y$, is at most $\exp((S+F+2\tau-3\log2+o(1))m)$ for such a $\tau<\tau_*$. The dyadic error bound follows from summing the integral coefficients times $U_b(A_2/B-\eta)$. Dividing by a common integer gcd $d$ decreases the product by the factor $\operatorname{oddpart}(d)^{-2}$. The primitive slopes cannot be confined to finitely many rational lines because the real error tends to zero, $u\ne0$, and $G$ is irrational. The two-place subspace theorem therefore excludes simultaneous algebraicity. This gives a criterion on the *first* successive minimum. Its product with the other two minima does not decide that criterion. The volume deduction was independently suggested by the concurrent multiindex author. [PR 75, two-place argument](https://github.com/alephnan/CatalanTranscendence/blob/c07c35fd2435512d21271c926a62ec5d5ebe7a9f/approaches/periods/work/PER-proposal-alephnan-20261125-multiindex-rates/heights.md) · [Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) · [OpenAI, September 2026 irrationality theorem for the defining series](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf)

## An odd solution at every late total

Set $\sigma=\tfrac38(4\log2+2)$. For every fixed $\tau>\sigma-F$ and all sufficiently large even $m$, the actual affine congruence (4) has integer coefficients $|z_b|\le e^{\tau m}$. Here $\sigma-F=2.65\ldots$ in natural logarithms. This gives a uniform upper bound for the cost of an odd representation and does not reach the coefficient threshold for the transcendence criterion.

Write $t=v_2(\Delta_m)$, and let $e$ be an odd integer representative of $L^{-2}P_b/U_b\bmod2^t$ from any one fixed row. By Theorem 2, $t=3m+O(\log m)$, and $v_2(e-2\eta)\ge t_0$ for some $t_0=3m-O(\log m)$ with $t_0\le t$. For the Calegari reference fractions $c_j/d_j$ in the proof of (15) in [the gap note](gaps.md), write $p_j=c_j$ and $u_j=d_j/2$. At large $j$ these are odd integers, since $v_2(c_j/d_j)=v_2(\eta)=-1$ and the fraction is primitive. Their real absolute sizes are bounded by $\exp((4\log2+2+o(1))j)$, and
$$
 v_2(p_j-2\eta u_j)=1+8j-5-2s_2(j)-2s_2(j-1).
$$
Choose $j_\pm$ by rounding $3m/8\pm K\log(m+2)$ with a sufficiently large fixed $K$. At the lower index $v_2(p_--e u_-)=\ell<t_0$ and $\ell=t-O(\log m)$ because the true dyadic error has strictly smaller valuation than $e-2\eta$. At the upper index $v_2(p_+-e u_+)\ge t_0$. Hence an even integer $k$ of size at most $2^{t-\ell}=m^{O(1)}$ solves
$$
        p_++k p_-\equiv e(u_++ku_-)\pmod{2^t}.
$$
Indeed divide the linear congruence by $2^\ell$ and invert the odd coefficient of $k$. The right side is even. The resulting $p,u$ are odd, and $\max(|p|,|u|)\le e^{(\sigma+o(1))m}$.

Multiply $p,u$ by $\operatorname{oddpart}(\Delta_m)$ to put $(u,L^2p)$ in $\Lambda_m^{02}$, preserving parity and this exponential bound. Lift the middle coordinate to its representative nearest $L(\pi/4)u$. Its real first-weight discrepancy is at most $W_m/(2L)=\exp((2\log2+d_3-2+o(1))m)$. The second-weight discrepancy is at most $e^{(\sigma+o(1))m}$. Since $2\log2+d_3-2<\sigma$ and $S>0>F$, the inner box of Theorem 3 realizes the resulting triple with real coefficients at most $e^{(\sigma-F+o(1))m}$. Its integral representation fits within the stated coefficient bound by the same rounding theorem.

## A real-only criterion from missing larger odd lifts

Let $C=3\log2$ and $\tau_{\rm mid}=2\log2+d_3-2-F=1.94\ldots$. For every fixed $\tau>\tau_{\rm mid}$, failure of the odd congruence (4) at coefficient bound $e^{\tau m}$ on an unbounded sequence of even totals would imply that the **real** $G$ is transcendental. In particular, under algebraicity of $G$ alone every sufficiently late total has an odd lift at this larger budget. The first-weight restriction imposes no additional assumption on the chosen coefficients.

To see this fix $\tau_{\rm mid}<\sigma'<\tau$. The integer lattice
$$
 \mathcal L_m=\{(u,p)\in\mathbb Z^2:(u,L^2p)\in\Lambda_m^{02}\}
$$
has index $\Delta_m/g_m$ in $\mathbb Z^2$. Indeed the map $(u,p)\mapsto(u,L^2p)$ has index $L^2$ in the ambient lattice, and imposing $L^2\mid P$ on $\Lambda_m^{02}$ adds index $L^2/g_m$. Its logarithmic index is $(C+o(1))m$. This lattice has an odd pair by the construction above, or directly from the multiplier in Theorem 2. Give it the norm with unit ball
$$
 |u|\le U=e^{(S+\sigma')m},\qquad |p-2Gu|\le E=e^{(F+\sigma')m}.
$$
If the second successive minimum $\mu_2$ is at most $1/2$, choose two independent vectors of norm at most $1/2$. Express any odd pair of $\mathcal L_m$ over their real span, and subtract nearest **even** integral multiples of the two vectors. The resulting pair is odd and has norm at most one. Lift its middle coordinate nearest $L(\pi/4)u$ as above. The bound $\sigma'>\tau_{\rm mid}$ puts the middle discrepancy inside the inner box, and integral rounding gives an affine solution within $e^{\tau m}$.

At each total where the asserted affine solution fails one therefore has $\mu_2>1/2$. The area of the projected unit ball in the original coordinates is $4 UE$, and Minkowski's second theorem gives $\mu_1\ll \Delta_m/(g_m UE)$. Some nonzero projected pair $(u',p')$ then satisfies
$$
 |u'|\le e^{(C-F-\sigma'+o(1))m},\qquad
 |p'-2Gu'|\le e^{(C-S-\sigma'+o(1))m}.
$$
The second bound tends to zero, so $u'\ne0$. Its product with the first bound also tends to zero at a fixed exponential rate, since $\tau_{\rm mid}>C-(S+F)/2$ by the cited full-band exponents. The upper bound on $|u'|$ is exponential in $m$. Thus the real approximants give a fixed improvement on exponent two if they occur at unbounded totals. Bounded primitive denominators are excluded by irrationality of $G$. Reducing the fractions only improves the product, and Roth's theorem excludes an algebraic irrational $G$. [Roth, rational approximations to algebraic numbers](https://doi.org/10.1112/S0025579300000644)


The [cross-total theorem](cross-total.md) gives positive lower densities of successful odd lifts at smaller coefficient budgets, using unconditional ordinary and dyadic inputs and, separately, algebraicity hypotheses on the targets.
