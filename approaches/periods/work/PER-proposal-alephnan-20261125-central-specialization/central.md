# The dyadic radius and the real tangent at the Catalan point

Let $g\in K[[u]]$ be a G-function over a number field with fixed complex and dyadic embeddings. Write $\rho_2(g)$ for its Taylor radius at zero in $\mathbb C_2$, with $|2|_2=1/2$. Use the coordinate and the true germ
$$
 u(z)=\frac{-2z^2}{1-z^2},\qquad D_g(z)=z\,g(u(z)),\qquad
 D_f(z)=D(z)=\sum_{n\ge1,\ n\ {\rm odd}}\frac{z^n}{n^2}.
$$
Thus $f(u)=\sum_{k\ge0}(-u/(2-u))^k/(2k+1)^2$ and $f(1)=G$ by radial evaluation. We use the branch continued from real $0<u<1$ at the center. Its weighted tangent, when it exists, is
$$
 J(g)=\lim_{x\uparrow1}\frac{d}{dx}\big(xg(2x^2/(1+x^2))\big).
$$
For a regular germ at $1$ this is $g(1)+g'(1)$. Directly $J(f)=\arctan(1)=\pi/4$. The true germ has dyadic radius at least $2$ from its explicit binomial series. [PR 55, dyadic endpoint, (2), head c522c75a030044e72f0db776f30f9023692465c7](https://github.com/alephnan/CatalanTranscendence/blob/c522c75a030044e72f0db776f30f9023692465c7/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/dyadic-endpoint.md)

## A pole test in the Taylor coordinate

Suppose $\rho_2(g)>1/2$ and the odd coefficients $a_n=[z^n]D_g$ satisfy $a_{pn}=p^{-2}a_n$ for all sufficiently large $n$, for one odd prime $p$. The even coefficients vanish. Applying the [distribution theorem](distribution.md) gives $R(z)=\Theta^2D_g(z)$ rational with a polynomial part and simple poles at roots of unity. Its hypotheses apply because the rational substitution $u(z)$ has zero constant coefficient and integral Taylor coefficients, so common exponential denominators persist. The chain rule preserves differential finiteness, and complex convergence and coefficient conjugate bounds persist under the fixed substitution.

Since $R$ is odd, $R(z)/z=Q(u(z))$ for a rational $Q\in K(u)$. Differentiation identifies it exactly:
$$
 Q(u)=\big(1+u(2-u)\partial_u\big)^2 g(u).
 \tag{1}
$$
The right side is analytic on $|u|_2<\rho_2(g)$. Multiplying the Taylor identity by the denominator of the reduced $Q$ excludes any pole in this disk. This is an identity at zero and requires no choice of continuation between dyadic disks.

A root of unity $\xi$ whose order has an odd factor has $|1-\xi^2|_2=1$. An odd-order nontrivial root stays nontrivial in the residue field: if it lay in $1+\mathfrak m$, expansion of its odd power shows the linear term has strictly smallest valuation. A root of $2$-power order reduces to $1$, so the assertion also holds for mixed orders. Thus $|u(\xi)|_2=1/2$ and $R$ has no such pole. All its remaining poles have $2$-power order. Also $u(\infty)=2$, which lies in the same open disk. Since $R(z)/z$ is bounded at infinity, the polynomial part of $R$ has degree at most one.

More explicitly, choose a power of two $M\ge4$ divisible by all the remaining orders. The periodic part of the coefficient sequence is odd-supported. Its generating function is $\sum_{r=1}^{M} b_r z^r/(1-z^M)$ with $b_M=0$, hence vanishes at infinity. The previous paragraph and oddness therefore give the unique decomposition
$$
 D_g(z)=Cz+\sum_{n\ge1,\ n\ {\rm odd}}\frac{b_n}{n^2}z^n,\qquad
 b_{n+M}=b_n,\qquad b_{pn}=b_n.                                     \tag{2}
$$
Here the periodic sequence is extended by zero at even indices, $C,b_n\in K$, and $C=0$ under exact distribution. Even with finitely many exceptions the additional single equality at $n=1$ forces $C=0$ in (2).

