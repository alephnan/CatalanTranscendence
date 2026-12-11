# The endpoint relation at every fixed upper-half quotient

For each \(m\ge0\) let \(V_+\) consist of the triples
\[
 \deg P\le m,\quad\deg Q,\deg R\le m+1,\quad R(0)=0,\quad
 P+Q f+R f^2=O(w^{3m+2}),\qquad f(w)=\sum_{j\ge0}\frac{w^j}{(2j+1)^2}.
\]
There are three **positive rational** constants \(D(-1),N_1(-1),N_2(-1)\) whose scalar product with \((P(-1),Q(-1),R(-1))\) vanishes. For each fixed \(m\), the relation also holds modulo \(p^2\) on modular contact solutions for every sufficiently large prime \(p\). This removes the finite-matrix cap on the \(d>h\) part of the [prime bands](proof.md). The moment and sign argument below rederives the specific odd lemma from #38. The simultaneous approximation identity at the endpoint is the step used here. [#38, moment measures and odd sign lemma](https://github.com/alephnan/CatalanTranscendence/blob/af6d32c31100d385f2724ba8c069b1099d35a5d0/approaches/periods/work/PER-proposal-alephnan-20261124-hermite-normality/weights.md)

## Two measures and the odd determinant

On \(0<x<1\) set
\[
 \rho(x)=\frac{-\log x}{4\sqrt x},\qquad
 M=\sum_{j\ge0}(2j+1)^{-2},\qquad H(x)=4M\sqrt x-2xf(x).
\]
The measures \(d\mu_1=\rho(x)dx,\ d\mu_2=H(x)d\mu_1\) are positive and finite. In fact \(f(x)\le M\) gives \(H(x)\ge 2M\sqrt{x}\). Their moments are the Taylor coefficients of \(f,f^2\). For \(\mu_1\) this follows by integration. To check the square, take \(L=2k+2\) and sum
\[
 \frac{L^2}{a^2(L-a)^2}=\frac1{a^2}+\frac1{(L-a)^2}+\frac{2}{a(L-a)}
\]
over odd \(a\in\mathbb Z\). The last sum is zero by partial fractions at symmetric cutoffs (the shifted endpoint error tends to zero). The other two sum to \(4M\). Removing \(a<0\) and \(a>L\) gives
\[
 [w^k]f^2=\frac{M}{(k+1)^2}
 -2\sum_{j\ge0}\frac{1}{(2j+1)^2(2k+2j+3)^2},
\]
which is the \(k\)th moment of \(\mu_2\). Thus \(f(w)^i=\int(1-wx)^{-1}d\mu_i\) for \(i=1,2\), also at \(w=-1\) by continuity from \(-1<w<0\).

Write \(E=(-\infty,0)\cup(1,\infty)\). A positive measure on \(E\) gives
\[
 H(x)=x\int_E\frac{d\sigma(t)}{x-t},\qquad
 \frac{d\sigma}{dt}=
 \begin{cases}(4M/\pi)(-t)^{-1/2}&t<0,\\
                2\rho(1/t)/t&t>1 .
 \end{cases}
\]
The negative-cut integral uses \(\int_0^\infty s^{-1/2}/(x+s)\,ds=\pi/\sqrt x\). Substitution \(s=1/t\) on the other cut gives \(-2xf(x)\).

