# Forced content and a joint congruence for many shapes

Let \(w_k=4^m|c_k|\), \(W=\sum w_k=4^mB_m\), \(L=\operatorname{lcm}(1,3,\ldots,2m-1)\), and \(C_{a,b}\) be the odd part of \(\gcd(w_0,\ldots,w_m)\). These weights are positive integers. In fact \(4^a\binom{a+k-1/2}{a}\) is integral because away from two the binomial is integer-valued on the \(p\)-adic integers by continuity, and the powers of two clear its explicit product denominator. For any sufficiently large even \(m\), define odd integers \(U= W/(2^{v_2(W)}C_{a,b})>0\) and \(P=2L^2 U r_2\). All odd prime factors in the denominator of \(P\) clear in the weighted identity
\[
 r_2=\frac{1}{WL^2}\sum_{j<m}(-1)^j\left(\frac L{2j+1}\right)^2
                          \sum_{k>j}w_k .
\]
Its valuation at two is \(-1\) by the uniform dyadic error and \(v_2(\eta)=-1\), so \(P\) is odd. As \(r_2\) is a positive average of alternating partial sums in \([0,1]\), its primitive height is its positive reduced denominator. Substantial further cancellation remains possible.

## The complete coefficient content

For every odd prime \(\ell>\sqrt{4m+1}\), its exponent in \(C_{a,b}\) is exactly
\[
 {\bf1}_{\{m/\ell\}<1/2}\left(\left\lfloor\frac m\ell\right\rfloor
       -\left\lfloor\frac a\ell\right\rfloor-\left\lfloor\frac b\ell\right\rfloor\right).
                                                                    \tag{12}
\]
Here braces denote fractional part and the expression in parentheses is zero or one. Put \(s=a\bmod\ell,t=b\bmod\ell,u=m\bmod\ell,h=(\ell-1)/2\). In the ordinary binomial, no \(\ell^2\) can occur in a factorial term, so \(\binom mk\) is a unit iff \(k\bmod\ell\le u\), and otherwise it has valuation one. In \(\binom{a+k-1/2}{a}\) the odd numerator entries are at most \(2m+2a-1<\ell^2\). Counting a residual interval of length \(s\) gives valuation zero iff \((k+h)\bmod\ell\le\ell-1-s\). The analogous condition at \(b\) has \(t\) in place of \(s\). If \(\max(s,t)\le h\), all three factors are units at \(k=0\). Otherwise the two generalized bins are simultaneously units starting at \(k=h+1\), and never for \(0\le k\bmod\ell\le h\) except possibly below the wrap point where the same inequalities already fail. Their good residues are \([h+1,h+\ell-\max(s,t)]\). Thus their good residues meet those of \(\binom mk\) iff \(u\ge h+1\). In the remaining case \(k=h+1\le m\) gives total valuation one. When \(u\le h\), the condition \(\max(s,t)>h\) is equivalent to a carry \(s+t\ge\ell\), by \(s+t\equiv u\bmod\ell\). This proves (12).

For \(\ell\le\sqrt{4m+1}\) the valuation of the content is bounded by that of \(w_0=\binom{2a}{a}\binom{2b}{b}\), at most \(2\log_\ell(2m)\). These primes contribute \(o(m)\) to its log. If \(b/m\to q\in(0,1/2]\), \(p=1-q\), the prime number theorem gives
\[
 \frac{\log C_{a,b}}m\longrightarrow
 c(q)=\int_1^\infty
 \frac{{\bf1}_{\{x\}<1/2}
       (\lfloor x\rfloor-\lfloor px\rfloor-\lfloor qx\rfloor)}{x^2}\,dx .
                                                                    \tag{13}
\]
On a fixed \(1\le x\le K\) the integrand's numerator is piecewise constant with finitely many breakpoints. For varying parameters tending to fixed \(q\), delete arbitrarily small fixed neighborhoods of the limiting breakpoints and apply \(\vartheta(t)\sim t\) to the complementary intervals for \(x=m/\ell\). Their deleted mass tends to zero with neighborhood length. The tail contributes \(O(m/K)\) before division by \(m\). This also proves continuity of \(c\) by dominated convergence. In particular \(c(q)\le-p\log p-q\log q\), since the total without the fractional-part restriction is the exponential rate of \(\binom ma\). For \(q=1/2\), (13) becomes \(\sum_{j\ge0}((2j+1)^{-1}-(2j+3/2)^{-1})=\pi/4-(\log2)/2\), consistently with the diagonal calculation. For \(1/3\le q\le1/2\), the entire interval \(1<x<3/2\) contributes, yielding the uniform lower bound \(c(q)\ge1/3\). [Prime number theorem and Chebyshev functions, NIST DLMF §27.12](https://dlmf.nist.gov/27.12)

