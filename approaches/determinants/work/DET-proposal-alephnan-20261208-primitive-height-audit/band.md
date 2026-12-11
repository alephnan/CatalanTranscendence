# Actual specialization content on \(n<p\le 3n/2\)

## Rate check and statement

For the shifted type-I family, a primitive coefficient norm with \(\log H_n/n<3.031599033741\ldots\) by a fixed margin at unbounded indices would rule out exact degree two, assuming the archived analytic rate and nonvanishing. The all-degree cutoff for arbitrary degree-at-most-two witnesses is \(2.021066022494\ldots\). The arithmetic question is how many of the four prime powers guaranteed in a quadratic coefficient survive division by the **full** specialization gcd. The band examined here is \(\mathcal B_n=\{p>5\text{ prime}:n<p\le3n/2\}\). Its logarithmic mass is \(n/2+o(n)\). [Criteria and missing estimate](criteria.md)

Let \(F(z)=\sum_{i\ge0}(-1)^iz^i/(2i+1)^2\), \(G=F(1)=L(2,\chi_{-4})\). Take any jointly primitive \(A,B,C\in\mathbb Z[z]\) of degrees at most \(n\), \(C(0)=0\), with \(A+BF+CF^2=O(z^{3n+1})\). If the three values at 1 are not all zero, put
\[
d_n=\gcd(A(1),B(1),C(1))>0,\qquad P_n(X)=a_n+b_nX+c_nX^2
=\pm[A(1)+B(1)X+C(1)X^2]/d_n
\]
with positive highest nonzero coefficient. Write \(\tau_p=v_p(d_n)\), \(v_p(0)=+\infty\), \(x_+=\max(x,0)\). Our local statements concern every such triple. They do not require the uniqueness or real asymptotics asserted in earlier submissions.

**Theorem 1 (proved here).** On the lower part \(L_n=\{p\in\mathcal B_n:3p\le4n+1\}\) of the band,
\[
v_p(b_n)\ \ge\ (2-(\tau_p-2)_+)_+,\qquad
v_p(c_n)\ \ge\ (4-(\tau_p-2)_+)_+ .                 \tag{1}
\]
If \(\tau_p=0\) or \(1\), the primitive valuations are exactly \((0,2,4)\). If \(\tau_p=2\), they are \((0,\ge2,\ge4)\). Thus six powers in the actual gcd are necessary to remove all four guaranteed powers in a **nonzero** quadratic coefficient. On the upper part \(U_n=\mathcal B_n\setminus L_n\), the baseline bounds are \((2-\tau_p)_+,(4-\tau_p)_+\). An explicit rank test there bounds \(\tau_p\) at regular primes. [Projected systems](rank.md)

### Clearing the local coefficients

Set \(x=-z,\ f(x)=F(-x)\) and retain the letters \(A,B,C\) for \(A(-x),B(-x),C(-x)\) from now on. The input point is **\(x=-1\)**. Write \(p=2h+1,\ n=h+s,\ w=x^p,\ X=x^hf(w)\). Up to degree \(3n\), \(f=p^{-2}X+V\) where \(V_j=(2j+1)^{-2}\) at \(j\not\equiv h\bmod p\), and zero otherwise. All coefficients of \(X,V\) are \(p\)-integral since \(p^2>6n+1\). Computations with \(p\)-integral rationals are over \(\mathbb Z_{(p)}\).

