# Polynomial powers of two WZ endpoints

Let \(G=L(2,\chi_{-4})\) be real. For integers \(n\ge1,k\ge0\) the WZ endpoint \(R(n,k)=a/q\) is in lowest terms, \(q>0\). Fix a real slope \(\tau>0\) and a row ratio \(\lambda>1\). Take rows \(n_1=n,\ n_2=\lfloor\lambda n\rfloor\), columns \(k_i=\lfloor\tau n_i\rfloor\), and write \(R_i=R(n_i,k_i),\ e_i=|R_i-G|,\ T_i=q_i^2 e_i\). All logarithms are natural. Set
\[
 A=2[(\tau+2)\log(\tau+2)-\tau\log\tau-\log2],\qquad B=8\log2,\qquad C_n=8n-3s_2(n),
\]
where \(s_2(n)\) is the binary digit sum. PR #100 proves \(e_i>0\), \(v_2(R_i)=-1\), \(v_2(R_1-R_2)=C_n-1\) whenever \(n_1<n_2\), and \(\log q_i=O_\tau(n_i)\). [Endpoint formulas (2)–(6)](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/endpoints.md) · [Height bound (1)](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/height.md)

## 1. The half power of the row index separates every fixed bidegree

For \(k=\lfloor\tau n\rfloor\), the actual real error satisfies
\[
                  \log |R(n,k)-G|=-nA-\tfrac12\log n+O_\tau(1).       \tag{1}
\]
Indeed PR #100 places the error between \(U_n(k)/2\) and \(U_n(k)\), where
\[
 U_n(k)=\tfrac14\Gamma(n+1)^2\Gamma(2n+1)
                \left[\frac{\Gamma(k+1/2)}{\Gamma(k+2n+3/2)}\right]^2 .
\]
For \(k/n\) in a compact subset of \((0,\infty)\), Stirling's formula gives the leading term \(-nA(k/n)\), using the displayed definition with argument \(k/n\). The two numerator factorials and the remaining factorial contribute \(+\tfrac32\log n\) beyond their leading terms. The squared gamma ratio contributes \(-2\log n\). The rest is bounded on that compact set. The derivative of \(A\) is bounded near the fixed \(\tau\), so replacing \(k/n\) with \(\tau\) costs \(O_\tau(1)\). [NIST DLMF, (5.11.1)](https://dlmf.nist.gov/5.11.E1)

Fix nonnegative integers \(u,v\). No nonzero real polynomial \(F(X,Y)\) of bidegree at most \((u,v)\) vanishes at infinitely many of these endpoint pairs. Expand it around \((G,G)\). Each nonzero term with powers \(a,b\) has log absolute value
\[
               -A(a+\lambda b)n-\tfrac12(a+b)\log n+O_F(1).          \tag{2}
\]
The pair \((a+\lambda b,a+b)\) determines \(a,b\), since \(\lambda>1\). Of finitely many terms exactly one has the least such pair in lexicographic order. Every other term divided by that term tends to zero in absolute value, regardless of the error signs or the floors. This proves the assertion. Rational row ratios can have many ties in the first coordinate of (2). The second coordinate separates all of them.

## 2. The exact product of local forms

Take positive fixed degrees \(u,v\), put \(D=(u+1)(v+1)\), and form the \(D\)-component integer vector
\[
 \mathbf x=Q_{uv}(R_1^i R_2^j)_{0\le i\le u,\ 0\le j\le v},
 \qquad Q_{uv}=q_1^u q_2^v .
\]
For every prime there is a unit among the two extreme monomials of each primitive pair \((q_i,a_i)\) raised to its prescribed degree. Their product is a unit coordinate, so \(\mathbf x\) is primitive. Its maximum-coordinate height eventually equals \(Q_{uv}\), since \(R_i\to G\in(0,1)\). The endpoints on the first ray are distinct and bounded, hence \(q_1\to\infty\). Also \(\log Q_{uv}=O_{\tau,\lambda,u,v}(n)\). By (2), this sequence eventually leaves each fixed proper rational subspace.

