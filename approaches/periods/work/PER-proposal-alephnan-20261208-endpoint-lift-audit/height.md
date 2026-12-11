# A height obstruction for a nonzero constant endpoint coefficient

## Rate and scope

Let \(F(z)=\sum_{i\ge0}(-z)^i/(2i+1)^2\), \(f(u)=F(u/(2-u))\), \(y=u-1\), and \(G=f(1)=L(2,\chi_{-4})\) on the real branch. Let \(P=\sum p_{ib}y^iX^b\) have integer coefficients, bidegree at most \((n,m)\), \(H=\max |p_{ib}|\ge1\), and \(W(X)=P(0,X)\). Its contact is the order of \(P(u-1,f(u))\) at \(u=0\). Use natural logarithms and \(R=M^2/n\). Throughout \(M\) is an integer, \(M/\sqrt n\to\infty\), \(M/n\to0\). Write \(H_S\) for the least centered height at contact at least \(M\) with raw residue \(W\equiv S_j=1+X^{m/2}+X^m\bmod5\), \(m=2\cdot3^{j-1}\). Write \(H_{\mathrm{any}}\) for the analogous minimum requiring only \(W\ne0\).

**Theorem.** For \(m\le n\), every such matched form with \(W(0)\ne0\) satisfies, uniformly along sparse sequences,
\[
 R\ll (1+\log H)^3\log^2(2n).                                      \tag{1}
\]
The constant is absolute for this fixed germ. This applies to every member of the prescribed coset since \(W(0)\equiv1\bmod5\). There is no hypothesis about the algebraic degree of \(G\).

Put \(s=3^k\), \(j=3k+1\), \(n=s^8,\ M=s^6,\ m=2s^3,\ R=s^4\). Below we prove
\[
 \log H_{\mathrm{any}}=O(s\log s),\qquad
 \log H_S\gg s^{4/3}/(\log s)^{2/3}.                                \tag{2}
\]
In particular, at **every sufficiently large** \(k\) a height budget \(\log H\le s^{7/6}\) permits a nonzero endpoint and excludes the entire residue coset. Defining the minima in \(P\) keeps all integral coefficients and their original centered norm. The unrestricted-height representative \(u^M S_j\) has logarithmic height \(M\log 2+O(\log M)\). The resultant criterion for transcendence would require \(\log H_S=o(s^4)\) on this profile, or \(o(R)\) on another allowed sequence. The lower bound in (2) leaves that question open. The [exact replay](replay.py) reports three rate comparisons with their normalizations. Those comparisons illustrate the exponents.

## A short endpoint with no prescribed residue

For \(N=(n+1)(m+1)\) coefficients, use the integer input box \([0,B]^N\). There are \(M\) rational Taylor outputs. At row \(t\), \(D_t=2^t((3t)!)^2\) clears all denominators, with \(D_0=1\). In a term of \(F^b\), the positive indices \(k_i\) sum to at most \(t\). The positive integers \(2k_i+1\) sum to at most \(3t\), so their product divides \((3t)!\) by the multinomial identity. Substitution of \(z=u/(2-u)\) contributes at most \(2^t\) since \([u^v]z^l=2^{-v}\binom{v-1}{l-1}\) for \(1\le l\le v\). The integer centered powers preserve this clearing.

On \(|u|=t/n\) for \(1\le t<M\), \(|f(u)|\le\exp(Ct/n)\) and \(|u-1|\le\exp(t/n)\), by the convergent series as \(M/n\to0\). Since \(m\le n\), a raw column at row \(t\) has magnitude at most \(e^{Ct}(n/t)^t\). Row zero has entries of modulus one. Summing logarithms, the box has at most
\[
 B^M\exp\{CM\log(2N)+CM^2\log(2n)\}
\]
different outputs for \(B\ge2\). Take \(\log B=O(1+[M\log(2N)+M^2\log(2n)]/(N-M))\) with a sufficiently large constant. Two inputs coincide, giving a nonzero integral difference of height at most \(B\). Dividing its maximal common power of \(y\) gives \(W\ne0\) and preserves both contact and the height bound because \(u-1\) is a unit at zero. On the stated profile this gives the first inequality in (2). This rederives the needed specialization of [Short lifts, existence before prescribing a residue](../PER-proposal-alephnan-20261125-short-lifts/sparse-lifts.md).

