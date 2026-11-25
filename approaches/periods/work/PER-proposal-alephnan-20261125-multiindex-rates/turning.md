# The rounded transition and its full bounded transition window

Write \(q_*=2-\sqrt3,\ w_*=(\sqrt3-1)/2,\ h_*=h(q_*)\). Let \(m=a+b\to\infty\) with \(q=b/m\). Throughout the window \(|b-mq_*|\le C m^{1/3}\) for any fixed \(C\), the maximum of the two real errors \(|\pi/4-r_1|,|G-r_2|\) has exact all-index exponent \(3h_*/2\) per unit of total degree. In the narrower range \(b-mq_*=o(m^{1/3})\), both individual errors have that exact all-index exponent, both have eventual sign \((-1)^b\), and
\[
                  \frac{G-r_2}{\pi/4-r_1}\ \longrightarrow\
                         \frac{\sqrt3\,\pi}{2}.
\]
This includes nearest-integer rounding and every fixed integer shift from it. Every fixed nonzero real-algebraic linear combination of the two errors has that exponent there, since the limiting ratio is transcendental. For the full bounded window the formulas below identify possible vanishing leading coefficients of an individual projection.

Use (2)–(5) of [the real construction](real.md), and set
\[
 H_m(w)=(-1)^b K(-mw)\mathcal M(1/2+mw)
 =\binom ma\frac{\Gamma(1+mw)^2\Gamma(a-mw)\Gamma(1/2+mw)}
                  {\Gamma(1+mw-b)\Gamma(3/2+mw+m)}.
\]
It is positive for \(q<w<p=1-q\). With \(\sigma=(\lfloor mw_*\rfloor+1/2)/m\), orient the line upwards. The exact contour identities are
\[
\begin{aligned}
 2B_m(-1)^b(\pi/4-r_1)&=\frac{m}{2\pi i}\int_{\Re w=\sigma}H_m(w)\,dw,\\
 4B_m(-1)^b(G-r_2)&=\sum_{b\le j<m\sigma}H_m(j/m)
       -\frac{m}{2\pi i}\int_{\Re w=\sigma}\pi\cot(\pi mw)H_m(w)\,dw .
\end{aligned}
\]
For the second formula differentiate the reflected product with respect to \(w\). With the prime on \(\mathcal M\) meaning differentiation in its argument,
\[
 K(-mw)\mathcal M'(1/2+mw)
 =m^{-1}\frac d{dw}\big[K(-mw)\mathcal M(1/2+mw)\big]
      +\pi\cot(\pi mw)K(-mw)\mathcal M(1/2+mw).
\]
The integral of the total derivative vanishes by decay at the ends. The residues (4) supply the positive summands in the second identity.

