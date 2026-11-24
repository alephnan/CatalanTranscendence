# Exact valuation of a mixed-moment determinant at the dyadic Catalan period

All sums in §§1–3 are taken in $\mathbb Q_2$, with $v_2(2)=1$. Write $s(j)$ for the binary digit sum of the nonnegative integer $j$. Put
$$
 c_j=4^{-j}\binom{2j}{j},\qquad b_j=\frac1{(2j+1)c_j},\qquad
 \eta=-\frac12\sum_{j\ge0} b_j^2.
$$
Legendre's factorial formula gives $v_2(b_j)=2j-s(j)$. These valuations strictly increase, since $2(j+1)-s(j+1)-(2j-s(j))=1+v_2(j+1)$. The sign fixes the normalization used for the recurrence in Calegari's 2013 question. The coefficient letter $b_j$ here corresponds to $c_j$ in PR #41. [Calegari, *Catalan's Constant and periods*](https://galoisrepresentations.org/2013/05/04/catalans-constant-and-periods/) · [PR #41, §§1–2, exact normalization](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md)

For integers $n\ge1$, $l\ge0$, set $a_i=n-1+l+i$ and $e_k=n-1+l-k$ for $0\le i,k<n$. Let $A_{ik}=M^0(2a_i,2e_k)$, where $M^0$ is the rational part of OpenAI's mixed moment, and $C_{ik}=c_{i+k}$. Our positive-leading monic polynomial is
$$Q_{n,l}(X)=\frac{\det(A+4XC)}{\det(4C)}.$$
The columns in $A$ have decreasing second index, and the slope matrix is positive definite. The result below covers the original monic normalization at every index, including $n=1$.
$$
 \boxed{\quad
 v_2\big(Q_{n,l}(\eta)\big)=2nl+8n^2-10n+1-
 \sum_{j=0}^{n-1}\bigl(s(n-1+l+j)+3s(j)\bigr).\quad}                 \tag{1}
$$
In particular the evaluation is nonzero. The calculation uses the exact rational moments and the convergent series defining $\eta$. It requires no assumption about algebraicity of either the real or dyadic constant.

## 1. Turning every affine moment into a dyadic tail

The raw moments satisfy, for $a\ge e\ge0$, $d=a-e$,
$$
 M^0(2a,2e)=2c_d\sum_{h=0}^{d-1} b_h^2-
 2\sum_{h=0}^{e-1}\frac{b_{d+h}}{2h+1}.                               \tag{2}
$$
Indeed the even boundary recurrence gives $M^0(2d,0)/c_d=\sum_{j=1}^d 2/(2jc_j)^2$, and $2jc_j=(2j-1)c_{j-1}$. Descending both moment indices uses $M(I,J)-M(I+1,J+1)=m_I/(J+1)$, with $m_{2j}=2b_j$ and odd moments zero. These are the pinned moment recurrences and the comparison $M(2a,2e)=M^0(2a,2e)+4c_dG$ at the real place. [OpenAI, Proposition 2.1 and mixed-moment identities](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex)

Set $T_d=\sum_{h\ge0}b_{d+h}/(2h+1)$. The starting identity $T_0=-\sum b_h^2$ is the dyadic reflection from PR #41. Here is a short verification. The series $f(z)=\sum b_j z^j$ has dyadic radius $4$ and satisfies $2z(1-z)f'+(1-2z)f=1$. The sum $f(z)+f(1-z)$ satisfies the homogeneous equation on the closed unit disc. Its constant and then all successive coefficients vanish. Translating and comparing coefficients gives $\sum_{j\ge k}\binom jk b_j=-(-1)^k b_k$. The rational identity $b_j=\int_0^1(1-u^2)^jdu=\sum_{k\le j}(-1)^k\binom jk/(2k+1)$ follows from integration by parts. Multiplying by $b_j$ and summing gives the starting identity. Reindexing is valid since every summand in row $j$ has valuation at least $2j-s(j)$ and each row is finite.

A direct subtraction using $b_{m+1}/b_m=(2m+2)/(2m+3)$ gives
$$
 T_{d+1}-\frac{2d+1}{2d+2}T_d
 =\frac1{2d+2}\sum_{h\ge0}\frac{b_{d+h}}{2(d+h)+3}
 =\frac{b_d}{2d+2}.
$$
The second equality telescopes $b_j-b_{j+1}$. Since $c_{d+1}/c_d=(2d+1)/(2d+2)$, it follows that $T_{d+1}/c_{d+1}-T_d/c_d=b_d^2$. Induction gives $T_d=-c_d\sum_{j\ge d}b_j^2$. Substitution in (2) proves the entry identity
$$
 M^0(2a,2e)+4c_{a-e}\eta
   =2\sum_{r\ge0}\frac{b_{a+r}}{2(e+r)+1}.                              \tag{3}
