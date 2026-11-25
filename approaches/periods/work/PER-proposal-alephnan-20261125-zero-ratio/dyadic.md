# A simple dyadic zero after dividing the two vanishing cutoffs

Use (2)–(3) of the [real calculation](real.md). The valuation \(v\) is normalized by \(v(2)=1\). All infinite sums in this file are taken in \(\mathbb Q_2\).

**Theorem 2.** For every \(n\ge0\),
\[
 v(A_n)=v(n!)+v(n+2)-1.                                              \tag{4}
\]
For each fixed positive odd \(u\) one has, for all sufficiently large \(t\),
\[
                  v(r_{u2^t}-1)=t.                                   \tag{5}
\]
More generally, for every fixed integer \(b\ge0\), \(r_{b+u2^t}\to r_b\) in \(\mathbb Q_2\), with \(v(r_{b+u2^t}-r_b)\ge t-O_{b,u}(1)\) (an exact coincidence has infinite valuation). Each of these subsequences tends to the same real \(G\). By (1) the local limits include infinitely many distinct rationals.

For integer \(n\ge0\) put
\[
 F_j(n)=\frac{a_{n+j}}{a_{n+1}}=\prod_{i=1}^{j-1}\frac{n+i}{2n+2i+3},\quad
 S(n)=\sum_{j\ge1}F_j(n),\quad E(n)=\sum_{j\ge1}F_j(n)(K_{n+j}-1),
 \qquad K_i=c_i/a_i \quad(i\ge1).
\]
The product for \(j=1\) is one. The convergent remainders at their common zero give \(A_n=-a_{n+1}S(n)\), \(r_n-1=E(n)/S(n)\). In particular \(S(0)=6, E(0)=0\). If \(n\) is odd all terms of \(S(n)\) after the first are even. For even \(n\), splitting off two terms gives
\[
 S(n)=(n+2)\left(\frac3{2n+5}+\frac{(n+1)S(n+2)}{(2n+5)(2n+7)}\right).
\]
Since \(S(n+2)\) is even by its first two terms, the parenthesis is odd. Thus \(v(S(n))=v(n+2)\) also in the odd case. Formula (2) now proves (4).

## Control of the difference quotients

For integers \(j\ge1,k\ge0\), use the rational functions
\[
 T_{j,k}(x)=\frac{2^{k+1}\prod_{i=0}^{k-1}(x+j+2+i)}
 {(x+j+k+2)\prod_{i=0}^k(2x+2j+2i+3)}.
\]
Running (3) backwards gives \(t_{n+j}=-\sum_{k\ge0}T_{j,k}(n)\). To justify the vanishing last term when iterating, (2) and the convolution for \(c_i\) give \(v(t_i)\ge-O(\log(i+2))\): \(v(a_i)=v((i-1)!)-1\), \(v(H_i)\ge0\), and \(v(k!)=k-s_2(k)\), where \(s_2\) denotes binary digit sum. Products in the homogeneous backward recurrence gain at least one factor of two per step.

First take \(N=2^t\). For all positive integers \(d\), \(v(N+d)\le1+\log_2 d\): below \(N\) its valuation equals \(v(d)\), and otherwise \(N+d\le2d\). Let \(L_j=\lceil\log_2(j+2)\rceil\). For \(x=N,0\) the numerator in \(F_j(x)\) is an integer multiple of \((j-1)!\). Telescoping the product shows
\[
 v(F_j(x))\ge j-1-L_j,
 \qquad v((F_j(N)-F_j(0))/N)\ge j-2-2L_j.                            \tag{6}
\]
The divided difference of each factor has odd denominator and numerator 3. In the remaining factors either side of its position \(i\), the products of the two consecutive integer intervals are divisible by \((i-1)!(j-1-i)!\). The case \(j=1\) has zero difference.

