# Active poles and the arithmetic cost of the order-three system

Use the collected upper-half-plane arguments in [the formula for \(F_b\)](pure-dilog.md) and \(R=2b+2\). Each argument \(z\) gives a genuine logarithmic branch at \(1/(bz)\) and its conjugate. The monodromy computation there gives a nonzero continuation difference.

## Quadratically many genuine branch points

For \(R\ge65\) there are at least \(2R\lfloor R/2\rfloor\) distinct finite logarithmic branch points. As \(R\to\infty\) there are at least \((2-o(1))R^2\). To see this, the path that repeatedly adds one passes through \(s-i\) for \(1\le s<R\). For \(\lceil R/2\rceil\le s<R\), its square child
\[
 w_s=(s-i)^2,\qquad z_s=1/w_s,\qquad Y_s=\Im z_s=2s/(s^2+1)^2
\]
is terminal. For each \(R<k\le2R\), (4) produces the letter
\[
 u_{s,k}=\frac1k+\left(1-\frac1k\right)z_s
         =\frac{w_s+k-1}{k w_s}
 \tag{6}
\]
with a strictly negative contribution. Every mixed upper letter \(u=y+(1-y)z\) has \(\Re u>0\) and \(\Re u>|u|^2\). Indeed \(\Re z\ge|z|^2\) holds for all the leaves, and
\(\Re u-|u|^2=(1-y)[(1-y)(\Re z-|z|^2)+y(1-\Re z)]\).
Thus the upper representative of each reflected Landen letter has nonpositive real part, since \(\Re(\tau u)=(|u|^2-\Re u)/|1-u|^2\). The same applies to \(\tau z\). The only possible positive coefficient contributions at (6) would come from an original \(1/w\). But
\[
 0<|\Im(1/u_{s,k})|\le k^2Y_s\le 8R^2/s^3\le64/R<1,
\]
whereas \(\Im w\) is a negative integer. Hence every (6) survives with a negative collected coefficient.

For fixed \(s\) the imaginary parts \((1-1/k)Y_s\) distinguish the \(k\)'s. Also \(Y_{s+1}\le sY_s/(s+1)<(1-1/(R+1))Y_s\) for \(s<R\), as follows by cross multiplication. The different \(s\)-blocks are disjoint. Counting the conjugates gives the first bound. The same proof works for the entire interval \(3R^{2/3}\le s<R\) when \(R\) is large, proving the second bound.

In particular, no fixed system over \(\mathbb C(T)\) contains this sequence of one-point interpolations for unbounded \(b\), even allowing arbitrary algebraic-function linear coefficients on a fixed list of its solutions. Outside the fixed system's finite singular set its continued solutions are locally analytic, and algebraic coefficients have finite local branching. Equation (6) supplies logarithmic branching at unboundedly many distinct points. The same observation applies to a fixed system of entire E-functions. It concerns the interpolations (2), and leaves other numerical representations of \(G\) open.

## Denominators survive aggregation of the coefficients

Let \(\Lambda\) be the full collected slope set in (2), including the conjugates with their nonzero coefficients \(h_\lambda\), and put
\[
 S_n=\sum_{\lambda\in\Lambda}h_\lambda\lambda^n\in\mathbb Q,\qquad
 [T^n]F_b=S_n/n^2\quad(n\ge1).
\]
For each rational prime \(p\) fix an extension of the usual \(p\)-adic absolute value, \(|p|_p=p^{-1}\), to the Gaussian field. Set
\[
 U=\max_{\lambda\in\Lambda}|\lambda|,\quad
 D_*=\prod_p\max(1,\max_{\lambda\in\Lambda}|\lambda|_p).
\]
The conjugate pairs make this definition independent of the choice of place above \(p\). For rational sequences use the least positive common denominator through index \(n\), and write \(D_n(S)\), \(D_n(F_b)\) for the two sequences. Then
\[
 \lim_{n\to\infty}D_n(S)^{1/n}=D_*,\qquad
 D_*\le\liminf_{n\to\infty}D_n(F_b)^{1/n}
 \le\limsup_{n\to\infty}D_n(F_b)^{1/n}\le e^2D_* .
 \tag{7}
\]
For a proof, if \(m=|\Lambda|\), invert the fixed Vandermonde matrix on \(S_n,\ldots,S_{n+m-1}\) at any one place. It recovers every \(h_\lambda\lambda^n\). Thus the maximum in this finite block is bounded below by \(c_p(\max|\lambda|_p)^n\) with \(c_p>0\) independent of \(n\). The direct power sum gives the matching exponential upper bound at \(p\); all but finitely many places are integral simultaneously. The product proves the first limit, since omitting an initial finite block does not affect it. For the second claim use
\[
 D_n(S)\mid D_n(F_b),\qquad
 D_n(F_b)\mid D_n(S)\operatorname{lcm}(1,\ldots,n)^2
\]
and the prime number theorem. At the usual archimedean place the same Vandermonde argument gives
\(\lim_{n\to\infty}(\max_{1\le k\le n}|S_k/k^2|)^{1/n}=\max(1,U)\).
These exponential rates survive multiplication of the function by any fixed nonzero algebraic scalar. For algebraic Taylor coefficients use the least positive integer making the initial block algebraically integral. Fixed integer multipliers clearing the scalar and its inverse compare the new denominators to the old ones in both directions.

