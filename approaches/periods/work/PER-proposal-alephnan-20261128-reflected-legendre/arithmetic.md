# Denominators after reflecting the Legendre equation

Take \(a,b\in\mathbb Q^\times,\ q\in\mathbb Q\) and \(f=f_q\) from [the construction](construction.md). The normalized independent variable is \(z\), with \(w=4z/(1+4z^2)\). For a rational Taylor series the prefix denominator is the least common multiple of the reduced denominators of its coefficients through index \(N\).

## Exact prefix and dyadic radius

**Proposition 1.** Outside the finite set of primes dividing 2 or the numerators or denominators of \(a,b,q\) (omit the numerator of \(q\) when it is zero), the prefix denominator has exactly the same valuations as \(\operatorname{lcm}(1,\ldots,N)^2\), for every \(N\). The dyadic Taylor radius in \(z\) is exactly 1. A fixed integer clears all dyadic coefficient denominators. Consequently the logarithm of the full prefix denominator is \((2+o(1))N\).

For an odd prime \(p\) and \(j\ge0\), put \(h=v_p(2j+1)\). For \(r\le h\), the residue \(j\bmod p^r=(p^r-1)/2\) gives zero carry in the \(r\)th term of the factorial valuation of \(\binom{2j}j\). All other terms are at most one and occur only for \(p^r\le 2j\). Hence
\[
          v_p((2j+1)\binom{2j}j)\le \lfloor\log_p(2j+1)\rfloor .
\]
Equality is attained at \(2j+1=p^k\) for every \(k\ge1\), since there are then no carries. In the \(w\)-coordinate the odd coefficients of \(f\) are exactly \(-a e_j/4\) at \(w^{2j+1}\). Its even part is \(qF(w^2)+bB(-w^2/16)/\sqrt{1-w^2}\). The binomial factors are \(p\)-integral. The coefficient-denominator bound for \(B\) following CDT (5.9) gives an odd clearing factor \(\operatorname{lcm}(1,\ldots,j)^2\) at even degree \(2j\), up to any fixed scalar clearing the normalization. In the stated normalization this also follows without a scalar: for each odd \(p\), the homogeneous unit \(A(x)=\sqrt{1+16x}F(-16x)\) and its inverse are \(p\)-integral. Dividing the ODE by \(A\) and using \((xA^2(B/A)')'=A/(1+16x)\) introduces two integrations of integral series, each costing at most \(\operatorname{lcm}(1,\ldots,j)\) through degree \(j\). This identity follows directly after dividing the ODE by \((1+16x)^2\) and using the homogeneous equation. Composition with \(w(z)\) is an invertible triangular operation on each finite Taylor prefix over \(\mathbb Z_{(p)}\), since 4 is a unit. This proves the exact odd claim, and the same bounds up to fixed multiplicative scalars apply at the exceptional odd primes. [CDT v1 (5.9)](https://arxiv.org/html/2510.04156v1#S5.SS2)

For the dyadic check, the normalized homogeneous solution
\[
              E(z)=\sum_{j\ge0}\frac{\binom{2j}j^2 z^{2j}}{(1+4z^2)^{2j}}
                     \in\mathbb Z[[z]]
\]
has exact dyadic radius one. Before substituting \(y=z/(1+4z^2)\) this follows from \(v_2\binom{2j}j=s_2(j)\), the number of binary ones. The inverse \(z=y(1+4z^2)\) has coefficient \(4^j\binom{2j}j/(j+1)\) at \(y^{2j+1}\). Both changes converge and preserve every open disc of radius less than 2 in their unit-linear neighborhood, so the radius one is preserved.

Use the dyadic value \(\eta=-\frac12\sum_{j\ge0}e_j\in\mathbb Q_2\). The identity
\[
 B(x)+\eta A(x)/2=-\tfrac14(1+16x)\sum_{j\ge0}e_j(1+16x)^j
\]
on its dyadic starting disc follows from the ODE and its constant term. In #41 this is checked with the same normalization, and #81, joint analysis, proves \(\eta\) irrational from its dyadic approximation precision and height bound. Substituting \(x=-w^2/16,\ 1+16x=v^2\) in (3) therefore gives
\[
 f=(q-b\eta/2)E(z)-\tfrac14\left(a w\sum_{j\ge0}e_jw^{2j}
                                      +b v\sum_{j\ge0}e_jv^{2j}\right).
\]
The two sums on the right converge analytically on \(|z|_2<2\), since \(|v|_2=1,\ |w|_2<1\) there and \(v_2(e_j)=4j-2s_2(j)\). The first multiplier is nonzero for the rational \(q\) in the statement. These formulas give the exact radius and bounded dyadic denominators. The prime number theorem for \(\log\operatorname{lcm}(1,\ldots,N)\) finishes the rate. [#41, dyadic identity at submitted revision](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md) · [#81, irrationality of this \(\eta\)](https://github.com/alephnan/CatalanTranscendence/blob/a0d623c385d03a67dd8437dc2cb3c71e9cea2808/approaches/periods/work/PER-proposal-alephnan-20261125-calegari-real/joint.md)

## The first block at a growing prime

For every fixed integer \(j\), at all sufficiently large odd primes \(p\) one has
\[
 p^2[z^{p+j}]f\equiv -a [z^j]E(z)\pmod p,\quad
 p^2[z^{p+j}]f'\equiv -a [z^j]E'(z)\pmod p,                           \tag{5}
\]
with negative-index coefficients interpreted as zero. Each congruence includes \(p\)-integrality of its left side. In \(w\), coefficients below index \(p\) are integral for all large \(p\). Through \(p+O(1)\) the even part is integral. For the odd part put \(d=(p-1)/2\) and \(v_j=4^j/((2j+1)\binom{2j}j)\), so \(e_j=v_j^2\). Then \(p v_d\equiv(-1)^{(p-1)/2}\pmod p\). At each fixed \(r\ge1\) the recurrence \(v_{d+r}/v_{d+r-1}=(p-1+2r)/(p+2r)\) reduces to \((2r-1)/(2r)\). It follows that \(p^2e_{d+r}\equiv c_r\bmod p\), including \(r=0\). Thus through \(p+j\) for fixed \(j\ge0\), the residue series in \(w\) is \(-a w^p F(w^2)/4\). Composing with \(w(z)\) gives (5) because \(w(z)^p\equiv4z^p\bmod(p,z^{3p})\). Differentiating uses \(p+j+1\equiv j+1\bmod p\).

**Proposition 2.** Let \(Z=f+\alpha E,\ \alpha\in\mathbb Q\). For every rational function \(R(z,Z,Z')\in\mathbb Q(z,Z,Z')\) outside \(\mathbb Q(z)\), its resulting Laurent germ has a fixed positive index offset \(j\) such that
\[
                  v_p([z^{p+j}]R)=-2
              \quad\text{for every sufficiently large prime }p.       \tag{6}
\]
The same conclusion holds for any transcendental-over-\(\mathbb C(z)\) Taylor germ \(R\in\mathbb Q[[z]]\) algebraic over \(\mathbb Q(z,Z,Z')\).

First suppose \(R\) is rational. In fact, at each fixed integer \(j\) the rational residue is
\[
 p^2[z^{p+j}]R\equiv
       -a[z^j]\big(R_Z E+R_{Z'}E'\big)\pmod p .                        \tag{7}
\]
To see this, truncate \(Z,Z'\) strictly before \(p-1\) to obtain integral input series at all large \(p\). These agree with the originals modulo \(z^{p-1}\). Fixed rational expressions in the truncated inputs have \(p\)-integral Laurent coefficients: their denominator has a fixed leading degree and a fixed nonzero rational leading coefficient for large \(p\). Expand \(R\) to first order in the differences of the two inputs. The terms of order two or higher have \(z\)-order at least \(2p-O_R(1)\); this follows by quotient expansion after factoring the fixed leading power of \(z\) from the denominator. Below that order the constant term of this Taylor expansion is \(p\)-integral, and only finitely many low coefficients of each partial derivative contribute to the fixed block. They coincide with the coefficients at the original inputs. Equation (5) now gives (7), since \(E,E'\) are integral. The expression on the right before coefficient extraction is transcendental over \(\mathbb C(z)\): at least one partial derivative is nonzero, and \(E,E'\) are freely independent over the field \(\mathbb C(z,Z,Z')\) by the [affine monodromy](construction.md). Therefore a positive \(j\) with nonzero coefficient exists. All sufficiently large \(p\) see this coefficient as a unit, proving (6).

For the algebraic assertion take an irreducible equation \(P(z,Z,Z',R)=0\) over \(\mathbb Q\), clearing denominators, with \(P_R\ne0\) at this branch. The implicit derivatives are \(-P_Z/P_R,\ -P_{Z'}/P_R\). They cannot both vanish if \(R\) is transcendental over \(\mathbb C(z)\): differentiate its monic minimal polynomial over \(\mathbb C(z,Z,Z')\); minimality forces all coefficients to have zero partial derivatives if \(R\) does. In characteristic zero this makes the coefficients belong to \(\mathbb C(z)\). The linear combination of \(E,E'\) with the two implicit derivatives is again transcendental, since \(R\) is algebraic over the base of these two independent variables.

For clarity, the integrality in the implicit use of (7) does not require a simple constant-term root. Put \(d=\operatorname{ord}_z P_R\), choose \(M>d\) with \(M\ge1\), and let \(J\) be the Taylor polynomial of \(R\) through degree \(M-1\). Substitute \(R=J+z^M Y\) and divide the equation by \(z^{M+d}\). After truncating \(Z,Z'\) before \(p-1\) as above, for all sufficiently large \(p\) this is a formal equation integral over \(\mathbb Z_{(p)}\), with a linear constant equation for \(Y(0)\) of fixed unit leading coefficient. Indeed the original constant-in-\(Y\) term vanishes to order \(M+d\), the linear coefficient has exact order zero after division, and each higher term is divisible by \(z^{M-d}\). The starting jets involved are fixed rational numbers. Recursion gives a unique corresponding branch \(\widetilde R\) with all coefficients \(p\)-integral. The same recursion over \(\mathbb Q[[z]]\) shows \(R-\widetilde R=O(z^{p-O(1)})\), since the two input pairs agree through \(z^{p-2}\) and only the fixed power \(z^{M+d}\) was removed. Subtract the two original polynomial identities and expand to first order. All quadratic error terms start in degree \(2p-O(1)\), also after division by \(P_R\) of fixed order \(d\). This proves (7) with the implicit derivatives, and (6) follows.
