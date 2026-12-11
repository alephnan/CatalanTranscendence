# How many centered powers must the leading column occupy?

**Rate.** Take \(m=2\cdot3^{j-1}\to\infty,\ n=m^4,\ M=m^3,\ R=m^2\). Use the integral form and raw residue of the [height comparison](height.md). Let \(A(y)=[X^m]P(y,X)\), \(I=\{i:[y^i]A\ne0\}\), and \(s=|I|\). Its constant term is 1 modulo 5. If \(s/M\to\theta\in[0,1)\), we prove
\[
 \liminf\frac{\log H}{R}\ \ge\ 4(1-\theta+\theta\log\theta),            \tag{6}
\]
with \(0\log0=0\). For instance at \(\theta=0,1/2,3/4\) the lower rates are \(4,\ 2-2\log2,\ 1+3\log(3/4)\). Each is strictly positive. Hence any sequence achieving the proposed \(\log H=o(R)\) on this profile must have \(\liminf s/M\ge1\). All lower powers of \(X\) can use every centered power of \(y\). The proof only needs \(A\ne0\). The exact lift \((1+y)^M S_j\) has \(s=M+1\) and logarithmic height asymptotic to \(M\log2\).

## A finite consequence of the leading pole

Fix an odd prime \(p\) with \(p^2>2M\) and put \(\ell=(p-1)/2,\ L_p=M-m\ell\). If \(L_p>0\), the true contact implies
\[
 A(u-1)=0\pmod{(p^2,u^{L_p})}
 \quad\text{in }\mathbb Z[u].                                           \tag{7}
\]
Indeed \(p^2 f\) is integral at \(p\) through degree \(M-1\). Modulo \(p^2\) its first nonzero term is a unit times \(u^\ell\), by the explicit squared odd denominator and the unit linear substitution. Multiply the contact by \(p^{2m}\). Every lower \(X\)-column disappears modulo \(p^2\), and the \(m\)th column is multiplied by \(u^{m\ell}\) times a unit. This proves (7). This argument also covers \(L_p>\ell\), beyond the first band used for the partial derivatives in the other proof.

Let \(t_p=\lfloor L_p/p\rfloor-1\) and use primes for which \(t_p\ge1\). In \((\mathbb Z/p^2)[y]\), \((1+y)^p=(1+y^p)+pB(y)\). Raising to power \(t_p+1\) gives divisibility by \((1+y^p)^{t_p}\) in that ring. Since \(p(t_p+1)\le L_p\), (7) gives the same divisibility for \(A\). Write \(A=\sum_{r=0}^{p-1}y^r C_r(y^p)\). Uniqueness of the residue-class decomposition shows that every \(C_r\) is divisible by \((1+Z)^{t_p}\) modulo \(p^2\).

Write \(a_i=[y^i]A\) and \(N_{p,r}=|\{i\in I:i\equiv r\bmod p\}|\). Say an entry \(i\in I\) is isolated for \(p\) if no other element of \(I\) is congruent to it modulo \(p^2\). If \(p^2\nmid a_i\) and \(i\) is isolated, then \(N_{p,r}\ge t_p+1\) for \(r=i\bmod p\). Otherwise apply to \(C_r(Z)\) the operator
\[
 \prod_{\substack{l\in I,\ l\equiv r\bmod p\\ l\ne i}}
 \left(Z\frac{d}{dZ}-\frac{l-r}{p}\right)
\]
and evaluate at \(-1\). Its order is less than \(t_p\), so it gives zero modulo \(p^2\). The only surviving term is \(\pm a_i\prod_{l\ne i,\ l\equiv r\bmod p}\big((i-l)/p\big)\), with each difference quotient a \(p\)-unit. This gives a contradiction.

## Combining the prime classes

