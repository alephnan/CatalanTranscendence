# A critical pair of positive moment forms at each independent scale

The exact image in [Lemma 4](correction.md) also permits a different irreducible construction in which the quadratic score sits precisely at the unaccounted primitive content. Its positive representatives can have large degrees. At least one of the two slopes in each unimodular pair is odd. By (1a), positive realization of that form with value at most $4/N_i$ requires degree $\gg N_i^{1/4}$. Here the arithmetic data are obtained from actual continued fractions of $G$.

**Theorem 7.** For each fixed $r\ge2$, there is an infinite set of convergent indices and a fixed positive definite integer symmetric $B$ such that the following holds. Independently choose any $r$ indices from this set, with convergent denominators $N_1\le\cdots\le N_r$. The polynomial
$$
 J(X)=\det(\operatorname{diag}(U_i(X))+\operatorname{diag}(V_i(X))B)
$$
constructed below has integer coefficients, primitive positive-leading part $P=J/c$ with $c=\operatorname{content}(J)>0$, and degree $r$. Every $U_i,V_i$ is exactly $L_X(h)$ for a nonnegative integer $h$. The single polynomial $P$ is irreducible and has $r$ distinct real roots below $G$. In order of decreasing distance their gaps satisfy
$$
 \delta_i\asymp_B N_i^{-2},\qquad
 \operatorname{lc}(P)\asymp_B\frac{\prod N_i}{c},\qquad
 P(G)\asymp_B\frac1{c\prod N_i},\qquad
 \operatorname{lc}(P)P(G)\asymp_B c^{-2}.                             \tag{8}
$$
The constants are independent of all the ratios of the chosen denominators. In particular, at these arbitrary independent indices unbounded $c$ would exclude *exact degree two* for $G$. The discriminant calculation below shows that such content would require separated scales. Unbounded content is open for the actual indices.

