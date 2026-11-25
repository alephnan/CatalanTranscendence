# Real accuracy across all fixed index ratios

Let \(a\ge b\ge1\), \(m=a+b\), and define
\[
 c_k=(-1)^k\binom mk\binom{a+k-1/2}{a}\binom{b+k-1/2}{b},\quad
 Q(x)=\sum_{k=0}^m c_kx^k,\quad B_m=Q(-1).
\]
Let \(D=(B_m-Q(x))/(1+x)\) with coefficients \(D_j\), and \(r_s=B_m^{-1}\sum_{j<m}D_j/(2j+1)^s\). Below, \(a=A n,b=B n\) for fixed positive integers \(A\ge B\), \(p=A/(A+B)\), \(q=1-p\), and \(d=pq\). All logarithms in the proofs are natural. For the real conductor-four values, \(\beta(1)=\pi/4\) and \(\beta(2)=G\).

Write \(x\) for the unique root in \((0,1)\) of \(2x^3-(1-d)x-d=0\), and introduce
\[
 h=p\log(1+x/p)+q\log(1+x/q)-\log(1-x),\qquad
 P(w)=2w^3-(1-d)w+d,\qquad
 L(w)=p\log|1-w/p|+q\log|1-w/q|-\log|1+w|.
\]
The normalized real error exponent per unit of **total** degree is
\[
 E(q)=
 \begin{cases}
    3h/2,&2-\sqrt3<q\le1/2,\\
    h-L(u),&0<q<2-\sqrt3 ,
 \end{cases}                                                        \tag{1}
\]
where in the second case \(u\) is the smaller positive root of \(P\). The transition value is irrational, so these cases cover every fixed rational shape. In both cases \(|G-r_2|\le\exp[-E(q)m+o(m)]\). The following conclusions describe exact attainment.

* In the second case \(-m^{-1}\log|G-r_2|\to E(q)\) along **all** indices, and the sign is \((-1)^b\) for all sufficiently large \(n\).
* In the first case the same limit holds off a set of natural density zero on the index \(n\). Each sign has density \(1/2\), also relative to every fixed arithmetic progression. The liminf of the exponent is \(E(q)\). For a fixed nonzero index step, at least one error in each pair of sufficiently late indices at that step has the stated scale, up to a fixed positive multiplicative constant.
* \(E(q)<E(1/2)\) at every strictly unequal fixed positive shape. The diagonal rate is \(4.8589906\ldots\) bits per unit of total degree. The density statement allows additional precision on exceptional subsequences. The conclusions compare error at the same total degree. Reduced rational heights can differ.

The ordinary-weight error \(\pi/4-r_1\) has exponent \(E_1(q)=3h-E(q)\), with the same all-index versus density-one qualification. In the real-root regime \(E_1(q)>E(q)\) and its eventual sign is \((-1)^b\). More generally, every fixed real combination
\[
       t_1(\pi/4-r_1)+t_2(G-r_2),\qquad t_2\ne0 ,
\]
has exponent \(E(q)\) under the same qualification. In particular selecting a fixed output direction retaining \(G\) cannot improve this family's attained rate.

The full vector norm \(\max(|\pi/4-r_1|,|G-r_2|)\) has exact exponent \(E(q)\) on **every** index of every fixed positive rational shape. In the conjugate regime the leading vector is an invertible real linear image of a point on the unit circle, because its two entries are in quadrature. Its norm is bounded away from zero. In the real-root regime the weight-two component alone supplies the lower bound. The separate [turning-point calculation](turning.md) covers the nearest-integer critical shape and its \(m^{1/3}\)-wide window of shifts.

## The denominator and the contour

