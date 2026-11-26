# Small integer multiples of the complete residue vector

Use the notation of [the affine criterion](heights.md).

## A common odd multiplier with a small total residue

Under algebraicity of both local targets there is, for every sufficiently large even \(m\), a single odd \(h\) with the stronger property
\[
             \sum_{b\in\mathcal J_m}
             \left\|\frac{hP_b}{2L^2}\right\|<\frac1{2T_m}.          \tag{18}
\]
This statement uses the approximation properties of the actual two local targets. In contrast, the implication from failure of (15) to (17) was solely about the finite additive group. Any particular odd \(h\) satisfying (18) is an unconditional certificate that the entire coefficient box in (15) is empty. Multiplication by \(h\) would send the requested residue to a half-integer, whereas the triangle inequality bounds its distance to an integer strictly below \(1/2\).

Choose an integer \(t=3m-O(\log m)\) for which all \(2r_{2,b}\equiv e\bmod 2^t\) with \(e\) the odd representative of \(2\eta\bmod 2^t\). Such a \(t\) follows uniformly from the dyadic proof. In computation any common certified depth suffices. Put
\[
 \alpha=\frac{e-2G}{2^t},\quad
 N_0=8T_m\sum_b U_b,\quad D_0=8T_m\sum_b2U_b|r_{2,b}-G|.
\]
The preceding uniform bounds give \(N_0D_0/2^t\le e^{-\delta m}\) for some \(\delta>0\), \(D_0\to0\), and \(\log N_0=O(m)\). If an odd positive \(u\le N_0\) and integer \(k\) satisfy \(|u\alpha-k|\le D_0/2^t\), then the odd numerator \(eu-2^t k\), denominator \(2u\), have real linear error at most \(D_0\) and dyadic linear error at most \(2^{-t}\). They satisfy the same strict two-place product improvement as above. Thus under simultaneous algebraicity no such pair exists for any sufficiently large even \(m\).

Here is the elementary transference argument at each total where this strip contains no such odd \(u\), and \(N_0 D_0<2^t\). Take consecutive convergents \(p_j/q_j,p_{j+1}/q_{j+1}\) of the irrational \(\alpha\) with \(q_j\le N_0<q_{j+1}\). If \(q_j\) is even, \(v=q_j/2\) satisfies \(\|v\alpha-1/2\|<1/(2q_{j+1})\) since \(p_j\) is odd. If \(q_j\) is odd, then
\[
 D_0/2^t<|q_j\alpha-p_j|<1/q_{j+1},
\]
hence \(q_{j+1}<2^t/D_0\). Choose \(0<v<q_{j+1}\) so that \(vp_{j+1}\equiv\lfloor q_{j+1}/2\rfloor\bmod q_{j+1}\), using coprimality. This gives \(\|v\alpha-1/2\|\le1/(2q_{j+1})+1/q_{j+2}<3/(2N_0)\). In both cases \(v\le2^t/D_0\). The continued-fraction bounds follow, for example, by expressing \(\alpha\) in terms of the next complete quotient and using the determinant of adjacent convergents. [Khinchin, *Continued Fractions*, ch. I, §§7–8](https://books.google.com/books?id=R7Fp8vytgeAC)

There is a unique odd \(h\bmod 2L^2\) with \(2^{t-1}h\equiv v\bmod L^2\). Write \(2^{t-1}h=dL^2+v\). Then \(P_b\equiv L^2U_b e\bmod2^t\), and
\[
 \frac{hP_b}{2L^2}
 \equiv \frac{heU_b}{2}+\frac{vU_b(2r_{2,b}-e)}{2^t}
 \equiv U_b(1/2-v\alpha)+\frac{2vU_b(r_{2,b}-G)}{2^t}\pmod1 .
\]
The first congruence uses \(dP_b/2^t\equiv dL^2 U_b e/2^t\bmod1\). In the second, \(he\) is odd. Thus the sum in (18) is at most
\(\frac{3}{2N_0}\sum_bU_b+D_0^{-1}\sum_b2U_b|r_{2,b}-G|=5/(16T_m)\).
This proves the assertion. No bound better than \(2L^2\) for the returned positive representative \(h\) is being used.

## Finite certificates

For each even \(2\le m\le256\), and also \(m=384,512,1024\), the saved positive odd multiplier is an unconditional integer obstruction, without an algebraicity hypothesis. For \(N=2L^2\) put \(d_b=\min_{k\in\mathbb Z}|hP_b-kN|\). The independent arithmetic replay checks \(2^B\sum_b d_b<L^2\) for the saved exponent \(B\ge\lfloor m/8\rfloor\). Every vector satisfying \(|z_b|\le2^B\) would have a centered residue after multiplication by \(h\) of absolute value strictly below \(N/2\). The required residue \(hL^2\equiv N/2\bmod N\) is excluded. At \(m=1024\) this argument simultaneously covers the full 171-coordinate box through \(B=321\). The next larger integer power fails this **particular witness** test. The best obstruction over all witnesses could be stronger. [Pure integer checker](check_duals.py) · [Full multipliers and exact large-window residue sums](certificate.json)

The companion calculation also checks a larger two-dimensional strip containing every possible vector image \((p_*,q_*)=(eu-2^tk,2u)\). For \(T=2^{\lfloor m/8\rfloor}\) define \(N_1=T\sum_b U_b\). It bounds the real linear error by
\[
 D_1\ge 2T\sum_b U_b |G-r_{2,b}|
\]
using outward integer rounding, and bounds \(|u|\le N_1\). For the midpoint \(G_0\) of a certified interval of width \(W\) for \(G\), any candidate requires
\[
  2^t \left\|u\,\frac{e-2G_0}{2^t}\right\|\le D_1+N_1 W .
\]
The rational midpoint allows exact continued fractions. The last convergent whose denominator is at most \(N_1\) minimizes \(|u(e-2G_0)/2^t-k|\) for \(1\le u\le N_1\), by the best-approximation property of the second kind. The replay tests this inequality for the entire interval of positive denominators, including even denominators. The sign of \(u\) gives the other half. Every one of the 131 requested strips is empty. Decimal or binary floating arithmetic is unnecessary. Only the displayed finite totals are covered. [Complete discovery and enclosure replay](replay.py)
