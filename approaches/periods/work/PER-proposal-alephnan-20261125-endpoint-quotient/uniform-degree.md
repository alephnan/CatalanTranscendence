# Bounded transverse cost at growing auxiliary degree

Put \(\psi(y)=F((1+y)/(1-y))=f(1+y)\), so \(\psi(0)=G\). Keep the centered Euclidean minimum \(q(W)\), the endpoint coefficient vector \(w\), and the exact scalar norm \(K=K_{n,M}\) from [Theorem 1](quotient.md). Here \(1\le M\le n\), and \(m\ge0\) is the full \(X\)-degree cap, including parameter coefficients that disappear at the endpoint. Define
\[
 C_G=\sqrt{(1+G)/(1-G)},\qquad
 \epsilon_{n,M,m}=3(1+K)\sqrt{m+1}\,(3/2)^m16^M(7/8)^n.
\]

**Theorem 5.** For every real endpoint one has
\[
 \|w\|_2\le q(W)\le (1+C_G+\epsilon_{n,M,m})\|w\|_2+K|W(G)|.             \tag{12}
\]
If \(M=o(n)\), \(R=M^2/n\to\infty\) and \(m=o(n)\), the error \(\epsilon_{n,M,m}\) tends to zero exponentially in \(n\). The real quotient on the entire hyperplane \(W(G)=0\) is bounded by a constant times \(\|w\|_2\), uniformly in \(m\). The same rational Gram matrix (3) has largest eigenvalue \(\exp(R+o(R))\), every other eigenvalue is in \([1,1+(C_G+o(1))^2]\), and its top direction is within sine-angle \(\exp(-R/2+o(R))\) of \((1,G,\ldots,G^m)\). These estimates include \(R=o(\log n)\), without a bound on \(\log(m+1)/R\). Rational endpoints continue to have rational minimizers.

**Proof.** First, \(\psi\) is a holomorphic self-map of the open unit disk. The change to \(z=(1+y)/(1-y)\) puts \(z\) in the right half-plane, where
\[
 F(z)=\int_0^1\!\int_0^1(1+zs^2t^2)^{-1}\,ds\,dt
\]
has absolute value strictly below one. The integral follows by its defining series at zero and holomorphic continuation. For \(g=W\circ\psi\), let \(h\) be the Poisson extension to the disk of \(|W|^2\) from the unit circle. Since \(|W|^2\) is subharmonic, \(|g|^2\le h\circ\psi\). The right side is harmonic. Its average on every circle about zero inside the disk is \(h(G)\). The Poisson kernel at the real point \(G\) is bounded above by \((1+G)/(1-G)\). Parseval for the polynomial \(W\) and then for \(g\) gives, with \(a_i=[y^i]g\),
\[
       \sum_{i\ge0}|a_i|^2\le C_G^2\|w\|_2^2.                            \tag{13}
\]

Use the binomial average of the first \(n+1\) Taylor partial sums
\[
 T_n(y)=2^{-n}\sum_{k=0}^n\binom nk\sum_{i=0}^k a_i y^i.
\]
Every coefficient of \(g\) is multiplied by a real number in \([0,1]\). Thus \(\|T_n\|_2\le C_G\|w\|_2\), and \(T_n(0)=W(G)\) exactly. The coefficients of this auxiliary polynomial may be real.

To control the error near the source, use the circle \(\Gamma: |\xi+1/2|=4/3\). Its interior and closure lie inside \(|\xi+1/2|<3/2\), which maps into \(\Re z>-1/3\). The same integral gives \(|\psi|\le3/2\) there, hence \(|g|\le(3/2)^m\|w\|_1\). Both zero and \(\{|y+1|\le1/8\}\) lie strictly inside \(\Gamma\). Cauchy's remainder formula for each partial sum and the binomial theorem give exactly
\[
 g(y)-T_n(y)=\frac1{2\pi i}\int_\Gamma
    \frac{g(\xi)}{\xi-y}\frac{y}{\xi}
            \left(\frac{1+y/\xi}{2}\right)^n d\xi .                     \tag{14}
\]
This identity holds even when \(|y|>1\) at the source disk. The formula uses the contour remainder, without assuming convergence of the Taylor series there.

