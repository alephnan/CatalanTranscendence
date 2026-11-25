# Dyadic precision for unequal indices

Use \(a,b\ge0\) with \(m=a+b\ge2\) even, and the rational \(r_2\) of [the real construction](real.md). Let \(v=v_2\), \(v(2)=1\), and \(s(k)\) be binary digit sum. The dyadic target \(\eta=\beta_2(2)\) is the Ramanujan/Calegari value, with the sign fixed in [PR #62, (5)–(8)](https://github.com/alephnan/CatalanTranscendence/blob/b8f95118090fa3b7cd072e4b0402d2b24a2580f2/approaches/periods/work/PER-proposal-alephnan-20261125-simultaneous-forms/dyadic.md).

There is an absolute constant such that \(v(\eta-r_2)\ge3m-O(\log(m+2))\) for every shape. If
\[
        2^{v(m)-1}>J_m+1,\qquad
        J_m=\lceil\log_2(m+2)\rceil+3,                              \tag{8}
\]
one obtains, simultaneously for **every** \(a+b=m\), the exact valuation
\[
                v(\eta-r_2)=3m-2s(a)-2s(b)-1.                       \tag{9}
\]
Condition (8) includes every power-of-two total \(m\ge32\), and on every fixed rational ray it holds after sufficiently many common doublings. In general (9) can fail in either direction. At \((a,b)=(5,1)\) it predicts 11 and the actual value is 12. At \((13,1)\) it predicts 33 and the actual value is 32.

## Weighted moments

Let \(P_k(x)=\binom{x}{k}\), \(Vf=\lim_{l\to\infty}2^{-l}\sum_{j<2^l}f(j)\) on polynomials. Then
\[
 I_{k,l}=V(P_kP_l)=(-1)^{k+l}\frac{k!l!}{(k+l+1)!}.
\]
Indeed the generating series of the left side is \(\log((1+u)(1+w))/(u+w+uw)\), by the finite geometric sum. The integral of \(((1+ut)(1+w(1-t)))^{-1}\) over \(0\le t\le1\) gives the same rational-logarithmic power series by partial fractions. Its coefficient is the displayed beta integral. This moment identity and the even/odd split are also used in the parallel diagonal analysis. The proof below controls the shifted moments for unequal indices.

Put \(Q=m/2\). Write \(\mathcal A=\{\sum_{j\ge0}u_j x^j:v(u_j)\ge j\}\), the formal power series ring in \(2x\) over \(\mathbb Z_2\), and every odd-constant member is invertible there. Suppose (8) and \(U\in\mathcal A\) has odd constant. If \(k+l=Q-1\), then
\[
 v(V(P_kP_l U))=v(I_{k,l}).                                       \tag{10}
\]
If \(k+l=Q\), the same is true with the additional hypothesis \(v(u_1)\ge2\).

To see this, expand \(x^jP_k\) as an integer combination of \(P_{k+i}\), \(0\le i\le j\), by \(xP_k=kP_k+(k+1)P_{k+1}\). The moment divided by \(I_{k,l}\) has numerator \((k+1)\cdots(k+i)\) and denominator \((k+l+2)\cdots(k+l+i+1)\), up to sign. For \(1\le j<J_m\), (8) lets each \(v(Q+e)\) be replaced by \(v(e)\) in this denominator. When \(k+l=Q-1\), the total denominator valuation is \(v(i!)<i\) for \(i\ge1\). When \(k+l=Q\), it is \(v((i+1)!)\le i\). If \(j=i\ge2\) the numerator already contains an even factor. If \(j=i=1\), use the extra divisibility of \(u_1\). Thus all \(j\ge1\) in this range contribute an even multiple of \(I_{k,l}\) in \(\mathbb Z_2\).

For all \(j\ge J_m\), \(x^jP_kP_l\) is integer-valued of degree \(k+l+j\). The binomial expansion of an integer-valued polynomial has integral coefficients, and \(V(P_d)=(-1)^d/(d+1)\), so the loss is at most \(\lfloor\log_2(k+l+j+1)\rfloor<j\). This applies uniformly to finite averages as well since \(2^{-t}\sum_{x<2^t}P_d(x)=\binom{2^t-1}{d}/(d+1)\). After multiplication by \(u_j\) the terms tend to zero and are even. Since \(v(I_{k,l})\le0\), these terms do not affect the leading valuation either. This proves (10).

## The real rational in the dyadic Euler functional

Set
\[
 C=2^m m!/B_m,\quad T(x)=\prod_{j=0}^m(1+2x+2j)^{-1},
 \quad g(x)=P_a(x)P_b(x)T(x).
\]
Then
\[
 \eta-r_2=-\frac C4 V\big(g(2x+1)-g(2x)\big),\qquad
 v(C)=3m-s(m)-s(a)-s(b).                                          \tag{11}
\]
For the first identity (2) in the real proof gives
\(Cg(x)= B_m^{-1}\sum_k c_k/(2x+2k+1)\). The alternating Euler functional \(J\) satisfies \((Jf)(x)+(Jf)(x+1)=f(x)\). Differentiating the partial fractions gives \(\eta-r_2=-C(Jg)'(0)/2\). Summing \(Jg(2x+2)-Jg(2x)=g(2x+1)-g(2x)\) over \(x<2^l\) gives the displayed Volkenborn form. Convergence of these operations follows as in PR #62 from \(T\in\mathcal A\), since each additional power of \(x\) has coefficient of valuation at least its degree, and the Euler or Volkenborn losses for the polynomial terms after removing the fixed factorial denominators are at most logarithmic in the degree. Equivalently these operations can first be applied to polynomial approximations of each fixed partial fraction using its convergent \(2x\)-series. To get \(v(B_m)=-v(a!)-v(b!)\), multiply it by \(2^m a!b!\). The result is the binomial sum of a polynomial in \(2k\) with odd constant and integer coefficients. Its \(2^{-m}\)-normalized sum on the constant is odd and on any positive power is even by
\(2^{-m}\sum_k\binom mk(2k)^h=\sum_j\left\{\begin{smallmatrix}h\\j\end{smallmatrix}\right\}(m)_j2^{h-j}\)
with \((m)_j\) falling and \(m\) even. Legendre's formula yields (11).

Without (8), insert the expansion of \(T\) termwise in (11). Each \(P_a(2x+e)P_b(2x+e)(2x+e)^j\) is integer-valued of degree \(m+j\) at \(e=0,1\). Its Volkenborn loss is at most \(\lfloor\log_2(m+j+1)\rfloor\). The coefficients of \(T\) have valuation at least \(j\), so (11) proves the stated universal lower bound.

For (9), first suppose \(a=2k+1,\ b=2l+1\). Then \(k+l=Q-1\).
Separating odd and even factors shows that \(P_{2k+1}(2x+1)/P_k(x)\) is an odd-constant unit of \(\mathcal A\), whereas \(P_{2k+1}(2x)/P_k(x)\) is \(2(x-k)\) times such a unit. This follows by factoring the falling factorial in the numerator and cancelling \(2^kk!\) in the denominator. The corresponding facts hold at \(l\). Hence \(g(2x+1)-g(2x)=P_kP_l U\) for an odd-constant \(U\in\mathcal A\), because \(4(x-k)(x-l)=(2x-2k)(2x-2l)\) belongs to this ring. Formula (10) gives the valuation of the average as \(v(k!l!/Q!)=1+s(m)-s(a)-s(b)\).

For \(a=2k,\ b=2l\), \(k+l=Q\) is even under (8). Put \(U_k=P_{2k}(2x)/P_k(x)\). This unit is the product of \(k\) odd-constant linear polynomials in \(2x\) with odd denominators and odd slopes, and \(U_l\) has \(l\) such factors. Direct cancellation gives
\[
 g(2x+1)-g(2x)=P_kP_l U_kU_lT(2x)(R(x)-1),
\quad R(x)=
 \frac{(2x+1)^2}{(2x+1-2k)(2x+1-2l)}
 \frac{4x+1}{4x+2m+3}.
\]
The first fraction belongs to \(1+4\mathcal A\) since modulo \(4\mathcal A\) it equals \(1+2(k+l)/(1+2x)\). If \(F\) denotes the last fraction, \((F-1)/2=-(m+1)/(4x+2m+3)\) has odd constant and its coefficient on \(2x\) is even. These same properties hold for \((R-1)/2\). In the variable \(2x\), \(U_kU_l\) has even linear coefficient because \(k+l\) is even, and \(T(2x)\) also has even linear coefficient. Thus \(U=U_kU_lT(2x)(R-1)/2\) satisfies (10) including its \(u_1\) hypothesis. The average in (11) has valuation \(1+v(k!l!/(Q+1)!)=1+s(m)-s(a)-s(b)\) since \(Q+1\) is odd. Substitution gives (9) in both parities.
