# A jet rank bound independent of the positions of the active parameter powers

Let \(I\subset\{0,\dots,n\}\) have cardinality \(r\ge1\), let \(m\ge1\), and set \(Y(z)=(z-1)/(z+1)\). Put
\[
 s=r(m+1),\qquad D=r\binom{m+2}{2},\qquad
 T=\left\lceil D(D-1)+(D-1)m/2\right\rceil .
\]

**Lemma 3.** The first \(T+1\) Taylor coefficients at \(z=0\) distinguish every \(\mathbb C\)-linear combination of
\[
       Y(z)^i F(z)^a,\qquad i\in I,\ 0\le a\le m .
\]
The corresponding matrix has an \(s\)-row minor with nonzero integer numerator \(\Delta\), after a single common clearing of the rows, for which
\[
 \log |\Delta| \ll s(T+1)\log(2+n+m).                                    \tag{4}
\]
The constant is absolute. For every prime \(p>2T+3\) coprime to this integer, the matrix of the first \(T+1\) coefficients is injective on the \(s\) input coordinates over \(\mathbb Z/p^k\), for every \(k\ge1\). The bound (4) involves \(\log n\). The bound on the needed number of jets is independent of \(n\).

**Analytic zero estimate.** Let \(\theta=z\,d/dz\) and \(J(z)=\sum_{k\ge0}(-z)^k/(2k+1)\). Coefficient comparison gives
\[
 \theta F=(J-F)/2,\qquad
 \theta J=(1/(1+z)-J)/2,\qquad
 \theta Y/Y=2z/(z^2-1).
\]
For each \(i\) use the entire triangular block of functions \(Y^i F^aJ^b\) for \(a+b\le m\). With all \(i\in I\) these form a solution \(v\) of a \(D\)-dimensional homogeneous linear system \(\theta v=A(z)v\). All entries of \(A\) have common denominator \(d(z)=2(z^2-1)\), a unit at zero, and numerators of degree at most two. These degree bounds are independent of the parameter exponents \(i\); the integer coefficients may depend on them. Functional transcendence of \(F\) over \(\mathbb C(z)\) implies that the indicated \(s\) functions without \(J\) are linearly independent over constants, since the powers \(Y^i\) are independent in \(\mathbb C(Y)\) as a vector space over \(\mathbb C\). For example \(\sqrt z F(z)=(\pi/4)\log z+O(1)\) along the positive real ray, by the arctangent integral. An algebraic function of \(z\) has a convergent Puiseux expansion at infinity, incompatible with this nonzero logarithmic term. [Earlier derivation of functional transcendence, PR #53, factor profiles](https://github.com/alephnan/CatalanTranscendence/blob/5b2d875d6c4d06e2c50cdc79e85bfe39ca6da502/approaches/periods/work/PER-proposal-alephnan-20261124-free-taylor-jets/factor-profiles.md)

For a nonzero tested function \(L_0v\) choose its constant row \(L_0\). Recursively set \(L_{j+1}=\theta L_j+L_j A\), so \(L_jv=\theta^j(L_0v)\). The row \(d^jL_j\) is polynomial of degree at most \(2j\), by the quotient rule. Let \(\ell\le D\) be the number of independent consecutive rows starting from zero, over \(\mathbb C(z)\). At their first dependence \(L_\ell\) lies in their span, which is stable under the row connection. Write \(L\) for the matrix of rows \(L_0,\ldots,L_{\ell-1}\). An \(\ell\)-column minor \(U\) of \(L\) is nonzero, with a polynomial numerator of degree at most \(\sum_{j<\ell}2j=\ell(\ell-1)\) and denominator a unit at zero. In particular along small positive \(z\), \(|U(z)|\gg z^{\ell(\ell-1)}\), allowing constants depending on the tested row, exponents and degree.

An explicit fundamental matrix \(B\) controls what this implies for the particular analytic solution. On a sector with fixed square root and logarithm about zero, set \(h=z^{-1/2}\) and introduce arbitrary constants \(c,e\):
\[
 J_{c,e}=J+ch,\qquad F_{c,e}=F+h(e+\tfrac12c\log z).
\]
These satisfy the same two differential identities as \(J,F\). For one \(i\)-block take as columns the coefficients in the constant monomials \(e^a c^b\) of \(Y^i F_{c,e}^\alpha J_{c,e}^\beta\), for all \(\alpha+\beta\le m\). These columns form an invertible solution matrix. Indeed, up to multiplication by the unit \(Y^i\), this is the linear action on polynomials of degree at most \(m\) induced by an invertible affine substitution in two variables. The inverse affine map sends \(c\) to \(h^{-1}(J_{c,e}-J)\), and \(e\) to \(h^{-1}(F_{c,e}-F)-\tfrac12h^{-1}\log z\,(J_{c,e}-J)\), when expressing \(c,e\) in terms of the two coordinates. Its entries stay bounded on the positive ray, since \(h^{-1}\log z\to0\). Thus the direct sum matrix \(B\) has bounded inverse as \(z\downarrow0\), and every entry of \(B\) is \(O(z^{-m/2}(1+|\log z|)^m)\). Fixed constant changes of columns preserve both estimates. The original \(v\) is obtained by summing the constant columns of the blocks, and can be chosen as one column after an invertible constant change.

Now \(L=(LB)B^{-1}\). Cauchy–Binet and boundedness of \(B^{-1}\) imply that the largest absolute \(\ell\)-column minor of \(LB\) is \(\gg z^{\ell(\ell-1)}\). The columns of \(LB\) are the first \(\ell\) Euler derivatives of scalar solutions \(L_0B_j\) of one order-\(\ell\) homogeneous differential equation, given by the relation for \(L_\ell\). At an ordinary point in the punctured sector its solution space has dimension \(\ell\). Since \(LB\) has rank \(\ell\), the columns span the scalar solution space over constants. Any nonzero solution \(L_0v\) can therefore be completed with columns to a basis, and every \(\ell\)-minor is a constant multiple of that basis Wronskian. In particular this last Wronskian also has absolute value \(\gg z^{\ell(\ell-1)}\), with a fixed constant for the chosen row.

If \(k=\operatorname{ord}_0 L_0v\), its Euler derivatives are \(O(z^k)\); its Wronskian column has this same bound. The other columns have entries \(O(z^{-m/2}(1+|\log z|)^m)\) because every \(L_j\) is bounded at zero. This forces
\[
 k\le \ell(\ell-1)+(\ell-1)m/2\le T .
\]
Thus no nonzero tested combination can have its first \(T+1\) coefficients vanish. This cyclic-row calculation supplies the uniformity in the actual exponents. General multiplicity estimates for differential systems use related ideas, and the explicit calculation here fixes every growth and pole bound used in this package. [Fischler, *Shidlovsky's multiplicity estimate and irrationality of zeta values*, §2](https://doi.org/10.1017/S1446788717000386)

**Integer minor.** The power series of \(Y^i\) is integral at all primes. For the first \(T+1\) coefficients of each \(F^a\), one common odd clearing is
\[
 d_T=\prod_{h=1}^{\min(m,T)}
       \operatorname{lcm}\{1,3,\dots,2\lfloor T/h\rfloor+1\}^{\,2}.
\]
In a product of positive Taylor indices of sum at most \(T\), the \(h\)-th largest index is at most \(T/h\). This proves sufficiency of the clearing. The elementary Chebyshev bound \(\log\operatorname{lcm}(1,\dots,x)=O(x)\) gives \(\log d_T=O((T+1)(1+\log(m+1)))\). An absolute bound follows also from \(\operatorname{lcm}(1,\dots,2b)/\operatorname{lcm}(1,\dots,b)\mid\binom{2b}b\) and iteration at powers of two. [Related Taylor row clearing, PR #59](https://github.com/alephnan/CatalanTranscendence/blob/18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29/approaches/periods/work/PER-proposal-alephnan-20261125-short-lifts/sparse-lifts.md)

On the circle of radius \(1/[4(n+m+1)]\), the geometric bounds \(|F(z)|\le1/(1-|z|)\) and \(|Y(z)|\le(1+|z|)/(1-|z|)\) make the tested monomials bounded by an absolute constant. Cauchy's estimate then bounds the absolute values of these coefficients by \(O(1)[4(n+m+1)]^T\). Clear the matrix by \(d_T\) and choose a nonzero \(s\)-row minor from its rank. Its integer determinant \(\Delta\) satisfies (4) by Hadamard's inequality, since \(r\le n+1\). The only primes in \(d_T\) are at most \(2T+1\). A prime outside them and \(\Delta\) preserves the chosen unit minor over every \(\mathbb Z/p^k\). This proves the final claim.