On \(\Gamma\) one has \(|\xi|\ge5/6\) and \(\max |(\xi-1)/(2\xi)|=17/22\). Indeed its squared modulus for \(\xi=-1/2+s e^{it}\), \(s=4/3\), is \((s^2+9/4-3s\cos t)/(4(s^2+1/4-s\cos t))\), decreasing in \(\cos t\). For \(|y+1|\le1/8\) the modulus of the power's base in (14) is therefore at most \(17/22+3/40<7/8\). Also \(|\xi-y|\ge17/24\), \(|y/\xi|\le27/20\), and \((4/3)(27/20)/(17/24)<3\). It follows that \(|g-T_n|\le E=3(3/2)^m\|w\|_1(7/8)^n\) on the source disk.

The first \(M\) residual Taylor coefficients \(d_j=[u^j]\,(g-T_n)(u-1)\) satisfy \(|d_j|\le8^j E\). Set \(D(y)=\sum_{j<M}d_j(1+y)^j\). Then \(\|D\|_2\le E\sum_{j<M}16^j\le 16^M E\). The polynomial \(S=T_n+D\) agrees with \(g\) to the specified order at \(-1\), with \(|S(0)-W(G)|=|D(0)|\le\|D\|_2\). Take \(P=W-S+S(0)B\) with the scalar extremizer \(B\) of [Theorem 1](quotient.md). The correction \(-S+S(0)B\) has zero constant term, so in the full coefficient space it is orthogonal to the endpoint polynomial \(W(X)\). The triangle inequality for the correction and \(\|w\|_1\le\sqrt{m+1}\|w\|_2\) actually give the stronger bound
\[
 q(W)^2\le \|w\|_2^2+\big[(C_G+\epsilon_{n,M,m})\|w\|_2+K|W(G)|\big]^2.
\]
This implies (12) and yields the stated upper bound for the transverse eigenvalues. Orthogonal minimization of the original rational equations supplies a rational polynomial whenever \(w\) is rational.

In the asymptotic regime \(\log K=(1+o(1))R/2=o(n)\). Since \(m+M=o(n)\), one has \(\log\epsilon_{n,M,m}=n\log(7/8)+o(n)\). At the other end, the degree-uniform transfer of PR #68 implies \(q(W)\ge\exp(R/2-o(R))|W(G)|\). Its exponent is \(M^2/(2(n+2m))\), and its prefactor costs only \(O(\log(1+M^2/(n+2m)))\). The height of every lift is bounded by its Euclidean norm. Apply the min-max and angle argument from [Corollary 2](quotient.md) to (12). This proves all the spectral statements. [PR #68, degree-uniform transfer (2)](https://github.com/alephnan/CatalanTranscendence/blob/7cbe3aebcb141553157df857b70e997de2669416/approaches/periods/work/PER-proposal-alephnan-20261125-residue-escape/mixed-transfer.md)

## What the first centered rows imply for integer lifts

Write \(P(y,X)=\sum_{i=0}^n y^iP_i(X)\), \(W=P_0\), and keep the bivariate coefficient maximum \(H\). Full interior degree is allowed up to \(m=o(n)\). Assume \(M=o(n)\), \(R\to\infty\), actual contact at least \(M\), and \(\log H=o(R)\).