Write \(L_{j,k}=\lceil\log_2(j+k+3)\rceil\). The only possibly even denominator in \(T_{j,k}\) is \(x+j+k+2\). Its value has valuation at most \(1+L_{j,k}\). All other numerator and reciprocal odd-denominator factors have integral values and integral divided differences at 0 and \(N\). The product rule for divided differences therefore gives
\[
 v(T_{j,k}(x))\ge k-L_{j,k},\qquad
 v((T_{j,k}(N)-T_{j,k}(0))/N)\ge k-1-2L_{j,k}.                     \tag{7}
\]
The same two lower bounds hold for the values and derivatives at zero. Since \(L_{j,k}\le L_j+\lceil\log_2(k+2)\rceil\), the bounds are uniform over the inner summation. For fixed \(j\) the divided difference of \(t_{N+j}\) therefore tends to \(-\sum_{k\ge0}T'_{j,k}(0)\).

For the harmonic term, rearranging its first \(N\) terms gives
\[
 \frac{H_N}{N}=
 \sum_{i=0}^{N-1}\frac1{(2i+1)(2N-2i-1)}-\frac2{1+2N}\longrightarrow -2.
\]
Indeed the first term is integral, and modulo \(2^l\) for \(t\ge l\) its summands are \(-(2i+1)^{-2}\), periodic with period \(2^l\). For \(t\ge2l\) their sum is zero modulo \(2^l\). Hence the divided difference of \(H_{N+j}\) against \(H_j\) tends to \(-2-\sum_{i=1}^j2/(2i+1)^2\), by separating the last \(j\) terms. The divided difference of \(s(N+j)\) has valuation at least \(-3-2L_j\) by its two rational terms. Combining this with (7) shows that \(K_{N+j}\) has valuation at least \(-3-L_j\), and its divided difference against \(K_j\) has valuation at least \(-5-2L_j\). Here one may use \(k-2\lceil\log_2(k+2)\rceil\ge-4\) for all \(k\ge0\).

Now (6) and the two bounds for \(K\) show that each divided outer summand in \((E(N)-E(0))/N\) has valuation at least \(j-6-3L_j\). This tends to infinity uniformly in \(t\). Termwise passage to the limit is justified by the nonarchimedean triangle inequality, first in \(k\), then in \(j\). Thus this quotient tends to a number \(D\in\mathbb Q_2\) obtained by ordinary product differentiation of \(F_j(K_j-1)\) at zero, with the two special derivatives of \(H,t\) just proved.

## The finite residue deciding the exact order

For \(j\ge32\) the lower bound \(j-6-3L_j\) is at least 2. For \(1\le j\le31\) and \(k\ge32\), (7) bounds \(v(T'_{j,k}(0))\) by at least \(k-1-2\lceil\log_2(k+34)\rceil\ge2\). Each \(F_j(0)\) is integral. The following finite rational calculation consequently determines \(D\bmod 4\). It can be reproduced by running [derivative_certificate in the exact replay](replay.py).
\[
\begin{split}
 D&\equiv\sum_{j=1}^{31}\left\{F'_j(0)(K_j-1)+F_j(0)\left[s'(j)H_j
 +s(j)\left(-2-\sum_{i=1}^j\frac2{(2i+1)^2}\right)
 -\sum_{k=0}^{31}T'_{j,k}(0)\right]\right\}\equiv 2\pmod4.              \tag{8}
\end{split}
\]
All expressions in the finite sum are exact rationals and their *sum* has odd denominator. The replay computes \(K_j\) separately with (2)–(3), evaluates the derivatives of the displayed products as rational numbers, and reduces only after summation. Thus \(v(D)=1\). Since \(v(S(N))=1\) for \(4\mid N\), the formula \(r_N-1=E(N)/S(N)\) proves (5).

For each fixed odd \(u>0\), set \(N=u2^t\). One now has \(v(N+d)\le\log_2(u+1)+\log_2 d\), using equality of valuations when \(d<2^t\). The sum in \(H_N/N\) still vanishes modulo every fixed power as \(t\to\infty\). Estimates (6)–(7) and the bound for outer summands change by constants depending only on \(u\), and each fixed rational term has the same derivative at zero. The limit \(D\) and therefore its valuation are unchanged. For a fixed starting index \(b\) replace \(j\) by \(b+j\) in the estimates for \(K\) and compare the products \(F_j(b+N),F_j(b)\) with the same telescoping argument. The harmonic quotient with that starting index is again bounded by the displayed harmonic formula. The difference quotients of \(S\) and \(E\) are bounded uniformly in \(t\). Formula (4) gives \(S(b)\ne0\), proving the claimed Lipschitz bound and convergence of the rational quotients. ∎