## The odd-square poles force exact matched derivatives

Write \(h=\log H\), \(b=1+h\). To prove (1), suppose a sequence has \(R/(b^3\log^2(2n))\to\infty\). Fix an absolute constant \(K\) large enough for the endpoint argument below. Set
\[
 J=\lceil Kb\rceil,\quad x=\frac{M}{4(J+1)},\quad
 T=\left\lfloor\frac{c x}{\log(2n)}\right\rfloor ,
\]
where \(c>0\) is sufficiently small and absolute. Then \(x/\sqrt M\to\infty\), \(T=o(n)\), \(T^2/n\gg b\) with ratio tending to infinity, and \((J+2)\log(2n)=o(T)\). For the last relation, \(R\le n\) eventually gives \(b=O(n^{1/3})\), and \(M/(b^2\log^2(2n))\gg\sqrt{n/b}/\log(2n)\to\infty\). These choices allow \(m\) to grow arbitrarily up to \(n\).

Let \(J_a(u)=P_X^{[a]}(u-1,f(u))\), where the divided derivative sends \(X^i\) to \(\binom ia X^{i-a}\). For \(1\le a\le\min(m,J)\) choose any prime \(x/2<p\le x\) and put \(\ell=(p-1)/2\). Eventually \(p^2>2M\), \(T<\ell\), and \(a\ell+T\le M\). Through order \(M-1\) the exact germ has the form
\[
 f=g+p^{-2}u^\ell v,\qquad g,v\in\mathbb Z_{(p)}[[u]],\quad v(0)\in\mathbb Z_{(p)}^\times .
\]
Indeed the first \(p\)-denominator of \(F\) occurs at \(\ell\), has valuation \(-2\), and no denominator below \(M\) is worse. The substitution has \(p\)-unit linear coefficient. One can take \(g\) equal to the Taylor prefix of \(f\) through \(\ell-1\) and truncate \(v\) after the required order.

Expand \(P(u-1,f)=\sum_d p^{-2d}u^{d\ell}v^d P_X^{[d]}(u-1,g)\). In the zero coefficient of degree \(a\ell+t\), \(0\le t<T\), multiply by \(p^{2a}\). Terms \(d>a\) do not occur and terms \(d<a\) vanish modulo \(p^2\). Thus the first \(T\) coefficients of \(v^aP_X^{[a]}(u-1,g)\) vanish modulo \(p^2\). Division by the integral unit \(v^a\) and \(t<\ell\) give
\[
                       [u^t]J_a\in p^2\mathbb Z_{(p)}.                   \tag{3}
\]
The conclusion holds even if \(m\ge p\). This is the single-contact pole isolation behind [Free Taylor jets, §1](../PER-proposal-alephnan-20261124-free-taylor-jets/arithmetic.md). We give the moving-degree estimates explicitly.