**Proof.** Choose any fixed $B$ as in Corollary 2 with irreducible characteristic polynomial modulo two. In every rank one obtains such a matrix from multiplication by a primitive element of $\mathbb F_{2^r}$ in an orthonormal basis of the trace pairing, followed by an integral symmetric lift and a sufficiently large even diagonal translation. The predecessor gives the trace-pairing construction, including the existence of that basis. [Separated-supports Theorem 3, construction of the matrix](https://github.com/alephnan/CatalanTranscendence/blob/e56ecbb1d57f2101c2925be43819bbe82352181c/approaches/determinants/work/DET-proposal-alephnan-20261125-separated-supports/irreducible.md)

Choose any convergent $P_*/Q$ above $G$, with preceding convergent $T/S$ below $G$ (discard the first finitely many indices). Thus $P_*S-QT=1$. Put $N=Q$, $\varepsilon=QG-P_*<0$, $e=SG-T>0$. The continued-fraction identities give
$$
 (Q+S)^{-1}<e<Q^{-1},\qquad |\varepsilon|<e.
$$
Indeed expressing $G$ through its next complete quotient writes the previous error as $1/(Q+S/t)$ and the new absolute error as $e/t$, with $t>1$. Use either of the following conventions throughout a construction:
$$
 (U,V)=\big(SX-T,\ (Q+S)X-(P_*+T)\big),\quad\text{or}\quad
 (U,V)=\big((Q+4S)X-(P_*+4T),\ (Q+3S)X-(P_*+3T)\big).
$$
Write $U=aX-b, V=dX-f$. In both conventions $d\asymp N$ and $0<a/d<2$. The two values at $G$ are positive and at most $4/N$. In the first convention they are $e$ and $e+\varepsilon$, and the second of these can be much smaller than $1/N$. Their integral coefficients permit the positive representations in Lemma 4. Their coefficient matrix on $(X,1)$ has determinant $bd-af=QT-P_*S=-1$. Among all upper convergents choose any of the finitely many modulo-two matrix classes that occurs infinitely many times. Use this single class for the chosen $r$ rows. For $r=2$ every pair of upper indices with equal class has the stated conclusions, whether or not that class is known to recur.

Modulo two, the homogenized determinant is obtained from the irreducible binary form $\det(YI+ZB)$ by the same invertible linear change in $(Y,Z)$ in every row. An irreducible binary form of degree at least two has no projective root over $\mathbb F_2$, including the point at infinity, so the leading coefficient is odd and the ordinary polynomial is irreducible of full degree after dehomogenization. Gauss's lemma then gives rational irreducibility and characteristic-zero separability.

Put $D=\operatorname{diag}(1/d_i)$, $H=\operatorname{diag}(f_i/d_i)$, and $C=B+\operatorname{diag}(a_i/d_i)$. From $bd-af=-1$,
$$
 \frac{U_i(X)}{V_i(X)}=\frac{a_i}{d_i}+\frac{1}{d_i^2(X-f_i/d_i)}.
$$
Factoring the $V_i$ from the determinant and using $\det(I+AB)=\det(I+BA)$ gives the polynomial identity
$$
 J(X)=\left(\prod_i d_i\right)\det(C)\det(XI-H+DC^{-1}D).
$$
It follows first away from the finite set of poles and hence everywhere. The matrices $C,C^{-1}$ are bounded between fixed positive multiples of the identity. The positive eigenvalues of $GI-H+DC^{-1}D$ are exactly the root distances. The diagonal term $GI-H$ is positive and at most a fixed multiple of $\operatorname{diag}(N_i^{-2})$. The term $DC^{-1}D$ alone is between two positive fixed multiples of that diagonal. The two-sided min–max bounds give the first claim in (8), and the leading factor gives the second. Taking the product of the root gaps yields the remaining identities. If $G$ were quadratic, its primitive minimal polynomial would have nonzero resultant with every $P$ since their real evaluations are positive. The resultant and bounded degree/root locations preclude $\operatorname{lc}(P)P(G)\to0$. This proves the conditional degree exclusion. [DET-0001](../../README.md)

**The effect of scale separation.** Set $R=\prod_{i<j} N_j/N_i$. Write $q=\operatorname{lc}P$. The nonzero integer discriminant gives
$$
  1\le |\operatorname{disc}P|
  =q^{2r-2}\prod_{i<j}(\delta_i-\delta_j)^2
  \ll_B R^2/c^{2r-2}.
$$
Indeed $|\delta_i-\delta_j|\ll_B N_i^{-2}$ for $i<j$, and the exponent of $N_i$ after substitution from (8) is $2(2i-r-1)$. Thus $c^{r-1}\ll_B R$, and $c$ stays bounded whenever $N_r/N_1$ is bounded. On the other hand positivity and (8) imply
$$
 \prod_{k=0}^{r} \frac{|P^{(k)}(G)|}{k!}
 \asymp_B q^{r+1}\prod_{i=1}^{r}\delta_i^{\,r+1-i}
 \asymp_B R/c^{r+1}.
$$
The first comparison follows by bounding the elementary symmetric function of degree $k$ between $\delta_1\cdots\delta_k$ and $\binom rk\delta_1\cdots\delta_k$. Consequently, if $N_1\to\infty$ and $R/c^{r+1}\le H(P)^{-\eta}$ infinitely often for some fixed $\eta>0$, the one-sided Subspace Theorem argument excludes every algebraic degree. The ratio $R$ shows precisely how separated scales change both bounds. [Separated-supports Theorem 5](https://github.com/alephnan/CatalanTranscendence/blob/e56ecbb1d57f2101c2925be43819bbe82352181c/approaches/determinants/work/DET-proposal-alephnan-20261125-separated-supports/criteria.md)

**The exact content test when $r=2$.** Choose $B=\left(\begin{smallmatrix}2&1\\1&3\end{smallmatrix}\right)$, positive definite with irreducible characteristic polynomial $X^2+X+1\bmod2$. In the ordered pair $(U_1,V_1)$, write $(U_2,V_2)^{\mathsf T}=M(U_1,V_1)^{\mathsf T}$ with $M=\left(\begin{smallmatrix}u&v\\w&z\end{smallmatrix}\right)\in\mathrm{SL}_2(\mathbb Z)$. Unimodular changes of the two binary variables preserve the gcd of the three coefficients, in both directions. Expanding $(U_1+2V_1)(U_2+3V_2)-V_1V_2$ gives
$$
 c=\gcd(u+3w,\ v+3z-w,\ 2w-z).                                     \tag{9}
$$
The gcd is taken positively. Indeed the original coefficient triple is $(u+3w,\ v+3z-w+2(u+3w),\ 2(v+3z)-z)$, and integer elementary operations give (9). Equivalently an integer $h>0$ divides $c$ exactly when
$$
 M\equiv w\begin{pmatrix}-3&-5\\1&2\end{pmatrix}\pmod h .             \tag{10}
$$
In that case the determinant gives $w^2\equiv-1\pmod h$, so all odd prime factors of the content are $1\bmod4$. Equal classes modulo two make $c$ odd. A same-index pair has $M=I$, $c=1$ and realizes the critical rate without any content saving. The new obligation (10) is a congruence on products of actual complete-quotient transition matrices. Finite occurrences can be checked without treating them as unbounded.

## Certified content and finite discriminant regions

Use zero-based indices, with $a_0=0$ for $G$. The replay computes a strict fixed-point enclosure of width below $2^{-98304}$, using directed integer rounding in the positive Euler transform of the defining moments. Specifically it scales the initial plain/log moments (both one) to $2^{98304+17+8}$, rounds each positive recurrence and partial-sum update outward, and bounds the geometric tail after $98310$ terms by $2^{-98310}$. The common ordinary continued-fraction prefix of its two rational endpoints has **28,843 digits**. Positivity of each Euler moment and the explicit remainder in ENC-0001 justify the enclosure. The integer checker cross-checks the low-precision interval against the separate exact rational implementation of that result, and evaluates the four positive affine factors at both high-precision endpoints. It compares these to direct quadratic Horner evaluation at the same endpoints. [ENC-0001](../../../enclosures/README.md) · [Replay](critical_replay.py) · [Interval and content records](critical-certificate.json)

For the first, mediant convention in Theorem 7, the two indices $(517,21375)$ have primitive content **1,865**. Their primitive leading coefficient and value satisfy
$$
     5646306012\,2^{-49} < qP(G) < 5646306013\,2^{-49} .              \tag{12}
$$
For $(9285,15673)$ the content is 557. For the second convention at $(13969,23267)$, the content is **1,949**. These are finite examples of the same exact modular law (9). Even the small quadratic score in (12) has a product of its three divided derivatives exceeding $2^{35537}$, as the separated scales in the preceding formula permit. The full primitive ascending coefficients, height and coefficient length for each polynomial are recorded as hexadecimal integers. [Same-index control](polynomial-mediant-1-1.json) · [First mediant pair](polynomial-mediant-517-21375.json) · [Second mediant pair](polynomial-mediant-9285-15673.json) · [Shifted pair](polynomial-shifted-13969-23267.json) · [Scalar convergent](polynomial-convergent-15452.json)

For any primitive quadratic $aX^2+bX+c$ with $G$ as a root, take $a>0$ and $\Delta=b^2-4ac$. The irrationality of $G$ implies $\Delta>0$ and the two roots are distinct. Let $\beta$ be its conjugate. The tested $P$ is irreducible and $P(G)>0$, so the nonzero resultant gives
$$
 1\le a^2 |P(G)P(\beta)|\le qP(G)\big(\sqrt\Delta+4a/\min(N_1,N_2)^2\big)^2. \tag{13}
$$
Indeed for the stated $B$, $\lambda_{\min}(B)>1$, $d_i\ge N_i$, and $0<V_i(G)<3/N_i$ in both conventions. Therefore the eigenvalue bound in the proof of (8) gives $\max_i\delta_i\le4/\min(N_1,N_2)^2$. Use $|G-\beta|=\sqrt\Delta/a$ in the factorization of $P(\beta)$. The three nontrivial pairs in the order just listed exclude every such quadratic in each respective rectangle:

| Maximum discriminant | Maximum leading coefficient |
| ---: | ---: |
| 98,595 | $2^{1726}$ |
| 37,635 | $2^{31944}$ |
| 483 | $2^{47964}$ |

These finite rectangles can be enlarged by the scalar convergent in the same prefix. The entry $a_{15453}=69203$ gives the preceding convergent $p/N$ with $0<|NG-p|<1/(69203N)$. If $G$ satisfied the putative quadratic, the nonzero integer $a p^2+b pN+c N^2$ would obey
$$
 1\le |NG-p|\big(a|NG-p|+N\sqrt\Delta\big).
$$
For $a\le N^2$ and $\sqrt\Delta\le69202$ the right side is strictly below one. The exact denominator gives the simultaneously excluded bounds **$a\le2^{52900}$** and **$\Delta\le 4,788,916,804$**. This scalar calculation is an independent comparison within the finite range of actual data. Equations (8)–(10) are the infinite-sequence results.

A finite continued-fraction prefix alone cannot rule out even one admissible positive nonsquare discriminant at all leading coefficients. Fix a real quadratic irrational of that discriminant and translate it by an integer to give a complete quotient $y>1$. Appending $y$ after any prescribed prefix gives the irrational $(p_k y+p_{k-1})/(q_k y+q_{k-1})$ inside the associated cylinder. Its primitive binary form is obtained from that of $y$ by a unimodular integral substitution. Such substitutions preserve both primitivity and discriminant. Thus the cutoff on $a$ is material in every finite rectangle above.