Put \(k=2m+1\), and form the \(k\) functions \(1,x,\ldots,x^m,H,xH,\ldots,x^{m-1}H\). For ordered nodes \(0<x_1<\cdots<x_k<1\) their alternant \(J(x)\) has a common nonzero sign. Here are the details needed for positivity. Truncate \(\sigma\) on both cuts to compact sets and expand the last \(m\) determinant columns using the integral representation. Polynomial division of \(x^{j+1}/(x-t)\) leaves \(t^{j+1}/(x-t)\) after subtracting the polynomial columns. Applying the Cauchy–Vandermonde determinant and symmetrizing the exterior nodes gives, up to a fixed sign,
\[
 \frac{\Delta(x)}{m!}\int_{E^m}\Delta(t)^2
          \prod_{j=1}^m\frac{t_j\,d\sigma(t_j)}{\prod_{i=1}^k(x_i-t_j)} .
\]
The determinant identity follows by clearing \(\prod_j(x_i-t_j)\) row by row. The resulting polynomial alternant gives \(\Delta(x)\), and evaluation of the residual polynomials at the \(t_j\) gives the first factor \(\pm\Delta(t)\); antisymmetrizing their powers gives the other. Each single-variable quotient is negative on both cuts since \(k\) is odd. A compact interval of the negative cut already gives a strictly signed integral. Enlarging the truncations increases its absolute value, while the original determinant converges by absolute convergence of its entries. The case \(m=0\) just uses \(J=1\).

Consequently the density proportional to \(\Delta(x)J(x)\prod_i d\mu_1(x_i)\), with its constant sign removed, defines a probability measure on \((0,1)^k\). Its integral is nonzero and finite, equivalently the determinant of the \(k\) mixed moments with powers \(x^0,\ldots,x^{k-1}\) is nonzero (expand both determinants and integrate). Put
\[
                    \pi(t)=\mathbb E\prod_{i=1}^k(t-x_i).
\]
This is the monic degree-\(k\) polynomial orthogonal to \(1,\ldots,x^m\) in \(\mu_1\) and to \(1,\ldots,x^{m-1}\) in \(\mu_2\). Indeed, append the row \((1,t,\ldots,t^k)\) to the mixed moment matrix with the additional last column; expansion of its determinant divided by the mixed determinant gives the stated expectation. Integrating the last row against any of the indicated test functions duplicates an earlier row. All these moments are rational, hence \(\pi\) is rational. For \(0\le x\le1\),
\[
              |\pi(x)|<|\pi(-1)|=\mathbb E\prod_i(1+x_i).
\]
This follows from \(|x-x_i|<1+x_i\) and positivity of the probability measure.

## The polynomial identity

Reverse \(\pi\) to \(D(w)=w^k\pi(1/w)\). Let \(N_i\) be the polynomial of terms of \(D f^i\) of degree less than \(k\). Direct multiplication using the moments gives
\[
     D(w)f(w)^i-N_i(w)=w^k\int_0^1\frac{\pi(x)}{1-wx}\,d\mu_i(x).
\]
Orthogonality raises the orders to at least \(3m+2\) for \(i=1\) and \(3m+1\) for \(i=2\). For any triple in \(V_+\), \(DP+N_1Q+N_2R\) has degree at most \(3m+1\) and zero coefficients through that degree, since \(R(0)=0\). It vanishes identically. Also \(D(-1)=(-1)^k\pi(-1)>0\) and
\[
 N_i(-1)=(-1)^k\int_0^1\frac{\pi(-1)-\pi(x)}{1+x}\,d\mu_i(x)>0 .
\]
This proves the positive rational normal. For modular input one reduces the rational coefficient identities for \(Df^i-N_i\) at the fixed \(m\) and repeats the degree argument in \(\mathbb Z/p^2\mathbb Z\). The finitely many primes of the denominators and of the nonzero endpoint numerators can be omitted. This argument supplies no common prime bound when \(m\) grows with \(n\); the prime-mass proof takes the limits in the fixed-\(m\) order.

**Boundary of this argument.** The analogous two-measure construction for \(V_-\) has \(2m\) nodes. The determinant integrand then has opposite signs on the two cuts. At \(m=1\) even the inner alternant \(H(y)-H(x)\) changes sign on ordered nodes: \(H'\) is positive near zero and tends to \(-\infty\) as \(x\uparrow1\), since \(f'(x)\) diverges there. This refutes the positive-measure justification for that even case. The all-order lower-half determinant itself is open in this contribution.
