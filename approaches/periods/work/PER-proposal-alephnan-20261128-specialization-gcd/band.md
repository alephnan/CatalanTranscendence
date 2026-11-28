# A fixed integer detects possible cube losses throughout a prime interval

Use the jointly primitive shifted triple \(A,B,C\in\mathbb Z[z]\) of degrees at most \(n\), with \(C(0)=0\) and \(A+BF+CF^2=O(z^{3n+1})\), where \(F(z)=\sum_{k\ge0}(-1)^kz^k/(2k+1)^2\). The positive integer \(d_n=\gcd(A(1),B(1),C(1))\) is the content lost on specializing at the ordinary real \(G=F(1)=L(2,\chi_{-4})\). The sign of the triple does not affect \(d_n\).

**Theorem 1.** Let \(p>5\) be an odd prime, \(h=(p-1)/2\), \(n=h+s\) and \(1\le s\le h/3\). Equivalently, \(3n/2+1\le p\le 2n-1\). Form the rational \((2s-1)\times2s\) matrix
\[
 K_{ij}=\frac1{(2(s+i)-j)^2},\qquad 1\le i\le 2s-1,\quad 0\le j<2s.       \tag{1}
\]
Multiply row \(i\) by the lcm of its integer denominators. Append two integer rows recording the constant and linear coefficients of the remainder of \(W(T)=\sum_j w_jT^j\) modulo \(T^2+1\). Thus the first appended row has entries \((-1)^k\) at \(2k\), and the second has entries \((-1)^k\) at \(2k+1\), with the remaining entries zero. Let \(D_s\) be the positive gcd of all \(2s\)-row minors of the resulting integer matrix. Then
\[
                 p^3\mid d_n\quad\Longrightarrow\quad p\mid D_s .           \tag{2}
\]
The integer \(D_s\) depends only on \(s\). In particular each prime in this interval with \(p\nmid D_s\) satisfies \(v_p(d_n)\le2\). Nonzero evaluation residues and the next digit are treated in [the lifting proof](lift.md).

## The first reduction and its complete set of free columns

Put \(x=-z\) and use the same letters for the polynomials after this change, so the integer specialization takes place at **\(x=-1\)**. Write \(f(x)=F(-x)\). PR #102 proves coefficientwise divisibility by \(p^2\) in \(B\) and \(p^4\) in \(C\) for the stated range, before specialization. Its finite hypotheses \(n<p\le2n+1,\ p^2>6n+1\) hold since \(6n+1\le4p-3<p^2\). Set \(b=B/p^2,\ c=C/p^4\). At least one coefficient of \(A\) is a \(p\)-unit by joint primitivity. [PR #102, Theorem 1, submitted revision](https://github.com/alephnan/CatalanTranscendence/blob/ac867b67a4b908d31844d56b048a3b2171fc8230/approaches/periods/work/PER-proposal-alephnan-20261128-hermite-height/prime-filtration.md)

Through degree \(3n\) in \(\mathbb Z_{(p)}[[x]]\), put
\[
 p^2 f=X+p^2 V,\quad X=x^h f(x^p),\qquad
 V_j=\begin{cases}(2j+1)^{-2}&j\not\equiv h\pmod p,\\0&j\equiv h\pmod p.\end{cases} \tag{3}
\]
Thus \(A+b(X+p^2V)+c(X+p^2V)^2\) has zero coefficients through \(3n\). Denote its coefficient map by \(M\). The map \(M_0(A,b,c)=[A+bX+cX^2]_{\le3n}\) retains just the initial term and first shift of \(X\), and just the initial term of \(X^2\), because \(3n\le4h<2h+p\). For \(0\le k<s\) define
\[
 U_k=(0,-x^{h+1+k},x^{1+k}),\qquad
 J_k=(9x^{h+k},-9x^k,x^{h+1+k}).
\]
They form a basis of \(\ker M_0\) over \(\mathbb Z_{(p)}\) and after reduction modulo any \(p^a\). Its independent left relations are
\[
 \ell_r=\operatorname{row}_{r+p}-\tfrac19\operatorname{row}_r,\qquad
 r=h+s+i,\quad 1\le i\le2s-1.                                              \tag{4}
\]

Here is the complete block check. Group rows by their residue \(0\le r<p\), retaining exponents through \(3n\). Each free \(c\) column listed below has coefficient one in its carrier.

| Residue interval | Equations or free column |
| --- | --- |
| \(0\le r<s\) | Rows \(r,r+p\) give \(A_r=0,\ b_{r+h+1}+c_{r+1}=0\). This gives \(U_r\). |
| \(s\le r<h\) | Rows \(r,r+p\) set \(A_r,c_{r+1}\) to zero. |
| \(h\le r<h+s\) | Rows \(r,r+p\) give \(A_r+b_{r-h}=0,\ b_{r-h}/9+c_{r+1}=0\). This gives \(J_{r-h}\). |
| \(r=h+s\) | The two rows set \(b_s,A_r\) to zero. |
| \(h+s<r<h+3s\) | The only column is \(b_{r-h}\), and the two rows have ratio \(1/9\). |
| \(h+3s\le r\le2h\) | A single row sets \(b_{r-h}=0\). At \(r=2h\), the possible constant \(c_0\) is excluded. |

