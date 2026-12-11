# Rank, prime-index content and the cost of raw minors

Use the notation and sparse rows of the [local proof](band.md). This proof uses the exact contact equations through degree \(3n\). The open #109 develops a related construction for primes **above** this band's endpoint. Its conclusions and its CI are outside the hypotheses below. [Provisional #109, pinned](https://github.com/alephnan/CatalanTranscendence/tree/516ded2a60d23b6ac859a529455732b6f25d0ed1/approaches/periods/work/PER-proposal-alephnan-20261128-specialization-gcd)

## Projecting the next contact equations

Let \(\mathcal U\lambda\) express the free \(J,U\) columns of \(M_0\) in its kernel, and \(\mathcal L\) the independent linear relations among its rows. All complementary pivots in the [block table](band.md) are units in the ranges below. The full scaled triple is congruent to \(\mathcal U\lambda\bmod p^2\). Apply \(\mathcal L\) to \(M_0+p^2M_1+p^4M_2\) and divide by \(p^2\). This gives
\[
             \mathcal L M_1\mathcal U\lambda=0\bmod p^2 .                 \tag{4}
\]
The reduced vector is nonzero modulo \(p\), since the full \(A\) has a unit coefficient. After invertible row and column scalings the projection of (4) modulo \(p\) is \(K_{ij}=(x_i-y_j)^{-2}\) with \(N\) poles and \(N-1\) row nodes.

**Lower part.** Omit \(p=31,47\) for this rank calculation. Write \(t=3n-2p,\ k_0=\max(0,t-h+1)\). The free columns are \(J_k\) for \(k_0\le k<s\), and \(N=s-k_0\). There are exactly two kinds of surplus rows.

| Residues | Row functional | Node \(x_r\) |
| --- | --- | --- |
| \(n<r\le2h\) | \(\mathrm{row}_{r+p}-\mathrm{row}_r/9\) | \(2(r-h)\) |
| \(s\le r\le\min(t,h-1)\) | \(\mathrm{row}_{r+2p}-(2/9)\mathrm{row}_{r+p}\) | \(2r+1\) |

These are the high single-\(b\) and middle \(A,c\) blocks, respectively. The other row blocks have full row rank. The relations have distinct omitted rows, and their total count is \(N-1\) because the source has one more column than rows. Empty row intervals are allowed. The poles \(y_k=2k\) are all smaller than the row representatives, which are distinct modulo \(p\).

Indeed \(M_1J_k=x^k(-9+2x^pf(x^p))V\). For the first row functional its entry is \(3V_{r-k}-9V_{r+p-k}\). For the second it is \(-9V_{r+2p-k}+4V_{r+p-k}-(2/9)V_{r-k}\). The offsets are regular and their \(V\) values coincide modulo \(p\). This yields row multipliers \(-6\) and \(-47/9\) on \(K\). If \(p\mid d_n\), equation (2) of the [local proof](band.md) forces \(\sum(-1)^k j_k=0\bmod p\). Therefore \(K\) with this one endpoint row appended must be singular. This is a one-way implication, including at deficient projected primes.

On the ray \(n=p-2,\ p\ge53\), \(s=h-1,\ k_0=h-4\) and \(N=3\). With the middle row first, the high row second, and a harmless common sign for the endpoint row, the augmented determinant is
\[
 \det\begin{pmatrix}
   1/7^2&1/5^2&1/3^2\\
   1/8^2&1/6^2&1/4^2\\
   1&-1&1
 \end{pmatrix}=-3509/3175200,\qquad 3509=11^2\cdot29.
\]
Its numerator and denominator are units at these primes. Hence \(p\nmid d_{p-2}\) and the primitive valuations are exactly \((0,2,4)\). Full projected row rank also implies full characteristic-zero contact rank by the elimination below. A rational kernel line exists, and its primitive generator has nonzero endpoint by the augmented calculation. This proves the ray statement without importing the global normality theorem. The earlier #102 ray is \(n=p-1\). [#102 ray, submitted head](https://github.com/alephnan/CatalanTranscendence/blob/ac867b67a4b908d31844d56b048a3b2171fc8230/approaches/periods/work/PER-proposal-alephnan-20261128-hermite-height/specialization.md)

