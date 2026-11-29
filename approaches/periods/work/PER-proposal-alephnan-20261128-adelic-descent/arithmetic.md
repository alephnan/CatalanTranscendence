# The prime-square cost of the pure Catalan column

Let \(K=\mathbb Q(g)\) under the hypothesis that \(g=G/2\) is algebraic, and use \(H=V+gE\) in the normalized coordinate \(z\) of [(2)](recovery.md). For a rational prime \(p\) unramified in \(K\), write \(v_\lambda(p)=1\) at \(\lambda\mid p\) in this calculation. This additive convention is used only for coefficient divisibility.

**Proposition 4.** For every \(T\in K[[z]]\) transcendental over \(\mathbb C(z)\), algebraic over \(K(z,H,H')\), there is a fixed integer \(j>0\) such that, for every sufficiently large rational prime \(p\) and **every** \(\lambda\mid p\),
\[
                        v_\lambda([z^{2p+j}]T)=-2 .                    \tag{4}
\]
Consequently any CDT nested lcm array clearing this row away from a finite set of places must have at least two widths at least \(1/2\). Its row sum is at least one. This minimum is attained by \(H\) itself in the number-field finite-exception denominator convention. The result allows \(T\) depending algebraically on the derivative.

### The first two units of denominator

Let \(u_n=\binom{2n}n/4^n,\ c_n=u_n^2,\ V=\sum_{n\ge0}r_n t^n\) with \(t=w^2\). From \(LV=-1/(16\sqrt{1-t})\) we obtain \(r_0=0\) and
\[
     (n+1)^2r_{n+1}=(n+\tfrac12)^2r_n-u_n/16.                         \tag{5}
\]
For each odd prime \(p\) all \(r_n\) with \(n<p\) are \(p\)-integral. Put \(a=(p-1)/2\). Then \(u_a\equiv(-1)^a\bmod p\), whereas \(u_n\equiv0\bmod p\) for \(a<n<p\). At \(n=a\) the multiplier of \(r_a\) vanishes modulo \(p\). Following (5) to the last step, leaving \(p^2\) on the left, gives
\[
 p^2r_p\equiv-\frac{u_a}{16}
        \left(\frac{(a!)^2}{(p-1)!}\right)^2
        \equiv-\frac{(-1)^a}{16}\pmod p .
\]
At the subsequent bounded steps, (5) for the scaled coefficients \(p^2r_{p+\ell}\) reduces to the homogeneous recurrence with initial value just computed. Thus for every fixed \(\ell\ge0\),
\(p^2r_{p+\ell}\equiv-(-1)^a c_\ell/16\bmod p\) for large \(p\). At degrees \(2p+O(1)\), the characteristic \(p\) identity \(t(z)^p\equiv16 z^{2p}\bmod(p,z^{4p})\) follows from \(t=16z^2/(1+4z^2)^2\). Since \(E\) is integral and \(g\) integral away from finitely many places, we have for every fixed integer \(j\)
\[
 \begin{aligned}
 p^2[z^{2p+j}]H&\equiv-\chi_{-4}(p)[z^j]E,\\
 p^2[z^{2p+j}]H'&\equiv-\chi_{-4}(p)[z^j]E'\pmod{\lambda},          \tag{6}
 \end{aligned}
\]
simultaneously at all \(\lambda\mid p\). Negative index coefficients of \(E\) mean zero. Below \(2p\) the coefficients of \(H\) are integral at such \(\lambda\). The derivative congruence follows from \(2p+j+1\equiv j+1\bmod p\).

For an upper denominator bound, the source \(B(x)\) has denominator type \([1,\ldots,n]^2\) at degree \(n\), and the substitution \(B(-w^2/16)/v\) introduces only dyadic denominators outside this lcm. A direct verification at every odd prime uses the integral homogeneous unit \(A(x)=\sqrt{1+16x}\,F(-16x)\): the ODE gives \((xA^2(B/A)')'=A/(1+16x)\). Both integrations cost at most \([1,\ldots,n]\) through degree \(n\). The substitution has initial degree two in \(z\); thus \([1,\ldots,\lfloor n/2\rfloor]^2\) clears coefficient \(n\) away from a fixed set. [CDT v1, (5.9) and its denominator statement](https://arxiv.org/html/2510.04156v1#S5.SS2)

### Passing to arbitrary algebraic \(T\)

Take a nonzero polynomial equation \(P(z,H,H',T)=0\) over \(K\) with \(P_T\ne0\) on the chosen branch. It can be taken irreducible after clearing denominators. The implicit derivatives \(T_H=-P_H/P_T\), \(T_{H'}=-P_{H'}/P_T\) cannot both vanish if \(T\) is transcendental over \(k=\mathbb C(z)\). Indeed the two partial derivations extend uniquely over separable algebraic extensions. If they annihilate \(T\), application to its monic minimal polynomial over \(k(H,H')\) annihilates all its coefficients by minimality; their common constant field for the two partial derivations is \(k\). This would make \(T\) base-algebraic.

The directional derivative \(\Delta=T_H E+T_{H'}E'\) is transcendental over \(k\). The two variables \(E,E'\) are algebraically independent over \(k(H,H')\) by [the affine orbit](recovery.md), and remain so after adjoining the algebraic \(T\). Their linear combination with at least one nonzero coefficient in that extension is transcendental. Thus the Laurent series \(\Delta\in K((z))\) has at least one nonzero coefficient \(\Delta_j\) at a fixed positive index \(j\).

Here are details that justify using (6) with an implicit branch, even when its initial derivative vanishes. Set \(d_0=\operatorname{ord}_z P_T(z,H,H',T)\), fix \(M>d_0,\ M\ge1\), and truncate \(T\) before \(M\) to \(J\). Truncate \(H,H'\) strictly before index \(2p-1\) to integral polynomials \(\widetilde H,\widetilde H'\), treating these as two inputs (the prime in the second symbol identifies the input). Substitute \(J+z^M Y\) in the equation with those inputs, dividing by \(z^{M+d_0}\). For all sufficiently large \(p\), this gives an integral formal equation at all \(\lambda\mid p\) with a fixed unit initial derivative: the constant term in \(Y\) has the required order by the matching fixed input jets, the linear coefficient has exact order zero, and higher powers start at order at least \(M-d_0\). The finitely many denominators and nonzero starting values in \(K\) are units away from a fixed finite set. Implicit recursion gives an everywhere-\(\lambda\)-integral branch \(\widetilde T\) of the truncated equation which agrees with \(T\) through degrees \(2p-O(1)\).

Subtract the two original equations. Quadratic terms in the input and output differences begin in degree at least \(4p-O(1)\), including after division by \(P_T\) of the fixed order \(d_0\). Consequently, at degree \(2p+j\) the first-order expansion involves only finitely many fixed low Laurent coefficients of \(T_H,T_{H'}\) multiplying the differences in \(H,H'\). Their fixed coefficients agree at the truncated and original inputs. The integral truncated output contributes zero after multiplication by \(p^2\) and reduction modulo \(\lambda\). Formula (6) gives
\[
             p^2[z^{2p+j}]T\equiv-\chi_{-4}(p)\Delta_j
                  \pmod{\lambda}.
\]
Since fixed \(\Delta_j\ne0\) is a unit for all sufficiently large rational primes at every place above them, this proves (4). At \(n=2p+j\), an lcm through \(\lfloor bn\rfloor\) contains at most one factor of \(p\) for every fixed \(b\), and contains none eventually for \(b<1/2\). Also \(p\nmid n\) for large \(p\), so a fixed additional factor \(n^k\) cannot carry this pole. The rank bound discussed here uses the standard lcm widths.