Consequently, modulo \(p^2\) the actual full triple \((A,b,c)\) is a sum \(\sum_k(u_kU_k+j_kJ_k)\). Its reduction modulo \(p\) is nonzero. All the pivots used above are units, including at the endpoint \(p=6s+1\).

## The next contact equations

Let \(M_1(A,b,c)=[(b+2cX)V]_{\le3n}\) and \(M_2(A,b,c)=[cV^2]_{\le3n}\). The exact truncated map is \(M=M_0+p^2M_1+p^4M_2\). Apply (4) to the full contact equation and divide by \(p^2\). Through the next two digits the actual free coefficients therefore satisfy \(\ell M_1\sum(u_kU_k+j_kJ_k)=0\bmod p^2\). For \(r=h+s+i\) the entries of this last matrix are
\[
 \ell_r M_1 U_k=\frac1{(a+2p)^2}+\frac1{9a^2},\quad a=2(s+i-k)-1,\qquad
 \ell_r M_1 J_k=\frac3{(b+p)^2}-\frac9{(b+3p)^2},\quad b=2(s+i-k).         \tag{5}
\]
Indeed \(b+2cX\) for \(U_k\) starts with \(x^{h+1+k}(2f(x^p)-1)\), giving \(V_{s+i-k-1+p}+V_{s+i-k-1}/9\). For \(J_k\) it is \(x^k(-9+2x^pf(x^p))\), giving \(3V_{r-k}-9V_{r-k+p}\). None of these entries is a removed coefficient. The positive integers \(a,b\) are at most \(6s-2<p\), and adding multiples of \(p\) preserves their unit status.

Modulo \(p\), (5) gives precisely (1) on the interleaved vector
\[
                    w_{2k}=-6j_k,\qquad w_{2k+1}=\tfrac{10}{9}u_k.          \tag{6}
\]
Both multipliers are units. Write \(\epsilon=(-1)^h\), \(J=\sum_k(-1)^kj_k\) and \(U=\sum_k(-1)^ku_k\). Evaluating the free columns at \(-1\) yields
\[
     (A(-1),b(-1),c(-1))\equiv
            (9\epsilon J,\ \epsilon U-9J,\ -U-\epsilon J)\pmod {p^2}.       \tag{7}
\]
If \(p^3\mid d_n\), then \(A(-1)\equiv0\pmod{p^3}\) and \(b(-1)\equiv0\pmod p\). Thus \(J,U\) both vanish modulo \(p\), so \(T^2+1\) divides \(W\) over \(\mathbb F_p\). The nonzero vector (6) annihilates the entire augmented matrix. Its maximal minors are divisible by \(p\), proving (2) even at primes where (1) has less than full row rank.

## The integer is nonzero and the endpoint bound is unconditional

If \(Kw=0\) over the reals, put \(Q(x)=x^{2s-1}W(1/x)\). The \(2s-1\) equations express
\[
               \int_0^1(-\log x)x^{2i}Q(x)\,dx=0
                    \qquad(1\le i\le2s-1).
\]
A nonzero \(Q\) must have \(2s-1\) simple zeros in \((0,1)\). If it had \(k<2s-1\) interior sign changes \(\xi_\ell\), the test \(x^2\prod_{\ell=1}^k(x^2-\xi_\ell^2)\) lies in the displayed span and its product with \(Q\) has one strict sign almost everywhere. Thus \(\deg Q=2s-1\) and subtraction of leading terms shows that the real kernel is a line. This \(Q\) cannot vanish at \(i\) or \(-i\), so the two evaluation rows leave trivial kernel. The augmented rational matrix has a nonzero maximal minor. Hence \(D_s\ge1\).

Every integer row has Euclidean norm at most \(\sqrt{2s}\,((6s)!)^2\), since its denominators are squares of positive integers at most \(6s-2\). Hadamard's inequality gives
\[
               1\le D_s\le(2s)^s\,((6s)!)^{4s}.                            \tag{8}
\]
In particular \(v_p(d_n)\le2\) whenever \(p\) exceeds this explicit bound. For all sufficiently large \(n\) this includes every prime with \(1\le (2n+1-p)/2\le(\log(n+2))^{1/3}\), since the logarithm of (8) is \(O(s^2\log(s+2))=o(\log p)\). At \(s=0\), #102 Theorem 3 already gives \(v_p(d_n)=0\). At \(s=1\) the two appended rows form the identity, so \(D_1=1\). The unconditional growing endpoint window has logarithmic prime mass \(o(n)\); the unresolved fraction of the proportional window is recorded in the [claim review](README.md).