**Upper part.** Put \(q=3s-h-1\). The only row relations are the first ones in the table, indexed by \(r=h+s+i,\ 1\le i\le h-s\). The number of columns is \(N=2s-q=p-n\). The nodes are \(x_i=2(s+i)\). The pole set is
\[
 E=\{2k:0\le k<s\}\ \cup\ \{2k+1:q\le k<s\}.
\]
All representatives are distinct and \(0\le y_j< x_i<p\). On \(J_k\) the entry of (4) is \(3/(a+p)^2-9/(a+3p)^2,\ a=2(s+i)-2k\). On \(U_k\) it is \(1/(a+2p)^2+1/(9a^2),\ a=2(s+i)-2k-1\). To check the second identity use \(M_1U_k=x^{h+1+k}(2f(x^p)-1)V\). The reduced column multipliers are \(-6\) and \(10/9\). Form \(W(T)=\sum_{j\in E}w_jT^j\) with \(w_{2k}=-6j_k,\ w_{2k+1}=10u_k/9\). If \(p^3\mid d_n\), then \(A(-1)=0\bmod p\) and \(b(-1)=0\bmod p\), so (3) gives \(J=U=0\bmod p\). Equivalently \(T^2+1\) divides \(W\). Thus a cube requires a nonzero vector annihilated by \(K\) and both parity evaluation rows. Full rank of this augmentation guarantees \(v_p(d_n)\le2\).

## A uniform finite-field rank bound

**Theorem 2 (proved here).** In either piece let \(k=\dim_{\mathbb F_p}\ker K\). Then \(k^2\le N\). In the upper piece the dimension \(b\) of the kernel after appending both evaluation rows satisfies \(b(b+1)\le N\).

