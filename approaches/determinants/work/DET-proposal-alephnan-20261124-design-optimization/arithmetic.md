# What the primes contribute to the primitive leading coefficient

Write $c_j=4^{-j}\binom{2j}{j}$ for $j\ge0$, and $c_j=0$ for $j<0$. Fix $n\ge1$, an integer shift $l\ge0$, and $0\le i,k<n$. Put
$$ a=n-1+i,\qquad b=n-1-k,\qquad d=a-b=i+k. $$
Use OpenAI's double moment $M(I,J)$, rational part $M^0(I,J)$ and single moment $m_{2j}=2/((2j+1)c_j)$. Both indices in our design are even and the first is at least the second. The moment evaluation of OpenAI's Proposition 2.1 gives
$$ M(2(a+l),2(b+l))=M^0(2(a+l),2(b+l))+4c_d G. $$
The other period term in that proposition has coefficient zero here. Let $C=(c_{i+k})$, $A=(M^0(2(a+l),2(b+l)))$, $B=(4C)^{-1}A$, and
$$ Q(X)=\det(XI+B), \qquad P(X)=h_nQ(X), $$
where $h_n$ is the least common positive denominator of the coefficients of $Q$. Since $Q$ is monic, $P$ is primitive with positive leading coefficient $h_n$. The columns have been reversed in the definition of $b$ for the Hankel formulas. This is a different pencil from the five-parameter Chebyshev design of Litsey. [OpenAI, Proposition 2.1 and the moment recurrences, pinned source](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex)

The arcsine distribution on $[0,1]$ has moments $c_j$. Its monic orthogonal polynomial of degree $j\ge1$ is $2^{1-2j}T_j(2x-1)$, with squared norm $2^{1-4j}$. The constant has norm one. Taking the Gram determinant gives
$$ \det C=2^{-(n-1)(2n-1)}. \tag{1} $$
In particular $C$ and its inverse are integral at every odd prime. This applies to every leading principal submatrix as well.

## The residue of an entry

For $p>n$ odd write $t=(p-1)/2$, $\epsilon=(-1)^t$. We take sufficiently large $n,p$ with $l/n$ bounded. More generally the proof below applies uniformly whenever $l/p$ is bounded, with finitely many excluded primes depending on this bound. Reductions and valuations use $v_p(p)=1$. The diagonal moment recurrence gives, exactly,
$$ A_{ik}=M^0(2d,0)-\sum_{s=1}^{b+l}\frac{m_{2(d+s-1)}}{2s-1}. \tag{2} $$