Take \(F_q\) to be the analytic exponent of the reflected product near \(w_*\), normalized to be real there and given on the real axis by (5) at \(y=0\). Its derivative is
\[
 F_q'(w)=\log\frac{w^3}{(p-w)(w-q)(w+1)} .
\]
At the transition \(P(w_*)=P'(w_*)=0\), so \(F_*'=F_*''=0\) there, where \(F_*=F_{q_*}\). Since \(P''(w_*)=12w_*>0\), the number \(A=F_*'''(w_*)/6\) is strictly positive. Also \(F_*''''(w_*)<0\). Indeed on the upper vertical line formula (6) at criticality has zero constant term and strictly positive coefficient of \(y^2\). In the imaginary part of \(Z(w_*+iy)\) the additional factor is \(y/|w_*+iy|^6\), so \(\partial_y\Re F_*=\arg Z-\pi\) has a strictly negative cubic leading term. There are no other vertical maxima, since the same sign computation precludes a positive zero of this derivative. The limiting vertical maximum is \(F_*(w_*)=-h_*/2\), by the product over the roots in (7). On the real interval from \(q_*\) to \(w_*\), \(F_*\) is strictly increasing up to the stationary endpoint.

Put \(s_m=m^{2/3}F_q'(w_*)\), which is bounded throughout the stated window. On \(w=w_*+m^{-1/3}z\) with \(z\) in any fixed compact set, Stirling in the reflected gamma expression gives
\[
                 H_m(w)/H_m(w_*)=\exp(Az^3+s_mz)(1+o(1))
\]
uniformly. All gamma arguments near \(w_*\) are bounded below in real part by a positive fixed fraction of \(m\). The analytic prefactor is smooth there with bounded logarithmic derivative, and \(F_q''(w_*)=O(|q-q_*|)\). Also \(\log H_m(w_*)/m\to-h_*/2\) and \(\log B_m/m\to h_*\).

Deform the upper and lower contour segments near \(\sigma\) to rays of angles \(\pm\pi/3\), with circular connecting arcs back to the original line at a small fixed radius. The interiors of these deformations lie in their respective open half-planes, so the cotangent poles on the real line stay on their original sides. On the limiting arcs from \(\pi/3\) to \(\pi/2\), and their conjugates, \(\Re F_*<F_*(w_*)\) because the cubic has negative real part away from the vertical endpoint, and the fourth-order term is strictly negative on a neighborhood of that endpoint. Choosing the fixed radius small makes the gap strict on the closed arcs. The remote segments have an exponential saving by the vertical maximum, the upper bound (5) and compactness. On the rays and on the negative real segment used for the residues, the rescaled magnitudes are bounded by a constant times \(\exp(-c|z|^3+C'|z|)\) for a fixed \(c>0\). This follows from the negative real cubic, bounded \(s_m\), the \(O(|q-q_*|)\) quadratic coefficient and the uniform analytic Taylor remainder. The shift \(\sigma-w_*=O(1/m)\) has no effect on these bounds or the limiting integrals. On the sloping rays the cotangent is uniformly bounded because it starts over a half-integer, and its argument's imaginary part is bounded away from zero once the distance from \(\sigma\) exceeds a fixed multiple of \(1/m\). At each nonzero rescaled ray coordinate its limit is \(\mp i\).

Define convergent integrals along oriented rays
\[
 C(s)=\int_{-\infty}^{0}e^{Az^3+sz}\,dz,\qquad
 I(s)=\int_0^{\infty e^{i\pi/3}}e^{Az^3+sz}\,dz,\qquad J=C+I .
\]
The residue mesh in the variable \(z=m^{1/3}(j/m-w_*)\) is \(m^{-2/3}\). The real-segment bound and strict maximum away from \(w_*\) give its Riemann sum limit \(C(s_m)+o(1)\) after division by \(m^{2/3}H_m(w_*)\). The same dominated-convergence argument on the two rays yields the uniform formulas
\[
\begin{aligned}
\frac{2B_m(-1)^b(\pi/4-r_1)}{m^{2/3}H_m(w_*)}
     &=\Im J(s_m)/\pi+o(1),\\
\frac{4B_m(-1)^b(G-r_2)}{m^{2/3}H_m(w_*)}
     &=\Re J(s_m)+o(1).
\end{aligned}
\]
In the second identity the cotangents on the conjugate rays contribute \(\Re I\), while the residues contribute \(C\).

Integration by parts along the two joined rays gives \(3A J''(s)+sJ(s)=0\). Its real and imaginary parts are independent real solutions. At \(s=0\) their values and derivatives are read from
\[
 J(0)=c_0(1+e^{i\pi/3}),\qquad J'(0)=c_1(-1+e^{2i\pi/3}),
 \qquad c_j=\int_0^\infty t^j e^{-At^3}dt>0 .
\]
The Wronskian there equals \(3\sqrt3\,c_0c_1/2\), and it is constant by the differential equation. Consequently the two components cannot both vanish at a real \(s\). Compactness bounds their largest absolute value away from zero on the relevant bounded range of \(s_m\). This proves the joint exponent. When \(b-mq_*=o(m^{1/3})\) one has \(s_m\to0\), giving the two signs and the stated ratio.

For any sequence with \(q\to q_*\), even outside the bounded window, the contour through \(\sigma\), the same limiting vertical maximum in (5), and the maximal residue exponent \(F_*(w_*)\) give the upper bound \(\exp[-(3h_*/2+o(1))m]\) on both absolute errors. Individual sharp lower bounds for arbitrary sequences in the larger turning region remain open here.