For fixed rational shapes with \(m\) even, \(v_2(W)=m+s(a)+s(b)\), by (11). Hence, writing \(h=h(q)\) from the [real rate](real.md), the exact reduced height is
\[
 H(r_2)=\frac{2L^2 U}{\gcd(2L^2 U,P)},\qquad
 m^{-1}\log(2L^2 U)\longrightarrow 4+h+\log2-c(q).                \tag{14}
\]
Here \(\log L=2m+o(m)\) by the prime number theorem. The two-place height sufficient for at least one of \(G,\eta\) to be transcendental is \(\liminf m^{-1}\log H(r_2)<(E(q)+3\log2)/2\) along even total degrees. For real \(G\) alone the corresponding Roth threshold is \(E(q)/2\). The forced coefficient content falls short in every shape. Indeed \(c\le\log2\) and \(E\le3h/2\), (14) exceeds the two-place threshold by at least \(4+h/4-3(\log2)/2>2.96\) natural logarithmic units per total degree. This compares the provable raw scale with the desired **primitive** scale. It does not bound the additional specialized gcd from above.

## Collective use of all near-balanced profiles

For each large even \(m\) take the set \(\mathcal J_m=\{b:\ m/3\le b\le m/2,\ a=m-b\}\), with \(U_b,P_b\) as above. Let \(T_m=2^{\lfloor m/8\rfloor}\). Suppose at unbounded even \(m\) there exist integers \(|z_b|\le T_m\) satisfying the single affine congruence
\[
                  \sum_{b\in\mathcal J_m} z_bP_b
                    \equiv L^2\pmod{2L^2}.                          \tag{15}
\]
Then at least one of \(G,\eta\) is transcendental. If also
\[
                       \left|\,2\sum_b z_bU_b\,\right|\le e^{3m/5}   \tag{16}
\]
on such a sequence, then the *real* Catalan value \(G\) is transcendental. Every quantity in (15)–(16) is computable without knowing either target. The two sufficient conditions refer to the actual same coefficient vector. They avoid needing a small denominator in any one Padé profile.

For uniformity across \(\mathcal J_m\), the entropy argument and the upper contour bounds in the real proof give
\[
 |G-r_{2,b}|\le e^{-3h(b/m)m/2+o(m)},\quad
 U_b\le e^{(h(b/m)+\log2-1/3)m+o(m)}
\]
with uniform little-oh. For the first inequality one may choose the vertical contour at a half-integer divided by \(m\) nearest to its desired real part. The shift is \(O(1/m)\) and its sine factor is bounded by the reciprocal hyperbolic cosine. On the compact parameter interval \([1/3,1/2]\) the two nonreal critical points remain separated from each other and the real axis. Uniform truncation of the logarithms in (5) gives uniform upper bounds by compactness, since every convergent subsequence of parameters has the limiting strict saddle maxima from the real proof. If simple residues arise, their exponents are bounded by the same supremum, as \(F\) is increasing from the crossing index to the line. Limit points where that interval collapses are covered by the same logarithmic Stirling estimate. The second inequality follows either by (13) and compactness or by the primes \(2m/3<\ell<m\) directly in (12). The denominator estimate is uniform by the same Stirling estimates for \(B_m\). Monotonicity of \(h\) with \(q\) follows from the strict concavity argument applied before maximizing in \(t\). We only need the loose certified bounds \(h(1/3)>2.21,\ h(1/2)<2.246\).