First, $p^2M^0(2d,0)$ is integral and
$$ p^2 M^0(2d,0)\equiv \epsilon c_{d-p}\pmod p. \tag{3} $$
Here $d\le 2n-2<2p$. To verify (3), use the raw moment identity from the proof of Litsey v7, Lemma 3.2, with $I=2d$, $J=0$. It gives $W[\rho]M^0(u-1,0)$ where $W=(1-z^2)^t$, $u=\lceil(2d+1)/p\rceil$, and $\rho=up-2d-1$. Its size hypothesis $2d<p^2$ holds for large $p$. The coefficient is zero for even $u$ by parity. For $u=1$, $M^0(0,0)=0$. For $u=3$, $M^0(2,0)=1$ and the reciprocity of $W$ gives $W[\rho]=\epsilon W[2(d-p)]=\epsilon c_{d-p}$ modulo $p$, since $\binom{t}{j}(-1)^j\equiv c_j$ for $0\le j\le t$. If $u=4$, then $t<d-p<p$, so $p\mid c_{d-p}$ in the ring of rationals integral at $p$ by the central binomial coefficient. [Litsey v7, proof of Lemma 3.2, pp. 11–12](https://hexagonmath.org/pdf/2610.00187v7#page=11)

For $k=O(p)$ and large $p$, $p m_{2k}$ is integral. Indeed $(2k+1)c_k$ has valuation at most one: $2k<p^2-1$, and $p\mid 2k+1$ forces its low digit $k\bmod p=t$, which produces no carry in $k+k$. Thus in (2) only $2s-1=(2j+1)p$ can contribute modulo $p$ after scaling by $p^2$. For $0\le d<p$ one has
$$ p m_{2(jp+t+d)}\equiv \frac{2c_d}{(2j+1)c_jc_t}. \tag{4} $$
At $d=0$ this follows from Lucas's identity $c_{jp+t}\equiv c_jc_t$ and Fermat's theorem for the powers of four. Lucas's identity in use here follows by reducing $(1+z)^p$ modulo $p$ and comparing coefficients digit by digit. Increasing $d$ multiplies $m_{2(jp+t+d-1)}$ by $2(jp+t+d)/(2(jp+t+d)+1)\equiv(2d-1)/(2d)$, proving (4) through $d=p-1$, including after the first zero residue. Also $c_t\equiv\epsilon$. Define
$$ J_b=\#\{j\ge0:(2j+1)p\le2(b+l)-1\},\qquad
 S_J=\sum_{j=0}^{J-1}\frac1{(2j+1)^2c_j}. $$
For each column, if $d<p$, (2)–(4) yield
$$ p^2A_{ik}\equiv-2\epsilon c_d S_{J_b}. \tag{5} $$
When $l/p$ is bounded, $J_b$ ranges over finitely many integers, so every positive $S_J$ is a unit at all sufficiently large $p$ by positivity in $\mathbb Q$. Equation (5) is not asserted for $d\ge p$. If the column is inactive ($J_b=0$), (2)–(3) instead give $p^2A_{ik}\equiv\epsilon c_{d-p}$ for **all** rows.

## The local height bound

Let $s=\#\{k:J_b>0\}$, equivalently $s=\min(n,\max(0,n+l-t-1))$, and $v=\max(0,2n-1-p)$. The active columns are $k=0,\ldots,s-1$. Put
$$ m_p=\begin{cases}s+v,&s\le n-v,\\ n-v,&s> n-v.\end{cases} \tag{6} $$
Then $v_p(h_n)\ge2m_p$. If $p>2n$ and $s=n$ equality holds with $2n$.

Indeed, all entries of $p^2B$ are integral. If its reduction has at least $m_p$ nonzero eigenvalues over the algebraic closure counted with multiplicity, let $w\ge m_p$ be their actual number. The coefficient of $Y^{n-w}$ in $\det(YI+p^2B)$ is a unit modulo $p$. Thus the corresponding coefficient of $Q$ has valuation $-2w$. This proves the required primitive divisibility; the converse upper bound $v_p(h_n)\le2n$ follows from integrality of $p^2B$.

The matrix $H=(c_{i+k-p})$ is supported on its last $v$ rows and columns. Its lower right $v$-square corner is invertible, with ones on the antidiagonal and zeros to its upper left. Under $s\le n-v$ all active columns have $d<p$ in every row. Equations (3) and (5) give
$$ p^2 B\equiv \frac{\epsilon}{4} C^{-1}H - \frac{\epsilon}{2}\operatorname{diag}(S_{J_b}). $$
In the order of blocks of sizes $s,n-v-s,v$ this is block upper triangular. The first diagonal block is invertible, the middle is zero, and the last is invertible: the lower right $v$-square corner of $C^{-1}$ is invertible because the complementary leading principal minor of $C$ and $\det C$ are units, by (1) and the Schur complement. This gives exactly $s+v$ nonzero eigenvalues in this case. Empty blocks require no invertibility test. If $s>n-v$, the first $n-v$ columns still satisfy (5) everywhere and are all active. Their coordinate subspace after multiplying by $(4C)^{-1}$ is an invariant subspace with invertible diagonal action. No claim about the spectrum on its complement is needed.

## Summing primes at all shift slopes

Suppose $l/n\to\kappa$ along an arbitrary infinite sequence. When $0\le\kappa\le1$, write $x=p/n$ and $a=(4+2\kappa)/3$. Equation (6) gives the following limiting lower profile for $m_p/n$ away from its finitely many boundaries.

| Prime range | Profile |
|---|---|
| $1<x<a$ | $x-1$ |
| $a<x<2$ | $3-3x/2+\kappa$ |
| $2<x<2+2\kappa$ | $1+\kappa-x/2$ |

Indeed $v/n\to(2-x)_+$ and $s/n$ is the truncation of $1+\kappa-x/2$ to $[0,1]$. On the first interval saturation at $s=n$ can only occur in the overlap case. The prime number theorem in the form $\sum_{p\le X}\log p\sim X$ integrates this piecewise linear profile, first away from endpoints, then sending the omitted widths to zero. Hence
$$ \liminf\frac{\log h_n}{n^2}\ge 2 I(\kappa),\qquad
 I(\kappa)=\int_1^a(x-1)dx+\int_a^2(3-3x/2+\kappa)dx+
 \int_2^{2+2\kappa}(1+\kappa-x/2)dx
 =\frac{16\kappa^2+4\kappa+7}{18}. \tag{7} $$
For $1\le\kappa<\infty$ it suffices to use $p>2n$. The profile equals one on $(2,2\kappa)$ and then decreases linearly to zero on $(2\kappa,2\kappa+2)$. Thus (7) applies with $I(\kappa)=2\kappa-1$ in this range. Both formulas are valid at 1, with the first stronger. [Prime number theorem, NIST DLMF §27.2](https://dlmf.nist.gov/27.2)

If $l/n\to\infty$, restrict to $l<p<2l-2$. Eventually $p>2n$ and all columns are active, so each prime contributes exactly $2n$. The prime number theorem along these intervals gives $\liminf\log(h_n)/(nl)\ge2$. This argument keeps $l/p$ bounded even on a superlinear shift.

## A uniform coefficient upper bound

For a comparison in the same normalization let $M=2(l+2n)+1$, $L_M=\operatorname{lcm}(1,\ldots,M)$ and $D=2\cdot4^{2n}L_M^2$. Then
$$ \|P\|_1\le n! (12D)^n. $$
Indeed the boundary formula from the even recurrence is $M^0(2d,0)=c_d\sum_{j=1}^d(2j^2 c_j^2)^{-1}$. It follows directly by taking the recurrence for $M^0(2d,0)/c_d$, whose initial value is zero. Both $(2j+1)\binom{2j}{j}$ and $j\binom{2j}{j}$ divide $L_M$ when $2j+1\le M$ and $j\ge1$. In the factorial formula for each prime-power contribution at $q=p^h$, the differences are respectively $\lfloor(2j+1)/q\rfloor-2\lfloor j/q\rfloor$ and $\lfloor2j/q\rfloor-\lfloor j/q\rfloor-\lfloor(j-1)/q\rfloor$. Each is zero or one. Using (2) and $m_0=2$, it follows that $D$ clears every entry of $A$ and $4C$. Each affine entry before clearing has coefficient length at most 12 since the positive even moment is at most $M(0,0)=4G$, $G<1$ and $c_d\le1$. The determinant expansion and division by its positive integer content give the bound. This explicit ceiling coexists with the lower bounds on the primitive coefficients; it supplies no favorable shift regime for the quadratic coefficient-norm test.
