# An exact determinant at fixed total degree

Let \(a\ge b\ge2\) be integers and \(m=a+b\). For a shape \((u,v)\) of total \(m\) set
\[
 Q_{u,v}(x)=\sum_{k=0}^m c_kx^k,\qquad
 c_k=(-1)^k\binom mk\binom{k+u-1/2}{u}\binom{k+v-1/2}{v}.
\]
Write \(d\mu_1(x)=dx/(2\sqrt{x})\), \(d\mu_2(x)=-\log x\,dx/(4\sqrt{x})\) on \(0<x<1\). Their moments are \((2j+1)^{-s}\) at weight \(s=1,2\). Define the polynomial of the second kind
\[
 S_{s;u,v}(z)=\int_0^1\frac{Q_{u,v}(z)-Q_{u,v}(x)}{z-x}\,d\mu_s(x).
\]
The three rational entries used for the Catalan approximants are \(B=Q(-1)>0\), \(A_1=-S_1(-1)\), \(A_2=-S_2(-1)\). In particular \(A_2/B\) is the actual approximation to \(G=\beta(2)\), and \(A_1/B\) is the approximation to \(\beta(1)=\pi/4\). The signs follow from \(1+x=-(z-x)\) at \(z=-1\). These definitions specialize those in [PR #62 at the submitted revision](https://github.com/alephnan/CatalanTranscendence/blob/b8f95118090fa3b7cd072e4b0402d2b24a2580f2/approaches/periods/work/PER-proposal-alephnan-20261125-simultaneous-forms/construction.md).

**Theorem 1.** Take the rows \((Q(z),S_1(z),S_2(z))\) for the three consecutive shapes \((a,b),(a+1,b-1),(a+2,b-2)\) in this order. For every complex \(z\) their determinant is the same negative rational number
\[
 D_{a,b}=
 -\frac{2\,4^m\binom{2a}{a}\binom{2b-4}{b-2}}{\binom{2m}{m}^{\,2}}\,
 \frac{(a-b+1)(a-b+2)(a-b+3)}
 {(a+1)^2(a+2)b(b-1)^2}.                                             \tag{1}
\]
It is also the determinant of the three raw rows \((B,A_1,A_2)\), since at \(z=-1\) two columns change sign. At the balanced index \(a=b=n\) this simplifies to
\[
 D_{n,n}=
 \frac{-3}{(n-1)(n+1)^2(n+2)(2n-3)(2n-1)}
 \left(\frac{4^n\binom{2n}{n}}{\binom{4n}{2n}}\right)^2.              \tag{2}
\]

**Proof.** For every shape \((u,v)\) let \(M(t)=\int_0^1x^{t-1}Q(x)\,dx\) for \(\Re t>0\). Its partial fractions give the rational continuation
\[
 M(t)=\sum_{k=0}^m\frac{c_k}{t+k}
 =\frac{(-1)^m m!}{u!v!}
   \frac{\prod_{j=0}^{u-1}(t-1/2-j)\prod_{j=0}^{v-1}(t-1/2-j)}
   {\prod_{k=0}^m(t+k)} .                                             \tag{3}
\]
The equality follows by taking each residue at \(t=-k\); both sides vanish at infinity. Thus the moments \(L_{1,j}=\int x^jQ\,d\mu_1=M(j+1/2)/2\) vanish for \(j<u\), and \(L_{2,j}=\int x^jQ\,d\mu_2=-M'(j+1/2)/4\) vanish for \(j<v\). When \(u=v\), the moment \(L_{2,v}\) need not come from a simple zero. We use that evaluation only at the strictly unbalanced last shape below.

For \(|z|>1\) subtract \(Q(z)\int d\mu_s(x)/(z-x)\) from column \(s+1\). The entries in the resulting column are
\[
 E_s(z)=-\int_0^1\frac{Q(x)}{z-x}\,d\mu_s(x)
       =-\sum_{j\ge0}L_{s,j}z^{-j-1}.
\]
This column operation preserves the determinant. Its original entries are polynomials. Its growth at infinity is now \(O(z^{m-(a+1)-(b-2+1)})=O(1)\); thus it is a constant polynomial. Only one permutation can contribute a nonzero constant. The first row supplies its ordinary moment of index \(a\), the last row its log moment of index \(b-2\), and the middle row its leading coefficient \(\ell_{a+1,b-1}\). The two minus signs in \(E_s\) cancel. The remaining permutation is odd, giving \(D_{a,b}=-\ell_{a+1,b-1}L_{1,a}(Q_{a,b})L_{2,b-2}(Q_{a+2,b-2})\).

With \((v)_k=v(v+1)\cdots(v+k-1)\) and \(d=1/2\), the three factors from (3) are
\[
\begin{aligned}
 \ell_{a+1,b-1}
 &=(-1)^m\frac{(m+d)_{a+1}(m+d)_{b-1}}{(a+1)!(b-1)!},\\
 L_{1,a}(Q_{a,b})
 &=\frac{(-1)^m m!\binom ab}{2(a+d)_{m+1}},\\
 L_{2,b-2}(Q_{a+2,b-2})
 &=\frac{m!(b-2)!(a-b+3)!}{4(a+2)!(b-2+d)_{m+1}}.
\end{aligned}
\]
The final sign is positive since \(m+(a-b+3)=2a+3\) is odd in \(M'\). Cancel the rising factorials in the product. The ordinary half-integer identity \(\Gamma(k+1/2)=\sqrt\pi(2k)!/(4^k k!)\) gives (1); it is equivalent to splitting an integer factorial into its even and odd factors. Cancelling \(\binom{2n-4}{n-2}/\binom{2n}n\) gives (2). This includes \(b=2\), when the last shape has no log orthogonality conditions. ∎

## A recurrence for the actual three sequences across shapes

If \(b\ge3\), take the four rows at shifts \(0,1,2,3\) and let \(\Delta_i(z)\) omit row \(i\), preserving order. Then
\[
 \sum_{i=0}^3(-1)^i\Delta_i(z)(Q_i(z),S_{1,i}(z),S_{2,i}(z))=0.       \tag{4}
\]
The first and last minors are the nonzero constants \(D_{a+1,b-1}\) and \(D_{a,b}\). The two middle minors have degree at most one in \(z\). Indeed any three chosen shifts \(h_1<h_2<h_3\) give degree at most \(h_3-h_1-2\) by the same argument at infinity. Equation (4) is the alternating-minor identity for four vectors of length three.

At \(z=-1\), (4) is a common scalar recurrence of order three for each of the raw coordinates \(B,A_1,A_2\), with nonzero first and last coefficients. Its normalized coefficient heights are polynomial in \(m\) on the open region \(a>b\ge3\) with \(a-b\ge1\), as well as at \(a=b\ge3\). Here height means maximum absolute numerator and positive denominator after reducing a rational number; the exponent in the polynomial bound is absolute. The following construction makes the size assertion explicit without a symbolic recurrence package.

For each omitted row expand the determinant to constant order at infinity. For \(Q_i\) use its leading two terms in \(z\); for each error use its moments with indices \(a+i,a+i+1\) or \(b-i,b-i+1\), respectively. Retain the terms of total exponent zero or one. All discarded terms have negative exponent in the determinant. Evaluate the retained polynomial at \(z=-1\). This computes the required four minors by a fixed number of operations using (3), including its derivative.

For the height assertion the ordinary moments involved are either zero or a ratio of fixed-shift factorial products. At a simple zero \(t=j+1/2\) the derivative in (3) has the same form with the vanishing factor omitted. For the terms of nonnegative total exponent in the middle minors the log moments can only come from the two largest selected shifts: the smallest possible index is \(b-3\), and only \(b-3,b-2\) can contribute. In every row whose log moment is used these indices are strictly below its ordinary vanishing order \(a+i\). A nonzero derivative therefore always occurs at a **simple zero**. In the first and last minors only their lowest log moments occur, again at a simple zero. This excludes logarithmic derivative sums at regular points, whose rational denominators could be much larger. After division by \(D_{a,b}\), all factorial and half-factorial arguments in each product differ from the corresponding factors of \(\ell_{a+1,b-1}L_{1,a}L_{2,b-2}\) by an absolute bounded integer. The upper and lower row offsets, the moment indices and the change in column degree are each at most four. Such ratios reduce to bounded products of integers or half-integers of size \(O(m+1)\) or their reciprocals. The same applies to the second leading coefficient of \(Q_i\) using \(c_{m-1}/c_m\). Cases of zero moments are simply discarded. A bounded number of products and sums has height at most \((m+1)^{O(1)}\). This constructs the claimed normalized recurrence uniformly up to the balanced edge. Its three raw sequences are independent by (1).
