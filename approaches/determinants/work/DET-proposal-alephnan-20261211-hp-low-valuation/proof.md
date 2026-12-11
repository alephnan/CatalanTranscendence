# Primes just above the contact index

## Rate check and choice of interval

For the shifted Hermite–Padé endpoint at \(G=L(2,\chi_{-4})\), the conditional all-degree test needs an unbounded subsequence with \(\log H_n/n\) below \(2.021066022494\ldots\) by a fixed amount. The exact-degree-two diagnostic is \(3.031599033741\ldots\). Here \(H_n\) is the sum of the absolute values of the primitive coefficients. A certified unit prime in the interval below gives four powers in the quadratic coefficient. Even certifying every prime in a window of length \(\sqrt n\) gives at most \(4\sqrt n\log(2n)=o(n)\) from that window. The decision this calculation can settle is how often the specialization can drop degree or split over \(\mathbb Q\).

Two tactics lead to different tests. On a fixed proportional band, a determinant for offset \(k=p-n\) with logarithmic size \(O(k^2)\) gives a total exception bound \(O(X^3)\) for \(X\le n<2X\). The available prime weight is only \(O(X^2)\). On \(1\le k\le H\), the same comparison is \(O(H^3)\) against weight of order \(XH\). We choose the second interval. The first falsifier would be an identically singular endpoint augmentation at some offset. The moment argument below rules that out. For \(H=X^{1/3}\), the mean of the certified contribution \(4U_n/n\) was 0.027519, 0.006937 and 0.003066 at \(X=1000,8000,27000\), respectively. Here \(U_n\) is the log weight certified in \((n,n+H]\). The [coefficient budget and finite rate checks](budget.md) treat the full covered band separately.

## A determinant for each offset

Write \(F(z)=\sum_{i\ge0}(-z)^i/(2i+1)^2\). For integer \(n\ge1\) take any nonzero jointly primitive triple \(A,B,C\in\mathbb Z[z]\) of degrees at most \(n\) with \(C(0)=0\) and \(A+BF+CF^2=O(z^{3n+1})\). Such a triple exists by counting \(3n+2\) unknowns and \(3n+1\) rational equations. If the three endpoints are not all zero, divide \((A(1),B(1),C(1))\) by their positive gcd \(d_n\) and take the sign giving a positive highest coefficient. Write the result in ascending powers as \(P_n(Y)=a+bY+cY^2\).

For \(k\ge1\), put \(N=2k-1\). The first \(N-1\) rows of a square matrix \(R_k\) and its last row are
\[
 (R_k)_{ij}=(4k-1+i-2j)^{-2}\quad (0\le i<N-1,\ 0\le j<N),
 \qquad (R_k)_{N-1,j}=(-1)^j.
\]
Let \(D_k\) be the absolute numerator of \(\det R_k\) in lowest terms.

**Offset lemma (proved here).** \(D_k>0\). For every prime \(p>47\) with \(p\ge6k+1\), take \(n=p-k\). If \(p\nmid D_k\), all three endpoints are nonzero and their primitive valuations are exactly \((0,2,4)\). In particular \(p\nmid d_n\). The rational contact kernel has dimension one. If also \((13/p)=-1\), then \(P_n\) is irreducible quadratic over \(\mathbb Q\). When the first \(N-1\) rows have rank \(N-1\) modulo \(p\), the determinant detects the first gcd digit in both directions for nonzero endpoints.

Here is a derivation from the original equations. This specializes the two contact reductions in [the archived lower-band proof](../DET-proposal-alephnan-20261208-primitive-height-audit/band.md) and [its projection](../DET-proposal-alephnan-20261208-primitive-height-audit/rank.md) to the interval used in the lemma. Put \(x=-z\), \(f(x)=F(-x)\), and use \(A,B,C\) for the transformed polynomials. The endpoint is \(x=-1\). Set \(h=(p-1)/2,\ s=n-h=h+1-k,\ t=3n-2p=p-3k\). Then \(h\ge3k,\ 2s\ge h+1,\ t\ge h-1\). All series calculations stop at \(x^{3n}\). Write
\[
 p^2 f=X+p^2V,\qquad X=x^h f(x^p).
\]
The coefficients of \(V\) are \((2i+1)^{-2}\) off \(i\equiv h\bmod p\), and zero on that residue. Since \(p^2>6n+1\), \(X,V\) are integral at \(p\) through the required order.

