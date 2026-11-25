# Exact descent to small dilogarithms

Let \(D(z)=\Im\operatorname{Li}_2(z)+\log|z|\arg(1-z)\) denote the Bloch–Wigner dilogarithm. The last term vanishes at \(i\), and the absolutely convergent series gives \(D(i)=G=\beta(2)\). We use the principal power series for \(\operatorname{Li}_j\) at all the small arguments below. The six symmetries of \(D\), conjugation and its five-term identity are classical. [Zagier, *Polylogarithms, Dedekind zeta functions and the algebraic K-theory of fields*, §2, (4)–(5)](https://people.mpim-bonn.mpg.de/zagier/files/scanned/PolylogsDedekindZetaAndKTheory/fulltext.pdf)

## Theorem 1. Positive finite descent

For each integer \(R\ge2\) one can compute a finite set \(W_R\subset\mathbb Z[i]\) and positive dyadic rational numbers \(c_w\) such that
\[
 G=\sum_{w\in W_R}c_wD(1/w),\qquad
 R\le |w|<R^2+1,\quad \Re w\ge1,\quad\Im w\le-1 .
\]
There are at most \(2R^2\) distinct arguments. One power of two less than \(4\log_2 R\) clears all weights. Their total satisfies
\[
 \frac{G R}{2(1+\log R)}
 \ \le\sum_w c_w\ \le\frac{2G(R^2+1)^2}{\log R}.
\]
The lower bound also holds with the sum of absolute coefficients for **any** finite real-coefficient identity expressing \(G\) as a sum of Bloch–Wigner values at points of modulus at most \(1/R\).

**Proof.** Start with \(w=1-i\), of weight one; \(D(1/(1-i))=D(i)\). The five-term identity with both arguments \(z\) and the six symmetries give
\[
 D(z)=D\!\left(\frac{z}{1+z}\right)+\tfrac12D(z^2).
\]
For \(|w|<R\), replace \(w\) of weight \(c\) by \(w+1\) of weight \(c\) and \(w^2\) of weight \(c/2\). The imaginary part of \(w^2\) is negative. If its real part is less than one, replace it by \(1-\overline{w^2}\). For any \(v\) in the lower half-plane, \(D(1/(1-\bar v))=D(1/v)\) by conjugation and \(D(z/(z-1))=-D(z)\). This step restores the positive real part of the integer denominator. Its modulus can only increase since \(\Re v\le0\).

Both children increase the squared modulus strictly, and no internal denominator has modulus \(R\) or more. Process the finitely many possible internal Gaussian integers in increasing squared modulus, adding weights when paths meet. Each child has modulus less than \(R^2+1\). The interior quadrant contains fewer than \(R^2\) Gaussian integers, hence at most \(2R^2\) terminal denominators occur. Before a path's \(k\)-th squaring its modulus is at least \((\sqrt2)^{2^{k-1}}\), and is still below \(R\). Thus \(2^k<4\log_2 R\). Along a path only squaring halves the weight, so the maximum such power of two clears the common denominator. For example the first split gives \(2G=D(i/2)+2D((2+i)/5)\), where the normalized arguments are equivalent by the symmetries above.

For \(s=|z|\le1/2\) the series gives \(|\operatorname{Li}_2(z)|\le2s\) and \(|\arg(1-z)|\le|\log(1-z)|\le2s\). Hence \(|D(z)|\le2s(1+\log(1/s))\). The bound increases with \(s\) on \((0,1)\), which proves the lower bound on total weight. For every terminal \(z=1/w\), write \(y=\Im z\ge|w|^{-2}\). The integral \(\operatorname{Li}_2(z)=-\int_0^1\log(1-tz)\,dt/t\) has positive imaginary part. Also \(-\arg(1-z)\ge\arctan y\ge y/2\). Thus each value is at least \(\log R/[2(R^2+1)^2]\). Positivity gives the other inequality. ∎

## Theorem 2. A rational G-function taking the value \(G\) at \(1/R\)

There is an explicit nonconstant transcendental G-function \(H_R(T)\in\mathbb Q[[T]]\), of radius at least one, with \(H_R(0)=0\) and \(H_R(1/R)=G\). It uses classical dilogarithms and products of two logarithms. At that evaluation **every individual power-series argument** has modulus at most \(1/R\), including the logarithms accounting for \(\log|z|\). The total number of distinct arguments is \(O(R^2)\). The rational arguments have reduced denominator at most \(R(R^2+1)^2\), and the nonreal arguments are \(1/w,1/\bar w\) from Theorem 1.

For \(w\in W_R\) put \(N=|w|^2,\ e=\lfloor\log_2 N\rfloor,\ j=\lfloor RN/2^e\rfloor\), so \(R\le j<2R\), and put \(v=(RN-j2^e)/(RN)\in[0,1/R)\). For \(L_1(z)=-\log(1-z)\), define
\[
 B_{N,R}(T)
 = e\sum_{k=R+1}^{2R}L_1(RT/k)
   +\sum_{k=R+1}^{j}L_1(RT/k)+L_1(RTv).
\]
Empty sums and \(L_1(0)\) contribute zero. Telescoping gives
\[
 B_{N,R}(1/R)= e\log2+\log(j/R)+\log(RN/(j2^e))=\log N .
\]
For \(j=1,2\) write \(I_{j,w}(T)=(\operatorname{Li}_j(RT/w)-\operatorname{Li}_j(RT/\bar w))/(2i)\), with \(\operatorname{Li}_1=L_1\). Then
\[
 H_R(T)=\sum_{w\in W_R}c_w\left(I_{2,w}(T)+\tfrac12B_{|w|^2,R}(T)I_{1,w}(T)\right).
\]
Indeed \(\log|1/w|=-\frac12\log N\) and \(\arg(1-1/w)=-\Im L_1(1/w)\). Conjugation fixes the Taylor coefficients of each \(I_{j,w}\) in \(\mathbb Q(i)\), so they are rational. There are \(R\) universal logarithm arguments and at most one additional real argument per norm. The denominators follow from the construction. With \(R\) fixed, all argument slopes have modulus at most one. Their denominators and those of the weights are fixed. A geometric factor times \(\operatorname{lcm}(1,\ldots,k)^2\) clears the coefficients through order \(k\) of each dilogarithm and of each product of two logarithms. The functions are holonomic by their elementary differential equations and the product rule on finite systems. This verifies the G-function conditions, including exponential coefficient and denominator bounds.

To verify functional transcendence, consider any branch at any point of the Riemann sphere. A logarithm of a linear function grows at most logarithmically on a fixed punctured sector; continuations add constants. For the dilogarithm the differential \(d\operatorname{Li}_2(aT)=-\log(1-aT)\,dT/T\) gives at most squared-logarithmic growth on such a sector, including at zero and infinity on continued branches. Products have the same bound. If \(H_R\) were algebraic, on its compact normalized curve a pole of any positive order would violate this bound in a local parameter after finite ramification. A holomorphic function on a connected compact curve is constant. This contradicts \(H_R(0)=0<G=H_R(1/R)\). ∎

## What a specialization theorem would still have to prove

For each fixed \(R\) and positive integer \(d\), \(1,H_R,\ldots,H_R^d\) are linearly independent over \(\mathbb Q(T)\). They are rational-coefficient G-functions. Theorem 15.1.3 of Calegari–Dimitrov–Tang, stating the Chudnovskys' specialization theorem, therefore gives an effectively computable threshold \(N_0(R,d)\) beyond which \(1,H_R(1/b),\ldots,H_R(1/b)^d\) are linearly independent over \(\mathbb Q\), for integers \(b>N_0(R,d)\). [Calegari–Dimitrov–Tang, §15.1, Theorem 15.1.3](https://math.uchicago.edu/~fcale/papers/L2chi.pdf)

**Conditional.** An estimate yielding \(R>N_0(R,d)\) for at least one \(R\) for each \(d\), or a direct nonexceptionality test at those particular \(b=R\), would prove transcendence of the actual \(G\). The function, its singular points and its differential system change with \(R\). The fixed-system theorem gives no bound on this diagonal. At a fixed \(R\) it does give a finite set of exceptional denominators for every bounded degree. The separate fixed-numerator and one-argument restrictions are in [the arithmetic analysis](symbols.md).