Multiplying contact by \(p^4\) gives \(CX^2=0\bmod p^2\) through degree \(3n\). Its unit factor after \(x^{2h}\) can be cancelled, and \(2h+n\le3n\). Hence \(C=p^2 C'\). Multiplying the initial contact by \(p^2\) now gives \(B+C'X=0\bmod p^2\) through degree \(3n-h\). Since \(n<p\) and \(C'_0=0\), different columns \(j\) of \(C'\) have distinct residues. For \(j>s\) the first occurrence at \(h+j>n\) forces \(C'_j=0\bmod p^2\). For \(1\le j\le s\), the second occurrence at \(h+j+p\) does the same whenever \(h+j+p\le3n-h\), with unit coefficient \(1/9\).

On \(L_n\), \(2s\ge h+1\), so every \(j\le s\) qualifies. There \(p^2\mid B,\ p^4\mid C\) coefficientwise. On \(U_n\), put \(q=3s-h-1=3n-2p+1\), so \(1\le q\le s-1\). Only \(q<j\le s\) remain. For a polynomial \(T\) on those powers write \(C'=T+p^2C_1,\ B=-x^hT+p^2B_1\). Since \(X(X-x^h)T\) starts in degree at least \(2h+p+q+1=3n+1\), substitution in the original contact gives
\[
 A+XB_1+X^2C_1+x^h T(2f(w)-1)V=0\bmod p^2
\]
through degree \(3n\). For \(n<r\le2h\), apply row \(r+p\) minus \(1/9\) times row \(r\). These rows exist because \(2p-1\le3n\). The \(A,C_1\) columns are absent, and the \(B_1\) column cancels. The remaining row on \(T_j\) has coefficient \(V_{r-h-j+p}+V_{r-h-j}/9\), a fixed unit times \((r+1-j)^{-2}\bmod p\). Both offsets are regular. A sum of such double poles for \(v=s-q\) distinct \(j\)'s has numerator degree at most \(2v-2\) over a common denominator. The \(h-s\ge2v-1\) distinct rows give at least \(2v-1\) zeros away from the poles. At each pole the cleared identity gives \(T_j=0\bmod p\). Dividing the same linear congruences by \(p\) proves \(T_j=0\bmod p^2\). This derives the filtration on the whole chosen band directly from the equations.

### The sparse contact modulo \(p^2\)

Use \(b=B/p^2,\ c=C/p^4\). Through degree \(3n\) the exact map on \(v=(A,b,c)\) is
\[
 Mv=M_0v+p^2M_1v+p^4M_2v,\quad
 M_0v=A+bX+cX^2,\quad M_1v=(b+2cX)V,\quad M_2v=cV^2 .
\]
The joint primitivity of the original triple and its filtration imply that at least one coefficient of \(A\) is a \(p\)-unit. Let \(t=3n-2p\). Rows of \(M_0\) in a fixed residue \(0\le r<p\) have exponents \(r,r+p\) and, for \(r\le t\), \(r+2p\). Here \(r+p\le3n\) throughout the band. The following table displays their nonzero columns. Rows which use a third exponent are truncated when \(r>t\).

| Residues | Column relations in row order |
| --- | --- |
| \(0\le r<s\) | \(A_r,\ b_{r+h+1}+c_{r+1},\ b_{r+h+1}/9+2c_{r+1}/9\) |
| \(s\le r<h\) | \(A_r,\ c_{r+1},\ 2c_{r+1}/9\) |
| \(h\le r<n\) | \(A_r+b_{r-h},\ b_{r-h}/9+c_{r+1},\ b_{r-h}/25+2c_{r+1}/9\) |
| \(r=n\) | \(A_n+b_s,\ b_s/9\) |
| \(n<r\le2h\) | \(b_{r-h},\ b_{r-h}/9\) |

At \(r=2h\), the candidate column \(c_0\) is absent. These rows follow by retaining \(1,w/9,w^2/25\) in \(f(w)\) and \(1,2w/9\) in \(f(w)^2\) at the indicated degrees. A two-row free column in the first interval and one in the third interval are, respectively,
\[
 U_k=(0,-x^{h+1+k},x^{1+k}),\qquad
 J_k=(9x^{h+k},-9x^k,x^{h+1+k}).
\]
A third row kills \(U_k\) with unit pivot \(1/9\). A third row on \(J_k\) imposes a coefficient equal to a unit times \(31\), since \(1/25-2/81=31/2025\). Each free column has its own \(c\)-coordinate equal to one.

On \(L_n\), \(t\ge s-1\), so every \(U\) column is eliminated. The first two rows of the third block impose the \(J\) proportions even at \(p=31\), where a third row can retain \(p\)-torsion modulo \(p^2\). Consequently for \(\varepsilon=(-1)^h\) and \(J=\sum_k(-1)^k j_k\),
\[
 (A(-1),b(-1),c(-1))\equiv (9\varepsilon,-9,-\varepsilon)J\pmod{p^2}.   \tag{2}
\]
The three units multiply the same residue. If \(v_p(J)<2\), the three scaled valuations are \(v_p(J)\), and the raw endpoint valuations are \(v_p(J)+(0,2,4)\). Otherwise all scaled valuations are at least two. Dividing by their **unscaled** common gcd proves (1), including its assertions at \(\tau_p=2\).

On \(U_n\), \(t=q-1\). The full free columns are \(J_0,\ldots,J_{s-1}\) and \(U_q,\ldots,U_{s-1}\). If \(U=\sum_k(-1)^k u_k\), their endpoint is
\[
 (9\varepsilon J,\ \varepsilon U-9J,\ -U-\varepsilon J)\pmod{p^2}.       \tag{3}
\]
The two different endpoint directions explain why the stronger lower-band survival law applies on its stated interval.

### Degree drops, reducible quadratics and a prime-index ray

If \(\tau_p\le1\) on \(L_n\), divide (2) by the common \(p^{\tau_p}\) and the remaining unit in \(d_n\). The reduction of \(P_n(Y/p^2)\) is proportional to \(Y^2+9\varepsilon Y-9\), with nonzero leading coefficient and discriminant \(117=9\cdot13\). If \((13/p)=-1\), a rational root would be \(p\)-integral after making the polynomial monic over \(\mathbb Z_{(p)}\), and would reduce to a root of this irreducible quadratic. Thus \(P_n\) has exact degree two and is irreducible in this case.

For every reducible quadratic endpoint, \(p^2\mid d_n\) for every such inert \(p\in L_n\). For a degree drop with \(C(-1)=0\), (2) gives \(p^2\mid d_n\) for **every** \(p\in L_n\). The same conclusion holds on the repeated-root subclass apart from \(p=13\), since 117 is a unit at every other prime in this band. By quadratic reciprocity the inert primes occupy six of the twelve nonzero classes modulo 13. The fixed-modulus prime number theorem gives weighted mass \(n/6+o(n)\) there and \(n/3+o(n)\) in \(L_n\). It follows that \(\log d_n\ge(1/3-o(1))n\) along reducible quadratics and \(\log d_n\ge(2/3-o(1))n\) along degree drops or squares, whenever the respective subsequence is unbounded. In each case the lower bound already holds for the logarithm of the part of the actual three-coefficient gcd supported on primes in \(L_n\). [Quadratic reciprocity](https://dlmf.nist.gov/27.9.E3) · [Kedlaya, prime number theorem in progressions, Theorem 5](https://kskedlaya.org/18.785/dirichlet.pdf#page=5)

The [projected calculation](rank.md) also gives \(p\nmid d_{p-2}\) for every prime \(p\ge53\). Thus there are infinitely many actual irreducible quadratic endpoints at these indices for inert primes. This single prime per index contributes \(O(\log n)\) to the logarithmic budget. No claim about the primitive height of this ray follows.