As a quick lower bound, let \(d_0\) clear all rational real and imaginary coordinates of all slopes, minimally. Then \(D_*\ge d_0/2\). For odd \(p\) both \(2\) and \(i\) are \(p\)-adic units, so taking real and imaginary coordinates of a slope and its conjugate preserves the maximum local size. At the ramified prime \(2\), division by \(2i\) can increase that size by at most two. The converse bound in both cases follows from the ultrametric triangle inequality. Thus the rational-coordinate calculation in the replay retains all odd prime contributions. Even the lattice-point count on the square \([-d_0,d_0]^2\) shows \(d_0\gg\sqrt{|\Lambda|}\) under the normalization \(U\le1\).

## The prime contributions from the actual poles

In fact the slopes in (2) satisfy
\[
 \log D_*\ \ge\ 2R\log R-O(R)
             \ =\ 4b\log b-O(b).
 \tag{8}
\]
First, for any prime \(p\in(R,2R]\), take \(k=p\) in a surviving block. Then
\[
 b\Im u_{s,p}=\frac{2bs(p-1)}{p(s^2+1)^2}
\]
has a denominator divisible by \(p\). These odd primes alone contribute their full product to \(D_*\).

For (8), take every integer \(s\in[3R^{2/3},R)\) and every prime \(p>2R\) dividing \(s^2+1\). Such a prime splits in \(\mathbb Z[i]\), occurs to the first power in \(s^2+1\), and belongs to only one such \(s\), since \(p\mid s^2-t^2=(s-t)(s+t)\). For any \(R<k\le2R\), the numerator of \(2bs(k-1)/(k(s^2+1)^2)=b\Im u_{s,k}\) is prime to \(p\). The corresponding local spectral factor is therefore at least \(p^2\).

For \(f(X)=X^2+1\), Cilleruelo's Theorem 1 gives \(\log\operatorname{lcm}_{1\le s<R}(s^2+1)=R\log R+O(R)\). Dropping \(s<3R^{2/3}\) costs \(O(R^{2/3}\log R)\) by bounding the product of the omitted integers. Inside the remaining least common multiple, prime powers over \(p\le2R\) contribute \(O(R)\) to its logarithm, since each contributes at most \(2\log R\) and \(\pi(2R)=O(R/\log R)\). The remaining primes are precisely those above, with exponent one. Their squared product proves (8). [Cilleruelo, *The least common multiple of a quadratic sequence*, Compositio Mathematica 147 (2011), Theorem 1](https://doi.org/10.1112/S0010437X10005191)