The positive summands of \(B_m\) have exponent at \(k/m=t\)
\[
 H(t)=-t\log t-(1-t)\log(1-t)+
 \sum_{z=p,q}\big[(t+z)\log(t+z)-t\log t-z\log z\big].
\]
Take \(0\log0=0\). The derivative is \(\log((1-t)(t+p)(t+q)/t^3)\). It decreases strictly from positive to negative infinity. Its zero is \(x\), with \(H(x)=h\). Uniform logarithmic Stirling estimates on the entire sum give \(m^{-1}\log B_m\to h\). More precisely \(B_m=\kappa m^{-1}e^{hm}(1+o(1))\) for some \(\kappa>0\). On a compact neighborhood of \(x\) the summands are \(m^{-3/2}e^{mH(t)}\) times a smooth strictly positive prefactor with uniform relative error \(O(1/m)\). A Gaussian Riemann sum on the scale \(\sqrt m(t-x)\) proves the assertion, with exponential saving off a fixed neighborhood. Strict concavity in \(z\) of \((t+z)\log(t+z)-z\log z\) at fixed \(t>0\) gives \(h(q)<h(1/2)\) for \(q<1/2\), by evaluation at its own maximizer.

The Mellin transform of \(Q\) is
\[
 {\cal M}(t)=\sum_{k=0}^m\frac{c_k}{t+k}
 =\frac{(-1)^m m!}{a!b!}
 \frac{\prod_{j<a}(t-\tfrac12-j)\prod_{j<b}(t-\tfrac12-j)}
 {\prod_{k=0}^m(t+k)}.                                             \tag{2}
\]
Products start at zero. Equality follows from the residues and the limit at infinity. In particular the first \(b\) zeros have multiplicity two. The next \(a-b\) zeros are simple. Put \(K(z)=\pi/\sin\pi z\). As in the Mellin inversion of [PR #62, (1)–(2)](https://github.com/alephnan/CatalanTranscendence/blob/b8f95118090fa3b7cd072e4b0402d2b24a2580f2/approaches/periods/work/PER-proposal-alephnan-20261125-simultaneous-forms/construction.md), integration of the logarithmic moments gives
\[
 \beta(s)-r_s=
 \frac{(-1)^{s-1}}{2^s B_m}\frac1{2\pi i}
 \int_{\Re z=c}K(z){\cal M}^{(s-1)}(\tfrac12-z)\,dz,\quad
 (s=1,2),\qquad 0<c<1/2.                                          \tag{3}
\]
For \(s=2\) any terms encountered on moving the line left across simple zeros, at \(z=-j,\ b\le j<a\), have the *same* sign. Explicitly their values are
\[
 \frac{(-1)^b}{4B_m}\frac{m!}{a!b!}\,
 \frac{(j!)^2(a-1-j)!}{(j-b)!}
 \frac{\Gamma(j+1/2)}{\Gamma(j+m+3/2)} .                           \tag{4}
\]
For \(s=1\) all the zeros in this range remove the kernel poles. Moving left gives the old integral equal to the shifted integral plus the residues, for lines oriented upward. The horizontal pieces vanish by the sine decay. Formula (4) includes the derivative of the factor vanishing at its one simple zero and fixes the eventual sign in the unbalanced case.

On the line \(z=-mw\), \(\Re w=\sigma>0\), the upper bound for the numerator of the shifted integral after division of its logarithm by \(m\) is the supremum over \(y\ge0\) of
\[
 \Phi(\sigma,y)=-p\log p-q\log q+
 \int_0^p\log|w-t|dt+\int_0^q\log|w-t|dt-
 \int_0^1\log|w+t|dt-\pi y,\qquad w=\sigma+iy .                   \tag{5}
\]
Here \(\sigma\) is a fixed algebraic number and the selected lines can be taken at distance \(\gg m^{-C}\) from the real kernel poles for some fixed \(C\). For the two choices below \(\sigma\) is irrational by the cubic irreducibility proved at the end. Substitution of the nearest rational into a fixed integer polynomial for \(\sigma\) gives the asserted distance from \(\mathbb Z\) for \(m\sigma\). The sine inverse is then \(\ll m^C e^{-\pi m y}\), and the logarithmic derivative in (3) is polynomially bounded in \(m\) by its sum of simple fractions. On compact \(y\)-intervals truncate the numerator logarithms below at \(-K_0\) before taking uniform Riemann sums. The excess integral is \(O(e^{-K_0})\) uniformly in \(y\). For \(y\ge Y\ge1\) the numerator factors divided by \(my\) have modulus at most \(1+O(Y^{-2})\), and the denominator factors divided by \(my\) have modulus at least one. This bounds the integrated tail by exponent \(-p\log p-q\log q+O(Y^{-2})-\pi Y\). These arguments apply to both weights.

## The real critical points and the one-sign residues

For \(q<t<p\), define \(F(t)=\Phi(t,0)\). Then
\[
 F'(t)=\log\frac{t^3}{(p-t)(t-q)(t+1)}.
\]
The sign of \(F'\) is that of \(P(t)\). Stirling's formula in (4) gives the exponent \(F(j/m)\) before division by \(B_m\), uniformly on closed subintervals of \([q,p)\), including \(j=b\). The convention at \(j=b\) comes from \(0!=1\). The logarithmic error is \(O(\log(m+2))\) also uniformly up to any fixed point strictly less than \(p\).

The discriminant has the sign of \(2(1-d)^3-27d^2\), which changes at \(q=2-\sqrt3\) by substitution and strict monotonicity for \(0<q<1/2\). For \(q<2-\sqrt3\), the two positive roots \(u<v\) satisfy \(q<u<v<p\). The evaluations \(P(q)=q^3,\ P(p)=p^3\) follow directly from \(P(w)=w^3+(w+1)(w-p)(w-q)\). Outside \((q,p)\) the latter expression is positive for \(w>0\). Thus \(F\) increases from \(q\) to \(u\), decreases to \(v\), and \(F(u)>F(v)\).

Choose \(\sigma=v\). With \(\omega=\sigma+iy\), a derivative of (5) is
\[
 \partial_y\Phi=\arg(\omega-p)+\arg(\omega-q)+\arg(\omega+1)-3\arg\omega-\pi .
\]
Arguments for \(y>0\) are taken in \((0,\pi)\). At any positive zero of this derivative the imaginary part of
\[
 Z(\omega)=\frac{(\omega-p)(\omega-q)(\omega+1)}{\omega^3}
           =1+(d-1)/\omega^2+d/\omega^3
\]
vanishes. Its sign for \(y>0\) is the sign of
\[
  \sigma^2(2(1-d)\sigma-3d)+(2(1-d)\sigma+d)y^2.                  \tag{6}
\]
Since \(F''(v)>0\) and \(q<v<p\), (5) on the upper side gives
\(\partial_y\Phi(v,0+)=0\), \(\partial_{yy}\Phi(v,0+)=-F''(v)<0\).
Indeed near the positive real point the displayed logs have holomorphic determinations from above, and the linear sine term is harmonic. As \(Z(v)=-1\), the derivative initially negative implies \(\Im Z(v+iy)>0\) just above zero. The expression (6) is strictly increasing as a function of \(y^2\). There is no further zero, and \(\sup_{y\ge0}\Phi(v,y)=F(v)\). The shifted contour is exponentially smaller than the sum in (4), whose exponent is \(F(u)\) by positivity and the discrete Laplace principle. This proves the all-index rate and sign.

For the ordinary weight all crossed poles are removable. The reflection formula gives the following sine-free product throughout \(q<\Re w<p\).
\[
 K(-mw)\mathcal M(1/2+mw)=(-1)^b\binom ma
 \frac{\Gamma(1+mw)^2\Gamma(a-mw)\Gamma(1/2+mw)}
 {\Gamma(1+mw-b)\Gamma(3/2+mw+m)}.
\]
At \(w=v\) every gamma argument is positive. Stirling's formula on a fixed complex neighborhood gives a nonzero, real-positive prefactor after pulling out the displayed sign, times an exponential with phase \(F\) on the real interval. Its first derivative vanishes and its second derivative is \(F''(v)>0\). On the vertical Gaussian scale the resulting integral therefore has a positive leading constant after the same sign is pulled out. The maximum and tail estimates above give an exponential saving on the rest of the vertical line. The factor from \(z=-mw\) is positive when both contours are oriented upward. Hence \(\pi/4-r_1\) has exact all-index exponential rate \(h-F(v)\) and eventual sign \((-1)^b\). Since \(F(v)<F(u)\), its addition with a fixed real coefficient cannot cancel the leading logarithmic-weight error when \(t_2\ne0\).

For each critical point \(w\), the critical real part is \(L(w)\). For positive real \(u,v\) this follows by evaluating the elementary integrals in \(F\) and using \(F'=0\). The nonreal calculation appears in the conjugate case below. At \(-x\), \(L(-x)=h\). Moreover
\[
 \sum_{P(w)=0} L(w)=0.                                             \tag{7}
\]
Indeed the products of the absolute values of \(p-w,q-w,1+w\) over the roots are \(p^3/2,q^3/2,1/2\), respectively, by evaluation of the monic polynomial \(P/2\). Since \(p+q=1\), all constant factors cancel. Thus \(F(u)>-h/2\), proving the strict loss relative to \(3h/2\), and \((h-F(v))+(h-F(u))=3h\).

## Arbitrary sequences tending to the one-weight endpoint

Allow \(b\ge0\) and \(m=a+b\to\infty\) along any sequence with \(b/m\to0\). Then the logarithmic and ordinary errors have exact all-index limiting rates \(h_0\) and \(2h_0\), respectively, where \(h_0=2\log(1+\sqrt2)\). Each eventually has sign \((-1)^b\), and every fixed combination retaining \(G\) has the smaller rate.

Indeed the entropy sum for \(B_m\) has limit \(h_0\), since its summand exponent extends continuously to \(q=0\), and its limiting maximizer is \(x_0=1/\sqrt2\). Formula (4) remains valid at \(b=0\). Move the contour to the nearest half-integer divided by \(m\) to \(x_0\). For \(q=0\) the boundary phase is
\[
 F_0(t)=2t\log t+(1-t)\log(1-t)-(1+t)\log(1+t).
\]
Here \(F_0(0)=0\), \(F_0'(t)=\log(t^2/(1-t^2))<0\) on \(0<t<x_0\), and \(F_0(x_0)=-h_0\). Stirling with error \(O(\log(m+2))\) in the logarithm of (4) gives \(F_{b/m}(j/m)\) uniformly from \(j=b\) up to the moving line, including \(b=0, j=0\). This follows directly from \(\log k!=(k\log k-k)+O(\log(m+2))\) and the corresponding half-integer formula throughout \(0\le k\le 3m\). The function is continuous up to the moving endpoints with \(0\log0=0\). Thus the maximum numerator exponent of the residues tends to zero, with the term \(j=b\) itself attaining that limit. All residues have the same sign. The limiting maximum on the vertical contour is \(F_0(x_0)\) because the proof using (6) also applies at \(d=0\) and \(v=x_0\), and the truncation estimates in (5) are uniform as \(q\to0\). The contour is exponentially smaller than the residues.

For the ordinary weight use the reflected gamma product on the line through the larger positive zero \(v(q)\), with \(v(0)=x_0\). The sine poles are removable there. All gamma arguments near this saddle stay a positive fixed fraction of \(m\), as \(v(q)\to x_0\in(0,1)\). Uniform Stirling estimates give a real-positive prefactor with logarithm \(o(m)\) after factoring out \((-1)^b\) and the exponential phase. Here one can keep \(\binom ma\) exactly, with \(\log\binom ma=-m(p\log p+q\log q)+O(\log(m+2))\) also at \(q=0\). The Gaussian curvature tends to \(F_0''(x_0)>0\), and the reflected expression permits the same uniform local Taylor expansion and Gaussian limit. Off fixed saddle neighborhoods (5) has a strict limiting gap for \(y\) bounded away from zero. The resulting numerator rate is \(F_0(x_0)\). Division by \(B_m\) proves the claimed ordinary rate and sign.

## The conjugate critical points

For \(q>2-\sqrt3\), denote by \(w_+\) the root of \(P\) in the upper half-plane and put \(\sigma=\Re w_+=x/2,\ y_*=\Im w_+>0\). Here \(0<\sigma<p\). The holomorphic phase on the upper half-plane is
\[
 S(w)=-p\log p-q\log q+3w\log w
 -(w-p)\log(w-p)-(w-q)\log(w-q)-(w+1)\log(w+1)+i\pi w.
\]
Its real part is (5). In fact \(S'(w_+)=0\). The phase difference
\(\arg(w-p)+\arg(w-q)+\arg(w+1)-3\arg w\)
is an odd multiple of \(\pi\) there since \(Z(w_+)=-1\). It lies strictly between \(-\pi\) and \(3\pi\), since for \(\Re w>0\) the first two arguments exceed \(\arg w\) and \(0<\arg w<\pi/2\), while the third is smaller than \(\arg w\). Hence it equals \(\pi\). Equation (6) shows that \(y_*\) is the only positive zero of \(\partial_y\Phi\), and the zero is simple. Since the derivative tends to \(-\pi\) at infinity, \(y_*\) is the unique nondegenerate maximum on the upper half-line, with \(\Re S''(w_+)>0\). This deals also with \(q<\sigma\), when the line crosses some simple zeros. In that case \(F\) is increasing throughout \((q,\sigma]\) because \(P\) has no positive real roots. All residues in (4) have exponent at most \(F(\sigma)<\Phi(\sigma,y_*)\). When \(q\ge\sigma\) none occur.

Here are sufficient details of the complex asymptotic. On a small fixed complex neighborhood of \(w_+\), Stirling and Euler summation in the finite products of (2) give
\[
 {\cal M}(\tfrac12+mw)=(-1)^m m^{-3/2} A(w)
              e^{m(S(w)-i\pi w)}(1+O(1/m)),
\quad
 A(w)=\frac{w}{\sqrt{2\pi pq}\,(w+1)\sqrt{w-p}\sqrt{w-q}},
\]
with continuous principal roots on that neighborhood. The two falling products contribute endpoint factors \(\sqrt{w/(w-p)}\sqrt{w/(w-q)}\). The half-integer shift in the rising product supplies the combined endpoint factor \(w+1\) in the denominator. These statements also follow by expanding the analytic logarithms in equally spaced Riemann sums with one endpoint correction and uniformly bounded second derivatives. The relative error differentiates on a smaller neighborhood by Cauchy's estimate. The upper sine kernel gives \(1/\sin(-\pi mw)=2i e^{i\pi mw}(1+O(e^{-cm}))\) there. For \(s=2\) the additional factor relative to the \(s=1\) integrand is \(-{\cal M}'/(2{\cal M})=i\pi/2+O(|w-w_+|+1/m)\). Strict maximality in (5), the tail estimates and the bound on any simple residues give an exponential saving away from the two fixed saddle neighborhoods.

Taylor expand at \(w=w_++iv\). The real part of the quadratic term \(-S''(w_+)v^2/2\) is strictly negative. Rescaling \(v\sqrt m\), truncating the Gaussian tail and integrating the leading analytic prefactor gives the upper contribution proportional to \(e^{mS(w_+)}A(w_+)/\sqrt{S''(w_+)}\) with nonzero constant and relative error \(o(1)\). The \(m\) from \(dz\), \(m^{-3/2}\) from the displayed prefactor, \(m^{-1/2}\) from the Gaussian and division by \(B_m\) cancel all powers of \(m\). The other saddle gives the conjugate contribution. At a critical point, \(S(w_+)=p\log(w_+-p)+q\log(w_+-q)-\log(w_++1)-p\log p-q\log q\). In particular \(\Phi(\sigma,y_*)=L(w_+)=-h/2\) by (7). Set
\[
 \lambda=\frac{(w_+-p)^A(w_+-q)^B}{p^Aq^B(w_++1)^{A+B}},
 \quad \zeta=(-1)^{A+B}\lambda/|\lambda|.
\]
There exists a constant \(K\ne0\) independent of \(n\) such that
\[
 G-r_2=e^{-3hm/2}\big(\Re(iK\zeta^n)+o(1)\big).
\]
The corresponding \(\pi/4-r_1\) has a nonzero constant real multiple of \(\Re(K\zeta^n)\) at this scale. Thus adding the two errors with fixed real coefficients gives a projection of the same oscillating term against \(K(\rho t_1+it_2)\) for a real \(\rho\ne0\). This is nonzero for every nonzero real pair. Only a limit error in parentheses is needed.

By the following group calculation the cubic \(P\) is irreducible. An automorphism of its splitting field sends \(w_+\) to \(-x\) and sends its conjugate to a nonreal root. Thus a conjugate of \(\lambda/\bar\lambda\) has absolute value \(e^{3h(A+B)/2}>1\). Therefore \(\zeta^2=\lambda/\bar\lambda\) is not a root of unity. The powers of \(\zeta\) are equidistributed on the unit circle by the geometric-series form of Weyl's criterion, also on each arithmetic progression. A fixed small arc around the zeros of \(\Re(iKz)\) has arbitrarily small relative density. More precisely, if the additive remainder is bounded by \(\epsilon_n\downarrow0\), discard the indices with \(|\Re(iK\zeta^n)|<\max(\sqrt{\epsilon_n},1/n)\). This set has density zero and on its complement the error exponent tends to \(3h/2\). The same fixed-arc argument gives the two sign densities, and applies to every fixed nonzero projection. Two projections at a fixed shift cannot vanish simultaneously on the circle because that rotation has angle different from \(0,\pi\). This proves all assertions in (1).

## Irreducibility for every rational shape

Suppose \(-t\) is any rational root of \(P\). Then \((1-t)d=2t^3-t\) and \(t\ne1\). Put \(y=p-q\) and \(u=1/(1-t)\). Since \(y^2=1-4d\),
\[
  (1-t)y^2=1+3t-8t^3,\qquad (uy)^2=-4u^3+21u^2-24u+8 .
\]
The change \(x'=7-4u,\ y'=4uy\) gives \(y'^2=x'^3-51x'+142\). With \(X=(x'-3)/4,\ Y=(y'-4+3(x'-3))/8\), its equation is
\(Y^2-3XY+Y=X^3\). Substituting \(X=x_0-1,\ Y=y_0+2X\) gives the minimal model
\[
 y_0^2+x_0y_0=x_0^3-x_0^2-3x_0+3.
\]
Cremona curve **54a3**, LMFDB **54.a2**, has rank zero and torsion subgroup of order three. These are published certified small-conductor data, independently of BSD. The points \((X,Y)=(0,0),(0,-1)\) and infinity exhaust the group since they are three distinct points. The initial point is affine and hence gives \(u=1,\ t=0,\ y=\pm1\). This would force \(q=0\) or \(1\). Consequently no rational root exists in the range \(0<q\le1/2\). The proof uses the tabulated Mordell–Weil group only for this one curve. [LMFDB, 54.a2, equation, rank and Mordell–Weil group](https://www.lmfdb.org/EllipticCurve/Q/54/a/2) · [Cremona allcurves data, conductor below 10,000](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.00000-09999)