Identify a polynomial with its coefficient linear form on these coordinates. At infinity use \((X-G)^i(Y-G)^j\) over all indicated pairs. The change from monomials is triangular with diagonal one. The absolute product of all real evaluations is
\[
                        T_1^{uD/2}T_2^{vD/2}.                         \tag{3}
\]
At 2, for total degree \(h=0,\ldots,u+v\), let \(l=\max(0,h-v)\), \(s=\min(u,h)\). Use the rows
\[
               X^lY^{h-l-j}(X-Y)^j,\qquad 0\le j\le s-l .
\]
Within degree \(h\) their largest powers of \(X\) are \(l,\ldots,s\), with coefficient one. These rational forms give a second basis. At the actual point each row has valuation \(u+v-h+jC_n\), including its factor \(Q_{uv}\).

The sum of the exponents \(j\) in this basis is
\[
 M=\sum_{b=1}^{\min(u,v)}(u-b+1)(v-b+1).
\]
In fact the rows with \(j\ge b\) span the subspace divisible by \((X-Y)^b\). They lie there, and division reduces the bidegree to \((u-b,v-b)\). Equivalently their number in degree \(h\) is \(\max(0,s-l+1-b)\), which is exactly the number of monomials of degree \(h-b\) with those reduced bounds. Summing the dimensions over \(b\) counts the exponents. This also proves that \(M\) is the greatest total **polynomial divisibility order along \(X=Y\)** for any basis of the rectangular polynomial space. Additional arithmetic relations at a particular dyadic value would be a separate source of divisibility.

Let \(\mathcal P_{uv}\) be the product of the \(D\) real and \(D\) dyadic absolute values. Summing \(u+v-h\) over all monomials gives \(D(u+v)/2\). Thus
\[
 \frac2D\log\mathcal P_{uv}
     =u\log T_1+v\log T_2-(u+v)\log2-\frac{2M}{D}C_n\log2 .          \tag{4}
\]
Only rational coefficients occur at 2. For \(u=v=1\), (4) gives the two-place product of PR #104. [Bilinear case, (1)](https://github.com/alephnan/CatalanTranscendence/blob/af445270c8a33571d294c07415d4848437553c9b/approaches/determinants/work/DET-proposal-alephnan-20261128-mixed-endpoints/proof.md)

## 3. Consequences for the actual reduced denominators

