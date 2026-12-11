# The specialization gcd through the sixth power

## Rate and statement

Let \(F(z)=\sum_{j\ge0}(-1)^j z^j/(2j+1)^2\), so \(F(1)=G=L(2,\chi_{-4})\). Take jointly primitive integer polynomials \(A,B,C\) of degrees at most \(n\), with \(C(0)=0\) and \(A+BF+CF^2=O(z^{3n+1})\). Here joint primitivity means that the gcd of **all** their polynomial coefficients is one. For endpoints not all zero put
\[
 (a,b,c)=\pm(A(1),B(1),C(1))/d_n,\quad
 d_n=\gcd(A(1),B(1),C(1))>0,\quad H_n=|a|+|b|+|c|.
\]
Choose the sign making the highest nonzero coefficient positive. The bounds below hold for every such triple. They require neither uniqueness nor an estimate of its real value.

For odd primes \(p\le 2n+1\) write \(h=(p-1)/2,\ n=mp+d,\ 0\le d<p\). Let \(S_n\) consist of exactly those odd primes satisfying \(m\le32\) or \(d>h\). Write
\[
 M_j(n)=\sum_{\substack{p\in S_n\\p^j\mid d_n}}\log p,\qquad
 W=\frac{65}{33}+\sum_{m=33}^\infty
       \left(\frac1{m+1/2}-\frac1{m+1}\right)=1.984733713812162\ldots .
\]
**Proved here.** As \(n\to\infty\) through indices with \(c\ne0\),
\[
 \log |c|+M_5(n)+M_6(n)\ \ge\ (2W-o(1))n,\qquad
 \log(d_{n,S}|c|^2)\ \ge\ (6W-o(1))n.                              \tag{1}
\]
Here \(d_{n,S}=\prod_{p\in S_n}p^{v_p(d_n)}\) is the part of the actual gcd supported in the covered bands. Either left side may be weakened by using \(H_n\) for the absolute leading coefficient. On genuine linear specializations (\(c=0,\ b\ne0\)), (1) holds with \(|b|\) as leading coefficient, \(M_3+M_4\) in the first inequality and \(4W\) in the second. A nonvacuous instance of the quadratic bounds is \(n=q-1\) through all sufficiently large primes \(q\), as checked below. The sums on that ray still range over **all** primes in \(S_n\).