$$
In particular its exact valuation is $1+2a-s(a)$. The determinant requires tracking the further cancellation among these entries.

## 2. The Cauchy–Binet term of smallest valuation

Write $A_0=n-1+l$ and $m=n(n-1)/2$. For an increasing tuple $0\le r_0<\cdots<r_{n-1}$ put $V(r)=\prod_{j<k}(r_k-r_j)$ and $V_0=\prod_{j=0}^{n-1}j!$. By finite Cauchy–Binet and (3), the numerator of $Q_{n,l}(\eta)$ is the limit of sums over such tuples of
$$
 2^n\det\big(b_{A_0+i+r_j}\big)_{i,j}\,
    \det\left(\frac1{2(e_k+r_j)+1}\right)_{j,k}.                       \tag{4}
$$
Cutting off the inner index at $r<N$ gives ordinary finite matrix products. The entries converge by (3), hence so do the finite determinants.

The second determinant in (4) has valuation $2m+v_2(V(r))+v_2(V_0)$. This is the Cauchy determinant: all denominator factors are odd, differences between the row variables $2r_j$ and between the column variables $2e_k+1$ each contribute $m$ powers of two beyond the two Vandermondes. The column reversal only affects its sign.

For the first determinant set $x_j=A_0+r_j$ and use the rising factorial $(u)_i$. Factor $b_{x_j}/(x_j+3/2)_{n-1}$ from column $j$. The resulting row polynomials are
$$ f_i(x)=(x+1)_i(x+i+3/2)_{n-1-i}. $$
Their evaluation determinant is a constant times $V(x)=V(r)$ since all have degree at most $n-1$. Its constant has absolute value $\prod_{j=0}^{n-1}(1/2)_j$: evaluate at $x_j=-1-j$. The matrix is upper triangular with diagonal $(-1)^j j!(1/2)_{n-1-j}$. The Vandermonde there is $(-1)^mV_0$, so the constant is actually positive. The first determinant in (4) consequently has valuation
$$
 \sum_{j<n}(2(A_0+r_j)-s(A_0+r_j)) + m+v_2(V(r)).
$$
Indeed each factor in $(x_j+3/2)_{n-1}$ has valuation $-1$, and the product of $(1/2)_j$ has valuation $-m$.

The quotient $V(r)/V_0$ is an integer because it equals $\det(\binom{r_j}{i})_{i,j<n}$, using the leading coefficients of the binomial polynomials. Thus $v_2(V(r))\ge v_2(V_0)$. Also $r_j\ge j$ and $2h-s(h)$ is strictly increasing. The unique term of least valuation in (4) therefore has $r_j=j$ for every $j$. At larger cutoffs all other terms are divisible by one more power of two. The termwise valuations tend to infinity when the largest index tends to infinity, and the limiting determinant retains exactly this valuation. It is
$$
 n+\sum_{j<n}(2(A_0+j)-s(A_0+j))+3m+3v_2(V_0).                        \tag{5}
$$

## 3. Monic normalization and growth

The arcsine law on $[0,1]$ has moments $c_j$. The Chebyshev basis of monic polynomials $1,2^{1-2j}T_j(2x-1)$ ($j\ge1$) has squared norms $1,2^{1-4j}$, respectively. Thus $v_2(\det(4C))=2n-(n-1)(2n-1)$. Subtracting this from (5) and using $v_2(V_0)=m-\sum_{j<n}s(j)$ gives (1).