By (15) define
\[
       p_*=\sum_b z_bP_b/L^2,\qquad q_*=2\sum_b z_b U_b .
\]
All \(P_b,U_b,L\) are odd. Thus \(p_*\) is an odd integer, \(\sum_bz_b\) is odd, and \(q_*\) has valuation one. In particular \(q_*\ne0\). Write \(D_*=\max(|p_*|,|q_*|)\), \(t_0=(\log2)/8\). The real bounds, the \(O(m)\) number of terms and the uniform dyadic bound give
\[
 \begin{aligned}
 m^{-1}\log D_*&\le 2.246+\log2-1/3+t_0+o(1),\\
 m^{-1}\log|p_*-G q_*|&\le -2.21/2+\log2-1/3+t_0+o(1),\\
 m^{-1}\log|p_*-\eta q_*|_2&\le-3\log2+o(1).
 \end{aligned}
\]
The second exponent is strictly less than \(-0.65\). The sum of the three right-hand exponents is strictly negative. If both local targets were algebraic, the linear forms \(X-GY,Y\) at infinity and \(X-\eta Y,Y\) at two would therefore have product less than \(D_*^{-\delta}\) for some fixed \(\delta>0\) along the sequence. Division by any common integer gcd preserves this inequality. The primitive heights must tend to infinity since \(|p_*-Gq_*|\to0\), \(q_*\ne0\), and \(G\) is irrational. The two-place subspace theorem then puts the rational slopes in finitely many rational lines, an impossibility. Under (16), the second bound alone gives \(|q_*|\,|p_*-Gq_*|\le e^{-(0.05+o(1))m}\), sufficient for Roth's theorem at the real place. This proves both conclusions. The irrationality input used to rule out a rational limiting line is the 2026 theorem for the defining real series. [Two-place subspace theorem, Evertse §1, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) · [Roth, *Rational approximations to algebraic numbers*](https://doi.org/10.1112/S0025579300000644) · [OpenAI, pinned proof for the defining series](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf)

## A necessary residue pattern under simultaneous algebraicity

In the absence of (15) there exists a single odd integer \(h_m\), \(1\le h_m<2L^2\), such that for all but at most **64** of the profiles, for all sufficiently large even \(m\),
\[
                  \left\|\frac{h_mP_b}{2L^2}\right\|_{\mathbb R/\mathbb Z}
                           \le T_m^{-1/2}.                           \tag{17}
\]
The multiplier may depend on \(m\), and need not be a unit modulo \(L\). Consequently, under algebraicity of both local targets, (17) must occur at every sufficiently large even total. Excluding all these simultaneous residue patterns on an unbounded sequence would prove the two-place conclusion.

Indeed take independent differences \(z_b\) of uniform integers on \(\{0,\ldots,T_m-1\}\). The characteristic factor at frequency \(x\) is the nonnegative function
\(F_T(x)=|T^{-1}\sum_{v<T}e^{2\pi i v x}|^2\le\min(1,(2T\|x\|)^{-2})\), with value one at integers. Fourier inversion for the probability in (15), now modulo \(N=2L^2\) with target \(N/2\), shows that a zero probability forces the sum of the products at the odd frequencies to equal the sum over the even ones, which is at least one from frequency zero. Some odd frequency therefore has product at least \(1/L^2\). For each index violating (17) its factor is at most \(1/(4T_m)\). The number of violations is at most \(2\log L/\log(4T_m)\), which tends to \(32/\log2<47\). The stated bound 64 follows. The converse to this Fourier condition is not asserted. A homogeneous congruence obtained by pigeonhole can have both \(p_*=q_*=0\). The parity condition in (15) removes precisely this issue.