More generally, take \(D<p\) distinct poles \(y_j\), \(m\) distinct nodes disjoint from them, and let \(a\) independent vectors satisfy the squared-Cauchy row conditions. Set \(Q(X)=\prod_j(X-y_j)\) and \(f_w(X)=\sum_jw_j/(X-y_j)\). Then \(f'_w(x_i)=0\). The polynomials \(Q\) and \(Q f_w\) span an \((a+1)\)-plane of degree at most \(D\), by partial fractions and comparison of degree. Its ordinary Wronskian is nonzero. In a basis of distinct degrees \(e_0<\cdots<e_a\le D<p\), the leading coefficient is a nonzero product of leading coefficients and the Vandermonde in the \(e_i\). Its degree is at most \((a+1)(D-a)\) by summing the \(a+1\) largest possible degrees and subtracting \(0+\cdots+a\).

At each node \(x\), \(Q(x)\ne0\). Subtract \(f_w(x)Q\) from \(Qf_w\). The resulting \(a\) independent polynomials vanish to order at least two because \(f'_w(x)=0\). Local elimination gives a basis with orders at least \(0,2,3,\ldots,a+1\). Differentiating \(j\) times decreases order by at most \(j\), so the Wronskian has order at least \(a\) there. Therefore
\[
                         ma\le(a+1)(D-a).
\]
Taking \(D=N,\ m=N-1,\ a=k\) proves \(k^2\le N\). The bound does not require real positivity. The replay exhibits equality for a general four-pole matrix over \(\mathbb F_{19}\).

In the upper piece write \(W=(1+T^2)H\). The support of \(H\) is contained in the \(N-2\) possible poles \(0,2,\ldots,2s-4\) and \(2q+1,2q+3,\ldots,2s-3\). The early missing odd coefficients stay zero by triangular division. In partial fractions \(f_W(X)=f_H(X)+f_H(X-2)\). Along \(x_i=2(s+i)\) for \(i=0,\ldots,N-1\), the derivative equations therefore make \(f_H'(x_i)=(-1)^i f_H'(x_0)\). At least \(b-1\) independent \(H\)'s have this common scalar zero, imposing \(N\) derivative zeros with only \(N-2\) possible poles. If \(b\ge1\), apply the displayed inequality with \(a=b-1,\ D=N-2,\ m=N\) to get \(b(b+1)\le N\). For \(b=0\) the claim is immediate.

## Raw minors and actual gcds

For a single integral normalization at every prime let \(D_n=\operatorname{lcm}(1,3,\ldots,6n+1)^2\) and form the integer matrix sending \((A,b,c)\) to the first \(3n+1\) Taylor coefficients of \(A+bD_nf+c(D_nf)^2\). It has \(r=3n+1\) rows and \(r+1\) columns. Write \(\Delta_r\) for the positive gcd of its maximal minors when its rational row rank is \(r\). Since \(v_p(D_n)=2\) in \(\mathcal B_n\), unit rescalings identify it locally with \(M\). In unit bases \(M_0\) is a unit identity block and a zero block with \(N\) free columns. Eliminating the same unit pivots in \(M\) leaves an \((N-1)\times N\) matrix
\[
              p^2\big(\mathcal L M_1\mathcal U+O(p^2)\big).
\]
Here \(O(p^2)\) means a matrix in \(p^2\mathbb Z_{(p)}\). This follows by block elimination, since the off-diagonal blocks after the change of basis are multiples of \(p^2\). The rank of its first reduced coefficient is the rank of \(K\). Thus every maximal minor is divisible by \(p^{2(N-1)}\). For full row rank over \(\mathbb Q\), equality in \(v_p(\Delta_r)\ge2(N-1)\) holds precisely at projected full row rank. At most \(\lfloor\sqrt N\rfloor-1\) of the remaining \(N-1\) Smith exponents can exceed two. This counts exponents and gives no upper bound on their sum.

For \(v=p/n\), the leading values of \(2(N-1)/n\) are \(4(v-1)\), \(2-v\) and \(2(v-1)\) on the intervals with successive endpoints \(1,6/5,4/3,3/2\). The first two follow from \(N=s-\max(0,t-h+1)\). Finite rounding of endpoints changes the normalized sum by \(o(1)\). Partial summation with the prime number theorem gives
\[
 \sum_{p\in\mathcal B_n,\ p\ne31,47}2(N-1)\log p
  =\left(\frac{2}{25}+\frac{22}{225}+\frac5{36}+o(1)\right)n^2
  =\left(\frac{19}{60}+o(1)\right)n^2 .
\]
This is a lower bound on the logarithmic content common to all raw maximal minors, along any unbounded sequence with full row rank. It holds in particular on the proved ray. For other indices, the statement that this gcd is positive on *every* index uses the global normality input if invoked. [Prime number theorem](https://dlmf.nist.gov/25.16.E3)

In the **original** integer variables let \(T\) be any full-row-rank integer row clearing of the rational contact matrix, and let \(e_A,e_B,e_C\) be the endpoint functionals. The signed maximal cofactor vector divided by \(\Delta_r(T)\) is the jointly primitive generator, so
\[
 d_n=\frac{\gcd_{i=A,B,C}|\det[T;e_i]|}{\Delta_r(T)} .
\]
Here \([T;e_i]\) denotes appending one row. For the \(D_n f\) coordinates one must also restore the column scalings \(1,D_n,D_n^2\) and divide the resulting full tuple by its joint coefficient gcd. The certified \(d_n\)'s come from solving the original contact and taking the gcd of **all three** raw endpoint values after full normalization.

At a prime with \(\operatorname{rank}K=N-1\), subject to the lower-piece exceptions \(p=31,47\), every nonzero Smith invariant of the local scaled matrix has exponent at most two. The maximum is two when \(N\ge2\) and zero when \(N=1\). This gives the separate bound \(v_p(d_n)\le 2+2\deg P_n\le6\). In fact the three **scaled** endpoints cannot all be zero modulo \(p^3\). Otherwise the coefficient triples modulo \(p^3\) factor through \(x+1\) as \((x+1)R\), with \(\deg R_i\le n-1\) and \(R_c(0)=0\). The element \(x+1\) is a unit in truncated jets. Thus \(R,xR\) both solve contact modulo \(p^3\), with independent reductions modulo \(p\) because the original triple has a unit coefficient. In Smith coordinates the mod-\(p\) reductions of all solutions modulo \(p^3\) lie on a single line, a contradiction. The original endpoint of degree \(j\) has an extra factor \(p^{2j}\), giving the claimed degree-sensitive bound. This still permits the exponents that affect the height test.

Already at \(n=56,p=71\), the projected rank is 19 on 20 rows and adjoining the endpoint row gives rank 20 on 21 columns. Direct reduction of the full contact system yields \(v_{71}(d_{56})=0\). At \(n=70,p=97\) one has full projected row rank, a vanishing first endpoint digit, and \(v_{97}(d_{70})=1\). These exact controls rule out replacing the lifting conditions by a blanket full-rank or unit-gcd assertion. [Certificates and normalization](checks.md)