For $l/n\to\kappa<\infty$, the leading rate of (1) divided by $n^2$ is $8+2\kappa$. For $l/n\to\infty$ the leading rate divided by $nl$ is 2. These follow from $s(v)\le1+\log_2(v+1)$. If $P=h_n Q$ is the primitive, positive-leading polynomial, the valuation is increased by exactly $v_2(h_n)$. For $n\ge2$ this increment is $n$, as proved by the scaled arcsine basis in [the companion mixed-moment calculation](https://github.com/alephnan/CatalanTranscendence/blob/6270860219c5c5685d1f038c2f8951c5aeed5e78/approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/dyadic.md). In particular the $n^2$-scale dyadic saving $8\log 2$ at zero shift survives primitive normalization; the height at the other places remains a separate obligation.

## 4. Every dyadic conjugate lies in one ball

More than the sum (1) can be controlled. For every root $\beta$ of $Q_{n,l}$ in $\overline{\mathbb Q}_2$,
$$
 v_2(\beta-\eta)\ \ge\ 2t-s(t)-1,\qquad t=n-1+l.                      \tag{6}
$$
This covers $n=1,l=0$, when $Q=X$, with equality. In particular every root of every rational irreducible factor satisfies (6), independent of any choice made among the complex roots.

For the proof put $D=\operatorname{diag}(4^i)$ and let $U$ change the monomials into the integer monic Chebyshev polynomials $1,2T_j(x/2-1)$ in increasing order of degree. Their leading coefficient is one and the constant coefficient $2(-1)^j$ is even for $j\ge1$. For $C'=UDCDU^{\mathsf T}$ one has $C'=\operatorname{diag}(1,2,\ldots,2)$ by arcsine orthogonality on $[0,4]$. With $H=A+4\eta C$, every entry of $DHD$ has valuation
$$1+2(t+i)-s(t+i)+2(i+k)$$
by (3). Put $w=1+2t-s(t)$. This lower bound is $w$ at $(0,0)$ and is at least $w+2$ elsewhere. Hence all entries of $UDHDU^{\mathsf T}$ have valuation at least $w$, and those in positive-degree rows have valuation at least $w+1$ since $U_{i0}$ is even there. Dividing row zero by $4$ and the others by $8$ shows that every entry of $(4C')^{-1}UDHDU^{\mathsf T}$ has valuation at least $w-2$. The negatives of its eigenvalues are precisely the roots of $Q(\eta+X)$. Scaling the matrix by $2^{2-w}$ gives a monic integral characteristic polynomial, proving (6). This calculation also reproves the integrality of $2^n Q(Y/2)$ at all indices, since $v_2(2\eta)=0$ and (6) is at least $-1$.

The inequality is sharp. There is exactly one root at this distance, counted with multiplicity, and it belongs to $\mathbb Q_2$. In fact the $(0,0)$ entry of the scaled matrix is a unit. In every positive-degree column the row-zero entry gains at least one power of two, since $U_{k0}$ is even. When row and column both have positive degree, the $(0,0)$ contribution gains two powers and all other contributions already had valuation at least $w+2$. Thus the scaled matrix modulo $2$ is supported on its first column, with upper-left entry $1$. Its characteristic polynomial reduces to $Y^{n-1}(Y+1)$. Hensel's lemma gives precisely one unit root, with multiplicity one. All other scaled roots have positive valuation.

## 5. Exact bounds on all translated coefficients and the closest root

Set $B_0=0$. For $1\le j\le n$, put $m_j=j(j-1)/2$, $V_j=\prod_{h=0}^{j-1}h!$, $t=n-1+l$, and
$$
 B_j=1-2j+\sum_{h=0}^{j-1}(2(t+h)-s(t+h))+7m_j+3v_2(V_j).
$$
For the elementary symmetric coefficients of the shifted roots one has
$$
 v_2([u^{n-j}]Q_{n,l}(\eta+u))\ge B_j \qquad(0\le j\le n).             \tag{7}
$$
Equality holds at $j=0,1,n$. For $j=n$ this is exactly (1), by Legendre's formula. Equality at $j=1$ also follows from the simple unit root after scaling in §4.

To prove (7), set $G_0=DCD$ and $F=D(A+4\eta C)D$ with $D$ as in §4. Then $Q(\eta+u)=\det(uI+G_0^{-1}F/4)$. For increasing $j$-tuples $I,J$ of row and column indices, write $|I|_+=\sum_{i\in I}i$ and likewise for $J$. The $I,J$ minor of $F$ has valuation at least
$$
 j+\sum_{h<j}(2(t+h)-s(t+h))
   +3|I|_++2|J|_++2m_j+3v_2(V_j).                                   \tag{8}
$$
For this bound apply the finite Cauchy–Binet expansion and limit from §2 to the selected rows and columns. For a tuple $r_0<\cdots<r_{j-1}$, the first minor in (4), now with general row indices $i\in I$, factors out $b_{x_h}$ from column $h$ with $x_h=t+r_h$. The remaining entries are
$$
 \frac{b_{x+i}}{b_x}=2^i\frac{(x+1)_i}{\prod_{d=1}^{i}(2x+2d+1)}.
$$
Factor $2^i$ from each row. Multiplication of each column by $\prod_{d=1}^{\max I}(2x_h+2d+1)$ is by a dyadic unit and gives evaluations of integer polynomials. The determinant of these polynomials is alternating in the $x_h$ and therefore divisible in $\mathbb Z[x_0,\ldots,x_{j-1}]$ by their Vandermonde. This proves a first-minor valuation of at least $\sum_{h<j}(2(t+r_h)-s(t+r_h))+|I|_++v_2(V(r))$. For the second minor the Cauchy formula gives exactly $2m_j+v_2(V(r))+v_2(V(J))$. Both Vandermondes are divisible by $V_j$ by the binomial determinant identity of §2. In addition $r_h\ge h$ and $2q-s(q)$ is increasing. Including the factors $2^j$ and $2^{2|I|_++2|J|_+}$ from (3) and $D$ proves (8).

The matrix $2G_0^{-1}=U^{\mathsf T}\operatorname{diag}(2,1,\ldots,1)U$ is integral at 2 and its first row is even by the constant coefficients of the Chebyshev basis. Every $j$-minor of $G_0^{-1}$ hence has valuation at least $-j$. If the row set contains zero, its valuation is at least $1-j$. The coefficient in (7) is a sum of $4^{-j}\det((G_0^{-1})_{J,I})\det(F_{I,J})$ over the index sets $I,J$. The minimum of $3|I|_++2|J|_+$ is $5m_j$, attained precisely when both sets are $\{0,\ldots,j-1\}$. At this pair the extra power of two from $G_0^{-1}$ applies. At any other pair the weighted sum exceeds its minimum by at least two. Substitution of (8) gives (7).

The increments $d_j=B_j-B_{j-1}$ are strictly increasing. Explicitly,
$$
 d_1=2t-s(t)-1,\qquad
 d_j=2t+12(j-1)-s(t+j-1)-3s(j-1)-2\qquad(2\le j\le n).               \tag{9}
$$
Indeed $s(k)-s(k-1)=1-v_2(k)$ for $k\ge1$. For $j\ge2$, $d_{j+1}-d_j=8+v_2(t+j)+3v_2(j)$, and $d_2-d_1=7+v_2(t+1)$. Thus for any $u\in\overline{\mathbb Q}_2$ with $v_2(u)>d_n$, every positive power term in $Q(\eta+u)$ has valuation strictly larger than $B_n$, since $B_n-B_j\le(n-j)d_n$. The constant term has valuation exactly $B_n$. We conclude that
$$
 v_2(Q(\eta+u))=B_n\quad\text{whenever }v_2(u)>d_n,\qquad
 d_1\le v_2(\beta-\eta)\le d_n\quad\text{for every root }\beta.       \tag{10}
$$
The right-hand endpoint in the root bound need not be sharp. For $n=4,l=0$ it bounds the closest distance valuation by $32$, whereas the exact Newton polygon gives $31$.

### The exact Smith invariants

The numbers $B_j$ in (7) also have an exact matrix interpretation. In the scaled monomial basis of §5, every $j$-minor of $M=G_0^{-1}F/4$ has valuation at least $B_j$, and some such minor has valuation exactly $B_j$ for each $j$. Equivalently, the exponents in a Smith normal form of this matrix over $\mathbb Q_2$ with left and right basis changes in $\operatorname{GL}_n(\mathbb Z_2)$ are precisely $d_1,\ldots,d_n$ of (9). A common scalar makes the matrix integral if required.

To see this, let $I_0=\{0,\ldots,j-1\}$ and $L=2G_0^{-1}$. Its first column is even by symmetry. In a Cauchy–Binet term $\det(L_{S,I})\det(F_{I,J})$ of any minor of $LF$, the extra factor of two in the minimal case $I=J=I_0$ therefore holds for **every** output set $S$. Along with (8), this gives the same lower bound $B_j$ for every minor after division by $8^j$.

For attainment take $J=I_0$. Equality holds in (8) for $I=J=I_0$ by the consecutive-row determinant calculation and the unique least tuple in §2, applied to $j$ rows and columns with the same top index $t$. The upper-left entry of $G_0^{-1}$ is $1+2(n-1)$, since every positive-degree constant coefficient is $\pm2$. The lower-right $(n-1)$-square block of $L$ modulo $2$ is invertible, being the product of the transpose of the positive-index block of $U$ with that same unit triangular block. Thus one can choose $j-1$ positive-index rows forming a unit minor on columns $1,\ldots,j-1$. Adjoin row zero to obtain $S$. After dividing the first column of $L_{S,I_0}$ by $2$, its first row reduces to $(1,0,\ldots,0)$ and the complementary block is a unit. This proves $v_2(\det L_{S,I_0})=1$, also when $j=1$. Every other intermediate set $I$ in this minor of $LF$ costs at least three extra powers of two in (8), so cannot cancel this unique minimum. This proves the Smith assertion. The extra cancellation seen in a characteristic coefficient, such as the $n=4$ example, is compatible with these exact determinantal divisors.