Multiplying contact by \(p^4\) modulo \(p^2\) gives \(CX^2=0\). The series multiplying \(x^{2h}\) is a unit, and \(2h+n\le3n\), so \(C=p^2 C'\). Multiplying the original contact by \(p^2\) now gives \(B+C'X=0\bmod p^2\) through degree \(3n-h\). Each \(C'_j,\ 1\le j\le n<p\), has its own shifted residue. Its row \(h+j\) kills it when \(j>s\). For \(j\le s\) its row \(h+j+p\) kills it with multiplier \(1/9\), since \(2s\ge h+1\). These rows lie beyond the degree of \(B\). Thus \(u=B/p^2,\ v=C/p^4\) are integral at \(p\), and joint primitivity forces a unit coefficient of \(A\).

On \((A,u,v)\) the contact map is \(M_0+p^2M_1+p^4M_2\), where the three outputs are \(A+uX+vX^2,\ (u+2vX)V,\ vV^2\). Group rows of \(M_0\) by exponents \(r,r+p,r+2p\), keeping the last one only for \(r\le t\). Expansion at \(x^p\) gives the following entries in row order.

| Residue | Rows |
| --- | --- |
| \(0\le r<s\) | \(A_r,\ u_{r+h+1}+v_{r+1},\ (u_{r+h+1}+2v_{r+1})/9\) |
| \(s\le r<h\) | \(A_r,\ v_{r+1},\ 2v_{r+1}/9\) |
| \(h\le r<n\) | \(A_r+u_{r-h},\ u_{r-h}/9+v_{r+1},\ u_{r-h}/25+2v_{r+1}/9\) |
| \(r=n\) | \(A_n+u_s,\ u_s/9\) |
| \(n<r<p\) | \(u_{r-h},\ u_{r-h}/9\) |

When the third row in the third range is present, it kills the remaining free coordinate since \(1/25-2/81=31/2025\) is a unit. At \(r=p-1\) the putative \(v_0\) is zero. Hence modulo \(p\) the scaled triple is a sum of columns
\[
 J_j=(9x^{h+j},-9x^j,x^{h+1+j}),\qquad j_0=h+2-3k\le j\le h-k .
\]
Indeed these are exactly the third-range residues \(t<r<n\), with \(j=r-h\). Write the coefficients as \(\lambda_j\). Their vector is nonzero because \(A\) has a unit coefficient.

Two sets of exact left relations of \(M_0\) suffice. For \(n<r<p\) use row \(r+p\) minus row \(r\) divided by 9. For \(s\le r<h\) use row \(r+2p\) minus \(2/9\) times row \(r+p\). Applying each to the full contact, dividing by \(p^2\), and reducing modulo \(p\) imposes its \(M_1\) equation on the displayed vector. In fact \(M_1J_j=x^j(-9+2x^pf(x^p))V\). The first relation gives \(3V_{r-j}-9V_{r+p-j}\), and the second gives \(-9V_{r+2p-j}+4V_{r+p-j}-(2/9)V_{r-j}\). The three shifts agree modulo \(p\). Use the node \(2(r-h)\) in the first set and \(2r+1\) in the second, and pole \(2j\). After subtracting \(2j_0\) from nodes and poles, the two node sets interleave to give all integers \(4k-1,\ldots,6k-4\). The poles are \(0,2,\ldots,4k-4\). All differences are between 3 and \(6k-4<p\), so each \(V\) entry is regular. The two row multipliers are \(-6\) and \(-47/9\), both units. This yields precisely the first \(N-1\) rows of \(R_k\).

Write \(\varepsilon=(-1)^h\) and \(J=\sum_j(-1)^j\lambda_j\). Evaluation gives \((A(-1),u(-1),v(-1))\equiv(9\varepsilon,-9,-\varepsilon)J\bmod p\). The last row of \(R_k\) computes \(J\) up to a common sign. A unit determinant precludes \(J=0\). If instead the first rows have full row rank and the determinant vanishes, their one-dimensional kernel lies in that last row's kernel, so all three raw endpoints are divisible by \(p\). On the unit branch the stated valuations follow, and \(A(1)\) in the original variable is nonzero for every nonzero rational solution after clearing its joint content. This evaluation is an injective linear functional on the rational contact kernel, which already has positive dimension. Finally \(P_n(Y/p^2)\), scaled to be monic over \(\mathbb Z_{(p)}\), reduces to \(Y^2+9\varepsilon Y-9\). Its discriminant is \(9\cdot13\). At an inert prime a rational root would be integral at \(p\) and give a root in \(\mathbb F_p\), which is impossible.

To see that \(D_k\) is positive, reverse the first rows' columns. They become \((3+i+2j)^{-2}\). A nonzero real kernel vector would give a polynomial \(Q\) of degree at most \(N-1\) with
\[
 \int_0^1 Q(x^2)x^i\,x^2(-\log x)\,dx=0\qquad(0\le i<N-1).
\]
If \(Q(x^2)\) had fewer than \(N-1\) sign changes in \((0,1)\), the product of the corresponding linear factors in \(x\) would give a test of degree at most \(N-2\) with a nonzero integral of fixed sign. Thus \(Q\) has \(N-1\) distinct roots in \((0,1)\), leaving \(Q(-1)\ne0\). The final row evaluates \(Q(-1)\) up to sign. The case \(k=1\) gives the single entry 1.

### Two actual gcd digits at a regular prime

There is also an \(N\)-column test for \(\min(2,\tau_p)\) when the first \(N-1\) rows have full rank modulo \(p\) and \(d_n>0\). In the projection row \(i\), put \(d=4k-1+i-2j\). Replace \(d^{-2}\) by
\[
 d^{-2}-p\,\gamma_i d^{-3}\pmod {p^2},
 \qquad
 \gamma_i=\begin{cases}504/47&i\text{ even (middle)},\\8&i\text{ odd (high)}.\end{cases}
\]
Append the same alternating row and call the determinant \(\Delta\) modulo \(p^2\). Then \(\min(2,\tau_p)=\min(2,v_p(\Delta))\), with residue zero assigned capped valuation two.

Indeed the unit pivots of the block table give the same \(J_j\) expansion of the full scaled triple **modulo \(p^2\)**, since the full map reduces to \(M_0\) at this precision. Each displayed left relation is exact on \(M_0\). Applying it to the full map and dividing by \(p^2\) therefore imposes its \(M_1\) relation on the carrier coordinates modulo \(p^2\). The high entry before the row scaling is \(3/(d+p)^2-9/(d+3p)^2\), and the middle entry is \(-9/(d+4p)^2+4/(d+2p)^2-2/(9d^2)\). Dividing by \(-6\) and \(-47/9\), respectively, and expanding \((d+mp)^{-2}\) gives the stated \(\gamma_i\). The denominators are units throughout.

One maximal minor of the rectangular matrix is a unit by the full-rank hypothesis. Its signed cofactor vector therefore generates the kernel modulo \(p^2\), and the actual vector is a unit multiple since it is nonzero modulo \(p\). The last row applied to the cofactor vector is \(\Delta\) up to sign. The three scaled endpoints are unit multiples of this same residue modulo \(p^2\). Its first two digits thus determine whether the raw gcd has valuation zero, one, or at least two. Gaussian elimination in the offset matrix takes \(O(k^3)\) modular operations. The replay also checks the expanded entries against the unexpanded fractions. At a rank defect only the one-way unit certificate above is asserted.

## Weighted incidence and the degree of the endpoint

Let \(X,H\) be positive integers, \(X^{1/4}\le H\le\sqrt X\). For \(X\le n<2X\) call a prime in \((n,n+H]\) certified when it satisfies the offset lemma's numerical conditions and \(p\nmid D_{p-n}\). Let \(U_n\) be the sum of its logarithms and \(I_n\) the part of \(U_n\) with \((13/p)=-1\). These sets depend only on \(n,H\). For large \(X\), all the candidate primes satisfy the numerical conditions.

**Mean estimate (proved here).** For every fixed \(A_0\ge1\), both
\[
 \sum_{X\le n<2X}|U_n-H|,\qquad
 \sum_{X\le n<2X}|I_n-H/2|
 \quad\ll_{A_0} XH/(\log X)^{A_0}+H^3 .
\]
The same bounds hold for the actual unit-prime sums on any choice of primitive triples, counting an all-zero endpoint as having no unit primes.

Indeed let \(L_k=\operatorname{lcm}(1,\ldots,6k)\). Multiplying each of the first \(N-1\) rows by \(L_k^2\) clears its denominators. Hadamard's bound gives
\[
 \log D_k\le2(N-1)\log L_k+(N/2)\log N\le (24+o(1))k^2 ,
\]
using \(\log\operatorname{lcm}(1,\ldots,m)=\psi(m)\sim m\). Indeed partial summation of the prime number theorem gives \(\vartheta(m)\sim m\), and the higher prime powers add \(O(\sqrt m\log^2 m)\). This bounds the reduced numerator even if the clearing introduced extra factors. For each fixed \(k\), a prime divisor of \(D_k\) can occur at only one index \(n=p-k\). Hence the sum over the block of the omitted prime weight is at most \(\sum_{k\le H}\log D_k\le(8+o(1))H^3\). The actual nonunit primes are contained in these omissions. [Prime number theorem for \(\psi\)](https://dlmf.nist.gov/25.16)

For the available prime weight use Koukoulopoulos, *Primes in short arithmetic progressions*, Theorem 1.2. Take \(x=X,\ h=H,\ Q=13,\ \epsilon=1/48,\ \theta=\log H/\log X\). Then \(1/4\le\theta\le1/2\), \(\alpha=1/6\), and \(13^2\le H/X^{1/6+\epsilon}\) for all sufficiently large \(X\). Its integral of the sum of maximum absolute errors over \(q\le13\) is \(O_{A_0}(XH/(\log X)^{A_0})\). With integer \(H\) each prime sum is constant for \(y\in[n,n+1)\). Use \(q=1\) for the total and add the six nonresidue classes modulo 13 for inert primes, using quadratic reciprocity. Each class has main term \(H/12\). Subtracting the omitted weight proves both estimates. The actual unit weight lies between the certified and the available weights for every triple. [Koukoulopoulos, v2, Theorem 1.2 and the definition of \(E\)](https://arxiv.org/pdf/1405.6592v2#page=3) · [Quadratic reciprocity](https://dlmf.nist.gov/27.9.E3)

For \(H=\lfloor X^{1/3}\rfloor\), both errors divided by \(XH\) tend to zero. In particular a density-one set of indices has certified unit mass \((1+o(1))H\), with inert mass \((1/2+o(1))H\), using dyadic \(X\). More quantitatively, any index admitting a linear drop, a zero or constant endpoint, or a reducible quadratic has \(I_n=0\). There are \(O_{A_0}(X/(\log X)^{A_0}+X^{2/3})=O_{A_0}(X/(\log X)^{A_0})\) such indices in the block, for each fixed \(A_0\). Dyadic summation gives natural density zero. For a width nearer \(\sqrt X\), \(H=\lfloor\sqrt X/\log X\rfloor\) still gives relative mean error tending to zero. At \(H=\lfloor\sqrt X/8\rfloor\) the omitted weight averaged over the block is at most \((1/8+o(1))H\). Markov's inequality gives omitted weight at most \(H/4\) on at least \((1/2-o(1))X\) indices. The prime theorem above gives available weights \((1+o(1))H\) and \((1/2+o(1))H\) simultaneously off \(o(X)\) indices (take, for example, relative tolerance \(1/\log X\)). Thus on at least \((1/2-o(1))X\) indices,
\[
 U_n\ge(3/4-o(1))H,\qquad I_n\ge(1/4-o(1))H .
\]
This gives an unbounded subsequence of irreducible quadratic endpoints with actual unit-prime logarithmic mass of order at least \(\sqrt n\). The higher fifth and sixth layers vanish at each certified prime. The primitive-height liminf on an exceptional infinite sequence remains open.