**Conditional degree implications.** Assume #38's specialized nonvanishing and #95's exact normalized rate \(\log(|P_n(G)|/H_n)=-2\Lambda n+o(n)\), for \(P_n(X)=a+bX+cX^2\) and \(\Lambda=-\tfrac94\log(\sqrt[3]2-1)\). On any unbounded quadratic-specialization subsequence with \(\log H_n/n\le T-\eta,\ \eta>0\),
\[
    M_5/n\ \ge\ W-T/2+\eta/2-o(1).                               \tag{2}
\]
For a linear specialization use \(M_3\). The two height tests and the stronger joint mass requirement are as follows. [#38, shifted remainder, section 2](https://github.com/alephnan/CatalanTranscendence/blob/af6d32c31100d385f2724ba8c069b1099d35a5d0/approaches/periods/work/PER-proposal-alephnan-20261124-hermite-normality/kernels.md) · [#95, equations (25)–(32)](https://github.com/alephnan/CatalanTranscendence/blob/8f99afcdfd32b2a2a2ed98eee70ab4a94c006bc8/approaches/periods/work/PER-proposal-alephnan-20261128-hermite-arithmetic/dual.md)

| Conditional target | \(T\) | Required \(M_5/n\), before \(\eta/2-o(1)\) | Required \((M_5+M_6)/n\), before \(\eta-o(1)\) |
| --- | ---: | ---: | ---: |
| Exclude exact degree two | \(\Lambda=3.031599033741\ldots\) | \(0.468934196941\ldots\) | \(0.937868393883\ldots\) |
| Exclude every algebraic degree | \(2\Lambda/3=2.021066022494\ldots\) | \(0.974200702565\ldots\) | \(1.948401405130\ldots\) |

On the same height-winning quadratic indices, (1) also requires \(\log d_{n,S}/n\ge 6W-2T+2\eta-o(1)\). Before the margin this is \(5.845204215390\ldots\) for degree two and \(7.866270237884\ldots\) for all degrees. These bounds require the stated growth even after discarding every prime outside \(S_n\).

The resultant lower bound for an algebraic number of exact degree two is \(H_n|P_n(G)|\gg_G1\) for nonzero values and polynomial degree at most two. For all degrees Schmidt's theorem gives \(w_2(\xi)=\min(2,\deg(\xi)-1)\) for real algebraic \(\xi\); replacing maximum height by the equivalent coefficient sum changes the bound by a constant. Bounded-height subsequences would repeat a fixed nonzero normalized value, contradicting the assumed rate. These facts give the two strict cutoffs. A constant endpoint has normalized modulus one, so it occurs only finitely often under that rate. The arithmetic inequalities alone give neither upper heights nor a degree exclusion. [DET-0001](../../README.md) · [Bugeaud and Evertse, definition and (1.1), p. 334](https://journals.sns.it/index.php/annaliscienze/article/download/174/167/393#page=2)

## A local relation for the original endpoints

For the rest of the proof set \(x=-z,\ f(x)=F(-x)\) and use \(A,B,C\) for the polynomials in \(x\). Their original endpoint is now \(-1\). Fix an integer \(K\). For sufficiently large \(n\) and \(p\in S_n\) with \(m\le K\), the following assertions are uniform. Work in \(\mathbb Z_{(p)}\). Coefficientwise \(p^2\mid B,\ p^4\mid C\) by the [filtration proof](filtration.md). Put \(u=B/p^2,\ v=C/p^4,\ \varepsilon=(-1)^h\). Let \(A_e,u_e,v_e\) denote values at \(-1\).

There are rational coefficients \(\alpha,\beta\), depending only on \(m\) and the side of \(d=h\), integral at \(p\) with \(\beta\) a unit, for which
\[
 v_e\equiv\alpha A_e+\beta\varepsilon u_e\pmod {p^2}.              \tag{3}
\]
To see its effect on the **actual** gcd, write \(B_e=p^2u_e,\ C_e=p^4v_e\). Then \(C_e\equiv p^4\alpha A_e+p^2\beta\varepsilon B_e\bmod p^6\), so for every \(1\le k\le6\),
\[
       p^k\mid d_n\quad\Longleftrightarrow\quad
       p^k\mid A_e\ \text{ and }\ p^{(k-2)_+}\mid u_e.             \tag{4}
\]
No rank assumption on a subsequent projected contact matrix enters (4).

For \(\tau=v_p(d_n)\), both right-hand coordinates in (3) are multiples of \(p^{\min(2,(\tau-2)_+)}\). Therefore
\[
 v_p(c)\ge F(\tau)=\bigl[4-\tau+\min(2,(\tau-2)_+)\bigr]_+ .
\]
Its values at \(\tau=0,1,2,3,4,5,\ge6\) are \(4,3,2,2,2,1,0\). On a linear drop \(v_e=0\), the unit \(\beta\) in (3) gives \(v_p(u_e)\ge\min(2,\tau)\). Hence \(v_p(b)\ge[2+\min(2,\tau)-\tau]_+\). In particular the leading quadratic coefficient retains two powers through \(\tau=4\), and the leading linear coefficient retains two through \(\tau=2\).

## Grouping rows by their exponent modulo \(p\)

Write \(w=x^p\) and \(X=x^hf(w)\). Through degree \(3n\), \(p^2 f(x)=X\pmod {p^2}\). Consequently
\[
                         A+u X+v X^2=0\pmod {p^2,x^{3n+1}}.       \tag{5}
\]
For a fixed \(0\le r<p\), split the three coefficient polynomials \(A,x^hu,x^{2h}v\) by their actual exponent \(r+jp\), obtaining \(x^r(P_r(w),Q_r(w),R_r(w))\). The contact in this block has \(3m+1+\lfloor(3d-r)/p\rfloor\) initial zero coefficients in \(P_r+Q_rf+R_rf^2\). The allowed powers of \(w\) are
\[
\begin{array}{c|c}
 P_r&0,\ldots,m-1+\mathbf1_{r\le d}\\
 Q_r&t,\ldots,t+m-1+\mathbf1_{s\le d},\quad
 t=\mathbf1_{r<h},\quad s=(r-h)\bmod p\\
 R_r&1,\ldots,m+\mathbf1_{r<d}.
\end{array}
\]
Empty ranges give zero polynomials. Indeed \(x^{2h}v=x^{p-1}v\) has support from \(p\) to \(p-1+n\) since \(v(0)=0\); this also gives the last row when \(r=p-1\).

Each block embeds, up to a simultaneous factor \(w\) or its inverse, into the space in the matching row below. Orders count zero Taylor coefficients, including the constant.

| Space | Degrees \(P,Q,R\) at most | Additional condition | Order |
| --- | --- | --- | ---: |
| \(V_-\), \(d<h\) | \(m-1,m,m\) | | \(3m\) |
| \(V_0\), \(d=h\) | \(m,m,m\) | | \(3m+1\) |
| \(V_+\), \(d>h\) | \(m,m+1,m+1\) | \(R(0)=0\) | \(3m+2\) |

* If \(d<h\) and \(r\le d\), then \(t=1,\ s>d\). Both \(Q_r,R_r\) have zero constant and (5) forces \(P_r(0)=0\bmod p^2\). Divide all three by \(w\) in the coefficient ring modulo \(p^2\). There were at least \(3m+1\) jets. For \(r>d\) the block already fits \(V_-\).
* If \(d=h\) and \(r<h\), the same division works and \(3d-r\ge p\). For \(r\ge h\), degrees are bounded by \(m\) and \(3d-r\ge0\).
* If \(d>h\), all degrees fit \(V_+\) unless one more jet is needed. In that case \(\lfloor(3d-r)/p\rfloor=0\), so \(r>3d-p>d\). The degrees are then at most \(m-1,m,m\). Multiplication by \(w\) gives the required order and degrees.

The three evaluation rows on each space send its coefficient vector to \(P(-1),Q(-1),R(-1)\). Each space has exactly two more columns than contact rows. For \(m\le32\), append the \(P,Q\) evaluation rows to the jet matrix and then, in a separate determinant, the \(P,R\) rows. Both determinants are nonzero rational numbers for every space used. This finite lemma follows by ordinary elimination modulo the prime \(1000003\) in [the certificate](replay.py). The columns are the listed powers in series order \(1,f,f^2\). Jet entry \((i,(j,\ell))\) is \([w^{i-\ell}] f^j\), with negative subscripts zero. All coefficients have denominators prime to the auxiliary prime. The positive result for each of the 196 modular determinants proves nonvanishing over \(\mathbb Q\). For \(m=0\) only \(V_0,V_+\) occur. The complete residue table can be printed with `--residues`. At \(m=32\) the \((PQ,PR)\) pairs in table order are \((729072,45601),(662338,160592),(335696,163552)\).

For each fixed matrix, all sufficiently large variable primes \(p\) preserve those two nonzero determinants as units. Inverting the jet matrix augmented by \(P,Q\) now expresses \(R(-1)\) as a fixed linear combination of \(P(-1),Q(-1)\) modulo \(p^2\) on *every* modular jet solution. The determinant with \(P,R\) shows that the coefficient of \(Q(-1)\) is a unit. For \(m>32\) and \(d>h\) a [direct polynomial identity](odd.md) supplies the same assertion at every fixed \(m\). No lift of the modular vector to a rational solution is required in either argument.

Evaluation at \(w=-1\) changes all three signs together under the block's multiplication or division by \(w\). The block sums with weights \((-1)^r\) give exactly \((A_e,\varepsilon u_e,v_e)\) since \(p\) is odd. This proves (3). For instance the normals in these coordinates are \((1,1,1)\) at \(m=0,d=h\), \((10,9,9)\) at \(m=0,d>h\), and \((3004,2754,2529)\) at \(m=1,d<h\).

## Prime mass and order of limits

For each fixed \(K\ge32\), take all primes in \(S_n\) with \(m\le K\). Their logarithmic mass divided by \(n\) tends to
\[
 W_K=\frac{65}{33}+\sum_{m=33}^{K}
   \left(\frac1{m+1/2}-\frac1{m+1}\right).
\]
The initial band is \(n/33<p\le2n+1\). Each extra interval is \(n/(m+1)<p\le (2n-1)/(2m+1)\). The prime number theorem applies separately to these finitely many endpoints. All fixed rational exceptional primes disappear as \(n\) grows. The omitted primes have \(p\le n/(K+1)\). Taking \(n\to\infty\) before \(K\to\infty\) gives the displayed \(W\), which also equals \(65/33+2\log2-2H_{66}^{\rm harm}+2H_{33}^{\rm harm}\), with \(H_j^{\rm harm}=\sum_{k=1}^j1/k\). [Prime number theorem](https://dlmf.nist.gov/25.16.E3)

At each controlled prime, \(F(\tau)\ge2-\mathbf1_{\tau\ge5}-\mathbf1_{\tau\ge6}\) and \(\tau+2F(\tau)\ge6\). For \(c\ne0\), unique factorization gives \(\log|c|\ge\sum_{p\ {\rm controlled}}v_p(c)\log p\), and \(\log d_{n,S}\) contains each term \(\tau\log p\) on that set. Each fixed truncated band is sufficient since all mass terms on the left of (1) are nonnegative upon extension to \(S_n\). Pass through the two limits. For \(c=0,\ b\ne0\) the corresponding bounds are \(v_p(b)\ge2-\mathbf1_{\tau\ge3}-\mathbf1_{\tau\ge4}\) and \(\tau+2v_p(b)\ge4\). Formula (2) follows from \(M_6\le M_5\). Using only the finite matrices would give \(W=65/33\) and fifth-power thresholds \(0.453897452826\ldots\) and \(0.959163958449\ldots\).

A nonzero rational solution exists at each index by the count of equations and unknowns, and can be made jointly primitive. At \(n=q-1\) for odd primes \(q>31\) sufficiently large, use (5) with \(p=q\). In residues \(r<h\) the three columns are \(1,wf,wf^2\) and their first three jets have determinant \(1/9\). For \(h\le r\le q-3\) they are \(1,f,wf^2\), with determinant \(2/81-1/25=-31/2025\). The final residue \(q-1\) has columns \(1,f\) and two independent jets. Only \(r=q-2\) remains, with two rows on \(1,f,wf^2\), kernel proportional to \((9,-9,1)\) in **coefficient** coordinates. Joint primitivity and the polynomial filtration force some \(A\)-coefficient to be a \(q\)-unit. Its surviving block gives a unit value of \(v_e\) and of \(A_e\). Thus \(c\ne0\), independently of the analytic hypotheses. The single prime \(q\) supplies the degree check; (1) supplies the mass bound across \(S_{q-1}\). This rechecks the part of #102 needed here. [#102, Theorem 3](https://github.com/alephnan/CatalanTranscendence/blob/ac867b67a4b908d31844d56b048a3b2171fc8230/approaches/periods/work/PER-proposal-alephnan-20261128-hermite-height/specialization.md)

**Open.** To obstruct a strict target using (2), one needs a corresponding upper bound on *actual* \(M_5/n\) for all candidate quadratic-specialization indices (and on \(M_3/n\) for linear drops). A strict gap below the quadratic threshold rules out a vanishing resultant score on that class under the analytic assumptions. For a positive degree conclusion one needs an upper bound on the actual primitive height along one infinite subsequence. Neither the local congruence nor abundant fifth powers alone gives that upper bound.
