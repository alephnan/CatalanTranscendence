# Prime factors after evaluation at one

Use the [full primitive integral solution](prime-filtration.md) and put
\[
 d_n=\gcd(A(1),B(1),C(1))>0,\qquad
 P_n(X)=a_n+b_nX+c_nX^2=\pm\frac{A(1)+B(1)X+C(1)X^2}{d_n}.
\]
Choose positive leading sign and write \(H_n=|a_n|+|b_n|+|c_n|\). For \(k=2,4\) define
\[
 E_{k,n}=\sum_{3\le p\le2n+1\atop p\ {\rm prime}}
             \min(k,v_p(d_n))\log p .
 \tag{10}
\]
This counts only cancellation at the odd primes that contribute to the logarithmic bound. A large dyadic part of \(d_n\) costs nothing in (10).

**Theorem 2.** On indices with \(c_n\ne0\),
\[
                 \log H_n\ge \log |c_n|\ge 8n-E_{4,n}-o(n).              \tag{11}
\]
On indices with \(b_n\ne0\), likewise \(\log H_n\ge4n-E_{2,n}-o(n)\). To prove these statements apply (2) at \(z=1\) and divide by the full gcd. In particular \(v_p(c_n)\ge\max(0,4-v_p(d_n))\) on the prime window, and similarly for \(b_n\). The prime number theorem gives \(\sum_{p\le2n+1}\log p=2n+o(n)\), while the primes below \(x_n=n/(\log(n+2))^{1/3}\) have logarithmic mass \(o(n)\). [Prime number theorem, DLMF (25.16.3)](https://dlmf.nist.gov/25.16.E3)

In the shifted family the archimedean theorem gives
\[
 \frac{\log(|P_n(G)|/H_n)}n\longrightarrow-2\Lambda,\quad
 \Lambda=\frac94\log3-\frac34\log\bigl(27(\sqrt[3]2-1)^3\bigr)
                =3.031599033741114\ldots .
\]
The exact primitive score satisfies \(n^{-1}\log(H_n|P_n(G)|)=2(n^{-1}\log H_n-\Lambda)+o(1)\). A constant \(P_n\) would have \(|P_n(G)|/H_n=1\), so every sufficiently late index with \(c_n=0\) has \(b_n\ne0\). [PR #95 at the reviewed revision, equations (25)–(26) and (31)–(32)](https://github.com/alephnan/CatalanTranscendence/blob/8f99afcdfd32b2a2a2ed98eee70ab4a94c006bc8/approaches/periods/work/PER-proposal-alephnan-20261128-hermite-arithmetic/dual.md)

Thus any subsequence of quadratic specializations along which \(H_n|P_n(G)|\to0\) must pay
\[
       \liminf E_{4,n}/n\ \ge\ 8-\Lambda=4.96840096625\ldots .
 \tag{12}
\]
For a linear specialization the necessary loss is \(\liminf E_{2,n}/n\ge4-\Lambda=0.96840096625\ldots\). PR #95's direct transcendence criterion is \(\liminf \log H_n/n<2\Lambda/3\). A quadratic subsequence a fixed margin below this height cutoff must have \(E_{4,n}/n\) a fixed margin above \(8-2\Lambda/3=5.97893397750\ldots\); the linear version replaces 8 by 4 and \(E_4\) by \(E_2\). These estimates are necessary conditions. An upper bound on the actual primitive height needs control of the other prime factors and the sizes of the specialized integers as well.

An eventual bound for \(E_{4,n}/n\) strictly below (12) on quadratic indices, and the respective bound on linear indices, would instead retire the coefficient-norm test for the entire shifted family. The finite example \(n=11,\ p=19\) illustrates why the gcd matters. In the full integer triple the three evaluations have valuations \((1,2,4)\), so the primitive valuations are \((0,1,3)\). [Exact certificate](certificate.json)

The required size of the cancellation can be stated using ordinary prime divisibility. Along the quadratic subsequence of (12),
\[
 \liminf \frac1n\sum_{3\le p\le2n+1,\ p\mid d_n}\log p\ \ge 2-\Lambda/4,
 \qquad
 \liminf \frac1n\sum_{3\le p\le2n+1,\ p^3\mid d_n}\log p\ \ge 2-\Lambda/2 .
 \tag{15}
\]
Both sums run over primes. Indeed \(\min(4,v)\le4\mathbf1_{v\ge1}\) and \(\min(4,v)\le2+2\mathbf1_{v\ge3}\). Thus a successful quadratic subsequence needs ordinary prime divisors of at least \(62.1\%\) of the available logarithmic mass, and cubed divisors of at least \(24.2\%\). An upper bound on the mass of cubed divisors alone could settle this obstruction on quadratic indices.


## Two index rays where the odd prime survives specialization

**Theorem 3.** Let \(p\ge7\) be prime, \(h=(p-1)/2\), \(\epsilon=(-1)^h\). At \(n=h\) the primitive valuations are \(v_p(a_n)=0,\ v_p(b_n)=2,\ v_p(c_n)\ge6\), where \(v_p(0)=+\infty\). At \(n=p-1,\ p\ne31\), they are exactly \((0,2,4)\). At these latter indices there is a unit \(\lambda\in\mathbb Z_{(p)}^\times\) such that
\[
            (a_n,\ b_n/p^2,\ c_n/p^4)
                    \equiv \lambda\,(-9,\ 9\epsilon,\ 1)\pmod{p^2}.       \tag{13}
\]
The quadratic \(P_{p-1}\) is irreducible over \(\mathbb Q\) whenever \((13/p)=-1\) and \(p\ne31\).

**Proof.** In both cases \(n<p\le2n+1\) and \(p^2>6n+1\). By Theorem 1, \(B_*=B/p^2,\ C_*=C/p^4\) have integer coefficients. Modulo \(p^2\) the scaled function \(p^2F\) is \(X=\epsilon z^hF(z^p)\) through degree \(3n\). Thus \(A+B_*X+C_*X^2=0\) there modulo \(p^2\), and some coefficient of \(A\) is a \(p\)-unit by joint primitivity.

At \(n=h\), the rows \(2h+1,\ldots,3h\) successively contain just one coefficient of \(C_*\) with nonzero index. The next \(X\) term begins at \(h+p=3h+1\), and \(C_*(0)=0\). All these coefficients vanish modulo \(p^2\). Rows \(h+1,\ldots,2h\) then make the positive-index coefficients of \(B_*\) zero there. What remains is \(A=-\epsilon B_*(0)z^h\bmod p^2\), so \(A(1)\) is a unit. Dividing the three values by \(d_n\) preserves the asserted valuations.

At \(n=p-1\), group powers \(r,r+p,r+2p\) by \(0\le r<p\), retaining the available rows through \(3p-3\). Every group has the single \(A_r\) and \(B_{*,(r-h)\bmod p}\). For \(r\le p-2\) it also has \(C_{*,r+1}\). In these three columns the first \(p-2\) groups have three rows. Their matrices for \(r<h\) and \(h\le r\le p-3\) are respectively
\[
 \begin{pmatrix}1&0&0\\0&\epsilon&1\\0&-\epsilon/9&-2/9\end{pmatrix},
 \qquad
 \begin{pmatrix}1&\epsilon&0\\0&-\epsilon/9&1\\0&\epsilon/25&-2/9\end{pmatrix}.
\]
Their determinants are \(-\epsilon/9\) and \(-31\epsilon/2025\). For \(r=p-1\) there are two rows with no \(C_*\) and the \(A,B_*\) block has determinant \(-\epsilon/9\). Thus only the \(r=p-2\) group survives. Its two rows are the first two of the second matrix, with kernel \((-9,9\epsilon,1)\). Since some \(A\) coefficient is a unit, its scalar is a unit. Again \(A(1)\) is a unit, and taking the full specialization gcd only changes that scalar by a unit. This proves (13), including exact degree two.

The integral-at-\(p\) quadratic \(P_n(Y/p^2)\) divided by its leading unit reduces to \(Y^2+9\epsilon Y-9\), of discriminant \(117=9\cdot13\). If \((13/p)=-1\), this reduction is irreducible. A rational root of the characteristic-zero quadratic would be \(p\)-integral by monicity after unit scaling and would give a root modulo \(p\). The contradiction proves the assertion. Quadratic reciprocity and the prime number theorem in the fixed progressions modulo 13 show that the admissible inert primes have relative density \(1/2\) among all primes. Thus there are infinitely many actual irreducible quadratic specializations. [Quadratic reciprocity, DLMF (27.9.3)](https://dlmf.nist.gov/27.9.E3) · [Kedlaya, fixed-modulus prime number theorem, Theorem 5](https://kskedlaya.org/18.785/dirichlet.pdf)

For these inert-prime indices let \(\beta_n\) be a root of \(P_n\) closest to \(G\) in the complex plane. Then
\[
               \limsup_{p\to\infty,\ (13/p)=-1}
                    \frac{\log|\beta_{p-1}-G|}{p-1}\le-\Lambda .           \tag{14}
\]
Indeed for any complex root \(y\), if \(\delta\) is the smaller of 1 and the nearest-root distance then \(|G-y|/(1+|y|)\ge\delta/(2+|G|)\). The coefficient norm of a quadratic of leading coefficient \(c\) and roots \(y_1,y_2\) is at most \(|c|(1+|y_1|)(1+|y_2|)\). Consequently \(\delta^2/(2+|G|)^2\le |P_n(G)|/H_n\). Use PR #95's limit and nonvanishing to obtain (14) and infinitely many distinct approximants. This is a distance rate in the construction index. The unresolved height of these algebraic numbers prevents an inference about the degree of \(G\) from (14) alone.