**Corollary 6.** If \(G\) were algebraic with primitive minimal polynomial \(A\), the norm argument forces \(A\mid W\) as soon as \(\deg W=o(R)\), irrespective of the degrees of the other centered rows. For each fixed \(k\) put \(r=\max(0,\max_{0\le i\le k}\deg P_i)\), ignoring zero rows. If \(r=o(R)\), all sufficiently late such forms belong to \((y,A)^{k+1}\) over \(\mathbb Q[y,X]\), and \(A^{k+1}\mid W\) over \(\mathbb Z[X]\). More generally the same assertion holds for varying \(k\le n\) if
\[
 (k+1)(1+\log(k+2))\{1+r+\log H+(k+1)\log(k+2)\}=o(R).                 \tag{15}
\]
Thus a squarefree nonzero endpoint at unbounded indices suffices when only \(P_0,P_1\) have degree \(o(R)\). All remaining centered rows may have degree much larger than \(R\). In the family \(P=W+y^2Q\), squarefreeness at those indices suffices by a direct norm argument even without a transcendence measure for \(\pi\).

For the proof let \(E(y)=P(y,\psi(y))\). The disk bound from PR #71 extends to these degrees using the normalized analytic function from PR #68. Specifically put \(N_*=n+2m\), \(\rho=M/N_*\), \(R_*=M^2/N_*\) and \(c=1/[8(1+R_*)]\). In PR #68's chart the function \((1+w)^4h^{N_*+4}E(y)\) is bounded by \(C H/c^2\) in the whole disk. Its quotient by the \(M\)th power of the Blaschke factor at the Taylor point has the same bound. For \(|y|\le c/2\), put \(w=(y+c)/(1-c)\) and \(T=(1+w)/(1-w)=1+O(c)\). The holomorphic expansions of PR #71 give \(\log|h^{-1}|=(\rho^2/2)\Re(1/T)+O(\rho^4)\) and log modulus of the inverse Blaschke factor \(\rho\Re(1/T)+O(\rho^3)\). The factor \(|1+w|^{-4}\) is uniformly bounded. Evaluating yields
\[
 \sup_{|y|\le c/2}|E(y)|\le C(1+R_*)^2 H
        \exp[-R_*/2+O(1+R_*\rho^2)].                                      \tag{16}
\]
Since \(m=o(n)\), \(R_*=(1+o(1))R\). Cauchy bounds its \(j\)-th Taylor coefficient by (16) times \((2/c)^j\). [PR #68, normalized analytic function](https://github.com/alephnan/CatalanTranscendence/blob/7cbe3aebcb141553157df857b70e997de2669416/approaches/periods/work/PER-proposal-alephnan-20261125-residue-escape/mixed-transfer.md) · [PR #71, complex expansion and tangent norm](https://github.com/alephnan/CatalanTranscendence/blob/2c574fa1ef4b52ee6c86d713e214425c9446940e/approaches/periods/work/PER-proposal-alephnan-20261125-contact-floor/algebraic-multiplicity.md)

The first claim follows by the integer resultant, bounding the other conjugate evaluations by \((1+\deg W)H\max(1,|\sigma G|)^{\deg W}\). The rest follows by the tangent induction of PR #71, with bounds depending only on the rows that actually enter. Indeed after lower total orders vanish at \((0,G)\), the coefficient at order \(j\le k\) is
\[
 B_j(\pi)=\sum_{a=0}^j P_{j-a}^{[a]}(G)(\pi/4-G)^a.
\]
Only rows \(0\) through \(j\) enter. With \(q_0=|\operatorname{lc}A|\), \(4^j q_0^r\) clears the algebraic denominators in \(B_j\). Its nonzero cleared field norm would have degree at most \(j\deg A\) and logarithmic height \(O_A(1+r+\log H+j)\) by the binomial formula. Equation (16) supplies the distinguished small value. The other conjugate lengths satisfy the same height estimate. The fixed-field polynomial lower bound for \(\pi\) in PR #71 contradicts this under (15), since \(k\log(2+R)=o(R)\) there. Hence \(B_j=0\). The independent powers \((T/4-G)^a\) force every degree-\(j\) mixed coefficient to vanish. Separability, minimality and Gauss's lemma give the ideal and integral endpoint conclusions. For \(P_1=0\) one can use directly \(E'(0)=W'(G)(\pi/4-G)\), with nonzero scalar since \(G>8/9>\pi/4\). Both \(W\) and \(W'\) then have exponentially small values, and two applications of the integer resultant force \(A^2\mid W\).

The Gram estimate gives the real norm of a proposed endpoint in these extended degrees. Formula (4) still requires a small representative of its integral discriminant class. In particular the first two centered rows cannot automatically be shortened by dividing out an arbitrary leading power of \(y\): that changes the rows tested by Corollary 6.

## Exact finite controls

At the existence parameters from PR #68, \(n=2^{60},M=2^{36},m=12\cdot2^{23}\), the explicit correction term in (12) obeys \(\epsilon_{n,M,m}<2^{-2^{56}}\). Indeed \(M\le n/2\) implies \(K\le 2^M\) by its factorial product, and \((7/8)^8<1/2\). Bounding \((3/2)^m\) by \(2^m\) and \(\sqrt{m+1}\) by the next power of two gives the integer outer exponent in [the output](output.txt). The coefficient and degree bounds hold for the actual nonzero height-one endpoint whose binary collision is proved to exist there. That construction has a large monomial factor; its endpoint exceeds the degree permitted in Corollary 6. [PR #68, actual construction and finite index](https://github.com/alephnan/CatalanTranscendence/blob/7cbe3aebcb141553157df857b70e997de2669416/approaches/periods/work/PER-proposal-alephnan-20261125-residue-escape/height-one.md)

The [exact replay](replay.py) checks 48 identities for the Euler average on individual rational Stieltjes integrands, including arguments outside the original unit disk. Four rational Gram matrices independently test whole transverse spaces at degrees above \(R\). For \(x=183193/200000\), the repository enclosure gives \(0<G-x<10^{-6}\). In each case the test applies (3) to \(e_a-x^ae_0\), whose endpoint polynomials form a basis of \(W(x)=0\). Writing \(w=\sum b_a(e_a-x^ae_0)\) gives \(\|w\|_2^2\ge\sum|b_a|^2\). If \(T\) is the sum over this basis of the squared minimum tail norms, Cauchy–Schwarz on their linear combination gives \(q(W)^2\le(1+T)\|w\|_2^2\) for the entire hyperplane. At \((n,M,m)=(12,8,7)\), for example, this ratio is at most \(161/125\) on \(W(x)=0\), while \(q(1)^2\ge43791/1000\). The test uses a nearby rational hyperplane, distinct from the real hyperplane in the asymptotic theorem.

A finite example with true bivariate height one is
\[
 P=(X-1)+y^2\{1-X+X^2(1-X^4)(1-X^9)\}.
\]
Its positive-leading primitive endpoint is \(X-1\), of degree one, height one and length two, and \(P_1=0\). The full interior degree is 15. Direct expansion in the actual germ gives \(P(u-1,f(u))=(-479/2700)u^3+O(u^4)\). The initial polynomial \(P(-1,X)=X^2(1-X^4)(1-X^9)\) is nonzero, so a common scalar source factor does not explain its contact. The enclosure gives \(-2101/25000<W(G)<-8403/100000\). This finite form illustrates the low centered rows and supplies no unbounded sequence.

## Relative integral height with zero first centered row

The content bounds in [Theorem 7](inverse-layer.md) and [Theorem 8](inverse-branches.md) concern the raw integral coefficient maximum. There is a different exact comparison if one divides by that content. Let \(q_1(W)\) be the minimum real coefficient Euclidean norm with endpoint \(W\), contact \(M\), and the entire first parameter row \(P_1=0\). Assume \(1\le M<n\). For a primitive integer \(W\), its exact value is also
\[
 q_1(W)=\min\{\|P\|_2/c:\ P\text{ integral, matched},\ P_0=cW,\ P_1=0,
                       \ c\in\mathbb Z_{>0}\}.                              \tag{27}
\]
Indeed the affine equations are rational and feasible, for example using \((1+y)^M(1-My)W\). The real minimizer is rational. Clearing its denominators attains the right side, and conversely division by \(c\) gives a feasible rational lift. Since \(W\) is primitive, \(c\) equals the endpoint content. A global primitive division of the bivariate form preserves the ratio.

For \(M=o(n)\), \(R=M^2/n\to\infty\), \(1\le m=o(n)\), write \(D(W)=\max(|W(G)|,|W'(G)|)\). Uniformly in the endpoint,
\[
 q_1(W)\ge\max(\|w\|_2,e^{R/2-o(R)}D(W)),\qquad
 q_1(W)\le(1+C_G+o(1))\|w\|_2+e^{R/2+o(R)}D(W).                            \tag{28}
\]
For the lower bound use (16), its first Cauchy derivative and \(E'(0)=(\pi/4-G)W'(G)\). The nonzero fixed factor and the derivative's polynomial-in-\(R\) cost can be absorbed in the displayed error.

For the upper bound, the scalar least-norm polynomial \(B_n\) of contact \(M\), constant 1 and degree at most \(n\), has exactly \(B'_n(0)=M^2/n\). In the discrete orthogonal basis \(g_j\) and notation \(Q_j=(n!)^2/((n-j)!(n+j)!)\) of PR #50, one has \(g_j(1)/g_j(0)=1-j(j+1)/n\): in the defining difference at 1 only its last two terms can be nonzero. The signed orthogonal projection for the coefficient of \(y\) therefore gives
\[
 B'_n(0)=Q_M^{-1}\sum_{j<M}(1-j(j+1)/n)(Q_j-Q_{j+1})=M^2/n.
\]
For the last equality the summand is \(((j+1)^2Q_{j+1}-j^2Q_j)/n\), using \(Q_{j+1}/Q_j=(n-j)/(n+j+1)\). [Scalar orthogonal basis and projection, PR #50](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/scalar.md)

Use the interpolator \(S=T_n+D\) from (14). In addition to its norm and constant, it has \(S'(0)=(1-2^{-n})(\pi/4-G)W'(G)+D'(0)\), with \(|D'(0)|\le\|D\|_2\). The matched form
\[
 W-S+S(0)B_n+\big(S'(0)- (M^2/n)S(0)\big)y B_{n-1}
\]
has endpoint \(W\) and first centered row zero. Here \(B_{n-1}\) has the same contact and norm \(K_{n-1,M}=K_{n,M}(1-M^2/n^2)^{-1/2}\). All residual terms are \(\exp(-c_0n+o(n))\|w\|_2\) for some fixed \(c_0>0\), even after multiplication by \((1+R)K_{n-1,M}\). The displayed construction proves (28).

Consequently the Gram matrix for this constrained rational problem has **two** eigenvalues \(\exp(R+o(R))\) and all others in a fixed bounded interval. The two functionals correspond to \((G^a)_{a=0}^m\) and \((aG^{a-1})_{a=0}^m\), with derivative entry zero at \(a=0\). Their norms are uniformly bounded since \(G<1\), and their first two coordinates form a fixed nonsingular matrix, so the singular values on their span are bounded above and below. On their common orthogonal complement the uniform upper bound in (28) is constant. Min-max gives the claim. For primitive endpoints of degree \(o(R)\) and \(\log\|w\|_2=o(R)\), the relative condition \(\log(H(P)/c)=o(R)\) is therefore attainable exactly when both \(|W(G)|\) and \(|W'(G)|\) are at most \(\exp[-R/2+o(R)]\): (16) gives necessity even with maximum coefficient in place of Euclidean norm, and (27)–(28) give sufficiency. A sequence of such squarefree nonzero integer endpoints would contradict algebraicity by the two resultant estimates. Producing that sequence remains necessary; a large common endpoint content by itself gives no obstruction to this relative-height formulation.

The [replay](replay.py) checks all 36 scalar derivative identities for parameter degrees through eight, and tests the two-direction Gram assertion on two exact finite systems. At \((n,M,m)=(19,17,6)\) its second largest eigenvalue exceeds 133, whereas the squared norm ratio on the whole rational subspace \(W(x)=W'(x)=0\), \(x=183193/200000\), is below 1.11. [Exact output](output.txt)