## A real tangent identifies the whole rational germ

For rational coefficients, $J(g)=\pi/4$ forces $g=f$ for any one odd prime $p$ as above, including eventual distribution. More generally the map $g\mapsto J(g)$ is injective on the rational class with finite $J$, even when the prime varies between germs.

Indeed the radial differentiated series for (2) is
$$
 C+x^{-1}\sum_{n\ge1} \frac{\chi_4(n)b_n}{n}x^n,\qquad
 \chi_4(n)=(-1)^{(n-1)/2}\ \text{for odd }n,\quad \chi_4(2n)=0 .
$$
A finite limit requires the periodic numerator to have mean zero. Subtracting the mean gives a convergent harmonic series by bounded partial sums, while the mean term diverges as $-\log(1-x)$. Abel's theorem identifies the finite limit with $C+L(1,\chi_4b)$. Compare any two possible germs using a common $2$-power period. The difference of their periodic numerators is a rational periodic function $h$ supported on the units modulo that period and of mean zero. If $h\ne0$, Baker–Birch–Wirsing gives $L(1,h)\ne0$: the support is on the coprime classes and the cyclotomic polynomial is irreducible over $\mathbb Q$. Moreover $L(1,h)$ is a linear form in logarithms of algebraic numbers with algebraic coefficients. Indeed finite Fourier expansion of $h$ has zero trivial frequency, and $\sum_{n\ge1}\xi^n/n=-\log(1-\xi)$ for each other frequency. By Baker's inhomogeneous theorem a nonzero such form is transcendental. Thus it cannot equal the algebraic difference of the constants in (2). Equal tangents imply $h=0$ and equal constants, so the Taylor series coincide. [Baker, Birch and Wirsing, *On a problem of Chowla*, Theorem 1 (1973)](https://doi.org/10.1016/0022-314X(73)90048-6) · [Baker, *Linear forms in the logarithms of algebraic numbers III*](https://doi.org/10.1112/S0025579300003843)

## What the primes 5 and 3 give over any number field

Take $p=5$. The powers of $5$ run through every residue congruent to $1$ modulo $4$ among the units modulo $2^k$. Indeed $v_2(5^{2^j}-1)=j+2$ by induction using the difference of squares. Thus on the odds $b_n=\lambda+\mu\chi_4(n)$ for $\lambda,\mu\in K$. In the differentiated radial series at the real center the extra term is $\mu x^{-1}\sum_{n\ {\rm odd}}x^n/n$. It diverges for $\mu\ne0$, whereas the other terms have finite limits. Hence **any finite $J(g)$ forces $g=C+\lambda f$**. If $g(0)=1$ and distribution also holds at $n=1$, then $g=f$. Alternatively $J(g)=\pi/4$ alone forces $C=0,\lambda=1$, since $\pi$ is transcendental. At this prime these conclusions allow algebraic Taylor coefficients in any fixed number field.

Take $p=3$. The subgroup generated by $3$ on the odds modulo $2^k$ ($k\ge3$) consists exactly of the classes $1,3\bmod8$. Indeed $3^2=9$ generates $1\bmod8$, since $v_2(9^{2^j}-1)=j+3$. Consequently $b_n=\lambda+\mu\psi(n)$ where $\psi=\chi_{-8}$ is $+1$ on $1,3\bmod8$ and $-1$ on $5,7\bmod8$. Let $g_\psi$ denote the pure periodic germ from (2) with $C=0$ and $b=\psi$. All possible real central values have the exact form
$$
 g=C+\lambda f+\mu g_\psi,\qquad
 g(1)=C+\lambda G+\frac{\mu\pi^2}{8\sqrt2},\qquad
 J(g)=C+\frac{\lambda\pi}{4}+\frac{\mu}{\sqrt2}\log(1+\sqrt2).        \tag{3}
$$
In particular the normalized, exactly cubic-distributed class has $C=0$, $\lambda+\mu=1$. If $G$ is algebraic, the only algebraic central value in that normalized class is $G$ itself. For $\mu\ne0$ and algebraic $G$ the term in $\pi^2$ makes (3) transcendental. Also $J(g)=\pi/4$ forces the true germ even over algebraic coefficients: $i\pi,\log(1+\sqrt2)$ are independent over $\mathbb Q$ by their imaginary and real parts, so $1,i\pi,\log(1+\sqrt2)$ are independent over $\overline{\mathbb Q}$ by Baker's theorem. [Precise inhomogeneous statement](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IMC34.pdf)

For (3), $\chi_4\psi=\chi_8$ takes signs $+,-,-,+$ at $1,3,5,7\bmod8$. Pairing opposite classes in the standard partial fraction expansion of the squared cosecant gives
$$
 L(2,\chi_8)=\frac{\pi^2}{64}\big(\csc^2(\pi/8)-\csc^2(3\pi/8)\big)
            =\frac{\pi^2}{8\sqrt2}.
$$
Also $L(1,\chi_8)=\int_0^1(1-x^2)/(1+x^4)\,dx=\log(1+\sqrt2)/\sqrt2$, by logarithmic differentiation of $(x^2+\sqrt2 x+1)/(x^2-\sqrt2 x+1)$. The periodic numerators give convergence at $1$ by bounded partial sums. [Cosecant expansion, NIST DLMF 4.22.4](https://dlmf.nist.gov/4.22.E4)

The extra cubic solution actually satisfies the radius hypothesis, with $\rho_2(g_\psi)=2^{-1/2}$. Write $w=-u/(2-u)$. Its coefficients at $w^k$ are those of the original multiplied by the alternating blocks $+,+,-,-$. Hence $g_\psi$ is the linear combination of $f(2\epsilon u/(2+(\epsilon-1)u))$ at $\epsilon=i,-i$ with coefficients $(1-i)/2,(1+i)/2$, respectively. On $|u|_2<2^{-1/2}$ both arguments have norm $|u|_2$. This gives the lower bound. For the upper bound, $\sum\psi(n)z^n=z(1+z^2)/(1+z^4)$ gives $Q_\psi(u)=(1-u)(2-u)/(u^2-2u+2)$ in (1). Its poles $1\pm i$ have norm $2^{-1/2}$. This argument also establishes regularity near the real center, since the rational generating function for the second Euler derivative is analytic at $z=i$ and the defining series continues along the radius.

## Sharp boundary at one half

Fix any odd prime $q$, any finite number of initial Taylor coefficients to match, and $r\in\mathbb Q$, $r\ne1$. Put $M=q^h$, $N=qM$, with $h$ large enough that $(M-1)/2$ exceeds all requested $u$-orders. Define
$$
 D_g(z)=D(z)+aD(z^M)+bD(z^N),\quad
 a\chi_4(M)=(r-1)N/(N-M),\quad b\chi_4(N)=(1-r)M/(N-M).
$$
These rational G-functions have exact distribution at every odd prime except $q$, since multiplying an index by such a prime preserves divisibility by $M,N$. The added series start beyond the required contact and $g(0)=1$. The germs continue on real $0<u<2$. Setting $T(x)=D(ix)/i$, the two extra weighted terms are $a\chi_4(M)T(x^M)$ and $b\chi_4(N)T(x^N)$. The genuine identity $T(x)-T(1/x)=(\pi/2)\log x$ follows by differentiation of $T'(x)=\arctan(x)/x$ and evaluation at $x=1$. The chosen coefficients preserve this identity for all $x>0$, while $g(1)=rG$. In particular $r=0$ gives a zero center and the genuine tangent $\pi/4$. This demonstrates failure of recognition at the boundary itself.

In the dyadic open disk $|u|_2<1/2$ the auxiliary variable $z^2=-u/(2-u)$ has norm less than one, and the odd denominators of $D$ are units. Thus $\rho_2(g)\ge1/2$. At a primitive $N$th root $\xi$ only the last term in $\Theta^2D_g$ has a pole, by $\Theta^2D(z^d)=d^2z^d/(1-z^{2d})$. It survives because $b\ne0$. Since $|u(\xi)|_2=1/2$, (1) gives the reverse radius bound. The exception at $q$ is small as a set of primes and remains essential regardless of the finite Taylor agreement.
