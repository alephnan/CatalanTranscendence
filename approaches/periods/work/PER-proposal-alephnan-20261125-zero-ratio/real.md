# The quotient of the ordinary Euler cutoffs

For \(w=1,2\), use the rational germ
\[
 f_w(u)=\sum_{k\ge0}\frac{(-u/(2-u))^k}{(2k+1)^w}.
\]
At the real endpoint these values are \(P=\pi/4\) and \(G=\beta(2)\). Over \(\mathbb Q_2\), the Taylor series converge at 1, and \(f_1(1)=0\) by the weight-one reflection. Thus both \(f_1\) and \(f_1f_2\) have zero dyadic endpoint. Define rational coefficients \(a_j=[u^j]f_1,\ b_j=[u^j]f_2,\ c_j=[u^j]f_1f_2\), and put \(A_n=\sum_{j=0}^n a_j,\ C_n=\sum_{j=0}^n c_j,\ r_n=C_n/A_n\). Each constant coefficient is one. The numerator truncates the product after multiplication. Using the product of two independently truncated functions would give a different quotient. [Conductor-four normalization, PR 55 at 33d24ee9c3bbf806f7750468172ec5da28035d5d](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/dyadic-weights.md)

**Proposition 1.** Each \(A_n>0\), and at the real place
\[
 r_n-G\sim -\frac{G\sqrt\pi}{4P}\,2^{-n}n^{-3/2}.                  \tag{1}
\]
For \(j\ge1\) let \(H_j=\sum_{i=1}^j(2i+1)^{-1}\). The coefficients are
\[
 a_j=-\frac{(j-1)!}{2(2j+1)!!}=-\frac{2^{j-1}}{j(2j+1)\binom{2j}{j}},\qquad
 b_j=a_j H_j,\qquad c_j=a_j(s(j)H_j+t_j),                         \tag{2}
\]
where \(s(j)=1/(2j)+1/(j+1)\), \(t_1=1\), and for \(j\ge2\)
\[
 (2j+2)t_j=(2j+1)t_{j-1}+\frac{2}{j+1}.                           \tag{3}
\]

**Proof.** The first coefficient formula follows by expanding \(-u/(2-u)\), which gives \((-1)^j2^{-j}\Delta^{j-1}[(2x+1)^{-1}]_{x=1}\). The finite difference is the defining alternating binomial sum and also equals \((-2)^{j-1}(j-1)!/(3\cdot5\cdots(2j+1))\), by induction on the order. Differentiation in the additive constant of \((2x+1)^{-1}\), followed by a change of sign, gives the second formula. In particular \(a_j<0\) and \(A_n>P\).

Let \(\mathcal D=u(2-u)d/du\). Coefficient differentiation in the original variable gives \((\mathcal D+1)f_w=f_{w-1}\) with \(f_0=(2-u)/2\). Write \(d_j=[u^j]f_1^2\). The two product equations are
\[
 (\mathcal D+2)f_1^2=(2-u)f_1,\qquad
 (\mathcal D+2)(f_1f_2)=(1-u/2)f_2+f_1^2.
\]
Using \(a_j/a_{j-1}=(j-1)/(2j+1)\) for \(j\ge2\), the first gives \(d_j/a_j=(3j+1)/(j(j+1))=2s(j)\), as can also be checked by induction including \(j=1\). In the second, substitute (2) and use \(H_j-H_{j-1}=1/(2j+1)\). The coefficient of \(H_{j-1}\) cancels because \((2j+2)s(j)-(2j+1)s(j-1)=-3/[2(j-1)]\). What remains is (3). The first coefficient gives \(t_1=1\).

In the real recurrence the homogeneous product \(\prod_{i=2}^j (2i+1)/(2i+2)\asymp j^{-1/2}\) by the factorial formula or by summing logarithms. After dividing (3) by this product, the additive increments have size \(O(j^{-3/2})\). Consequently \(t_j=O(j^{-1/2})\) and \(c_j/a_j=O(j^{-1/2})\). Stirling's formula in (2) gives \(a_j\sim-(\sqrt\pi/4)2^{-j}j^{-3/2}\). Summing the geometric tail yields \(A_n-P\sim(\sqrt\pi/4)2^{-n}n^{-3/2}\), while \(C_n-PG=O(2^{-n}n^{-2})\). Subtract \(G A_n\) from \(C_n\) and divide by \(A_n\to P\) to get (1). In particular the slopes are eventually distinct, since successive signed errors have ratio tending to one half. ∎