Set \(R=m^2\) as above, and fix \(0<\alpha<\beta<2(1-\theta)\). Let the primes in \(\alpha R<p\le\beta R\) number \(Q\asymp R/\log R\). The square cutoff and \(t_p\ge1\) hold eventually. Let \(b_p\) count entries \(a_i\) divisible by \(p^2\), and \(c_p\) count nonisolated indices. Put \(V_p=\sum_{r\bmod p}(N_{p,r}-s/p)^2\). The preceding bound on each class containing a good index gives
\[
 b_p\ \ge\ s\left(1-\frac{s}{p(t_p+1)}\right)-c_p-\frac{V_p}{t_p+1}.
                                                                            \tag{8}
\]

First, \(\sum_p c_p=o(sQ)\). A collision has \(|i-i'|=hp^2\) with one of the finitely many \(1\le h\le\alpha^{-2}\). For fixed \(h\) let \(F_h=\sum_p\mathbf1_{\{hp^2\}}\) on \(\mathbb Z\). By Cauchy–Schwarz the number of positive-shift pairs is at most \(\sqrt{s}\,\|\mathbf1_I*F_h\|_2\). The squared norm is at most \(sQ+O(s^2 D_n)\), where \(D_n=\max_{d\le n}\tau(d)=n^{o(1)}\) and here \(d\ge1\). For a fixed nonzero difference \(d=i-i'\), the equation \(h(p-q)(p+q)=d\) admits \(O(\tau(|d|))\) ordered pairs of primes. The zero difference contributes exactly \(sQ\). The divisor estimate follows from the product formula for \(\tau\), bounding \(e+1\) by \(p^{\epsilon e}\) for all but finitely many primes and using a fixed constant for each remaining prime. Thus the count is \(O(s\sqrt{Q+sD_n})=o(sQ)\) since \(s=O(n^{3/4})\) and \(Q\asymp\sqrt n/\log n\). Count each endpoint of a collision and sum over \(h\).

Second, \(\sum_p pV_p=O_{\beta}(ns)\). Put \(D(x)=\sum_{l\in I}\exp(2\pi\mathrm{i}\,l x)\). Discrete Fourier orthogonality gives \(pV_p=\sum_{h=1}^{p-1}|D(h/p)|^2\). These circle points are separated by \(1/(\beta R)^2\). On disjoint arcs of length \(\Delta\asymp_{\beta}1/n\) about them, each point value of \(|D|^2\) is at most its arc average plus the integral of \(|(|D|^2)'|\) on that arc. Summing and using Parseval and Cauchy–Schwarz gives \((\Delta^{-1}+4\pi n)s\), as asserted.

Finally \(s\log H\ge\sum_{p}2b_p\log p\) by integer divisibility of the nonzero \(a_i\). Multiply (8) by \(2\log p\) and sum. The collision term is \(o(sR)\). Since \(t_p+1\asymp_{\alpha,\beta}m\), the variance term is \(O_{\alpha,\beta}(s m\log n)=o(sR)\). Uniformly on this prime interval,
\[
 p(t_p+1)=M\big(1-p/(2R)\big)+O(m^2).
\]
The prime number theorem and partial summation therefore give
\[
 \liminf\frac{\log H}{R}\ \ge\
 2\int_\alpha^\beta \left(1-\frac{\theta}{1-x/2}\right)\,dx .
\]
Let the fixed interval exhaust \((0,2(1-\theta))\). The integral gives (6), including \(\theta=0\). If a sequence at the target height had a subsequence with \(s/M\le1-\epsilon\), extract a further convergent support ratio and apply (6). [Prime number theorem](https://dlmf.nist.gov/27.2.E3)

The archived [integer-layer theorem](../PER-proposal-alephnan-20261125-endpoint-quotient/integer-layers.md) imposes a common sparse support on all positive powers of \(X\) for its moving-degree estimate. The finite pole calculation here belongs to that arithmetic tradition. The prime-class count above tests the single top column even when every lower column is dense. The bound permits a full-density top column at the requested height.