The same lower bound applies to the absolute logarithmic **projective height** of the vector of all collected slopes. Each large split prime above contributes at least \(2\log p\) after summing the two normalized Gaussian places, because both conjugates occur. The negative parts of all other local maxima sum to at most the height of any one active slope, which is \(O(\log R)\) by (1). Projective height is invariant under every common nonzero scalar and every number-field extension. Thus clearing denominators by changing the evaluation from \(1/b\) to \(1/B\), with new slopes \(\lambda'=Bz,B\bar z\), leaves this height lower bound in force. If \(U'\) and \(D_*'\) denote the associated maxima, then
\[
 \max(1,U')D_*'\ge \exp(2R\log R-O(R)),\qquad B\le 2R\,U'
 \tag{9}
\]
for every positive integer \(B\). The last inequality uses the surviving \(\Re u_{s,k}\ge1/k\ge1/(2R)\). This estimate concerns the actual points and their collected residues.

## A published specialization estimate tested on the diagonal

For fixed arithmetic data, the Chudnovskys give a specialization theorem for a rational first-order system whose entries together with \(1\) are linearly independent over \(\mathbb Q(T)\). The rational-point hypothesis of their Theorem I is \(|B|^\eta\ge c_3|a|^{(n+1)(n+\eta)}\), with \(a/B\ne0\), \(n\) nonconstant functions, \(\eta>0\), and an effective \(c_3\) depending on the functions and \(\eta\). The scalar rational-coefficient formulation of Calegari–Dimitrov–Tang supplies \(N_0\) for any fixed function tuple. Neither statement makes its constant uniform in the interpolation parameter. [D. V. and G. V. Chudnovsky, *Applications of Padé approximations to Diophantine inequalities in values of G-functions*, §1, Theorem I and §5](https://javier.fresan.perso.math.cnrs.fr/pade.pdf) · [Calegari–Dimitrov–Tang, Theorem 15.1.3 and Remark 15.1.5](https://math.uchicago.edu/~fcale/papers/L2chi.pdf#page=190)

For the explicit general estimate in the Chudnovskys' proof, fix a target power \(d\ge1\), take \(F\) to be (2) with scaling \(B\), and put \(g(T)=\sqrt{1+T}\) on its branch at zero with value one. Use the \(n=\binom{d+2}{2}\) functions \(gF^j(\theta F)^k,\ j+k\le d\), including \(g\). They satisfy the source's **homogeneous** first-order system (2.2) over \(\mathbb Q(T)\), since (5) gives the product rule for all monomials and \(g'/g=1/(2(1+T))\). They are linearly independent together with 1. Indeed the commutator in the preceding proof translates \(F\) by a nonzero constant and fixes \(\theta F\), and a pole loop translates \(\theta F\) by a nonzero constant. Thus \(F,\theta F\) are algebraically independent over \(\mathbb C(T)\), and remain so over its algebraic closure. Since \(g\) is irrational over \(\mathbb Q(T)\), this gives the asserted independence. The points \(1/B\) are ordinary for this system, because all its slope denominators at \(1/B\) equal \(1-z\ne0\). Any polynomial relation \(P(G)=0\) of degree at most \(d\) gives a rational linear relation \(g(1/B)P(F(1/B))=0\) among the displayed values.

In their Lemma 5.1, \(C_0\) bounds \(|\Delta_N a_{k,i}|\le C_0^N\) for \(k\le N\), with \(\Delta_N\) a common denominator for the entire system. One entry is \(gF\). The coefficients of \(1/g=(1+T)^{-1/2}\) through \(N\) have absolute value at most one and denominators dividing \(4^N\), by the central binomial formula. Convolution shows that \(D_N(F)\) divides \(4^N\Delta_N\), and that the largest absolute Taylor coefficient of \(F\) through \(N\) is at most \(N+1\) times that of \(gF\). Thus (7) and its archimedean counterpart give \(C_0\ge D_*'\max(1,U')/4\). In Lemma 5.3, \(C_1>1\) bounds the ordinary coefficients by \(C_1^k\); the same convolution implies \(C_1\ge U'\). In (5.2), let \(D\) be the Padé degree, \(d_{\rm op}\) the source's polynomial degree parameter and \(0<\epsilon<1/(d_{\rm op}+2)\). Set \(\gamma=(1-2\epsilon)/n>0\). After multiplying that displayed error **upper bound** by the integer evaluation factor at least \(B^D\) required by (5.4), its right side is at least
\[
 \left[
 C_0^{(n+1)/\epsilon}\,
 C_1^{1+\gamma}B^{-\gamma}
 \right]^D
 \ \ge\
 \left[\frac{C_0^{(n+1)/\epsilon}}{(2R)^\gamma}\right]^D .
 \tag{10}
\]
The other factors kept in (5.2) are at least one. By (9), this expression exceeds one for every sufficiently large \(R\), uniformly in the positive integer \(B\) and the permitted \(\epsilon\), since \(\gamma\le1/n\). Thus using (5.2) as the error estimate cannot certify the \(<1/2\) required in (5.4) here. The obstruction concerns that published majorant. The true Padé remainders may have cancellations which it does not measure.

A sufficient new estimate excluding degree at most \(d\) for one of the designated \(F_b(1/b)\), for every \(d\), would settle transcendence of \(G\). The new fixed order removes growth in the dimension of the symmetric-power system as \(b\) varies. Controlling the arithmetic and analytic contributions of the moving poles is the remaining obligation.

## The same majorant for arbitrary closed Gaussian pure-dilogarithm formulas

Take any sequence of finite sets of distinct upper-half-plane Gaussian rationals \(z_j\), with \(\max|z_j|=1/R\to0\), and arbitrary nonzero signed rational coefficients. Suppose their antisymmetric Bloch symbols admit a rationally closed combination with nonzero Bloch–Wigner regulator. This holds for (1), since every inserted \(J(u)\) has cancelling rational boundary and cancelling \(D\)-values by \(\delta[\tau u]=-\delta[u]\) and \(D(\tau u)=-D(u)\). Use the interpolation (2) at \(1/B\), with any positive integer \(B\) and slopes \(Bz_j,B\bar z_j\). For a fixed \(d\ge1\), the estimate (5.2) cannot establish (5.4) along this sequence, even with arbitrary input heights and a rational change of basis of the displayed homogeneous first-order system. This concerns formulas with the stated formal closure and nonzero regulator, including such exact formulas for the actual \(G\).

**Denominators under a rational change of basis.** For any nonzero \(Q(T)=\sum_{\ell=0}^e q_\ell T^\ell\in\mathbb Q[T]\) and \(n>e\),
\[
 [T^n]QF=\sum_{\lambda}h_\lambda\lambda^n
    \sum_{\ell=0}^e\frac{q_\ell\lambda^{-\ell}}{(n-\ell)^2}.
\]
The inner rational function of \(n\) is nonzero for every \(\lambda\), by its distinct double poles at the \(\ell\) with \(q_\ell\ne0\). Multiplying by the integer \(\prod_{\ell=0}^e(n-\ell)^2\) gives a polynomial-exponential sequence \(\sum_\lambda\lambda^n P_\lambda(n)\) with all \(P_\lambda\ne0\). Its fixed block matrix on \(k=0,\ldots,\sum_\lambda(\deg P_\lambda+1)-1\) has columns \(k^j\lambda^k,\ 0\le j\le\deg P_\lambda\), and is invertible. Indeed these sequences satisfy the common recurrence with characteristic polynomial \(\prod_\lambda(X-\lambda)^{1+\deg P_\lambda}\); their independence follows by applying the shifts minus the other roots and then finite differences. Inverting the block recovers, for each \(\lambda\), the coefficient of the highest power of \(k\) in \(\lambda^n P_\lambda(n+k)\). This is a fixed nonzero multiple of \(\lambda^n\). At \(p\) the integer multiplier has absolute value at most one, and at infinity it grows only polynomially in \(n\). Consequently the same lower rates \(D_*'\) for the common denominators and \(\max(1,U')\) for the maximum absolute coefficients hold for \(QF\).

In any rational basis to which the source theorem applies, clearing rational-function denominators expresses \(QgF\) as a polynomial linear combination of its entries, for some nonzero \(Q\). These finitely many polynomials change the coefficient and common-denominator bounds by fixed factors independent of the Taylor index. The preceding argument for \(1/g\) thus still gives \(C_0\ge D_*'\max(1,U')/4,\ C_1\ge U'\). At every active \(1/\lambda\), \(gF\) has infinite local monodromy, including after passing to a local branch of the algebraic factor. At an ordinary point of the basis system every rational combination of its entries is locally meromorphic. Its polynomial denominator must therefore vanish at all \(M\) active logarithmic points, so \(d_{\rm op}\ge M-1\) by the source definition following (2.2).

**Rank forces the general majorant to grow.** Put \(M=2\#\{z_j\}\). Here \(B=R U'\), hence the left side in the bracket of (10) is at least \(C_0^{(n+1)/\epsilon}R^{-\gamma}\). If the upper bound permitted (5.4) for some unbounded sequence, then \(\log C_0=O(\log R)\). The affine height of the conjugation-stable slope vector is
\[
 h_{\rm aff}=\log(\max(1,U')D_*')\le\log(4C_0).
\]
Since \(\log B\le\log R+h_{\rm aff}\), every original argument satisfies \(h(z_j)\le h_{\rm aff}+\log B=O(\log R)\). The [Gaussian regulator rank bound (2)](../PER-proposal-alephnan-20261125-gaussian-dilog/rank.md) now applies and yields \(M\ge(1-o(1))\log R/\log\log R\). In particular \(M\log M\ge(1-o(1))\log R\).

Scale the projective slope vector to relatively prime Gaussian integer coordinates. They remain distinct. Their largest complex modulus is \(e^{h_{\rm proj}}\), because no prime ideal divides all the coordinates. A disk of radius \(e^{h_{\rm proj}}\) contains at most \((2e^{h_{\rm proj}}+1)^2\) Gaussian integers. Thus
\(\log C_0\ge h_{\rm aff}-\log4\ge \frac12\log M-O(1)\).
The source requires \(1/\epsilon>d_{\rm op}+2\ge M+1\). With \(\gamma\le1/n\), the logarithm per Padé degree of the preceding lower bound is at least
\[
 \left(\frac{n+1}{2}-\frac1n-o(1)\right)\log R>0
\]
as \(n=\binom{d+2}{2}\ge3\). This contradicts the assumption that (5.2) certifies (5.4). The proof establishes a failure of the specified general error bound for every such shrinking sequence. The size of the actual optimized remainder remains open.