If \(G\) were algebraic, all coefficients of both bases would be algebraic at the required places. Schlickewei's Subspace Theorem applied with the same \(D\) independent forms at each of the two places would confine the solutions of \(\mathcal P_{uv}\le\|\mathbf x\|_\infty^{-\epsilon}\) to finitely many proper rational subspaces for each fixed \(\epsilon>0\). Equation (2) excludes this for an infinite sequence. In view of the upper bound on \(\log Q_{uv}\), any strictly negative lower limit of \(n^{-1}\log\mathcal P_{uv}\) would therefore prove the transcendence of the real \(G\). [Evertse, *The p-adic Subspace Theorem*, Theorem 1.1, Schlickewei's primitive-point formulation](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

In the symmetric case \(u=v=d\), \(2M/(dD)=(2d+1)/(3(d+1))\), increasing to \(2/3\). Since \(C_n\log2=Bn+O(\log n)\), (1) and (4) yield an all-degree implication
\[
 \boxed{\quad \liminf_{n\to\infty}\frac{\log(q_1q_2)}{n}
              <\frac{(1+\lambda)A}{2}+\frac B3
        \quad\Longrightarrow\quad G\text{ is transcendental}.\quad}    \tag{5}
\]
Choose one sufficiently large \(d\) after fixing a positive margin inside (5), before letting \(n\) vary. This justifies using the limiting coefficient with a strict inequality. Every use of the Subspace Theorem has fixed dimension.

At \(\tau=5/7,\lambda=5\) the right side is \(15.3932885026056\ldots\). If \(L=\exp(3A+B/3)\), then \(L^{21}=19^{342}/(5^{90}7^{252}2^{70})\) and \(4{,}844{,}179<L<4{,}844{,}180\) by integer multiplication. In particular the following condition on two explicit integers suffices.
\[
                q(n,\lfloor5n/7\rfloor)\ q(5n,\lfloor25n/7\rfloor)
                         \le 4{,}844{,}179^{\,n}
           \qquad\text{for infinitely many }n .                         \tag{6}
\]
The bilinear test gives \(3{,}051{,}642^n\) on the same pair. Condition (6) allows an additional factor exponential in \(n\). Its infinite occurrence is open.

Unequal degrees give a weighted test. For \(u\ge v\),
\[
 \frac{2M}{D}=\frac{v(3u-v+1)}{3(u+1)} .
\]
For example, at \(\lambda=5\), take \((u,v)=(5j,3j)\). Dividing (4) by \(j\) and taking the supremum over these fixed choices gives a second sufficient condition
\[
               \liminf_{n\to\infty}\frac{\log(q_1^5q_2^3)}{n}
                         <10A+\frac{6B}{5}.                             \tag{7}
\]
With equal per-row scalar excesses, meaning \(\log T_i/n_i\) have a common upper bound along the selected indices, the largest constant permitted by this diagonal-factor calculation is \(3B/(1+\sqrt{1+3\lambda})^2\). Here the word largest concerns this family of fixed bidegrees and rational dyadic bases using the polynomial diagonal alone. To see it, take \(r=u/v\ge1\). The limiting gain divided by \(u+\lambda v\) equals \(B(1-1/(3r))/(r+\lambda)\). The exact finite-degree ratio is strictly smaller and approaches this expression along multiples. Its maximum over real \(r\ge1\) occurs at \(r=(1+\sqrt{1+3\lambda})/3\), and rational ratios approach that maximum. For \(r\le1\) the corresponding function \(Br(1-r/3)/(r+\lambda)\) increases up to \(r=1\). At \(\lambda=5\), the optimum is \(3B/25=0.6654212933\ldots\). The criterion allows individual scalar Roth products to increase exponentially. As in (5), a fixed margin is required.

## 4. A three-endpoint construction covered by smaller tests

On the three rows \(n,5n,25n\) at the same fixed positive slope, write \(z_i=\log T_i\). In the eight multilinear coordinates the real triangular basis consists of products of \(X_i-G\). Use the following rational dyadic basis, grouped by total degree.
\[
 1;\quad X_3,\ X_1-X_3,\ X_2-X_3;\quad
 X_1X_2,\ X_2(X_1-X_3),\ X_1(X_2-X_3);\quad X_1X_2X_3 .
\]
These are independent by expansion in the monomials of each degree. The two occurrences of each earlier difference add \(2C_n+2C_{5n}\) to the sum of the monomial valuations. The two-place log product divided by four is therefore \(z_1+z_2+z_3-3Bn+O(\log n)\).

A fixed exponential saving of this triple implies, on an infinite subsequence, either a fixed negative linear bound for \(z_1\), or \(z_2+z_3<(3B-\epsilon)n\) for some \(\epsilon>0\). The first case gives the ordinary scalar Roth criterion. In the second case the pair of rows \(5n,25n\) already succeeds at bidegree \((4,4)\) because \(2M/(4D)=3/5\) and \(C_{5n}\log2=5Bn+O(\log n)\). This retires that particular eight-form test as a separate search for exponential savings. It makes no assertion about other choices of three rows, local forms or subexponential borderline behavior. [Roth, *Rational approximations to algebraic numbers*](https://www.cambridge.org/core/journals/mathematika/article/rational-approximations-to-algebraic-numbers/EFB89E2873019B246F004FAA06E05A7F)