The clearing \(D_t\) above also applies to \(J_a\). The same Cauchy bound, now including \(\binom ia\le(n+1)^a\), gives
\[
 \log |D_t[u^t]J_a|\le h+C(a+2)\log(2n)+Ct\log(2n)
\]
for a nonzero coefficient, also at \(t=0\). This integer is divisible by the square of every prime in the chosen interval. The prime number theorem gives \(2\sum_{x/2<p\le x}\log p\sim x\). Taking \(c\) small makes the upper bound strictly smaller than this sum for every \(a,t\) under consideration. All these coefficients are therefore zero over \(\mathbb Q\). The original form has order at least \(M\), so \(J_0\) also has order at least \(T\). [Prime number theorem](https://dlmf.nist.gov/27.2.E3)

## Transfer to the real value, uniformly in the derivative order

The moment representation
\[
 F(z)=\int_0^1\frac{-\log t}{1+zt^2}\,dt
\]
follows termwise at zero and continues into \(\Re z\ge0\). It gives \(F(1)=G\). On the disk \(D=\{|y+1/4|\le3/4\}\) put \(z=(1+y)/(1-y)\). Here \(\Re z\ge0\), \(|z|\le3\). On its boundary \(1-|y|^2=|1+y|^2/3\), and \(\Re z=(1-|y|^2)/|1-y|^2\). For \(0\le v\le3\), \(1-(1+v t^2)^{-1}\ge vt^2/4\). Bounding the moment integral by its positive majorant with \(v=\Re z\) gives \(1-|F(z)|\ge (\Re z)/36\). Thus on the boundary both \(1-|F(z)|\) and \(1-|y|\) are at least an absolute positive constant times \(|1+y|^2\).

The function \(B_a(y)=(1+y)^{2a+4}J_a(1+y)\) is holomorphic in a neighborhood of this disk. Summing the geometric series in \(y\) and using \(\sum_{i\ge a}\binom ia t^{i-a}=(1-t)^{-a-1}\) gives \(|B_a|\le H C^{a+2}\) on the boundary. At \(y=-1\) the bound follows by continuity.

Take \(r=c_0T/n\). On \(|u|\le2r\), each \(|f(u)|\le\exp(Cr)\), \(|u-1|\le\exp(2r)\), so
\[
 \sup |B_a(u-1)|\le H\exp\{C(a+2)\log(2n)+Cnr\}.
\]
The factor \(u^{2a+4}\) has modulus at most one here. The order-\(T\) zero and the maximum modulus principle on this small disk give a factor \(2^{-T}\) on \(|u|\le r\). Since \((J+2)\log(2n)=o(T)\), choosing \(c_0\) small gives \(|B_a|\le H e^{-c_1T}\) on the part of \(\partial D\) with \(|1+y|\le r\). Its harmonic measure from \(y=0\) is at least \(c_2r\). Indeed the affine map \(y\mapsto(4y+1)/3\) sends \(D\) to the unit disk, \(0\) to \(1/3\), and the arc contains all angles within \(r\) of \(\pi\). The Poisson kernel at \(1/3\) is bounded below. The two boundary bounds applied to the subharmonic function \(\log|B_a|\) now give
\[
 \log |W^{[a]}(G)|\le h+C(a+2)-c_3T^2/n.                              \tag{4}
\]
Zeros are allowed, with log absolute value \(-\infty\). Every estimate is uniform for \(0\le a\le\min(m,J)\). The factor at \(y=0\) equals one. This disk argument proves its own rate and uses no sharp-transfer input.

## A nonzero integer constant forces a surviving derivative

Let \(r_0=31/32\). The alternating series gives \(0<G<1-1/9+1/25<15/16\). On \(|X|\le r_0\), \(|W(X)|\le32H\). Put \(\epsilon=\max_{0\le a\le\min(m,J)}|W^{[a]}(G)|\) and subtract the first \(J+1\) Taylor terms about \(G\) from \(W\), treating derivatives above \(m\) as zero. The remainder has a zero of order at least \(J+1\). Its boundary norm is at most \(32H+2^{J+1}\epsilon\) because \(|X-G|<2\). The disk Blaschke factor for the zero has modulus \(G/r_0\) at zero. Evaluating there yields
\[
 1\le |W(0)|\le \frac{\epsilon}{1-G}+
 (G/r_0)^{J+1}\big(32H+2^{J+1}\epsilon\big).                          \tag{5}
\]
For \(J=\lceil Kb\rceil\), with fixed large \(K\), the contribution \(32H(G/r_0)^{J+1}\) is at most \(1/4\). Hence \(\epsilon\ge\exp(-C'b)\). Equation (4) contradicts this since \(T^2/(nb)\to\infty\). This proves (1), and substitution gives the lower bound in (2).

In the interval of heights in (2) every nonzero endpoint of an unrestricted form has \(X\) as a factor. The surviving arithmetic question concerns a particular translated lattice. Let \(\Lambda\) be the integer kernel of the \(M\) Taylor rows and \(\Lambda_0=\{P\in\Lambda:P(0,X)\equiv0\bmod5\}\). Once \(M\le n\),
\[
 H_S=\min_{Q\in\Lambda_0}\|(1+y)^M S_j+Q\|_\infty .
\]
The norm is over all centered bivariate coefficients. Determining whether \(m+\log H_S=o(R)\) occurs at unbounded indices remains the first missing inequality for this route.
